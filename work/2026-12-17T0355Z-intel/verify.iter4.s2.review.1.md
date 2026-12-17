# review entries/2026-12-16/oracle-december-2026-critical-security-patch-update-27-cves.md against 2e6553b57105a0f4a10dc939fc1e11dc6e61ec95 for 2026-12-17T0355Z-intel: current state and every change whole; collapsed: sources 3/6, evidence 3/4, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "Oracle December 2026 Critical Security Patch Update: 27 CVEs at CVSS 9.0 or above are remotely exploitable without authentication"
    5  headline: "Oracle CSPU: 27 CVEs at CVSS 9.0+ need no login; XML DB flaw has a public write-up and reported exploit; Brotli on KEV"
    6  summary: >
    7    Oracle's Critical Security Patch Update of 2026-12-15 carries 305 patches. Counted from its risk matrices, 31 rows covering 27 CVEs score CVSS 3.1 9.0 or above and are remotely exploitable without authentication, among them Database XML DB, Internet Directory, Managed File Transfer and Forms at 9.8 and Communications Unified Assurance at 10.0. Oracle flags no row as exploited; two rows are the Brotli flaw CVE-2026-111497, which CISA lists as exploited. Xint published the Database XML DB flaw CVE-2026-127507 as Oracle24Shell on 2026-12-16, and Censys notes a third-party exploit on GitHub and no reported exploitation as of that date.
    8  discovered_at: "2026-12-16T04:36:30Z"
    9  updated_at: "2026-12-17T04:37:47Z"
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
        … 3 sources record(s) unchanged since 2e6553b57105a0f4a10dc939fc1e11dc6e61ec95, lines 121-132
  133    - url: "https://www.oracle24shell.com/"
  134      publisher: "Xint research team (Oracle24Shell)"
  135      date: "2026-12-16"
  136      role: corroborating
  137    - url: "https://censys.com/advisory/cve-2026-127507/"
  138      publisher: "Censys"
  139      date: "2026-12-16"
  140      role: corroborating
  141    - url: "https://www.tenable.com/blog/oracle24shell-cve-2026-127507-frequently-asked-questions-about-remote-code-execution"
  142      publisher: "Tenable"
  143      date: "2026-12-16"
  144      role: corroborating
  145  closed_sources: []
  146  evidence:
        … 3 evidence record(s) unchanged since 2e6553b57105a0f4a10dc939fc1e11dc6e61ec95, lines 147-155
  156    - quote: "No exploitation in the wild has been reported as of December 16, 2026."
  157      publisher: "Censys"
  158      source_url: "https://censys.com/advisory/cve-2026-127507/"
  159  verification: single-source
  160  sourcing_note: "Oracle is the disclosing vendor and its risk matrices carry every row, from which the counts of 31 rows and 27 CVEs are tallied, and its page states no exploitation beyond a generic note; the only exploitation claimed is CISA's listing of the Brotli flaw CVE-2026-111497. The Database XML DB mechanism comes from its discoverer Xint, whom Censys relays, and Censys notes no reported exploitation of that flaw as of 2026-12-16."
  161  confidence: high
  162  references: ["2026-11-07/cve-2026-111497-brotli-desigo-cc-mitel-openscape-cisco-duo", "2026-10-24/cve-2026-111497-node2shell-brotli-decoder-rce-nodejs-pypi", "2026-10-26/cve-2026-111497-microsoft-net-oob-update-brotli-sockets-fix", "2026-11-18/oracle-november-2026-cspu-56-unauthenticated-critical-rows"]
  163  deep_dive: false
  164  deep_dive_category: null
  165  org_triage: null
  166  classification:
  167    reliability: A
  168    credibility: 2
  169  watchlist_hit: false
  170  actions:
  171    - "Apply the December 2026 Critical Security Patch Update to every Oracle Database on 19.3 to 19.32, 21.3 to 21.24 or 23.4.0 to 23.26.3 (19.33 and 23.26.4 are fixed for CVE-2026-127507 only and still need the update, as does 21.x), and until then restrict TCP/1521 to trusted clients and block the unused HTTP presentation path, because the write-up for CVE-2026-127507 is public and a third-party exploit has been reported."
  172  updates:
  173    - at: "2026-12-17T04:37:47Z"
  174      run_id: 2026-12-17T0355Z-intel
  175      type: update
  176      summary: >
  177        Xint, the discoverer of the Database XML DB flaw CVE-2026-127507, published its write-up as
  178        Oracle24Shell on 2026-12-16; Censys notes a third-party exploit on GitHub and no reported
  179        exploitation as of that date.
  180      fields: [actions, body, cves, evidence, headline, priority, sources, sourcing_note, summary, tags]
  181  migrated_from: null
  182  ---
  183  
  184  Oracle's Critical Security Patch Update of 2026-12-15 carries 305 new patches ([Oracle, 2026-12-15](https://www.oracle.com/security-alerts/cspudec2026.html)); Tenable counts 281 unique CVEs in them ([Tenable, 2026-12-15](https://www.tenable.com/blog/oracle-december-2026-critical-security-patch-update-addresses-281-cves)). Its risk matrices mark 31 rows, covering 27 CVEs, as remotely exploitable without authentication at CVSS 3.1 9.0 or above ([Oracle, 2026-12-15](https://www.oracle.com/security-alerts/cspudec2026.html)). Seven of them, at 9.8, sit in four network-reachable Oracle middleware and database components: Database XML DB over HTTPS (CVE-2026-127507; 19.3 to 19.32, 21.3 to 21.24, 23.4.0 to 23.26.3), the Internet Directory LDAP server (CVE-2026-127448, CVE-2026-127451, CVE-2026-127454, CVE-2026-127463), the Managed File Transfer runtime server over SOAP (CVE-2026-127438) and Forms Services over HTTP (CVE-2026-127468) ([Oracle, 2026-12-15](https://www.oracle.com/security-alerts/cspudec2026.html)). Siebel CRM 17.0 to 26.10 has two more over HTTP (CVE-2026-65905 in the Application Interface, CVE-2026-47890 in Siebel Approval Manager), and Communications Unified Assurance 6.1.1 and 7.0.0 has one at 10.0 with changed scope in its bundled Golang crypto component over SSH (CVE-2026-78662) ([Oracle, 2026-12-15](https://www.oracle.com/security-alerts/cspudec2026.html)). The Brotli flaw CVE-2026-111497 is fixed in JD Edwards EnterpriseOne Tools and Communications Performance Intelligence Center rows at 9.8 ([Oracle, 2026-12-15](https://www.oracle.com/security-alerts/cspudec2026.html)); CISA has listed it as exploited since 2026-10-27 ([CISA, 2026-10-27](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json)). The other 19 rows sit at 9.1 to 9.8 and are mostly third-party components bundled in Oracle products: a Linux kernel TCP/IP flaw (CVE-2026-98432) in Session Border Controller, EAGLE Application Processor, Operations Monitor and Performance Intelligence Center, nine more Communications Unified Assurance rows, and rows in Utilities Framework, Business Intelligence Enterprise Edition, Management Cloud Engine, ASAP and Network Analytics Data Director, where the ASAP and Network Analytics Data Director rows are labelled only Security and the Business Intelligence Enterprise Edition row BI Platform Security ([Oracle, 2026-12-15](https://www.oracle.com/security-alerts/cspudec2026.html)).
  185  
  186  Oracle's page carries only its standing note that it periodically receives reports of attempts to exploit vulnerabilities it has already patched, and flags no December row as exploited ([Oracle, 2026-12-15](https://www.oracle.com/security-alerts/cspudec2026.html)). Further rows at 9.0 to 9.9 are not remotely exploitable without authentication ([Oracle, 2026-12-15](https://www.oracle.com/security-alerts/cspudec2026.html)). The Oracle Database XML DB row credits Xint working with Trend Micro's Zero Day Initiative ([Oracle, 2026-12-15](https://www.oracle.com/security-alerts/cspudec2026.html)).
  187  
  188  **Exposure:** Database XML DB listeners, Internet Directory LDAP, Managed File Transfer SOAP, Forms Services and Siebel HTTP endpoints, and Unified Assurance SSH, on the listed versions, that an untrusted network can reach; the Brotli rows matter wherever JD Edwards Tools or Performance Intelligence Center is deployed.
  189  
  190  **Detection:** LDAP, SOAP and HTTPS access logs on Internet Directory, Managed File Transfer and the Database XML DB HTTP listener for unauthenticated requests from outside the administration network; for Database XML DB also compare Oracle Net listener connections with host process records for unexpected commands run by the `oracle` account, since database login records cannot rule out compromise by a flaw that runs before authentication ([Censys, 2026-12-16](https://censys.com/advisory/cve-2026-127507/)).
  191  
  192  **Defender takeaway:** patch JD Edwards Tools and Performance Intelligence Center first because CISA lists their Brotli flaw as exploited, then the pre-authentication rows on internet-reachable Database, Internet Directory, Managed File Transfer, Forms and Siebel instances, and take those listeners off untrusted networks until patched; Oracle names no per-flaw workaround, and Xint advises restricting TCP/1521 to trusted clients and blocking the unused `(PRESENTATION=HTTP)` XDB path where patching waits ([Censys, 2026-12-16](https://censys.com/advisory/cve-2026-127507/)).
  193  
  194  ## Update — 2026-12-17T04:37:47Z
  195  
  196  Xint, whose researcher found the Database XML DB flaw CVE-2026-127507 and reported it through the Zero Day Initiative, published the mechanism under the name Oracle24Shell, and Censys relays it as an out-of-bounds write in how XDB parses a malformed HTTP `Authorization` header, reached through the Oracle Net listener on TCP/1521 using an HTTP presentation and the database's XDB service ([Censys, 2026-12-16](https://censys.com/advisory/cve-2026-127507/)). Xint says an unauthenticated remote user who sends the header triggers the write, and on 23.26.3 can run commands as the `oracle` operating-system account without any database account or password ([Xint, 2026-12-16](https://www.oracle24shell.com/)). The attacker must know the database name, and Xint notes that the default for Oracle Database Free is `FREEXDB` ([Censys, 2026-12-16](https://censys.com/advisory/cve-2026-127507/)).
  197  
  198  Xint lists 19.33 or later and 23.26.4 or later as fixed and the December 2026 update for 21.x ([Xint, 2026-12-16](https://www.oracle24shell.com/)); Censys adds that 19.33 and 23.26.4 remain affected by CVE-2026-127506 in the same advisory, so the full patch update applies ([Censys, 2026-12-16](https://censys.com/advisory/cve-2026-127507/)). Censys notes no reported exploitation in the wild as of 2026-12-16 and a third-party exploit posted to GitHub the same day, built for Oracle Database Free 23.26.3 on Linux x86-64 and needing rework for other builds; Tenable says it has not verified that repository ([Censys, 2026-12-16](https://censys.com/advisory/cve-2026-127507/); [Tenable, 2026-12-16](https://www.tenable.com/blog/oracle24shell-cve-2026-127507-frequently-asked-questions-about-remote-code-execution)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 2e6553b57105a0f4a10dc939fc1e11dc6e61ec95: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -5 +5 @@ title: "Oracle December 2026 Critical Security Patch Update: 27 CVEs at CVSS 9.0
headline: "Oracle CSPU: 27 CVEs at CVSS 9.0+ need no [-login, in-]{+login;+} XML [-DB, OID, MFT, Forms, Siebel; Brotli-]{+DB+} flaw {+has a public write-up and reported exploit; Brotli+} on KEV"
@@ -7 +7 @@ summary: >
… are the Brotli flaw CVE-2026-111497, which CISA lists as exploited. {+Xint published the Database XML DB flaw CVE-2026-127507 as Oracle24Shell on 2026-12-16, and Censys notes a third-party exploit on GitHub and no reported exploitation as of that date.+}
@@ -9 +9 @@ discovered_at: "2026-12-16T04:36:30Z"
updated_at: [-null-]{+"2026-12-17T04:37:47Z"+}
@@ -12 +12 @@ run_id: 2026-12-16T0355Z-intel
priority: [-notable-]{+high+}
@@ -14 +14 @@ immediate_action: null
tags: [vulnerabilities, pre-auth, rce, patch-available, {+poc-public,+} actively-exploited, cisa-kev]
@@ -27 +27 @@ cves:
    status: [-[patch-available]-]{+[poc-public, patch-available]+}
@@ -132,0 +133,12 @@ sources:
  {+- url: "https://www.oracle24shell.com/"+}
{+    publisher: "Xint research team (Oracle24Shell)"+}
{+    date: "2026-12-16"+}
{+    role: corroborating+}
{+  - url: "https://censys.com/advisory/cve-2026-127507/"+}
{+    publisher: "Censys"+}
{+    date: "2026-12-16"+}
{+    role: corroborating+}
{+  - url: "https://www.tenable.com/blog/oracle24shell-cve-2026-127507-frequently-asked-questions-about-remote-code-execution"+}
{+    publisher: "Tenable"+}
{+    date: "2026-12-16"+}
{+    role: corroborating+}
@@ -143,0 +156,3 @@ evidence:
  {+- quote: "No exploitation in the wild has been reported as of December 16, 2026."+}
{+    publisher: "Censys"+}
{+    source_url: "https://censys.com/advisory/cve-2026-127507/"+}
@@ -145,2 +160 @@ verification: single-source
sourcing_note: [->-]
[-  Oracle-]{+"Oracle+} is the disclosing vendor and its risk matrices carry every [-row;-]{+row, from which+} the counts of 31 rows and 27 CVEs are [-tallied from the matrices' own columns (CVSS 3.1 score, remote exploit without authentication, privileges required),-]{+tallied,+} and [-Oracle's-]{+its+} page [-has-]{+states+} no[-per-CVE-] exploitation[-statement-] beyond a generic [-note on attacks against already-patched flaws. The-]{+note; the+} only exploitation claimed[-here-] is CISA's listing of the Brotli flaw CVE-2026-111497. {+The Database XML DB mechanism comes from its discoverer Xint, whom Censys relays, and Censys notes no reported exploitation of that flaw as of 2026-12-16."+}
@@ -156,2 +170,11 @@ watchlist_hit: false
actions:
  [-[]-]{+- "Apply the December 2026 Critical Security Patch Update to every Oracle … (69 words, whole in the current state above) … write-up for CVE-2026-127507 is public and a third-party exploit has been reported."+}
updates:
  [-[]-]{+- at: "2026-12-17T04:37:47Z"+}
{+    run_id: 2026-12-17T0355Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      Xint, the discoverer of the Database XML DB flaw CVE-2026-127507, published its write-up as+}
{+      Oracle24Shell on 2026-12-16; Censys notes a third-party exploit on GitHub and no reported+}
{+      exploitation as of that date.+}
{+    fields: [actions, body, cves, evidence, headline, priority, sources, sourcing_note, summary, tags]+}
@@ -167 +190,7 @@ Oracle's page carries only its standing note that it periodically receives repor
… DB HTTP listener for unauthenticated requests from outside the administration [-network.-]{+network; for Database XML DB also compare Oracle Net listener connections with host process records for unexpected commands run by the `oracle` account, since database login records cannot rule out compromise by a flaw that runs before authentication ([Censys, 2026-12-16](https://censys.com/advisory/cve-2026-127507/)).+}

{+**Defender takeaway:** patch JD Edwards Tools and Performance Intelligence Center first because … (69 words, whole in the current state above) … and blocking the unused `(PRESENTATION=HTTP)` XDB path where patching waits ([Censys, 2026-12-16](https://censys.com/advisory/cve-2026-127507/)).+}

{+## Update — 2026-12-17T04:37:47Z+}

{+Xint, whose researcher found the Database XML DB flaw CVE-2026-127507 and reported … (114 words, whole in the current state above) … notes that the default for Oracle Database Free is `FREEXDB` ([Censys, 2026-12-16](https://censys.com/advisory/cve-2026-127507/)).+}
@@ -169 +198 @@ Oracle's page carries only its standing note that it periodically receives repor
[-**Defender takeaway:** patch JD Edwards Tools and Performance Intelligence Center first because CISA-]{+Xint+} lists [-their Brotli flaw-]{+19.33 or later and 23.26.4 or later+} as [-exploited, then-]{+fixed and+} the [-pre-authentication rows on internet-reachable Database, Internet Directory, Managed File Transfer, Forms-]{+December 2026 update for 21.x ([Xint, 2026-12-16](https://www.oracle24shell.com/)); Censys adds that 19.33+} and [-Siebel instances,-]{+23.26.4 remain affected by CVE-2026-127506 in the same advisory, so the full patch update applies ([Censys, 2026-12-16](https://censys.com/advisory/cve-2026-127507/)). Censys notes no reported exploitation in the wild as of 2026-12-16+} and [-take those listeners off untrusted networks until patched;-]{+a third-party exploit posted to GitHub the same day, built for+} Oracle [-names no per-flaw workaround.-]{+Database Free 23.26.3 on Linux x86-64 and needing rework for other builds; Tenable says it has not verified that repository ([Censys, 2026-12-16](https://censys.com/advisory/cve-2026-127507/); [Tenable, 2026-12-16](https://www.tenable.com/blog/oracle24shell-cve-2026-127507-frequently-asked-questions-about-remote-code-execution)).+}

# review entries/2026-11-10/sap-november-2026-cna-records-four-unauth-cvss-10-rows.md against 2e6553b57105a0f4a10dc939fc1e11dc6e61ec95 for 2026-12-17T0355Z-intel: current state and every change whole; collapsed: sources 8/11, evidence 7/8, updates 2/3, sections 1/2 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "SAP NetWeaver AS ABAP CVE-2026-120017, a CVSS 10.0 SAML2 authentication bypass, is in CISA's KEV catalogue; three more CVSS 10.0 flaws fixed in November 2026"
    5  headline: "SAP: CISA lists SAML2 bypass CVE-2026-120017 as exploited; three more unauthenticated CVSS 10.0 flaws"
    6  summary: >
    7    SAP's Patch Day of 2026-11-10 fixes four flaws it scores CVSS 3.1 10.0, reachable over the network without privileges: a SAML2 authentication bypass in NetWeaver AS ABAP and the ABAP Platform (CVE-2026-120017) and three flaws in the Web Dispatcher, ICM and Gateway that Onapsis names ICM2SHELL and ProxyGate.
    8    CISA added CVE-2026-120017 to its Known Exploited Vulnerabilities catalogue on 2026-12-16 and names no actor or victim; as of 2026-11-10 Onapsis had seen no attacks on ICM2SHELL or ProxyGate. Fixes: SAP Security Notes 3849308, 3778556, 3778530 and 3798345; on most kernel releases the ProxyGate fix also needs gw/acl_mode_proxy set to 1.
    9  discovered_at: "2026-11-10T03:53:00Z"
   10  updated_at: "2026-12-17T04:34:18Z"
   11  event_date: "2026-11-10"
   12  run_id: 2026-11-10T0255Z-intel
   13  priority: high
   14  immediate_action: null
   15  tags: [vulnerabilities, rce, auth-bypass, pre-auth, patch-available, actively-exploited, cisa-kev]
   16  regions: [global]
   17  sectors: []
   18  entities: ["product:sap-netweaver-as-abap", "product:sap-abap-platform", "product:sap-web-dispatcher", "product:sap-gateway", "product:sap-kernel"]
   19  techniques: [T1190, T1078]
   20  affected_products: ["SAP NetWeaver AS ABAP", "SAP ABAP Platform", "SAP Web Dispatcher", "SAP Gateway", "SAP Kernel"]
   21  cves:
   22    - id: CVE-2026-120017
   23      cvss: "10.0"
   24      epss: null
   25      type: auth-bypass
   26      vector: zero-click
   27      auth: pre-auth
   28      status: [exploited, cisa-kev, patch-available]
   29      affected: "SAP NetWeaver AS ABAP and ABAP Platform (SAML2 Service Provider), under certain configurations: SAP_BASIS 702, 731, 740, 750 to 758, 816, 920, 921, 922"
   30      fixed: "SAP Security Note 3849308 (login required; fixed releases not publicly stated)"
   31    - id: CVE-2026-89126
   32      cvss: "10.0"
   33      epss: null
   34      type: rce
   35      vector: zero-click
   36      auth: pre-auth
   37      status: [patch-available]
   38      affected: "SAP Web Dispatcher: WEBDISP 7.53, 7.54, 7.77, 7.93, 9.16, KERNEL 7.53, 7.54, 7.77, 7.93, 9.16, 9.18, 9.20, KRNL64UC 7.53, HDB 2.00, XS_ADVANCED_RUNTIME 1.00, SAP_EXTENDED_APP_SERVICES 1"
   39      fixed: "SAP Security Note 3778556; kernel and Web Dispatcher patch levels per Onapsis: 7.53 PL 1616 or 1617, 7.54 PL 710, 7.77 PL 914, 7.93 the updated PL 401 stack kernel or PL 420 and higher, 9.16 PL 111, 9.18 PL 37 (kernel), 9.20 PL 11 or 13 (kernel); SAP HANA 2.00 and XS Advanced Web Dispatchers per the Onapsis table"
   40    - id: CVE-2026-76964
   41      cvss: "10.0"
   42      epss: null
   43      type: rce
   44      vector: zero-click
   45      auth: pre-auth
   46      status: [patch-available]
   47      affected: "SAP NetWeaver AS ABAP (Internet Communication Manager): KRNL64UC 7.53, KERNEL 7.53, 7.54, 7.77, 7.93, 9.16, 9.18, 9.20"
   48      fixed: "SAP Security Note 3778530; kernel patch levels per Onapsis: 7.53 PL 1616 or 1617, 7.54 PL 710, 7.77 PL 914, 7.93 the updated PL 401 stack kernel or PL 420 and higher, 9.16 PL 111, 9.18 PL 37, 9.20 PL 11 or 13"
   49    - id: CVE-2026-89103
   50      cvss: "10.0"
   51      epss: null
   52      type: rce
   53      vector: zero-click
   54      auth: pre-auth
   55      status: [patch-available]
   56      affected: "SAP Gateway: KRNL64NUC 7.22, 7.22EXT, KRNL64UC 7.22, 7.22EXT, 7.53, 8.04, KERNEL 7.22, 7.53, 7.54, 7.77, 7.93, 8.04, 9.16, 9.20, 9.21"
   57      fixed: "SAP Security Note 3798345 plus the profile parameter gw/acl_mode_proxy = 1 on most releases; minimum kernel patch levels per Onapsis: 7.22 EXT, EX2 and EX3 PL 1612, 7.53 PL 1625, 7.54 PL 718, 7.77 PL 915, 8.04 PL 244, 9.20 PL 16, 9.21 PL 4"
   58  sources:
        … 8 sources record(s) unchanged since 2e6553b57105a0f4a10dc939fc1e11dc6e61ec95, lines 59-90
   91    - url: "https://www.cisa.gov/news-events/alerts/2026/12/16/cisa-adds-22-known-exploited-vulnerabilities-catalog"
   92      publisher: "CISA"
   93      date: "2026-12-16"
   94      role: corroborating
   95    - url: "https://cyber.gc.ca/en/alerts-advisories/sap-security-advisory-november-2026-monthly-rollup-av26-1137"
   96      publisher: "Canadian Centre for Cyber Security"
   97      date: "2026-11-10"
   98      role: corroborating
   99    - url: "https://watchtowr.com/intelligence/sap-netweaver-as-abap-and-platform-cve-2026-120017-faq/"
  100      publisher: "watchTowr"
  101      date: "2026-12-16"
  102      role: corroborating
  103  closed_sources: []
  104  evidence:
        … 7 evidence record(s) unchanged since 2e6553b57105a0f4a10dc939fc1e11dc6e61ec95, lines 105-125
  126    - quote: "On December 16, 2026, Cybersecurity and Infrastructure Security Agency (CISA) added CVE-2026-120017 to their Known Exploited Vulnerabilities (KEV) Catalog."
  127      publisher: "Canadian Centre for Cyber Security"
  128      source_url: "https://cyber.gc.ca/en/alerts-advisories/sap-security-advisory-november-2026-monthly-rollup-av26-1137"
  129  verification: multi-source
  130  sourcing_note: "SAP's Patch Day page lists the four notes with their CVSS 10.0 scores and SAP's CVE records, read through ENISA's vulnerability database, carry the descriptions; the fixed kernel patch levels and the Gateway parameter come from Onapsis, which reported the flaws, because SAP's Security Notes need a login. The exploitation of the SAML2 flaw rests on CISA's listing of 2026-12-16, repeated by CCCS and watchTowr, and no source reports exploitation of the other three."
  131  confidence: high
  132  references: []
  133  deep_dive: false
  134  deep_dive_category: null
  135  org_triage: null
  136  classification:
  137    reliability: A
  138    credibility: 2
  139  watchlist_hit: false
  140  actions:
  141    - "On every ABAP system that runs the SAML2 service provider, preserve the audit logs, apply SAP Security Note 3849308 now because CISA lists CVE-2026-120017 as exploited, then check for logons by DDIC, SAP* or other privileged accounts, new users and role or authorization changes."
  142    - "Apply SAP Security Notes 3778556 and 3778530 to every Web Dispatcher and every ABAP application server (kernel 7.40 or higher, including the Web Dispatcher embedded in SAP HANA XS) to a fixed patch level Onapsis lists (for 7.93 the updated PL 401 stack kernel or PL 420 and higher), moving kernels out of maintenance to a supported kernel, internet-facing Web Dispatchers and Internet Communication Managers first, because Onapsis gave SAP a working unauthenticated code-execution exploit."
  143    - "On every SAP Gateway apply note 3798345 together with gw/acl_mode_proxy = 1 and a restrictive prxyinfo file, because Onapsis says a version check or the kernel patch alone does not show whether the Gateway is safe."
  144  updates:
  145  … 2026-11-11T03:47:20Z update: SAP's Patch Day page of 2026-11-10 is published and Onapsis, which found the Web Dispatcher, ICM and Gateway flaws, supplies the fixed kernel patch levels, the Gateway parameter gw/acl_mode_proxy = 1 and the statement that it gave SAP a working unauthenticated exploit for the Web Dispatcher and ICM pair and has seen no attacks, replacing the entry's earlier statement that fixed releases were not public.
  155  … 2026-11-15T15:01:24Z improvement internal: The affected component lists for CVE-2026-89126 and CVE-2026-89103 now reproduce SAP's Patch Day table in full (further KERNEL and KRNL64UC releases).
  163    - at: "2026-12-17T04:34:18Z"
  164      run_id: 2026-12-17T0355Z-intel
  165      type: update
  166      summary: >
  167        CISA added SAP NetWeaver AS ABAP SAML2 authentication bypass CVE-2026-120017 to its Known Exploited
  168        Vulnerabilities catalogue on 2026-12-16; watchTowr adds the reachable SAML endpoints and the log
  169        checks.
  170      fields: [actions, body, cves, evidence, headline, priority, sources, sourcing_note, summary, tags, title]
  171  migrated_from: null
  172  ---
  173  
  174  SAP's November Patch Day of 2026-11-10 fixes four flaws that SAP scores CVSS 3.1 10.0, each reachable over the network without privileges. In the SAML2 service provider of NetWeaver AS ABAP and the ABAP Platform, an unauthenticated attacker could submit crafted data, under certain configurations, to bypass authentication and impersonate arbitrary users, privileged accounts included (CVE-2026-120017, note 3849308) ([ENISA EUVD, 2026-11-10](https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-120700)). SAP Web Dispatcher and the Internet Communication Manager of NetWeaver AS ABAP share a memory corruption that could allow arbitrary code execution (CVE-2026-89126, note 3778556; CVE-2026-76964, note 3778530) ([ENISA EUVD, 2026-11-10](https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-120674); [ENISA EUVD, 2026-11-10](https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-120656)), and SAP Gateway activates its default access control list with high privileges, so an external attacker is treated as an internal application server (CVE-2026-89103, note 3798345) ([ENISA EUVD, 2026-11-10](https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-120662)).
  175  
  176  Onapsis, which reported the Web Dispatcher, ICM and Gateway flaws, names the first pair ICM2SHELL: a memory corruption in the shared kernel code that reassembles fragmented WebSocket messages, reachable on the HTTP or HTTPS port with no credentials, and WebSocket support is enabled by default ([Onapsis, 2026-11-10](https://onapsis.com/blog/icm2shell-cve-2026-76964-cve-2026-89126-sap-netweaver-web-dispatcher-threat-advisory/)). Onapsis provided SAP a working unauthenticated code-execution exploit, and a single connection crashes the process on every kernel it tested, and as of 2026-11-10 it had not observed attacks; NCSC Switzerland listed the exploitation status as unknown ([Onapsis, 2026-11-10](https://onapsis.com/blog/icm2shell-cve-2026-76964-cve-2026-89126-sap-netweaver-web-dispatcher-threat-advisory/); [NCSC Switzerland, 2026-11-10](https://security-hub.ncsc.admin.ch/#/posts/13167)). It affects ABAP systems on kernel 7.40 or higher and every Web Dispatcher; AS Java alone and kernel 7.22 are not affected. Onapsis lists fixed patch levels for kernels 7.53 to 9.20 and says out-of-maintenance kernels may get no fix and must move to a supported one ([Onapsis, 2026-11-10](https://onapsis.com/blog/icm2shell-cve-2026-76964-cve-2026-89126-sap-netweaver-web-dispatcher-threat-advisory/)).
  177  
  178  ProxyGate lets an unauthenticated attacker with network access run operating system commands as `<sid>adm` on the Gateway, and its exploitability depends on the proxy access list: a permissive prxyinfo file, or none with gw/acl_mode_proxy at its default of 0, leaves the system exposed, so "neither a version check nor patching alone tells you whether you are safe"; on most releases SAP's fix combines the kernel patch with gw/acl_mode_proxy = 1, and Onapsis lists the minimum patch level for the kernel releases that need a new kernel ([Onapsis, 2026-11-10](https://onapsis.com/blog/proxygate-cve-2026-89103-sap-netweaver-gateway-threat-advisory/)).
  179  
  180  **Exposure:** a system that runs one of the components and lets an untrusted network reach its Web Dispatcher, Internet Communication Manager, Gateway or SAML2 endpoint; the SAML2 flaw applies under certain configurations of the SAML 2.0 service provider, reached through the SAML Assertion Consumer Service or another ICF service with SAML 2.0 logon enabled ([watchTowr, 2026-12-16](https://watchtowr.com/intelligence/sap-netweaver-as-abap-and-platform-cve-2026-120017-faq/)).
  181  
  182  **Detection:** Onapsis expects every exploitation attempt against ICM2SHELL to crash the ICM or Web Dispatcher at least once, so unexpected restarts of either process outside maintenance deserve investigation; requests with status 101 in the ICM or Web Dispatcher HTTP log show whether WebSocket is in use ([Onapsis, 2026-11-10](https://onapsis.com/blog/icm2shell-cve-2026-76964-cve-2026-89126-sap-netweaver-web-dispatcher-threat-advisory/)). For the SAML2 flaw watchTowr checks for bursts of SAML POST requests, metadata downloads followed by SAML requests, logons by DDIC, SAP* or other privileged accounts, new users and role changes ([watchTowr, 2026-12-16](https://watchtowr.com/intelligence/sap-netweaver-as-abap-and-platform-cve-2026-120017-faq/)); no cited source names a Gateway indicator.
  183  
  184  **Defender takeaway:** apply note 3849308 now where the SAML2 service provider runs, because CISA lists CVE-2026-120017 as exploited ([CISA, 2026-12-16](https://www.cisa.gov/news-events/alerts/2026/12/16/cisa-adds-22-known-exploited-vulnerabilities-catalog)); then patch internet-facing Web Dispatchers and Internet Communication Managers, every other application server and Web Dispatcher, and set gw/acl_mode_proxy to 1 on every Gateway; Onapsis calls the notes the only complete fix.
  185  
  186  ## Update — 2026-11-11T03:47:20Z   … unchanged since 2e6553b57105a0f4a10dc939fc1e11dc6e61ec95, 133 words, lines 186-189
  190  ## Update — 2026-12-17T04:34:18Z
  191  
  192  CISA added CVE-2026-120017, listed as SAP NetWeaver AS ABAP and ABAP Platform Improper Verification of Cryptographic Signature, to its Known Exploited Vulnerabilities catalogue on 2026-12-16, on evidence of active exploitation ([CISA, 2026-12-16](https://www.cisa.gov/news-events/alerts/2026/12/16/cisa-adds-22-known-exploited-vulnerabilities-catalog)), and the Canadian Centre for Cyber Security records the listing in Update 1 of 2026-12-16 to its SAP rollup ([CCCS, 2026-11-10](https://cyber.gc.ca/en/alerts-advisories/sap-security-advisory-november-2026-monthly-rollup-av26-1137)). The listing names no actor, victim or date on which exploitation began.
  193  
  194  watchTowr, relaying reports, says the attacker needs no credentials, only network access to a SAML logon endpoint and the name of an existing user, and that SAP's own note title calls the issue Missing Authentication ([watchTowr, 2026-12-16](https://watchtowr.com/intelligence/sap-netweaver-as-abap-and-platform-cve-2026-120017-faq/)). It advises preserving audit logs first, then checking for bursts of SAML POST requests, SAML metadata downloads followed by SAML requests, logons by DDIC, SAP* or other privileged accounts, new user accounts, role and authorization changes and unexpected RFC or web service calls made as an impersonated account ([watchTowr, 2026-12-16](https://watchtowr.com/intelligence/sap-netweaver-as-abap-and-platform-cve-2026-120017-faq/)). SAP's note 3849308 needs an SAP login and was not read, so the affected and fixed releases stay as the November record gives them.

## This fire's changes, word by word (git diff -U0 --word-diff=plain 2e6553b57105a0f4a10dc939fc1e11dc6e61ec95: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -4,2 +4,2 @@ kind: vulnerability
title: [-"CVE-2026-120017, CVE-2026-89126, CVE-2026-76964 and CVE-2026-89103, SAP-]{+"SAP+} NetWeaver AS [-ABAP, Web Dispatcher and Gateway: four unauthenticated network flaws rated-]{+ABAP CVE-2026-120017, a CVSS 10.0 SAML2 authentication bypass, is in CISA's KEV catalogue; three more+} CVSS 10.0 [-and-]{+flaws+} fixed [-on SAP's-]{+in+} November [-2026 Patch Day; Onapsis, which found three of them, says a working exploit exists and has seen no attacks"-]{+2026"+}
headline: [-"SAP Patch Day: four-]{+"SAP: CISA lists SAML2 bypass CVE-2026-120017 as exploited; three more+} unauthenticated CVSS 10.0 [-flaws; Onapsis names ICM2SHELL and the fixed kernel levels"-]{+flaws"+}
@@ -7,2 +7,2 @@ summary: >
… flaws it scores CVSS 3.1 10.0, reachable over the network [-with no privileges or user interaction: an-]{+without privileges: a SAML2+} authentication bypass in[-the SAML2 service provider of-] NetWeaver AS ABAP and the ABAP Platform [-that lets an attacker impersonate any user under certain configurations, memory corruption in SAP Web Dispatcher-]{+(CVE-2026-120017)+} and {+three flaws+} in the [-NetWeaver ABAP Internet Communication Manager that Onapsis calls ICM2SHELL,-]{+Web Dispatcher, ICM+} and[-a-] Gateway [-flaw Onapsis calls ProxyGate in which the default proxy access list treats an external attacker as an internal application server.-]{+that+} Onapsis [-gave SAP a working unauthenticated code-execution exploit for-]{+names+} ICM2SHELL and [-has not observed-]{+ProxyGate.+}
{+  CISA added CVE-2026-120017 to its Known Exploited Vulnerabilities catalogue on 2026-12-16 and names no actor or victim; as of 2026-11-10 Onapsis had seen no+} attacks on [-either; the fixes are-]{+ICM2SHELL or ProxyGate. Fixes:+} SAP Security Notes 3849308, 3778556, 3778530 and [-3798345, the-]{+3798345; on most+} kernel [-patch levels are listed below, and-]{+releases the+} ProxyGate {+fix+} also needs[-the parameter-] gw/acl_mode_proxy set to 1.
@@ -10 +10 @@ discovered_at: "2026-11-10T03:53:00Z"
updated_at: [-"2026-11-11T03:47:20Z"-]{+"2026-12-17T04:34:18Z"+}
@@ -13 +13 @@ run_id: 2026-11-10T0255Z-intel
priority: [-notable-]{+high+}
@@ -15 +15 @@ immediate_action: null
tags: [vulnerabilities, rce, auth-bypass, pre-auth, [-patch-available]-]{+patch-available, actively-exploited, cisa-kev]+}
@@ -28 +28 @@ cves:
    status: [-[patch-available]-]{+[exploited, cisa-kev, patch-available]+}
@@ -39 +39 @@ cves:
… 1616 or 1617, 7.54 PL 710, 7.77 PL 914, 7.93 {+the updated+} PL 401 {+stack kernel+} or [-420,-]{+PL 420 and higher,+} 9.16 PL 111, 9.18 PL 37 (kernel), 9.20 PL 11 …
@@ -48 +48 @@ cves:
… 1616 or 1617, 7.54 PL 710, 7.77 PL 914, 7.93 {+the updated+} PL 401 {+stack kernel+} or [-420,-]{+PL 420 and higher,+} 9.16 PL 111, 9.18 PL 37, 9.20 PL 11 or …
@@ -90,0 +91,12 @@ sources:
  {+- url: "https://www.cisa.gov/news-events/alerts/2026/12/16/cisa-adds-22-known-exploited-vulnerabilities-catalog"+}
{+    publisher: "CISA"+}
{+    date: "2026-12-16"+}
{+    role: corroborating+}
{+  - url: "https://cyber.gc.ca/en/alerts-advisories/sap-security-advisory-november-2026-monthly-rollup-av26-1137"+}
{+    publisher: "Canadian Centre for Cyber Security"+}
{+    date: "2026-11-10"+}
{+    role: corroborating+}
{+  - url: "https://watchtowr.com/intelligence/sap-netweaver-as-abap-and-platform-cve-2026-120017-faq/"+}
{+    publisher: "watchTowr"+}
{+    date: "2026-12-16"+}
{+    role: corroborating+}
@@ -113,0 +126,3 @@ evidence:
  {+- quote: "On December 16, 2026, Cybersecurity and Infrastructure Security Agency (CISA) added CVE-2026-120017 to their Known Exploited Vulnerabilities (KEV) Catalog."+}
{+    publisher: "Canadian Centre for Cyber Security"+}
{+    source_url: "https://cyber.gc.ca/en/alerts-advisories/sap-security-advisory-november-2026-monthly-rollup-av26-1137"+}
@@ -115,2 +130 @@ verification: multi-source
sourcing_note: [->-]
[-  SAP's-]{+"SAP's+} Patch Day page lists the four notes with their CVSS 10.0 [-scores,-]{+scores+} and SAP's CVE records, read through ENISA's vulnerability database, carry the descriptions; the fixed kernel patch [-levels, the exploitation statements-]{+levels+} and the Gateway parameter come from Onapsis, which[-found and-] reported the [-Web Dispatcher, ICM and Gateway flaws and whose tables are not SAP's own,-]{+flaws,+} because SAP's Security Notes need [-an SAP login and were not read.-]{+a login.+} The {+exploitation of the+} SAML2 flaw rests on [-SAP's CVE record alone; its fixed releases are not publicly stated. Onapsis has not observed exploitation-]{+CISA's listing of 2026-12-16, repeated by CCCS and watchTowr,+} and no source reports [-it; NCSC Switzerland lists-]{+exploitation of+} the [-status as unknown.-]{+other three."+}
@@ -127 +141,2 @@ actions:
  - {+"On every ABAP system that runs the SAML2 service provider, preserve the … (44 words, whole in the current state above) … SAP* or other privileged accounts, new users and role or authorization changes."+}
{+  -+} "Apply SAP Security Notes 3778556 and 3778530 to every Web … including the Web Dispatcher embedded in SAP HANA XS) to [-at least the-]{+a+} fixed patch [-levels-]{+level+} Onapsis [-lists,-]{+lists (for 7.93 the updated PL 401 stack kernel or PL 420 and higher), moving kernels out of maintenance to a supported kernel,+} internet-facing Web Dispatchers and Internet Communication Managers first,[-and apply note 3849308 on systems that use the SAML2 service provider,-] because Onapsis gave SAP a working unauthenticated code-execution exploit."
@@ -147,0 +163,8 @@ updates:
  {+- at: "2026-12-17T04:34:18Z"+}
{+    run_id: 2026-12-17T0355Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      CISA added SAP NetWeaver AS ABAP SAML2 authentication bypass CVE-2026-120017 to its Known Exploited+}
{+      Vulnerabilities catalogue on 2026-12-16; watchTowr adds the reachable SAML endpoints and the log+}
{+      checks.+}
{+    fields: [actions, body, cves, evidence, headline, priority, sources, sourcing_note, summary, tags, title]+}
@@ -151 +174 @@ migrated_from: null
… scores CVSS 3.1 10.0, each reachable over the network without [-privileges or user interaction and with changed scope.-]{+privileges.+} In the SAML2 service provider of NetWeaver AS ABAP and …
@@ -153 +176 @@ SAP's November Patch Day of 2026-11-10 fixes four flaws that SAP scores CVSS 3.1
Onapsis, which[-found and-] reported the Web Dispatcher, ICM and Gateway flaws, names the … on the HTTP or HTTPS port with no credentials, and [-"WebSocket-]{+WebSocket+} support is enabled by [-default, whether or not it is used"-]{+default+} ([Onapsis, 2026-11-10](https://onapsis.com/blog/icm2shell-cve-2026-76964-cve-2026-89126-sap-netweaver-web-dispatcher-threat-advisory/)). Onapsis provided SAP a working unauthenticated code-execution [-exploit that runs commands as the system's <sid>adm user,-]{+exploit, and+} a single connection crashes the process on every kernel it tested, and {+as of 2026-11-10+} it [-has-]{+had+} not observed attacks; NCSC Switzerland [-lists-]{+listed+} the exploitation status as unknown ([Onapsis, 2026-11-10](https://onapsis.com/blog/icm2shell-cve-2026-76964-cve-2026-89126-sap-netweaver-web-dispatcher-threat-advisory/); [NCSC Switzerland, 2026-11-10](https://security-hub.ncsc.admin.ch/#/posts/13167)). … ABAP systems on kernel 7.40 or higher and every Web [-Dispatcher, the one in SAP HANA XS included;-]{+Dispatcher;+} AS Java alone and kernel 7.22 are not [-affected,-]{+affected. Onapsis lists fixed patch levels for kernels 7.53 to 9.20+} and {+says out-of-maintenance+} kernels[-out of maintenance-] may get no [-fix. The fixed patch levels are 7.53 PL 1616 or 1617, 7.54 PL 710, 7.77 PL 914, 7.93 PL 401 or 420, 9.16 PL 111, 9.18 PL 37-]{+fix+} and [-9.20 PL 11 or 13-]{+must move to a supported one+} ([Onapsis, 2026-11-10](https://onapsis.com/blog/icm2shell-cve-2026-76964-cve-2026-89126-sap-netweaver-web-dispatcher-threat-advisory/)).
@@ -155 +178 @@ Onapsis, which found and reported the Web Dispatcher, ICM and Gateway flaws, nam
… = 1, and Onapsis lists the minimum patch level for [-each-]{+the kernel releases that need a new+} kernel[-release, for example 7.53 PL 1625 and 7.54 PL 718-] ([Onapsis, 2026-11-10](https://onapsis.com/blog/proxygate-cve-2026-89103-sap-netweaver-gateway-threat-advisory/)).
@@ -157 +180 @@ ProxyGate lets an unauthenticated attacker with network access run operating sys
… flaw applies under certain configurations of the SAML 2.0 service [-provider ([ENISA EUVD, 2026-11-10](https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-120700)).-]{+provider, reached through the SAML Assertion Consumer Service or another ICF service with SAML 2.0 logon enabled ([watchTowr, 2026-12-16](https://watchtowr.com/intelligence/sap-netweaver-as-abap-and-platform-cve-2026-120017-faq/)).+}
@@ -159 +182 @@ ProxyGate lets an unauthenticated attacker with network access run operating sys
… Web Dispatcher HTTP log show whether WebSocket is in use[-before anyone considers disabling it-] ([Onapsis, 2026-11-10](https://onapsis.com/blog/icm2shell-cve-2026-76964-cve-2026-89126-sap-netweaver-web-dispatcher-threat-advisory/)). [-The sources name no indicator for-]{+For+} the SAML2 flaw {+watchTowr checks for bursts of SAML POST requests, metadata downloads followed by SAML requests, logons by DDIC, SAP*+} or [-the Gateway.-]{+other privileged accounts, new users and role changes ([watchTowr, 2026-12-16](https://watchtowr.com/intelligence/sap-netweaver-as-abap-and-platform-cve-2026-120017-faq/)); no cited source names a Gateway indicator.+}
@@ -161 +184 @@ ProxyGate lets an unauthenticated attacker with network access run operating sys
**Defender takeaway:** {+apply note 3849308 now where the SAML2 service provider runs, because CISA lists CVE-2026-120017 as exploited ([CISA, 2026-12-16](https://www.cisa.gov/news-events/alerts/2026/12/16/cisa-adds-22-known-exploited-vulnerabilities-catalog)); then+} patch internet-facing Web Dispatchers and Internet Communication [-Managers first and-]{+Managers,+} every {+other+} application server and Web [-Dispatcher after them,-]{+Dispatcher, and+} set gw/acl_mode_proxy to 1 on every [-Gateway, and apply note 3849308 where the SAML2 service provider runs;-]{+Gateway;+} Onapsis calls the notes the only complete fix.
@@ -165,0 +189,6 @@ SAP's Security Patch Day page of 2026-11-10 lists 35 new notes and four GitHub s

{+## Update — 2026-12-17T04:34:18Z+}

{+CISA added CVE-2026-120017, listed as SAP NetWeaver AS ABAP and ABAP Platform … (65 words, whole in the current state above) … The listing names no actor, victim or date on which exploitation began.+}

{+watchTowr, relaying reports, says the attacker needs no credentials, only network access … (111 words, whole in the current state above) … the affected and fixed releases stay as the November record gives them.+}

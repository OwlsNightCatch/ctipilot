---
schema: 1
kind: vulnerability
title: "Oracle December 2026 Critical Security Patch Update: 27 CVEs at CVSS 9.0 or above are remotely exploitable without authentication"
headline: "Oracle CSPU: 27 CVEs at CVSS 9.0+ need no login; XML DB flaw has a public exploit and is being scanned; Brotli on KEV"
summary: >
  Oracle's Critical Security Patch Update of 2026-12-15 carries 305 patches. Counted from its risk matrices, 31 rows covering 27 CVEs score CVSS 3.1 9.0 or above and are remotely exploitable without authentication, among them Database XML DB, Internet Directory, Managed File Transfer and Forms at 9.8 and Communications Unified Assurance at 10.0. Oracle flags no row as exploited; two rows are the Brotli flaw CVE-2026-111497, which CISA lists as exploited. A public exploit exists for the Database XML DB flaw CVE-2026-127507 (Oracle24Shell); Datadog saw no exploitation as of 2026-12-17, but Lupovis logged scans using it.
discovered_at: "2026-12-16T04:36:30Z"
updated_at: "2026-12-19T04:54:54Z"
event_date: "2026-12-15"
run_id: 2026-12-16T0355Z-intel
priority: high
immediate_action: null
tags: [vulnerabilities, pre-auth, rce, patch-available, poc-public, actively-exploited, cisa-kev]
regions: [global]
sectors: [technology]
entities: ["product:oracle-database-server", "product:oracle-internet-directory", "product:oracle-managed-file-transfer", "product:oracle-forms", "product:oracle-siebel-crm", "product:oracle-communications-unified-assurance", "product:oracle-jd-edwards-enterpriseone-tools", "product:oracle-communications-performance-intelligence-center"]
techniques: [T1190]
affected_products: ["Oracle Database Server", "Oracle Internet Directory", "Oracle Managed File Transfer", "Oracle Forms", "Oracle Siebel CRM", "Oracle Communications Unified Assurance", "Oracle JD Edwards EnterpriseOne Tools", "Oracle Communications Performance Intelligence Center"]
cves:
  - id: CVE-2026-127507
    cvss: "9.8"
    epss: null
    type: null
    vector: zero-click
    auth: pre-auth
    status: [poc-public, patch-available]
    affected: "Oracle Database Server 19.3 to 19.32, 21.3 to 21.24, 23.4.0 to 23.26.3, XML Database component, reachable over HTTPS"
    fixed: "December 2026 Critical Security Patch Update"
  - id: CVE-2026-127448
    cvss: "9.8"
    epss: null
    type: null
    vector: zero-click
    auth: pre-auth
    status: [patch-available]
    affected: "Oracle Internet Directory 12.2.1.4.0, 14.1.2.1.0, OID LDAP Server component, reachable over LDAP"
    fixed: "December 2026 Critical Security Patch Update"
  - id: CVE-2026-127451
    cvss: "9.8"
    epss: null
    type: null
    vector: zero-click
    auth: pre-auth
    status: [patch-available]
    affected: "Oracle Internet Directory 12.2.1.4.0, 14.1.2.1.0, OID LDAP Server component, reachable over LDAP"
    fixed: "December 2026 Critical Security Patch Update"
  - id: CVE-2026-127454
    cvss: "9.8"
    epss: null
    type: null
    vector: zero-click
    auth: pre-auth
    status: [patch-available]
    affected: "Oracle Internet Directory 12.2.1.4.0, 14.1.2.1.0, OID LDAP Server component, reachable over LDAP"
    fixed: "December 2026 Critical Security Patch Update"
  - id: CVE-2026-127463
    cvss: "9.8"
    epss: null
    type: null
    vector: zero-click
    auth: pre-auth
    status: [patch-available]
    affected: "Oracle Internet Directory 12.2.1.4.0, 14.1.2.1.0, OID LDAP Server component, reachable over LDAP"
    fixed: "December 2026 Critical Security Patch Update"
  - id: CVE-2026-127438
    cvss: "9.8"
    epss: null
    type: null
    vector: zero-click
    auth: pre-auth
    status: [patch-available]
    affected: "Oracle Managed File Transfer 12.2.1.4.0, 14.1.2.0.0, MFT Runtime Server component, reachable over SOAP"
    fixed: "December 2026 Critical Security Patch Update"
  - id: CVE-2026-127468
    cvss: "9.8"
    epss: null
    type: null
    vector: zero-click
    auth: pre-auth
    status: [patch-available]
    affected: "Oracle Forms 12.2.1.19.0, 14.1.2.0.0, Forms Services component, reachable over HTTP"
    fixed: "December 2026 Critical Security Patch Update"
  - id: CVE-2026-65905
    cvss: "9.8"
    epss: null
    type: null
    vector: zero-click
    auth: pre-auth
    status: [patch-available]
    affected: "Oracle Siebel CRM 17.0 to 26.10, Application Interface (Apache Tomcat) component, reachable over HTTP"
    fixed: "December 2026 Critical Security Patch Update"
  - id: CVE-2026-47890
    cvss: "9.8"
    epss: null
    type: null
    vector: zero-click
    auth: pre-auth
    status: [patch-available]
    affected: "Oracle Siebel CRM 17.0 to 26.10, Siebel Approval Manager (Spring Framework) component, reachable over HTTP"
    fixed: "December 2026 Critical Security Patch Update"
  - id: CVE-2026-78662
    cvss: "10.0"
    epss: null
    type: null
    vector: zero-click
    auth: pre-auth
    status: [patch-available]
    affected: "Oracle Communications Unified Assurance 6.1.1, 7.0.0, Core (Golang Crypto) component, reachable over SSH"
    fixed: "December 2026 Critical Security Patch Update"
  - id: CVE-2026-111497
    cvss: "9.8"
    epss: null
    type: null
    vector: zero-click
    auth: pre-auth
    status: [exploited, cisa-kev, patch-available]
    affected: "JD Edwards EnterpriseOne Tools 9.2.0.0 to 9.2.26.6 (One-Click Provisioning) and Communications Performance Intelligence Center 10.4.0.4.1 to 10.4.0.4.4, 10.5.0.3.0 (Security), both reachable over HTTP"
    fixed: "December 2026 Critical Security Patch Update"
  - id: CVE-2026-127506
    cvss: "9.9"
    epss: null
    type: null
    vector: zero-click
    auth: post-auth
    status: [patch-available]
    affected: "Oracle Database Server 19.3 to 19.33, 21.3 to 21.24, 23.4.0 to 23.26.4, Oracle Text component, reachable over Oracle Net with Create Session"
    fixed: "December 2026 Critical Security Patch Update"
sources:
  - url: "https://www.oracle.com/security-alerts/cspudec2026.html"
    publisher: "Oracle Critical Security Patch Update Advisory, December 2026 (risk matrices)"
    date: "2026-12-15"
    role: primary
  - url: "https://www.tenable.com/blog/oracle-december-2026-critical-security-patch-update-addresses-281-cves"
    publisher: "Tenable"
    date: "2026-12-15"
    role: corroborating
  - url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
    publisher: "CISA Known Exploited Vulnerabilities catalogue"
    date: "2026-10-27"
    role: corroborating
  - url: "https://www.oracle24shell.com/"
    publisher: "Xint research team (Oracle24Shell)"
    date: "2026-12-16"
    role: corroborating
  - url: "https://censys.com/advisory/cve-2026-127507/"
    publisher: "Censys"
    date: "2026-12-16"
    role: corroborating
  - url: "https://www.tenable.com/blog/oracle24shell-cve-2026-127507-frequently-asked-questions-about-remote-code-execution"
    publisher: "Tenable"
    date: "2026-12-16"
    role: corroborating
  - url: "https://securitylabs.datadoghq.com/articles/oracle24shell-pre-authentication-rce-oracle-database/"
    publisher: "Datadog Security Labs"
    date: "2026-12-18"
    role: corroborating
  - url: "https://advisories.ncsc.nl/advisory?id=NCSC-2026-0570"
    publisher: "NCSC-NL (NCSC-2026-0570)"
    date: "2026-12-16"
    role: corroborating
closed_sources: []
evidence:
  - quote: "A critical vulnerability in Oracle Text component of Oracle Database Server (versions 19.3-19.33, 21.3-21.24, and 23.4.0-23.26.4) allows low-privileged attackers with Create Session privilege and network access to fully compromise the component, rated CVSS 3.1 9.9."
    publisher: "NCSC-NL (NCSC-2026-0570)"
    source_url: "https://advisories.ncsc.nl/advisory?id=NCSC-2026-0570"
  - quote: "This Critical Security Patch Update contains 305 new security patches across the product families listed below."
    publisher: "Oracle"
    source_url: "https://www.oracle.com/security-alerts/cspudec2026.html"
  - quote: "The December 2026 Critical Security Patch Update (CSPU) contains fixes for 281 unique CVEs in 305 security updates"
    publisher: "Tenable"
    source_url: "https://www.tenable.com/blog/oracle-december-2026-critical-security-patch-update-addresses-281-cves"
  - quote: "Google Brotli Unchecked Return Value Vulnerability"
    publisher: "CISA Known Exploited Vulnerabilities catalogue"
    source_url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
  - quote: "No exploitation in the wild has been reported as of December 16, 2026."
    publisher: "Censys"
    source_url: "https://censys.com/advisory/cve-2026-127507/"
  - quote: "As of December 17, 2026, Datadog Security Research has not observed exploitation in the wild, and none has been publicly reported. However, scanning has started."
    publisher: "Datadog Security Labs"
    source_url: "https://securitylabs.datadoghq.com/articles/oracle24shell-pre-authentication-rce-oracle-database/"
verification: single-source
sourcing_note: "Oracle is the disclosing vendor and its risk matrices carry every row, from which the counts of 31 rows and 27 CVEs are tallied, and its page states no exploitation beyond a generic note; the only exploitation claimed is CISA's listing of the Brotli flaw CVE-2026-111497. The Database XML DB mechanism comes from its discoverer Xint, whom Censys relays, and Censys notes no reported exploitation of that flaw as of 2026-12-16; Datadog independently reproduced the command execution, saw none as of 2026-12-17 and relays Lupovis for the scanning."
confidence: high
references: ["2026-11-07/cve-2026-111497-brotli-desigo-cc-mitel-openscape-cisco-duo", "2026-10-24/cve-2026-111497-node2shell-brotli-decoder-rce-nodejs-pypi", "2026-10-26/cve-2026-111497-microsoft-net-oob-update-brotli-sockets-fix", "2026-11-18/oracle-november-2026-cspu-56-unauthenticated-critical-rows"]
deep_dive: false
deep_dive_category: null
org_triage: null
classification:
  reliability: A
  credibility: 2
watchlist_hit: false
actions:
  - "Apply the December 2026 Critical Security Patch Update to every Oracle Database on 19.3 to 19.32, 21.3 to 21.24 or 23.4.0 to 23.26.3 (19.33 and 23.26.4 are fixed for CVE-2026-127507 only and still need the update, as does 21.x), and until then allow only trusted clients to reach the database host on any port, because the listener can hand connections to XDB on other ports, and remove the unused XDB entry from the `DISPATCHERS` parameter, because a public exploit exists for CVE-2026-127507 and scanning with it has started."
updates:
  - at: "2026-12-17T04:37:47Z"
    run_id: 2026-12-17T0355Z-intel
    type: update
    summary: >
      Xint, the discoverer of the Database XML DB flaw CVE-2026-127507, published its write-up as
      Oracle24Shell on 2026-12-16; Censys notes a third-party exploit on GitHub and no reported
      exploitation as of that date.
    fields: [actions, body, cves, evidence, headline, priority, sources, sourcing_note, summary, tags]
  - at: "2026-12-19T04:54:54Z"
    run_id: 2026-12-19T0355Z-intel
    type: update
    summary: >
      Datadog Security Research independently reproduced pre-login command execution as the `oracle`
      operating-system user through the Database XML DB flaw CVE-2026-127507 and saw no exploitation as of
      2026-12-17, but Lupovis reports scanning with the public exploit has started.
    fields: [actions, body, evidence, headline, sources, sourcing_note, summary]
  - at: "2026-12-26T04:32:06Z"
    run_id: 2026-12-26T0355Z-intel
    type: improvement
    internal: true
    summary: >
      Added the CVE record for CVE-2026-127506 (Oracle Text, CVSS 9.9, needs Create Session), which the
      analysis already named, with the NCSC-NL advisory that describes it.
    fields: [cves, sources, evidence]
migrated_from: null
---

Oracle's Critical Security Patch Update of 2026-12-15 carries 305 new patches ([Oracle, 2026-12-15](https://www.oracle.com/security-alerts/cspudec2026.html)); Tenable counts 281 unique CVEs in them ([Tenable, 2026-12-15](https://www.tenable.com/blog/oracle-december-2026-critical-security-patch-update-addresses-281-cves)). Its risk matrices mark 31 rows, covering 27 CVEs, as remotely exploitable without authentication at CVSS 3.1 9.0 or above ([Oracle, 2026-12-15](https://www.oracle.com/security-alerts/cspudec2026.html)). Seven of them, at 9.8, sit in four network-reachable Oracle middleware and database components: Database XML DB over HTTPS (CVE-2026-127507; 19.3 to 19.32, 21.3 to 21.24, 23.4.0 to 23.26.3), the Internet Directory LDAP server (CVE-2026-127448, CVE-2026-127451, CVE-2026-127454, CVE-2026-127463), the Managed File Transfer runtime server over SOAP (CVE-2026-127438) and Forms Services over HTTP (CVE-2026-127468) ([Oracle, 2026-12-15](https://www.oracle.com/security-alerts/cspudec2026.html)). Siebel CRM 17.0 to 26.10 has two more over HTTP (CVE-2026-65905 in the Application Interface, CVE-2026-47890 in Siebel Approval Manager), and Communications Unified Assurance 6.1.1 and 7.0.0 has one at 10.0 with changed scope in its bundled Golang crypto component over SSH (CVE-2026-78662) ([Oracle, 2026-12-15](https://www.oracle.com/security-alerts/cspudec2026.html)). The Brotli flaw CVE-2026-111497 is fixed in JD Edwards EnterpriseOne Tools and Communications Performance Intelligence Center rows at 9.8 ([Oracle, 2026-12-15](https://www.oracle.com/security-alerts/cspudec2026.html)); CISA has listed it as exploited since 2026-10-27 ([CISA, 2026-10-27](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json)). The other 19 rows sit at 9.1 to 9.8 and are mostly third-party components bundled in Oracle products: a Linux kernel TCP/IP flaw (CVE-2026-98432) in Session Border Controller, EAGLE Application Processor, Operations Monitor and Performance Intelligence Center, nine more Communications Unified Assurance rows, and rows in Utilities Framework, Business Intelligence Enterprise Edition, Management Cloud Engine, ASAP and Network Analytics Data Director, where the ASAP and Network Analytics Data Director rows are labelled only Security and the Business Intelligence Enterprise Edition row BI Platform Security ([Oracle, 2026-12-15](https://www.oracle.com/security-alerts/cspudec2026.html)).

Oracle's page carries only its standing note that it periodically receives reports of attempts to exploit vulnerabilities it has already patched, and flags no December row as exploited ([Oracle, 2026-12-15](https://www.oracle.com/security-alerts/cspudec2026.html)). Further rows at 9.0 to 9.9 are not remotely exploitable without authentication ([Oracle, 2026-12-15](https://www.oracle.com/security-alerts/cspudec2026.html)). The Oracle Database XML DB row credits Xint working with Trend Micro's Zero Day Initiative ([Oracle, 2026-12-15](https://www.oracle.com/security-alerts/cspudec2026.html)).

**Exposure:** Database XML DB listeners, Internet Directory LDAP, Managed File Transfer SOAP, Forms Services and Siebel HTTP endpoints, and Unified Assurance SSH, on the listed versions, that an untrusted network can reach; the Brotli rows matter wherever JD Edwards Tools or Performance Intelligence Center is deployed.

**Detection:** LDAP, SOAP and HTTPS access logs on Internet Directory, Managed File Transfer and the Database XML DB HTTP listener for unauthenticated requests from outside the administration network; for Database XML DB also compare Oracle Net listener connections with host process records for unexpected commands run by the `oracle` account, since database login records cannot rule out compromise by a flaw that runs before authentication ([Censys, 2026-12-16](https://censys.com/advisory/cve-2026-127507/)); listener logs showing `PRESENTATION=HTTP` or an `XDB` service name from unexpected sources, ORA-07445 core dumps in `qmh_error()` and `found dead shared server` lines indicate attempts ([Datadog, 2026-12-18](https://securitylabs.datadoghq.com/articles/oracle24shell-pre-authentication-rce-oracle-database/)).

**Defender takeaway:** patch JD Edwards Tools and Performance Intelligence Center first because CISA lists their Brotli flaw as exploited, then the pre-authentication rows on internet-reachable Database, Internet Directory, Managed File Transfer, Forms and Siebel instances, and take those listeners off untrusted networks; Oracle names no per-flaw workaround; where patching waits, Datadog advises allowing only trusted clients to reach the database host on any port, since the listener can hand connections to XDB on other ports, and, if nothing uses XDB, removing its entry from `DISPATCHERS` ([Datadog, 2026-12-18](https://securitylabs.datadoghq.com/articles/oracle24shell-pre-authentication-rce-oracle-database/)).

## Update — 2026-12-17T04:37:47Z

Xint, whose researcher found the Database XML DB flaw CVE-2026-127507 and reported it through the Zero Day Initiative, published the mechanism under the name Oracle24Shell, and Censys relays it as an out-of-bounds write in how XDB parses a malformed HTTP `Authorization` header, reached through the Oracle Net listener on TCP/1521 using an HTTP presentation and the database's XDB service ([Censys, 2026-12-16](https://censys.com/advisory/cve-2026-127507/)). Xint says an unauthenticated remote user who sends the header triggers the write, and on 23.26.3 can run commands as the `oracle` operating-system account without any database account or password ([Xint, 2026-12-16](https://www.oracle24shell.com/)). The attacker must know the database name, and Xint notes that the default for Oracle Database Free is `FREEXDB` ([Censys, 2026-12-16](https://censys.com/advisory/cve-2026-127507/)).

Xint lists 19.33 or later and 23.26.4 or later as fixed and the December 2026 update for 21.x ([Xint, 2026-12-16](https://www.oracle24shell.com/)); Censys adds that 19.33 and 23.26.4 remain affected by CVE-2026-127506 in the same advisory, so the full patch update applies ([Censys, 2026-12-16](https://censys.com/advisory/cve-2026-127507/)). Censys notes no reported exploitation in the wild as of 2026-12-16 and a third-party exploit posted to GitHub the same day, built for Oracle Database Free 23.26.3 on Linux x86-64 and needing rework for other builds; Tenable says it has not verified that repository ([Censys, 2026-12-16](https://censys.com/advisory/cve-2026-127507/); [Tenable, 2026-12-16](https://www.tenable.com/blog/oracle24shell-cve-2026-127507-frequently-asked-questions-about-remote-code-execution)).

## Update — 2026-12-19T04:54:54Z

Datadog Security Research independently confirmed that CVE-2026-127507 runs commands as the `oracle` operating-system user, before any database login, on a default Oracle Database Free 23.26.3.0.0 installation, and traces it to a 16-bit integer underflow in `qmhParseAuth`, the XDB function that parses HTTP Authorization headers: a malformed header makes the parser compute a username length of -1, which wraps to 65,535 and produces an out-of-bounds write ([Datadog, 2026-12-18](https://securitylabs.datadoghq.com/articles/oracle24shell-pre-authentication-rce-oracle-database/)). It lists 19c 19.3 to 19.32, 21c 21.3 to 21.24 and 23ai 23.4.0 to 23.26.3 as affected, fixed in 19.33, the December 2026 update and 23.26.4, and calls pre-19c releases unassessed by Oracle ([Datadog, 2026-12-18](https://securitylabs.datadoghq.com/articles/oracle24shell-pre-authentication-rce-oracle-database/)).

As of 2026-12-17 Datadog has not observed exploitation and none has been publicly reported, but scanning has started: Lupovis logged probes using the public exploit about ten hours after it was posted on GitHub, including from infrastructure tied to the NemesIIS campaign, and none went past the vulnerability check ([Datadog, 2026-12-18](https://securitylabs.datadoghq.com/articles/oracle24shell-pre-authentication-rce-oracle-database/)). Datadog notes ordinary SQL*Net clients never ask for the HTTP presentation, so connect data with `PRESENTATION=HTTP` or a service name ending in `XDB` from unexpected sources is the first sign, and each exploit attempt, successful or not, crashes a worker process with an ORA-07445 core dump in `qmh_error()` followed by a `found dead shared server` line ([Datadog, 2026-12-18](https://securitylabs.datadoghq.com/articles/oracle24shell-pre-authentication-rce-oracle-database/)). On 2026-12-16 Censys counted about 38,800 hosts with an internet-reachable Oracle Net listener, about 5,800 of them reporting 19c or 21c; that measures listener exposure, and the number of vulnerable systems is unknown ([Datadog, 2026-12-18](https://securitylabs.datadoghq.com/articles/oracle24shell-pre-authentication-rce-oracle-database/)).

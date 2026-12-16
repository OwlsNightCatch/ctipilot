---
schema: 1
kind: vulnerability
title: "Oracle December 2026 Critical Security Patch Update: 27 CVEs at CVSS 9.0 or above are remotely exploitable without authentication"
headline: "Oracle CSPU: 27 CVEs at CVSS 9.0+ need no login, in XML DB, OID, MFT, Forms, Siebel; Brotli flaw on KEV"
summary: >
  Oracle's Critical Security Patch Update of 2026-12-15 carries 305 patches. Counted from its risk matrices, 31 rows covering 27 CVEs score CVSS 3.1 9.0 or above and are remotely exploitable without authentication, among them Database XML DB, Internet Directory, Managed File Transfer and Forms at 9.8 and Communications Unified Assurance at 10.0. Oracle flags no row as exploited; two rows are the Brotli flaw CVE-2026-111497, which CISA lists as exploited.
discovered_at: "2026-12-16T04:36:30Z"
updated_at: null
event_date: "2026-12-15"
run_id: 2026-12-16T0355Z-intel
priority: notable
immediate_action: null
tags: [vulnerabilities, pre-auth, rce, patch-available, actively-exploited, cisa-kev]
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
    status: [patch-available]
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
closed_sources: []
evidence:
  - quote: "This Critical Security Patch Update contains 305 new security patches across the product families listed below."
    publisher: "Oracle"
    source_url: "https://www.oracle.com/security-alerts/cspudec2026.html"
  - quote: "The December 2026 Critical Security Patch Update (CSPU) contains fixes for 281 unique CVEs in 305 security updates"
    publisher: "Tenable"
    source_url: "https://www.tenable.com/blog/oracle-december-2026-critical-security-patch-update-addresses-281-cves"
  - quote: "Google Brotli Unchecked Return Value Vulnerability"
    publisher: "CISA Known Exploited Vulnerabilities catalogue"
    source_url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
verification: single-source
sourcing_note: >
  Oracle is the disclosing vendor and its risk matrices carry every row; the counts of 31 rows and 27 CVEs are tallied from the matrices' own columns (CVSS 3.1 score, remote exploit without authentication, privileges required), and Oracle's page has no per-CVE exploitation statement beyond a generic note on attacks against already-patched flaws. The only exploitation claimed here is CISA's listing of the Brotli flaw CVE-2026-111497.
confidence: high
references: ["2026-11-07/cve-2026-111497-brotli-desigo-cc-mitel-openscape-cisco-duo", "2026-10-24/cve-2026-111497-node2shell-brotli-decoder-rce-nodejs-pypi", "2026-10-26/cve-2026-111497-microsoft-net-oob-update-brotli-sockets-fix", "2026-11-18/oracle-november-2026-cspu-56-unauthenticated-critical-rows"]
deep_dive: false
deep_dive_category: null
org_triage: null
classification:
  reliability: A
  credibility: 2
watchlist_hit: false
actions: []
updates: []
migrated_from: null
---

Oracle's Critical Security Patch Update of 2026-12-15 carries 305 new patches ([Oracle, 2026-12-15](https://www.oracle.com/security-alerts/cspudec2026.html)); Tenable counts 281 unique CVEs in them ([Tenable, 2026-12-15](https://www.tenable.com/blog/oracle-december-2026-critical-security-patch-update-addresses-281-cves)). Its risk matrices mark 31 rows, covering 27 CVEs, as remotely exploitable without authentication at CVSS 3.1 9.0 or above ([Oracle, 2026-12-15](https://www.oracle.com/security-alerts/cspudec2026.html)). Seven of them, at 9.8, sit in four network-reachable Oracle middleware and database components: Database XML DB over HTTPS (CVE-2026-127507; 19.3 to 19.32, 21.3 to 21.24, 23.4.0 to 23.26.3), the Internet Directory LDAP server (CVE-2026-127448, CVE-2026-127451, CVE-2026-127454, CVE-2026-127463), the Managed File Transfer runtime server over SOAP (CVE-2026-127438) and Forms Services over HTTP (CVE-2026-127468) ([Oracle, 2026-12-15](https://www.oracle.com/security-alerts/cspudec2026.html)). Siebel CRM 17.0 to 26.10 has two more over HTTP (CVE-2026-65905 in the Application Interface, CVE-2026-47890 in Siebel Approval Manager), and Communications Unified Assurance 6.1.1 and 7.0.0 has one at 10.0 with changed scope in its bundled Golang crypto component over SSH (CVE-2026-78662) ([Oracle, 2026-12-15](https://www.oracle.com/security-alerts/cspudec2026.html)). The Brotli flaw CVE-2026-111497 is fixed in JD Edwards EnterpriseOne Tools and Communications Performance Intelligence Center rows at 9.8 ([Oracle, 2026-12-15](https://www.oracle.com/security-alerts/cspudec2026.html)); CISA has listed it as exploited since 2026-10-27 ([CISA, 2026-10-27](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json)). The other 19 rows sit at 9.1 to 9.8 and are mostly third-party components bundled in Oracle products: a Linux kernel TCP/IP flaw (CVE-2026-98432) in Session Border Controller, EAGLE Application Processor, Operations Monitor and Performance Intelligence Center, nine more Communications Unified Assurance rows, and rows in Utilities Framework, Business Intelligence Enterprise Edition, Management Cloud Engine, ASAP and Network Analytics Data Director, where the ASAP and Network Analytics Data Director rows are labelled only Security and the Business Intelligence Enterprise Edition row BI Platform Security ([Oracle, 2026-12-15](https://www.oracle.com/security-alerts/cspudec2026.html)).

Oracle's page carries only its standing note that it periodically receives reports of attempts to exploit vulnerabilities it has already patched, and flags no December row as exploited ([Oracle, 2026-12-15](https://www.oracle.com/security-alerts/cspudec2026.html)). Further rows at 9.0 to 9.9 are not remotely exploitable without authentication ([Oracle, 2026-12-15](https://www.oracle.com/security-alerts/cspudec2026.html)). The Oracle Database XML DB row credits Xint working with Trend Micro's Zero Day Initiative ([Oracle, 2026-12-15](https://www.oracle.com/security-alerts/cspudec2026.html)).

**Exposure:** Database XML DB listeners, Internet Directory LDAP, Managed File Transfer SOAP, Forms Services and Siebel HTTP endpoints, and Unified Assurance SSH, on the listed versions, that an untrusted network can reach; the Brotli rows matter wherever JD Edwards Tools or Performance Intelligence Center is deployed.

**Detection:** LDAP, SOAP and HTTPS access logs on Internet Directory, Managed File Transfer and the Database XML DB HTTP listener for unauthenticated requests from outside the administration network.

**Defender takeaway:** patch JD Edwards Tools and Performance Intelligence Center first because CISA lists their Brotli flaw as exploited, then the pre-authentication rows on internet-reachable Database, Internet Directory, Managed File Transfer, Forms and Siebel instances, and take those listeners off untrusted networks until patched; Oracle names no per-flaw workaround.

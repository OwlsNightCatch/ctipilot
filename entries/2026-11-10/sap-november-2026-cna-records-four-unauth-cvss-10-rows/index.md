---
schema: 1
kind: vulnerability
title: "SAP NetWeaver AS ABAP CVE-2026-120017, a CVSS 10.0 SAML2 authentication bypass, is in CISA's KEV catalogue; three more CVSS 10.0 flaws fixed in November 2026"
headline: "SAP: CISA lists SAML2 bypass CVE-2026-120017 as exploited; three more unauthenticated CVSS 10.0 flaws"
summary: >
  SAP's Patch Day of 2026-11-10 fixes four flaws it scores CVSS 3.1 10.0, reachable over the network without privileges: a SAML2 authentication bypass in NetWeaver AS ABAP and the ABAP Platform (CVE-2026-120017) and three flaws in the Web Dispatcher, ICM and Gateway that Onapsis names ICM2SHELL and ProxyGate.
  CISA added CVE-2026-120017 to its Known Exploited Vulnerabilities catalogue on 2026-12-16 and names no actor or victim; as of 2026-11-10 Onapsis had seen no attacks on ICM2SHELL or ProxyGate. Fixes: SAP Security Notes 3849308, 3778556, 3778530 and 3798345; on most kernel releases the ProxyGate fix also needs gw/acl_mode_proxy set to 1.
discovered_at: "2026-11-10T03:53:00Z"
updated_at: "2026-12-17T04:34:18Z"
event_date: "2026-11-10"
run_id: 2026-11-10T0255Z-intel
priority: high
immediate_action: null
tags: [vulnerabilities, rce, auth-bypass, pre-auth, patch-available, actively-exploited, cisa-kev]
regions: [global]
sectors: []
entities: ["product:sap-netweaver-as-abap", "product:sap-abap-platform", "product:sap-web-dispatcher", "product:sap-gateway", "product:sap-kernel"]
techniques: [T1190, T1078]
affected_products: ["SAP NetWeaver AS ABAP", "SAP ABAP Platform", "SAP Web Dispatcher", "SAP Gateway", "SAP Kernel"]
cves:
  - id: CVE-2026-120017
    cvss: "10.0"
    epss: null
    type: auth-bypass
    vector: zero-click
    auth: pre-auth
    status: [exploited, cisa-kev, patch-available]
    affected: "SAP NetWeaver AS ABAP and ABAP Platform (SAML2 Service Provider), under certain configurations: SAP_BASIS 702, 731, 740, 750 to 758, 816, 920, 921, 922"
    fixed: "SAP Security Note 3849308 (login required; fixed releases not publicly stated)"
  - id: CVE-2026-89126
    cvss: "10.0"
    epss: null
    type: rce
    vector: zero-click
    auth: pre-auth
    status: [patch-available]
    affected: "SAP Web Dispatcher: WEBDISP 7.53, 7.54, 7.77, 7.93, 9.16, KERNEL 7.53, 7.54, 7.77, 7.93, 9.16, 9.18, 9.20, KRNL64UC 7.53, HDB 2.00, XS_ADVANCED_RUNTIME 1.00, SAP_EXTENDED_APP_SERVICES 1"
    fixed: "SAP Security Note 3778556; kernel and Web Dispatcher patch levels per Onapsis: 7.53 PL 1616 or 1617, 7.54 PL 710, 7.77 PL 914, 7.93 the updated PL 401 stack kernel or PL 420 and higher, 9.16 PL 111, 9.18 PL 37 (kernel), 9.20 PL 11 or 13 (kernel); SAP HANA 2.00 and XS Advanced Web Dispatchers per the Onapsis table"
  - id: CVE-2026-76964
    cvss: "10.0"
    epss: null
    type: rce
    vector: zero-click
    auth: pre-auth
    status: [patch-available]
    affected: "SAP NetWeaver AS ABAP (Internet Communication Manager): KRNL64UC 7.53, KERNEL 7.53, 7.54, 7.77, 7.93, 9.16, 9.18, 9.20"
    fixed: "SAP Security Note 3778530; kernel patch levels per Onapsis: 7.53 PL 1616 or 1617, 7.54 PL 710, 7.77 PL 914, 7.93 the updated PL 401 stack kernel or PL 420 and higher, 9.16 PL 111, 9.18 PL 37, 9.20 PL 11 or 13"
  - id: CVE-2026-89103
    cvss: "10.0"
    epss: null
    type: rce
    vector: zero-click
    auth: pre-auth
    status: [patch-available]
    affected: "SAP Gateway: KRNL64NUC 7.22, 7.22EXT, KRNL64UC 7.22, 7.22EXT, 7.53, 8.04, KERNEL 7.22, 7.53, 7.54, 7.77, 7.93, 8.04, 9.16, 9.20, 9.21"
    fixed: "SAP Security Note 3798345 plus the profile parameter gw/acl_mode_proxy = 1 on most releases; minimum kernel patch levels per Onapsis: 7.22 EXT, EX2 and EX3 PL 1612, 7.53 PL 1625, 7.54 PL 718, 7.77 PL 915, 8.04 PL 244, 9.20 PL 16, 9.21 PL 4"
sources:
  - url: "https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-120700"
    publisher: "SAP CNA record CVE-2026-120017, via ENISA EUVD"
    date: "2026-11-10"
    role: primary
  - url: "https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-120674"
    publisher: "SAP CNA record CVE-2026-89126, via ENISA EUVD"
    date: "2026-11-10"
    role: primary
  - url: "https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-120656"
    publisher: "SAP CNA record CVE-2026-76964, via ENISA EUVD"
    date: "2026-11-10"
    role: primary
  - url: "https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-120662"
    publisher: "SAP CNA record CVE-2026-89103, via ENISA EUVD"
    date: "2026-11-10"
    role: primary
  - url: "https://support.sap.com/en/my-support/knowledge-base/security-notes-news/november-2026.html"
    publisher: "SAP (Security Patch Day, November 2026)"
    date: "2026-11-10"
    role: primary
  - url: "https://onapsis.com/blog/icm2shell-cve-2026-76964-cve-2026-89126-sap-netweaver-web-dispatcher-threat-advisory/"
    publisher: "Onapsis Research Labs (ICM2SHELL)"
    date: "2026-11-10"
    role: corroborating
  - url: "https://onapsis.com/blog/proxygate-cve-2026-89103-sap-netweaver-gateway-threat-advisory/"
    publisher: "Onapsis Research Labs (ProxyGate)"
    date: "2026-11-10"
    role: corroborating
  - url: "https://security-hub.ncsc.admin.ch/#/posts/13167"
    publisher: "NCSC Switzerland (Cyber Security Hub post 13167)"
    date: "2026-11-10"
    role: corroborating
  - url: "https://www.cisa.gov/news-events/alerts/2026/12/16/cisa-adds-22-known-exploited-vulnerabilities-catalog"
    publisher: "CISA"
    date: "2026-12-16"
    role: corroborating
  - url: "https://cyber.gc.ca/en/alerts-advisories/sap-security-advisory-november-2026-monthly-rollup-av26-1137"
    publisher: "Canadian Centre for Cyber Security"
    date: "2026-11-10"
    role: corroborating
  - url: "https://watchtowr.com/intelligence/sap-netweaver-as-abap-and-platform-cve-2026-120017-faq/"
    publisher: "watchTowr"
    date: "2026-12-16"
    role: corroborating
closed_sources: []
evidence:
  - quote: "An unauthenticated attacker could submit specially crafted data to bypass authentication and impersonate arbitrary users, including privileged accounts."
    publisher: "SAP CNA record CVE-2026-120017, via ENISA EUVD"
    source_url: "https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-120700"
  - quote: "An unauthenticated attacker could send specially crafted network traffic to trigger a memory corruption condition in the affected functionality."
    publisher: "SAP CNA record CVE-2026-89126, via ENISA EUVD"
    source_url: "https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-120674"
  - quote: "SAP Gateway activates the default Access Control List with high privileges allowing categorization of external attacker as internal application server."
    publisher: "SAP CNA record CVE-2026-89103, via ENISA EUVD"
    source_url: "https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-120662"
  - quote: "The Onapsis Research Labs provided SAP a working exploit that achieves full, unauthenticated remote code execution end to end"
    publisher: "Onapsis Research Labs"
    source_url: "https://onapsis.com/blog/icm2shell-cve-2026-76964-cve-2026-89126-sap-netweaver-web-dispatcher-threat-advisory/"
  - quote: "WebSocket support is enabled by default, whether or not it is used, and SAP S/4HANA systems even ship with ICF services that accept WebSocket connections without authentication."
    publisher: "Onapsis Research Labs"
    source_url: "https://onapsis.com/blog/icm2shell-cve-2026-76964-cve-2026-89126-sap-netweaver-web-dispatcher-threat-advisory/"
  - quote: "neither a version check nor patching alone tells you whether you are safe"
    publisher: "Onapsis Research Labs"
    source_url: "https://onapsis.com/blog/proxygate-cve-2026-89103-sap-netweaver-gateway-threat-advisory/"
  - quote: "As of the date of this publication, the Onapsis Research Labs have not observed active in-the-wild exploitation of this vulnerability."
    publisher: "Onapsis Research Labs"
    source_url: "https://onapsis.com/blog/proxygate-cve-2026-89103-sap-netweaver-gateway-threat-advisory/"
  - quote: "On December 16, 2026, Cybersecurity and Infrastructure Security Agency (CISA) added CVE-2026-120017 to their Known Exploited Vulnerabilities (KEV) Catalog."
    publisher: "Canadian Centre for Cyber Security"
    source_url: "https://cyber.gc.ca/en/alerts-advisories/sap-security-advisory-november-2026-monthly-rollup-av26-1137"
verification: multi-source
sourcing_note: "SAP's Patch Day page lists the four notes with their CVSS 10.0 scores and SAP's CVE records, read through ENISA's vulnerability database, carry the descriptions; the fixed kernel patch levels and the Gateway parameter come from Onapsis, because SAP's Security Notes need a login. The exploitation of the SAML2 flaw rests on CISA's listing of 2026-12-16, repeated by CCCS and watchTowr, and no source reports exploitation of the other three."
confidence: high
references: []
deep_dive: false
deep_dive_category: null
org_triage: null
classification:
  reliability: A
  credibility: 2
watchlist_hit: false
actions:
  - "On every ABAP system that runs the SAML2 service provider, preserve the audit logs, apply SAP Security Note 3849308 now because CISA lists CVE-2026-120017 as exploited, then check for logons by DDIC, SAP* or other privileged accounts, new users and role or authorization changes."
  - "Apply SAP Security Notes 3778556 and 3778530 to every Web Dispatcher and every ABAP application server (kernel 7.40 or higher, including the Web Dispatcher embedded in SAP HANA XS) to a fixed patch level Onapsis lists (for 7.93 the updated PL 401 stack kernel or PL 420 and higher), moving kernels out of maintenance to a supported kernel, internet-facing Web Dispatchers and Internet Communication Managers first, because Onapsis gave SAP a working unauthenticated code-execution exploit."
  - "On every SAP Gateway apply note 3798345 together with gw/acl_mode_proxy = 1 and a restrictive prxyinfo file, because Onapsis says a version check or the kernel patch alone does not show whether the Gateway is safe."
updates:
  - at: "2026-11-11T03:47:20Z"
    run_id: 2026-11-11T0256Z-intel
    type: update
    summary: >
      SAP's Patch Day page of 2026-11-10 is published and Onapsis, which found the Web Dispatcher, ICM and
      Gateway flaws, supplies the fixed kernel patch levels, the Gateway parameter gw/acl_mode_proxy = 1
      and the statement that it gave SAP a working unauthenticated exploit for the Web Dispatcher and ICM
      pair and has seen no attacks, replacing the entry's earlier statement that fixed releases were not
      public.
    fields: [title, headline, summary, cves, sources, evidence, verification, sourcing_note, confidence, actions, body]
  - at: "2026-11-15T15:01:24Z"
    run_id: 2026-11-15T1407Z-audit
    type: improvement
    internal: true
    summary: >
      The affected component lists for CVE-2026-89126 and CVE-2026-89103 now reproduce SAP's Patch Day
      table in full (further KERNEL and KRNL64UC releases).
    fields: [cves]
  - at: "2026-12-17T04:34:18Z"
    run_id: 2026-12-17T0355Z-intel
    type: update
    summary: >
      CISA added SAP NetWeaver AS ABAP SAML2 authentication bypass CVE-2026-120017 to its Known Exploited
      Vulnerabilities catalogue on 2026-12-16; watchTowr adds the reachable SAML endpoints and the log
      checks.
    fields: [actions, body, cves, evidence, headline, priority, sources, sourcing_note, summary, tags, title]
migrated_from: null
---

SAP's November Patch Day of 2026-11-10 fixes four flaws that SAP scores CVSS 3.1 10.0, each reachable over the network without privileges. In the SAML2 service provider of NetWeaver AS ABAP and the ABAP Platform, an unauthenticated attacker could submit crafted data, under certain configurations, to bypass authentication and impersonate arbitrary users, privileged accounts included (CVE-2026-120017, note 3849308) ([ENISA EUVD, 2026-11-10](https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-120700)). SAP Web Dispatcher and the Internet Communication Manager of NetWeaver AS ABAP share a memory corruption that could allow arbitrary code execution (CVE-2026-89126, note 3778556; CVE-2026-76964, note 3778530) ([ENISA EUVD, 2026-11-10](https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-120674); [ENISA EUVD, 2026-11-10](https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-120656)), and SAP Gateway activates its default access control list with high privileges, so an external attacker is treated as an internal application server (CVE-2026-89103, note 3798345) ([ENISA EUVD, 2026-11-10](https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-120662)).

Onapsis, which reported the Web Dispatcher, ICM and Gateway flaws, names the first pair ICM2SHELL: a memory corruption in the shared kernel code that reassembles fragmented WebSocket messages, reachable on the HTTP or HTTPS port with no credentials, and WebSocket support is enabled by default ([Onapsis, 2026-11-10](https://onapsis.com/blog/icm2shell-cve-2026-76964-cve-2026-89126-sap-netweaver-web-dispatcher-threat-advisory/)). Onapsis provided SAP a working unauthenticated code-execution exploit, and a single connection crashes the process on every kernel it tested, and as of 2026-11-10 it had not observed attacks; NCSC Switzerland listed the exploitation status as unknown ([Onapsis, 2026-11-10](https://onapsis.com/blog/icm2shell-cve-2026-76964-cve-2026-89126-sap-netweaver-web-dispatcher-threat-advisory/); [NCSC Switzerland, 2026-11-10](https://security-hub.ncsc.admin.ch/#/posts/13167)). It affects ABAP systems on kernel 7.40 or higher and every Web Dispatcher; AS Java alone and kernel 7.22 are not affected. Onapsis lists fixed patch levels for kernels 7.53 to 9.20 and says out-of-maintenance kernels may get no fix and must move to a supported one ([Onapsis, 2026-11-10](https://onapsis.com/blog/icm2shell-cve-2026-76964-cve-2026-89126-sap-netweaver-web-dispatcher-threat-advisory/)).

ProxyGate lets an unauthenticated attacker with network access run operating system commands as `<sid>adm` on the Gateway, and its exploitability depends on the proxy access list: a permissive prxyinfo file, or none with gw/acl_mode_proxy at its default of 0, leaves the system exposed, so "neither a version check nor patching alone tells you whether you are safe"; on most releases SAP's fix combines the kernel patch with gw/acl_mode_proxy = 1, and Onapsis lists the minimum patch level for the kernel releases that need a new kernel ([Onapsis, 2026-11-10](https://onapsis.com/blog/proxygate-cve-2026-89103-sap-netweaver-gateway-threat-advisory/)).

**Exposure:** a system that runs one of the components and lets an untrusted network reach its Web Dispatcher, Internet Communication Manager, Gateway or SAML2 endpoint; the SAML2 flaw applies under certain configurations of the SAML 2.0 service provider, reached through the SAML Assertion Consumer Service or another ICF service with SAML 2.0 logon enabled ([watchTowr, 2026-12-16](https://watchtowr.com/intelligence/sap-netweaver-as-abap-and-platform-cve-2026-120017-faq/)).

**Detection:** Onapsis expects every exploitation attempt against ICM2SHELL to crash the ICM or Web Dispatcher at least once, so unexpected restarts of either process outside maintenance deserve investigation; requests with status 101 in the ICM or Web Dispatcher HTTP log show whether WebSocket is in use ([Onapsis, 2026-11-10](https://onapsis.com/blog/icm2shell-cve-2026-76964-cve-2026-89126-sap-netweaver-web-dispatcher-threat-advisory/)). For the SAML2 flaw watchTowr checks for bursts of SAML POST requests, metadata downloads followed by SAML requests, logons by DDIC, SAP* or other privileged accounts, new users and role changes ([watchTowr, 2026-12-16](https://watchtowr.com/intelligence/sap-netweaver-as-abap-and-platform-cve-2026-120017-faq/)); no cited source names a Gateway indicator.

**Defender takeaway:** apply note 3849308 now where the SAML2 service provider runs, because CISA lists CVE-2026-120017 as exploited ([CISA, 2026-12-16](https://www.cisa.gov/news-events/alerts/2026/12/16/cisa-adds-22-known-exploited-vulnerabilities-catalog)); then patch internet-facing Web Dispatchers and Internet Communication Managers, every other application server and Web Dispatcher, and set gw/acl_mode_proxy to 1 on every Gateway.

## Update — 2026-11-11T03:47:20Z

SAP's Security Patch Day page of 2026-11-10 lists 35 new notes and four GitHub security advisories and carries the four CVSS 10.0 notes above ([SAP, 2026-11-10](https://support.sap.com/en/my-support/knowledge-base/security-notes-news/november-2026.html)). Onapsis published threat advisories for the Web Dispatcher and ICM pair, which it names ICM2SHELL, and for the Gateway flaw, which it names ProxyGate, with the fixed kernel patch levels, the Gateway parameter gw/acl_mode_proxy = 1 and the statement that it gave SAP a working unauthenticated exploit for ICM2SHELL and has seen no attacks ([Onapsis, 2026-11-10](https://onapsis.com/blog/icm2shell-cve-2026-76964-cve-2026-89126-sap-netweaver-web-dispatcher-threat-advisory/); [Onapsis, 2026-11-10](https://onapsis.com/blog/proxygate-cve-2026-89103-sap-netweaver-gateway-threat-advisory/)). Five further notes on the page are rated Critical at CVSS 9.1 to 9.9, among them an ABAP application server OS command injection for low-privileged users (CVE-2026-76965, note 3792735) and a code injection in NetWeaver Knowledge Management XML Forms (CVE-2026-109803, note 3809153); they are not covered here ([SAP, 2026-11-10](https://support.sap.com/en/my-support/knowledge-base/security-notes-news/november-2026.html)).

## Update — 2026-12-17T04:34:18Z

CISA added CVE-2026-120017, listed as SAP NetWeaver AS ABAP and ABAP Platform Improper Verification of Cryptographic Signature, to its Known Exploited Vulnerabilities catalogue on 2026-12-16, on evidence of active exploitation ([CISA, 2026-12-16](https://www.cisa.gov/news-events/alerts/2026/12/16/cisa-adds-22-known-exploited-vulnerabilities-catalog)), and the Canadian Centre for Cyber Security records the listing in Update 1 of 2026-12-16 to its SAP rollup ([CCCS, 2026-11-10](https://cyber.gc.ca/en/alerts-advisories/sap-security-advisory-november-2026-monthly-rollup-av26-1137)). The listing names no actor, victim or date on which exploitation began.

watchTowr, relaying reports, says the attacker needs no credentials, only network access to a SAML logon endpoint and the name of an existing user, and that SAP's own note title calls the issue Missing Authentication ([watchTowr, 2026-12-16](https://watchtowr.com/intelligence/sap-netweaver-as-abap-and-platform-cve-2026-120017-faq/)). It advises preserving audit logs first, then checking for bursts of SAML POST requests, SAML metadata downloads followed by SAML requests, logons by DDIC, SAP* or other privileged accounts, new user accounts, role and authorization changes and unexpected RFC or web service calls made as an impersonated account ([watchTowr, 2026-12-16](https://watchtowr.com/intelligence/sap-netweaver-as-abap-and-platform-cve-2026-120017-faq/)). SAP's note 3849308 needs an SAP login and was not read, so the affected and fixed releases stay as the November record gives them.

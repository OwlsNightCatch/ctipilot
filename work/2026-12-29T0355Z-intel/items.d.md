# S9#2
title: 'XWiki: guest code execution through WikiManager.CreateWiki (CVE-2026-160819) and a login-as-anyone flaw
  in the OpenID Connect Authenticator extension (CVE-2026-160938), both published 28 December'
sources:
- url: https://github.com/xwiki/xwiki-platform/security/advisories/GHSA-4q5f-cqm8-gc83
  publisher: XWiki (project advisory)
  date: '2026-12-28'
  role: primary
- url: https://github.com/xwiki-contrib/oidc/security/advisories/GHSA-89rh-j7g3-3hrm
  publisher: XWiki contrib (project advisory)
  date: '2026-12-28'
  role: primary
- url: https://wz-it.com/en/blog/xwiki-vulnerabilities-december-2026-unauthenticated-rce/
  publisher: WZ-IT (XWiki hosting provider)
  date: '2026-12-18'
  role: corroborating
- url: https://www.bk.admin.ch/bk/en/home/digitale-transformation-ikt-lenkung/standarddienste/bueroautomation/poc-boss.html
  publisher: Swiss Federal Chancellery
  date: '2026-09-02'
  role: corroborating
discovery_trace: 'first seen at: vulnerability stream slice.S8.md rows L25 and L26 -> cve-record (lookup) -> primary:
  GitHub advisories of xwiki-platform and xwiki-contrib/oidc -> earlier advisory batch: WebSearch ("\"XWiki 17.10.9\"
  OR \"XWiki 16.10.18\" release notes") -> WZ-IT, URL https://wz-it.com/en/blog/xwiki-vulnerabilities-december-2026-unauthenticated-rce/
  -> Swiss nexus: WebSearch ("XWiki Schweiz Verwaltung Kanton Bund openDesk XWiki Einsatz 2026") -> Federal Chancellery
  BOSS PoC page'
summary: 'XWiki published CVE-2026-160819 on 28 December 2026: anyone with view right on the page WikiManager.CreateWiki,
  which unauthenticated users have by default, can run code on the server through the wikiId URL parameter with
  the rights of that page''s author (CVSS 4.0 9.3, T1190). Fixed in 16.10.18, 17.10.9 and 18.4.0-rc-1; the workaround
  is to delete the page WikiManager.CreateWiki where wikis are not created.

  The same day, CVE-2026-160938 in the separately installed OpenID Connect Authenticator (2.8.1 before 2.26.0):
  it can accept an ID token from the authentication response without verifying its signature, so an unauthenticated
  attacker can log in as any user, administrators included, and then run code (T1606). Only instances authenticating
  users with it are affected; 2.25.3 is a partial fix only, 2.26.0 fixes it, and there is no workaround.

  WZ-IT reports that XWiki had already published thirteen advisories on 15 to 17 December, fixes released between
  27 May and 29 July, and that current releases carry further fixes whose details are still under embargo, so the
  target is the current release of the branch (17.10.16, 18.4.10 or 18.10.1 as of 17 December), not the minimum
  version.

  Constituency nexus: the Swiss Federal Administration''s now concluded BOSS proof of concept was built on openDesk,
  whose wiki component is XWiki (a test setup, not a stated production use). Neither advisory mentions exploitation,
  neither CVE is in CISA KEV (checked 29 December), and no public proof of concept was found in one search.

  Assessment (S9): in web access logs, requests to WikiManager/CreateWiki carrying a wikiId value from anonymous
  clients are the hunting lead for the code execution flaw; for the authenticator, review sign-ins to administrator
  accounts since it was deployed.

  '
claims:
- text: Code runs on the server with the rights of the author of WikiManager.CreateWiki
  kind: fact
  owner: XWiki
  source_url: https://github.com/xwiki/xwiki-platform/security/advisories/GHSA-4q5f-cqm8-gc83
  passage: to execute arbitrary code on the server with the rights of the author of the page WikiManager.CreateWiki
- text: View right on the page is enough and unauthenticated users have it by default
  kind: exposure
  owner: XWiki
  source_url: https://github.com/xwiki/xwiki-platform/security/advisories/GHSA-4q5f-cqm8-gc83
  passage: View right on that page is enough, which unauthenticated users have by default, and no action from an
    administrator is needed.
- text: Patched in 16.10.18, 17.10.9 and 18.4.0-rc-1
  kind: fact
  owner: XWiki
  source_url: https://github.com/xwiki/xwiki-platform/security/advisories/GHSA-4q5f-cqm8-gc83
  passage: This vulnerability has been patched in XWiki 16.10.18, 17.10.9 and 18.4.0-rc-1.
- text: 'Workaround: delete the page where wikis are not created'
  kind: interim-mitigation
  owner: XWiki
  source_url: https://github.com/xwiki/xwiki-platform/security/advisories/GHSA-4q5f-cqm8-gc83
  passage: the simplest workaround is to delete the page WikiManager.CreateWiki
- text: The authenticator can accept an unverified ID token; an unauthenticated attacker can log in as any user
    and execute code
  kind: fact
  owner: XWiki
  source_url: https://github.com/xwiki-contrib/oidc/security/advisories/GHSA-89rh-j7g3-3hrm
  passage: The authenticator can accept an ID token received in the authentication response without verifying its
    signature. An unauthenticated attacker can use this to log in as any user, including administrators, and then
    execute arbitrary code on the server.
- text: Only instances authenticating users with the extension are affected
  kind: exposure
  owner: XWiki
  source_url: https://github.com/xwiki-contrib/oidc/security/advisories/GHSA-89rh-j7g3-3hrm
  passage: Only instances using OpenID Connect Authenticator to authenticate users are affected.
- text: Fixed in authenticator 2.26.0; 2.25.3 only partial
  kind: fact
  owner: XWiki
  source_url: https://github.com/xwiki-contrib/oidc/security/advisories/GHSA-89rh-j7g3-3hrm
  passage: This vulnerability has been patched in OpenID Connect Authenticator 2.26.0. Version 2.25.3 only contains
    a partial fix.
- text: No workaround for the authenticator flaw
  kind: interim-mitigation
  owner: XWiki
  source_url: https://github.com/xwiki-contrib/oidc/security/advisories/GHSA-89rh-j7g3-3hrm
  passage: There is no workaround for this vulnerability.
- text: Thirteen platform advisories were published 15 to 17 December
  kind: claim
  owner: WZ-IT
  source_url: https://wz-it.com/en/blog/xwiki-vulnerabilities-december-2026-unauthenticated-rce/
  passage: XWiki published thirteen security advisories for XWiki Platform
- text: Those fixes were released between 27 May and 29 July 2026
  kind: claim
  owner: WZ-IT
  source_url: https://wz-it.com/en/blog/xwiki-vulnerabilities-december-2026-unauthenticated-rce/
  passage: The fixes were released between 27 May and 29 July 2026.
- text: Current releases carry further security fixes whose details are under embargo
  kind: claim
  owner: WZ-IT
  source_url: https://wz-it.com/en/blog/xwiki-vulnerabilities-december-2026-unauthenticated-rce/
  passage: the release notes of the current versions list further security fixes whose details XWiki publishes only
    after the embargo period
- text: 'Current versions as of 17 December: 17.10.16, 18.4.10 and 18.10.1'
  kind: claim
  owner: WZ-IT
  source_url: https://wz-it.com/en/blog/xwiki-vulnerabilities-december-2026-unauthenticated-rce/
  passage: The current versions are 17.10.16, 18.4.10 and 18.10.1
- text: An earlier guest code execution flaw in XWiki (CVE-2025-24893) is in CISA KEV since 30 October 2025
  kind: claim
  owner: WZ-IT
  source_url: https://wz-it.com/en/blog/xwiki-vulnerabilities-december-2026-unauthenticated-rce/
  passage: CISA lists CVE-2025-24893 (code execution as a guest through SolrSearch, fixed in 15.10.11, 16.4.1 and
    16.5.0-rc-1) in its KEV catalog since 30 October 2025
- text: The BOSS PoC was built on openDesk
  kind: fact
  owner: Swiss Federal Chancellery
  source_url: https://www.bk.admin.ch/bk/en/home/digitale-transformation-ikt-lenkung/standarddienste/bueroautomation/poc-boss.html
  passage: The BOSS PoC is based on openDesk, a product owned by ZenDiS
- text: XWiki was the wiki product in the tested functions
  kind: fact
  owner: Swiss Federal Chancellery
  source_url: https://www.bk.admin.ch/bk/en/home/digitale-transformation-ikt-lenkung/standarddienste/bueroautomation/poc-boss.html
  passage: 'Knowledge management (wiki); Product: XWiki'
- text: The PoC is concluded
  kind: fact
  owner: Swiss Federal Chancellery
  source_url: https://www.bk.admin.ch/bk/en/home/digitale-transformation-ikt-lenkung/standarddienste/bueroautomation/poc-boss.html
  passage: 'Current project status: BOSS PoC – Concluded'
- text: In openDesk, XWiki signs users in via OIDC through Keycloak
  kind: fact
  owner: Univention
  source_url: https://www.univention.com/products/integration-catalog/xwiki-in-opendesk/
  passage: XWiki is integrated with Univention Nubus for Single Sign-On via OIDC through the Keycloak identity provider
    included in Nubus.
evidence:
- quote: which unauthenticated users have by default
  attribution: XWiki
  source_url: https://github.com/xwiki/xwiki-platform/security/advisories/GHSA-4q5f-cqm8-gc83
- quote: An unauthenticated attacker can use this to log in as any user, including administrators
  attribution: XWiki
  source_url: https://github.com/xwiki-contrib/oidc/security/advisories/GHSA-89rh-j7g3-3hrm
region_nexus: 'switzerland: the Federal Administration''s concluded BOSS proof of concept used openDesk with XWiki;
  openDesk is a German public-sector workplace suite'
primary_sector_nexus: 'direct to public administration: openDesk wiki component'
sector: public-sector
cves:
- CVE-2026-160819
- CVE-2026-160938
cve_table:
- cve: CVE-2026-160819
  product: XWiki Platform (xwiki-platform-wiki-ui-mainwiki)
  cvss: 9.3
  cvss_version: '4.0'
  kev: false
  exploited: not reported
  affected: 5.4 before 16.10.18; 17.0.0-rc-1 before 17.10.9; 18.0.0-rc-1 before 18.4.0-rc-1
  fixed: 16.10.18, 17.10.9, 18.4.0-rc-1
  type: code injection / remote code execution
  vector: network
  auth: none
  source: https://github.com/xwiki/xwiki-platform/security/advisories/GHSA-4q5f-cqm8-gc83
- cve: CVE-2026-160938
  product: XWiki OpenID Connect Authenticator
  cvss: 9.3
  cvss_version: '4.0'
  kev: false
  exploited: not reported
  affected: 2.8.1 before 2.26.0
  fixed: 2.26.0 (2.25.3 partial only)
  type: authentication bypass (ID token signature not verified)
  vector: network
  auth: none
  source: https://github.com/xwiki-contrib/oidc/security/advisories/GHSA-89rh-j7g3-3hrm
techniques:
- T1190
- T1606
affected_products:
- XWiki Platform
- XWiki OpenID Connect Authenticator
entity_keys: []
new_entities:
- key: product:xwiki
  type: product
  name: XWiki
  aliases:
  - XWiki Platform
  summary: Open-source wiki platform; the knowledge-management component of the openDesk workplace suite (Swiss
    Federal Chancellery BOSS PoC page; Univention).
relation_suggestions: []
verification: SINGLE-SOURCE-OTHER
confidence: HIGH
novelty: new
extended_notes: 'Each flaw rests on the project''s own advisory only (single source for the flaw facts); WZ-IT covers
  the earlier batch, not these two.

  The store''s 2026-12-22 fire dropped CVE-2026-152679 and three XWiki siblings (borderline) with the reopen condition
  "exploitation, a weaponised PoC with scanning, or a Swiss public-sector deployment". The BOSS PoC is Swiss public-sector
  use, but a concluded test, not production: the main agent decides whether that meets the condition. WZ-IT''s table
  lists guest code execution in CVE-2026-154961, CVE-2026-152762 and CVE-2026-152679 (CVSS 9.3) and says 17.10.11,
  18.4.3 and 18.10.0 and later cover all thirteen; 17.10.9 or 18.4.0 alone do not.

  Whether openDesk''s XWiki uses the OpenID Connect Authenticator extension was not confirmed by a source; Univention
  states only that XWiki does OIDC single sign-on via Keycloak.

  Same day, xwiki-platform also published GHSA-5fjq-35cx-2cj3 (High): XJetty serves application files by URL when
  started with start_xwiki.bat or start_xwiki_debug.bat; not researched further.

  WZ-IT says 16.10.18 is a special committer version the xwiki.org project does not support, so 16.10 users should
  move branch.

  Each CVE can be split into its own entry if wanted.

  '

# S9#3
title: 'CVE-2026-160357: Hitachi Content Platform code execution without a login through the metadata query interface;
  no fixed version named, disable MQE Search and check for planted files'
sources:
- url: https://security.hitachivantara.com/security-advisories/advisories/29294
  publisher: Hitachi Vantara
  date: '2026-12-28'
  role: primary
discovery_trace: 'first seen at: vulnerability stream slice.S8.md row L19 -> cve-record CVE-2026-160357 (lookup)
  -> primary: Hitachi Vantara advisory 29294 (client-rendered page; text read from the page''s own data endpoint
  https://security.hitachivantara.com/api/v1/security-advisories/29294)'
summary: 'Hitachi Vantara published a technical alert on 28 December 2026: an unauthenticated attacker with network
  access to Hitachi Content Platform (HCP) can execute code on the underlying node (CVSS 4.0 9.3). The flaw combines
  an authentication bypass in the metadata query (MQE Search) interface with the Apache Solr CoreAdmin function,
  which lets the attacker place and run files (T1190, T1505.003).

  Affected: HCP up to and including 10.1.1.14 (the CVE record says from 9.7.x). The advisory names no fixed version.

  Mitigation: disable the metadata query API (System Management Console, Services, Search; or the three CLI steps,
  of which disabling the query API itself is the one that blocks the path), and additionally apply the gateway and
  XML restrictions on every node; this affects applications that use the HCP Search API.

  The mitigation does not remove files already placed: review gateway access logs for suspicious requests to /query,
  Solr administrative activity and unexpected JSP files in the gateway web root and their generated class files.
  The advisory states neither that the flaw is exploited nor that it is not, and it is not in CISA KEV (checked
  29 December).

  '
claims:
- text: An unauthenticated attacker with network access can execute code on the node
  kind: fact
  owner: Hitachi Vantara
  source_url: https://security.hitachivantara.com/api/v1/security-advisories/29294
  passage: The vulnerability could allow an unauthenticated remote attacker with network access to an affected HCP
    system to execute arbitrary code on the underlying node.
- text: CVSS 4.0 base score 9.3
  kind: fact
  owner: Hitachi Vantara
  source_url: https://security.hitachivantara.com/api/v1/security-advisories/29294
  passage: 'Severity: Critical | CVSS 4.0 Base Score: 9.3'
- text: Combination of an authentication bypass and Solr CoreAdmin lets files be placed and executed
  kind: fact
  owner: Hitachi Vantara
  source_url: https://security.hitachivantara.com/api/v1/security-advisories/29294
  passage: The vulnerability results from the combined exploitation of an authentication bypass and the Apache Solr
    CoreAdmin functionality, which may allow an unauthorized party to place and execute malicious files on the affected
    system without presenting valid credentials.
- text: 'Affected: HCP 9.7.x up to 10.1.1.14'
  kind: fact
  owner: ENISA EUVD (relaying Hitachi Vantara)
  source_url: https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-168994
  passage: 'Affected products: Hitachi Vantara LLC HCP 9.7.x ≤10.1.1.14.'
- text: Systems with MQE Search enabled and reachable over the network are at risk until mitigated
  kind: exposure
  owner: Hitachi Vantara
  source_url: https://security.hitachivantara.com/api/v1/security-advisories/29294
  passage: Systems that have the metadata query API (MQE Search) enabled and are reachable over the network should
    be considered at risk until the Recommended Actions have been applied.
- text: Until a fixed version can be applied, disable the metadata query API
  kind: interim-mitigation
  owner: Hitachi Vantara
  source_url: https://security.hitachivantara.com/api/v1/security-advisories/29294
  passage: Until a fixed version can be applied, disable the HCP metadata query API (MQE Search) using one of the
    following options.
- text: Stopping only the MQE indexer does not block the path
  kind: interim-mitigation
  owner: Hitachi Vantara
  source_url: https://security.hitachivantara.com/api/v1/security-advisories/29294
  passage: Stopping only the MQE indexer does not block the vulnerable path and is not a sufficient mitigation.
- text: Mitigations do not remove files an attacker already placed
  kind: post-compromise-check
  owner: Hitachi Vantara
  source_url: https://security.hitachivantara.com/api/v1/security-advisories/29294
  passage: They do not remove files an attacker may already have placed on the system, and those files can still
    run.
- text: Review gateway logs for requests to /query, Solr admin activity and unexpected JSP files
  kind: detection
  owner: Hitachi Vantara
  source_url: https://security.hitachivantara.com/api/v1/security-advisories/29294
  passage: Review the HCP gateway access logs for suspicious requests to the query endpoint (/query), Apache Solr
    administrative activity, and unexpected JSP files in the gateway web root, along with the Java and class files
    generated from them.
evidence:
- quote: could allow an unauthenticated remote attacker with network access to an affected HCP system to execute
    arbitrary code on the underlying node
  attribution: Hitachi Vantara
  source_url: https://security.hitachivantara.com/api/v1/security-advisories/29294
- quote: They do not remove files an attacker may already have placed on the system
  attribution: Hitachi Vantara
  source_url: https://security.hitachivantara.com/api/v1/security-advisories/29294
region_nexus: global; no constituency deployment named by any source
primary_sector_nexus: 'indirect: enterprise object storage and archive platform'
sector: public-sector
cves:
- CVE-2026-160357
cve_table:
- cve: CVE-2026-160357
  product: Hitachi Content Platform
  cvss: 9.3
  cvss_version: '4.0'
  kev: false
  exploited: not reported
  affected: '<= 10.1.1.14 (CVE record: 9.7.x <= 10.1.1.14)'
  fixed: no fixed version named
  type: authentication bypass plus Solr CoreAdmin file placement, remote code execution
  vector: network
  auth: none
  source: https://security.hitachivantara.com/security-advisories/advisories/29294
techniques:
- T1190
- T1505.003
affected_products:
- Hitachi Content Platform
entity_keys: []
new_entities:
- key: product:hitachi-content-platform
  type: product
  name: Hitachi Content Platform
  aliases:
  - HCP
  summary: Hitachi Vantara content storage platform with a metadata query (MQE Search) interface (Hitachi Vantara
    advisory, 2026-12-28).
relation_suggestions: []
verification: SINGLE-SOURCE-OTHER
confidence: HIGH
novelty: new
extended_notes: 'Single source: vendor''s own product. The advisory page is a client-rendered shell; the claim passages
  were read from the data endpoint that the page itself loads and are cached under that URL. Cite the human page.

  The advisory''s data also lists a second id, CVE-2026-160537, with no status and no text; its CVE record returned
  404 on 29 December.

  '

# S3#8
title: 'Unit 42: two intrusions abuse legitimate RMM tools (rogue ScreenConnect, AnyDesk fallback on a government
  web server) and give a four-layer hunting model'
sources:
- url: https://unit42.paloaltonetworks.com/rmm-abuse-threat-hunting/
  publisher: Palo Alto Networks Unit 42
  date: '2026-12-28'
  role: primary
discovery_trace: 'first seen at: unit42 (probe), URL https://unit42.paloaltonetworks.com/rmm-abuse-threat-hunting/
  -> primary (no pivot needed: Unit 42 telemetry)'
summary: 'Unit 42 describes CL-CRI-1313, a financially motivated campaign that ships trojanised software downloads
  which install a rogue ScreenConnect client masquerading as Microsoft Visual C++ runtime tools, with operator configuration
  carried in the Authenticode signature block, then weakens defences, persists through a Run key and scheduled task
  and launches its payload, the Digger RAT and miner manager, from a one-shot scheduled task that breaks the ScreenConnect
  process chain (T1219, T1036, T1053.005, T1547.001, T1685). In a second case, CL-UNK-1332, attackers who held web
  shells on a Southeast Asian government web server had w3wp.exe fetch AnyDesk with curl.exe, installed it as a
  service with an unattended-access password, then ran the uninstall command and deleted the web shells while the
  service kept running (T1505.003, T1105). Hunting guidance weighs context (approved tool, first-seen, support hours),
  delivery (LOLBin or msiexec /qn or /quiet installs, w3wp.exe or PowerShell parents, chained RMMs), hiding (unknown
  relay in the ScreenConnect command line, imitated service names, unusual folders, stuffed signatures) and impact.
  No new vulnerability is involved.

  '
claims:
- text: CL-CRI-1313 is an active, financially motivated campaign
  kind: claim
  owner: Unit 42
  source_url: https://unit42.paloaltonetworks.com/rmm-abuse-threat-hunting/
  passage: First, we investigated an active, financially motivated campaign, tracked as CL-CRI-1313.
- text: A rogue RMM client deploys Digger, a RAT that manages cryptominers and steals credentials
  kind: fact
  owner: Unit 42
  source_url: https://unit42.paloaltonetworks.com/rmm-abuse-threat-hunting/
  passage: The attackers used a rogue RMM client to deploy Digger, a previously unknown RAT that manages cryptominers
    and steals credentials.
- text: Rogue ScreenConnect client masquerades as Microsoft Visual C++ runtime tools
  kind: detection
  owner: Unit 42
  source_url: https://unit42.paloaltonetworks.com/rmm-abuse-threat-hunting/
  passage: a rogue ScreenConnect client masquerading as Microsoft Visual C++ runtime tools dropping ZIP archives
    into temporary directories
- text: Operator configuration carried in the Authenticode signature block
  kind: detection
  owner: Unit 42
  source_url: https://unit42.paloaltonetworks.com/rmm-abuse-threat-hunting/
  passage: The RMM client binary also carries the operator’s configuration inside its Authenticode signature block.
- text: One-shot scheduled task launches the payload and breaks the process chain
  kind: detection
  owner: Unit 42
  source_url: https://unit42.paloaltonetworks.com/rmm-abuse-threat-hunting/
  passage: Because the task runs under the Task Scheduler service, this also breaks the process chain between ScreenConnect
    and the payload.
- text: Defences weakened and persistence via Run key and scheduled task
  kind: detection
  owner: Unit 42
  source_url: https://unit42.paloaltonetworks.com/rmm-abuse-threat-hunting/
  passage: The first step weakens the host’s defenses and adds persistence through a Run key and a scheduled task.
- text: CL-UNK-1332 compromised a Southeast Asian government web server and installed an RMM client as fallback
  kind: claim
  owner: Unit 42
  source_url: https://unit42.paloaltonetworks.com/rmm-abuse-threat-hunting/
  passage: attackers compromised a government web server in Southeast Asia and installed an RMM client as a fallback
    channel into the network.
- text: w3wp.exe downloaded AnyDesk with curl.exe and configured it from the command line
  kind: detection
  owner: Unit 42
  source_url: https://unit42.paloaltonetworks.com/rmm-abuse-threat-hunting/
  passage: the IIS worker process w3wp.exe, downloaded the RMM client with a LOLBin (curl.exe), and installed and
    configured it from the command line (--install --silent, --set-password)
- text: AnyDesk service stays running after the uninstall command and web shell deletion
  kind: post-compromise-check
  owner: Unit 42
  source_url: https://unit42.paloaltonetworks.com/rmm-abuse-threat-hunting/
  passage: The AnyDesk service, however, kept running and stayed connected to AnyDesk relays for persistence.
- text: Weigh LOLBin or msiexec /qn or /quiet installs outside known deployment tooling
  kind: detection
  owner: Unit 42
  source_url: https://unit42.paloaltonetworks.com/rmm-abuse-threat-hunting/
  passage: 'LOLBins: installers fetched or run by built-in Windows utilities such as curl.exe, bitsadmin.exe or
    certutil.exe, or silently invoked via msiexec.exe with /qn or /quiet outside known deployment tooling.'
- text: Compare the ScreenConnect relay address in the client command line with the organisation's own instance
  kind: detection
  owner: Unit 42
  source_url: https://unit42.paloaltonetworks.com/rmm-abuse-threat-hunting/
  passage: the relay address appears in the client’s command line and can be compared with the organization’s own
    instance
- text: Treat chained RMMs as a signal
  kind: detection
  owner: Unit 42
  source_url: https://unit42.paloaltonetworks.com/rmm-abuse-threat-hunting/
  passage: 'Chained RMMs: an RMM installed from within another RMM’s session, or several remote access tools staged
    in the same session as backup channels.'
- text: Keep an inventory of approved tools and enforce it with application control
  kind: interim-mitigation
  owner: Unit 42
  source_url: https://unit42.paloaltonetworks.com/rmm-abuse-threat-hunting/
  passage: Maintaining an inventory of approved tools, and enforcing it through application control where possible,
    makes this layer far more effective.
evidence:
- quote: The AnyDesk service, however, kept running and stayed connected to AnyDesk relays for persistence.
  attribution: Unit 42
  source_url: https://unit42.paloaltonetworks.com/rmm-abuse-threat-hunting/
region_nexus: global; one case a government web server in Southeast Asia
primary_sector_nexus: technique applies to public-sector Windows estates that run or forbid RMM tools
sector: public-sector
cves: []
techniques:
- T1219
- T1505.003
- T1053.005
- T1547.001
- T1036
- T1685
- T1105
affected_products:
- ConnectWise ScreenConnect (abused)
- AnyDesk (abused)
entity_keys:
- product:connectwise-screenconnect
- product:anydesk
new_entities:
- key: actor:cl-cri-1313
  type: actor
  name: CL-CRI-1313
  aliases: []
  summary: Unit 42 cluster for a financially motivated campaign delivering Digger through rogue ScreenConnect clients
    (Unit 42, 2026-12-28).
- key: actor:cl-unk-1332
  type: actor
  name: CL-UNK-1332
  aliases: []
  summary: Unit 42 cluster for an intrusion into a Southeast Asian government web server that used AnyDesk as a
    fallback channel (Unit 42, 2026-12-28).
- key: malware:digger
  type: malware
  name: Digger
  aliases: []
  summary: RAT that manages cryptominers and steals credentials, deployed by CL-CRI-1313 (Unit 42, 2026-12-28).
relation_suggestions:
- subject: actor:cl-cri-1313
  object: malware:digger
  basis: 'uses: deployed Digger through a rogue RMM client (Unit 42, 2026-12-28)'
verification: SINGLE-SOURCE-OTHER
confidence: HIGH
novelty: new
extended_notes: 'CERT Orange Polska reported an earlier phase of CL-CRI-1313 in April 2026 (link in the Unit 42
  text, not read). Unit 42 also found no evidence of a shared actor between the two cases. Attacker IPs, domains
  and hashes omitted.

  '

# S4#1
title: 'City of Lausanne: cyberattack detected 27 December, lausanne.ch and Vélobox out; new group Wasp claims data
  theft (backlog release condition met)'
sources:
- url: https://www.swissinfo.ch/fre/la-ville-de-lausanne-vis%c3%a9e-par-une-attaque-informatique/92606354
  publisher: swissinfo (Keystone-ATS)
  date: '2026-12-28'
  role: primary
- url: https://www.blick.ch/fr/suisse/romande/le-site-de-la-ville-de-lausanne-inaccessible/tnvh8fj
  publisher: Blick (ATS)
  date: '2026-12-28'
  role: corroborating
- url: https://www.20min.ch/fr/story/cyberattaque-le-site-de-la-ville-de-lausanne-est-inaccessible-103692762
  publisher: 20 Minutes
  date: '2026-12-28'
  role: corroborating
- url: https://www.lematin.ch/story/cyberattque-des-pirates-disent-detenir-des-donnees-de-la-ville-de-lausanne-103692989
  publisher: Le Matin
  date: '2026-12-28'
  role: corroborating
- url: https://www.zataz.com/wasp-un-nouveau-groupe-de-ranconneurs-entre-en-scene/
  publisher: ZATAZ
  date: '2026-12-28'
  role: corroborating
discovery_trace: 'first seen at: backlog row (spawn brief, Wasp leak-site claim 2026-12-27) → news-search ''Lausanne
  cyberattaque Wasp'' → swissinfo (Keystone-ATS relay of the city statement), Blick, 20 Minutes, Le Matin, ZATAZ.
  The city''s own release page was not reachable from here; the statement is read through the wire relay.'
summary: 'The City of Lausanne said on 2026-12-28 that its IT service detected a cyberattack on Sunday 2026-12-27,
  that analysis started with the cantonal cyber intervention force and external specialists, and that the effect
  on communal services and residents was still being assessed. lausanne.ch was down on Monday and the Vélobox secure
  bike lockers stopped working; the city says affected users were told by e-mail. A group calling itself Wasp listed
  the city on its leak site on Sunday evening with a countdown (claim only); no data type, volume or sample was
  published, and the city names no actor. ZATAZ reports Wasp as new since 24 December, listing 17 alleged victims
  and threatening publication from early January 2027; ZATAZ assesses that its leak-site code reuses that of a defunct
  group. The access vector is not stated by any source.

  '
claims:
- text: City IT service detected an attack on Sunday, announced Monday by the city
  kind: fact
  owner: City of Lausanne (relayed by Keystone-ATS)
  source_url: https://www.swissinfo.ch/fre/la-ville-de-lausanne-vis%c3%a9e-par-une-attaque-informatique/92606354
  passage: Le service informatique de la Ville de Lausanne a détecté dimanche une attaque informatique, indique
    lundi la capitale vaudoise dans un communiqué.
- text: Analysis started with the cantonal cyber intervention force and external specialists
  kind: fact
  owner: City of Lausanne (relayed by Keystone-ATS)
  source_url: https://www.swissinfo.ch/fre/la-ville-de-lausanne-vis%c3%a9e-par-une-attaque-informatique/92606354
  passage: une analyse a démarré avec les experts de la Force cantonale d’intervention en cybersécurité, ainsi qu’avec
    des partenaires externes spécialisés.
- text: Impact on communal services and population being assessed
  kind: fact
  owner: City of Lausanne (relayed by Keystone-ATS)
  source_url: https://www.swissinfo.ch/fre/la-ville-de-lausanne-vis%c3%a9e-par-une-attaque-informatique/92606354
  passage: une évaluation des impacts pour les services communaux et la population est en cours
- text: lausanne.ch was offline on Monday
  kind: fact
  owner: Keystone-ATS
  source_url: https://www.swissinfo.ch/fre/la-ville-de-lausanne-vis%c3%a9e-par-une-attaque-informatique/92606354
  passage: Le site internet lausanne.ch était notamment hors service lundi.
- text: Vélobox lockers stopped working
  kind: fact
  owner: Blick / ATS
  source_url: https://www.blick.ch/fr/suisse/romande/le-site-de-la-ville-de-lausanne-inaccessible/tnvh8fj
  passage: Les infrastructures des Vélobox, qui permettent de stationner un vélo
- text: Users concerned by the lockers were informed by e-mail
  kind: fact
  owner: City of Lausanne spokesperson (to 20 Minutes, relayed by Le Matin)
  source_url: https://www.lematin.ch/story/cyberattque-des-pirates-disent-detenir-des-donnees-de-la-ville-de-lausanne-103692989
  passage: Les personnes concernées ont été prévenues par mail
- text: Wasp's listing shows a countdown and does not say what it intends to publish
  kind: claim
  owner: Wasp leak site, reported by 20 Minutes
  source_url: https://www.20min.ch/fr/story/cyberattaque-le-site-de-la-ville-de-lausanne-est-inaccessible-103692762
  passage: La fiche affiche un compte à rebours sans préciser ce que le groupe entend publier.
- text: City names no actor and does not say the attack caused the website outage
  kind: fact
  owner: 20 Minutes
  source_url: https://www.20min.ch/fr/story/cyberattaque-le-site-de-la-ville-de-lausanne-est-inaccessible-103692762
  passage: Le communiqué de la Ville ne désigne aucun auteur et ne précise pas si la cyberattaque est à l’origine
    de la panne du site municipal.
- text: No data type, volume or sample published
  kind: fact
  owner: Le Matin
  source_url: https://www.lematin.ch/story/cyberattque-des-pirates-disent-detenir-des-donnees-de-la-ville-de-lausanne-103692989
  passage: Les pirates ne précisent ni la nature ni le volume des données qu’ils affirment détenir. Aucun échantillon
    publié ne permet pour l’instant de confirmer un vol d’informations concernant les habitants.
- text: Wasp lists 17 alleged victims, among them Lausanne, Waterloo (Canada) and XEFI
  kind: claim
  owner: Wasp leak site, reported by ZATAZ
  source_url: https://www.zataz.com/wasp-un-nouveau-groupe-de-ranconneurs-entre-en-scene/
  passage: En quelques jours, la guêpe numérique a affiché 17 victimes présumées, parmi lesquelles les municipalités
    de Lausanne, en Suisse, et de Waterloo, au Canada, ainsi que la société XEFI.
- text: Wasp threatens to publish stolen data from early January 2027
  kind: claim
  owner: Wasp, reported by ZATAZ
  source_url: https://www.zataz.com/wasp-un-nouveau-groupe-de-ranconneurs-entre-en-scene/
  passage: Les maîtres chanteurs menacent désormais de divulguer des informations volées dès les premiers jours
    de janvier 2027.
- text: Leak-site source code reuses that of a defunct criminal group
  kind: assessment
  owner: ZATAZ
  source_url: https://www.zataz.com/wasp-un-nouveau-groupe-de-ranconneurs-entre-en-scene/
  passage: le code source de leur espace de revendication reprend celui d’un ancien groupe de cybercriminels aujourd’hui
    disparu.
evidence:
- quote: Le service informatique de la Ville de Lausanne a détecté dimanche une attaque informatique, indique lundi
    la capitale vaudoise dans un communiqué.
  attribution: City of Lausanne statement via Keystone-ATS
  source_url: https://www.swissinfo.ch/fre/la-ville-de-lausanne-vis%c3%a9e-par-une-attaque-informatique/92606354
- quote: Les pirates ne précisent ni la nature ni le volume des données qu’ils affirment détenir.
  attribution: Le Matin
  source_url: https://www.lematin.ch/story/cyberattque-des-pirates-disent-detenir-des-donnees-de-la-ville-de-lausanne-103692989
region_nexus: 'Switzerland (Vaud): communal administration of the cantonal capital'
primary_sector_nexus: 'direct: communal public administration'
sector: public-sector
cves: []
techniques: []
affected_products: []
entity_keys: []
new_entities:
- key: incident:lausanne-ville-cyberattack-2026-12
  type: incident
  name: City of Lausanne cyberattack (December 2026)
  aliases:
  - Cyberattaque Ville de Lausanne
  - Cyberangriff Stadt Lausanne
  summary: Cyberattack on the City of Lausanne detected on 2026-12-27, with lausanne.ch and the Vélobox lockers
    out on 2026-12-28; vector and actor not stated by the city (Keystone-ATS, 2026-12-28).
- key: actor:wasp
  type: actor
  name: Wasp
  aliases:
  - WASP
  summary: Extortion group that appeared on 2026-12-24 and lists the City of Lausanne among its alleged victims
    (ZATAZ, 2026-12-28).
relation_suggestions:
- subject: actor:wasp
  object: incident:lausanne-ville-cyberattack-2026-12
  basis: Wasp listed the City of Lausanne on its leak site on 2026-12-27, unconfirmed by the city (Le Matin, 2026-12-28)
verification: SINGLE-SOURCE-VICTIM
confidence: HIGH
novelty: new
extended_notes: 'S2 also wrote a Lausanne item (RTS and Le Temps as primaries; same entity keys): merge. This one
  adds the swissinfo statement relay, Blick and 20 Minutes. All press accounts relay one city communiqué, so the
  incident rests on the victim''s statement; the Wasp attribution is a claim. The 2026-12-28 fire held the Wasp
  claim back for lack of a city statement or press report: both now exist, so the backlog row can be released.

  '

# S2#1
title: 'City of Lausanne hit by a cyberattack: website and Vélobox bike lockers out; new extortion group Wasp claims
  the city'
sources:
- url: https://www.rts.ch/info/regions/vaud/2026/article/lausanne-et-le-temps-vises-par-une-cyberattaque-29460689.html
  publisher: RTS (with Keystone-ATS)
  date: '2026-12-28'
  role: primary
- url: https://www.letemps.ch/cyber/cybersecurite/la-ville-de-lausanne-visee-a-son-tour-par-une-cyberattaque
  publisher: Le Temps (with AFP)
  date: '2026-12-28'
  role: corroborating
- url: https://www.lematin.ch/story/cyberattque-des-pirates-disent-detenir-des-donnees-de-la-ville-de-lausanne-103692989
  publisher: Le Matin
  date: '2026-12-28'
  role: corroborating
- url: https://www.cyberattaque.org/suisse-la-ville-de-lausanne-visee-par-une-revendication-de-cyberattaque/
  publisher: Cyberattaque.org
  date: '2026-12-28'
  role: corroborating
- url: https://www.zataz.com/wasp-un-nouveau-groupe-de-ranconneurs-entre-en-scene/
  publisher: ZATAZ
  date: '2026-12-28'
  role: corroborating
discovery_trace: 'first seen at: rts-info-regions-rss, URL https://www.rts.ch/info/regions/vaud/2026/article/lausanne-et-le-temps-vises-par-une-cyberattaque-29460689.html
  (also watson-ch-digital and cyberattaque-org) → pivot: news-search ''Lausanne cyberattaque Ville cellule de crise''
  → Le Temps and Le Matin → zataz (probe item, Wasp profile). The city''s own communiqué was not fetched: lausanne.ch
  was reported offline, so the statement is carried by RTS/ATS and Le Temps/AFP.'
summary: 'The City of Lausanne said on 2026-12-28 that its IT service detected a cyberattack on Sunday 2026-12-27.
  The Municipality set up a crisis cell and began analysis with the cantonal cyber intervention force and external
  specialists; first emergency technical measures were taken and the effect on communal services and residents was
  still being assessed. lausanne.ch was offline on Monday and the Vélobox secure bike lockers did not work. The
  city names no actor and, per Le Matin, does not say whether the detected attack caused the website outage. Separately,
  a new extortion group calling itself Wasp listed the city and lausanne.ch on its leak site on Sunday evening with
  a countdown, without stating the kind or volume of data and without samples, so data theft is unconfirmed. ZATAZ
  reports that Wasp appeared on 2026-12-24, lists 17 alleged victims and claims both theft and encryption, and assesses
  that its site source code is taken from a defunct ransomware group. No entry vector has been stated.

  '
claims:
- text: City IT service detected an attack on Sunday; city announced it on Monday
  kind: fact
  owner: City of Lausanne (relayed by RTS)
  source_url: https://www.rts.ch/info/regions/vaud/2026/article/lausanne-et-le-temps-vises-par-une-cyberattaque-29460689.html
  passage: Le service informatique de la Ville de Lausanne a détecté dimanche une attaque informatique, a indiqué
    lundi la capitale vaudoise.
- text: Crisis cell; analysis with the cantonal cyber intervention force and external partners
  kind: fact
  owner: City of Lausanne (relayed by RTS)
  source_url: https://www.rts.ch/info/regions/vaud/2026/article/lausanne-et-le-temps-vises-par-une-cyberattaque-29460689.html
  passage: Une cellule de crise a été mise en place par la Municipalité et une analyse a démarré avec les experts
    de la Force d'intervention cantonale en cybersécurité
- text: lausanne.ch offline and Vélobox lockers not working
  kind: fact
  owner: RTS
  source_url: https://www.rts.ch/info/regions/vaud/2026/article/lausanne-et-le-temps-vises-par-une-cyberattaque-29460689.html
  passage: Le site internet lausanne.ch était notamment hors service lundi et les infrastructures des Vélobox, qui
    permettent de stationner un vélo dans des espaces sécurisés, ne fonctionnent plus.
- text: First technical emergency measures taken; impact assessment ongoing
  kind: fact
  owner: RTS
  source_url: https://www.rts.ch/info/regions/vaud/2026/article/lausanne-et-le-temps-vises-par-une-cyberattaque-29460689.html
  passage: Si les premières mesures techniques d’urgence ont déjà été prises, une évaluation des impacts pour les
    services communaux et la population est en cours.
- text: Wasp listed the City of Lausanne on its leak site on Sunday evening with a countdown
  kind: claim
  owner: Wasp leak site, reported by Le Matin from a Ransomware.live capture
  source_url: https://www.lematin.ch/story/cyberattque-des-pirates-disent-detenir-des-donnees-de-la-ville-de-lausanne-103692989
  passage: Dimanche soir, le groupe cybercriminel WASP a publié sur son site une fiche au nom de la Ville de Lausanne,
    assortie d’un compte à rebours, selon une capture archivée par Ransomware.live.
- text: No data type or volume stated and no sample published
  kind: fact
  owner: Le Matin
  source_url: https://www.lematin.ch/story/cyberattque-des-pirates-disent-detenir-des-donnees-de-la-ville-de-lausanne-103692989
  passage: Les pirates ne précisent ni la nature ni le volume des données qu’ils affirment détenir. Aucun échantillon
    publié ne permet pour l’instant de confirmer un vol d’informations concernant les habitants.
- text: The city names no actor and does not say the attack caused the website outage
  kind: fact
  owner: Le Matin
  source_url: https://www.lematin.ch/story/cyberattque-des-pirates-disent-detenir-des-donnees-de-la-ville-de-lausanne-103692989
  passage: De son côté, la Ville ne désigne aucun auteur et ne précise pas si la cyberattaque détectée est à l’origine
    de la panne de son site.
- text: Countdown leaves less than two weeks before a possible publication
  kind: claim
  owner: Wasp leak site, reported by Cyberattaque.org
  source_url: https://www.cyberattaque.org/suisse-la-ville-de-lausanne-visee-par-une-revendication-de-cyberattaque/
  passage: Les hackers ont également déclenché un compte à rebours laissant moins de deux semaines avant une éventuelle
    publication de données.
- text: Wasp appeared on the dark web on 2026-12-24
  kind: fact
  owner: ZATAZ
  source_url: https://www.zataz.com/wasp-un-nouveau-groupe-de-ranconneurs-entre-en-scene/
  passage: Le 24 décembre 2026, alors qu’une partie du monde s’apprêtait à célébrer Noël, un nouveau groupe de pirates
    informatiques spécialisés dans le rançonnage baptisé Wasp faisait son apparition dans le dark web.
- text: Wasp lists 17 alleged victims, among them Lausanne, Waterloo (Canada) and XEFI
  kind: claim
  owner: Wasp leak site, reported by ZATAZ
  source_url: https://www.zataz.com/wasp-un-nouveau-groupe-de-ranconneurs-entre-en-scene/
  passage: En quelques jours, la guêpe numérique a affiché 17 victimes présumées, parmi lesquelles les municipalités
    de Lausanne, en Suisse, et de Waterloo, au Canada, ainsi que la société XEFI.
- text: Wasp presents itself as doing both data theft and encryption
  kind: claim
  owner: Wasp, reported by ZATAZ
  source_url: https://www.zataz.com/wasp-un-nouveau-groupe-de-ranconneurs-entre-en-scene/
  passage: 'se présente une organisation criminelle revendiquant une double capacité de nuisance : le vol d’informations
    et le chiffrement des systèmes informatiques.'
- text: Leak-site source code reuses that of a defunct ransomware group
  kind: assessment
  owner: ZATAZ
  source_url: https://www.zataz.com/wasp-un-nouveau-groupe-de-ranconneurs-entre-en-scene/
  passage: Le code source du site de Wasp reprend celui d’un groupe de rançonneurs particulièrement connu, désormais
    disparu.
evidence:
- quote: Le service informatique de la Ville de Lausanne a détecté dimanche une attaque informatique, a indiqué
    lundi la capitale vaudoise.
  attribution: RTS / Keystone-ATS
  source_url: https://www.rts.ch/info/regions/vaud/2026/article/lausanne-et-le-temps-vises-par-une-cyberattaque-29460689.html
- quote: De son côté, la Ville ne désigne aucun auteur et ne précise pas si la cyberattaque détectée est à l’origine
    de la panne de son site.
  attribution: Le Matin
  source_url: https://www.lematin.ch/story/cyberattque-des-pirates-disent-detenir-des-donnees-de-la-ville-de-lausanne-103692989
region_nexus: 'Switzerland (Vaud): communal administration of the cantonal capital'
primary_sector_nexus: 'direct: communal public administration'
sector: public-sector
cves: []
techniques: []
affected_products: []
entity_keys: []
new_entities:
- key: incident:lausanne-ville-cyberattack-2026-12
  type: incident
  name: City of Lausanne cyberattack (December 2026)
  aliases:
  - Cyberattaque Ville de Lausanne
  - Cyberangriff Stadt Lausanne
  summary: Cyberattack on the City of Lausanne detected on 2026-12-27, with lausanne.ch and the Vélobox lockers
    out on 2026-12-28; vector and actor not stated by the city (RTS, 2026-12-28).
- key: actor:wasp
  type: actor
  name: Wasp
  aliases:
  - WASP
  summary: Extortion group that appeared on 2026-12-24 and claims data theft and encryption; lists the City of Lausanne
    among its alleged victims (ZATAZ, 2026-12-28).
relation_suggestions:
- subject: actor:wasp
  object: incident:lausanne-ville-cyberattack-2026-12
  basis: Wasp listed the City of Lausanne on its leak site on 2026-12-27; unconfirmed by the city (Le Matin, 2026-12-28)
verification: SINGLE-SOURCE-VICTIM
confidence: HIGH
novelty: new
extended_notes: 'Both wire reports relay the same city communiqué, so the incident rests on the victim''s statement;
  attribution to Wasp is a claim only. The 2026-12-28 fire held the Wasp claim back for lack of a city statement
  or press report; both now exist. The city had a DDoS outage in June 2023 (Cyberattaque.org). S4 claimed the same
  story after S2 did (claimed.tsv): merge. No link to the tl (Lausanne public transport) attack is established.

  '


# S1#1
title: Citrix Endpoint Management cloud service breached through Apache Axis CVE-2026-90436; on-premises XenMobile
  Server also exploited (CTX697472)
sources:
- url: https://support.citrix.com/external/article/CTX697472
  publisher: Citrix (Cloud Software Group)
  date: '2026-12-28'
  role: primary
- url: https://thehackernews.com/2026/12/citrix-says-hacker-stole-customer-data.html
  publisher: The Hacker News
  date: '2026-12-29'
  role: corroborating
discovery_trace: 'first seen at: citrix-netscaler-security-bulletins, URL https://community.citrix.com/rss/3-citrix-tech-zone-blogs.xml/
  (the incident-notice post itself returned 403) -> primary: Citrix bulletin CTX697472, URL https://support.citrix.com/external/article/CTX697472
  -> corroboration: news-search, The Hacker News, URL https://thehackernews.com/2026/12/citrix-says-hacker-stole-customer-data.html'
summary: 'Citrix says that on 24 December 2026 an attacker gained access to the production environment of the Citrix
  Endpoint Management (CEM, formerly XenMobile) cloud service and copied customer data. The entry point was CVE-2026-90436
  (unauthenticated class instantiation in the end-of-life Apache Axis 1.4 component, T1190); from one CEM server
  the attacker reached service credentials, customer databases and backup data (T1552, T1213). Depending on the
  customer the data includes user names, e-mail addresses, mobile numbers, device details with location history,
  directory and gateway settings, and configured credentials, tokens, certificates and keys; Citrix treats every
  stored credential and key of an affected customer as exposed, including encrypted values, and has not attributed
  the attack or said how many customers are affected. Citrix says it rebuilt the cloud environment and rotated its
  own secrets; customers must rotate the API keys and tokens (Apple VPP and DEP included), replace certificates
  such as the APNs certificate, reset the AD and Entra ID credentials provisioned to or through CEM (the LDAP bind
  account included), change Wi-Fi and VPN passwords pushed by policy, and review enrolled devices and accounts for
  activity since 24 December. Separately, bulletin CTX697472 (severity Critical) says exploits of the same CVE against
  unmitigated self-hosted XenMobile Server have been observed: versions before 10.15 RP15 and before 10.16 RP10
  are affected, and the fixed builds are 10.15 RP15 Hotfix or later and 10.16 RP10 Hotfix or later. NetScaler WAF
  signature set v192 adds rules for CTX697472 (including blocks on /zdm/services, WEB-INF/META-INF, the Axis servlet
  and .jws/.jwr paths) as risk reduction, not a substitute for the patch.

  '
claims:
- text: On 24 December 2026 an attacker gained unauthorised access to the CEM cloud production environment and copied
    customer data
  kind: claim
  owner: Citrix
  source_url: https://community.citrix.com/rss/3-citrix-tech-zone-blogs.xml/
  passage: On 24 December 2026, an attacker gained unauthorized access to the production environment of the Citrix
    Endpoint Management (CEM) cloud service and copied customer data.
- text: Initial access was CVE-2026-90436 in Apache Axis 1.4; from one server the attacker reached service credentials,
    customer databases and backup data
  kind: claim
  owner: Citrix
  source_url: https://community.citrix.com/rss/3-citrix-tech-zone-blogs.xml/
  passage: An attacker gained control of one CEM cloud server by exploiting a known vulnerability tracked as CVE-2026-90436
    in a third-party software component impacting Apache Axis 1.4.
- text: Data involved can include user names, e-mail addresses, mobile numbers, device details with location history,
    directory and gateway settings, and credentials, tokens, certificates and keys
  kind: claim
  owner: Citrix, as relayed by The Hacker News
  source_url: https://thehackernews.com/2026/12/citrix-says-hacker-stole-customer-data.html
  passage: Depending on the customer, the data can include user names, email addresses, and mobile numbers; device
    details, including location history; directory and gateway settings; and the credentials, tokens, certificates,
    and keys configured in the service.
- text: Citrix treats every credential and key stored for an affected customer as exposed, encrypted values included
  kind: claim
  owner: Citrix, as relayed by The Hacker News
  source_url: https://thehackernews.com/2026/12/citrix-says-hacker-stole-customer-data.html
  passage: The company is treating "every credential and key stored in the service for an affected customer" as
    exposed, encrypted values included.
- text: Citrix has not attributed the attack
  kind: claim
  owner: Citrix
  source_url: https://community.citrix.com/rss/3-citrix-tech-zone-blogs.xml/
  passage: We have not attributed this attack to any threat actor.
- text: All CEM cloud customers should rotate configured API keys and access tokens, Apple VPP and DEP tokens included
  kind: post-compromise-check
  owner: Citrix, as relayed by The Hacker News
  source_url: https://thehackernews.com/2026/12/citrix-says-hacker-stole-customer-data.html
  passage: Rotate API keys and access tokens configured in the service, including Apple VPP and DEP tokens.
- text: Renew or replace certificates tied to the CEM instance, the APNs certificate included
  kind: post-compromise-check
  owner: Citrix, as relayed by The Hacker News
  source_url: https://thehackernews.com/2026/12/citrix-says-hacker-stole-customer-data.html
  passage: Renew or replace certificates associated with the service, including the APNs certificate.
- text: Reset AD and Entra ID credentials set up through CEM, including the LDAP bind service account password
  kind: post-compromise-check
  owner: Citrix, as relayed by The Hacker News
  source_url: https://thehackernews.com/2026/12/citrix-says-hacker-stole-customer-data.html
  passage: Reset Active Directory and Microsoft Entra ID credentials set up through the service, including the LDAP
    bind service account password
- text: Change passwords distributed through device policies, such as Wi-Fi and VPN
  kind: post-compromise-check
  owner: Citrix, as relayed by The Hacker News
  source_url: https://thehackernews.com/2026/12/citrix-says-hacker-stole-customer-data.html
  passage: Change passwords distributed through device policies, such as Wi-Fi and VPN passwords.
- text: Review devices and accounts enrolled or created through CEM for unrecognised activity since 24 December
    2026
  kind: detection
  owner: Citrix, as relayed by The Hacker News
  source_url: https://thehackernews.com/2026/12/citrix-says-hacker-stole-customer-data.html
  passage: Review devices enrolled through the service, and accounts set up through it, for unrecognized activity
    since December 24, 2026.
- text: Warn users to expect phishing that uses their name, e-mail address or mobile number
  kind: interim-mitigation
  owner: Citrix, as relayed by The Hacker News
  source_url: https://thehackernews.com/2026/12/citrix-says-hacker-stole-customer-data.html
  passage: Warn users to expect phishing that uses their names, email addresses, or mobile numbers.
- text: Exploits of CVE-2026-90436 against unmitigated self-hosted XenMobile Server have been observed
  kind: claim
  owner: Citrix
  source_url: https://support.citrix.com/external/article/CTX697472
  passage: Exploits of CVE-2026-90436 on unmitigated Citrix Endpoint Management - XenMobile Server instances have
    been observed.
- text: 'Affected: XenMobile Server before 10.15 Rolling Patch 15 and before 10.16 Rolling Patch 10'
  kind: fact
  owner: Citrix
  source_url: https://support.citrix.com/external/article/CTX697472
  passage: Citrix Endpoint Management - XenMobile Server BEFORE 10.15 Rolling Patch 15
- text: 'Fixed: 10.15 Rolling Patch 15 Hotfix and later releases of 10.15'
  kind: fact
  owner: Citrix
  source_url: https://support.citrix.com/external/article/CTX697472
  passage: Citrix Endpoint Management - XenMobile Server 10.15 Rolling Patch 15 Hotfix and later releases of 10.15
- text: 'Fixed: 10.16 Rolling Patch 10 Hotfix and later releases of 10.16'
  kind: fact
  owner: Citrix
  source_url: https://support.citrix.com/external/article/CTX697472
  passage: Citrix Endpoint Management - XenMobile Server 10.16 Rolling Patch 10 Hotfix and later releases of 10.16
- text: Base rolling-patch release notes list no security fixes, so hosts already on RP15 or RP10 should confirm
    the Hotfix is installed
  kind: assessment
  owner: The Hacker News
  source_url: https://thehackernews.com/2026/12/citrix-says-hacker-stole-customer-data.html
  passage: list no security fixes, so administrators already on Rolling Patch 15 or Rolling Patch 10 builds should
    confirm that their installations include the fix.
- text: Citrix says no customer action is needed to remediate the CVE on Citrix-managed CEM cloud services
  kind: claim
  owner: Citrix
  source_url: https://support.citrix.com/external/article/CTX697472
  passage: no action is required from customers using Citrix-managed Citrix Endpoint Management cloud services to
    remediate CVE-2026-90436.
- text: Self-hosted XenMobile Server deployments were not part of the data incident
  kind: claim
  owner: Citrix
  source_url: https://community.citrix.com/rss/3-citrix-tech-zone-blogs.xml/
  passage: If you run XenMobile Server on your own infrastructure, this data incident did not involve your deployment.
- text: New NetScaler WAF signatures help mitigate the flaw on NetScaler-fronted deployments
  kind: interim-mitigation
  owner: Citrix
  source_url: https://support.citrix.com/external/article/CTX697472
  passage: NetScaler has released a new version of its integrated Web App Firewall signatures to help customers
    mitigate CVE-2026-90436
- text: WAF signature set v192 includes rules for CEM Apache Axis access via /zdm/services, WEB-INF/META-INF, the
    Axis servlet, .jws/.jwr and path evasion
  kind: detection
  owner: Citrix (NetScaler)
  source_url: https://community.citrix.com/rss/3-citrix-tech-zone-blogs.xml/
  passage: CEM Apache Axis 1.x - CEM-Specific Mitigation Via /zdm/services Access
evidence:
- quote: Exploits of CVE-2026-90436 on unmitigated Citrix Endpoint Management - XenMobile Server instances have
    been observed.
  attribution: Citrix (CTX697472)
  source_url: https://support.citrix.com/external/article/CTX697472
- quote: On 24 December 2026, an attacker gained unauthorized access to the production environment of the Citrix
    Endpoint Management (CEM) cloud service and copied customer data.
  attribution: Citrix incident notice
  source_url: https://community.citrix.com/rss/3-citrix-tech-zone-blogs.xml/
region_nexus: global; any Swiss or European administration that manages devices with CEM cloud or a self-hosted
  XenMobile Server is in scope (no customer is named)
primary_sector_nexus: indirect (mobile device management used by public-sector IT)
sector: public-sector
cves:
- CVE-2026-90436
techniques:
- T1190
- T1552
- T1213
affected_products:
- Citrix Endpoint Management (cloud service)
- Citrix Endpoint Management - XenMobile Server
entity_keys:
- product:citrix-endpoint-management
- product:apache-axis
new_entities:
- key: incident:citrix-endpoint-management-cloud-breach-2026-12
  type: incident
  name: Citrix Endpoint Management cloud service breach (December 2026)
  aliases: []
  summary: Unauthorised access to the CEM cloud production environment on 24 December 2026 through CVE-2026-90436,
    with customer data copied (Citrix incident notice, 2026-12-28).
relation_suggestions: []
verification: MULTI-SOURCE
confidence: HIGH
novelty: new
cve_table:
- cve: CVE-2026-90436
  product: Citrix Endpoint Management - XenMobile Server and CEM cloud (Apache Axis 1.4)
  cvss: 9.8 (CISA-ADP; the Apache CNA record carries no score)
  cvss_version: '3.1'
  kev: true
  exploited: observed against unmitigated XenMobile Server (Citrix); used to breach CEM cloud on 2026-12-24 (Citrix)
  affected: XenMobile Server before 10.15 RP15 and before 10.16 RP10
  fixed: 10.15 Rolling Patch 15 Hotfix and later; 10.16 Rolling Patch 10 Hotfix and later; CEM cloud remediated
    by Citrix
  type: rce
  vector: network
  auth: pre-auth
  source: https://support.citrix.com/external/article/CTX697472
extended_notes: 'CVE-2026-90436 is already carried for other products (Confluence 2026-11-11, N-central 2026-11-10,
  RSA Authentication Manager 2026-12-26); no entry names Citrix or XenMobile. The incident notice post (https://community.citrix.com/techzone-blogs/110_security-updates/notice-of-security-incident-citrix-endpoint-management-cloud-service-r1675/)
  returns 403 to extract and WebFetch from this container, so its text was read from Citrix''s own RSS feed (the
  source_url of those claims) and it is not listed in sources; The Hacker News links and quotes the post. Gap to
  state: the bulletin''s affected list says "BEFORE 10.15 Rolling Patch 15" while the fixed build is the RP15 *Hotfix*,
  so a plain RP15/RP10 host is not clearly covered by the affected list but lacks the named fix. Neither document
  says how long the cloud service was exposed after the CVE was public (CISA KEV since 2026-11-18).

  '

# S3#2
title: 'SOGo unauthenticated file read reported exploited: mailcow ships 2026-12b, SOGo upstream has no release
  with the fix'
sources:
- url: https://github.com/mailcow/mailcow-dockerized/releases/tag/2026-12b
  publisher: mailcow
  date: '2026-12-28'
  role: primary
- url: https://thehackernews.com/2026/12/mailcow-warns-of-attacks-targeting-sogo.html
  publisher: The Hacker News
  date: '2026-12-29'
  role: corroborating
discovery_trace: 'first seen at: hackernews (probe), URL https://thehackernews.com/2026/12/mailcow-warns-of-attacks-targeting-sogo.html
  -> primary: mailcow release notes, URL https://github.com/mailcow/mailcow-dockerized/releases/tag/2026-12b'
summary: 'mailcow released 2026-12b on 28 December for a bug in SOGo, the webmail and groupware service its mail
  suite enables by default: anyone can read files of the SOGo container without logging in and through them reach
  every mailbox, and the project says it has reports of exploitation. The fix was cherry-picked from SOPE patches
  that had been public in SOGo''s sources for more than three weeks without a SOGo release; The Hacker News reports
  that the flaw has no CVE identifier and that SOGo servers outside mailcow have no fixed release from the maintainer.
  Releases 2026-12 and 2026-12a do not contain the fix, and a version check does not help because vulnerable and
  patched builds both ship SOGo 5.12.14: compare the container images (fixed release: sogo 5.12.14-2, dovecot 2.3.21.1-7).
  The route to mailboxes is SOGo''s Dovecot master credential, so a manually set DOVECOT_MASTER_PASS has to be changed
  after updating. If updating must wait, set SKIP_SOGO=y (turns off webmail, CalDAV, CardDAV and ActiveSync) or
  add the project''s nginx rules (T1190).

  '
claims:
- text: Unauthenticated file read in the SOGo container leads to access to every mailbox
  kind: fact
  owner: mailcow
  source_url: https://github.com/mailcow/mailcow-dockerized/releases/tag/2026-12b
  passage: A bug in SOGo lets anyone read files of the SOGo container without a login, and with them get access
    to every mailbox.
- text: All installations with SOGo enabled, the default, are affected
  kind: exposure
  owner: mailcow
  source_url: https://github.com/mailcow/mailcow-dockerized/releases/tag/2026-12b
  passage: All installations with SOGo enabled (the default) are affected.
- text: mailcow says it has reports of exploitation
  kind: claim
  owner: mailcow
  source_url: https://github.com/mailcow/mailcow-dockerized/releases/tag/2026-12b
  passage: we have reports that the bug is already being exploited
- text: The fix was public in SOGo sources for more than three weeks with no SOGo release
  kind: fact
  owner: mailcow
  source_url: https://github.com/mailcow/mailcow-dockerized/releases/tag/2026-12b
  passage: The fix has been public in the SOGo sources for more than three weeks, but there is still no SOGo release
    with it.
- text: A manually set DOVECOT_MASTER_PASS must be changed after the update
  kind: post-compromise-check
  owner: mailcow
  source_url: https://github.com/mailcow/mailcow-dockerized/releases/tag/2026-12b
  passage: If you set `DOVECOT_MASTER_PASS` in `mailcow.conf`, change it after the update.
- text: SKIP_SOGO=y disables webmail, CalDAV/CardDAV and ActiveSync as a workaround
  kind: interim-mitigation
  owner: mailcow
  source_url: https://github.com/mailcow/mailcow-dockerized/releases/tag/2026-12b
  passage: Set `SKIP_SOGO=y` in `mailcow.conf` and run `docker compose up -d`. This turns off webmail, CalDAV/CardDAV
    and ActiveSync.
- text: 'Alternative workaround: the project nginx rules in a site custom file, then docker compose restart'
  kind: interim-mitigation
  owner: mailcow
  source_url: https://github.com/mailcow/mailcow-dockerized/releases/tag/2026-12b
  passage: 'Or create `data/conf/nginx/site.sogo-workaround.custom` with these lines:'
- text: A version check does not show the gap; both builds ship SOGo 5.12.14
  kind: exposure
  owner: The Hacker News
  source_url: https://thehackernews.com/2026/12/mailcow-warns-of-attacks-targeting-sogo.html
  passage: A version check will not show the gap, because both the vulnerable and the patched builds ship SOGo 5.12.14.
- text: sogo-mailcow image 5.12.14-1 is replaced by 5.12.14-2 in 2026-12b
  kind: fact
  owner: The Hacker News
  source_url: https://thehackernews.com/2026/12/mailcow-warns-of-attacks-targeting-sogo.html
  passage: '| sogo-mailcow | `ghcr.io/mailcow/sogo:5.12.14-1` | `ghcr.io/mailcow/sogo:5.12.14-2` |'
- text: dovecot-mailcow image 2.3.21.1-6 is replaced by 2.3.21.1-7
  kind: fact
  owner: The Hacker News
  source_url: https://thehackernews.com/2026/12/mailcow-warns-of-attacks-targeting-sogo.html
  passage: '| dovecot-mailcow | `ghcr.io/mailcow/dovecot:2.3.21.1-6` | `ghcr.io/mailcow/dovecot:2.3.21.1-7` |'
- text: Releases 2026-12 and 2026-12a do not contain the fix
  kind: fact
  owner: The Hacker News
  source_url: https://thehackernews.com/2026/12/mailcow-warns-of-attacks-targeting-sogo.html
  passage: 2026-12 on December 16 and 2026-12a on December 17, need to update again, because neither contains it.
- text: No CVE identifier yet
  kind: fact
  owner: The Hacker News
  source_url: https://thehackernews.com/2026/12/mailcow-warns-of-attacks-targeting-sogo.html
  passage: The flaw does not yet carry a CVE identifier.
- text: SOGo servers outside mailcow have no fixed release from the maintainer
  kind: claim
  owner: The Hacker News
  source_url: https://thehackernews.com/2026/12/mailcow-warns-of-attacks-targeting-sogo.html
  passage: That leaves SOGo servers outside mailcow with no fixed release from the maintainer.
evidence:
- quote: A bug in SOGo lets anyone read files of the SOGo container without a login, and with them get access to
    every mailbox.
  attribution: mailcow
  source_url: https://github.com/mailcow/mailcow-dockerized/releases/tag/2026-12b
- quote: we have reports that the bug is already being exploited
  attribution: mailcow
  source_url: https://github.com/mailcow/mailcow-dockerized/releases/tag/2026-12b
region_nexus: global; mailcow and SOGo are self-hosted mail and groupware
primary_sector_nexus: direct where a public body self-hosts SOGo or mailcow
sector: public-sector
cves: []
techniques:
- T1190
- T1552.001
affected_products:
- mailcow-dockerized before 2026-12b with SOGo enabled
- SOGo (no upstream release with the fix)
entity_keys:
- product:sogo
new_entities:
- key: product:mailcow
  type: product
  name: mailcow
  aliases:
  - mailcow-dockerized
  summary: Open-source containerised mail server suite that ships SOGo by default (mailcow release notes, 2026-12-28).
relation_suggestions: []
verification: MULTI-SOURCE
confidence: HIGH
novelty: new
extended_notes: 'The release notes credit TeamAggroDEV for the report and nginx rules. SOGo''s release list ends
  at 5.12.14 (24 November, per The Hacker News). Separate SOGo CVEs published this month (CVE-2026-160954 SQLi,
  CVE-2026-160955 path traversal, fixed in 5.12.13) are different flaws; S9 held a claim on CVE-2026-160954.

  '

# S9#1
title: 'CVE-2026-160954: SOGo webmail SQL injection through the session cookie lets an attacker without a login
  read the database and sign in as existing users (fixed in 5.12.13, current 5.12.14)'
sources:
- url: https://www.vulncheck.com/advisories/sogo-2.0.0-before-5.12.13-unauthenticated-sql-injection-via-session-cookie
  publisher: VulnCheck (CNA)
  date: '2026-12-28'
  role: primary
- url: https://www.sogo.nu/news/2026/sogo-v51213-released.html
  publisher: Alinto (SOGo project)
  date: '2026-11-04'
  role: corroborating
- url: https://github.com/Alinto/sogo/releases/tag/SOGo-5.12.14
  publisher: Alinto (SOGo project)
  date: '2026-11-24'
  role: corroborating
discovery_trace: 'first seen at: vulnerability stream slice.S8.md row L16 -> cve-record CVE-2026-160954 (lookup)
  -> primary: VulnCheck advisory, URL https://www.vulncheck.com/advisories/sogo-2.0.0-before-5.12.13-unauthenticated-sql-injection-via-session-cookie
  -> vendor fix: Alinto release notes, URL https://www.sogo.nu/news/2026/sogo-v51213-released.html -> fix commit,
  URL https://github.com/Alinto/sogo/commit/868ecbea55c44dd44b970543dea5f4b1dc8c5a5c.patch -> later release, URL
  https://github.com/Alinto/sogo/releases/tag/SOGo-5.12.14 -> distro status, URL https://security-tracker.debian.org/tracker/CVE-2026-160954'
summary: 'VulnCheck published CVE-2026-160954 on 28 December 2026: SOGo 2.0.0 before 5.12.13 has an SQL injection
  in recordForEntryWithID: (GCSSessionsFolder.m), reached through the session key that SOGoSession takes from the
  authentication cookie, so an attacker without credentials can read or modify the SOGo database and authenticate
  as existing users (CVSS 4.0 9.3, T1190).

  The fix has been available since 4 November 2026 in SOGo 5.12.13, whose release notes list two SQL injections,
  a buffer overflow, an LDAP filter injection, a path traversal and an impersonation flaw without CVE ids; 5.12.14
  of 24 November fixes further flaws, so it is the target version.

  The fix commit rejects a session key that is not valid base64. Assessment (S9): the key travels inside the authentication
  cookie together with a user key, so a hunt has to decode a logged cookie first; a session key part that is not
  base64 is the lead for an attempt, and ordinary web access logs do not record cookies.

  The Debian security tracker listed the bookworm and trixie packages as still vulnerable on 29 December 2026. Neither
  VulnCheck nor the release notes mention exploitation, and no public proof of concept was found in one search.

  '
claims:
- text: 'The flaw is in recordForEntryWithID: in GCSSessionsFolder.m and needs no authentication'
  kind: fact
  owner: VulnCheck
  source_url: https://www.vulncheck.com/advisories/sogo-2.0.0-before-5.12.13-unauthenticated-sql-injection-via-session-cookie
  passage: 'SOGo 2.0.0 before 5.12.13 contains an sql injection vulnerability in recordForEntryWithID: in GCSSessionsFolder.m
    that allows unauthenticated attackers to inject SQL through an unescaped session key.'
- text: A crafted authentication cookie lets the attacker read or modify the database and authenticate as existing
    users
  kind: fact
  owner: VulnCheck
  source_url: https://www.vulncheck.com/advisories/sogo-2.0.0-before-5.12.13-unauthenticated-sql-injection-via-session-cookie
  passage: 'Attackers can send a crafted authentication cookie processed by SOGoSession valueForSessionKey: to read
    or modify the SOGo database and authenticate as existing users.'
- text: 'CVSS 4.0 vector: network, low complexity, no privileges, no user interaction'
  kind: fact
  owner: VulnCheck
  source_url: https://www.vulncheck.com/advisories/sogo-2.0.0-before-5.12.13-unauthenticated-sql-injection-via-session-cookie
  passage: CVSS:4.0/AV:N/AC:L/AT:N/PR:N/UI:N/VC:H/VI:H/VA:H/SC:N/SI:N/SA:N
- text: Every earlier SOGo version is affected
  kind: exposure
  owner: Alinto
  source_url: https://www.sogo.nu/news/2026/sogo-v51213-released.html
  passage: This vulnerability affects any previous version of SOGo. Please update as soon as possible
- text: 5.12.13 was released with the fixes from the nightly of 4 November 2026
  kind: fact
  owner: Alinto
  source_url: https://www.sogo.nu/news/2026/sogo-v51213-released.html
  passage: have been reported and fixed in this version 5.12.13 or since the nightly of the 4th of November 2026
- text: The release notes list two SQL injections among the fixes
  kind: fact
  owner: Alinto
  source_url: https://www.sogo.nu/news/2026/sogo-v51213-released.html
  passage: Two SLQ Injections -> fixed
- text: The release notes also list an LDAP filter injection, path traversal and impersonation
  kind: fact
  owner: Alinto
  source_url: https://www.sogo.nu/news/2026/sogo-v51213-released.html
  passage: LDAP filter injection -> fixed
- text: 5.12.14 fixes further vulnerabilities, some critical
  kind: fact
  owner: Alinto
  source_url: https://github.com/Alinto/sogo/releases/tag/SOGo-5.12.14
  passage: Several vulnerabilities, some critical, have been reported and fixed in this version 5.12.14
- text: The fix commit checks that the session value is base64 before using it
  kind: fact
  owner: Alinto
  source_url: https://github.com/Alinto/sogo/commit/868ecbea55c44dd44b970543dea5f4b1dc8c5a5c.patch
  passage: We check that the session is base64
- text: The session key is one of two credentials parsed from the authentication cookie, beside a user key
  kind: fact
  owner: Alinto (SOGo 5.12.12 source)
  source_url: https://raw.githubusercontent.com/Alinto/sogo/SOGo-5.12.12/SoObjects/SOGo/SOGoWebAuthenticator.m
  passage: // _pwd == sessionKey
- text: Debian bookworm security package still listed vulnerable
  kind: fact
  owner: Debian Security Tracker
  source_url: https://security-tracker.debian.org/tracker/CVE-2026-160954
  passage: bookworm (security) 5.8.0-2+deb12u4 vulnerable
- text: Debian trixie package still listed vulnerable
  kind: fact
  owner: Debian Security Tracker
  source_url: https://security-tracker.debian.org/tracker/CVE-2026-160954
  passage: trixie (security), trixie 5.12.1-3+deb13u3 vulnerable
evidence:
- quote: allows unauthenticated attackers to inject SQL through an unescaped session key
  attribution: VulnCheck
  source_url: https://www.vulncheck.com/advisories/sogo-2.0.0-before-5.12.13-unauthenticated-sql-injection-via-session-cookie
- quote: This vulnerability affects any previous version of SOGo. Please update as soon as possible
  attribution: Alinto
  source_url: https://www.sogo.nu/news/2026/sogo-v51213-released.html
region_nexus: no Swiss deployment named; SOGo is an open-source groupware and webmail server offered to businesses
  and communities
primary_sector_nexus: 'indirect: mail and groupware server that public-sector and education operators can run'
sector: public-sector
cves:
- CVE-2026-160954
cve_table:
- cve: CVE-2026-160954
  product: SOGo
  cvss: 9.3
  cvss_version: '4.0'
  kev: false
  exploited: not reported
  affected: 2.0.0 before 5.12.13
  fixed: 5.12.13 (current release 5.12.14)
  type: SQL injection
  vector: network
  auth: none
  source: https://www.vulncheck.com/advisories/sogo-2.0.0-before-5.12.13-unauthenticated-sql-injection-via-session-cookie
techniques:
- T1190
affected_products:
- Alinto SOGo
entity_keys:
- product:sogo
new_entities: []
relation_suggestions: []
verification: MULTI-SOURCE
confidence: HIGH
novelty: new
extended_notes: 'The store holds entries/2026-07-25/ta458-roundpress-webmail-zero-days-sogo-cve-2026-8496.md (TA458
  webmail zero-days including SOGo), so SOGo webmail has been an espionage target before; that entry is not about
  this flaw.

  The release notes of 5.12.13 open with "a major release as it fixes one security vulnerability" and then list
  several: quote the list, not the count.

  Debian lists 5.12.14-1 as fixed only in sid. The fix is older than the window (4 November); the CVE and advisory
  are what make it current (28 December).

  '

# S2#3
title: Claude Desktop carried an encrypted, server-unlocked device-check module (umber-finch); gone from 20.3155.2
  and 19.39161.8
sources:
- url: https://github.com/LiteLoaderCC/claude-risk-control-report/blob/main/README.en.md
  publisher: LiteLoaderCC (public technical analysis)
  date: '2026-12-28'
  role: primary
- url: https://www.it-connect.fr/claude-desktop-umber-finch-module-cache/
  publisher: IT-Connect
  date: '2026-12-28'
  role: corroborating
discovery_trace: 'first seen at: it-connect and golem-security probe items → pivot: LiteLoaderCC report linked by
  IT-Connect (primary technical analysis); Anthropic''s confirmation is an X post, so it is cited only through IT-Connect.'
summary: 'A public analysis reports that Claude Desktop 19.39161.4 and 20.3155.1 carried an encrypted component,
  unlocked by a server-issued key, whose offline run on Windows made 153 native system queries and built a 136-field
  report covering TPM public keys, Secure Boot and Defender state, listening ports, hosts-file changes, user names,
  process command line and environment variables. IT-Connect reports that an Anthropic staff member confirmed a
  test on some accounts to detect account farms and resale and said it was switched off; one live capture showed
  20 readable fields plus an encrypted block of unknown content. Stable 20.3155.2 of 2026-12-28, and 19.39161.8
  on the previous branch, no longer contain the module. It was present in the Windows, macOS and Linux applications
  at least since 2026-12-15.

  '
claims:
- text: The server hands the client a key and the client decrypts a local wasm program
  kind: claim
  owner: LiteLoaderCC
  source_url: https://github.com/LiteLoaderCC/claude-risk-control-report/blob/main/README.en.md
  passage: The server first hands the client a temporary key (`grant`); the client uses it to decrypt a local wasm
    program.
- text: 153 native queries and a 136-field report on Windows
  kind: claim
  owner: LiteLoaderCC
  source_url: https://github.com/LiteLoaderCC/claude-risk-control-report/blob/main/README.en.md
  passage: the inner wasm made **153 native system queries** on Windows and built a **136-field** report.
- text: Report covers hook tools, proxy hints, hosts changes, TPM, Secure Boot, listening ports, sessions, user
    names
  kind: claim
  owner: LiteLoaderCC
  source_url: https://github.com/LiteLoaderCC/claude-risk-control-report/blob/main/README.en.md
  passage: Beyond hardware, it looks at loaded modules (Frida, MinHook, Sandboxie, Proxifier, etc.), proxy hints,
    hosts changes, TPM, Secure Boot, listening ports, sessions, and user names.
- text: Runtime queries include process command line and environment variables
  kind: claim
  owner: LiteLoaderCC
  source_url: https://github.com/LiteLoaderCC/claude-risk-control-report/blob/main/README.en.md
  passage: Loaded modules, process command line, startup arguments, environment variables, WTS session type, user/admin
    names
- text: Anthropic staff member describes a test on certain accounts against account farms and resale
  kind: claim
  owner: Anthropic staff member, quoted by IT-Connect
  source_url: https://www.it-connect.fr/claude-desktop-umber-finch-module-cache/
  passage: Il s'agissait d'un test mené sur certains comptes Claude Desktop, pour nous aider à repérer les fermes
    de comptes et les personnes qui revendent l'accès à Claude, ce qui est contraire à nos règles.
- text: One live capture showed 20 readable fields plus an encrypted block
  kind: claim
  owner: IT-Connect, from LiteLoaderCC
  source_url: https://www.it-connect.fr/claude-desktop-umber-finch-module-cache/
  passage: Cette fois, l'application a envoyé 20 champs lisibles, accompagnés d'un bloc chiffré.
- text: Present in Windows, macOS and Linux applications since at least 15 December
  kind: claim
  owner: IT-Connect
  source_url: https://www.it-connect.fr/claude-desktop-umber-finch-module-cache/
  passage: Le fichier était présent dans les applications Windows, macOS et Linux, au moins depuis le 15 décembre
    2026.
- text: Removed from stable 20.3155.2
  kind: fact
  owner: LiteLoaderCC
  source_url: https://github.com/LiteLoaderCC/claude-risk-control-report/blob/main/README.en.md
  passage: the latest stable release, `20.3155.2`, has removed `umber-finch`.
- text: Also removed from 19.39161.8 on the previous branch
  kind: claim
  owner: IT-Connect
  source_url: https://www.it-connect.fr/claude-desktop-umber-finch-module-cache/
  passage: Le constat est le même pour Linux, ainsi que pour la version 19.39161.8, publiée pour la branche précédente.
- text: An enterprise setting could block it
  kind: interim-mitigation
  owner: IT-Connect, citing another audit
  source_url: https://www.it-connect.fr/claude-desktop-umber-finch-module-cache/
  passage: le paramètre `disableEssentialTelemetry` permettait de le bloquer
evidence:
- quote: the latest stable release, `20.3155.2`, has removed `umber-finch`.
  attribution: LiteLoaderCC
  source_url: https://github.com/LiteLoaderCC/claude-risk-control-report/blob/main/README.en.md
- quote: Le fichier était présent dans les applications Windows, macOS et Linux, au moins depuis le 15 décembre
    2026.
  attribution: IT-Connect
  source_url: https://www.it-connect.fr/claude-desktop-umber-finch-module-cache/
region_nexus: global
primary_sector_nexus: 'indirect: managed endpoints that run the desktop client'
sector: public-sector
cves: []
techniques: []
affected_products:
- Claude Desktop
entity_keys:
- product:claude-desktop
new_entities: []
relation_suggestions: []
verification: MULTI-SOURCE
confidence: MEDIUM
novelty: new
borderline: true
borderline_reason: Vendor data collection, not an attack, and no public-sector user named; matters where the client
  is deployed on managed endpoints (machine identifiers, user names and environment variables). Reopen on a data-protection
  authority step or proof of what was actually sent.
extended_notes: 'The vendor, Anthropic, is also the developer of the model running these agents; report it from
  the third-party analysis and do not soften it. The collection list is what the module can read in an offline test
  run, not what Anthropic received.

  '


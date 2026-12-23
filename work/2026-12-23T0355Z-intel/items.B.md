# S1#1
title: Danfoss now states CVE-2026-129713 in AK-SM 800A is fixed in software 5.5.2 (DSA-2026-12-01 revised 2026-12-22)
sources:
- url: https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/dsa-2026-12-01/
  publisher: Danfoss (DSA-2026-12-01, update of 22 December 2026)
  date: '2026-12-22'
  role: primary
- url: https://www.midnightblue.nl/blog/multiple-rce-danfoss-aksm800a
  publisher: Midnight Blue (page prints November 2026; day as the entry records it)
  date: '2026-11-11'
  role: corroborating
- url: https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/
  publisher: Danfoss (security advisories index)
  date: '2026-11-20'
  role: corroborating
discovery_trace: 'first seen at: revision-watch (slice.S1), URL https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/dsa-2026-12-01/
  -> primary (no pivot needed); Midnight Blue re-read for the CVE mapping, index re-read with --fresh'
summary: 'Danfoss revised DSA-2026-12-01 on 22 December 2026: the advisory for the unauthenticated stack-based buffer
  overflow in a CGI handler of AK-SM 8xxA controllers (CVE-2026-129713, CVSS 9.3, version 5.4.0 and earlier) now
  states it is fixed in software version 5.5.2, and says Danfoss will further remove the option to disable Strict
  mode. Midnight Blue registered its six pre-authentication overflows under this same CVE id, so Danfoss''s statement
  is made for that id; the advisory itself describes one overflow and does not enumerate six. Danfoss''s advisory
  index, read the same day, still shows the older ''upcoming software version 5.5.x'' wording with a 2026-11-20
  last-update date. This changes the covered entry''s ''no confirmed fix'' statement: owners of internet-reachable
  AK-SM 800A units can now move to 5.5.2, keeping the units off the internet as before. DSA-2026-12-02 (weak passwords
  on legacy AK-SC 355 and AK-SM 800, exploited per Danfoss) is unchanged.'
claims:
- text: Danfoss states the vulnerability is fixed in AK-SM 8xxA software 5.5.2
  kind: fact
  owner: Danfoss
  source_url: https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/dsa-2026-12-01/
  passage: This vulnerability bas been fixed in Danfoss AK-SM 8xxA Series software version 5.5.2.
- text: The advisory was updated on 22 December 2026
  kind: fact
  owner: Danfoss
  source_url: https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/dsa-2026-12-01/
  passage: '22 December,2026: Update'
- text: 'Affected: 5.4.0 and earlier'
  kind: fact
  owner: Danfoss
  source_url: https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/dsa-2026-12-01/
  passage: Danfoss AK-SM 8xxA - version 5.4.0 and earlier
- text: Danfoss will remove the option to disable Strict mode
  kind: claim
  owner: Danfoss
  source_url: https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/dsa-2026-12-01/
  passage: Further, we will remove the option that customers can disable the product Strict mode.
- text: Midnight Blue's findings are collectively registered as CVE-2026-129713
  kind: claim
  owner: Midnight Blue
  source_url: https://www.midnightblue.nl/blog/multiple-rce-danfoss-aksm800a
  passage: These vulnerabilities have been collectively registered as
- text: Midnight Blue counts six stack-based buffer overflows
  kind: claim
  owner: Midnight Blue
  source_url: https://www.midnightblue.nl/blog/multiple-rce-danfoss-aksm800a
  passage: Multiple (6) stack-based buffer overflows
- text: Danfoss's advisory index still says an upcoming 5.5.x version will address it
  kind: fact
  owner: Danfoss
  source_url: https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/
  passage: This vulnerability will be addressed in Danfoss AK-SM 8xxA Series upcoming software version 5.5.x.
evidence:
- quote: This vulnerability bas been fixed in Danfoss AK-SM 8xxA Series software version 5.5.2.
  attribution: Danfoss
  source_url: https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/dsa-2026-12-01/
region_nexus: Europe including Switzerland (the covered refrigeration-attack campaign)
primary_sector_nexus: indirect
sector: public-sector
cves:
- CVE-2026-129713
techniques:
- T1190
affected_products:
- Danfoss AK-SM 800A
entity_keys:
- incident:danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack-2026-10
- product:danfoss-ak-sm-800a
new_entities: []
relation_suggestions: []
verification: SINGLE-SOURCE-OTHER
confidence: HIGH
novelty: update-of:2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack
extended_notes: 'Vendor''s own fix statement (single source for the fix). The entry''s title, headline, summary
  and cves[].fixed all say no fix is confirmed. CISA ICSA-26-328-03 CSAF (revision 1, 2026-11-24) read this run
  still says the fix will come in 5.5.x. The CVE''s CVSS differs by source: Danfoss 9.3, Midnight Blue prints 9.8.'
cve_table:
- cve: CVE-2026-129713
  product: Danfoss AK-SM 8xxA
  cvss: '9.3'
  epss: null
  kev: false
  exploited: not reported for this CVE
  affected: 5.4.0 and earlier
  fixed: 5.5.2 (Danfoss DSA-2026-12-01, update of 2026-12-22)
  type: stack-based buffer overflow (RCE)
  vector: network
  auth: pre-auth
  source: https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/dsa-2026-12-01/

# S1#2
title: 'CAREL publishes its own advisory for exploited boss supervisor flaw CVE-2026-149358: exploitation observed
  in November 2026, compromise check and factory reset'
sources:
- url: https://cmslr.carel.com/documents/d/global/202673_security_advisory
  publisher: CAREL PSIRT (advisory 26073, v1.1)
  date: '2026-12-21'
  role: primary
- url: https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1750/
  publisher: CERT-FR (CERTFR-2026-AVI-1750)
  date: '2026-12-22'
  role: corroborating
discovery_trace: 'first seen at: anssi-fr probe, URL https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1750/ ->
  primary: CAREL advisory linked in its Documentation section, URL https://cmslr.carel.com/documents/d/global/202673_security_advisory'
summary: 'CAREL''s own advisory for CVE-2026-149358 (26073, published 2026-12-21, last updated 2026-12-22 as v1.1)
  is now readable, which the covered entry said was not available. CAREL says exploitation of the built-in privileged
  service account with predictable credentials was observed in November 2026, that software release 2.x of the boss
  products is not affected, and that the fixed releases had shipped months earlier (Service Pack 1.15.0 on 2026-04-10
  for boss, boss one and boss micro; hotfix 20260501 on 2026-05-26 for boss mini), so an updated site may already
  be covered. It adds a check the entry lacks: preserve and review device logs for unexpected privileged logins
  before and after updating (a clean log cannot rule out compromise), and where signs are found factory-reset the
  supervisor, change all passwords and update. If updating must wait, it says to keep the supervisor off the internet
  and, on boss 1.x, restrict the web administration service on TCP 8443 to authorised addresses. CERT-FR''s CERTFR-2026-AVI-1750
  restates the affected versions and dates exploitation from November 2026.'
claims:
- text: Exploitation was observed in November 2026
  kind: claim
  owner: CAREL
  source_url: https://cmslr.carel.com/documents/d/global/202673_security_advisory
  passage: Exploitation of this vulnerability was observed in November 2026.
- text: Software release 2.x of the boss products is not affected
  kind: fact
  owner: CAREL
  source_url: https://cmslr.carel.com/documents/d/global/202673_security_advisory
  passage: Software release 2.x of the boss products is not affected
- text: Service Pack 1.15.0 released 2026-04-10
  kind: fact
  owner: CAREL
  source_url: https://cmslr.carel.com/documents/d/global/202673_security_advisory
  passage: Service Pack 1.15.0 for boss, boss one and boss micro (released on 2026-04-10)
- text: boss mini hotfix released 2026-05-26
  kind: fact
  owner: CAREL
  source_url: https://cmslr.carel.com/documents/d/global/202673_security_advisory
  passage: Service Pack 1.15.0 hotfix 20260501 for boss mini (released on 2026-05-26)
- text: Review device logs before updating
  kind: fact
  owner: CAREL
  source_url: https://cmslr.carel.com/documents/d/global/202673_security_advisory
  passage: Before updating, review and preserve the device logs and look for unexpected privileged logins
- text: A clean log review cannot rule out compromise
  kind: fact
  owner: CAREL
  source_url: https://cmslr.carel.com/documents/d/global/202673_security_advisory
  passage: A clean log review cannot rule out a compromise.
- text: 'Compromised devices: factory reset'
  kind: fact
  owner: CAREL
  source_url: https://cmslr.carel.com/documents/d/global/202673_security_advisory
  passage: Execute a factory reset following the guide
- text: 'boss 1.x: restrict TCP 8443'
  kind: fact
  owner: CAREL
  source_url: https://cmslr.carel.com/documents/d/global/202673_security_advisory
  passage: restrict the web administration service (TCP port 8443) to authorised addresses with an external firewall
- text: CERT-FR dates exploitation since November 2026
  kind: claim
  owner: CERT-FR
  source_url: https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1750/
  passage: Depuis novembre 2026
evidence:
- quote: Exploitation of this vulnerability was observed in November 2026.
  attribution: CAREL
  source_url: https://cmslr.carel.com/documents/d/global/202673_security_advisory
- quote: CAREL is aware that in some cases this vulnerability has been exploited.
  attribution: CAREL
  source_url: https://cmslr.carel.com/documents/d/global/202673_security_advisory
region_nexus: Europe including Switzerland
primary_sector_nexus: indirect
sector: public-sector
cves:
- CVE-2026-149358
techniques:
- T1190
- T1078.001
affected_products:
- CAREL boss
- CAREL boss one
- CAREL boss micro
- CAREL boss mini
entity_keys: []
new_entities: []
relation_suggestions: []
verification: MULTI-SOURCE
confidence: HIGH
novelty: update-of:2026-12-22/cve-2026-149358-carel-boss-hvac-r-supervisors-predictable
extended_notes: The entry's sourcing_note says no vendor bulletin or CVE record was available; the bulletin now
  is. cve.org had no record for the id when looked up this run (HTTP 404).
cve_table:
- cve: CVE-2026-149358
  product: CAREL boss / boss one / boss micro / boss mini
  cvss: '9.3'
  epss: null
  kev: false
  exploited: 'yes (CAREL: observed November 2026)'
  affected: all versions before Service Pack 1.15.0 (boss mini before 1.15.0 hotfix 20260501); release 2.x not affected
  fixed: 'Service Pack 1.15.0; boss mini: Service Pack 1.15.0 hotfix 20260501'
  type: auth-bypass (weak built-in credentials)
  vector: network
  auth: pre-auth
  source: https://cmslr.carel.com/documents/d/global/202673_security_advisory

# S1#8
title: 'Xerox XRX26-016 v8: Fiery PHP2Shell patches released; AltaLink and VersaLink fixed firmware now listed as
  123.PPP.006.34400'
sources:
- url: https://security.business.xerox.com/wp-content/uploads/2026/11/Xerox_Security_Bulletin_XRX26-016_PHP2Shell_CVE-2026-109618_CVE-2026-109619_v8.pdf
  publisher: Xerox (XRX26-016 version 8.0)
  date: '2026-12-21'
  role: primary
discovery_trace: 'first seen at: xerox-security-bulletins probe, URL https://security.business.xerox.com/wp-content/uploads/2026/11/Xerox_Security_Bulletin_XRX26-016_PHP2Shell_CVE-2026-109618_CVE-2026-109619_v8.pdf
  -> primary (no pivot needed)'
summary: Xerox's XRX26-016, updated 2026-12-21 to version 8.0, marks Fiery Digital Front End patches as released
  (FS200 through FS800, including Pro releases, through Fiery System Update and Web Update); the covered entry still
  carries due dates of 2026-11-09 to 2026-11-23. The remediating release the table now names for AltaLink 82xx,
  81xx and EC81xx and VersaLink C/B415, C/B625 and C/B620 is 123.PPP.006.34400, where the entry lists 123.xxx.006.29800
  and 123.xxx.006.30100. WorkCentre 3655, EC7836 and EC7856 and AltaLink C80xx, B80xx, EC8036 and EC8056 remain
  Mitigated by the exposure-reducing system software patch. Xerox reports no known exploits of these flaws against
  its products, while both CVEs are exploited in the wild and in KEV.
claims:
- text: Bulletin updated 2026-12-21 with Fiery patches released
  kind: fact
  owner: Xerox
  source_url: https://security.business.xerox.com/wp-content/uploads/2026/11/Xerox_Security_Bulletin_XRX26-016_PHP2Shell_CVE-2026-109618_CVE-2026-109619_v8.pdf
  passage: 'Status: Updates and patches available for affected Xerox products; Fiery patches have been released'
- text: Remediating release 123.PPP.006.34400
  kind: fact
  owner: Xerox
  source_url: https://security.business.xerox.com/wp-content/uploads/2026/11/Xerox_Security_Bulletin_XRX26-016_PHP2Shell_CVE-2026-109618_CVE-2026-109619_v8.pdf
  passage: Install Version 123.PPP.006.34400.
- text: Fiery FS releases marked Released
  kind: fact
  owner: Xerox
  source_url: https://security.business.xerox.com/wp-content/uploads/2026/11/Xerox_Security_Bulletin_XRX26-016_PHP2Shell_CVE-2026-109618_CVE-2026-109619_v8.pdf
  passage: FS800 Pro, FS700 Pro, FS600 Pro, FS500 Pro Released
- text: Version 8.0 changes
  kind: fact
  owner: Xerox
  source_url: https://security.business.xerox.com/wp-content/uploads/2026/11/Xerox_Security_Bulletin_XRX26-016_PHP2Shell_CVE-2026-109618_CVE-2026-109619_v8.pdf
  passage: Updated link to new AltaLink and VersaLink firmware. Updated Fiery patch status to released.
- text: No known exploits against Xerox products
  kind: claim
  owner: Xerox
  source_url: https://security.business.xerox.com/wp-content/uploads/2026/11/Xerox_Security_Bulletin_XRX26-016_PHP2Shell_CVE-2026-109618_CVE-2026-109619_v8.pdf
  passage: There are no known exploits of these vulnerabilities against Xerox products and services.
region_nexus: global
primary_sector_nexus: indirect
sector: public-sector
cves:
- CVE-2026-109618
- CVE-2026-109619
techniques:
- T1190
affected_products:
- Xerox AltaLink
- Xerox EC81xx
- Xerox VersaLink
- Fiery Digital Front End
entity_keys:
- tool:php2shell
- product:xerox-altalink
- product:xerox-versalink
- product:xerox-ec81xx
- product:fiery-digital-front-end
new_entities: []
relation_suggestions: []
verification: SINGLE-SOURCE-OTHER
confidence: HIGH
novelty: update-of:2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november
cve_table:
- cve: CVE-2026-109618
  product: Xerox AltaLink / EC81xx / VersaLink / WorkCentre / Fiery DFE
  cvss: '9.8'
  epss: null
  kev: true
  exploited: yes in the wild (PHP); no known exploits against Xerox products
  affected: per XRX26-016 product table
  fixed: 123.PPP.006.34400 (AltaLink 82xx/81xx, EC81xx, VersaLink); Fiery patches released; WorkCentre 3655/EC78xx
    and AltaLink C80xx/B80xx/EC80xx mitigated only
  type: memory corruption (RCE)
  vector: network
  auth: pre-auth
  source: https://security.business.xerox.com/wp-content/uploads/2026/11/Xerox_Security_Bulletin_XRX26-016_PHP2Shell_CVE-2026-109618_CVE-2026-109619_v8.pdf
- cve: CVE-2026-109619
  product: Xerox AltaLink / EC81xx / VersaLink / WorkCentre / Fiery DFE
  cvss: '8.1'
  epss: null
  kev: true
  exploited: yes in the wild (PHP); no known exploits against Xerox products
  affected: per XRX26-016 product table
  fixed: as CVE-2026-109618
  type: stale state reuse (RCE)
  vector: network
  auth: pre-auth
  source: https://security.business.xerox.com/wp-content/uploads/2026/11/Xerox_Security_Bulletin_XRX26-016_PHP2Shell_CVE-2026-109618_CVE-2026-109619_v8.pdf

# S1#9
title: 'Redis: attempts to use exposed credentials continue and access obtained with some was restricted; automated
  password guessing against Redis Cloud blocked'
sources:
- url: https://redis.io/blog/security-incident-redis-development-systems-122026/
  publisher: Redis (incident post, update of 2026-12-22)
  date: '2026-12-22'
  role: primary
discovery_trace: 'first seen at: revision-watch (slice.S1), URL https://redis.io/blog/security-incident-redis-development-systems-122026/
  -> primary (no pivot needed)'
summary: Redis's update of 2026-12-22 20:33 UTC says it continues to see attempts to use credentials exposed in
  the incident, and that since its last update it identified and restricted access obtained using some of them,
  which it is still verifying as no longer usable. It also says that on 2026-12-21 it blocked automated password-guessing
  against Redis Cloud sign-in and found no evidence that any customer account was accessed, and recommends enabling
  MFA or SSO and not reusing the Redis Cloud password. No additional affected customers have been identified and
  the software-integrity finding is unchanged.
claims:
- text: Exposed credentials are being used
  kind: claim
  owner: Redis
  source_url: https://redis.io/blog/security-incident-redis-development-systems-122026/
  passage: We continue to see attempts to use credentials exposed in the incident
- text: Access obtained with some credentials was restricted
  kind: claim
  owner: Redis
  source_url: https://redis.io/blog/security-incident-redis-development-systems-122026/
  passage: we identified and restricted access obtained using some of those credentials
- text: Password guessing blocked on Redis Cloud sign-in on 21 December
  kind: claim
  owner: Redis
  source_url: https://redis.io/blog/security-incident-redis-development-systems-122026/
  passage: On December 21, we detected and blocked automated password-guessing attempts against Redis Cloud sign-in
- text: 'Recommendation: MFA or SSO and unique password'
  kind: fact
  owner: Redis
  source_url: https://redis.io/blog/security-incident-redis-development-systems-122026/
  passage: we recommend enabling multi-factor authentication or SSO and making sure your Redis Cloud password isn't
    used anywhere else.
region_nexus: global
primary_sector_nexus: indirect
sector: public-sector
cves: []
techniques:
- T1078.004
- T1110.001
affected_products:
- Redis Cloud
entity_keys:
- incident:redis-development-systems-compromise-2026-12
new_entities: []
relation_suggestions: []
verification: SINGLE-SOURCE-VICTIM
confidence: HIGH
novelty: update-of:2026-12-17/redis-development-systems-compromised-secret-dumping-github
borderline: true
borderline_reason: 'Modest delta: the only new defender action is MFA/SSO and unique passwords for Redis Cloud accounts.
  Reopen weight if Redis confirms customer-account access.'


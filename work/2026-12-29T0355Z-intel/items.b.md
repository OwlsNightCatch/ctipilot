# S8#2
title: 'PaperCut releases 26.0.8 and 25.0.15 for the attacked NG/MF chain: seven CVEs, two rated 9.2; check every
  server for compromise even after upgrading'
sources:
- url: https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/
  publisher: PaperCut
  date: '2026-12-29'
  role: primary
- url: https://thehackernews.com/2026/12/papercut-ships-urgent-patches-after.html
  publisher: The Hacker News
  date: '2026-12-29'
  role: corroborating
- url: https://security-hub.ncsc.admin.ch/#/posts/13424
  publisher: NCSC-CH
  date: '2026-12-28'
  role: corroborating
discovery_trace: 'first seen at: S8 slice lead L06 (CVE-2026-160620) -> cve-record names the vendor bulletin ->
  primary: PaperCut, URL https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/ -> ncsc-csh
  recent (post 13424), URL https://security-hub.ncsc.admin.ch/#/posts/13424 -> WebSearch -> The Hacker News, URL
  https://thehackernews.com/2026/12/papercut-ships-urgent-patches-after.html'
summary: 'PaperCut released NG/MF 26.0.8 and 25.0.15 (bulletin dated 29 December AEDT, about 23:00 UTC on 28 December),
  the fixes pre-announced on 24 December. It reports targeted attacks on internet-facing servers that chained up
  to four vulnerabilities to remote code execution, and has not established that every listed issue was used. Seven
  CVEs: CVE-2026-160619 (9.2, MF, unsafe deserialization in a device integration; no login, but the attacker must
  be able to write a crafted file into a sensitive location), CVE-2026-160620 (9.2, NG and MF, rights derived from
  a normalised username so a registered look-alike name can gain an administrator''s rights), CVE-2026-160621 (7.5,
  MF, card number conversion scripts on installs upgraded from before 22.1.1, privileged user), CVE-2026-160616
  (7.1, any authenticated user with API access can change restricted settings), CVE-2026-160617 (7.1, authenticated
  read of sensitive settings), CVE-2026-150054 (6.3, weak Release Station token generation usable without login)
  and CVE-2026-160618 (5.9, privileged file write via scan destination). Versions 24.x and earlier get no fix. Upgrading
  does not evict an attacker: PaperCut asks for compromise checks on every server, and a wipe, rebuild and restore
  from a clean backup where compromise is suspected. Release Stations on separate computers stop connecting after
  the upgrade unless the 10 December hardening steps were done, and 25.0.15 lacks the Linux and macOS Print Provider
  fixes of 10 December.'
claims:
- text: PaperCut NG/MF 26.0.8 and 25.0.15 are available
  kind: fact
  owner: PaperCut
  source_url: https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/
  passage: PaperCut NG/MF 26.0.8 and 25.0.15 are now available.
- text: PaperCut reports targeted attacks on internet-facing servers; combining several flaws gives remote code
    execution on the Application Server
  kind: claim
  owner: PaperCut
  source_url: https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/
  passage: We’ve received reports of targeted attacks on internet-facing PaperCut servers. We’ve confirmed that
    combining several vulnerabilities can let an attacker run code remotely on the Application Server.
- text: Attacks chained up to four vulnerabilities
  kind: claim
  owner: PaperCut
  source_url: https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/
  passage: Attacks chained up to 4 vulnerabilities and multiple steps to obtain remote code execution.
- text: PaperCut has not established that every listed issue was used in an attack
  kind: claim
  owner: PaperCut
  source_url: https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/
  passage: We haven’t established that every issue listed here was used in an attack.
- text: All versions on Windows, Linux and macOS are affected
  kind: fact
  owner: PaperCut
  source_url: https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/
  passage: All versions of PaperCut NG and MF on Windows, Linux and macOS are impacted.
- text: 24.x and earlier get no fix
  kind: fact
  owner: PaperCut
  source_url: https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/
  passage: There’s no fix for these issues on 24.x or earlier.
- text: 'CVE-2026-160619: a PaperCut MF device integration deserialises untrusted data; unauthenticated, needs the
    ability to write a crafted file to a sensitive location'
  kind: fact
  owner: PaperCut
  source_url: https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/
  passage: An **unauthenticated** attacker with network access and the ability to write a crafted file into a sensitive
    location could execute arbitrary code with the privileges of the application server.
- text: 'CVE-2026-160620: access rights are determined from a normalised form of the username; an attacker could
    register a user whose name normalises to an administrator'
  kind: fact
  owner: PaperCut
  source_url: https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/
  passage: PaperCut MF/NG determines a user's access rights from a normalized form of their username rather than
    from the authenticated account.
- text: 'Post-compromise check: unexpected plug-ins in the server lib-ext directory or a missing, shortened or altered
    server.log'
  kind: post-compromise-check
  owner: PaperCut
  source_url: https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/
  passage: Unexpected plug-ins in `[install dir]/server/lib-ext/` (this directory usually contains no `*.jar` files
    for most installs) or a missing, shortened or altered `server.log` file.
- text: 'Post-compromise check: unfamiliar accounts, names mimicking an administrator, accounts created and quickly
    deleted, unexpected administrator-rights changes'
  kind: post-compromise-check
  owner: PaperCut
  source_url: https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/
  passage: Unfamiliar accounts, names that mimic an administrator’s, accounts created and quickly deleted, or unexpected
    changes to administrator rights.
- text: 'Detection: the product log message for a new internal account created through card self-registration is
    one the bulletin says to examine'
  kind: detection
  owner: PaperCut
  source_url: https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/
  passage: New internal user account created via card self-registration
- text: Upgrading alone does not remediate an existing compromise
  kind: post-compromise-check
  owner: PaperCut
  source_url: https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/
  passage: installing the update alone does not remediate an existing compromise
- text: 'If upgrade is delayed: keep inbound internet access blocked including reverse proxies and limit internal
    access'
  kind: interim-mitigation
  owner: PaperCut
  source_url: https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/
  passage: Keep inbound internet access blocked, including through reverse proxies. Limit internal access to trusted
    users and devices.
- text: Release Stations on separate computers stop connecting after the upgrade unless the 10 December hardening
    steps were completed
  kind: fact
  owner: PaperCut
  source_url: https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/
  passage: Release Stations on separate computers stop connecting after the upgrade unless you’ve completed the
    Release Station hardening steps from the 10 December bulletin.
- text: 25.0.15 does not include the Linux or macOS Print Provider fixes of 10 December
  kind: fact
  owner: PaperCut
  source_url: https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/
  passage: While 25.0.15 includes all fixes for vulnerabilities listed above, it does not include the Linux or macOS
    Print Provider fixes
- text: 'The Hacker News: PaperCut has not determined which combination of flaws was used'
  kind: claim
  owner: The Hacker News
  source_url: https://thehackernews.com/2026/12/papercut-ships-urgent-patches-after.html
  passage: The company is aware of a small number of targeted attacks and has not determined which combination of
    flaws was used in them.
evidence:
- quote: We’ve confirmed that combining several vulnerabilities can let an attacker run code remotely on the Application
    Server.
  attribution: PaperCut
  source_url: https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/
- quote: We received credible intelligence from multiple sources about active exploitation.
  attribution: PaperCut
  source_url: https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/
region_nexus: global; NCSC-CH published an advisory on the attacks on 2026-12-28
primary_sector_nexus: 'direct: print management is common in public administration and schools'
sector: public-sector
cves:
- CVE-2026-160619
- CVE-2026-160620
- CVE-2026-160621
- CVE-2026-160616
- CVE-2026-160617
- CVE-2026-150054
- CVE-2026-160618
cve_table:
- cve: CVE-2026-160619
  product: PaperCut MF
  cvss: 9.2
  cvss_version: '4.0'
  kev: false
  exploited: not stated per CVE; chain attacks reported
  affected: 26.x <= 26.0.7, 25.x <= 25.0.14, 24.x and earlier
  fixed: 26.0.8, 25.0.15
  type: deserialization of untrusted data (CWE-502)
  vector: network, device integration
  auth: none (needs file write to a sensitive location)
  source: https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/
- cve: CVE-2026-160620
  product: PaperCut NG, PaperCut MF
  cvss: 9.2
  cvss_version: '4.0'
  kev: false
  exploited: not stated per CVE; chain attacks reported
  affected: 26.x <= 26.0.7, 25.x <= 25.0.14, 24.x and earlier
  fixed: 26.0.8, 25.0.15
  type: improper Unicode handling, privilege escalation (CWE-176)
  vector: network, user registration with a look-alike name
  auth: none per CVSS vector (PR:N, attack requirements present)
  source: https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/
- cve: CVE-2026-160621
  product: PaperCut MF
  cvss: 7.5
  cvss_version: '4.0'
  kev: false
  exploited: not stated
  affected: installs upgraded from before 22.1.1 that kept the legacy setting
  fixed: 26.0.8, 25.0.15 (mitigated)
  type: insecure default, script execution (CWE-453)
  vector: network
  auth: privileged
  source: https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/
- cve: CVE-2026-160616
  product: PaperCut NG, PaperCut MF
  cvss: 7.1
  cvss_version: '4.0'
  kev: false
  exploited: not stated
  affected: 26.x <= 26.0.7, 25.x <= 25.0.14, 24.x and earlier
  fixed: 26.0.8, 25.0.15
  type: insufficient access control (CWE-1220)
  vector: network, external API
  auth: authenticated, non-privileged
  source: https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/
- cve: CVE-2026-160617
  product: PaperCut MF
  cvss: 7.1
  cvss_version: '4.0'
  kev: false
  exploited: not stated
  affected: 26.x <= 26.0.7, 25.x <= 25.0.14, 24.x and earlier
  fixed: 26.0.8, 25.0.15
  type: incomplete deny list, sensitive settings read (CWE-184)
  vector: network, external API from an allowed address
  auth: authenticated
  source: https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/
- cve: CVE-2026-150054
  product: PaperCut NG, PaperCut MF
  cvss: 6.3
  cvss_version: '4.0'
  kev: false
  exploited: not stated
  affected: 26.x <= 26.0.7, 25.x <= 25.0.14, 24.x and earlier
  fixed: 26.0.8, 25.0.15
  type: predictable token generation (CWE-341)
  vector: network, Release Station interface
  auth: none
  source: https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/
- cve: CVE-2026-160618
  product: PaperCut MF
  cvss: 5.9
  cvss_version: '4.0'
  kev: false
  exploited: not stated
  affected: 26.x <= 26.0.7, 25.x <= 25.0.14, 24.x and earlier
  fixed: 26.0.8, 25.0.15
  type: external control of file path (CWE-73)
  vector: network, external API with scan-to-folder configured
  auth: privileged
  source: https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/
techniques:
- T1190
- T1068
- T1136
affected_products:
- PaperCut NG
- PaperCut MF
entity_keys:
- product:papercut-ng
- product:papercut-mf
new_entities: []
relation_suggestions: []
verification: MULTI-SOURCE
confidence: HIGH
novelty: update-of:2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing
extended_notes: 'The second PaperCut entry (2026-12-27/cve-2026-94182-papercut-ng-mf-weak-authentication) also tells
  readers to block access until 26.0.8/25.0.15: it may need the same delta. The bulletin credits Aharon Shuvax,
  Ismail Kamran (Echo Secure), the Anthropic Threats team assisted by Claude, and Attack Delta for chain analysis.
  The bulletin also lists attacker-chosen names and an address as indicators; they are left out here on purpose,
  the entry can point to the bulletin. PaperCut states Hive, Pocket, Mobility Print and Print Deploy are not affected.
  CVE-2026-160619 was carried over to the next fire by the stream: it is covered here. None of the seven is in KEV
  (catalogue 2026.12.28). Upgrade checklist (Config Editor restricted to built-in admin, custom card scripts need
  an allow-list): https://www.papercut.com/kb/Main/26-0-8-upgrade-checklist/

  '

# S1#2
title: PaperCut NG/MF 26.0.8 and 25.0.15 are out with seven CVEs; NCSC-CH reports active exploitation
sources:
- url: https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/
  publisher: PaperCut
  date: '2026-12-29'
  role: primary
- url: https://security-hub.ncsc.admin.ch/#/posts/13424
  publisher: NCSC Switzerland (Cyber Security Hub)
  date: '2026-12-28'
  role: corroborating
- url: https://www.papercut.com/kb/Main/26-0-8-upgrade-checklist/
  publisher: PaperCut
  date: '2026-12-29'
  role: corroborating
discovery_trace: 'first seen at: revision watch (advance notice ''PaperCut NG/MF 26.0.8 and 25.0.15 released'')
  and ncsc-ch-security-hub post 13424 -> primary: PaperCut bulletin, URL https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/
  -> upgrade checklist, URL https://www.papercut.com/kb/Main/26-0-8-upgrade-checklist/'
summary: 'PaperCut released 26.0.8 and 25.0.15 (29 December AEDT, 28 December 23:00 UTC). It says targeted attacks
  on internet-facing servers chained up to four vulnerabilities into remote code execution on the Application Server,
  and all NG and MF versions on Windows, Linux and macOS are affected; 24.x and earlier get no fix; Hive, Pocket,
  Mobility Print and Print Deploy are not affected. CVEs: CVE-2026-160619 (9.2, unauthenticated Java deserialisation
  in an MF device integration, needs a crafted file written to a sensitive location), CVE-2026-160620 (9.2, a registered
  username that normalises to an administrator''s gets their rights, T1068), CVE-2026-160621 (7.5, legacy card-number
  scripts, high privilege), CVE-2026-160616 and -160617 (7.1, authenticated config change and sensitive-setting
  read), CVE-2026-150054 (6.3, predictable Release Station token, unauthenticated), CVE-2026-160618 (5.9, scan destination
  path). PaperCut has not established that every CVE was used. Upgrading does not remediate an existing compromise:
  check every server for unfamiliar or administrator-mimicking accounts (T1136.001), unexpected rights changes,
  new scan actions or Site Servers, unexpected plug-ins under [install dir]/server/lib-ext/ (T1505), a truncated
  server.log and unexplained outbound connections; the bulletin adds further log strings and an address to search
  for. Upgrade side effects: separate-computer Release Stations stop connecting until hardened, only the built-in
  admin account can edit Config Editor keys, and unlisted card-conversion scripts stop running; 25.0.15 lacks the
  10 December Linux and macOS Print Provider fixes. NCSC-CH''s post of 28 December marks the chain actively exploited.

  '
claims:
- text: 26.0.8 and 25.0.15 are available
  kind: fact
  owner: PaperCut
  source_url: https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/
  passage: '**PaperCut NG/MF 26.0.8 and 25.0.15 are now available.**'
- text: Combining several vulnerabilities lets an attacker run code remotely on the Application Server; targeted
    attacks on internet-facing servers were reported
  kind: claim
  owner: PaperCut
  source_url: https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/
  passage: We’ve confirmed that combining several vulnerabilities can let an attacker run code remotely on the Application
    Server.
- text: Attacks chained up to four vulnerabilities
  kind: claim
  owner: PaperCut
  source_url: https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/
  passage: Attacks chained up to 4 vulnerabilities and multiple steps to obtain remote code execution.
- text: All NG and MF versions on Windows, Linux and macOS are impacted
  kind: fact
  owner: PaperCut
  source_url: https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/
  passage: All versions of PaperCut NG and MF on Windows, Linux and macOS are impacted.
- text: No fix on 24.x or earlier
  kind: fact
  owner: PaperCut
  source_url: https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/
  passage: There’s no fix for these issues on 24.x or earlier.
- text: Hive, Pocket, Mobility Print and Print Deploy are not affected
  kind: fact
  owner: PaperCut
  source_url: https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/
  passage: '**PaperCut Hive, PaperCut Pocket, Mobility Print and Print Deploy** aren’t affected by the issues in
    this bulletin.'
- text: PaperCut has not established that every listed issue was used in an attack
  kind: claim
  owner: PaperCut
  source_url: https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/
  passage: We haven’t established that every issue listed here was used in an attack.
- text: Installing the update does not remediate an existing compromise
  kind: post-compromise-check
  owner: PaperCut
  source_url: https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/
  passage: installing the update alone does not remediate an existing compromise.
- text: 'Check every installation even if already upgraded: unfamiliar or administrator-mimicking accounts and unexpected
    rights changes'
  kind: detection
  owner: PaperCut
  source_url: https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/
  passage: Unfamiliar accounts, names that mimic an administrator’s, accounts created and quickly deleted, or unexpected
    changes to administrator rights.
- text: Unexpected plug-ins in server/lib-ext or a missing or altered server.log
  kind: detection
  owner: PaperCut
  source_url: https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/
  passage: Unexpected plug-ins in `[install dir]/server/lib-ext/` (this directory usually contains no `*.jar` files
    for most installs) or a missing, shortened or altered `server.log` file.
- text: Until upgraded keep inbound internet access blocked, reverse proxies included, and limit internal access
  kind: interim-mitigation
  owner: PaperCut
  source_url: https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/
  passage: Keep inbound internet access blocked, including through reverse proxies. Limit internal access to trusted
    users and devices.
- text: Some of the issues can be used by anyone who reaches the server from inside the network
  kind: exposure
  owner: PaperCut
  source_url: https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/
  passage: Some of these issues can be used by anyone who can reach the server from inside your network.
- text: 25.0.15 does not include the Linux or macOS Print Provider fixes of 10 December
  kind: fact
  owner: PaperCut
  source_url: https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/
  passage: it does not include the Linux or macOS Print Provider fixes described in the [10 December bulletin]
- text: Release Stations on separate computers stop connecting after the upgrade until hardened
  kind: fact
  owner: PaperCut
  source_url: https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/
  passage: Release Stations on separate computers stop connecting after the upgrade unless you’ve completed the
    Release Station hardening steps
- text: After the upgrade only the built-in admin account and configured administrators can change Config Editor
    settings
  kind: fact
  owner: PaperCut
  source_url: https://www.papercut.com/kb/Main/26-0-8-upgrade-checklist/
  passage: After the upgrade, only the built-in `admin` account (and specifically configured administrator accounts)
    can change settings in the Config Editor
- text: After the upgrade PaperCut only runs card-number conversion scripts on an approved list
  kind: fact
  owner: PaperCut
  source_url: https://www.papercut.com/kb/Main/26-0-8-upgrade-checklist/
  passage: After the upgrade, PaperCut only runs card number conversion scripts that are on an approved list.
- text: NCSC-CH marks the PaperCut multi-step chain as actively exploited
  kind: claim
  owner: NCSC Switzerland
  source_url: https://security-hub.ncsc.admin.ch/#/posts/13424
  passage: '**Current exploitation status**: Actively Exploited'
evidence:
- quote: We’ve confirmed that combining several vulnerabilities can let an attacker run code remotely on the Application
    Server.
  attribution: PaperCut
  source_url: https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/
- quote: '**Current exploitation status**: Actively Exploited'
  attribution: NCSC Switzerland
  source_url: https://security-hub.ncsc.admin.ch/#/posts/13424
region_nexus: Swiss national authority advisory (NCSC-CH); PaperCut print management is common in public administration
  and education
primary_sector_nexus: direct (print servers in public administration and schools)
sector: public-sector
cves:
- CVE-2026-160619
- CVE-2026-160620
- CVE-2026-160621
- CVE-2026-160616
- CVE-2026-160617
- CVE-2026-150054
- CVE-2026-160618
techniques:
- T1190
- T1068
- T1136.001
- T1505
affected_products:
- PaperCut NG
- PaperCut MF
entity_keys:
- product:papercut-ng
- product:papercut-mf
new_entities: []
relation_suggestions: []
verification: MULTI-SOURCE
confidence: HIGH
novelty: update-of:2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing
cve_table:
- cve: CVE-2026-160619
  product: PaperCut MF (device integration deserialisation)
  cvss: '9.2'
  cvss_version: '4.0'
  kev: false
  exploited: not stated per CVE; PaperCut reports chains of up to 4
  affected: 26.x up to 26.0.7, 25.x up to 25.0.14, 24.x and earlier
  fixed: 26.0.8; 25.0.15; no fix for 24.x or earlier
  type: rce
  vector: network
  auth: pre-auth
  source: https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/
- cve: CVE-2026-160620
  product: PaperCut MF/NG (Unicode username handling)
  cvss: '9.2'
  cvss_version: '4.0'
  kev: false
  exploited: not stated
  affected: as above
  fixed: 26.0.8; 25.0.15
  type: privilege-escalation
  vector: network
  auth: no privileges, needs user registration
  source: https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/
- cve: CVE-2026-160621
  product: PaperCut MF (card-number conversion scripts)
  cvss: '7.5'
  cvss_version: '4.0'
  kev: false
  exploited: not stated
  affected: installs upgraded from before 22.1.1 may keep legacy config
  fixed: mitigated in 26.0.8; 25.0.15
  type: rce
  vector: network
  auth: high privilege
  source: https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/
- cve: CVE-2026-160616
  product: PaperCut MF/NG (external API permission checks)
  cvss: '7.1'
  cvss_version: '4.0'
  kev: false
  exploited: not stated
  affected: as above
  fixed: 26.0.8; 25.0.15
  type: auth-bypass
  vector: network
  auth: authenticated, non-privileged
  source: https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/
- cve: CVE-2026-160617
  product: PaperCut MF (sensitive setting read)
  cvss: '7.1'
  cvss_version: '4.0'
  kev: false
  exploited: not stated
  affected: as above
  fixed: 26.0.8; 25.0.15
  type: info-disclosure
  vector: network
  auth: authenticated
  source: https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/
- cve: CVE-2026-150054
  product: PaperCut MF/NG (Release Station token generation)
  cvss: '6.3'
  cvss_version: '4.0'
  kev: false
  exploited: not stated
  affected: as above
  fixed: 26.0.8; 25.0.15
  type: auth-bypass
  vector: network
  auth: pre-auth
  source: https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/
- cve: CVE-2026-160618
  product: PaperCut MF (scan destination validation)
  cvss: '5.9'
  cvss_version: '4.0'
  kev: false
  exploited: not stated
  affected: as above, with a scan-to-folder action
  fixed: 26.0.8; 25.0.15
  type: path-traversal
  vector: network
  auth: privileged
  source: https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/
extended_notes: 'The same release changes the takeaway of 2026-12-27/cve-2026-94182-papercut-ng-mf-weak-authentication
  (the fixed release it waits for is now out; CVE-2026-150054 is a second Release Station token flaw). S8 claimed
  CVE-2026-160620 (lead L06) and S3 claimed a SecurityWeek article on the advance notice: merge. The NCSC-CH post
  was written before the release and still says patches are not available. PaperCut credits Anthropic''s Threats
  team (assisted by Claude) and Attack Delta among others; the advance notice says AI-generated chains are used.

  '

# S8#3
title: HaloPSA (Halo2Shell) is now exploited on unpatched self-hosted servers; fixed in 2.250.115 and 2.264.9; CVE-2026-160777
  and CVE-2026-160778 assigned
sources:
- url: https://status.haloservicesolutions.com/pages/incident/63ef45da7ee94905308a1a4a/6b318584f2a4d403d2308306
  publisher: Halo Service Solutions
  date: '2026-12-28'
  role: primary
- url: https://www.usehalo.com/checking-for-a-halo2shell-exploit
  publisher: Halo Service Solutions
  date: '2026-12-28'
  role: primary
- url: https://www.huntress.com/blog/halo2shell-halopsa
  publisher: Huntress
  date: '2026-12-28'
  role: corroborating
- url: https://www.bleepingcomputer.com/news/security/halopsa-urges-self-hosted-users-to-go-offline-amid-zero-day-attacks/
  publisher: BleepingComputer
  date: '2026-12-28'
  role: corroborating
- url: https://www.vulncheck.com/advisories/halopsa-2.250.115-and-beta-2.264.9-unauthenticated-authentication-bypass-via-slack-import-in-api-tickets
  publisher: VulnCheck
  date: '2026-12-28'
  role: corroborating
- url: https://www.vulncheck.com/advisories/halopsa-2.250.115-and-beta-2.264.9-missing-authorization-via-knowledge-base-article-vote-in-api-kbarticle-vote
  publisher: VulnCheck
  date: '2026-12-28'
  role: corroborating
discovery_trace: 'first seen at: S8 slice lead L05 -> cve-record CVE-2026-160777/160778 -> primary: Halo status
  page, URL https://status.haloservicesolutions.com/pages/incident/63ef45da7ee94905308a1a4a/6b318584f2a4d403d2308306
  -> pivot: Halo checking guide linked there, URL https://www.usehalo.com/checking-for-a-halo2shell-exploit -> WebSearch
  -> BleepingComputer and Huntress update'
summary: 'Halo''s status page reported on 28 December (the 15:58 UTC update) that the flaw is being exploited on
  some unpatched self-hosted instances; Huntress says its SOC saw active exploitation from 08:47 UTC, with one organisation
  affected, contained before escalation. Halo''s checking guide names the fixed versions, 2.250.115 (stable) and
  2.264.9 (beta), with every earlier stable or beta version affected. CVE-2026-160777 (unauthenticated bypass through
  the Slack-import flags on /api/Tickets leading to SQL execution and administrator API keys, CVSS 4.0 9.3) and
  CVE-2026-160778 (anonymous /api/kbarticle/vote accepting actions with permission checks skipped where the feedback
  option is configured, 9.2) are assigned by VulnCheck. Upgrading does not remove an attacker who already got in:
  Halo asks every self-hosted customer to run its checks on IIS logs, database records, files and w3wp.exe child
  processes, and to isolate the server and contact support on any hit. Halo says hosted instances are patched with
  no evidence of compromise and that unauthenticated functions stay disabled there for now.'
claims:
- text: Exploitation of the zero-day has been observed in some unpatched self-hosted instances
  kind: claim
  owner: Halo Service Solutions
  source_url: https://status.haloservicesolutions.com/pages/incident/63ef45da7ee94905308a1a4a/6b318584f2a4d403d2308306
  passage: Exploitation of the zero-day vulnerability published yesterday has now been observed in some unpatched
    self-hosted instances.
- text: Huntress SOC saw active exploitation from 08:47 UTC on 28 December, one organisation impacted
  kind: claim
  owner: Huntress
  source_url: https://www.huntress.com/blog/halo2shell-halopsa
  passage: On December 28 at 08:47 UTC, the Huntress SOC started seeing active exploitation of this vulnerability
    across our telemetry. As of December 28, we have seen one organization impacted by exploitation.
- text: Fixed in 2.250.115 (stable) and 2.264.9 (beta); every earlier stable or beta version is affected
  kind: fact
  owner: Halo Service Solutions
  source_url: https://www.usehalo.com/checking-for-a-halo2shell-exploit
  passage: '**Fixed versions:** 2.250.115 (stable) and 2.264.9 (beta). Every earlier stable or beta version is affected.'
- text: 'Exposure: self-hosted instances that are unpatched or were publicly accessible while unpatched after 08:00
    UTC on 28 December should be taken offline until patched and checked'
  kind: exposure
  owner: Halo Service Solutions
  source_url: https://status.haloservicesolutions.com/pages/incident/63ef45da7ee94905308a1a4a/6b318584f2a4d403d2308306
  passage: We strongly recommend that any self-hosted instances that remain unpatched, or that were publicly accessible
    while unpatched beyond 08:00 UTC today (28 December), are taken offline until the patch has been applied
- text: Upgrading does not remove an attacker who already got in
  kind: post-compromise-check
  owner: Halo Service Solutions
  source_url: https://www.usehalo.com/checking-for-a-halo2shell-exploit
  passage: Upgrading does not remove an attacker who already got in.
- text: 'Detection: the sign is three requests from one client address a few minutes apart (several anonymous POST
    /api/Tickets, POST /api/EmailStore, POST /api/EmailTemplate/preview), from a non-browser client, answered 2xx;
    each alone is normal use'
  kind: detection
  owner: Halo Service Solutions
  source_url: https://www.usehalo.com/checking-for-a-halo2shell-exploit
  passage: 'The sign is the three together: one client address, a few minutes apart, a client that is not a browser,
    and answers in the 200s.'
- text: 'Detection: a request path containing /Attachments/SentItems/ is the strongest sign in the IIS logs; search
    all retained logs'
  kind: detection
  owner: Halo Service Solutions
  source_url: https://www.usehalo.com/checking-for-a-halo2shell-exploit
  passage: A request whose path contains `/Attachments/SentItems/` is the strongest sign in the logs
- text: 'Detection: cmd.exe, powershell.exe or an unknown executable started by w3wp.exe or wkhtmltoimage.exe'
  kind: detection
  owner: Halo Service Solutions
  source_url: https://www.usehalo.com/checking-for-a-halo2shell-exploit
  passage: '`cmd.exe`, `powershell.exe` or an unknown `.exe` started by `w3wp.exe` or by `wkhtmltoimage.exe`.'
- text: 'Limit: IIS logs hold neither the request body nor the API key header, so one line alone cannot be told
    apart from normal use'
  kind: detection
  owner: Halo Service Solutions
  source_url: https://www.usehalo.com/checking-for-a-halo2shell-exploit
  passage: IIS logs hold neither the request body nor the API key header, so one line alone cannot be told apart
    from normal use.
- text: 'Limit: the tool deletes its email, ticket, workflow and template and a clean result does not rule out compromise'
  kind: post-compromise-check
  owner: Halo Service Solutions
  source_url: https://www.usehalo.com/checking-for-a-halo2shell-exploit
  passage: A clean result lowers the chance that the server was compromised but does not rule it out.
- text: 'Hardening: the Halo SQL Server account should not be sysadmin and xp_cmdshell should be disabled'
  kind: interim-mitigation
  owner: Halo Service Solutions
  source_url: https://status.haloservicesolutions.com/pages/incident/63ef45da7ee94905308a1a4a/6b318584f2a4d403d2308306
  passage: ensuring that it does not have the sysadmin role, and that xp\_cmdshell is disabled
- text: Huntress lists self-service portal settings for on-premise customers that require login
  kind: interim-mitigation
  owner: Huntress
  source_url: https://www.huntress.com/blog/halo2shell-halopsa
  passage: Require Users to login to access the portal
- text: 'CVE-2026-160777: anonymous requests with the Slack import flags on /api/Tickets are treated as trusted
    import; SQL runs as the HaloPSA database login'
  kind: fact
  owner: VulnCheck
  source_url: https://www.vulncheck.com/advisories/halopsa-2.250.115-and-beta-2.264.9-unauthenticated-authentication-bypass-via-slack-import-in-api-tickets
  passage: causes an anonymous request to be treated as a trusted import
- text: 'CVE-2026-160778: anonymous /api/kbarticle/vote processes supplied actions with permission checks skipped,
    on instances with the required feedback configuration'
  kind: exposure
  owner: VulnCheck
  source_url: https://www.vulncheck.com/advisories/halopsa-2.250.115-and-beta-2.264.9-missing-authorization-via-knowledge-base-article-vote-in-api-kbarticle-vote
  passage: Unauthenticated attackers can exploit this on instances with the required feedback configuration to perform
    privileged actions without authentication.
- text: 'BleepingComputer: hackers are exploiting the flaw in unpatched self-hosted platforms after the exploit
    became public'
  kind: claim
  owner: BleepingComputer
  source_url: https://www.bleepingcomputer.com/news/security/halopsa-urges-self-hosted-users-to-go-offline-amid-zero-day-attacks/
  passage: Hackers are exploiting a critical vulnerability in unpatched, self-hosted HaloPSA platforms used by IT
    service providers, after the exploit code became publicly available.
evidence:
- quote: Exploitation of the zero-day vulnerability published yesterday has now been observed in some unpatched
    self-hosted instances.
  attribution: Halo Service Solutions
  source_url: https://status.haloservicesolutions.com/pages/incident/63ef45da7ee94905308a1a4a/6b318584f2a4d403d2308306
- quote: Upgrading does not remove an attacker who already got in.
  attribution: Halo Service Solutions
  source_url: https://www.usehalo.com/checking-for-a-halo2shell-exploit
- quote: the Huntress SOC started seeing active exploitation of this vulnerability across our telemetry
  attribution: Huntress
  source_url: https://www.huntress.com/blog/halo2shell-halopsa
region_nexus: global; hosted platform serves EU and other regions
primary_sector_nexus: 'indirect: IT providers and internal IT teams running HaloPSA for public bodies'
sector: technology
cves:
- CVE-2026-160777
- CVE-2026-160778
cve_table:
- cve: CVE-2026-160777
  product: Halo Service Solutions HaloPSA
  cvss: 9.3
  cvss_version: '4.0'
  kev: false
  exploited: yes (Halo, Huntress)
  affected: < 2.250.115; 2.251.0 to < 2.264.9
  fixed: 2.250.115 (stable), 2.264.9 (beta)
  type: authentication bypass (CWE-288)
  vector: network, /api/Tickets
  auth: none
  source: https://www.vulncheck.com/advisories/halopsa-2.250.115-and-beta-2.264.9-unauthenticated-authentication-bypass-via-slack-import-in-api-tickets
- cve: CVE-2026-160778
  product: Halo Service Solutions HaloPSA
  cvss: 9.2
  cvss_version: '4.0'
  kev: false
  exploited: not separately stated
  affected: < 2.250.115; 2.251.0 to < 2.264.9
  fixed: 2.250.115 (stable), 2.264.9 (beta)
  type: missing authorization (CWE-862)
  vector: network, /api/kbarticle/vote
  auth: none (needs the feedback configuration)
  source: https://www.vulncheck.com/advisories/halopsa-2.250.115-and-beta-2.264.9-missing-authorization-via-knowledge-base-article-vote-in-api-kbarticle-vote
techniques:
- T1190
- T1098
- T1059.001
- T1059.003
- T1134.001
affected_products:
- Halo Service Solutions HaloPSA
entity_keys:
- product:halopsa
new_entities: []
relation_suggestions: []
verification: MULTI-SOURCE
confidence: HIGH
novelty: update-of:2026-12-28/halopsa-halo2shell-public-exploit-chain-for-unauthenticated
extended_notes: 'Superseded statements in the entry: no fixed version named, no CVE id (BleepingComputer still wrote
  on 28 December that no CVE ids were released, but the CVE records and VulnCheck advisories now carry them), no
  exploitation observed. The action "take offline until a fixed version exists" becomes "upgrade to 2.250.115 or
  2.264.9, preserving IIS logs and a database backup first, then run Halo''s checks". Halo''s guide and Huntress
  publish addresses and user-agent strings; they are left out here on purpose. The Halo guide also gives SQL queries
  and PowerShell searches, which the entry can point to. Halo says an RCA is expected within seven days and unauthenticated
  functions on hosted instances are being re-enabled later. Neither CVE is in KEV (catalogue 2026.12.28). Also from
  the status page: Halo says it is not aware of further flaws in anonymous endpoints.

  '

# S8#1
title: 'CVE-2026-152654: CISA adds the SonicWall SMA 1000 management API authentication bypass to KEV (2026-12-28);
  SonicWall still calls exploitation unconfirmed'
sources:
- url: https://www.cisa.gov/news-events/alerts/2026/12/28/cisa-adds-three-known-exploited-vulnerabilities-catalog
  publisher: CISA
  date: '2026-12-28'
  role: primary
- url: https://psirt.global.sonicwall.com/vuln-detail/SNWLID-2026-0024
  publisher: SonicWall PSIRT
  date: '2026-12-17'
  role: corroborating
- url: https://security-hub.ncsc.admin.ch/#/posts/13396
  publisher: NCSC-CH
  date: '2026-12-18'
  role: corroborating
discovery_trace: 'first seen at: S8 slice row due-2c42f1f4 (stream: CISA KEV since 2026-12-28) -> primary: CISA
  alert, URL https://www.cisa.gov/news-events/alerts/2026/12/28/cisa-adds-three-known-exploited-vulnerabilities-catalog
  (found with WebSearch limited to cisa.gov) -> vendor advisory read fresh, URL https://psirt.global.sonicwall.com/vuln-detail/SNWLID-2026-0024
  -> ncsc-csh post 13396, URL https://security-hub.ncsc.admin.ch/#/posts/13396'
summary: 'CISA added CVE-2026-152654 to the Known Exploited Vulnerabilities catalogue on 2026-12-28, citing evidence
  of active exploitation, with a due date of 2026-12-31 for US federal agencies, forensic triage marked required
  and ransomware use marked unknown. SonicWall''s advisory, read fresh this run, is unchanged at revision 1.0 of
  2026-12-17: it reports suspected exploitation attempts and calls exploitation affecting customer systems unconfirmed.
  NCSC-CH''s Cyber Security Hub has listed the flaw as "Actively Exploited" since 2026-12-18, and CERT-FR alert
  CERTFR-2026-ALE-024 is still at its initial version of 2026-12-18. The flaw, the fix (12.4.3-04052 or higher),
  the workarounds (limit TCP 8443 to administrative networks, block inbound TCP 22 upstream) and the compromise
  checks are unchanged. What moves for a defender: a second official exploitation signal, so an appliance whose
  management interface was ever reachable from untrusted networks needs the compromise check as well as the upgrade.'
claims:
- text: CISA added CVE-2026-152654 to KEV on 2026-12-28 based on evidence of active exploitation
  kind: claim
  owner: CISA
  source_url: https://www.cisa.gov/news-events/alerts/2026/12/28/cisa-adds-three-known-exploited-vulnerabilities-catalog
  passage: evidence of active exploitation
- text: 'KEV record: due date 2026-12-31, ransomware use unknown, forensic triage required (data read from the KEV
    JSON feed; cite the alert page)'
  kind: fact
  owner: CISA
  source_url: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
  passage: '"dueDate": "2026-12-31", "knownRansomwareCampaignUse": "Unknown", "forensicTriage": "Yes"'
- text: SonicWall reports suspected exploitation attempts; exploitation affecting customer systems remains unconfirmed
  kind: claim
  owner: SonicWall PSIRT
  source_url: https://psirt.global.sonicwall.com/vuln-detail/SNWLID-2026-0024
  passage: SonicWall has been made aware of suspected exploitation attempts targeting this vulnerability. However,
    exploitation affecting customer systems remains unconfirmed.
- text: NCSC-CH lists the current exploitation status as Actively Exploited
  kind: claim
  owner: NCSC-CH
  source_url: https://security-hub.ncsc.admin.ch/#/posts/13396
  passage: 'Current exploitation status**: Actively Exploited'
- text: Fixed in 12.4.3-04052 (platform-hotfix) and higher on SMA1000 models 6210, 7210 and 8200v
  kind: fact
  owner: SonicWall PSIRT
  source_url: https://psirt.global.sonicwall.com/vuln-detail/SNWLID-2026-0024
  passage: 12.4.3-04052 (platform-hotfix) and higher versions.
- text: 'Compromise check: management API requests from outside administrative networks, especially successful ones
    with no associated administrator login'
  kind: post-compromise-check
  owner: SonicWall PSIRT
  source_url: https://psirt.global.sonicwall.com/vuln-detail/SNWLID-2026-0024
  passage: Management API requests from addresses outside your administrative networks, especially requests that
    succeeded without an associated administrator login.
- text: 'Workaround: allow TCP 8443 only from trusted administrative networks via an upstream firewall or ACL'
  kind: interim-mitigation
  owner: SonicWall PSIRT
  source_url: https://psirt.global.sonicwall.com/vuln-detail/SNWLID-2026-0024
  passage: Allow connections to the management interface (TCP 8443) only from trusted administrative networks, using
    an upstream firewall or access control list.
evidence:
- quote: evidence of active exploitation
  attribution: CISA
  source_url: https://www.cisa.gov/news-events/alerts/2026/12/28/cisa-adds-three-known-exploited-vulnerabilities-catalog
- quote: exploitation affecting customer systems remains unconfirmed
  attribution: SonicWall PSIRT
  source_url: https://psirt.global.sonicwall.com/vuln-detail/SNWLID-2026-0024
region_nexus: global; NCSC-CH advisory published for Swiss operators
primary_sector_nexus: 'direct: remote-access appliance used by public administrations'
sector: public-sector
cves:
- CVE-2026-152654
cve_table:
- cve: CVE-2026-152654
  product: SonicWall SMA 1000 (6210, 7210, 8200v)
  cvss: 9.8
  cvss_version: '3.0'
  kev: true
  exploited: 'KEV 2026-12-28; vendor: suspected attempts, unconfirmed'
  affected: 12.4.3-03670 (platform-hotfix) and older 12.4.x
  fixed: 12.4.3-04052 (platform-hotfix) and higher
  type: authentication bypass (CWE-288)
  vector: network, management console REST API
  auth: none
  source: https://psirt.global.sonicwall.com/vuln-detail/SNWLID-2026-0024
techniques:
- T1190
affected_products:
- SonicWall SMA 1000
entity_keys:
- product:sonicwall-sma-1000
new_entities: []
relation_suggestions: []
verification: MULTI-SOURCE
confidence: HIGH
novelty: update-of:2026-12-18/cve-2026-152654-sonicwall-sma-1000-management-api
extended_notes: 'The entry states that the KEV catalogue did not list the CVE as of 2026-12-18; that is now superseded.
  Looked for and not found: any new SonicWall revision (still 1.0), a named actor or victim, and a public exploit
  I could verify. Search aggregators disagree on whether a GitHub proof of concept exists; I did not verify it and
  carry no claim on it. The CISA alert page was read with WebFetch (no cached body). The same alert also adds CVE-2026-139968
  (Movable Type) and CVE-2026-155261 (Rocket Terminal Emulator) to KEV.

  '


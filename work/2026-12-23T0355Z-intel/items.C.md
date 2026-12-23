# S1#3
title: 'Webmin through 2.680: unauthenticated login bypass to root when full PAM conversations are enabled, no fixed
  release yet (CVE-2026-156569)'
sources:
- url: https://www.vulncheck.com/advisories/webmin-through-2.680-authentication-bypass-via-pam-conversation-login-field-injection
  publisher: VulnCheck (CNA advisory)
  date: '2026-12-21'
  role: primary
- url: https://github.com/advisories/GHSA-jm36-574g-7jfh
  publisher: GitHub Advisory Database (GHSA-jm36-574g-7jfh)
  date: '2026-12-21'
  role: corroborating
- url: https://github.com/webmin/webmin/commit/c65f8296891ad2b2fa740810a78359edcff68d40
  publisher: Webmin project (fix commit)
  date: '2026-11-29'
  role: primary
- url: https://raw.githubusercontent.com/0x45dd/CVE-2026-156569/main/README.md
  publisher: Planck Defense and Aerospace (analysis and check script)
  date: '2026-12-21'
  role: corroborating
- url: https://webmin.com/security/
  publisher: Webmin (security page)
  date: '2026-11-16'
  role: corroborating
- url: https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5487
  publisher: BSI CERT-Bund (WID-SEC-2026-5487)
  date: '2026-12-21'
  role: corroborating
- url: https://cyber.gc.ca/en/alerts-advisories/webmin-security-advisory-av26-1296
  publisher: Canadian Centre for Cyber Security (AV26-1296)
  date: '2026-12-22'
  role: corroborating
discovery_trace: 'first seen at: bsi-de probe, URL https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5487
  -> pivot: GitHub advisory, URL https://github.com/advisories/GHSA-jm36-574g-7jfh -> primary: VulnCheck CNA advisory,
  URL https://www.vulncheck.com/advisories/webmin-through-2.680-authentication-bypass-via-pam-conversation-login-field-injection
  and Webmin fix commit, URL https://github.com/webmin/webmin/commit/c65f8296891ad2b2fa740810a78359edcff68d40'
summary: 'VulnCheck published CVE-2026-156569 on 2026-12-21 (CVSS 4.0 9.3): in miniserv''s full PAM conversation
  login, whitespace injected into the login name or the Host header shifts the fields of the reply the login process
  parses, so a failed login reads as success and yields a root session with OS command execution. The upstream fix
  commit narrows the precondition to PAM conversation logins and PAM-only users both enabled, and Webmin''s security
  page says full PAM conversations are not on by default. The fixes are upstream commits of 2026-11-29 and 2026-12-20,
  after the 2.680 release, and Planck''s analysis states 2.680 was still the latest and affected release on 2026-12-21.
  Webmin''s security page lists a remote root via full PAM conversations under ''Webmin prior to 2.680'', which
  conflicts with the CVE record''s ''through 2.680'' and leaves open whether that is the same flaw; the Canadian
  Cyber Centre''s AV26-1296 (2026-12-22) also lists Usermin up to 2.580 as affected, which the CVE record does not
  name. Planck built a working proof of concept and withholds it until a fixed release ships; the flaw is not in
  KEV (checked 2026-12-23) and no exploitation is reported. Mitigation: turn off ''Support full PAM conversations?''
  or PAM-only logins and limit port 10000 to trusted addresses; hunt requests to /pam_login.cgi in miniserv.log
  and review the Webmin Actions Log, new accounts, SSH keys and cron jobs.'
claims:
- text: Webmin through 2.680 has a pre-auth bypass in full PAM conversation login
  kind: claim
  owner: VulnCheck
  source_url: https://www.vulncheck.com/advisories/webmin-through-2.680-authentication-bypass-via-pam-conversation-login-field-injection
  passage: Webmin through 2.680 contains an authentication bypass vulnerability in miniserv's full PAM conversation
    login that allows unauthenticated attackers to forge successful logins via whitespace field injection.
- text: Root sessions and OS command execution
  kind: claim
  owner: VulnCheck
  source_url: https://www.vulncheck.com/advisories/webmin-through-2.680-authentication-bypass-via-pam-conversation-login-field-injection
  passage: Attackers can insert spaces and extra fields into the Host header or username so a failed PAM login is
    parsed as success, gaining root sessions and executing OS commands.
- text: 'CVSS 3.1 vector: network, no privileges'
  kind: fact
  owner: GitHub Advisory Database
  source_url: https://github.com/advisories/GHSA-jm36-574g-7jfh
  passage: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H
- text: Needs PAM conversation logins and PAM-only users
  kind: fact
  owner: Webmin
  source_url: https://github.com/webmin/webmin/commit/c65f8296891ad2b2fa740810a78359edcff68d40
  passage: This could happen only when PAM conversation logins and PAM-only users were both enabled.
- text: Full PAM conversations are not on by default
  kind: fact
  owner: Webmin
  source_url: https://webmin.com/security/
  passage: If the option to use full PAM conversions is active (which it is not by default), an attacker can send
    a login request that grants remote root access!
- text: 2.680 was the latest release and affected on 2026-12-21
  kind: claim
  owner: Planck
  source_url: https://raw.githubusercontent.com/0x45dd/CVE-2026-156569/main/README.md
  passage: The latest release on 2026-12-21 was still 2.680, which is affected
- text: PoC withheld until a patched release
  kind: claim
  owner: Planck
  source_url: https://raw.githubusercontent.com/0x45dd/CVE-2026-156569/main/README.md
  passage: THE FULL PROOF OF CONCEPT WILL BE RELEASED IN THIS REPOSITORY AS SOON AS A PATCHED WEBMIN RELEASE IS
    PUBLISHED.
- text: 'Mitigation: turn off full PAM conversations'
  kind: claim
  owner: Planck
  source_url: https://raw.githubusercontent.com/0x45dd/CVE-2026-156569/main/README.md
  passage: Turn off "Support full PAM conversations?" in Webmin Configuration, under Authentication.
- text: CCCS also lists Usermin up to 2.580
  kind: claim
  owner: Canadian Centre for Cyber Security
  source_url: https://cyber.gc.ca/en/alerts-advisories/webmin-security-advisory-av26-1296
  passage: Prior to or equal to 2.580
- text: Hunt pam_login.cgi requests
  kind: claim
  owner: Planck
  source_url: https://raw.githubusercontent.com/0x45dd/CVE-2026-156569/main/README.md
  passage: Review requests to `/pam_login.cgi` in the miniserv log
evidence:
- quote: Webmin through 2.680 contains an authentication bypass vulnerability in miniserv's full PAM conversation
    login that allows unauthenticated attackers to forge successful logins via whitespace field injection.
  attribution: VulnCheck
  source_url: https://www.vulncheck.com/advisories/webmin-through-2.680-authentication-bypass-via-pam-conversation-login-field-injection
- quote: If the option to use full PAM conversions is active (which it is not by default), an attacker can send
    a login request that grants remote root access!
  attribution: Webmin
  source_url: https://webmin.com/security/
region_nexus: global
primary_sector_nexus: indirect
sector: public-sector
cves:
- CVE-2026-156569
techniques:
- T1190
- T1059.004
affected_products:
- Webmin
entity_keys: []
new_entities:
- key: product:webmin
  type: product
  name: Webmin
  aliases: []
  summary: Web-based administration interface for Unix-like servers (BSI WID-SEC-2026-5487, 2026-12-21).
relation_suggestions: []
verification: MULTI-SOURCE
confidence: HIGH
novelty: new
extended_notes: 'CISA-ADP SSVC on the CVE record: exploitation none, automatable yes, impact total. BSI lists the
  Planck repository as a PoC, but the repository withholds the exploit. Check script reads local miniserv.conf (pam_conv=1
  and pamany set). Planck says a fourth upstream commit, 7136c01b, corrects the Host-header check and is not listed
  in the CVE record, so hand backports need it too. Priority driver is the missing fixed release plus a public analysis
  and fix commits; the non-default configuration lowers it.'
cve_table:
- cve: CVE-2026-156569
  product: Webmin
  cvss: 9.3 (CVSS 4.0); 9.8 (CVSS 3.1)
  epss: null
  kev: false
  exploited: no report
  affected: through 2.680 (CVE record); requires full PAM conversations and PAM-only users
  fixed: no fixed release at 2026-12-21 (latest 2.680); upstream commits 722aaa74, c65f8296, 6c450ef9
  type: auth-bypass to RCE
  vector: network
  auth: pre-auth
  source: https://www.vulncheck.com/advisories/webmin-through-2.680-authentication-bypass-via-pam-conversation-login-field-injection

# S1#4
title: 'Proxmox VE: console access to one container or VM can lead to root on the hypervisor; update spiceterm 3.4.3
  and vncterm 1.9.3 (PSA-2026-00144-1)'
sources:
- url: https://forum.proxmox.com/threads/proxmox-virtual-environment-security-advisories.149331/post-878811
  publisher: Proxmox (PSA-2026-00144-1 and PSA-2026-00136-1)
  date: '2026-12-22'
  role: primary
- url: https://johnjean.io/advisories/proxmox-ve-hypervisor-takeover-from-console/
  publisher: John JEAN (discoverer's advisory)
  date: '2026-12-22'
  role: primary
- url: https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-164548
  publisher: ENISA EUVD (CVE-2026-157312)
  date: '2026-12-22'
  role: corroborating
- url: https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-165072
  publisher: ENISA EUVD (CVE-2026-158251)
  date: '2026-12-22'
  role: corroborating
discovery_trace: 'first seen at: enisa-euvd window (slice.S1), CVE-2026-157312 / CVE-2026-158251 -> primary: Proxmox
  advisories thread, URL https://forum.proxmox.com/threads/proxmox-virtual-environment-security-advisories.149331/post-878811
  -> discoverer''s advisory, URL https://johnjean.io/advisories/proxmox-ve-hypervisor-takeover-from-console/'
summary: 'Proxmox advisory PSA-2026-00144-1 (2026-12-22) fixes flaws in spiceterm and vncterm, the root processes
  that serve SPICE and noVNC consoles, which let an authenticated user with console access run code as root on the
  host. John JEAN, who reported them, says an account holding only VM.Console on one container (the built-in PVEVMUser
  role) is enough in a default configuration, through two independent paths: an out-of-bounds write and memory disclosure
  in spiceterm from unchecked console size and clipboard length (CVE-2026-157312 and CVE-2026-157313; also needs
  the SPICE proxy) or an out-of-bounds write in the Tight encoder of the LibVNCServer embedded in vncterm (CVE-2026-157866;
  needs only the API on port 8006). Changing the viewer in the web interface does not help because the account calls
  the API itself, and a VM console is reachable where its display is a serial terminal, which a PVEVMAdmin can set
  on its own VM; Proxmox says xterm.js consoles are not affected. Fixes: spiceterm 3.4.3 and vncterm 1.9.3; LibVNCServer
  fixed its main branch but has no fixed release. The discoverer does not publish the exploit code, no exploitation
  is reported and none of these ids is in KEV. In the same wave, PSA-2026-00136-1 fixes a command injection through
  SDN subnet identifiers (CVE-2026-158251) that gives a PVESDNAdmin holder command execution, in libpve-network-api-perl
  1.6.16.'
claims:
- text: Authenticated console users could run code as root on the host
  kind: claim
  owner: Proxmox
  source_url: https://forum.proxmox.com/threads/proxmox-virtual-environment-security-advisories.149331/post-878811
  passage: The issues allowed an authenticated attacker with access to such consoles to run arbitrary code as root
    user on the host.
- text: xterm.js consoles not affected
  kind: fact
  owner: Proxmox
  source_url: https://forum.proxmox.com/threads/proxmox-virtual-environment-security-advisories.149331/post-878811
  passage: xterm.js-based consoles were not affected.
- text: Fixed spiceterm 3.4.3
  kind: fact
  owner: Proxmox
  source_url: https://forum.proxmox.com/threads/proxmox-virtual-environment-security-advisories.149331/post-878811
  passage: spiceterm >= 3.4.3
- text: Fixed vncterm 1.9.3
  kind: fact
  owner: Proxmox
  source_url: https://forum.proxmox.com/threads/proxmox-virtual-environment-security-advisories.149331/post-878811
  passage: vncterm >= 1.9.3
- text: SDN command injection needs PVESDNAdmin
  kind: fact
  owner: Proxmox
  source_url: https://forum.proxmox.com/threads/proxmox-virtual-environment-security-advisories.149331/post-878811
  passage: A privilege level of PVESDNAdmin or equivalent is needed to execute such an attack.
- text: SDN fix version
  kind: fact
  owner: Proxmox
  source_url: https://forum.proxmox.com/threads/proxmox-virtual-environment-security-advisories.149331/post-878811
  passage: libpve-network-api-perl >= 1.6.16
- text: Console right on one container is enough, two ways
  kind: claim
  owner: John JEAN
  source_url: https://johnjean.io/advisories/proxmox-ve-hypervisor-takeover-from-console/
  passage: an account that only holds the console right on one container runs commands as root on the hypervisor,
    in two independent ways
- text: PVEVMUser holds VM.Console
  kind: claim
  owner: John JEAN
  source_url: https://johnjean.io/advisories/proxmox-ve-hypervisor-takeover-from-console/
  passage: The built-in role `PVEVMUser` holds this right
- text: Path II needs only the API port and nothing inside the container
  kind: claim
  owner: John JEAN
  source_url: https://johnjean.io/advisories/proxmox-ve-hypervisor-takeover-from-console/
  passage: the API port alone, and nothing inside the container.
- text: Viewer selection does not matter
  kind: claim
  owner: John JEAN
  source_url: https://johnjean.io/advisories/proxmox-ve-hypervisor-takeover-from-console/
  passage: the viewer selected in the web interface does not matter, since the account calls the API itself.
- text: LibVNCServer has no fixed release
  kind: claim
  owner: John JEAN
  source_url: https://johnjean.io/advisories/proxmox-ve-hypervisor-takeover-from-console/
  passage: without a fixed release so far
- text: PoC not published
  kind: claim
  owner: John JEAN
  source_url: https://johnjean.io/advisories/proxmox-ve-hypervisor-takeover-from-console/
  passage: We do not publish it. The Proxmox security team can have it on request.
- text: CVSS 4.0 9.4 for CVE-2026-157312
  kind: fact
  owner: ENISA EUVD
  source_url: https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-164548
  passage: CVSS 4.0 base score 9.4
- text: CVSS 4.0 9.4 for CVE-2026-158251
  kind: fact
  owner: ENISA EUVD
  source_url: https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-165072
  passage: CVSS 4.0 base score 9.4
evidence:
- quote: The issues allowed an authenticated attacker with access to such consoles to run arbitrary code as root
    user on the host.
  attribution: Proxmox
  source_url: https://forum.proxmox.com/threads/proxmox-virtual-environment-security-advisories.149331/post-878811
- quote: an account that only holds the console right on one container runs commands as root on the hypervisor,
    in two independent ways
  attribution: John JEAN
  source_url: https://johnjean.io/advisories/proxmox-ve-hypervisor-takeover-from-console/
region_nexus: global
primary_sector_nexus: indirect
sector: public-sector
cves:
- CVE-2026-157312
- CVE-2026-157313
- CVE-2026-157866
- CVE-2026-158251
techniques:
- T1611
- T1068
affected_products:
- Proxmox VE
- LibVNCServer
entity_keys:
- product:proxmox-ve
new_entities: []
relation_suggestions: []
verification: MULTI-SOURCE
confidence: HIGH
novelty: new
extended_notes: 'Exposure: any node where non-administrators hold console rights (tenants, hosting customers, delegated
  VM owners, students). On an admin-only host the discoverer says nobody is in that position. Post-patch check:
  the advisory''s D sections show what a failed attempt leaves (task ends with signal 11 for vncterm/spiceterm).
  CISA-ADP SSVC on CVE-2026-157312: exploitation poc. CVE-2026-157310/157311 (vncterm/spiceterm terminal emulator
  OOB writes) are part of the same fix.'
cve_table:
- cve: CVE-2026-157312
  product: Proxmox VE spiceterm
  cvss: '9.4'
  epss: null
  kev: false
  exploited: no report
  affected: spiceterm before 3.4.3
  fixed: spiceterm 3.4.3
  type: heap overflow (hypervisor escape from console)
  vector: network
  auth: low-privilege (VM.Console)
  source: https://forum.proxmox.com/threads/proxmox-virtual-environment-security-advisories.149331/post-878811
- cve: CVE-2026-157313
  product: Proxmox VE spiceterm
  cvss: null
  epss: null
  kev: false
  exploited: no report
  affected: spiceterm before 3.4.3
  fixed: spiceterm 3.4.3
  type: memory disclosure / out-of-bounds write
  vector: network
  auth: low-privilege (VM.Console)
  source: https://johnjean.io/advisories/proxmox-ve-hypervisor-takeover-from-console/
- cve: CVE-2026-157866
  product: LibVNCServer (embedded in vncterm)
  cvss: '9.3'
  epss: null
  kev: false
  exploited: no report
  affected: LibVNCServer 0.9.9 through 0.9.15; vncterm before 1.9.3
  fixed: vncterm 1.9.3; LibVNCServer main branch only
  type: heap out-of-bounds write
  vector: network
  auth: low-privilege (VM.Console)
  source: https://johnjean.io/advisories/proxmox-ve-hypervisor-takeover-from-console/
- cve: CVE-2026-158251
  product: Proxmox VE libpve-network-api-perl
  cvss: '9.4'
  epss: null
  kev: false
  exploited: no report
  affected: before 1.6.16
  fixed: 1.6.16
  type: OS command injection
  vector: network
  auth: high-privilege (PVESDNAdmin)
  source: https://forum.proxmox.com/threads/proxmox-virtual-environment-security-advisories.149331/post-878811

# S1#5
title: Grafana SQL expressions memory corruption lets a Viewer, or an anonymous visitor, crash the server and possibly
  run code (CVE-2026-142621)
sources:
- url: https://grafana.com/security/security-advisories/cve-2026-142621
  publisher: Grafana Labs (security advisory)
  date: '2026-12-22'
  role: primary
- url: https://github.com/grafana/grafana/releases/tag/v13.4.1
  publisher: Grafana (13.4.1 release notes)
  date: '2026-12-22'
  role: corroborating
- url: https://github.com/grafana/grafana/releases/tag/v13.1.13
  publisher: Grafana (13.1.13 release notes)
  date: '2026-12-22'
  role: corroborating
- url: https://github.com/grafana/grafana/releases/tag/v13.2.9
  publisher: Grafana (13.2.9 release notes)
  date: '2026-12-22'
  role: corroborating
- url: https://github.com/grafana/grafana/releases/tag/v13.3.4
  publisher: Grafana (13.3.4 release notes)
  date: '2026-12-22'
  role: corroborating
- url: https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-164945
  publisher: ENISA EUVD
  date: '2026-12-22'
  role: corroborating
discovery_trace: 'first seen at: enisa-euvd window (slice.S1), CVE-2026-142621 -> primary: Grafana security advisory,
  URL https://grafana.com/security/security-advisories/cve-2026-142621 -> fix builds: Grafana releases, URL https://github.com/grafana/grafana/releases/tag/v13.4.1'
summary: 'Grafana published CVE-2026-142621 (CVSS 4.0 9.2) on 2026-12-22: a race condition in the SQL expressions
  feature can corrupt server memory when a crafted SQL expression using a recursive common table expression in a
  grouped query is submitted, which can crash Grafana and, per Grafana, could be used to execute code as the Grafana
  process. The Viewer role is enough, including anonymous visitors where anonymous Viewer access is enabled. SQL
  expressions are enabled by default from Grafana 13.1.0; earlier affected versions are exposed only with the sqlExpressions
  feature toggle on, and disabling that toggle prevents the issue. The release notes of 13.1.13, 13.2.9, 13.3.4
  and 13.4.1 list the fix; the CVE''s EUVD record also lists 12.1.10, 12.2.8, 12.3.6, 12.4.2 and 13.0.0, for which
  no fixed build appears in what was read. OpenAI is credited with the report; the flaw is not in KEV (checked 2026-12-23)
  and no exploitation is reported.'
claims:
- text: Viewer or anonymous Viewer can crash and possibly execute code
  kind: claim
  owner: Grafana
  source_url: https://grafana.com/security/security-advisories/cve-2026-142621
  passage: A user with the Viewer role, or an anonymous visitor where anonymous access with the Viewer role is enabled,
    could submit a crafted SQL expression using a recursive common table expression in a grouped query, which could
    crash the Grafana server and could be used to execute arbitrary code as the Grafana process.
- text: Enabled by default from 13.1.0
  kind: fact
  owner: Grafana
  source_url: https://grafana.com/security/security-advisories/cve-2026-142621
  passage: SQL expressions are enabled by default from Grafana 13.1.0.
- text: Disabling the toggle prevents the issue
  kind: fact
  owner: Grafana
  source_url: https://grafana.com/security/security-advisories/cve-2026-142621
  passage: Disabling the sqlExpressions feature toggle prevents the issue.
- text: 13.4.1 fixes it
  kind: fact
  owner: Grafana
  source_url: https://github.com/grafana/grafana/releases/tag/v13.4.1
  passage: 'Security: Fix [CVE-2026-142621]'
- text: 13.1.13 fixes it
  kind: fact
  owner: Grafana
  source_url: https://github.com/grafana/grafana/releases/tag/v13.1.13
  passage: 'Security: Fix CVE-2026-142621'
- text: 13.2.9 fixes it
  kind: fact
  owner: Grafana
  source_url: https://github.com/grafana/grafana/releases/tag/v13.2.9
  passage: 'Security: Fix [CVE-2026-142621]'
- text: 13.3.4 fixes it
  kind: fact
  owner: Grafana
  source_url: https://github.com/grafana/grafana/releases/tag/v13.3.4
  passage: 'Security: Fix [CVE-2026-142621]'
- text: EUVD lists 12.x and 13.0.0 versions
  kind: fact
  owner: ENISA EUVD
  source_url: https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-164945
  passage: Grafana OSS 13.0.0
- text: OpenAI reported it
  kind: fact
  owner: Grafana
  source_url: https://grafana.com/security/security-advisories/cve-2026-142621
  passage: Thanks to `OpenAI` for reporting this vulnerability to us.
evidence:
- quote: A user with the Viewer role, or an anonymous visitor where anonymous access with the Viewer role is enabled,
    could submit a crafted SQL expression using a recursive common table expression in a grouped query, which could
    crash the Grafana server and could be used to execute arbitrary code as the Grafana process.
  attribution: Grafana Labs
  source_url: https://grafana.com/security/security-advisories/cve-2026-142621
region_nexus: global
primary_sector_nexus: indirect
sector: public-sector
cves:
- CVE-2026-142621
techniques:
- T1190
affected_products:
- Grafana OSS
- Grafana Enterprise
entity_keys: []
new_entities:
- key: product:grafana
  type: product
  name: Grafana
  aliases:
  - Grafana OSS
  - Grafana Enterprise
  summary: Open-source and enterprise dashboard and observability platform (Grafana Labs advisory CVE-2026-142621,
    2026-12-22).
relation_suggestions: []
verification: MULTI-SOURCE
confidence: HIGH
novelty: new
extended_notes: 'Same release fixes CVE-2026-130388 (editor to dashboard admin, 7.1), CVE-2026-130389 (XSS 7.6)
  and several medium flaws. Exposure check: grafana version below the fixed build, SQL expressions default on from
  13.1.0, anonymous access setting.'
cve_table:
- cve: CVE-2026-142621
  product: Grafana OSS / Enterprise
  cvss: '9.2'
  epss: null
  kev: false
  exploited: no report
  affected: 13.1.0+ by default; 12.1.10/12.2.8/12.3.6/12.4.2/13.0.0 per EUVD when sqlExpressions toggle on
  fixed: 13.1.13, 13.2.9, 13.3.4, 13.4.1 (release notes); 12.x / 13.0 build not stated
  type: memory corruption (possible RCE)
  vector: network
  auth: Viewer role or anonymous Viewer
  source: https://grafana.com/security/security-advisories/cve-2026-142621

# S1#6
title: 'Evidian Web Access Manager: unauthenticated WebAuthn API lets an attacker enrol their own FIDO2 key on any
  account (CVE-2026-146670)'
sources:
- url: https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-165033
  publisher: ENISA EUVD (assigner OCD)
  date: '2026-12-22'
  role: primary
discovery_trace: 'first seen at: enisa-euvd window (slice.S1), CVE-2026-146670 -> primary: EUVD record, URL https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-165033
  -> vendor page https://customercare.evidian.com/page/q009697 (login required)'
summary: 'ENISA''s EUVD record (2026-12-22, assigner OCD) describes missing authentication in the WebAuthn/FIDO2
  REST API of Evidian Web Access Manager, on-premise and SaaS: a remote attacker can register an authenticator they
  control on any existing account and then sign in as that user (account takeover, CVSS 4.0 9.3). Affected: on-premise
  9.0.7.5 through 9.0.9.10 and SaaS up to 2026-12-14. Evidian''s advisory q009697 sits behind a customer login,
  so no fixed on-premise version or workaround is public. Assessment (from the mechanism, not stated by a source):
  after updating, review WebAuthn registrations since exposure for authenticators no user enrolled, especially on
  privileged accounts, and remove them, since a registered key would survive a patch. Not in KEV (checked 2026-12-23);
  no exploitation reported.'
claims:
- text: Missing authentication in the WebAuthn/FIDO2 REST API allows account takeover
  kind: claim
  owner: ENISA EUVD / OCD
  source_url: https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-165033
  passage: Missing authentication in the WebAuthn/FIDO2 REST API of Evidian Web Access Manager (WAM) in both on-premise
    and SaaS deployments. A remote attacker could register an attacker-controlled FIDO2 authenticator on an arbitrary
    existing account and then successfully authenticate as that user, leading to account takeover.
- text: CVSS 4.0 9.3
  kind: fact
  owner: ENISA EUVD
  source_url: https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-165033
  passage: CVSS 4.0 base score 9.3
- text: Affected versions
  kind: fact
  owner: ENISA EUVD
  source_url: https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-165033
  passage: 'Affected products: Evidian Web Access Manager 9.0.7.5 ≤9.0.9.10; Evidian Web Access Manager (SaaS) ≤2026-12-14.'
- text: The vendor page requires login
  kind: fact
  owner: Evidian Customer Care
  source_url: https://customercare.evidian.com/page/q009697
  passage: This page is only available to logged-in users.
evidence:
- quote: A remote attacker could register an attacker-controlled FIDO2 authenticator on an arbitrary existing account
    and then successfully authenticate as that user, leading to account takeover.
  attribution: ENISA EUVD (assigner OCD)
  source_url: https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-165033
region_nexus: Europe
primary_sector_nexus: indirect
sector: public-sector
cves:
- CVE-2026-146670
techniques:
- T1190
- T1098.005
affected_products:
- Evidian Web Access Manager
entity_keys: []
new_entities:
- key: product:evidian-web-access-manager
  type: product
  name: Evidian Web Access Manager
  aliases:
  - Evidian WAM
  summary: Eviden's Evidian web access management and single sign-on product, on-premise and SaaS (EUVD-2026-165033,
    2026-12-22).
relation_suggestions: []
verification: SINGLE-SOURCE-OTHER
confidence: MEDIUM
novelty: new
extended_notes: 'Single source: the EUVD record relays the CNA (OCD) text; the vendor page is login-gated, so it
  is cited only for that fact.'
cve_table:
- cve: CVE-2026-146670
  product: Evidian Web Access Manager
  cvss: '9.3'
  epss: null
  kev: false
  exploited: no report
  affected: 9.0.7.5 to 9.0.9.10; SaaS to 2026-12-14
  fixed: no public fixed on-premise version (vendor advisory login-only)
  type: missing authentication (account takeover)
  vector: network
  auth: pre-auth
  source: https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-165033


# S1#1
title: 'Ping Identity PingIDM CVE-2026-80325 and CVE-2026-80326 (CVSS 4.0 9.3): script execution on the IDM server
  and a field-level access-control bypass, both added to CISA KEV on 2026-12-04'
sources:
- url: https://www.cisa.gov/news-events/alerts/2026/12/04/cisa-adds-three-known-exploited-vulnerabilities-catalog
  publisher: CISA
  date: '2026-12-04'
  role: primary
- url: https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-141864
  publisher: ENISA EUVD (record assigned by Ping Identity as CNA)
  date: '2026-12-02'
  role: primary
- url: https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-141867
  publisher: ENISA EUVD (record assigned by Ping Identity as CNA)
  date: '2026-12-02'
  role: primary
- url: https://github.com/advisories/GHSA-f9ff-x25v-cjv6
  publisher: GitHub Advisory Database (unreviewed mirror of the Ping Identity record)
  date: '2026-12-02'
  role: corroborating
- url: https://github.com/advisories/GHSA-8pj6-qj35-67qr
  publisher: GitHub Advisory Database (unreviewed mirror of the Ping Identity record)
  date: '2026-12-02'
  role: corroborating
discovery_trace: 'first seen at: cisa-kev (cisa-kev recipe, KEV catalogue 2026.12.04, rows CVE-2026-80325 and CVE-2026-80326
  added 2026-12-04; brief extra 1) and enisa-euvd exploited listing (EUVD-2026-141864, EUVD-2026-141867) → CISA
  alert, URL https://www.cisa.gov/news-events/alerts/2026/12/04/cisa-adds-three-known-exploited-vulnerabilities-catalog
  → vendor advisory https://support.pingidentity.com/s/article/PingIDM-SECADV202607 (fetched, answers with Ping''s
  customer sign-in page, so unreadable and not cited) → primary: Ping Identity''s CNA record as served by ENISA
  EUVD, URLs https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-141864 and https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-141867,
  mirrored by https://github.com/advisories/GHSA-f9ff-x25v-cjv6'
summary: 'CISA added two Ping Identity PingIDM flaws, CVE-2026-80325 and CVE-2026-80326, to the Known Exploited
  Vulnerabilities catalog on 2026-12-04, saying it acted on evidence of active exploitation; its alert names no
  actor, victim, count or technique. The only vendor-origin text readable this run is Ping Identity''s CNA record
  (published 2026-12-02 and mirrored by ENISA EUVD and the GitHub Advisory Database), which points to the support
  article PingIDM-SECADV202607; that article sits behind Ping''s customer sign-in and could not be read. Per the
  CNA record, CVE-2026-80325 is an incorrect permission assignment that lets an authenticated user run arbitrary
  scripts on the IDM server through policy object validation (CVSS 4.0 9.3, network, low privilege, no user interaction),
  and CVE-2026-80326 is an improper preservation of permissions that lets a lower-privileged user bypass field-level
  access controls through managed object copying and obtain elevated privileges (same vector and score). Affected,
  per EUVD: CVE-2026-80325 in PingIDM 7.3.0 to 7.3.3, 7.4.0 to 7.4.3, 7.5.0 to 7.5.3, 8.0.0 to 8.0.2 and 8.1.0 to
  8.1.1; CVE-2026-80326 additionally in 7.0.0 to 7.0.4, 7.1.0 to 7.1.6 and 7.2.0 to 7.2.2. For CVE-2026-80325 the
  record says new installations of 8.1.2, 8.0.3 and 7.5.4 are unaffected by default but that upgrading to one of
  these versions requires a configuration update; the CVE-2026-80326 record names no fixed version. EUVD shows both
  as exploited since 2026-12-04, the day of the KEV addition. Unknown from public sources: which flaw or chain was
  exploited, by whom, against which deployments, whether a self-registration or delegated low-privilege account
  was needed in practice, and what the required configuration update changes. Both flaws need a valid low-privilege
  IDM session, so exposure turns on who can obtain one (customer self-service, delegated admins, service accounts)
  and on whether the IDM REST endpoints are reachable beyond the internal network. Our reading, not the vendor''s:
  arbitrary script execution inside the IDM service gives access to whatever secrets the IDM holds (connector credentials,
  repository and signing keys), so patching alone does not close an exposure that was already used.

  '
claims:
- text: CISA added the PingIDM flaw CVE-2026-80325 to KEV on 2026-12-04 (alert of the same date)
  kind: fact
  owner: CISA
  source_url: https://www.cisa.gov/news-events/alerts/2026/12/04/cisa-adds-three-known-exploited-vulnerabilities-catalog
  passage: Ping Identity PingIDM Incorrect Permission Assignment for Critical Resource Vulnerability
- text: CISA added the PingIDM flaw CVE-2026-80326 to KEV on 2026-12-04
  kind: fact
  owner: CISA
  source_url: https://www.cisa.gov/news-events/alerts/2026/12/04/cisa-adds-three-known-exploited-vulnerabilities-catalog
  passage: Ping Identity PingIDM Improper Preservation of Permissions Vulnerability
- text: CISA bases the KEV additions on evidence of active exploitation and gives no further exploitation detail
  kind: claim
  owner: CISA
  source_url: https://www.cisa.gov/news-events/alerts/2026/12/04/cisa-adds-three-known-exploited-vulnerabilities-catalog
  passage: based on evidence of active exploitation
- text: CVE-2026-80325 lets an authenticated user execute arbitrary scripts on the IDM server through policy object
    validation
  kind: fact
  owner: Ping Identity (CNA record via ENISA EUVD)
  source_url: https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-141864
  passage: allows an authenticated user to use policy object validation to execute arbitrary scripts on the IDM
    server
- text: CVE-2026-80325 CVSS 4.0 base score 9.3
  kind: fact
  owner: Ping Identity (CNA record via ENISA EUVD)
  source_url: https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-141864
  passage: CVSS 4.0 base score 9.3, vector CVSS:4.0/AV:N/AC:L/AT:N/PR:L/UI:N/VC:H/VI:H/VA:H/SC:H/SI:H/SA:N
- text: CVE-2026-80325 affected PingIDM version ranges
  kind: fact
  owner: Ping Identity (CNA record via ENISA EUVD)
  source_url: https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-141864
  passage: Ping Identity PingIDM 7.4.0 ≤7.4.3; Ping Identity PingIDM 8.0.0 ≤8.0.2; Ping Identity PingIDM 7.3.0 ≤7.3.3;
    Ping Identity PingIDM 8.1.0 ≤8.1.1; Ping Identity PingIDM 7.5.0 ≤7.5.3
- text: Fixed lines for CVE-2026-80325 are 8.1.2, 8.0.3 and 7.5.4, and the upgrade requires a configuration update
  kind: fact
  owner: Ping Identity (CNA record via ENISA EUVD)
  source_url: https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-141864
  passage: New installations of versions 8.1.2, 8.0.3, and 7.5.4 are unaffected by default, but upgrading to one
    of these versions requires a configuration update.
- text: ENISA EUVD lists CVE-2026-80325 as exploited since 2026-12-04
  kind: claim
  owner: ENISA EUVD
  source_url: https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-141864
  passage: Exploited since Dec 4, 2026, 12:00:00 AM.
- text: CVE-2026-80326 lets a lower-privileged user bypass field-level access controls through managed object copying
  kind: fact
  owner: Ping Identity (CNA record via ENISA EUVD)
  source_url: https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-141867
  passage: allows a lower privileged user to bypass field-level access controls through managed object copying.
    This could allow a user to obtain elevated privileges or gain unauthorized control over the application.
- text: CVE-2026-80326 affected PingIDM version ranges reach back to 7.0.0
  kind: fact
  owner: Ping Identity (CNA record via ENISA EUVD)
  source_url: https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-141867
  passage: Ping Identity PingIDM 7.0.0 ≤7.0.4; Ping Identity PingIDM 8.1.0 ≤8.1.1; Ping Identity PingIDM 7.1.0 ≤7.1.6;
    Ping Identity PingIDM 8.0.0 ≤8.0.2; Ping Identity PingIDM 7.5.0 ≤7.5.3; Ping Identity PingIDM 7.4.0 ≤7.4.3;
    Ping Identity PingIDM 7.2.0 ≤7.2.2; Ping Identity PingIDM 7.3.0 ≤7.3.3
- text: ENISA EUVD lists CVE-2026-80326 as exploited since 2026-12-04
  kind: claim
  owner: ENISA EUVD
  source_url: https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-141867
  passage: Exploited since Dec 4, 2026, 12:00:00 AM.
evidence:
- quote: based on evidence of active exploitation
  attribution: CISA
  source_url: https://www.cisa.gov/news-events/alerts/2026/12/04/cisa-adds-three-known-exploited-vulnerabilities-catalog
- quote: Exploited since Dec 4, 2026, 12:00:00 AM.
  attribution: ENISA EUVD
  source_url: https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-141864
region_nexus: global; no source ties the exploitation to Switzerland or Europe, and no Swiss deployment is established
primary_sector_nexus: 'indirect: identity-management platform (workforce and customer identity); exposure at Swiss
  public bodies not established'
sector: cross-sector
cves:
- CVE-2026-80325
- CVE-2026-80326
techniques:
- T1190
- T1078
- T1059
- T1068
affected_products:
- Ping Identity PingIDM 7.0.0 to 8.1.1 (per CVE record)
entity_keys: []
new_entities:
- key: product:ping-identity-pingidm
  type: product
  name: Ping Identity PingIDM
  aliases:
  - PingIDM
  - IDM
  summary: Ping Identity's identity-management (provisioning and self-service) platform; CVE-2026-80325 and CVE-2026-80326
    were added to CISA KEV on 2026-12-04 (CISA).
relation_suggestions: []
verification: SINGLE-SOURCE-NATIONAL-CERT
confidence: MEDIUM
novelty: new
extended_notes: 'Verification note: exploitation rests on CISA''s KEV listing alone (a carve-out authority acting
  on its own list); ENISA''s "exploited since" marker is a mirror of it, not an independent observation, and the
  vendor article that would carry Ping''s own exploitation wording is login-walled. Mechanics and versions come
  from the CNA record, so they are first-party but thin. Detection concepts that follow from the mechanism (not
  from a source): REST calls to the IDM policy-validation function and managed-object copy operations by non-administrative
  identities in IDM audit and access logs; child processes, outbound connections or new files created by the IDM
  service process (script execution can also run without spawning a process, so egress from the IDM host matters);
  unexpected changes to roles, entitlements or privileged fields on accounts created or touched by low-privilege
  users. Benign lookalike: administrators and provisioning automation legitimately call policy validation and copy
  managed objects; the discriminator is the calling identity''s privilege level and a sequence of validation followed
  by privilege-field changes. Apply the fixed release and the configuration update together, and treat the IDM service''s
  stored secrets as exposed if logs cannot rule out use.

  '
# S1#1 cve_table rows
- cve: CVE-2026-80325
  product: Ping Identity PingIDM
  cvss: 9.3 (CVSS 4.0, Ping Identity CNA)
  epss: 0.7 (EUVD)
  kev: added 2026-12-04
  exploited: yes, per CISA KEV (no detail)
  affected: 7.3.0 to 7.3.3; 7.4.0 to 7.4.3; 7.5.0 to 7.5.3; 8.0.0 to 8.0.2; 8.1.0 to 8.1.1
  fixed: 'New installations of 8.1.2, 8.0.3 and 7.5.4 are unaffected by default; upgrading to one of these requires
    a configuration update (CNA record); 7.3 and 7.4 lines: no fixed version stated'
  type: permission assignment, script execution on the server
  vector: network
  auth: authenticated (low privilege)
  source: https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-141864
- cve: CVE-2026-80326
  product: Ping Identity PingIDM
  cvss: 9.3 (CVSS 4.0, Ping Identity CNA)
  epss: 0.61 (EUVD)
  kev: added 2026-12-04
  exploited: yes, per CISA KEV (no detail)
  affected: 7.0.0 to 7.0.4; 7.1.0 to 7.1.6; 7.2.0 to 7.2.2; 7.3.0 to 7.3.3; 7.4.0 to 7.4.3; 7.5.0 to 7.5.3; 8.0.0
    to 8.0.2; 8.1.0 to 8.1.1
  fixed: not stated in the CNA record or EUVD (vendor article login-walled)
  type: improper preservation of permissions, field-level access-control bypass
  vector: network
  auth: authenticated (lower privilege)
  source: https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-141867

# S1#4
title: 'N-able N-central 4EverAble2Shell: Huntback''s decoys log a succession of operators over three weeks (miners,
  a remote-control implant, secret harvesting) and Huntback says HF4 followed HF3'
sources:
- url: https://huntback.io/blog/ncentral-4everable2shell-three-weeks-on
  publisher: Huntback (decoy and honeypot telemetry vendor)
  date: '2026-12-04'
  role: primary
discovery_trace: 'first seen at: huntback (probe item, feed https://huntback.io/blog/feed.xml, 2026-12-04) → primary
  (no pivot needed): Huntback, URL https://huntback.io/blog/ncentral-4everable2shell-three-weeks-on'
summary: 'Update to the N-central entry of 2026-11-10 (4EverAble2Shell: Apache Axis flaw CVE-2026-90436 plus a root
  escalation, KEV since 2026-11-18). Huntback, whose decoys answer like N-central and record what is sent, reports
  on 2026-12-04 that for three weeks after the public proof of concept the same attack kept reaching its decoys
  from operators with different aims. Huntback describes more miners (one using a private pool and a service named
  to look like a Java runtime scheduler), an operator that, after confirming command execution, downloaded a 64-bit
  Linux program from a command server and started it detached from the session (a remote-control foothold, with
  someone apparently working a panel by hand), two operators that collected environment variables holding keys,
  tokens, passwords and cloud credentials (one also asked for graphics-card details), a second toolkit reaching
  code execution by another route, and lists of responding servers collected for later payloads. It says the servers
  infected on 12 November were mostly on HF2, that HF3 (build 2026.4.1.39, 2026-11-16) permanently blocks the legacy
  APIs, and that HF4 (build 2026.4.1.40) followed on 21 November; the HF4 date is Huntback''s statement and N-able''s
  own note was not read. Huntback counts 21 live N-central servers mining on 12 November for the first operator
  and none on 4 December, and advises that any on-premises server reachable from the internet at any time since
  12 November be treated as compromised if any check is positive and rebuilt from a clean install with every stored
  credential and integration token changed. The post is one vendor''s decoy telemetry.

  '
claims:
- text: 'Huntback: the same attack kept reaching its decoys for three weeks from operators with different aims'
  kind: claim
  owner: Huntback
  source_url: https://huntback.io/blog/ncentral-4everable2shell-three-weeks-on
  passage: For three weeks the same attack kept reaching our decoys, sent by operators who each wanted something
    different from the server.
- text: 'Huntback: a server exposed in mid-November and since patched may still have been surveyed'
  kind: assessment
  owner: Huntback
  source_url: https://huntback.io/blog/ncentral-4everable2shell-three-weeks-on
  passage: An N-central server that was exposed in mid-November and has since been patched may still have been surveyed
    in between.
- text: 'Huntback: one operator installed a remote-control program after confirming command execution'
  kind: claim
  owner: Huntback
  source_url: https://huntback.io/blog/ncentral-4everable2shell-three-weeks-on
  passage: After confirming the server ran its commands, it downloaded a program built for 64-bit Linux from a command
    server, saved it under a hidden name in `/var/tmp` and started it detached from the session.
- text: 'Huntback: two operators collected secrets from environment variables'
  kind: claim
  owner: Huntback
  source_url: https://huntback.io/blog/ncentral-4everable2shell-three-weeks-on
  passage: Both collected environment variables whose names suggest keys, tokens, passwords and cloud credentials.
- text: 'Huntback: servers infected on 12 November mostly ran HF2'
  kind: claim
  owner: Huntback
  source_url: https://huntback.io/blog/ncentral-4everable2shell-three-weeks-on
  passage: The servers infected on 12 November were mostly running HF2, the newest build that day.
- text: 'Huntback: HF3 permanently blocks the legacy APIs (per N-able''s release notes as Huntback reads them)'
  kind: claim
  owner: Huntback
  source_url: https://huntback.io/blog/ncentral-4everable2shell-three-weeks-on
  passage: Its release notes say the configuration option for legacy APIs has been removed and that legacy APIs
    are now permanently blocked.
- text: 'Huntback: HF4 (build 2026.4.1.40) followed on 21 November'
  kind: claim
  owner: Huntback
  source_url: https://huntback.io/blog/ncentral-4everable2shell-three-weeks-on
  passage: '21 November: N-central 2026.4 HF4 (build 2026.4.1.40) followed.'
- text: 'Huntback: the checks apply to any on-premises N-central server reachable from the internet at any time
    since 12 November'
  kind: assessment
  owner: Huntback
  source_url: https://huntback.io/blog/ncentral-4everable2shell-three-weeks-on
  passage: These checks apply to any on-premises N-central server that was reachable from the internet at any time
    since 12 November.
- text: 'Huntback: a positive check means full compromise, rebuild and credential change'
  kind: assessment
  owner: Huntback
  source_url: https://huntback.io/blog/ncentral-4everable2shell-three-weeks-on
  passage: Isolate it, rebuild it from a clean install, change every credential and integration token it held, and
    review what was pushed to managed devices since 12 November.
- text: 'Huntback: log hook is POST requests to the legacy SOAP service path, with a request-body marker that genuine
    clients never send'
  kind: claim
  owner: Huntback
  source_url: https://huntback.io/blog/ncentral-4everable2shell-three-weeks-on
  passage: 'If request bodies are logged, a body that contains the word `exceptionName` is an attack: genuine clients
    never send one.'
evidence:
- quote: For three weeks the same attack kept reaching our decoys, sent by operators who each wanted something different
    from the server.
  attribution: Huntback
  source_url: https://huntback.io/blog/ncentral-4everable2shell-three-weeks-on
region_nexus: global; operators scan broadly, no region named
primary_sector_nexus: 'indirect: N-central is an MSP remote-management server, so a compromise reaches every managed
  customer, including public bodies served by MSPs'
sector: cross-sector
cves:
- CVE-2026-90436
techniques:
- T1190
- T1068
- T1552
- T1105
- T1543.002
- T1496
affected_products:
- N-able N-central on-premises (HF2 and earlier per Huntback; HF3 blocks the legacy API)
entity_keys:
- product:n-able-n-central
new_entities: []
relation_suggestions: []
verification: SINGLE-SOURCE-OTHER
confidence: MEDIUM
novelty: update-of:2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline
extended_notes: 'Single-source reason: Huntback''s decoy telemetry and recovered operator files are the only account
  of these operators; the underlying exploitation is corroborated by the entry (KEV listing of CVE-2026-90436 on
  2026-11-18 and the first Huntback post). Why it moves work: the entry''s post-patch advice is about the fix; this
  adds that exposure alone may already have led to host surveys, secret theft and an implant, so patched servers
  that were internet-reachable since 12 November need the compromise checks and a credential and integration-token
  rotation. Telemetry hooks: web and proxy logs for POST requests to the legacy SOAP service path (including a semicolon
  variant of the path) from non-agent, non-technician sources; authentication and sudo logs showing the application''s
  service account invoking its maintenance helper twice within seconds; process creation under the N-central service
  account; new systemd units, cron entries and hidden executables under the temp directories; leftover text files
  in the web application''s folders; egress to tunnel and file-sharing services. Benign lookalike: N-central''s
  own maintenance helper legitimately runs under sudo; the discriminator is the pair of calls seconds apart following
  a web request and a symbolic link in the helper''s flag directory.

  '
# S1#4 cve_table rows
- cve: CVE-2026-90436
  product: Atlassian Confluence Data Center
  cvss: 9.3 (CVSS 4.0, per the entry)
  epss: null
  kev: added 2026-11-18
  exploited: yes (KEV; N-central chain per Huntback)
  affected: 1.x to 9.x with the Remote API enabled (per the entry)
  fixed: 9.2.28 (per the entry); Rapid7 adds a public Metasploit module 2026-12-04
  type: Axis 1 SOAP Fault deserialization
  vector: network
  auth: pre-auth
  source: https://www.rapid7.com/blog/post/pt-cisco-atlassian-and-zimbra-etr-coverage-in-a-15-module-release

# S1#7
title: 'Confluence Data Center CVE-2026-90436: Rapid7 ships a Metasploit exploit module on 2026-12-04, adding a
  public weaponised exploit to the KEV-listed Axis deserialization flaw'
sources:
- url: https://www.rapid7.com/blog/post/pt-cisco-atlassian-and-zimbra-etr-coverage-in-a-15-module-release
  publisher: Rapid7 (Metasploit wrap-up)
  date: '2026-12-04'
  role: primary
discovery_trace: 'first seen at: rapid7-research (probe item, https://www.rapid7.com/blog/post/pt-cisco-atlassian-and-zimbra-etr-coverage-in-a-15-module-release,
  2026-12-04) → primary (no pivot needed): Rapid7, same URL; KEV status for CVE-2026-90436 read with the cisa-kev
  recipe (added 2026-11-18)'
summary: 'Update to the Confluence Data Center entry of 2026-11-11. Rapid7''s Metasploit wrap-up of 2026-12-04 lists,
  among six Emergent Threat Response modules for actively exploited vulnerabilities, an exploit module for CVE-2026-90436
  that Rapid7 describes as an unauthenticated Apache Axis 1 SOAP Fault deserialization vulnerability in Atlassian
  Confluence Data Center. The entry records the flaw as exploitable only when the Remote API (XML-RPC and SOAP)
  setting is enabled, which is not the default for new installations, and as fixed in 9.2.28; Rapid7''s module text
  does not mention that prerequisite (an absence, not a contradiction) and does not say which versions the module
  targets. CISA added the flaw to KEV on 2026-11-18, and exploitation so far in the entry is through N-able N-central''s
  bundled Axis. A public framework module lowers the skill needed to attack any Confluence Data Center instance
  that has the Remote API enabled; the store''s entry did not carry a public-exploit status. The same wrap-up adds
  an auxiliary module for CVE-2026-21589 (Atlassian Data Center path traversal and Crowd privilege escalation),
  whose entry already carries a public-PoC status.

  '
claims:
- text: Rapid7's wrap-up covers six ETR modules for actively exploited vulnerabilities across Cisco, Atlassian and
    Zimbra
  kind: claim
  owner: Rapid7
  source_url: https://www.rapid7.com/blog/post/pt-cisco-atlassian-and-zimbra-etr-coverage-in-a-15-module-release
  passage: This release includes six Emergent Threat Response (ETR) modules covering actively exploited vulnerabilities
    across Cisco, Atlassian, and Zimbra products.
- text: Rapid7 adds an exploit module for CVE-2026-90436 described as an unauthenticated Axis 1 SOAP Fault deserialization
    flaw in Confluence Data Center
  kind: fact
  owner: Rapid7
  source_url: https://www.rapid7.com/blog/post/pt-cisco-atlassian-and-zimbra-etr-coverage-in-a-15-module-release
  passage: Adds an exploit module for CVE-2026-90436, an unauthenticated Apache Axis 1 SOAP Fault deserialization
    vulnerability in Atlassian Confluence Data Center.
- text: Module path is multi/http/atlassian_confluence_rce_cve_2026_90436
  kind: fact
  owner: Rapid7
  source_url: https://www.rapid7.com/blog/post/pt-cisco-atlassian-and-zimbra-etr-coverage-in-a-15-module-release
  passage: 'Path: `multi/http/atlassian_confluence_rce_cve_2026_90436`'
- text: Rapid7 adds an auxiliary module for CVE-2026-21589, an Atlassian Data Center path traversal
  kind: fact
  owner: Rapid7
  source_url: https://www.rapid7.com/blog/post/pt-cisco-atlassian-and-zimbra-etr-coverage-in-a-15-module-release
  passage: Adds an auxiliary module for CVE-2026-21589, a path traversal vulnerability in web resource routes used
    by Atlassian Data Center products.
evidence:
- quote: This release includes six Emergent Threat Response (ETR) modules covering actively exploited vulnerabilities
    across Cisco, Atlassian, and Zimbra products.
  attribution: Rapid7
  source_url: https://www.rapid7.com/blog/post/pt-cisco-atlassian-and-zimbra-etr-coverage-in-a-15-module-release
region_nexus: global; Confluence Data Center is widely self-hosted by public bodies
primary_sector_nexus: 'direct product class: self-hosted collaboration at public administrations; Swiss deployment
  count not established'
sector: public-sector
cves:
- CVE-2026-90436
- CVE-2026-21589
techniques:
- T1190
affected_products:
- Atlassian Confluence Data Center 1.x to 9.x with the Remote API enabled (per the entry)
entity_keys:
- product:atlassian-confluence-data-center
new_entities: []
relation_suggestions: []
verification: SINGLE-SOURCE-OTHER
confidence: HIGH
novelty: update-of:2026-11-11/confluence-dc-cve-2026-90436-apache-axis-remote-api-rce
extended_notes: 'Single source for the module (Rapid7 is the module''s publisher, so it is first-party for its own
  release); KEV status and fixed version are the entry''s. What a defender does with it: confirm the Remote API
  setting is off or upgrade to 9.2.28 (the entry''s action), and in web logs search for POSTs to the XML-RPC and
  SOAP endpoints (the Axis service paths) from sources that are not your integrations, plus child processes spawned
  by the Confluence JVM. Benign lookalike: legitimate integrations that still use the deprecated remote API call
  the same endpoints; the discriminator is the source address and a SOAP fault body in the request.

  '
# S1#7 cve_table rows
- cve: CVE-2026-90436
  product: Atlassian Confluence Data Center
  cvss: 9.3 (CVSS 4.0, per the entry)
  epss: null
  kev: added 2026-11-18
  exploited: yes (KEV; N-central chain per Huntback)
  affected: 1.x to 9.x with the Remote API enabled (per the entry)
  fixed: 9.2.28 (per the entry); Rapid7 adds a public Metasploit module 2026-12-04
  type: Axis 1 SOAP Fault deserialization
  vector: network
  auth: pre-auth
  source: https://www.rapid7.com/blog/post/pt-cisco-atlassian-and-zimbra-etr-coverage-in-a-15-module-release

# S1#8
title: 'Cisco Catalyst SD-WAN Manager CVE-2026-76504: Rapid7 ships a Metasploit exploit module (authentication bypass
  to remote code execution) on 2026-12-04'
sources:
- url: https://www.rapid7.com/blog/post/pt-cisco-atlassian-and-zimbra-etr-coverage-in-a-15-module-release
  publisher: Rapid7 (Metasploit wrap-up)
  date: '2026-12-04'
  role: primary
discovery_trace: 'first seen at: rapid7-research (probe item, https://www.rapid7.com/blog/post/pt-cisco-atlassian-and-zimbra-etr-coverage-in-a-15-module-release,
  2026-12-04) → primary (no pivot needed): Rapid7, same URL; KEV status for CVE-2026-76504 read with the cisa-kev
  recipe (added 2026-09-30)'
summary: 'Update to the entry on Cisco Catalyst SD-WAN Manager CVE-2026-76504 (critical, exploited, in KEV since
  2026-09-30). Rapid7''s Metasploit wrap-up of 2026-12-04 adds a module for this flaw (Rapid7 calls it an authentication
  bypass leading to remote code execution) among six modules it describes as covering actively exploited vulnerabilities.
  The entry carries the vendor''s fixed releases (20.9.10.1, 20.12.8.2, 20.15.6.1, 20.18.4.1, 26.1.2.1, 26.2.1)
  and records no public exploit or framework module; a Metasploit module turns the bypass into a point-and-click
  exploit for anyone who can reach a Manager''s web or API interface. Rapid7''s description is one line and names
  no affected versions or prerequisites beyond the CVE. The module text does not say how it reaches code execution
  after the bypass, so the entry''s characterisation of the bypass (admin API session) stands as the vendor''s description,
  and Rapid7''s adds only that code execution follows.

  '
claims:
- text: Rapid7 describes the SD-WAN Manager module as targeting CVE-2026-76504, an authentication bypass leading
    to remote code execution
  kind: fact
  owner: Rapid7
  source_url: https://www.rapid7.com/blog/post/pt-cisco-atlassian-and-zimbra-etr-coverage-in-a-15-module-release
  passage: The third Cisco module targets Cisco Catalyst SD-WAN Manager via CVE-2026-76504, an authentication bypass
    leading to remote code execution.
- text: Module path is linux/http/cisco_sdwan_manager_auth_bypass_rce
  kind: fact
  owner: Rapid7
  source_url: https://www.rapid7.com/blog/post/pt-cisco-atlassian-and-zimbra-etr-coverage-in-a-15-module-release
  passage: 'Path: `linux/http/cisco_sdwan_manager_auth_bypass_rce`'
- text: Rapid7 groups the module among ETR modules for actively exploited vulnerabilities
  kind: claim
  owner: Rapid7
  source_url: https://www.rapid7.com/blog/post/pt-cisco-atlassian-and-zimbra-etr-coverage-in-a-15-module-release
  passage: This release includes six Emergent Threat Response (ETR) modules covering actively exploited vulnerabilities
    across Cisco, Atlassian, and Zimbra products.
evidence:
- quote: The third Cisco module targets Cisco Catalyst SD-WAN Manager via CVE-2026-76504, an authentication bypass
    leading to remote code execution.
  attribution: Rapid7
  source_url: https://www.rapid7.com/blog/post/pt-cisco-atlassian-and-zimbra-etr-coverage-in-a-15-module-release
region_nexus: 'global and Swiss: the entry notes NCSC Switzerland''s own advisory on this flaw'
primary_sector_nexus: 'direct product class: SD-WAN controllers at public administrations; Swiss deployment count
  not established'
sector: public-sector
cves:
- CVE-2026-76504
techniques:
- T1190
affected_products:
- Cisco Catalyst SD-WAN Manager before the first fixed release of its train (per the entry)
entity_keys:
- product:cisco-catalyst-sd-wan-manager
new_entities: []
relation_suggestions: []
verification: SINGLE-SOURCE-OTHER
confidence: HIGH
novelty: update-of:2026-10-02/cve-2026-76504-cisco-catalyst-sd-wan-manager-auth-bypass-kev
extended_notes: 'Single source for the module (Rapid7 publishes it); the flaw, KEV listing and fixes are the entry''s.
  A public module shortens the time from disclosure to commodity exploitation, so any Manager not yet on a fixed
  release and reachable beyond a management network is the priority; for already-exposed Managers use the entry''s
  log pattern (the encoded login-path request) and Cisco''s guidance to check for compromise.

  '
# S1#8 cve_table rows
- cve: CVE-2026-76504
  product: Cisco Catalyst SD-WAN Manager
  cvss: 9.8 (per the entry)
  epss: null
  kev: added 2026-09-30
  exploited: yes (Cisco, KEV, per the entry); Rapid7 adds a public Metasploit module 2026-12-04
  affected: every release before the first fixed release of its train (per the entry)
  fixed: 20.9.10.1; 20.12.8.2; 20.15.6.1; 20.18.4.1; 26.1.2.1; 26.2.1 (per the entry)
  type: authentication bypass leading to code execution
  vector: network
  auth: pre-auth
  source: https://www.rapid7.com/blog/post/pt-cisco-atlassian-and-zimbra-etr-coverage-in-a-15-module-release


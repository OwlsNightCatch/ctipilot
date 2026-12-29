# S8#4
title: 'Systancia CyberElements Gate and Cleanroom: unauthenticated command execution chained to root, reported
  exploited by Orange Cyberdefense; patches are in the customer portal'
sources:
- url: https://www.systancia.com/cstd-rce-pre-authentifiee-avec-elevation-de-privilege-pour-les-produits-cyberelements-gate-et-cyberelements-cleanroom/
  publisher: Systancia
  date: '2026-12-28'
  role: primary
- url: https://advisories.orangecyberdefense.com/api/advisories/171/
  publisher: Orange Cyberdefense (CNA)
  date: '2026-12-28'
  role: primary
- url: https://advisories.orangecyberdefense.com/api/advisories/172/
  publisher: Orange Cyberdefense (CNA)
  date: '2026-12-28'
  role: corroborating
- url: https://www.cve.org/CVERecord?id=CVE-2026-145722
  publisher: CVE Program (fix data only)
  date: '2026-12-28'
  role: corroborating
discovery_trace: 'first seen at: S8 slice lead L08 (CVE-2026-145722) -> cve-record names the vendor advisory and
  the Orange Cyberdefense page -> primary: Systancia, URL https://www.systancia.com/cstd-rce-pre-authentifiee-avec-elevation-de-privilege-pour-les-produits-cyberelements-gate-et-cyberelements-cleanroom/
  -> Orange Cyberdefense advisory 171 (JavaScript page; data read from its own API), URL https://advisories.orangecyberdefense.com/api/advisories/171/
  -> 172 for the privilege escalation'
summary: 'Systancia published an advisory on 28 December for CyberElements Gate (formerly IPdiva) up to and including
  8.9.1 and CyberElements Cleanroom up to and including 4.6.1: CVE-2026-145722, a local file inclusion in the mediation
  server that gives an unauthenticated remote attacker command execution (as the zope user per Orange Cyberdefense),
  and CVE-2026-145723, a zope-owned script that a systemd service runs as root. Chained, they give root. Orange
  Cyberdefense, the CVE numbering authority, states that the flaws have been exploited in the wild; Systancia''s
  advisory does not mention exploitation. Patches for 8.9.1 and 4.6.1 are in the Systancia customer area, older
  releases are no longer supported, and the vendor asks to apply them without delay. Neither source gives a workaround,
  indicators or a compromise check, so a server that was reachable while unpatched should be treated as possibly
  compromised until checked.'
claims:
- text: An unauthenticated remote attacker can execute code with root privileges (chain)
  kind: fact
  owner: Systancia
  source_url: https://www.systancia.com/cstd-rce-pre-authentifiee-avec-elevation-de-privilege-pour-les-produits-cyberelements-gate-et-cyberelements-cleanroom/
  passage: Cette vulnérabilité permet à un attaquant non authentifié d’exécuter du code à distance avec les privilèges
    root.
- text: CyberElements Gate 8.9.1 and earlier affected; earlier versions no longer supported
  kind: fact
  owner: Systancia
  source_url: https://www.systancia.com/cstd-rce-pre-authentifiee-avec-elevation-de-privilege-pour-les-produits-cyberelements-gate-et-cyberelements-cleanroom/
  passage: 'CyberElements Gate : version 8.9.1 et versions antérieures (versions antérieures qui ne sont plus supportées)'
- text: CyberElements Cleanroom 4.6.1 and earlier affected
  kind: fact
  owner: Systancia
  source_url: https://www.systancia.com/cstd-rce-pre-authentifiee-avec-elevation-de-privilege-pour-les-produits-cyberelements-gate-et-cyberelements-cleanroom/
  passage: 'CyberElements Cleanroom : version 4.6.1 et versions antérieures'
- text: Patches are available in the Systancia customer area; apply without delay
  kind: fact
  owner: Systancia
  source_url: https://www.systancia.com/cstd-rce-pre-authentifiee-avec-elevation-de-privilege-pour-les-produits-cyberelements-gate-et-cyberelements-cleanroom/
  passage: Nous vous conseillons d’appliquer les patchs présents sur votre espace client SYSTANCIA sans délai.
- text: Patches are issued for Cleanroom 4.6.1 and Gate 8.9.1
  kind: fact
  owner: Orange Cyberdefense (CVE record)
  source_url: https://www.cve.org/CVERecord?id=CVE-2026-145722
  passage: Patch, available through SYSTANCIA customer account, for the following versions
- text: Orange Cyberdefense states the RCE flaw has been exploited in the wild
  kind: claim
  owner: Orange Cyberdefense
  source_url: https://advisories.orangecyberdefense.com/api/advisories/171/
  passage: This vulnerability has been exploited in the wild.
- text: The component is the mediation server; the flaw is a local file inclusion
  kind: fact
  owner: Orange Cyberdefense
  source_url: https://advisories.orangecyberdefense.com/api/advisories/171/
  passage: Local file inclusion in the mediation server of Systancia CyberElements Gate (formerly IPdiva) through
    8.9.1 and CyberElements Cleanroom through 4.6.1.
- text: A script owned by the zope user is run as root by a systemd service
  kind: fact
  owner: Orange Cyberdefense
  source_url: https://advisories.orangecyberdefense.com/api/advisories/172/
  passage: A script owned by the zope user is executed with root privileges by a systemd service.
- text: 'Post-compromise: a modified root-run script owned by zope is how the second stage works'
  kind: post-compromise-check
  owner: Orange Cyberdefense
  source_url: https://advisories.orangecyberdefense.com/api/advisories/172/
  passage: An attacker controlling the zope account can modify this script to insert arbitrary commands, which are
    then executed as root.
evidence:
- quote: This vulnerability has been exploited in the wild.
  attribution: Orange Cyberdefense
  source_url: https://advisories.orangecyberdefense.com/api/advisories/171/
- quote: Cette vulnérabilité permet à un attaquant non authentifié d’exécuter du code à distance avec les privilèges
    root.
  attribution: Systancia
  source_url: https://www.systancia.com/cstd-rce-pre-authentifiee-avec-elevation-de-privilege-pour-les-produits-cyberelements-gate-et-cyberelements-cleanroom/
region_nexus: French vendor; European deployments
primary_sector_nexus: 'unknown: remote-access and privileged-access product; no Swiss user named in the sources'
sector: public-sector
cves:
- CVE-2026-145722
- CVE-2026-145723
cve_table:
- cve: CVE-2026-145722
  product: Systancia CyberElements Gate and Cleanroom (mediation server)
  cvss: 9.3
  cvss_version: '4.0'
  kev: false
  exploited: yes (Orange Cyberdefense)
  affected: Gate <= 8.9.1, Cleanroom <= 4.6.1
  fixed: patch for Gate 8.9.1 and Cleanroom 4.6.1 via customer account; older releases unsupported
  type: local file inclusion leading to command execution (CWE-829)
  vector: network
  auth: none
  source: https://advisories.orangecyberdefense.com/api/advisories/171/
- cve: CVE-2026-145723
  product: Systancia CyberElements Gate and Cleanroom (mediation server)
  cvss: 8.5
  cvss_version: '4.0'
  kev: false
  exploited: yes (Orange Cyberdefense)
  affected: Gate <= 8.9.1, Cleanroom <= 4.6.1
  fixed: patch for Gate 8.9.1 and Cleanroom 4.6.1 via customer account
  type: incorrect permissions, privilege escalation to root (CWE-250, CWE-276)
  vector: local
  auth: zope account
  source: https://advisories.orangecyberdefense.com/api/advisories/172/
techniques:
- T1190
- T1068
affected_products:
- Systancia CyberElements Gate
- Systancia CyberElements Cleanroom
entity_keys: []
new_entities:
- key: product:systancia-cyberelements-gate
  type: product
  name: Systancia CyberElements Gate
  aliases:
  - IPdiva
  - CyberElements Gate
  summary: Remote-access product of the French vendor Systancia, formerly IPdiva (Systancia and Orange Cyberdefense,
    2026-12-28).
relation_suggestions: []
verification: MULTI-SOURCE
confidence: HIGH
novelty: new
extended_notes: 'Human-readable Orange Cyberdefense pages: https://advisories.orangecyberdefense.com/advisories/171
  and /172 (JavaScript-rendered; I read the data from the site''s own /api/advisories/<id>/ and cite that). CVSS:
  Systancia and Orange''s own pages print CVSS 4.0 9.3 (3.1 9.8), the CVE record from the same CNA prints 10.0 (subsequent-system
  impact set to High). Discovered 2026-12-05, credited to Sullivan Villella and Maxence Villaeys of Login Securite.
  Orange''s records mark no public exploit available. Looked for and not found: a CERT-FR avis (list to 28 December),
  a KEV listing (catalogue 2026.12.28), news coverage in French, a fixed version number distinct from the patched
  releases, indicators or a workaround.

  '

# S3#1
title: 'Ansible Galaxy compromised through an exploited zero-day and offline since 26 December: collections downloaded
  since 7 December need verification'
sources:
- url: https://lava.security/blog/ansible-galaxy-compromise
  publisher: Lava Security
  date: '2026-12-28'
  role: primary
- url: https://forum.ansible.com/t/galaxy-ansible-com-currently-down/47041
  publisher: Ansible Community Forum
  date: '2026-12-26'
  role: primary
- url: https://www.stepsecurity.io/blog/ansible-galaxy-compromise-what-we-verified-how-to-check-exposure
  publisher: StepSecurity
  date: '2026-12-28'
  role: corroborating
- url: https://thenextweb.com/news/ansible-galaxy-breach-lava-security-red-hat-offline
  publisher: TNW
  date: '2026-12-28'
  role: corroborating
discovery_trace: 'first seen at: stepsecurity-blog (probe), URL https://www.stepsecurity.io/blog/ansible-galaxy-compromise-what-we-verified-how-to-check-exposure
  -> primary: Lava Security, URL https://lava.security/blog/ansible-galaxy-compromise -> operator statement: Ansible
  Community Forum, URL https://forum.ansible.com/t/galaxy-ansible-com-currently-down/47041 (linked by Lava); corroboration:
  TNW, URL https://thenextweb.com/news/ansible-galaxy-breach-lava-security-red-hat-offline'
summary: 'Ansible Community Galaxy, the public registry for Ansible collections and roles, is offline: the community
  team says a security incident is under investigation, that containment includes taking the site offline, rotating
  credentials and invalidating all Galaxy sessions, and that the site stays offline during the investigation. Lava
  Security, which reported it to Red Hat on 26 December, says an attacker exploited a zero-day to compromise Galaxy''s
  production infrastructure, dates the attack to 7 December and advises anyone who downloaded collections since
  then, directly or through a mirror or cache, to verify them against saved archives or approved builds; it is withholding
  technical details. StepSecurity''s reconstruction from a public mirror assesses that the importer ran ansible-doc
  on uploads, executing their Python code inside the import worker that holds the database password, storage access
  and a Kubernetes service-account token, and that uploads on 7 December targeted cloud and cluster credentials,
  the database and Galaxy users'' GitHub OAuth tokens, returning results through Galaxy''s own import error log
  (T1190, T1059.006, T1528). StepSecurity checked 1,026 collection versions published 7 to 26 December and found
  no malicious change to any installable collection, while stating this is not an all-clear. It advises self-hosted
  galaxy_ng or Private Automation Hub operators who accept uploads to set run_ansible_doc = False in the importer
  configuration, review imports since 7 December and rotate import-worker credentials, and Galaxy users to revoke
  the Ansible Galaxy GitHub OAuth app and rotate Galaxy API tokens.

  '
claims:
- text: The Ansible Community leadership states it is aware of a security incident related to Ansible Community
    Galaxy
  kind: fact
  owner: Ansible Community
  source_url: https://forum.ansible.com/t/galaxy-ansible-com-currently-down/47041
  passage: The Ansible Community leadership is aware of a security incident related to Ansible Community Galaxy
- text: Containment includes taking the site offline, credential rotation and invalidation of all Galaxy sessions
  kind: fact
  owner: Ansible Community
  source_url: https://forum.ansible.com/t/galaxy-ansible-com-currently-down/47041
  passage: Containment measures (including taking the site offline, credential rotation and invalidation of all
    Galaxy sessions) have been implemented
- text: The site remains offline during the investigation
  kind: fact
  owner: Ansible Community
  source_url: https://forum.ansible.com/t/galaxy-ansible-com-currently-down/47041
  passage: The site will remain offline during the investigation
- text: Lava says an attacker exploited a zero-day to compromise Galaxy's production infrastructure
  kind: claim
  owner: Lava Security
  source_url: https://lava.security/blog/ansible-galaxy-compromise
  passage: an attacker had exploited a zero-day vulnerability to compromise Ansible Galaxy’s production infrastructure
- text: Organisations that downloaded collections since 7 December, directly or via mirror or cache, should verify
    integrity
  kind: claim
  owner: Lava Security
  source_url: https://lava.security/blog/ansible-galaxy-compromise
  passage: Organizations that downloaded collections from Ansible Galaxy since December 7, when the attack took
    place, directly or through a mirror or cache, should verify their integrity
- text: Lava is withholding technical details while coordinating disclosure with Red Hat
  kind: fact
  owner: Lava Security
  source_url: https://lava.security/blog/ansible-galaxy-compromise
  passage: We are withholding technical details of the vulnerability while coordinating disclosure with Red Hat.
- text: Version pinning alone does not guarantee the downloaded code matches the reviewed release
  kind: exposure
  owner: Lava Security
  source_url: https://lava.security/blog/ansible-galaxy-compromise
  passage: Version pinning alone cannot guarantee that the code downloaded from a compromised registry matches the
    release originally reviewed and approved.
- text: Compare saved archive SHA-256 checksums with those recorded at approval; a fresh download only shows what
    Galaxy serves today
  kind: interim-mitigation
  owner: Lava Security
  source_url: https://lava.security/blog/ansible-galaxy-compromise
  passage: If you saved the archive, compare its SHA-256 checksum with the one you recorded when you approved the
    release.
- text: 'Unexplained differences: treat systems where the collection ran as potentially compromised and rotate credentials
    the automation could access'
  kind: post-compromise-check
  owner: Lava Security
  source_url: https://lava.security/blog/ansible-galaxy-compromise
  passage: If you cannot explain it, treat the systems where the collection ran as potentially compromised and rotate
    the credentials your automation could access.
- text: StepSecurity assesses that the importer ran ansible-doc on uploads, executing their Python code inside the
    import worker
  kind: assessment
  owner: StepSecurity
  source_url: https://www.stepsecurity.io/blog/ansible-galaxy-compromise-what-we-verified-how-to-check-exposure
  passage: Galaxy's importer ran `ansible-doc` on uploaded collections, which executes their Python code inside
    the import worker.
- text: The import worker holds the database password, storage access and Kubernetes service-account token
  kind: assessment
  owner: StepSecurity
  source_url: https://www.stepsecurity.io/blog/ansible-galaxy-compromise-what-we-verified-how-to-check-exposure
  passage: 'That worker holds the credentials Galaxy itself uses: its PostgreSQL database password, its storage
    access and its Kubernetes service-account token.'
- text: Uploads of 7 December targeted cloud and cluster credentials, the database and users' GitHub OAuth tokens
  kind: assessment
  owner: StepSecurity
  source_url: https://www.stepsecurity.io/blog/ansible-galaxy-compromise-what-we-verified-how-to-check-exposure
  passage: aimed at Galaxy's cloud and cluster credentials, its database, and **the GitHub OAuth tokens of Galaxy
    users**
- text: Results were read back through Galaxy's import error log, with no external server
  kind: assessment
  owner: StepSecurity
  source_url: https://www.stepsecurity.io/blog/ansible-galaxy-compromise-what-we-verified-how-to-check-exposure
  passage: Galaxy shows the import error log to the uploader, so the attacker simply read the results back.
- text: 1,026 collection versions published 7 to 26 December were recovered and checked
  kind: fact
  owner: StepSecurity
  source_url: https://www.stepsecurity.io/blog/ansible-galaxy-compromise-what-we-verified-how-to-check-exposure
  passage: We recovered **1,026 collection versions** that Galaxy published between 7 and 26 December.
- text: No malicious change found in any installable collection, and StepSecurity states this is not an all-clear
  kind: claim
  owner: StepSecurity
  source_url: https://www.stepsecurity.io/blog/ansible-galaxy-compromise-what-we-verified-how-to-check-exposure
  passage: We found **no malicious change to any collection a user would install.**
- text: Public-mirror analysis is not an all-clear
  kind: claim
  owner: StepSecurity
  source_url: https://www.stepsecurity.io/blog/ansible-galaxy-compromise-what-we-verified-how-to-check-exposure
  passage: '**This is not an all-clear.** It covers what public mirrors preserved.'
- text: 'Self-hosted galaxy_ng or Private Automation Hub: set run_ansible_doc = False in the importer configuration'
  kind: interim-mitigation
  owner: StepSecurity
  source_url: https://www.stepsecurity.io/blog/ansible-galaxy-compromise-what-we-verified-how-to-check-exposure
  passage: set `run_ansible_doc = False` in the importer configuration (`/etc/galaxy-importer/galaxy-importer.cfg`)
- text: Revoke the Ansible Galaxy GitHub OAuth app if you ever logged in with GitHub and rotate Galaxy API tokens
    used for publishing
  kind: post-compromise-check
  owner: StepSecurity
  source_url: https://www.stepsecurity.io/blog/ansible-galaxy-compromise-what-we-verified-how-to-check-exposure
  passage: '**Revoke the "Ansible Galaxy" GitHub OAuth app** under GitHub Settings'
- text: Community content on Galaxy is unsigned, so signatures do not help
  kind: exposure
  owner: StepSecurity
  source_url: https://www.stepsecurity.io/blog/ansible-galaxy-compromise-what-we-verified-how-to-check-exposure
  passage: Community content on Galaxy is unsigned
- text: Red Hat has not said whether its hosted Automation Hub was affected
  kind: fact
  owner: StepSecurity
  source_url: https://www.stepsecurity.io/blog/ansible-galaxy-compromise-what-we-verified-how-to-check-exposure
  passage: Red Hat has not said whether it was affected.
- text: Self-hosted operators should review imports since 7 December and rotate import-worker credentials
  kind: post-compromise-check
  owner: StepSecurity
  source_url: https://www.stepsecurity.io/blog/ansible-galaxy-compromise-what-we-verified-how-to-check-exposure
  passage: rotate the credentials your import workers hold
- text: Publishers should rotate Galaxy API tokens
  kind: post-compromise-check
  owner: StepSecurity
  source_url: https://www.stepsecurity.io/blog/ansible-galaxy-compromise-what-we-verified-how-to-check-exposure
  passage: '**rotate Galaxy API tokens** used for publishing'
- text: TNW relays Brian Krebs, citing Lava, that AWS access keys and platform administrator credentials were obtained;
    TNW did not find this in Lava's post
  kind: claim
  owner: Brian Krebs (relayed by TNW)
  source_url: https://thenextweb.com/news/ansible-galaxy-breach-lava-security-red-hat-offline
  passage: the attacker obtained access keys for Amazon’s cloud and administrator credentials for the platform
evidence:
- quote: an attacker had exploited a zero-day vulnerability to compromise Ansible Galaxy’s production infrastructure
  attribution: Lava Security
  source_url: https://lava.security/blog/ansible-galaxy-compromise
- quote: The Ansible Community leadership is aware of a security incident related to Ansible Community Galaxy
  attribution: Ansible Community
  source_url: https://forum.ansible.com/t/galaxy-ansible-com-currently-down/47041
region_nexus: global; any organisation that pulls Ansible Galaxy content into automation pipelines
primary_sector_nexus: 'indirect: infrastructure automation used in public-sector IT operations, with high-privilege
  execution'
sector: cross-sector
cves: []
techniques:
- T1190
- T1059.006
- T1528
- T1552
affected_products:
- Ansible Community Galaxy
- galaxy_ng (self-hosted)
- Red Hat Private Automation Hub (per StepSecurity guidance)
entity_keys: []
new_entities:
- key: incident:ansible-galaxy-compromise-2026-12
  type: incident
  name: Ansible Galaxy compromise (December 2026)
  aliases: []
  summary: Exploited zero-day compromise of Ansible Community Galaxy's production infrastructure, dated to 7 December
    2026 and reported by Lava Security on 26 December; Galaxy was taken offline (Ansible Community and Lava, 2026-12-28).
- key: product:ansible-galaxy
  type: product
  name: Ansible Galaxy
  aliases:
  - Ansible Community Galaxy
  summary: Public registry for Ansible collections and roles (Lava Security, 2026-12-28).
relation_suggestions: []
verification: MULTI-SOURCE
confidence: HIGH
novelty: new
extended_notes: 'Forum post was published 2026-12-26 and updated 14:20 UTC 2026-12-28 (no return date). TNW says
  Red Hat''s paid Automation Platform status page listed it as working on 28 December. StepSecurity also lists what
  it could not check: nine replacement archives, legacy roles, Red Hat Automation Hub. Attacker namespace, collection
  names and hashes are deliberately not carried.

  '

# S3#3
title: 'Apache ActiveMQ Classic CVE-2026-149118: unauthenticated code execution on brokers with a WebSocket connector
  enabled, which older shipped configurations had on'
sources:
- url: https://activemq.apache.org/security-advisories.data/CVE-2026-149118-announcement.txt
  publisher: Apache ActiveMQ
  date: '2026-12-27'
  role: primary
- url: https://thehackernews.com/2026/12/critical-apache-activemq-flaw-allows.html
  publisher: The Hacker News
  date: '2026-12-28'
  role: corroborating
discovery_trace: 'first seen at: hackernews (probe), URL https://thehackernews.com/2026/12/critical-apache-activemq-flaw-allows.html
  -> primary: Apache ActiveMQ announcement, URL https://activemq.apache.org/security-advisories.data/CVE-2026-149118-announcement.txt
  (linked from https://activemq.apache.org/components/classic/security; the lists.apache.org thread did not read)'
summary: 'Apache rates CVE-2026-149118 in ActiveMQ Classic critical: an unauthenticated attacker who reaches an
  enabled WS or WSS connector can send a crafted HTTP upgrade request that makes the broker invoke unintended transport
  factories and load attacker-controlled broker configuration, which may lead to code execution as the broker process;
  the processing runs before authentication and authorisation, so those controls do not stop it. Affected are 5.14.0
  before 5.19.13 and 6.0.0 before 6.4.1, fixed in 5.19.13 and 6.4.1. WebSocket transport is disabled by default
  in the current standard configuration, but the shipped activemq.xml of 5.19.6 and 6.2.5 defines an active ws connector
  on all interfaces at port 61614, so an installation that carried such a file through upgrades can still expose
  it: check the effective transportConnectors and who can reach the port (T1190). The Hacker News found no public
  report of exploitation and no KEV entry as of 28 December. The same weekend Apache published further ActiveMQ
  Classic CVEs.

  '
claims:
- text: Unauthenticated attacker with access to an enabled WS or WSS connector can cause invocation of unintended
    transport factories and code execution
  kind: fact
  owner: Apache ActiveMQ
  source_url: https://activemq.apache.org/security-advisories.data/CVE-2026-149118-announcement.txt
  passage: A remote, unauthenticated attacker with access to an enabled WebSocket (WS or WSS) connector can submit
    a crafted HTTP upgrade request that causes the broker to invoke unintended transport factories and load attacker-controlled
    broker configuration.
- text: Authentication and authorisation do not prevent exploitation
  kind: fact
  owner: Apache ActiveMQ
  source_url: https://activemq.apache.org/security-advisories.data/CVE-2026-149118-announcement.txt
  passage: The vulnerable processing occurs before broker authentication and authorization, so those controls do
    not prevent exploitation.
- text: WebSocket transport is disabled by default in the standard broker configuration
  kind: exposure
  owner: Apache ActiveMQ
  source_url: https://activemq.apache.org/security-advisories.data/CVE-2026-149118-announcement.txt
  passage: WebSocket transport is disabled by default in the standard broker configuration.
- text: Fixed in 5.19.13 and 6.4.1
  kind: fact
  owner: Apache ActiveMQ
  source_url: https://activemq.apache.org/security-advisories.data/CVE-2026-149118-announcement.txt
  passage: Users are recommended to upgrade to version 5.19.13 or 6.4.1, which fixes the issue.
- text: Affected 5.14.0 before 5.19.13
  kind: fact
  owner: Apache ActiveMQ
  source_url: https://activemq.apache.org/security-advisories.data/CVE-2026-149118-announcement.txt
  passage: Apache ActiveMQ 5.14.0 before 5.19.13
- text: Affected 6.0.0 before 6.4.1
  kind: fact
  owner: Apache ActiveMQ
  source_url: https://activemq.apache.org/security-advisories.data/CVE-2026-149118-announcement.txt
  passage: Apache ActiveMQ 6.0.0 before 6.4.1
- text: The shipped configurations of 5.19.6 and 6.2.5 define an active ws connector on port 61614 across all interfaces
  kind: exposure
  owner: The Hacker News
  source_url: https://thehackernews.com/2026/12/critical-apache-activemq-flaw-allows.html
  passage: define the connector as active and listening on port 61614 across all interfaces.
- text: In 5.19.7 and 6.2.6 the line is commented out
  kind: fact
  owner: The Hacker News
  source_url: https://thehackernews.com/2026/12/critical-apache-activemq-flaw-allows.html
  passage: In 5.19.7 and 6.2.6 the same line is commented out
- text: A configuration file kept from older releases can leave the connector enabled regardless of the running
    version
  kind: exposure
  owner: The Hacker News
  source_url: https://thehackernews.com/2026/12/critical-apache-activemq-flaw-allows.html
  passage: An administrator who kept a configuration file from those releases through later upgrades can still have
    the connector enabled, regardless of which version the broker runs now.
- text: No public exploitation reports and no KEV entry as of 28 December
  kind: claim
  owner: The Hacker News
  source_url: https://thehackernews.com/2026/12/critical-apache-activemq-flaw-allows.html
  passage: Searches by The Hacker News found no public reports of attacks exploiting the flaw, and CISA's Known
    Exploited Vulnerabilities catalog had no entry for it as of today.
- text: One of 17 CVE records Apache published for ActiveMQ Classic that weekend
  kind: fact
  owner: The Hacker News
  source_url: https://thehackernews.com/2026/12/critical-apache-activemq-flaw-allows.html
  passage: The flaw is one of 17 CVE records Apache published for ActiveMQ Classic over the same weekend.
evidence:
- quote: A remote, unauthenticated attacker with access to an enabled WebSocket (WS or WSS) connector can submit
    a crafted HTTP upgrade request
  attribution: Apache ActiveMQ
  source_url: https://activemq.apache.org/security-advisories.data/CVE-2026-149118-announcement.txt
region_nexus: global
primary_sector_nexus: 'indirect: broker middleware in public-sector integration and application stacks'
sector: cross-sector
cves:
- CVE-2026-149118
techniques:
- T1190
affected_products:
- Apache ActiveMQ Classic 5.14.0 to 5.19.12 and 6.0.0 to 6.4.0
entity_keys: []
new_entities:
- key: product:apache-activemq
  type: product
  name: Apache ActiveMQ Classic
  aliases:
  - Apache ActiveMQ
  summary: Open-source Java message broker (Apache advisory, 2026-12-27).
relation_suggestions: []
verification: MULTI-SOURCE
confidence: HIGH
novelty: new
cve_table:
- cve: CVE-2026-149118
  product: Apache ActiveMQ Classic
  cvss: null
  cvss_version: null
  kev: false
  exploited: no public report found (The Hacker News, 2026-12-28)
  affected: 5.14.0 before 5.19.13; 6.0.0 before 6.4.1
  fixed: 5.19.13; 6.4.1
  type: remote code execution via WebSocket subprotocol negotiation
  vector: network
  auth: none; needs an enabled and reachable WS or WSS connector
  source: https://activemq.apache.org/security-advisories.data/CVE-2026-149118-announcement.txt
extended_notes: 'S3 read the release configuration files of 5.19.6 and 6.2.5 (raw.githubusercontent.com/apache/activemq,
  tags activemq-5.19.6 and activemq-6.2.5, assembly/src/release/conf/activemq.xml): the ws connector line is active;
  5.19.7 and 6.4.0 comment it out. Batch on https://activemq.apache.org/components/classic/security (not items):
  CVE-2026-149112 (moderate; LDAPLoginModule or EncryptableLDAPLoginModule with missing or empty userSearchMatching
  accepts unauthenticated clients, fixed 5.19.13/6.4.1); CVE-2026-148989 (important; TLS client-certificate authentication
  bypass on needClientAuth connectors after a handshake Java Error; the advisory text mixes 5.19.3 and 5.19.13 for
  some modules); CVE-2026-148953 (moderate, deserialisation allowlist bypass); CVE-2026-149146 (wildcard durable
  subscription read-authorisation bypass, the separate reactivation advisory needs an opt-in plugin); CVE-2026-147401
  (pre-auth OpenWire recursion DoS); CVE-2026-158212, 155805, 154346, 154292, 154290, 153094, 151882, 151800, 151796,
  148904, 144427, 142467 (other authorisation, resource and low-severity issues, not reviewed one by one). The Apache
  Airflow provider advisories of the same weekend are S1''s subject.

  '

# S3#4
title: 'Cacti 1.2.31 behind nginx with PHP-FPM and no file check: unauthenticated permanent administrator creation,
  no fixed release, public PoC (GHSA-qpc4-4j9q-wc9g)'
sources:
- url: https://github.com/Cacti/cacti/security/advisories/GHSA-qpc4-4j9q-wc9g
  publisher: Cacti project (GitHub advisory)
  date: '2026-12-27'
  role: primary
- url: https://fieldeffect.com/blog/two-unpatched-cacti-vulnerabilities-require-mitigation
  publisher: Field Effect
  date: '2026-12-28'
  role: corroborating
- url: https://thehackernews.com/2026/12/critical-cacti-flaw-lets-attackers.html
  publisher: The Hacker News
  date: '2026-12-28'
  role: corroborating
discovery_trace: 'first seen at: hackernews (probe), URL https://thehackernews.com/2026/12/critical-cacti-flaw-lets-attackers.html
  -> primary: Cacti GitHub advisory, URL https://github.com/Cacti/cacti/security/advisories/GHSA-qpc4-4j9q-wc9g;
  corroboration: Field Effect, URL https://fieldeffect.com/blog/two-unpatched-cacti-vulnerabilities-require-mitigation
  (S1 released its claim on this GHSA to S3)'
summary: 'The Cacti project''s advisory states that on 1.2.31 and develop, behind nginx with PHP-FPM where nginx
  does not check that the PHP file exists, a request that appends a login-exempt page name to an administrative
  page skips authentication, so a stranger can create a permanent administrator account; it affects 1.2.0 to 1.2.31,
  lists no patched version, has no CVE, is rated 9.8 and carries a working proof of concept (T1190, T1136.001).
  The advisory names the packaged default nginx server of Rocky 9 as affected and says the php packages of Fedora,
  CentOS Stream and Alma ship the same text. The interim fix is a file-existence check in every PHP location (or
  cgi.fix_pathinfo=0 for the pool). Field Effect says exploitation in the wild is not confirmed, that an account
  created this way stays after the nginx change, and advises reviewing administrator accounts and nginx access logs
  for requests containing several PHP filenames, such as an administrative script followed by logout.php. This is
  a separate flaw from 4HTTP2SHELL, which the store already covers.

  '
claims:
- text: Behind nginx with PHP-FPM without a file check, an unauthenticated request can open any page and create
    a permanent administrator account
  kind: fact
  owner: Cacti project
  source_url: https://github.com/Cacti/cacti/security/advisories/GHSA-qpc4-4j9q-wc9g
  passage: a stranger without a login can open any page and create a permanent administrator account
- text: The packaged default server of Rocky 9 is in this state, with the same php package text in Fedora, CentOS
    Stream and Alma
  kind: exposure
  owner: Cacti project
  source_url: https://github.com/Cacti/cacti/security/advisories/GHSA-qpc4-4j9q-wc9g
  passage: This is the case in the packaged default server of Rocky 9 (its php.conf; the php packages of Fedora,
    CentOS Stream and Alma ship the same text)
- text: Affected 1.2.0 to 1.2.31, no patched version listed
  kind: fact
  owner: Cacti project
  source_url: https://github.com/Cacti/cacti/security/advisories/GHSA-qpc4-4j9q-wc9g
  passage: affected >= 1.2.0, <= 1.2.31 · patched none listed
- text: Severity 9.8 Critical
  kind: fact
  owner: Cacti project
  source_url: https://github.com/Cacti/cacti/security/advisories/GHSA-qpc4-4j9q-wc9g
  passage: 'Severity: 9.8 (Critical)'
- text: No CVE identifier
  kind: fact
  owner: Cacti project
  source_url: https://github.com/Cacti/cacti/security/advisories/GHSA-qpc4-4j9q-wc9g
  passage: 'CVE ID: No known CVE'
- text: Severity 9.8 (8.1 if the nginx condition is counted as high attack complexity)
  kind: fact
  owner: Cacti project
  source_url: https://github.com/Cacti/cacti/security/advisories/GHSA-qpc4-4j9q-wc9g
  passage: If you count the nginx condition as AC:H, it is 8.1.
- text: Adding a file-existence check to the nginx PHP location closes the route
  kind: interim-mitigation
  owner: Cacti project
  source_url: https://github.com/Cacti/cacti/security/advisories/GHSA-qpc4-4j9q-wc9g
  passage: if (!-f $document_root$fastcgi_script_name) { return 404; }
- text: Public proof-of-concept exploits exist
  kind: fact
  owner: Field Effect
  source_url: https://fieldeffect.com/blog/two-unpatched-cacti-vulnerabilities-require-mitigation
  passage: Public proof-of-concept (PoC) exploits are available for both vulnerabilities.
- text: Exploitation in the wild of the authentication bypass is not confirmed
  kind: claim
  owner: Field Effect
  source_url: https://fieldeffect.com/blog/two-unpatched-cacti-vulnerabilities-require-mitigation
  passage: Exploitation in the wild has not been confirmed.
- text: An account created through the bypass remains valid after the nginx configuration is corrected
  kind: post-compromise-check
  owner: Field Effect
  source_url: https://fieldeffect.com/blog/two-unpatched-cacti-vulnerabilities-require-mitigation
  passage: An account created through the authentication bypass remains valid after the nginx configuration is corrected.
- text: Review nginx access logs for requests with multiple PHP filenames
  kind: detection
  owner: Field Effect
  source_url: https://fieldeffect.com/blog/two-unpatched-cacti-vulnerabilities-require-mitigation
  passage: for requests containing multiple PHP filenames, including administrative scripts followed by login-exempt
    pages such as logout.php.
- text: Researchers report Cacti 1.2.31 does not record account creation in its application log
  kind: claim
  owner: Field Effect (citing Phoenix Security)
  source_url: https://fieldeffect.com/blog/two-unpatched-cacti-vulnerabilities-require-mitigation
  passage: does not record account creation
- text: 'Three setups blocked the attack in the reporter''s lab: nginx file check, cgi.fix_pathinfo=0 and the EPEL
    package 1.2.30-2.el9'
  kind: claim
  owner: The Hacker News
  source_url: https://thehackernews.com/2026/12/critical-cacti-flaw-lets-attackers.html
  passage: 'Three setups blocked the attack in the same lab: nginx with a file check, PHP-FPM with `cgi.fix_pathinfo=0`,
    and the EPEL package 1.2.30-2.el9 with its own nginx file.'
- text: A successful bypass exposes monitoring credentials such as SNMP community strings
  kind: assessment
  owner: Field Effect
  source_url: https://fieldeffect.com/blog/two-unpatched-cacti-vulnerabilities-require-mitigation
  passage: Successful exploitation of the authentication bypass can provide persistent administrative access and
    expose monitoring credentials.
evidence:
- quote: a stranger without a login can open any page and create a permanent administrator account
  attribution: Cacti project
  source_url: https://github.com/Cacti/cacti/security/advisories/GHSA-qpc4-4j9q-wc9g
- quote: Exploitation in the wild has not been confirmed.
  attribution: Field Effect
  source_url: https://fieldeffect.com/blog/two-unpatched-cacti-vulnerabilities-require-mitigation
region_nexus: global; monitoring server used in public-sector infrastructure
primary_sector_nexus: direct where Cacti monitors public-sector networks
sector: public-sector
cves: []
techniques:
- T1190
- T1136.001
affected_products:
- Cacti 1.2.0 to 1.2.31 and develop behind nginx + PHP-FPM without a file check
entity_keys:
- product:cacti
new_entities: []
relation_suggestions: []
verification: MULTI-SOURCE
confidence: HIGH
novelty: new
extended_notes: 'Precondition stops it: an nginx file check, cgi.fix_pathinfo=0, or a setup where nginx does not
  pass non-existent PHP files to PHP-FPM. Existing entry entries/2026-11-28/cacti-1-2-31-4http2root-guest-session-rce-zero-day.md
  (GHSA-5x85, exploited) is a different flaw; the composer may prefer an update record there instead of a new entry.
  Field Effect links 4HTTP2SHELL attempt counts, which the existing entry should be checked for rather than repeated
  here.

  '


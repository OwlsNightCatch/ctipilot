---
schema: 1
kind: vulnerability
title: "CVE-2026-87887, Acronis Backup plugin for cPanel & WHM exploited and on CISA KEV, Plesk extension also affected (CVSS 3.0 7.5)"
headline: "Acronis Backup plugin for cPanel & WHM is exploited and on CISA KEV; update the Plesk extension too"
summary: >
  Acronis advisory SEC-12645 of 2026-12-03 covers CVE-2026-87887, an improper-authorization flaw in the Acronis Backup plugin for cPanel & WHM and the Acronis Backup extension for Plesk that discloses sensitive information to an unauthenticated network request. Acronis says it has detected exploitation in limited, targeted attacks against cPanel & WHM deployments and CISA listed the flaw on 2026-12-03; fixed builds are 1.9.3.1031 for the cPanel & WHM plugin on 1.9.3 and 1.8.12-659 for Plesk, while, as of 2026-12-04, plugin 1.9.4 has no fixed build yet.
discovered_at: "2026-12-04T04:22:14Z"
updated_at: null
event_date: "2026-12-03"
run_id: 2026-12-04T0355Z-intel
priority: notable
immediate_action: null
tags: [vulnerabilities, actively-exploited, cisa-kev, pre-auth, info-disclosure, patch-available]
regions: [global]
sectors: [technology]
entities: ["product:acronis-backup-plugin-for-cpanel-whm-linux", "product:acronis-backup-extension-for-plesk-linux"]
techniques: [T1190]
affected_products: ["Acronis Backup plugin for cPanel & WHM (Linux)", "Acronis Backup extension for Plesk (Linux)"]
cves:
  - id: CVE-2026-87887
    cvss: "7.5"
    epss: null
    type: info-disclosure
    vector: zero-click
    auth: pre-auth
    status: [exploited, cisa-kev, patch-available]
    affected: "cPanel & WHM plugin before build 1.9.3.1031 and version 1.9.4; Plesk extension before build 1.8.12.659"
    fixed: "cPanel & WHM plugin 1.9.3.1031 (1.9.4: no fixed build as of 2026-12-04, Acronis says downgrade to 1.9.3); Plesk extension 1.8.12-659"
sources:
  - url: "https://security-advisory.acronis.com/advisories/SEC-12645"
    publisher: "Acronis Security Advisory Database (SEC-12645)"
    date: "2026-12-03"
    role: primary
  - url: "https://www.cisa.gov/news-events/alerts/2026/12/03/cisa-adds-one-known-exploited-vulnerability-catalog"
    publisher: "CISA"
    date: "2026-12-03"
    role: corroborating
  - url: "https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-143373"
    publisher: "ENISA EUVD (EUVD-2026-143373)"
    date: "2026-12-03"
    role: corroborating
closed_sources: []
evidence:
  - quote: "Exploitation of this vulnerability has been detected in the wild in limited, targeted attacks against Acronis Backup plugin for cPanel & WHM deployments."
    publisher: "Acronis Security Advisory Database (SEC-12645)"
    source_url: "https://security-advisory.acronis.com/advisories/SEC-12645"
  - quote: "CVE-2026-87887 Acronis Backup Incorrect Authorization Vulnerability"
    publisher: "CISA"
    source_url: "https://www.cisa.gov/news-events/alerts/2026/12/03/cisa-adds-one-known-exploited-vulnerability-catalog"
verification: multi-source
sourcing_note: >
  Acronis, the vendor and the CVE's assigner, is the primary source and states the exploitation; CISA's catalogue listing confirms it without describing the attacks. The CVSS 3.0 base score of 7.5 is carried by the ENISA EUVD record, which Acronis assigned, and matches the vector on the advisory.
confidence: high
references: []
deep_dive: false
deep_dive_category: null
org_triage: null
classification:
  reliability: A
  credibility: 1
watchlist_hit: false
actions:
  - "Update the Acronis Backup plugin to build 1.9.3.1031 (downgrade version 1.9.4 to 1.9.3) and the Plesk extension to build 1.8.12-659 on every cPanel & WHM and Plesk server that has it, then check protection plans and pre/post commands in Backup Options for changes nobody made."
updates: []
migrated_from: null
---

Acronis advisory SEC-12645 describes a high-severity improper-authorization flaw (CWE-863) in the Acronis Backup plugin for cPanel & WHM and the Acronis Backup extension for Plesk that allows sensitive information disclosure; the CVSS 3.0 vector is network, no privileges, no user interaction, high confidentiality impact only ([Acronis, 2026-12-03](https://security-advisory.acronis.com/advisories/SEC-12645)). Acronis states that exploitation has been detected in the wild in limited, targeted attacks against cPanel & WHM deployments of the plugin, and names no actor, victim count or technique ([Acronis, 2026-12-03](https://security-advisory.acronis.com/advisories/SEC-12645)). CISA added CVE-2026-87887 to its Known Exploited Vulnerabilities catalogue on 2026-12-03 ([CISA, 2026-12-03](https://www.cisa.gov/news-events/alerts/2026/12/03/cisa-adds-one-known-exploited-vulnerability-catalog)). ENISA's EUVD record, assigned by Acronis, lists the Plesk extension before build 1.8.12.659 and the cPanel & WHM plugin before build 1.9.3.1031, plus version 1.9.4, as affected ([ENISA EUVD, 2026-12-03](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-143373)).

Fixes: on the 1.9.3 plugin Acronis asks for an update to build 1.9.3.1031; for 1.9.4 it has, as of 2026-12-04, no fixed build and says to downgrade to 1.9.3, for which a hotfix is published; the Plesk extension is fixed in build 1.8.12-659, with command-line installation documented where the Plesk catalogue lags ([Acronis, 2026-12-03](https://security-advisory.acronis.com/advisories/SEC-12645)). The advisory does not say what data the flaw discloses, how the attackers used it, which interface must be reachable, or whether the Plesk extension is exploited.

**Exposure:** every cPanel & WHM or Plesk server that has the Acronis Backup plugin or extension installed; read the installed build in the hosting panel and compare it with 1.9.3.1031, 1.9.4 and 1.8.12-659.

**Detection:** audit the backup product's configuration on each such server. Acronis lists unexpected changes to protection plans and unknown pre/post commands configured in Backup Options as the signs to check ([Acronis, 2026-12-03](https://security-advisory.acronis.com/advisories/SEC-12645)); it names no log source.

**Defender takeaway:** update or downgrade as above on every affected hosting server now, because exploitation is confirmed by the vendor and the catalogue, and run the plan and pre/post-command check afterwards, since the advisory does not say an update reverses changes already made.

---
schema: 1
kind: vulnerability
title: "CVE-2026-87887, Acronis Backup plugin for cPanel & WHM exploited and on CISA KEV, Plesk extension also affected (CVSS 3.0 7.5)"
headline: "Acronis Backup plugin for cPanel & WHM is exploited and on CISA KEV; update the Plesk extension too"
summary: >
  Acronis advisory SEC-12645 of 2026-12-03 covers CVE-2026-87887, an improper-authorization flaw in the Acronis Backup plugin for cPanel & WHM and the extension for Plesk that discloses sensitive information to an unauthenticated network request; Acronis detected exploitation in limited, targeted attacks and CISA listed it on 2026-12-03. Acronis reports exploitation of two local privilege escalations in the cPanel & WHM plugin, CVE-2026-152070 and CVE-2026-152079, which CISA listed on 2026-12-18. Current builds are 1.9.3.1040 for cPanel & WHM (1.9.4 has no fixed build as of 2026-12-15, so Acronis says to downgrade) and 1.8.13.666 for Plesk.
discovered_at: "2026-12-04T04:22:14Z"
updated_at: "2026-12-19T04:47:40Z"
event_date: "2026-12-03"
run_id: 2026-12-04T0355Z-intel
priority: notable
immediate_action: null
tags: [vulnerabilities, actively-exploited, cisa-kev, pre-auth, info-disclosure, patch-available]
regions: [global]
sectors: [technology]
entities: ["product:acronis-backup-plugin-for-cpanel-whm-linux", "product:acronis-backup-extension-for-plesk-linux"]
techniques: [T1190, T1068]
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
    fixed: "cPanel & WHM plugin 1.9.3.1031 (1.9.4: no fixed build as of 2026-12-04, Acronis says downgrade to 1.9.3); Plesk extension 1.8.12-659 (1.8.13.666 requested later)"
  - id: CVE-2026-152070
    cvss: "8.8"
    epss: null
    type: priv-esc
    vector: local
    auth: post-auth
    status: [exploited, cisa-kev, patch-available]
    affected: "Acronis Backup plugin for cPanel & WHM (Linux) before build 1.9.3.1039"
    fixed: "cPanel & WHM plugin 1.9.3.1039 (HF5); 1.9.4: no fixed build as of 2026-12-15, Acronis says downgrade to 1.9.3"
  - id: CVE-2026-152079
    cvss: "8.8"
    epss: null
    type: priv-esc
    vector: local
    auth: post-auth
    status: [exploited, cisa-kev, patch-available]
    affected: "Acronis Backup plugin for cPanel & WHM (Linux) before build 1.9.3.1039"
    fixed: "cPanel & WHM plugin 1.9.3.1039 (HF5); 1.9.4: no fixed build as of 2026-12-15, Acronis says downgrade to 1.9.3"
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
  - url: "https://security-advisory.acronis.com/updates/UPD-2612-a721-d5bc"
    publisher: "Acronis (update notice, cPanel & WHM plugin 1.9.3 HF5)"
    date: "2026-12-15"
    role: primary
  - url: "https://www.helpnetsecurity.com/2026/12/16/acronis-backup-plugin-cpanel-vulnerabilities-exploited/"
    publisher: "Help Net Security"
    date: "2026-12-16"
    role: corroborating
  - url: "https://security-advisory.acronis.com/advisories/SEC-12765"
    publisher: "Acronis Security Advisory Database (SEC-12765)"
    date: "2026-12-17"
    role: primary
  - url: "https://security-advisory.acronis.com/advisories/SEC-12778"
    publisher: "Acronis Security Advisory Database (SEC-12778)"
    date: "2026-12-17"
    role: primary
  - url: "https://security-advisory.acronis.com/updates/UPD-2612-c862-3fbe"
    publisher: "Acronis (update notice, cPanel & WHM plugin 1.9.3 HF6)"
    date: "2026-12-18"
    role: corroborating
  - url: "https://security-advisory.acronis.com/updates/UPD-2612-2b75-effa"
    publisher: "Acronis (update notice, Plesk extension 1.8.13)"
    date: "2026-12-17"
    role: corroborating
  - url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
    publisher: "CISA Known Exploited Vulnerabilities catalogue"
    date: "2026-12-18"
    role: corroborating
closed_sources: []
evidence:
  - quote: "Exploitation of this vulnerability has been detected in the wild in limited, targeted attacks against Acronis Backup plugin for cPanel & WHM deployments."
    publisher: "Acronis Security Advisory Database (SEC-12645)"
    source_url: "https://security-advisory.acronis.com/advisories/SEC-12645"
  - quote: "CVE-2026-87887 Acronis Backup Incorrect Authorization Vulnerability"
    publisher: "CISA"
    source_url: "https://www.cisa.gov/news-events/alerts/2026/12/03/cisa-adds-one-known-exploited-vulnerability-catalog"
  - quote: "Exploitation of SEC-12765 and SEC-12778 has been detected in the wild in limited, targeted attacks against Acronis Backup plugin for cPanel & WHM deployments"
    publisher: "Acronis"
    source_url: "https://security-advisory.acronis.com/updates/UPD-2612-a721-d5bc"
  - quote: "Acronis Backup Improper Authorization Vulnerability"
    publisher: "CISA Known Exploited Vulnerabilities catalogue"
    source_url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
  - quote: "Acronis Backup OS Command Injection Vulnerability"
    publisher: "CISA Known Exploited Vulnerabilities catalogue"
    source_url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
verification: multi-source
sourcing_note: "Acronis, the vendor and the CVE's assigner, is the primary source and states the exploitation, which CISA's catalogue listing confirms without describing the attacks; the CVSS 3.0 score of 7.5 is carried by the ENISA EUVD record, which Acronis assigned. The two further exploited bugs, the hotfix build and the post-update checks come from Acronis's update notice of 2026-12-15, which Help Net Security reported a day later; their CVE ids, scores and weakness classes come from advisories SEC-12765 and SEC-12778, and their catalogue listing from CISA's feed."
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
  - "Update the Acronis Backup plugin to build 1.9.3.1040 (downgrade version 1.9.4 to 1.9.3 first) and the Plesk extension to build 1.8.13.666 (1.8.12-659 fixes CVE-2026-87887) on every cPanel & WHM and Plesk server that has it, then check protection plans and pre/post commands in Backup Options for changes nobody made and, on a cPanel & WHM server where compromise is suspected, replace the hosting-panel API client credentials."
updates:
  - at: "2026-12-17T04:44:39Z"
    run_id: 2026-12-17T0355Z-intel
    type: update
    summary: >
      Acronis's update notice of 2026-12-15 reports exploitation of two further bugs in the Acronis Backup
      plugin for cPanel & WHM, SEC-12765 and SEC-12778 (no CVE, CVSS or technical detail given), and asks
      1.9.3 users to update to hotfix build 1.9.3.1036, which covers six vulnerabilities; Help Net
      Security notes it leaves open whether either exploited bug is the high-severity one.
    fields: [actions, body, evidence, sources, sourcing_note, summary]
  - at: "2026-12-19T04:47:40Z"
    run_id: 2026-12-19T0355Z-intel
    type: update
    summary: >
      CISA listed two Acronis Backup plugin for cPanel & WHM local privilege escalations, CVE-2026-152070
      and CVE-2026-152079, on 2026-12-18; they are the SEC-12765 and SEC-12778 bugs Acronis reports
      exploited in limited, targeted attacks. Acronis's update notice gives build 1.9.3.1039 (HF5) as the
      fixed build, replacing 1.9.3.1036; a later notice (HF6) fixes three further local flaws with no
      signs of exploitation, and the Plesk extension notice asks for build 1.8.13.666.
    fields: [actions, body, cves, evidence, sources, sourcing_note, summary, techniques]
  - at: "2026-12-20T15:44:06Z"
    run_id: 2026-12-20T1406Z-audit
    type: improvement
    internal: true
    summary: >
      The fixed-build clause names the notice's own revision date instead of the date it was read.
    fields: [body]
  - at: "2026-12-31T07:44:21Z"
    run_id: 2026-12-27T1406Z-audit
    type: improvement
    summary: >
      The current build for the cPanel & WHM plugin is 1.9.3.1040. It fixes two local privilege
      escalations rated 8.8 and one low flaw that build 1.9.3.1039 does not.
    fields: [actions, body, summary]
migrated_from: null
---

Acronis advisory SEC-12645 describes a high-severity improper-authorization flaw (CWE-863) in the Acronis Backup plugin for cPanel & WHM and the Acronis Backup extension for Plesk that allows sensitive information disclosure; the CVSS 3.0 vector is network, no privileges, no user interaction, high confidentiality impact only ([Acronis, 2026-12-03](https://security-advisory.acronis.com/advisories/SEC-12645)). Acronis states that exploitation has been detected in the wild in limited, targeted attacks against cPanel & WHM deployments of the plugin, and names no actor, victim count or technique ([Acronis, 2026-12-03](https://security-advisory.acronis.com/advisories/SEC-12645)). CISA added CVE-2026-87887 to its Known Exploited Vulnerabilities catalogue on 2026-12-03 ([CISA, 2026-12-03](https://www.cisa.gov/news-events/alerts/2026/12/03/cisa-adds-one-known-exploited-vulnerability-catalog)). ENISA's EUVD record, assigned by Acronis, lists the Plesk extension before build 1.8.12.659 and the cPanel & WHM plugin before build 1.9.3.1031, plus version 1.9.4, as affected ([ENISA EUVD, 2026-12-03](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-143373)).

Fixes: on the 1.9.3 plugin the advisory asks for an update to build 1.9.3.1031 ([Acronis, 2026-12-03](https://security-advisory.acronis.com/advisories/SEC-12645)) and the update notice asks for build 1.9.3.1039 ([Acronis, 2026-12-15](https://security-advisory.acronis.com/updates/UPD-2612-a721-d5bc)); for 1.9.4 it has, as of 2026-12-04, no fixed build and says to downgrade to 1.9.3, for which a hotfix is published; the Plesk extension is fixed in build 1.8.12-659, with command-line installation documented where the Plesk catalogue lags ([Acronis, 2026-12-03](https://security-advisory.acronis.com/advisories/SEC-12645)); a later notice asks for build 1.8.13.666, which fixes four further high flaws ([Acronis, 2026-12-17](https://security-advisory.acronis.com/updates/UPD-2612-2b75-effa)). The advisory does not say what data the flaw discloses, how the attackers used it, which interface must be reachable, or whether the Plesk extension is exploited.

**Exposure:** every cPanel & WHM or Plesk server that has the Acronis Backup plugin or extension installed; read the installed build in the hosting panel and compare it with 1.9.3.1040, 1.9.4 and 1.8.13.666.

**Detection:** audit the backup product's configuration on each such server. Acronis lists unexpected changes to protection plans and unknown pre/post commands configured in Backup Options as the signs to check ([Acronis, 2026-12-03](https://security-advisory.acronis.com/advisories/SEC-12645)); it names no log source.

**Defender takeaway:** update or downgrade as above on every affected hosting server now, because exploitation is confirmed by the vendor and the catalogue, and run the plan and pre/post-command check afterwards, since the advisory does not say an update reverses changes already made.

## Update — 2026-12-17T04:44:39Z

Acronis's update notice for the cPanel & WHM plugin version 1.9.3 HF5 reports exploitation of two further bugs, SEC-12765 and SEC-12778: "Exploitation of SEC-12765 and SEC-12778 has been detected in the wild in limited, targeted attacks against Acronis Backup plugin for cPanel & WHM deployments" ([Acronis, 2026-12-15](https://security-advisory.acronis.com/updates/UPD-2612-a721-d5bc)). The notice's description names the bugs only by Acronis's internal IDs and gives no technical detail ([Acronis, 2026-12-15](https://security-advisory.acronis.com/updates/UPD-2612-a721-d5bc)). Help Net Security, reporting the notice on 2026-12-16, gave hotfix build 1.9.3.1036 (HF5) as fixing six vulnerabilities, one high and five medium, and noted it left open whether either exploited bug was the high-severity one ([Help Net Security, 2026-12-16](https://www.helpnetsecurity.com/2026/12/16/acronis-backup-plugin-cpanel-vulnerabilities-exploited/)). Acronis asks 1.9.3 users to update as soon as possible; for 1.9.4 a fixed build is being prepared and until it ships the advice is to downgrade to 1.9.3 ([Acronis, 2026-12-15](https://security-advisory.acronis.com/updates/UPD-2612-a721-d5bc)). After updating, the same signs apply (unexpected changes to protection plans, unknown pre/post commands in Backup Options), and where compromise is suspected the notice has admins delete the local API client and register a new hosting-panel API client with a new client ID and secret ([Acronis, 2026-12-15](https://security-advisory.acronis.com/updates/UPD-2612-a721-d5bc)).

## Update — 2026-12-19T04:47:40Z

CISA added CVE-2026-152070 and CVE-2026-152079 to its Known Exploited Vulnerabilities catalogue on 2026-12-18 ([CISA, 2026-12-18](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json)). They are the bugs Acronis tracks as SEC-12765, an improper authorization in system log collection (CWE-863), and SEC-12778, an OS command injection (CWE-78): Acronis published both on 2026-12-17 as local privilege escalation, rates each high at CVSS 3.0 8.8 (local vector, low privileges, changed scope) and lists the Acronis Backup plugin for cPanel & WHM (Linux) before build 1.9.3.1039 as affected ([Acronis SEC-12765, 2026-12-17](https://security-advisory.acronis.com/advisories/SEC-12765); [Acronis SEC-12778, 2026-12-17](https://security-advisory.acronis.com/advisories/SEC-12778)). Acronis's update notice for the 1.9.3 hotfix HF5 states that exploitation of both was detected in the wild in limited, targeted attacks against plugin deployments ([Acronis, 2026-12-15](https://security-advisory.acronis.com/updates/UPD-2612-a721-d5bc)).

Help Net Security's report of 2026-12-16 gave the fixed build as 1.9.3.1036 with one high and five medium fixes ([Help Net Security, 2026-12-16](https://www.helpnetsecurity.com/2026/12/16/acronis-backup-plugin-cpanel-vulnerabilities-exploited/)); the notice, updated on 2026-12-17, gives 1.9.3.1039 (HF5), with five high and one medium fix ([Acronis, 2026-12-15](https://security-advisory.acronis.com/updates/UPD-2612-a721-d5bc)). Acronis's Plesk notice asks for extension build 1.8.13.666, which fixes four further high flaws, with no signs of exploitation ([Acronis, 2026-12-17](https://security-advisory.acronis.com/updates/UPD-2612-2b75-effa)). A notice for version 1.9.3 HF6 fixes two further high local issues and one low, and Acronis says it sees no signs of active exploitation of them ([Acronis, 2026-12-18](https://security-advisory.acronis.com/updates/UPD-2612-c862-3fbe)).

## Improvement — 2026-12-31T07:44:21Z

The current build for the cPanel & WHM plugin is 1.9.3.1040. It fixes two more local privilege escalations rated 8.8 and one low flaw, and Acronis sees no signs of active exploitation of them ([Acronis, 2026-12-18](https://security-advisory.acronis.com/updates/UPD-2612-c862-3fbe)). Build 1.9.3.1039 closes the exploited flaws but not these.

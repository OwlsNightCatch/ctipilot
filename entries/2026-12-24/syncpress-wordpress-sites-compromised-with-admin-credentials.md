---
schema: 1
kind: threat
title: "SyncPress: WordPress sites compromised, apparently with admin credentials, serve ClickFix lures"
headline: "SyncPress runs fake plugins on about 1,000 WordPress sites for ClickFix lures; skimmers elsewhere appear linked"
summary: >
  Netskope reports that since September 2026 an operation it calls SyncPress has run hidden fake plugins on about
  1,000 WordPress sites, installed, it assesses, with valid administrator credentials. Selected visitors get a
  ClickFix lure that installs a Node.js implant, site admins get a phishing advisory, and skimmers on separate
  shops that appear linked target shoppers.
discovered_at: "2026-12-24T04:35:54Z"
updated_at: null
event_date: "2026-12-22"
run_id: 2026-12-24T0355Z-intel
priority: notable
immediate_action: null
tags: [phishing, infostealer, cloud]
regions: [global, europe]
sectors: [technology, retail]
entities: [campaign:syncpress]
techniques: [T1078, T1189, T1204.004, T1218.007, T1059.005, T1059.007, T1053.005, T1564, T1566.001, T1204.002, T1056.003]
affected_products: ["WordPress"]
cves: []
sources:
  - url: "https://threatlabs.netskope.com/blog/2026/12/syncpress-multi-crime-ops"
    publisher: "Netskope Threat Labs"
    date: "2026-12-22"
    role: primary
  - url: "https://www.darkreading.com/application-security/syncpress-campaign-wordpress-attackapalooza"
    publisher: "Dark Reading"
    date: "2026-12-23"
    role: corroborating
closed_sources: []
evidence:
  - quote: "The evidence points to automated use of valid admin credentials."
    publisher: "Netskope Threat Labs"
verification: single-source
sourcing_note: >
  Netskope Threat Labs observed the campaign; the news report relays it and adds that the cited CVE does not exist.
confidence: medium
references: []
deep_dive: false
deep_dive_category: null
org_triage: null
classification:
  reliability: B
  credibility: 2
watchlist_hit: false
actions:
  - "On every public WordPress site, list wp-content/plugins on disk and remove plugins the admin list does not show, then rotate that site's administrator passwords."
updates: []
migrated_from: null
---

Netskope Threat Labs reports an operation it names SyncPress that since September 2026 has run fake plugins on about 1,000 WordPress sites; the plugins arrive as ordinary uploads and hide from the admin plugin list, and new versions reached sites in scripted runs on 14 and 21 December ([Netskope, 2026-12-22](https://threatlabs.netskope.com/blog/2026/12/syncpress-multi-crime-ops)). The sampled sites share no vulnerable component, and Netskope assesses the installs as automated use of valid administrator credentials. Visitors selected by browser fingerprint see a fake Cloudflare CAPTCHA that has them paste a command already on their clipboard into the Windows Run dialog; it silently installs an MSI with a signed Node.js binary and an obfuscated implant, started by a hidden VBS launcher and a scheduled task at logon and every 15 minutes ([Netskope, 2026-12-22](https://threatlabs.netskope.com/blog/2026/12/syncpress-multi-crime-ops)). In a phishing campaign dating from late 2025, site administrators are separately mailed a fake WordPress Team advisory whose shortcut file shows a decoy PDF while downloading an MSI Netskope classes as MetaStealer-like ([Netskope, 2026-12-22](https://threatlabs.netskope.com/blog/2026/12/syncpress-multi-crime-ops)); the advisory cites a CVE that [Dark Reading says does not exist](https://www.darkreading.com/application-security/syncpress-campaign-wordpress-attackapalooza). Netskope also describes card skimmers on other shops, targeting PayPlug in France, Redsys in Spain and Telr in the United Arab Emirates, on infrastructure it says appears to link them to the WordPress operation ([Netskope, 2026-12-22](https://threatlabs.netskope.com/blog/2026/12/syncpress-multi-crime-ops)).

**Exposure:** WordPress sites whose administrator credentials may have been stolen or reused, and Windows users who visit them.

**Detection:** on web servers, plugin directories on disk that the admin plugin list does not show, and bursts of scripted administrator logins and plugin uploads; on endpoints, msiexec installing an MSI after a Run-dialog command, a signed Node.js binary started by a hidden script, and a new scheduled task that runs at logon and every 15 minutes ([Netskope, 2026-12-22](https://threatlabs.netskope.com/blog/2026/12/syncpress-multi-crime-ops)).

**Triage:** a signed Node.js binary is normal on developer machines; its launch by a hidden script with a 15-minute task on an ordinary workstation is not.

**Defender takeaway:** check plugin directories on disk rather than the admin list and rotate administrator credentials, as [Netskope advises](https://threatlabs.netskope.com/blog/2026/12/syncpress-multi-crime-ops), and tell users never to paste a command from a verification page.

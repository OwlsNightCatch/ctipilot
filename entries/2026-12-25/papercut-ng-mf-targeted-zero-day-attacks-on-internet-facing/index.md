---
schema: 1
kind: vulnerability
title: "PaperCut NG and MF: targeted zero-day exploitation of internet-facing servers, fixes due 29 December"
headline: "PaperCut NG/MF under targeted zero-day attack: block internet access until the 29 December fixes"
summary: >
  PaperCut reports targeted exploitation of internet-reachable PaperCut NG and MF servers through
  chains of multiple vulnerabilities whose CVE ids are not yet published. Fixes in 26.0.8 and 25.0.15
  are due 29 December 2026 at 10:00 AEDT; the 10 December releases do not include them all, and
  version 24 and earlier get no backport. Block internet access now and check servers for compromise.
discovered_at: "2026-12-25T04:22:00Z"
updated_at: null
event_date: "2026-12-24"
run_id: 2026-12-25T0355Z-intel
priority: critical
immediate_action:
  title: "Take internet-facing PaperCut NG and MF off the internet now"
  action: >
    PaperCut reports targeted exploitation of internet-reachable NG and MF servers through
    multi-step chains whose details it has not published, and the fixes are due only on 29 December.
    Block all inbound internet access, including through reverse proxies, and run PaperCut's
    compromise checks on every server that was reachable.
tags: [vulnerabilities, zero-day, actively-exploited, no-patch, ai-abuse]
regions: [global]
sectors: [public-sector, education]
entities: ["product:papercut-ng", "product:papercut-mf"]
techniques: [T1190]
affected_products: ["PaperCut NG", "PaperCut MF"]
cves: []
sources:
  - url: "https://www.papercut.com/kb/Main/advance-notice-papercut-ng-mf-security-update-scheduled-for-tuesday-29-december-2026/"
    publisher: "PaperCut"
    date: "2026-12-24"
    role: primary
  - url: "https://www.cert.cyber.gouv.fr/alerte/CERTFR-2026-ALE-025/"
    publisher: "CERT-FR"
    date: "2026-12-24"
    role: corroborating
  - url: "https://www.esentire.com/security-advisories/papercut-ng-mf-zero-day-vulnerabilities-exploited-in-ai-assisted-attacks"
    publisher: "eSentire"
    date: "2026-12-24"
    role: corroborating
closed_sources: []
evidence:
  - quote: "We are aware of targeted exploitation of servers that can be reached from the internet."
    publisher: "PaperCut"
  - quote: "It is not technically feasible to backport the fixes to version 24 or earlier."
    publisher: "PaperCut"
verification: single-source
sourcing_note: "PaperCut's notice is the only first-hand account; CERT-FR and eSentire report from it. No CVE identifiers or technical details are published as of 2026-12-25."
confidence: high
references: ["2026-08-29/papercut-ng-mf-tapestry-request-confusion-preauth-rce"]
deep_dive: false
deep_dive_category: null
org_triage: null
classification:
  reliability: A
  credibility: 2
watchlist_hit: false
actions:
  - "Block all inbound internet access to PaperCut NG and MF servers at the firewall, including through reverse proxies and published services, until 26.0.8 or 25.0.15 is installed (version 24 and earlier gets no fix and should move to 26 first); give administrators a VPN for remote management."
  - "Run PaperCut's compromise checks on every NG or MF server that was internet-reachable; if compromise is suspected, start incident response, secure current backups, wipe and rebuild the Application Server, restore a clean backup from before the suspicious behaviour and rotate associated credentials."
updates: []
migrated_from: null
---

PaperCut says it has been briefed in confidence by security intelligence groups and Anthropic's security research lab that complex AI-generated multi-step attacks are being developed and used against PaperCut NG and MF, and that it is aware of targeted exploitation of servers reachable from the internet ([PaperCut, 2026-12-24](https://www.papercut.com/kb/Main/advance-notice-papercut-ng-mf-security-update-scheduled-for-tuesday-29-december-2026/)). The attack chain combines multiple vulnerabilities; their CVE ids and details are due with the fixed releases 26.0.8 and 25.0.15, scheduled for 29 December at 10:00 AEDT (23:00 UTC on 28 December) ([PaperCut, 2026-12-24](https://www.papercut.com/kb/Main/advance-notice-papercut-ng-mf-security-update-scheduled-for-tuesday-29-december-2026/)). PaperCut calls it the second significant AI-assisted attack targeting its products in a few months and says it has no knowledge of who the attackers are ([PaperCut, 2026-12-24](https://www.papercut.com/kb/Main/advance-notice-papercut-ng-mf-security-update-scheduled-for-tuesday-29-december-2026/)). CERT-FR issued an alert the same day ([CERT-FR, 2026-12-24](https://www.cert.cyber.gouv.fr/alerte/CERTFR-2026-ALE-025/)).

**Exposure:** NG and MF servers reachable from the internet, including through a reverse proxy, are the ones under targeted exploitation; servers that are not carry a lower but not zero risk from someone inside the network, which PaperCut says to treat as a priority where students, guests or unmanaged devices share it. Not using a feature does not protect a server, 26.0.7 and 25.0.14 do not include all the fixes, and PaperCut Hive, PaperCut Pocket, Mobility Print and Print Deploy are not affected ([PaperCut, 2026-12-24](https://www.papercut.com/kb/Main/advance-notice-papercut-ng-mf-security-update-scheduled-for-tuesday-29-december-2026/)). CERT-FR lists versions 24 and earlier, 25.0.x before 25.0.15 and 26.0.x before 26.0.8 of NG and MF as affected ([CERT-FR, 2026-12-24](https://www.cert.cyber.gouv.fr/alerte/CERTFR-2026-ALE-025/)).

**Detection:** PaperCut's checks span several sources: in the product, administrator or user accounts you do not recognise and scan actions, Site Servers or configuration changes your team did not make; in app logs, accounts created and later deleted or unexpected changes to administrator rights; on the server's disk, plugin files you did not install under `[install dir]/server/lib-ext/` and a `server.log` that is missing, cut short or edited; unexplained service restarts; in network logs, outbound connections from the Application Server to unfamiliar addresses; and endpoint, WAF, SIEM or IDS/IPS alerts involving it ([PaperCut, 2026-12-24](https://www.papercut.com/kb/Main/advance-notice-papercut-ng-mf-security-update-scheduled-for-tuesday-29-december-2026/)).

**Defender takeaway:** Block internet access to every NG and MF server now and keep it blocked until the fixed release is installed, since hiding the address or changing the port does not protect it; if compromise is suspected, secure current backups, wipe and rebuild the Application Server and restore a clean backup taken before the suspicious behaviour ([PaperCut, 2026-12-24](https://www.papercut.com/kb/Main/advance-notice-papercut-ng-mf-security-update-scheduled-for-tuesday-29-december-2026/)), and treat associated credentials as exposed and rotate them ([eSentire, 2026-12-24](https://www.esentire.com/security-advisories/papercut-ng-mf-zero-day-vulnerabilities-exploited-in-ai-assisted-attacks)). Version 24 and earlier gets no backport, so upgrade to 26 now and apply the fixed release when it is out ([PaperCut, 2026-12-24](https://www.papercut.com/kb/Main/advance-notice-papercut-ng-mf-security-update-scheduled-for-tuesday-29-december-2026/)).

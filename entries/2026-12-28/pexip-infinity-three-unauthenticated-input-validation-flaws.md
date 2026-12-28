---
schema: 1
kind: vulnerability
title: "Pexip Infinity: unauthenticated input validation flaws on Conferencing Nodes (CVE-2026-156884, CVE-2026-138599; CVSS 9.8)"
headline: "Pexip: three flaws could let attackers without a login run code on Conferencing Nodes; upgrade to 42.2 or 41.3"
summary: >
  Three Pexip Infinity flaws could let an unauthenticated attacker run code on video Conferencing Nodes as an unprivileged user. Only 42.2 or 41.3 closes all three; 41.2 or 42.1 leaves two open.
discovered_at: "2026-12-28T04:40:43Z"
updated_at: null
event_date: "2026-12-22"
run_id: 2026-12-28T0355Z-intel
priority: high
immediate_action: null
tags: [vulnerabilities, rce, pre-auth, zero-click, patch-available]
regions: [global]
sectors: [technology]
entities: ["product:pexip-infinity"]
techniques: [T1190]
affected_products: ["Pexip Infinity"]
cves:
  - id: CVE-2026-156884
    cvss: "9.8"
    cvss_version: "3.1"
    type: rce
    vector: zero-click
    auth: pre-auth
    status: [patch-available]
    affected: "All before 41.3, plus 42.0 and 42.1"
    fixed: "42.2 and 41.3"
  - id: CVE-2026-138599
    cvss: "9.8"
    cvss_version: "3.1"
    type: rce
    vector: zero-click
    auth: pre-auth
    status: [patch-available]
    affected: "All before 41.2, plus 42.0"
    fixed: "42.1 and 41.2"
  - id: CVE-2026-138585
    cvss: "9.0"
    cvss_version: "3.1"
    type: rce
    vector: zero-click
    auth: pre-auth
    status: [patch-available]
    affected: "All before 41.3, plus 42.0 and 42.1"
    fixed: "42.2 and 41.3"
sources:
  - url: "https://docs.pexip.com/admin/security_bulletins.htm"
    publisher: "Pexip security bulletins"
    date: null
    role: primary
  - url: "https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5503"
    publisher: "BSI CERT-Bund"
    date: "2026-12-22"
    role: corroborating
  - url: "https://docs.pexip.com/admin/network_deployments.htm"
    publisher: "Pexip network deployments"
    date: null
    role: corroborating
  - url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
    publisher: "CISA Known Exploited Vulnerabilities catalog"
    date: "2026-12-23"
    role: corroborating
closed_sources: []
evidence:
  - quote: "Improper input validation allows a remote attacker to execute code remotely as an unprivileged user on a Pexip Infinity Conferencing Node."
    publisher: "Pexip security bulletins"
    source_url: "https://docs.pexip.com/admin/security_bulletins.htm"
  - quote: "Upgrade to Pexip Infinity v42.2 or v41.3"
    publisher: "Pexip security bulletins"
    source_url: "https://docs.pexip.com/admin/security_bulletins.htm"
verification: single-source
sourcing_note: "Vendor bulletins only; CERT-Bund relays three of the December flaws. The bulletin rows report no exploitation."
confidence: high
references: []
deep_dive: false
deep_dive_category: null
org_triage: null
classification:
  reliability: A
  credibility: 2
surface_hit: false
actions:
  - "Upgrade every Pexip Infinity deployment to 42.2 or 41.3, internet-reachable Conferencing Nodes first; a node on 41.2 or 42.1 is still exposed to CVE-2026-156884 and CVE-2026-138585."
updates: []
migrated_from: null
---

Pexip's November and December 2026 bulletins include three flaws in Pexip's own input validation on Conferencing Nodes that could let an unauthenticated attacker run code. CVE-2026-138599 (CVSS 9.8) lets a remote attacker run code as an unprivileged user and is fixed in 41.2 and 42.1. CVE-2026-156884 (9.8) and CVE-2026-138585 (9.0, high attack complexity) can cause a software abort and potentially code execution, are fixed only in 42.2 and 41.3, and have no mitigation ([Pexip security bulletins](https://docs.pexip.com/admin/security_bulletins.htm)).

41.3 does not carry every fix: the legacy Webapp2 flaw CVE-2026-145753 and some denial-of-service flaws are listed as fixed only in 42.x. Of the three, only CVE-2026-138599 has mitigation options, offered through Pexip support, if an upgrade must wait ([Pexip security bulletins](https://docs.pexip.com/admin/security_bulletins.htm)). No bulletin row reports exploitation ([Pexip security bulletins](https://docs.pexip.com/admin/security_bulletins.htm)), and none of the three was in CISA's catalogue of exploited flaws (release 2026.12.23) ([CISA KEV catalogue, 2026-12-23](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json)). On 2026-12-22 CERT-Bund warned of denial of service and possible code execution from several of the December flaws ([BSI CERT-Bund, 2026-12-22](https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5503)).

**Exposure:** releases before 41.3, plus 42.0 and 42.1 (CVE-2026-138599 alone: before 41.2, plus 42.0) ([Pexip security bulletins](https://docs.pexip.com/admin/security_bulletins.htm)). Pexip's public-DMZ design gives Transcoding Conferencing Nodes publicly-reachable addresses that external SIP and H.323 endpoints connect to directly, and for privately addressed Transcoding Nodes Pexip recommends publicly-routable Proxying Edge Nodes, which are Conferencing Nodes too ([Pexip network deployments](https://docs.pexip.com/admin/network_deployments.htm)).

**Detection:** CVE-2026-156884 and CVE-2026-138585 can cause a software abort, so review Conferencing Node logs and monitoring for unexplained aborts or restarts; an abort alone does not prove exploitation.

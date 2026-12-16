---
schema: 1
kind: vulnerability
title: "Trellix HX Console 10.0.5 and earlier: three unauthenticated flaws, among them SSRF command execution (CVE-2026-13403, CVSS 4.0 10.0)"
headline: "Trellix HX Console: three unauthenticated flaws, NCSC-NL says exploited; hotfix for 10.0.5"
summary: >
  NCSC-NL's advisory of 2026-12-15 says Trellix fixed multiple flaws in HX Console 10.0.5 with a hotfix and that, according to reliable sources, they were exploited; Trellix's CNA records list 10.0.5 and all prior versions as affected and describe three unauthenticated flaws: an SSRF that executes commands (CVSS 4.0 10.0), an authorization bypass that uploads files to the security content update directory (9.2) and a host-header authentication bypass (9.2). CISA's SSVC assessment on the records reads exploitation none as of 2026-12-15.
discovered_at: "2026-12-16T04:36:30Z"
updated_at: null
event_date: "2026-12-14"
run_id: 2026-12-16T0355Z-intel
priority: high
immediate_action: null
tags: [vulnerabilities, rce, pre-auth, auth-bypass, actively-exploited, patch-available]
regions: [global]
sectors: [technology]
entities: ["product:trellix-hx-console"]
techniques: [T1190]
affected_products: ["Trellix HX Console"]
cves:
  - id: CVE-2026-13403
    cvss: "10.0"
    epss: null
    type: rce
    vector: zero-click
    auth: pre-auth
    status: [exploited, patch-available]
    affected: "10.0.5 and all prior versions"
    fixed: "hotfix for 10.0.5 (no build number in the cited advisory)"
  - id: CVE-2026-107105
    cvss: "9.2"
    epss: null
    type: auth-bypass
    vector: zero-click
    auth: pre-auth
    status: [exploited, patch-available]
    affected: "10.0.5 and all prior versions"
    fixed: "hotfix for 10.0.5 (no build number in the cited advisory)"
  - id: CVE-2026-107101
    cvss: "9.2"
    epss: null
    type: auth-bypass
    vector: zero-click
    auth: pre-auth
    status: [exploited, patch-available]
    affected: "10.0.5 and all prior versions"
    fixed: "hotfix for 10.0.5 (no build number in the cited advisory)"
sources:
  - url: "https://advisories.ncsc.nl/advisory?id=NCSC-2026-0568"
    publisher: "NCSC-NL (NCSC-2026-0568)"
    date: "2026-12-15"
    role: primary
  - url: "https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-155649"
    publisher: "ENISA EUVD (CNA record by Trellix, CVE-2026-13403)"
    date: "2026-12-14"
    role: corroborating
  - url: "https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-155651"
    publisher: "ENISA EUVD (CNA record by Trellix, CVE-2026-107105)"
    date: "2026-12-14"
    role: corroborating
  - url: "https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-155652"
    publisher: "ENISA EUVD (CNA record by Trellix, CVE-2026-107101)"
    date: "2026-12-14"
    role: corroborating
  - url: "https://raw.githubusercontent.com/cisagov/vulnrichment/develop/2026/13xxx/CVE-2026-13403.json"
    publisher: "CISA ADP (vulnrichment record, CVE-2026-13403)"
    date: "2026-12-15"
    role: corroborating
  - url: "https://raw.githubusercontent.com/cisagov/vulnrichment/develop/2026/107xxx/CVE-2026-107105.json"
    publisher: "CISA ADP (vulnrichment record, CVE-2026-107105)"
    date: "2026-12-15"
    role: corroborating
  - url: "https://raw.githubusercontent.com/cisagov/vulnrichment/develop/2026/107xxx/CVE-2026-107101.json"
    publisher: "CISA ADP (vulnrichment record, CVE-2026-107101)"
    date: "2026-12-15"
    role: corroborating
closed_sources: []
evidence:
  - quote: "NCSC-NL: it is known from reliable sources that these vulnerabilities were exploited. (translated from Dutch)"
    original: "Uit betrouwbare bronnen is bekend dat deze kwetsbaarheden misbruikt waren."
    publisher: "NCSC-NL"
    source_url: "https://advisories.ncsc.nl/advisory?id=NCSC-2026-0568"
verification: single-source-national-cert
sourcing_note: >
  The exploitation claim is NCSC-NL's alone, from unnamed reliable sources, and the CISA-ADP SSVC assessment on the CVE records reads exploitation none as of 2026-12-15; Trellix's own support article is behind a sign-in.
confidence: medium
references: []
deep_dive: false
deep_dive_category: null
org_triage: null
classification:
  reliability: A
  credibility: 3
watchlist_hit: false
actions:
  - "Apply Trellix's hotfix for HX Console 10.0.5 now and confirm the console's management interface is reachable only from a separate management network; review the console's security content update directory for files that no vendor update wrote."
updates: []
migrated_from: null
---

NCSC-NL's advisory NCSC-2026-0568 of 2026-12-15 reports that Trellix fixed multiple flaws in HX Console 10.0.5 and released a hotfix for that version; it says the flaws can be exploited without authentication and that, according to reliable sources, they were exploited (translated from Dutch) ([NCSC-NL, 2026-12-15](https://advisories.ncsc.nl/advisory?id=NCSC-2026-0568)). Trellix, as CNA, lists 10.0.5 and all prior versions as affected. CVE-2026-13403 is an unauthenticated server-side request forgery in an exposed PDF generation endpoint that executes arbitrary commands through a crafted query parameter (CVSS 4.0 10.0) ([ENISA EUVD, 2026-12-14](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-155649)). CVE-2026-107105 lets an unauthenticated remote attacker bypass authorization controls and upload arbitrary files to the security content update directory (9.2) ([ENISA EUVD, 2026-12-14](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-155651)). CVE-2026-107101 is an authentication bypass through host header injection that exposes protected information (9.2) ([ENISA EUVD, 2026-12-14](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-155652)). NCSC-NL names no actor, victim, date or technique ([NCSC-NL, 2026-12-15](https://advisories.ncsc.nl/advisory?id=NCSC-2026-0568)); the exploitation statement is single-source, and CISA's ADP assessment on the CVE records reads exploitation none as of 2026-12-15 ([CISA ADP, 2026-12-15](https://raw.githubusercontent.com/cisagov/vulnrichment/develop/2026/13xxx/CVE-2026-13403.json); [CISA ADP, 2026-12-15](https://raw.githubusercontent.com/cisagov/vulnrichment/develop/2026/107xxx/CVE-2026-107105.json); [CISA ADP, 2026-12-15](https://raw.githubusercontent.com/cisagov/vulnrichment/develop/2026/107xxx/CVE-2026-107101.json)).

**Exposure:** Trellix HX Console 10.0.5 and all prior versions. NCSC-NL says internet reachability depends on network architecture and firewall rules, and that isolating the management interface and its endpoints on a separate management network limits external exposure ([NCSC-NL, 2026-12-15](https://advisories.ncsc.nl/advisory?id=NCSC-2026-0568)).

**Detection:** web access logs on the console for requests to the PDF generation endpoint with unusual query parameters and for Host header values that do not match the console's own names; file creation in the security content update directory outside the vendor's update process; child processes or outbound connections from the console's web service. A hotfix does not remove files already written, so review that directory after patching.

**Defender takeaway:** apply the hotfix now and shut the console off from networks that untrusted hosts reach; the advisory gives no fixed build number, so confirm the hotfix against Trellix's support article 000015975 ([NCSC-NL, 2026-12-15](https://advisories.ncsc.nl/advisory?id=NCSC-2026-0568)).

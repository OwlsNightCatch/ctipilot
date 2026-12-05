---
schema: 1
kind: vulnerability
title: "HPE Networking Central On-Premises 2.5.8.12 and below: 21 CVEs fixed in 2.5.8.13, twelve scored CVSS 3.1 9.0 to 10.0, among them hard-coded credentials that give an unauthenticated SSH login with full administrative control (CVE-2026-137285, 10.0); HPE knows of no public exploit code"
headline: "HPE Central On-Premises: hard-coded SSH login (10.0) among 12 flaws at 9.0 or above; update to 2.5.8.13"
summary: >
  HPE's bulletin HPESBNW05189 of 2026-12-01 fixes 21 flaws in HPE Networking Central On-Premises versions 2.5.8.12 and below, twelve scored CVSS 3.1
  9.0 to 10.0, among them hard-coded credentials that let an unauthenticated attacker with network access log in over SSH with full
  administrative control (CVE-2026-137285, 10.0). The fix is 2.5.8.13, HPE knows of no public discussion or exploit code, and its separate
  nginx bulletin still lists version 2.5.8.13 as affected with the resolution to be determined.
discovered_at: "2026-12-02T04:46:00Z"
updated_at: null
event_date: "2026-12-01"
run_id: 2026-12-02T0355Z-intel
priority: notable
immediate_action: null
tags: [vulnerabilities, pre-auth, auth-bypass, patch-available]
regions: [global]
sectors: [technology]
entities: ["product:hpe-networking-central-on-premises"]
techniques: [T1190, T1021.004, T1059]
affected_products: ["HPE Networking Central On-Premises"]
cves:
  - id: CVE-2026-137285
    cvss: "10.0"
    epss: null
    type: auth-bypass
    vector: zero-click
    auth: pre-auth
    status: [patch-available]
    affected: "HPE Networking Central On-Premises versions 2.5.8.12 and below"
    fixed: "version 2.5.8.13 and above"
  - id: CVE-2026-137286
    cvss: "10.0"
    epss: null
    type: auth-bypass
    vector: zero-click
    auth: pre-auth
    status: [patch-available]
    affected: "HPE Networking Central On-Premises versions 2.5.8.12 and below"
    fixed: "version 2.5.8.13 and above"
  - id: CVE-2026-137287
    cvss: "9.9"
    epss: null
    type: priv-esc
    vector: zero-click
    auth: post-auth
    status: [patch-available]
    affected: "HPE Networking Central On-Premises versions 2.5.8.12 and below"
    fixed: "version 2.5.8.13 and above"
  - id: CVE-2026-137288
    cvss: "9.9"
    epss: null
    type: rce
    vector: zero-click
    auth: post-auth
    status: [patch-available]
    affected: "HPE Networking Central On-Premises versions 2.5.8.12 and below"
    fixed: "version 2.5.8.13 and above"
  - id: CVE-2026-137289
    cvss: "9.8"
    epss: null
    type: deserialization
    vector: zero-click
    auth: pre-auth
    status: [patch-available]
    affected: "HPE Networking Central On-Premises versions 2.5.8.12 and below"
    fixed: "version 2.5.8.13 and above"
  - id: CVE-2026-137290
    cvss: "9.6"
    epss: null
    type: ssrf
    vector: zero-click
    auth: post-auth
    status: [patch-available]
    affected: "HPE Networking Central On-Premises versions 2.5.8.12 and below"
    fixed: "version 2.5.8.13 and above"
  - id: CVE-2026-137291
    cvss: "9.3"
    epss: null
    type: auth-bypass
    vector: zero-click
    auth: pre-auth
    status: [patch-available]
    affected: "HPE Networking Central On-Premises versions 2.5.8.12 and below"
    fixed: "version 2.5.8.13 and above"
  - id: CVE-2026-137292
    cvss: "9.3"
    epss: null
    type: logic-flaw
    vector: user-interaction
    auth: pre-auth
    status: [patch-available]
    affected: "HPE Networking Central On-Premises versions 2.5.8.12 and below"
    fixed: "version 2.5.8.13 and above"
  - id: CVE-2026-137293
    cvss: "9.3"
    epss: null
    type: auth-bypass
    vector: zero-click
    auth: pre-auth
    status: [patch-available]
    affected: "HPE Networking Central On-Premises versions 2.5.8.12 and below"
    fixed: "version 2.5.8.13 and above"
  - id: CVE-2026-137294
    cvss: "9.1"
    epss: null
    type: auth-bypass
    vector: zero-click
    auth: pre-auth
    status: [patch-available]
    affected: "HPE Networking Central On-Premises versions 2.5.8.12 and below"
    fixed: "version 2.5.8.13 and above"
  - id: CVE-2026-137295
    cvss: "9.1"
    epss: null
    type: auth-bypass
    vector: zero-click
    auth: pre-auth
    status: [patch-available]
    affected: "HPE Networking Central On-Premises versions 2.5.8.12 and below"
    fixed: "version 2.5.8.13 and above"
  - id: CVE-2026-137296
    cvss: "9.0"
    epss: null
    type: auth-bypass
    vector: zero-click
    auth: pre-auth
    status: [patch-available]
    affected: "HPE Networking Central On-Premises versions 2.5.8.12 and below"
    fixed: "version 2.5.8.13 and above"
  - id: CVE-2026-137297
    cvss: "8.3"
    epss: null
    type: rce
    vector: zero-click
    auth: post-auth
    status: [patch-available]
    affected: "HPE Networking Central On-Premises versions 2.5.8.12 and below"
    fixed: "version 2.5.8.13 and above"
  - id: CVE-2026-137298
    cvss: "7.7"
    epss: null
    type: info-disclosure
    vector: zero-click
    auth: post-auth
    status: [patch-available]
    affected: "HPE Networking Central On-Premises versions 2.5.8.12 and below"
    fixed: "version 2.5.8.13 and above"
  - id: CVE-2026-137299
    cvss: "7.5"
    epss: null
    type: info-disclosure
    vector: zero-click
    auth: pre-auth
    status: [patch-available]
    affected: "HPE Networking Central On-Premises versions 2.5.8.12 and below"
    fixed: "version 2.5.8.13 and above"
  - id: CVE-2026-137300
    cvss: "7.3"
    epss: null
    type: auth-bypass
    vector: zero-click
    auth: pre-auth
    status: [patch-available]
    affected: "HPE Networking Central On-Premises versions 2.5.8.12 and below"
    fixed: "version 2.5.8.13 and above"
  - id: CVE-2026-137301
    cvss: "7.3"
    epss: null
    type: xss
    vector: user-interaction
    auth: post-auth
    status: [patch-available]
    affected: "HPE Networking Central On-Premises versions 2.5.8.12 and below"
    fixed: "version 2.5.8.13 and above"
  - id: CVE-2026-137302
    cvss: "7.1"
    epss: null
    type: logic-flaw
    vector: user-interaction
    auth: pre-auth
    status: [patch-available]
    affected: "HPE Networking Central On-Premises versions 2.5.8.12 and below"
    fixed: "version 2.5.8.13 and above"
  - id: CVE-2026-137303
    cvss: "7.1"
    epss: null
    type: path-traversal
    vector: zero-click
    auth: post-auth
    status: [patch-available]
    affected: "HPE Networking Central On-Premises versions 2.5.8.12 and below"
    fixed: "version 2.5.8.13 and above"
  - id: CVE-2026-137304
    cvss: "7.1"
    epss: null
    type: logic-flaw
    vector: user-interaction
    auth: pre-auth
    status: [patch-available]
    affected: "HPE Networking Central On-Premises versions 2.5.8.12 and below"
    fixed: "version 2.5.8.13 and above"
  - id: CVE-2026-95799
    cvss: "6.1"
    epss: null
    type: path-traversal
    vector: zero-click
    auth: pre-auth
    status: [patch-available]
    affected: "HPE Networking Central On-Premises versions 2.5.8.12 and below"
    fixed: "version 2.5.8.13 and above"
sources:
  - url: "https://csaf.arubanetworking.hpe.com/2026/hpe_networking_-_hpesbnw05189.txt"
    publisher: "HPE Networking Product Security Advisory HPESBNW05189"
    date: "2026-12-01"
    role: primary
  - url: "https://csaf.arubanetworking.hpe.com/2026/hpe_networking_-_hpesbnw05199.txt"
    publisher: "HPE Networking Product Security Advisory HPESBNW05199"
    date: "2026-12-01"
    role: corroborating
  - url: "https://csaf.arubanetworking.hpe.com/2026/hpe_networking_-_hpesbnw05193.txt"
    publisher: "HPE Networking Product Security Advisory HPESBNW05193"
    date: "2026-11-25"
    role: corroborating
closed_sources: []
evidence:
  - quote: "could allow an unauthenticated attacker with network access"
    publisher: "HPE Networking Product Security Advisory HPESBNW05189"
    source_url: "https://csaf.arubanetworking.hpe.com/2026/hpe_networking_-_hpesbnw05189.txt"
  - quote: "HPE Networking is not aware of any public discussion"
    publisher: "HPE Networking Product Security Advisory HPESBNW05189"
    source_url: "https://csaf.arubanetworking.hpe.com/2026/hpe_networking_-_hpesbnw05189.txt"
verification: single-source
sourcing_note: >
  HPE's own advisory for its own product is the only source; it names no CNA, scores each flaw only in CVSS 3.1 and credits HPE's internal
  security research for all 21. Its severity labels do not always follow the scores (CVE-2026-137288 at 9.9 and CVE-2026-137293 at 9.3 are
  labelled High). The bulletin titles CVE-2026-137297 unauthenticated, describes a low-privilege authenticated attacker and scores it
  adjacent-network; the CVE record follows the description.
confidence: medium
references:
  - 2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws
  - 2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce
deep_dive: false
deep_dive_category: null
org_triage: null
classification:
  reliability: A
  credibility: 2
watchlist_hit: false
actions:
  - "Update every HPE Networking Central On-Premises at 2.5.8.12 or below to 2.5.8.13 or later and confine its CLI and web management interfaces to a dedicated layer 2 segment or a layer 3 firewall policy, which is HPE's workaround in both bulletins and the only lever for the nginx HTTP/2 flaws that HPESBNW05199 still lists version 2.5.8.13 with."
updates: []
migrated_from: null
---

HPE Networking's bulletin HPESBNW05189 (severity Critical, final, 2026-12-01) fixes 21 vulnerabilities in Central On-Premises (COP) versions 2.5.8.12 and below, all found by HPE's own security research, in COP version 2.5.8.13 and above ([HPE Networking, 2026-12-01](https://csaf.arubanetworking.hpe.com/2026/hpe_networking_-_hpesbnw05189.txt)). Twelve score CVSS 3.1 9.0 to 10.0, and ten of the 21 are reachable over the network with no privileges and no user interaction ([HPE Networking, 2026-12-01](https://csaf.arubanetworking.hpe.com/2026/hpe_networking_-_hpesbnw05189.txt)). Two of the 10.0 scores are hard-coded credentials: CVE-2026-137285 lets an unauthenticated attacker with network access log in to the appliance over SSH and gain full administrative control, and CVE-2026-137286 lets an unauthenticated remote attacker obtain or modify sensitive information; a third hard-coded-credential flaw, CVE-2026-137294 (9.1), gives unauthorized access to the system ([HPE Networking, 2026-12-01](https://csaf.arubanetworking.hpe.com/2026/hpe_networking_-_hpesbnw05189.txt)). The bulletin does not say which credentials or account are involved or whether the SSH service listens by default.

CVE-2026-137289 (9.8) is an insecure deserialization in an API endpoint that lets an unauthenticated attacker circumvent authentication and reach sensitive information on the system and adjacent hosts ([HPE Networking, 2026-12-01](https://csaf.arubanetworking.hpe.com/2026/hpe_networking_-_hpesbnw05189.txt)). API authentication bypasses (CVE-2026-137291 and CVE-2026-137293 at 9.3, CVE-2026-137296 at 9.0 with high attack complexity) give read-write access to sensitive system information, the ability to send e-mail as the appliance and unauthorized access, and broken authentication (CVE-2026-137295, 9.1) lets an attacker modify the configuration of managed devices ([HPE Networking, 2026-12-01](https://csaf.arubanetworking.hpe.com/2026/hpe_networking_-_hpesbnw05189.txt)). Seven more flaws are described as needing a low-privilege login, among them an API privilege escalation to administrative access (CVE-2026-137287, 9.9) ([HPE Networking, 2026-12-01](https://csaf.arubanetworking.hpe.com/2026/hpe_networking_-_hpesbnw05189.txt)).

HPE is not aware of public discussion or exploit code as of 2026-12-01 and urges customers to patch ([HPE Networking, 2026-12-01](https://csaf.arubanetworking.hpe.com/2026/hpe_networking_-_hpesbnw05189.txt)). Its bulletin HPESBNW05199 of the same day (status Investigating) lists COP versions 2.5.8.13 and below and 3.0.4.4 and below as affected by two nginx HTTP/2 flaws, CVE-2026-123007 and CVE-2026-123633 (CVSS 3.1 8.1), with the resolution still to be determined, so the build that fixes this bulletin is still listed there ([HPE Networking, 2026-12-01](https://csaf.arubanetworking.hpe.com/2026/hpe_networking_-_hpesbnw05199.txt)). Its Java4Shell bulletin HPESBNW05193 of 2026-11-25 lists COP 2.5.8.13 with the fix date still to be determined, and neither bulletin says whether 2.5.8.13 carries that fix ([HPE Networking, 2026-11-25](https://csaf.arubanetworking.hpe.com/2026/hpe_networking_-_hpesbnw05193.txt)).

**Exposure:** a Central On-Premises at version 2.5.8.12 or below whose SSH, CLI, web or API interfaces hosts other than administrator workstations can reach; HPE states that other HPE Networking products and versions it does not list are not affected, and that end-of-support versions were not assessed and should be considered potentially impacted ([HPE Networking, 2026-12-01](https://csaf.arubanetworking.hpe.com/2026/hpe_networking_-_hpesbnw05189.txt)).

**Detection:** HPE gives no indicators or log names. From the mechanisms: SSH logins to the appliance from hosts other than administrator workstations, unauthenticated requests to its API endpoints in web access logs, and configuration changes on the devices it manages that match no change record. HPE reports no exploitation, so a review of an appliance that was reachable before the update is a check, not an indication of compromise.

**Defender takeaway:** update to 2.5.8.13 or later from the HPE Networking Support Portal and confine the CLI and web management interfaces to a dedicated layer 2 segment or a firewall policy at layer 3 and above, which is HPE's workaround in both bulletins ([HPE Networking, 2026-12-01](https://csaf.arubanetworking.hpe.com/2026/hpe_networking_-_hpesbnw05189.txt); [HPE Networking, 2026-12-01](https://csaf.arubanetworking.hpe.com/2026/hpe_networking_-_hpesbnw05199.txt)); that restriction is the only lever for the nginx flaws until HPE names a fix.

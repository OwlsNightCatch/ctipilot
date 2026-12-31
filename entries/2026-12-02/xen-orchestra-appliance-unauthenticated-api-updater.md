---
schema: 1
kind: vulnerability
title: "Xen Orchestra Appliance: unauthenticated /api/updater WebSocket gives root RCE (VSA-2026-071), plus LDAP null-password sign-in (VSA-2026-074)"
headline: "Xen Orchestra: unauthenticated updater route gives root RCE; LDAP sign-in bypass has a public PoC; update"
summary: >
  Vates advisories VSA-2026-071 (Critical), -072 and -074 of 2026-11-30 say the Xen Orchestra Appliance updater WebSocket at /api/updater accepts callers without credentials and can be pointed at an attacker-chosen update source to install an npm package as root, and that session.signIn accepts a null password that becomes an LDAP unauthenticated bind, for which the project's GitHub advisory carries a proof-of-concept script. Vates names appliance 6.11.0 and Xen Orchestra 6.10.2 as the fixed releases; no source states exploitation, but the same product's earlier authentication bypass (VSA-2026-062) was exploited.
discovered_at: "2026-12-02T15:35:30Z"
updated_at: null
event_date: "2026-11-30"
run_id: 2026-12-02T1507Z-intel
priority: notable
immediate_action: null
tags: [vulnerabilities, rce, pre-auth, auth-bypass, poc-public, patch-available]
regions: [global]
sectors: []
entities: ["product:xen-orchestra-appliance"]
techniques: [T1190, T1078]
affected_products: ["Xen Orchestra", "Xen Orchestra Appliance"]
cves:
  - id: CVE-2026-91974
    cvss: "9.3"
    cvss_version: "4.0"
    type: rce
    vector: zero-click
    auth: pre-auth
    status: [patch-available]
    affected: "Xen Orchestra Appliance before 6.10.2 (xoa-updater before 0.53.0)"
    fixed: "appliance 6.11.0; Xen Orchestra 6.10.2; xoa-updater 0.53.0"
  - id: CVE-2026-91976
    cvss: "9.2"
    cvss_version: "4.0"
    type: auth-bypass
    vector: zero-click
    auth: pre-auth
    status: [poc-public, patch-available]
    affected: "Xen Orchestra and the appliance before 6.10.2 (xo-server-auth-ldap up to 0.10.12), with a directory that accepts unauthenticated binds"
    fixed: "Xen Orchestra 6.10.2; xo-server-auth-ldap 0.10.14"
  - id: CVE-2026-91975
    cvss: "8.7"
    cvss_version: "4.0"
    type: info-disclosure
    vector: zero-click
    auth: post-auth
    status: [poc-public, patch-available]
    affected: "xoa-updater before 0.53.0, where the xoa SSH password was set through XenStore"
    fixed: "xoa-updater 0.53.0"
sources:
  - url: "https://docs.vates.tech/security-advisories/advisories/2026/vates-sa-2026-071"
    publisher: "Vates (security advisory VSA-2026-071)"
    date: "2026-11-30"
    role: primary
  - url: "https://docs.vates.tech/security-advisories/advisories/2026/vates-sa-2026-072"
    publisher: "Vates (security advisory VSA-2026-072)"
    date: "2026-11-30"
    role: primary
  - url: "https://docs.vates.tech/security-advisories/advisories/2026/vates-sa-2026-074"
    publisher: "Vates (security advisory VSA-2026-074)"
    date: "2026-11-30"
    role: primary
  - url: "https://github.com/vatesfr/xen-orchestra/security/advisories/GHSA-639q-f4mp-w69f"
    publisher: "Xen Orchestra (GitHub security advisory GHSA-639q-f4mp-w69f)"
    date: "2026-12-01"
    role: corroborating
  - url: "https://docs.vates.tech/security-advisories/advisories/2026/vates-sa-2026-062/"
    publisher: "Vates (security advisory VSA-2026-062)"
    date: "2026-11-10"
    role: corroborating
  - url: "https://github.com/vatesfr/xen-orchestra/security/advisories/GHSA-2rm4-7pjj-q4gq"
    publisher: "Xen Orchestra (GitHub security advisory GHSA-2rm4-7pjj-q4gq)"
    date: "2026-11-30"
    role: corroborating
  - url: "https://security-hub.ncsc.admin.ch/#/posts/13401"
    publisher: "NCSC Switzerland (Cyber Security Hub)"
    date: "2026-12-21"
    role: corroborating
closed_sources: []
evidence: []
verification: single-source
sourcing_note: >
  Vates' own pages and GitHub advisories are one source. The CVE ids and scores come from NCSC Switzerland's post, which rests on them.
confidence: high
references: ["2026-11-11/vates-xen-orchestra-vsa-2026-062-auth-bypass-exploited"]
deep_dive: false
deep_dive_category: null
org_triage: null
classification:
  reliability: A
  credibility: 2
watchlist_hit: false
actions:
  - "Update every Xen Orchestra Appliance to 6.11.0 and Xen Orchestra to 6.10.2, the releases Vates names as fixed, and until then allow only trusted networks to reach /api/updater."
updates:
  - at: "2026-12-31T07:44:21Z"
    run_id: 2026-12-27T1406Z-audit
    type: improvement
    summary: >
      The flaws now have CVE ids: CVE-2026-91974 (updater), CVE-2026-91976 (LDAP sign-in) and
      CVE-2026-91975 (SSH password). An SSH password set through XenStore stands in clear text there and
      in its access log, so change it.
    fields: [body, cves, sources, sourcing_note]
migrated_from: null
---

Vates published advisory VSA-2026-071 on 2026-11-30, rated Critical, for the Xen Orchestra Appliance (XOA): xo-server proxies WebSocket upgrades for /api/updater to the xoa-updater service without checking the user's session, and the HTTP authentication middleware does not run for them, so the endpoint accepts callers without Xen Orchestra credentials ([Vates VSA-2026-071, 2026-11-30](https://docs.vates.tech/security-advisories/advisories/2026/vates-sa-2026-071)). The update method lets the caller choose the update source, and the updater installs the npm package it fetches from there with npm i -g --unsafe-perm ([Vates VSA-2026-071, 2026-11-30](https://docs.vates.tech/security-advisories/advisories/2026/vates-sa-2026-071)). Per Vates, an adversary who can reach the /api/updater WebSocket and controls an HTTP server reachable by the appliance can obtain remote code execution as root ([Vates VSA-2026-071, 2026-11-30](https://docs.vates.tech/security-advisories/advisories/2026/vates-sa-2026-071)).

VSA-2026-072 (Moderate) adds that the updater trusts a client-supplied X-Forwarded-For header to decide whether a caller is local, so X-Forwarded-For: 127.0.0.1 unlocks private updater methods without authentication ([Vates VSA-2026-072, 2026-11-30](https://docs.vates.tech/security-advisories/advisories/2026/vates-sa-2026-072)). VSA-2026-074 (Important) covers session.signIn, whose null password the LDAP library turns into an empty one, making the bind an LDAP unauthenticated simple bind ([Vates VSA-2026-074, 2026-11-30](https://docs.vates.tech/security-advisories/advisories/2026/vates-sa-2026-074)). Vates says Active Directory accepts such a bind unless DenyUnauthenticatedBind is set, and that the web sign-in form is not affected ([Vates VSA-2026-074, 2026-11-30](https://docs.vates.tech/security-advisories/advisories/2026/vates-sa-2026-074)). The project's own GitHub advisory for this flaw, rated High, includes a proof-of-concept script and a lab run against OpenLDAP set to accept unauthenticated binds in which a null-password sign-in as a directory user returns an admin session ([Xen Orchestra GitHub advisory, 2026-12-01](https://github.com/vatesfr/xen-orchestra/security/advisories/GHSA-639q-f4mp-w69f)).

VSA-2026-071 lists the appliance before 6.10.2 as affected and names appliance 6.11.0 and Xen Orchestra 6.10.2 as the releases that include the fix, with xoa-updater 0.53.0 as the fixing package ([Vates VSA-2026-071, 2026-11-30](https://docs.vates.tech/security-advisories/advisories/2026/vates-sa-2026-071)). VSA-2026-074 lists Xen Orchestra and the appliance before 6.10.2 and names xo-server-auth-ldap 0.10.14 as the fixing package ([Vates VSA-2026-074, 2026-11-30](https://docs.vates.tech/security-advisories/advisories/2026/vates-sa-2026-074)). None of the three advisories states exploitation ([Vates VSA-2026-071, 2026-11-30](https://docs.vates.tech/security-advisories/advisories/2026/vates-sa-2026-071); [VSA-2026-072](https://docs.vates.tech/security-advisories/advisories/2026/vates-sa-2026-072); [VSA-2026-074](https://docs.vates.tech/security-advisories/advisories/2026/vates-sa-2026-074)).

**Exposure:** an appliance before 6.10.2 whose interface a hostile host can reach; Vates' mitigation is to keep it off untrusted networks and let only trusted ones reach /api/updater ([Vates VSA-2026-071, 2026-11-30](https://docs.vates.tech/security-advisories/advisories/2026/vates-sa-2026-071)). The LDAP flaw needs network access to xo-server, a known login name and a directory that accepts unauthenticated binds ([Vates VSA-2026-074, 2026-11-30](https://docs.vates.tech/security-advisories/advisories/2026/vates-sa-2026-074)).

**Detection:** web or reverse-proxy access logs for WebSocket upgrades to /api/updater from anything but an administrator path, and, on the appliance, an npm global install by xoa-updater outside an update window and outbound HTTP to a host that is not its usual update source ([Vates VSA-2026-071, 2026-11-30](https://docs.vates.tech/security-advisories/advisories/2026/vates-sa-2026-071)). Requests carrying X-Forwarded-For: 127.0.0.1 on that path are the second signal ([Vates VSA-2026-072, 2026-11-30](https://docs.vates.tech/security-advisories/advisories/2026/vates-sa-2026-072)). At the directory, LDAP simple binds that carry a DN and an empty password, matched against Xen Orchestra sign-ins ([Vates VSA-2026-074, 2026-11-30](https://docs.vates.tech/security-advisories/advisories/2026/vates-sa-2026-074)). After patching, review the packages installed globally on the appliance, since the attack installs one as root.

**Triage:** a routine appliance update also runs xoa-updater and an npm global install; the discriminator is the update source, an update from the expected host versus a request naming another ([Vates VSA-2026-071, 2026-11-30](https://docs.vates.tech/security-advisories/advisories/2026/vates-sa-2026-071)).

**Defender takeaway:** update to the fixed releases now: Vates says the updater flaw can lead to full compromise of its stack ([Vates VSA-2026-071, 2026-11-30](https://docs.vates.tech/security-advisories/advisories/2026/vates-sa-2026-071)), and the same product's earlier authentication bypass was exploited ([Vates VSA-2026-062, 2026-11-10](https://docs.vates.tech/security-advisories/advisories/2026/vates-sa-2026-062/)). Until then limit /api/updater to trusted networks ([Vates VSA-2026-071, 2026-11-30](https://docs.vates.tech/security-advisories/advisories/2026/vates-sa-2026-071)), and where sign-in uses Active Directory or OpenLDAP, switch off unauthenticated binds on the directory ([Vates VSA-2026-074, 2026-11-30](https://docs.vates.tech/security-advisories/advisories/2026/vates-sa-2026-074)).

## Improvement — 2026-12-31T07:44:21Z

The flaws now have CVE ids: CVE-2026-91974 (updater), CVE-2026-91976 (LDAP sign-in) and CVE-2026-91975 (SSH password). NCSC Switzerland's post on the three lists a proof of concept ([NCSC Switzerland, 2026-12-21](https://security-hub.ncsc.admin.ch/#/posts/13401)).

A password set for the `xoa` SSH account through XenStore stands there in clear text. Anyone who can read the XCP-ng host's XenStore access log, or a central copy of it, can take over the appliance, and so can an unprivileged Xen Orchestra user on appliances before 6.10.0 ([Xen Orchestra, 2026-11-30](https://github.com/vatesfr/xen-orchestra/security/advisories/GHSA-2rm4-7pjj-q4gq)). Change that password, because an update does not clear old logs.

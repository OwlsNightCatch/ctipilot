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
cves: []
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
closed_sources: []
evidence: []
verification: single-source
sourcing_note: >
  Vates is the first-hand publisher for its own product, and the project's own GitHub advisory for the LDAP flaw, published on the vendor's own repository, covers the same finding, so the sourcing is one assessor. The three Vates pages carry no CVE id and show CVSS 4.0 as "Not available yet", and the GitHub advisory shows "No known CVE". None of the three Vates advisories or the GitHub advisory states exploitation, and the GitHub advisory includes a proof-of-concept script.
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
updates: []
migrated_from: null
---

Vates published advisory VSA-2026-071 on 2026-11-30, rated Critical, for the Xen Orchestra Appliance (XOA): xo-server proxies WebSocket upgrades for /api/updater to the xoa-updater service without checking the user's session, and the HTTP authentication middleware does not run for them, so the endpoint accepts callers without Xen Orchestra credentials ([Vates VSA-2026-071, 2026-11-30](https://docs.vates.tech/security-advisories/advisories/2026/vates-sa-2026-071)). The update method lets the caller choose the update source, and the updater installs the npm package it fetches from there with npm i -g --unsafe-perm ([Vates VSA-2026-071, 2026-11-30](https://docs.vates.tech/security-advisories/advisories/2026/vates-sa-2026-071)). Per Vates, an adversary who can reach the /api/updater WebSocket and controls an HTTP server reachable by the appliance can obtain remote code execution as root ([Vates VSA-2026-071, 2026-11-30](https://docs.vates.tech/security-advisories/advisories/2026/vates-sa-2026-071)).

VSA-2026-072 (Moderate) adds that the updater trusts a client-supplied X-Forwarded-For header to decide whether a caller is local, so X-Forwarded-For: 127.0.0.1 unlocks private updater methods without authentication ([Vates VSA-2026-072, 2026-11-30](https://docs.vates.tech/security-advisories/advisories/2026/vates-sa-2026-072)). VSA-2026-074 (Important) covers session.signIn, whose null password the LDAP library turns into an empty one, making the bind an LDAP unauthenticated simple bind ([Vates VSA-2026-074, 2026-11-30](https://docs.vates.tech/security-advisories/advisories/2026/vates-sa-2026-074)). Vates says Active Directory accepts such a bind unless DenyUnauthenticatedBind is set, and that the web sign-in form is not affected ([Vates VSA-2026-074, 2026-11-30](https://docs.vates.tech/security-advisories/advisories/2026/vates-sa-2026-074)). The project's own GitHub advisory for this flaw, rated High with no CVE, includes a proof-of-concept script and a lab run against OpenLDAP set to accept unauthenticated binds in which a null-password sign-in as a directory user returns an admin session ([Xen Orchestra GitHub advisory, 2026-12-01](https://github.com/vatesfr/xen-orchestra/security/advisories/GHSA-639q-f4mp-w69f)).

VSA-2026-071 lists the appliance before 6.10.2 as affected and names appliance 6.11.0 and Xen Orchestra 6.10.2 as the releases that include the fix, with xoa-updater 0.53.0 as the fixing package ([Vates VSA-2026-071, 2026-11-30](https://docs.vates.tech/security-advisories/advisories/2026/vates-sa-2026-071)). VSA-2026-074 lists Xen Orchestra and the appliance before 6.10.2 and names xo-server-auth-ldap 0.10.14 as the fixing package ([Vates VSA-2026-074, 2026-11-30](https://docs.vates.tech/security-advisories/advisories/2026/vates-sa-2026-074)). None of the three advisories states exploitation ([Vates VSA-2026-071, 2026-11-30](https://docs.vates.tech/security-advisories/advisories/2026/vates-sa-2026-071); [VSA-2026-072](https://docs.vates.tech/security-advisories/advisories/2026/vates-sa-2026-072); [VSA-2026-074](https://docs.vates.tech/security-advisories/advisories/2026/vates-sa-2026-074)).

**Exposure:** an appliance before 6.10.2 whose interface a hostile host can reach; Vates' mitigation is to keep it off untrusted networks and let only trusted ones reach /api/updater ([Vates VSA-2026-071, 2026-11-30](https://docs.vates.tech/security-advisories/advisories/2026/vates-sa-2026-071)). The LDAP flaw needs network access to xo-server, a known login name and a directory that accepts unauthenticated binds ([Vates VSA-2026-074, 2026-11-30](https://docs.vates.tech/security-advisories/advisories/2026/vates-sa-2026-074)).

**Detection:** web or reverse-proxy access logs for WebSocket upgrades to /api/updater from anything but an administrator path, and, on the appliance, an npm global install by xoa-updater outside an update window and outbound HTTP to a host that is not its usual update source ([Vates VSA-2026-071, 2026-11-30](https://docs.vates.tech/security-advisories/advisories/2026/vates-sa-2026-071)). Requests carrying X-Forwarded-For: 127.0.0.1 on that path are the second signal ([Vates VSA-2026-072, 2026-11-30](https://docs.vates.tech/security-advisories/advisories/2026/vates-sa-2026-072)). At the directory, LDAP simple binds that carry a DN and an empty password, matched against Xen Orchestra sign-ins ([Vates VSA-2026-074, 2026-11-30](https://docs.vates.tech/security-advisories/advisories/2026/vates-sa-2026-074)). After patching, review the packages installed globally on the appliance, since the attack installs one as root.

**Triage:** a routine appliance update also runs xoa-updater and an npm global install; the discriminator is the update source, an update from the expected host versus a request naming another ([Vates VSA-2026-071, 2026-11-30](https://docs.vates.tech/security-advisories/advisories/2026/vates-sa-2026-071)).

**Defender takeaway:** update to the fixed releases now: Vates says the updater flaw can lead to full compromise of its stack ([Vates VSA-2026-071, 2026-11-30](https://docs.vates.tech/security-advisories/advisories/2026/vates-sa-2026-071)), and the same product's earlier authentication bypass was exploited ([Vates VSA-2026-062, 2026-11-10](https://docs.vates.tech/security-advisories/advisories/2026/vates-sa-2026-062/)). Until then limit /api/updater to trusted networks ([Vates VSA-2026-071, 2026-11-30](https://docs.vates.tech/security-advisories/advisories/2026/vates-sa-2026-071)), and where sign-in uses Active Directory or OpenLDAP, switch off unauthenticated binds on the directory ([Vates VSA-2026-074, 2026-11-30](https://docs.vates.tech/security-advisories/advisories/2026/vates-sa-2026-074)).

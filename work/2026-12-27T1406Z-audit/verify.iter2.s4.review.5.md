# review entries/2026-12-02/xen-orchestra-appliance-unauthenticated-api-updater.md against f218f53cb69b0c1cddd97e6c03f48dd232f86e91 for 2026-12-27T1406Z-audit: current state and every change whole; collapsed: sources 5/7, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "Xen Orchestra Appliance: unauthenticated /api/updater WebSocket gives root RCE (VSA-2026-071), plus LDAP null-password sign-in (VSA-2026-074)"
    5  headline: "Xen Orchestra: unauthenticated updater route gives root RCE; LDAP sign-in bypass has a public PoC; update"
    6  summary: >
    7    Vates advisories VSA-2026-071 (Critical), -072 and -074 of 2026-11-30 say the Xen Orchestra Appliance updater WebSocket at /api/updater accepts callers without credentials and can be pointed at an attacker-chosen update source to install an npm package as root, and that session.signIn accepts a null password that becomes an LDAP unauthenticated bind, for which the project's GitHub advisory carries a proof-of-concept script. Vates names appliance 6.11.0 and Xen Orchestra 6.10.2 as the fixed releases; no source states exploitation, but the same product's earlier authentication bypass (VSA-2026-062) was exploited.
    8  discovered_at: "2026-12-02T15:35:30Z"
    9  updated_at: null
   10  event_date: "2026-11-30"
   11  run_id: 2026-12-02T1507Z-intel
   12  priority: notable
   13  immediate_action: null
   14  tags: [vulnerabilities, rce, pre-auth, auth-bypass, poc-public, patch-available]
   15  regions: [global]
   16  sectors: []
   17  entities: ["product:xen-orchestra-appliance"]
   18  techniques: [T1190, T1078]
   19  affected_products: ["Xen Orchestra", "Xen Orchestra Appliance"]
   20  cves:
   21    - id: CVE-2026-91974
   22      cvss: "9.3"
   23      cvss_version: "4.0"
   24      type: rce
   25      vector: zero-click
   26      auth: pre-auth
   27      status: [patch-available]
   28      affected: "Xen Orchestra Appliance before 6.10.2 (xoa-updater before 0.53.0)"
   29      fixed: "appliance 6.11.0; Xen Orchestra 6.10.2; xoa-updater 0.53.0"
   30    - id: CVE-2026-91976
   31      cvss: "9.2"
   32      cvss_version: "4.0"
   33      type: auth-bypass
   34      vector: zero-click
   35      auth: pre-auth
   36      status: [poc-public, patch-available]
   37      affected: "Xen Orchestra and the appliance before 6.10.2 (xo-server-auth-ldap up to 0.10.12), with a directory that accepts unauthenticated binds"
   38      fixed: "Xen Orchestra 6.10.2; xo-server-auth-ldap 0.10.14"
   39    - id: CVE-2026-91975
   40      cvss: "8.7"
   41      cvss_version: "4.0"
   42      type: info-disclosure
   43      vector: zero-click
   44      auth: post-auth
   45      status: [poc-public, patch-available]
   46      affected: "xoa-updater before 0.53.0, where the xoa SSH password was set through XenStore"
   47      fixed: "xoa-updater 0.53.0"
   48  sources:
        … 5 sources record(s) unchanged since f218f53cb69b0c1cddd97e6c03f48dd232f86e91, lines 49-68
   69    - url: "https://github.com/vatesfr/xen-orchestra/security/advisories/GHSA-2rm4-7pjj-q4gq"
   70      publisher: "Xen Orchestra (GitHub security advisory GHSA-2rm4-7pjj-q4gq)"
   71      date: "2026-11-30"
   72      role: corroborating
   73    - url: "https://security-hub.ncsc.admin.ch/#/posts/13401"
   74      publisher: "NCSC Switzerland (Cyber Security Hub)"
   75      date: "2026-12-21"
   76      role: corroborating
   77  closed_sources: []
   78  evidence: []
   79  verification: single-source
   80  sourcing_note: >
   81    Vates' own pages and GitHub advisories are one source. The CVE ids and scores come from NCSC Switzerland's post, which rests on them.
   82  confidence: high
   83  references: ["2026-11-11/vates-xen-orchestra-vsa-2026-062-auth-bypass-exploited"]
   84  deep_dive: false
   85  deep_dive_category: null
   86  org_triage: null
   87  classification:
   88    reliability: A
   89    credibility: 2
   90  watchlist_hit: false
   91  actions:
   92    - "Update every Xen Orchestra Appliance to 6.11.0 and Xen Orchestra to 6.10.2, the releases Vates names as fixed, and until then allow only trusted networks to reach /api/updater."
   93  updates:
   94    - at: "2026-12-31T07:44:21Z"
   95      run_id: 2026-12-27T1406Z-audit
   96      type: improvement
   97      summary: >
   98        The flaws now have CVE ids: CVE-2026-91974 (updater), CVE-2026-91976 (LDAP sign-in) and
   99        CVE-2026-91975 (SSH password). The SSH password stands in clear text in XenStore and its access log,
  100        so change it.
  101      fields: [body, cves, sources, sourcing_note]
  102  migrated_from: null
  103  ---
  104  
  105  Vates published advisory VSA-2026-071 on 2026-11-30, rated Critical, for the Xen Orchestra Appliance (XOA): xo-server proxies WebSocket upgrades for /api/updater to the xoa-updater service without checking the user's session, and the HTTP authentication middleware does not run for them, so the endpoint accepts callers without Xen Orchestra credentials ([Vates VSA-2026-071, 2026-11-30](https://docs.vates.tech/security-advisories/advisories/2026/vates-sa-2026-071)). The update method lets the caller choose the update source, and the updater installs the npm package it fetches from there with npm i -g --unsafe-perm ([Vates VSA-2026-071, 2026-11-30](https://docs.vates.tech/security-advisories/advisories/2026/vates-sa-2026-071)). Per Vates, an adversary who can reach the /api/updater WebSocket and controls an HTTP server reachable by the appliance can obtain remote code execution as root ([Vates VSA-2026-071, 2026-11-30](https://docs.vates.tech/security-advisories/advisories/2026/vates-sa-2026-071)).
  106  
  107  VSA-2026-072 (Moderate) adds that the updater trusts a client-supplied X-Forwarded-For header to decide whether a caller is local, so X-Forwarded-For: 127.0.0.1 unlocks private updater methods without authentication ([Vates VSA-2026-072, 2026-11-30](https://docs.vates.tech/security-advisories/advisories/2026/vates-sa-2026-072)). VSA-2026-074 (Important) covers session.signIn, whose null password the LDAP library turns into an empty one, making the bind an LDAP unauthenticated simple bind ([Vates VSA-2026-074, 2026-11-30](https://docs.vates.tech/security-advisories/advisories/2026/vates-sa-2026-074)). Vates says Active Directory accepts such a bind unless DenyUnauthenticatedBind is set, and that the web sign-in form is not affected ([Vates VSA-2026-074, 2026-11-30](https://docs.vates.tech/security-advisories/advisories/2026/vates-sa-2026-074)). The project's own GitHub advisory for this flaw, rated High, includes a proof-of-concept script and a lab run against OpenLDAP set to accept unauthenticated binds in which a null-password sign-in as a directory user returns an admin session ([Xen Orchestra GitHub advisory, 2026-12-01](https://github.com/vatesfr/xen-orchestra/security/advisories/GHSA-639q-f4mp-w69f)).
  108  
  109  VSA-2026-071 lists the appliance before 6.10.2 as affected and names appliance 6.11.0 and Xen Orchestra 6.10.2 as the releases that include the fix, with xoa-updater 0.53.0 as the fixing package ([Vates VSA-2026-071, 2026-11-30](https://docs.vates.tech/security-advisories/advisories/2026/vates-sa-2026-071)). VSA-2026-074 lists Xen Orchestra and the appliance before 6.10.2 and names xo-server-auth-ldap 0.10.14 as the fixing package ([Vates VSA-2026-074, 2026-11-30](https://docs.vates.tech/security-advisories/advisories/2026/vates-sa-2026-074)). None of the three advisories states exploitation ([Vates VSA-2026-071, 2026-11-30](https://docs.vates.tech/security-advisories/advisories/2026/vates-sa-2026-071); [VSA-2026-072](https://docs.vates.tech/security-advisories/advisories/2026/vates-sa-2026-072); [VSA-2026-074](https://docs.vates.tech/security-advisories/advisories/2026/vates-sa-2026-074)).
  110  
  111  **Exposure:** an appliance before 6.10.2 whose interface a hostile host can reach; Vates' mitigation is to keep it off untrusted networks and let only trusted ones reach /api/updater ([Vates VSA-2026-071, 2026-11-30](https://docs.vates.tech/security-advisories/advisories/2026/vates-sa-2026-071)). The LDAP flaw needs network access to xo-server, a known login name and a directory that accepts unauthenticated binds ([Vates VSA-2026-074, 2026-11-30](https://docs.vates.tech/security-advisories/advisories/2026/vates-sa-2026-074)).
  112  
  113  **Detection:** web or reverse-proxy access logs for WebSocket upgrades to /api/updater from anything but an administrator path, and, on the appliance, an npm global install by xoa-updater outside an update window and outbound HTTP to a host that is not its usual update source ([Vates VSA-2026-071, 2026-11-30](https://docs.vates.tech/security-advisories/advisories/2026/vates-sa-2026-071)). Requests carrying X-Forwarded-For: 127.0.0.1 on that path are the second signal ([Vates VSA-2026-072, 2026-11-30](https://docs.vates.tech/security-advisories/advisories/2026/vates-sa-2026-072)). At the directory, LDAP simple binds that carry a DN and an empty password, matched against Xen Orchestra sign-ins ([Vates VSA-2026-074, 2026-11-30](https://docs.vates.tech/security-advisories/advisories/2026/vates-sa-2026-074)). After patching, review the packages installed globally on the appliance, since the attack installs one as root.
  114  
  115  **Triage:** a routine appliance update also runs xoa-updater and an npm global install; the discriminator is the update source, an update from the expected host versus a request naming another ([Vates VSA-2026-071, 2026-11-30](https://docs.vates.tech/security-advisories/advisories/2026/vates-sa-2026-071)).
  116  
  117  **Defender takeaway:** update to the fixed releases now: Vates says the updater flaw can lead to full compromise of its stack ([Vates VSA-2026-071, 2026-11-30](https://docs.vates.tech/security-advisories/advisories/2026/vates-sa-2026-071)), and the same product's earlier authentication bypass was exploited ([Vates VSA-2026-062, 2026-11-10](https://docs.vates.tech/security-advisories/advisories/2026/vates-sa-2026-062/)). Until then limit /api/updater to trusted networks ([Vates VSA-2026-071, 2026-11-30](https://docs.vates.tech/security-advisories/advisories/2026/vates-sa-2026-071)), and where sign-in uses Active Directory or OpenLDAP, switch off unauthenticated binds on the directory ([Vates VSA-2026-074, 2026-11-30](https://docs.vates.tech/security-advisories/advisories/2026/vates-sa-2026-074)).
  118  
  119  ## Improvement — 2026-12-31T07:44:21Z
  120  
  121  The flaws now have CVE ids: CVE-2026-91974 (updater), CVE-2026-91976 (LDAP sign-in) and CVE-2026-91975 (SSH password). NCSC Switzerland's post on the three lists a proof of concept ([NCSC Switzerland, 2026-12-21](https://security-hub.ncsc.admin.ch/#/posts/13401)).
  122  
  123  A password set for the `xoa` SSH account through XenStore stands there in clear text. Anyone who can read the XCP-ng host's XenStore access log, or a central copy of it, can take over the appliance, and so can an unprivileged Xen Orchestra user on appliances before 6.10.0 ([Xen Orchestra, 2026-11-30](https://github.com/vatesfr/xen-orchestra/security/advisories/GHSA-2rm4-7pjj-q4gq)). Change that password, because an update does not clear old logs.

## This fire's changes, word by word (git diff -U0 --word-diff=plain f218f53cb69b0c1cddd97e6c03f48dd232f86e91: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -20 +20,28 @@ affected_products: ["Xen Orchestra", "Xen Orchestra Appliance"]
cves:
  [-[]-]{+- id: CVE-2026-91974+}
{+    cvss: "9.3"+}
{+    cvss_version: "4.0"+}
{+    type: rce+}
{+    vector: zero-click+}
{+    auth: pre-auth+}
{+    status: [patch-available]+}
{+    affected: "Xen Orchestra Appliance before 6.10.2 (xoa-updater before 0.53.0)"+}
{+    fixed: "appliance 6.11.0; Xen Orchestra 6.10.2; xoa-updater 0.53.0"+}
{+  - id: CVE-2026-91976+}
{+    cvss: "9.2"+}
{+    cvss_version: "4.0"+}
{+    type: auth-bypass+}
{+    vector: zero-click+}
{+    auth: pre-auth+}
{+    status: [poc-public, patch-available]+}
{+    affected: "Xen Orchestra and the appliance before 6.10.2 (xo-server-auth-ldap up to 0.10.12), with a directory that accepts unauthenticated binds"+}
{+    fixed: "Xen Orchestra 6.10.2; xo-server-auth-ldap 0.10.14"+}
{+  - id: CVE-2026-91975+}
{+    cvss: "8.7"+}
{+    cvss_version: "4.0"+}
{+    type: info-disclosure+}
{+    vector: zero-click+}
{+    auth: post-auth+}
{+    status: [poc-public, patch-available]+}
{+    affected: "xoa-updater before 0.53.0, where the xoa SSH password was set through XenStore"+}
{+    fixed: "xoa-updater 0.53.0"+}
@@ -41,0 +69,8 @@ sources:
  {+- url: "https://github.com/vatesfr/xen-orchestra/security/advisories/GHSA-2rm4-7pjj-q4gq"+}
{+    publisher: "Xen Orchestra (GitHub security advisory GHSA-2rm4-7pjj-q4gq)"+}
{+    date: "2026-11-30"+}
{+    role: corroborating+}
{+  - url: "https://security-hub.ncsc.admin.ch/#/posts/13401"+}
{+    publisher: "NCSC Switzerland (Cyber Security Hub)"+}
{+    date: "2026-12-21"+}
{+    role: corroborating+}
@@ -46 +81 @@ sourcing_note: >
  [-Vates is the first-hand publisher for its-]{+Vates'+} own [-product,-]{+pages+} and[-the project's own-] GitHub [-advisory for the LDAP flaw, published on the vendor's own repository, covers the same finding, so the sourcing is-]{+advisories are+} one [-assessor.-]{+source.+} The[-three Vates pages carry no-] CVE [-id and show CVSS 4.0 as "Not available yet",-]{+ids+} and [-the GitHub advisory shows "No known CVE". None of the three Vates advisories or the GitHub advisory states exploitation, and the GitHub advisory includes a proof-of-concept script.-]{+scores come from NCSC Switzerland's post, which rests on them.+}
@@ -58 +93,9 @@ actions:
updates:
  [-[]-]{+- at: "2026-12-31T07:44:21Z"+}
{+    run_id: 2026-12-27T1406Z-audit+}
{+    type: improvement+}
{+    summary: >+}
{+      The flaws now have CVE ids: CVE-2026-91974 (updater), CVE-2026-91976 (LDAP sign-in) and+}
{+      CVE-2026-91975 (SSH password). The SSH password stands in clear text in XenStore and its access log,+}
{+      so change it.+}
{+    fields: [body, cves, sources, sourcing_note]+}
@@ -64 +107 @@ Vates published advisory VSA-2026-071 on 2026-11-30, rated Critical, for the Xen
… 2026-11-30](https://docs.vates.tech/security-advisories/advisories/2026/vates-sa-2026-074)). The project's own GitHub advisory for this flaw, rated [-High with no CVE,-]{+High,+} includes a proof-of-concept script and a lab run against OpenLDAP …
@@ -74,0 +118,6 @@ VSA-2026-071 lists the appliance before 6.10.2 as affected and names appliance 6

{+## Improvement — 2026-12-31T07:44:21Z+}

{+The flaws now have CVE ids: CVE-2026-91974 (updater), CVE-2026-91976 (LDAP sign-in) and CVE-2026-91975 (SSH password). NCSC Switzerland's post on the three lists a proof of concept ([NCSC Switzerland, 2026-12-21](https://security-hub.ncsc.admin.ch/#/posts/13401)).+}

{+A password set for the `xoa` SSH account through XenStore stands there … (62 words, whole in the current state above) … 2026-11-30](https://github.com/vatesfr/xen-orchestra/security/advisories/GHSA-2rm4-7pjj-q4gq)). Change that password, because an update does not clear old logs.+}

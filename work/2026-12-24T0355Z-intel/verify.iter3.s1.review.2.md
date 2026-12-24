# review entries/2026-12-20/cve-2026-125632-samba-anonymous-svcctl-memory-disclosure.md against 53d4df07b5c1f8ac61bd5e27fe7de03238cf0c87 for 2026-12-24T0355Z-intel: current state and every change whole; collapsed: sources 13/14, evidence 0/1, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-125632, Samba: anonymous svcctl memory disclosure leaks NT hashes and the DC machine password; pre-auth AD DC LDAP overflow CVE-2026-135113 (CVSS 9.8)"
    5  headline: "Samba: PoC reported for anonymous SMB leak that can expose password hashes; also fixes pre-auth AD DC LDAP overflow"
    6  summary: >
    7    Samba 4.25.4, 4.24.11 and 4.23.15 (2026-12-17) fix CVE-2026-125632, an anonymous svcctl memory read that in the reporters' demonstration steals NT hashes and a domain controller's machine password, and for which CSIRT Italia reported a public proof of concept on 2026-12-23. CVE-2026-135113, a pre-authentication AD DC LDAP heap overflow, has no workaround. Further flaws let low-privileged domain accounts take over the domain; others hit domain controllers before authentication. Neither Samba's advisories nor CSIRT Italia report exploitation as of 2026-12-24.
    8  discovered_at: "2026-12-20T04:23:30Z"
    9  updated_at: "2026-12-24T04:46:04Z"
   10  event_date: "2026-12-17"
   11  run_id: 2026-12-20T0355Z-intel
   12  priority: high
   13  immediate_action: null
   14  tags: [vulnerabilities, pre-auth, info-disclosure, priv-esc, patch-available, poc-public]
   15  regions: [global]
   16  sectors: [technology]
   17  entities: [product:samba]
   18  techniques: [T1190, T1212, T1003.006, T1136.002, T1098, T1068, T1499]
   19  affected_products: ["Samba"]
   20  cves:
   21    - id: CVE-2026-125632
   22      cvss: "9.8"
   23      epss: null
   24      type: info-disclosure
   25      vector: zero-click
   26      auth: pre-auth
   27      status: [patch-available, mitigation-only, poc-public]
   28      affected: "All versions of Samba since 3.4.0"
   29      fixed: "4.25.4, 4.24.11, 4.23.15"
   30    - id: CVE-2026-135113
   31      cvss: "9.8"
   32      epss: null
   33      type: memory-corruption
   34      vector: zero-click
   35      auth: pre-auth
   36      status: [patch-available]
   37      affected: "All versions of Samba since 4.0.0 (AD DC)"
   38      fixed: "4.25.4, 4.24.11, 4.23.15"
   39    - id: CVE-2026-142149
   40      cvss: "8.1"
   41      epss: null
   42      type: memory-corruption
   43      vector: zero-click
   44      auth: pre-auth
   45      status: [patch-available]
   46      affected: "All versions of Samba since 4.5.0 (AD DC)"
   47      fixed: "4.25.4, 4.24.11, 4.23.15"
   48    - id: CVE-2026-151236
   49      cvss: "8.1"
   50      epss: null
   51      type: memory-corruption
   52      vector: zero-click
   53      auth: pre-auth
   54      status: [patch-available]
   55      affected: "All versions of talloc before 2.6.0, as used by all versions of Samba"
   56      fixed: "talloc 2.6.0"
   57    - id: CVE-2026-125636
   58      cvss: "8.8"
   59      epss: null
   60      type: priv-esc
   61      vector: zero-click
   62      auth: post-auth
   63      status: [patch-available]
   64      affected: "All versions of Samba"
   65      fixed: "4.25.4, 4.24.11, 4.23.15"
   66    - id: CVE-2026-135112
   67      cvss: "8.8"
   68      epss: null
   69      type: priv-esc
   70      vector: zero-click
   71      auth: post-auth
   72      status: [patch-available]
   73      affected: "All versions of Samba since 4.16.0, and 4.13.14, 4.14.10 and 4.15.2 and later releases of these series"
   74      fixed: "4.25.4, 4.24.11, 4.23.15"
   75    - id: CVE-2026-142144
   76      cvss: "8.8"
   77      epss: null
   78      type: priv-esc
   79      vector: zero-click
   80      auth: post-auth
   81      status: [patch-available]
   82      affected: "All versions of Samba"
   83      fixed: "4.25.4, 4.24.11, 4.23.15"
   84    - id: CVE-2026-135115
   85      cvss: "8.8"
   86      epss: null
   87      type: lpe
   88      vector: local
   89      auth: post-auth
   90      status: [patch-available, mitigation-only]
   91      affected: "All versions of Samba since 4.2.0"
   92      fixed: "4.25.4, 4.24.11, 4.23.15"
   93    - id: CVE-2026-120375
   94      cvss: "7.5"
   95      epss: null
   96      type: dos
   97      vector: zero-click
   98      auth: pre-auth
   99      status: [patch-available]
  100      affected: "All versions of Samba since 4.0.0 (AD DC)"
  101      fixed: "4.25.4, 4.24.11, 4.23.15"
  102    - id: CVE-2026-154253
  103      cvss: "7.5"
  104      epss: null
  105      type: memory-corruption
  106      vector: zero-click
  107      auth: pre-auth
  108      status: [patch-available, mitigation-only]
  109      affected: "All versions of Samba since 4.0.0 (AD DC with PKINIT enabled)"
  110      fixed: "4.25.4, 4.24.11, 4.23.15"
  111    - id: CVE-2026-142147
  112      cvss: "8.8"
  113      epss: null
  114      type: memory-corruption
  115      vector: zero-click
  116      auth: post-auth
  117      status: [patch-available]
  118      affected: "All versions of Samba since 4.0.0 (AD DC with the embedded Heimdal KDC)"
  119      fixed: "4.25.4, 4.24.11, 4.23.15"
  120  sources:
        … 13 sources record(s) unchanged since 53d4df07b5c1f8ac61bd5e27fe7de03238cf0c87, lines 121-172
  173    - url: "https://www.acn.gov.it/portale/w/samba-disponibile-poc-per-lo-sfruttamento-della-cve-2026-125632"
  174      publisher: "CSIRT Italia"
  175      date: "2026-12-23"
  176      role: corroborating
  177  closed_sources: []
  178  evidence:
  179    - quote: "A proof of concept is available for exploiting CVE-2026-125632, present in Samba and already fixed by the vendor. (translated from Italian)"
  180      original: "Disponibile un Proof of Concept (PoC) per lo sfruttamento della CVE-2026-125632 – già sanata dal vendor – presente in Samba."
  181      publisher: "CSIRT Italia"
  182      source_url: "https://www.acn.gov.it/portale/w/samba-disponibile-poc-per-lo-sfruttamento-della-cve-2026-125632"
  183  verification: single-source
  184  sourcing_note: "Samba's advisories are the source for the flaws and the reporters' demonstrations; BSI and the Debian tracker restate the release and the distribution's own fix state. CSIRT Italia, which reports a public proof of concept, scores CVE-2026-125632 7.5 where Samba scores it 9.8."
  185  confidence: high
  186  references: []
  187  deep_dive: false
  188  deep_dive_category: null
  189  org_triage: null
  190  classification:
  191    reliability: A
  192    credibility: 2
  193  watchlist_hit: false
  194  actions:
  195    - "Upgrade Samba domain controllers first, then file servers, to 4.25.4, 4.24.11 or 4.23.15; where a distribution has no fixed package yet (Debian bookworm as of 2026-12-20), restrict TCP 139 and 445 to trusted clients and set restrict anonymous = 2 if no client needs anonymous IPC$, which limits CVE-2026-125632 only: CVE-2026-135113 has no workaround."
  196  updates:
  197    - at: "2026-12-24T04:46:04Z"
  198      run_id: 2026-12-24T0355Z-intel
  199      type: update
  200      summary: >
  201        CSIRT Italia reported on 2026-12-23 that a public proof of concept for CVE-2026-125632 is available.
  202      fields: [cves, evidence, headline, sources, sourcing_note, summary, tags, body]
  203  migrated_from: null
  204  ---
  205  
  206  Samba's release fixes CVE-2026-125632 (CVSS 3.1 9.8): an anonymous client can read up to 8 KiB of server memory per request through the svcctl QueryServiceStatusEx call, reachable through IPC$ with the default "restrict anonymous" setting ([Samba Team, 2026-12-17](https://www.samba.org/samba/security/CVE-2026-125632.html)). In the reporters' demonstration against default configurations, a wrong-password RPC authentication attempt loads the account's NT hash into that memory and, on a domain controller, the machine-account password, enough to replicate every domain password hash ([Samba Team, 2026-12-17](https://www.samba.org/samba/security/CVE-2026-125632.html)). The advisory does not state exploitation in the wild ([Samba Team, 2026-12-17](https://www.samba.org/samba/security/CVE-2026-125632.html)).
  207  
  208  CVE-2026-135113 (9.8) is a pre-authentication heap overflow in the AD DC LDAP server on all LDAP ports in the default configuration, which may allow code execution as root; 32-bit systems are not affected and there is no workaround ([Samba Team, 2026-12-17](https://www.samba.org/samba/security/CVE-2026-135113.html)). Its size truncation is the talloc flaw CVE-2026-151236, fixed in talloc 2.6.0 ([Samba Team, 2026-12-17](https://www.samba.org/samba/security/CVE-2026-151236.html)). CVE-2026-142149 (8.1) is a double free in the same server on an unauthenticated RootDSE search, with no workaround ([Samba Team, 2026-12-17](https://www.samba.org/samba/security/CVE-2026-142149.html)).
  209  
  210  Three flaws let a low-privileged account take over an AD domain (8.8 each, no workaround): CVE-2026-125636 creates a domain controller account ([Samba Team, 2026-12-17](https://www.samba.org/samba/security/CVE-2026-125636.html)), CVE-2026-135112 joins Domain Admins through primaryGroupID ([Samba Team, 2026-12-17](https://www.samba.org/samba/security/CVE-2026-135112.html)), and CVE-2026-142144 forges a security principal ([Samba Team, 2026-12-17](https://www.samba.org/samba/security/CVE-2026-142144.html)). CVE-2026-142147 (8.8) lets any authenticated domain user overflow a Heimdal KDC heap buffer, with code execution as root demonstrated on one build together with a separate memory-disclosure flaw; there is no workaround ([Samba Team, 2026-12-17](https://www.samba.org/samba/security/CVE-2026-142147.html)). Two pre-authentication flaws (7.5 each) hit domain controllers: CVE-2026-120375 lets any client make the KDC, kpasswd and WINS services allocate up to 256 MB per connection, with no workaround ([Samba Team, 2026-12-17](https://www.samba.org/samba/security/CVE-2026-120375.html)), and CVE-2026-154253 overflows a Heimdal KDC heap buffer on a crafted PKINIT request where PKINIT is enabled, demonstrated as a crash; disabling PKINIT is the workaround ([Samba Team, 2026-12-17](https://www.samba.org/samba/security/CVE-2026-154253.html)). CVE-2026-135115 (8.8) is local only ([Samba Team, 2026-12-17](https://www.samba.org/samba/security/CVE-2026-135115.html)). BSI CERT-Bund rates the release severity high and lists 15 CVEs, four of which are not detailed here ([BSI CERT-Bund, 2026-12-17](https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5387)).
  211  
  212  **Exposure:** every Samba server before 4.25.4, 4.24.11 and 4.23.15; CVE-2026-125632 reaches standalone servers, domain members and domain controllers ([Samba Team, 2026-12-17](https://www.samba.org/samba/security/CVE-2026-125632.html)), while the LDAP flaws are specific to AD domain controllers ([Samba Team, 2026-12-17](https://www.samba.org/samba/security/CVE-2026-135113.html)). The Debian tracker lists bookworm as vulnerable with no fixed version as of 2026-12-20 ([Debian Security Tracker, 2026-12-20](https://security-tracker.debian.org/tracker/CVE-2026-125632)).
  213  
  214  **Detection:** in SMB and RPC network telemetry, an anonymous IPC$ session that opens the svcctl pipe and repeats QueryServiceStatusEx; on domain controllers, repeated LDAP server process crashes and restarts point to attempts at CVE-2026-135113 ([Samba Team, 2026-12-17](https://www.samba.org/samba/security/CVE-2026-135113.html)) and CVE-2026-142149 ([Samba Team, 2026-12-17](https://www.samba.org/samba/security/CVE-2026-142149.html)). In the directory audit logs (log levels dsdb_audit, dsdb_group_audit and their JSON variants) Samba points to server-trust accounts that are not known domain controllers ([Samba Team, 2026-12-17](https://www.samba.org/samba/security/CVE-2026-125636.html)), primaryGroupID 512 or 516 without reason ([Samba Team, 2026-12-17](https://www.samba.org/samba/security/CVE-2026-135112.html)), and well-known SIDs outside the domain on objects that are not foreignSecurityPrincipal ([Samba Team, 2026-12-17](https://www.samba.org/samba/security/CVE-2026-142144.html)). Hashes and machine passwords stolen before the update stay valid after it, so where exploitation is suspected change the affected passwords, the domain controllers' machine-account passwords and, on AD domains, the krbtgt password twice ([Samba Team, 2026-12-17](https://www.samba.org/samba/security/CVE-2026-125632.html)).
  215  
  216  **Defender takeaway:** upgrade domain controllers first: CVE-2026-135113 has no workaround ([Samba Team, 2026-12-17](https://www.samba.org/samba/security/CVE-2026-135113.html)), and CVE-2026-125632 can hand out domain credentials from an unauthenticated session. "restrict anonymous = 2" blocks only the anonymous path ([Samba Team, 2026-12-17](https://www.samba.org/samba/security/CVE-2026-125632.html)).
  217  
  218  ## Update — 2026-12-24T04:46:04Z
  219  
  220  CSIRT Italia reported on 2026-12-23 that a proof of concept for CVE-2026-125632 is available; its alert does not report exploitation and scores the flaw CVSS 3.1 7.5, where Samba scores it 9.8 ([CSIRT Italia, 2026-12-23](https://www.acn.gov.it/portale/w/samba-disponibile-poc-per-lo-sfruttamento-della-cve-2026-125632); [Samba Team, 2026-12-17](https://www.samba.org/samba/security/CVE-2026-125632.html)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 53d4df07b5c1f8ac61bd5e27fe7de03238cf0c87: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -5 +5 @@ title: "CVE-2026-125632, Samba: anonymous svcctl memory disclosure leaks NT hash
headline: [-"Samba fixes-]{+"Samba: PoC reported for+} anonymous[-credential theft over-] SMB [-and a-]{+leak that can expose password hashes; also fixes+} pre-auth AD DC LDAP[-heap-] overflow"
@@ -7 +7 @@ summary: >
  Samba 4.25.4, 4.24.11 and 4.23.15 (2026-12-17) fix CVE-2026-125632,[-where-] an anonymous[-SMB client reads server memory through-] svcctl [-and,-]{+memory read that+} in the reporters' demonstration[-on default configurations,-] steals NT[-password-] hashes and a domain controller's machine password, and {+for which CSIRT Italia reported a public proof of concept on 2026-12-23.+} CVE-2026-135113, a pre-authentication[-heap overflow in the-] AD DC LDAP [-server with-]{+heap overflow, has+} no workaround. [-Three-]{+Further+} flaws [-reachable over the network by a-]{+let+} low-privileged domain [-account give domain takeover (CVE-2026-135115 does-]{+accounts take over+} the [-same locally), and three more pre-authentication flaws-]{+domain; others+} hit domain [-controllers. The-]{+controllers before authentication. Neither Samba's+} advisories [-do not state-]{+nor CSIRT Italia report+} exploitation[-in the wild; Debian bookworm lists no fixed package-] as of [-2026-12-20.-]{+2026-12-24.+}
@@ -9 +9 @@ discovered_at: "2026-12-20T04:23:30Z"
updated_at: [-null-]{+"2026-12-24T04:46:04Z"+}
@@ -14 +14 @@ immediate_action: null
tags: [vulnerabilities, pre-auth, info-disclosure, priv-esc, [-patch-available]-]{+patch-available, poc-public]+}
@@ -27 +27 @@ cves:
    status: [patch-available, [-mitigation-only]-]{+mitigation-only, poc-public]+}
@@ -172,0 +173,4 @@ sources:
  {+- url: "https://www.acn.gov.it/portale/w/samba-disponibile-poc-per-lo-sfruttamento-della-cve-2026-125632"+}
{+    publisher: "CSIRT Italia"+}
{+    date: "2026-12-23"+}
{+    role: corroborating+}
@@ -174 +178,5 @@ closed_sources: []
evidence:
  [-[]-]{+- quote: "A proof of concept is available for exploiting CVE-2026-125632, present in Samba and already fixed by the vendor. (translated from Italian)"+}
{+    original: "Disponibile un Proof of Concept (PoC) per lo sfruttamento della CVE-2026-125632 – già sanata dal vendor – presente in Samba."+}
{+    publisher: "CSIRT Italia"+}
{+    source_url: "https://www.acn.gov.it/portale/w/samba-disponibile-poc-per-lo-sfruttamento-della-cve-2026-125632"+}
@@ -176 +184 @@ verification: single-source
sourcing_note: "Samba's advisories are the [-sole assessor of-]{+source for+} the flaws and[-of-] the [-attacks the reporters demonstrated;-]{+reporters' demonstrations;+} BSI and the Debian tracker restate the release and the distribution's own fix [-state."-]{+state. CSIRT Italia, which reports a public proof of concept, scores CVE-2026-125632 7.5 where Samba scores it 9.8."+}
@@ -188 +196,7 @@ actions:
updates:
  [-[]-]{+- at: "2026-12-24T04:46:04Z"+}
{+    run_id: 2026-12-24T0355Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      CSIRT Italia reported on 2026-12-23 that a public proof of concept for CVE-2026-125632 is available.+}
{+    fields: [cves, evidence, headline, sources, sourcing_note, summary, tags, body]+}
@@ -202,0 +217,4 @@ Three flaws let a low-privileged account take over an AD domain (8.8 each, no wo

{+## Update — 2026-12-24T04:46:04Z+}

{+CSIRT Italia reported on 2026-12-23 that a proof of concept for CVE-2026-125632 is available; its alert does not report exploitation and scores the flaw CVSS 3.1 7.5, where Samba scores it 9.8 ([CSIRT Italia, 2026-12-23](https://www.acn.gov.it/portale/w/samba-disponibile-poc-per-lo-sfruttamento-della-cve-2026-125632); [Samba Team, 2026-12-17](https://www.samba.org/samba/security/CVE-2026-125632.html)).+}

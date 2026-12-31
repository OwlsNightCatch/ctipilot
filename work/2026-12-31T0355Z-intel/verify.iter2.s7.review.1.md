# review entries/2026-11-25/vmsa-2026-0011-vcenter-bypass-esx-io-filter-rce.md against 0a54ccab45c2fc1658d5dd68a29500d2a53afa97 for 2026-12-31T0355Z-intel: current state and every change whole; collapsed: sources 13/14, evidence 3/4, updates 4/5, sections 4/5 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "VMSA-2026-0011, VMware vCenter CVE-2026-123903 Directory Service authentication bypass (CVSS 9.8), listed by CISA as exploited, and two ESX flaws (9.8)"
    5  headline: "vCenter: CVE-2026-123903 and CVE-2026-149566 are listed as exploited; move to the VMSA-2026-0012 builds"
    6  summary: >
    7    CISA lists vCenter CVE-2026-123903 (authentication bypass, CVSS 9.8) as exploited, and since
    8    30 December 2026 also CVE-2026-149566, a command injection needing an administrator. Hive Pro
    9    reported an AI-assisted actor exploiting an unpatched vCenter in Japan. VMSA-2026-0012's 9.1.2.0100,
   10    9.0.2.0400 and 8.0 U3n fix both; the ESX I/O filter flaws CVE-2026-123910 and CVE-2026-123911 (9.8)
   11    may allow code execution on the host.
   12  discovered_at: "2026-11-25T04:41:00Z"
   13  updated_at: "2026-12-31T04:34:42Z"
   14  event_date: "2026-11-24"
   15  run_id: 2026-11-25T0356Z-intel
   16  priority: critical
   17  immediate_action:
   18    title: "Update vCenter to the VMSA-2026-0012 builds and check SSO for a planted administrator today"
   19    action: >
   20      Update every vCenter to 9.1.2.0100, 9.0.2.0400 or 8.0 U3n, which fix both exploited flaws, CVE-2026-123903
   21      and CVE-2026-149566. Take its directory, management and web ports off untrusted networks and check SSO
   22      administrators for planted accounts.
   23  tags: [vulnerabilities, auth-bypass, rce, pre-auth, actively-exploited, cisa-kev, patch-available, poc-public]
   24  regions: [global]
   25  sectors: [technology]
   26  entities: [product:vmware-vcenter-server, product:vmware-esxi, product:vmware-workstation, product:vmware-fusion, product:vmware-cloud-foundation]
   27  techniques: [T1190, T1611, T1136, T1552.004, T1110.002]
   28  affected_products: ["VMware vCenter Server", "VMware ESX", "VMware Workstation", "VMware Fusion", "VMware Cloud Foundation"]
   29  cves:
   30    - id: CVE-2026-123903
   31      cvss: "9.8"
   32      epss: null
   33      type: auth-bypass
   34      vector: zero-click
   35      auth: pre-auth
   36      status: [exploited, cisa-kev, poc-public, patch-available]
   37      affected: "vCenter 9.1.x before 9.1.2, 9.0.x before 9.0.2.0300, 8.0 before 8.0 U3m, 7.0, VCF 5.x before 5.2.5"
   38      fixed: "9.1.2, 9.0.2.0300, 8.0 U3m, VCF 5.2.5 (KB88287); 7.0 has no public fix"
   39    - id: CVE-2026-123910
   40      cvss: "9.8"
   41      epss: null
   42      type: memory-corruption
   43      vector: zero-click
   44      auth: pre-auth
   45      status: [patch-available]
   46      affected: "ESX 9.1.x before ESXi-9.1.2.0-25946735, 9.0.x before ESXi-9.0.2.0200-25953133, 8.0 before ESXi80U3m-25926933, 7.0, VCF 5.x before 5.2.5"
   47      fixed: "ESXi-9.1.2.0-25946735, ESXi-9.0.2.0200-25953133, ESXi80U3m-25926933, VCF 5.2.5; 7.0 has no public fix"
   48    - id: CVE-2026-123911
   49      cvss: "9.8"
   50      epss: null
   51      type: memory-corruption
   52      vector: zero-click
   53      auth: pre-auth
   54      status: [patch-available]
   55      affected: "ESX 9.1.x before ESXi-9.1.2.0-25946735, 9.0.x before ESXi-9.0.2.0200-25953133, 8.0 before ESXi80U3m-25926933, 7.0, VCF 5.x before 5.2.5"
   56      fixed: "ESXi-9.1.2.0-25946735, ESXi-9.0.2.0200-25953133, ESXi80U3m-25926933, VCF 5.2.5; 7.0 has no public fix"
   57    - id: CVE-2026-123912
   58      cvss: "9.3"
   59      epss: null
   60      type: memory-corruption
   61      vector: local
   62      auth: admin-required
   63      status: [patch-available]
   64      affected: "Workstation 25H2, Fusion 25H2 and the ESX builds above"
   65      fixed: "Workstation and Fusion 26H1u1; ESX as above"
   66    - id: CVE-2026-149565
   67      cvss: "8.8"
   68      epss: null
   69      type: rce
   70      vector: user-interaction
   71      auth: pre-auth
   72      status: [patch-available]
   73      affected: "vCenter 9.1.x, 9.0.x and 8.0 before the VMSA-2026-0012 builds (attacker needs write access to the file-based backup repository)"
   74      fixed: "vCenter 9.1.2.0100, 9.0.2.0400, 8.0 U3n (VMSA-2026-0012); VCF 5.x: async patch to 8.0 U3n (KB344935); Telco Cloud Platform and Infrastructure: KB467817"
   75    - id: CVE-2026-149566
   76      cvss: "7.2"
   77      epss: null
   78      type: rce
   79      vector: zero-click
   80      auth: admin-required
   81      status: [exploited, cisa-kev, patch-available]
   82      affected: "vCenter 9.1.x, 9.0.x and 8.0 before the VMSA-2026-0012 builds"
   83      fixed: "vCenter 9.1.2.0100, 9.0.2.0400, 8.0 U3n (VMSA-2026-0012); VCF 5.x: async patch to 8.0 U3n (KB344935); Telco Cloud Platform and Infrastructure: KB467817"
   84    - id: CVE-2026-149567
   85      cvss: "7.2"
   86      epss: null
   87      type: ssrf
   88      vector: zero-click
   89      auth: pre-auth
   90      status: [patch-available]
   91      affected: "vCenter 9.1.x, 9.0.x and 8.0 before the VMSA-2026-0012 builds"
   92      fixed: "vCenter 9.1.2.0100, 9.0.2.0400, 8.0 U3n (VMSA-2026-0012); VCF 5.x: async patch to 8.0 U3n (KB344935); Telco Cloud Platform and Infrastructure: KB467817"
   93  sources:
        … 13 sources record(s) unchanged since 0a54ccab45c2fc1658d5dd68a29500d2a53afa97, lines 94-145
  146    - url: "https://www.cisa.gov/news-events/alerts/2026/12/30/cisa-adds-eight-known-exploited-vulnerabilities-catalog"
  147      publisher: "CISA"
  148      date: "2026-12-30"
  149      role: corroborating
  150  closed_sources: []
  151  evidence:
        … 3 evidence record(s) unchanged since 0a54ccab45c2fc1658d5dd68a29500d2a53afa97, lines 152-160
  161    - quote: "Broadcom VMware vCenter OS Command Injection Vulnerability"
  162      publisher: "CISA"
  163      source_url: "https://www.cisa.gov/news-events/alerts/2026/12/30/cisa-adds-eight-known-exploited-vulnerabilities-catalog"
  164  verification: multi-source
  165  sourcing_note: "Broadcom is the vendor and CISA lists the flaw as exploited; the intrusion details rest on Hive Pro's advisory, which does not say how it obtained them and names no victim beyond the target country, Japan, while Lupovis's sensor telemetry names no victim either. Where Broadcom's release notes and response matrices disagree on which CVEs a build resolves, Broadcom's advisory says the versions in its response matrix are the latest available and contain all the fixes."
  166  confidence: high
  167  references:
  168    - 2026-11-20/vmware-vcenter-cve-2026-123890-auth-bypass-exploited-gtig
  169  deep_dive: false
  170  deep_dive_category: null
  171  org_triage: null
  172  classification:
  173    reliability: A
  174    credibility: 2
  175  rule_admission:
  176    ids: ["due-dfe17f9e"]
  177    rule: "exploited-in-a-well-known-product"
  178    family: "virtualization"
  179    computed_at: "2026-12-31T03:56:06Z"
  180  watchlist_hit: false
  181  actions:
  182    - "Update every vCenter below 9.1.2.0100, 9.0.2.0400 or 8.0 U3n now, November builds included, and block vCenter's LDAP, directory RPC, appliance management, SSH and web ports from untrusted networks, because CISA lists CVE-2026-123903 and CVE-2026-149566 as exploited and Broadcom lists no workaround."
  183    - "On every vCenter that was reachable from an untrusted network before the update, review the SSO Administrators, SystemConfiguration.Administrators, LicenseService.Administrators and BashShellAdministrators groups for accounts nobody approved, rotate the STS signing certificate and key, and reset vCenter and ESX credentials, because Hive Pro reports an intruder who created an administrator, extracted the SAML signing key and harvested password verifiers, and patching removes none of it."
  184    - "Update every ESX host to ESXi-9.1.2.0-25946735, ESXi-9.0.2.0200-25953133 or ESXi80U3m-25926933 and, on ESX 8.x hosts that must wait, restrict TCP 9080 on the host firewall to the vCenter Server address as KB463535 describes, because CVE-2026-123910 and CVE-2026-123911 may let an attacker with network access execute code on the host and the restriction resolves only a small portion of the advisory's issues."
  185  updates:
  186  … 2026-11-29T14:46:55Z update: Rapid7 validated a public proof of concept for the vCenter Directory Service bypass CVE-2026-123903, reachable over LDAP, and reports no exploitation; the vCenter update joins the action list, including 9.x vCenters already on the earlier advisory's builds.
  194  … 2026-12-16T04:42:42Z update: CISA added the vCenter Directory Service authentication bypass CVE-2026-123903 to its Known Exploited Vulnerabilities catalogue on 2026-12-15, and Hive Pro reports an unattributed, AI-assisted actor used it with a public proof of concept against an unpatched internet-facing vCenter in Japan, creating an administrator and extracting the SAML signing key. Hive Pro advises rotating the STS signing key and notes that patching does not remove planted accounts. As read on 2026-12-16, Broadcom's release notes for vCenter 9.0.2.0300 list the flaw among those resolved, while the 9.1.2 and 8.0 U3m notes do not.
  204  … 2026-12-17T04:45:31Z update: Lupovis's sensors logged the first exploitation attempt against CVE-2026-123903 on 2026-11-27, 18 days before the KEV listing, from 13 sources by 2026-12-10, and on 2026-12-16 four sources used the session the bind leaves, three of them creating SSO administrator accounts and attempting to log in within seconds.
  213  … 2026-12-20T15:44:06Z update: Broadcom's VMSA-2026-0012 fixes three further vCenter flaws in vCenter 9.1.2.0100, 8.0 U3n and, from its 2026-12-18 revision, 9.0.2.0400, builds that also carry this advisory's fixes, and a vCenter on 9.1.2 or 8.0 U3m still needs it; the same advisory fixes Workstation and Fusion in 26H2 and Remote Console in 13.1.2. VCF 5.x reaches the vCenter fix through an async patch to 8.0 U3n, and Telco Cloud Platform and Infrastructure through KB467817.
  223    - at: "2026-12-31T04:34:42Z"
  224      run_id: 2026-12-31T0355Z-intel
  225      type: update
  226      change:
  227        kind: exploited
  228        line: "CVE-2026-149566 is now listed as exploited. November vCenter builds stay vulnerable: update to 9.1.2.0100, 9.0.2.0400 or 8.0 U3n."
  229      summary: >
  230        CISA added CVE-2026-149566 to its exploited catalogue on 30 December.
  231      fields: [actions, cves, evidence, headline, immediate_action, rule_admission, sources, summary]
  232  migrated_from: null
  233  ---
  234  
  235  Broadcom's VMSA-2026-0011 of 2026-11-24 fixes 23 flaws across vCenter, ESX, Workstation, Fusion, VMware Tools and Avi Load Balancer, rated Critical ([Broadcom, 2026-11-24](https://github.com/vmware/vcf-security-and-compliance-guidelines/blob/main/security-advisories/vmsa-2026-0011/README.md)). CVE-2026-123903 is an authentication bypass in vCenter's VMware Directory Service, CVSS 3.1 9.8, reachable with network access to vCenter and no credentials, with no workaround; Broadcom calls it distinct from CVE-2026-123890 in the same component ([Broadcom, 2026-11-24](https://github.com/vmware/vcf-security-and-compliance-guidelines/blob/main/security-advisories/vmsa-2026-0011/README.md); [Broadcom, 2026-11-24](https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39626)). CVE-2026-123910 and CVE-2026-123911 are 9.8 flaws in the ESX I/O filter service reachable over the network, and CVE-2026-123912 is an out-of-bounds write in the XHCI USB controller that may let an administrator inside a virtual machine execute code as the VMX process, CVSS 9.3 in Workstation and Fusion and 8.4 in ESX ([Broadcom, 2026-11-24](https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39626); [Broadcom, 2026-11-24](https://github.com/vmware/vcf-security-and-compliance-guidelines/blob/main/security-advisories/vmsa-2026-0011/README.md)).
  236  
  237  Fixed builds: vCenter 9.1.2, 9.0.2.0300 and 8.0 U3m, VMware Cloud Foundation 5.x through 5.2.5 (KB88287), with no public fix for vCenter 7.0 or ESX 7.0; ESX ESXi-9.1.2.0-25946735, ESXi-9.0.2.0200-25953133 and ESXi80U3m-25926933; Workstation and Fusion 26H1u1 ([Broadcom, 2026-11-24](https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39626)). Broadcom's README for this advisory since 2026-12-17 points vCenter customers to VMSA-2026-0012, whose fixed vCenter versions also contain these fixes ([Broadcom, 2026-11-24](https://github.com/vmware/vcf-security-and-compliance-guidelines/blob/main/security-advisories/vmsa-2026-0011/README.md)); VMSA-2026-0009 lists 9.1.1.0200 and 9.0.2.0200 for CVE-2026-123890, both earlier than these fixes ([Broadcom, 2026-11-19](https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39495)). For ESX 8.x only, KB463535 restricts TCP 9080, where the I/O filter service listens, to the vCenter address; Broadcom says limiting access to the service resolves only a small portion of the issues in the advisory and may affect cluster operation ([Broadcom, 2026-11-24](https://knowledge.broadcom.com/external/article/463535/manual-interim-workaround-for-cve2026123.html); [Broadcom, 2026-11-24](https://github.com/vmware/vcf-security-and-compliance-guidelines/blob/main/security-advisories/vmsa-2026-0011/README.md)). CISA added CVE-2026-123903 to its Known Exploited Vulnerabilities catalogue on 2026-12-15 ([CISA, 2026-12-15](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json)), and Hive Pro reported on 2026-12-10 that an unattributed, AI-assisted actor used a public proof of concept against an unpatched internet-facing vCenter appliance in Japan ([Hive Pro, 2026-12-10](https://www.hivepro.com/threat-advisory/ai-driven-actor-hijacks-vcenter-sso-via-cve-2026-123903)).
  238  
  239  **Exposure:** any vCenter Server reachable over the network and any ESX host whose I/O filter service port is reachable; on ESX 8.x that service listens on TCP 9080 and KB463535 says only vCenter should reach it.
  240  
  241  **Detection:** Broadcom publishes no indicators. Hive Pro's pattern to hunt in directory and LDAP logs: a failed SASL SRP bind for a privileged identity followed by directory writes, group changes or large subtree searches, and reads of the directory's signing-key, Kerberos-key and SRP-secret attributes ([Hive Pro, 2026-12-10](https://www.hivepro.com/threat-advisory/ai-driven-actor-hijacks-vcenter-sso-via-cve-2026-123903)). Lupovis adds a network signal: an SRP bind on plain LDAP (TCP 389) from a host that is not a vCenter node is the attack itself, followed by an account created over LDAP with a non-expiring password and added to Administrators in the same second; a server reachable and unpatched after 2026-11-24 is to be treated as compromised until shown otherwise ([Lupovis, 2026-12-16](https://www.lupovis.io/blog/vcenter-cve-2026-123903-exploitation-before-kev)). Flows to TCP 9080 on ESX hosts from any address other than the vCenter Server are outside the pattern KB463535 describes.
  242  
  243  **Defender takeaway:** treat it as an emergency: move ESX to the builds above and vCenter to VMSA-2026-0012's 9.1.2.0100, 9.0.2.0400 or 8.0 U3n, and keep management and directory ports off untrusted networks. On any vCenter that was reachable before patching, assume the SAML signing key may be stolen, rotate it and review the SSO administrator groups, because patching removes neither a planted account nor a stolen key ([Hive Pro, 2026-12-10](https://www.hivepro.com/threat-advisory/ai-driven-actor-hijacks-vcenter-sso-via-cve-2026-123903)). vCenter 7.0 and ESX 7.0 have no public fix, so isolation is the interim lever there.
  244  
  245  ## Update — 2026-11-29T14:46:55Z   … unchanged since 0a54ccab45c2fc1658d5dd68a29500d2a53afa97, 68 words, lines 245-248
  249  ## Update — 2026-12-16T04:42:42Z   … unchanged since 0a54ccab45c2fc1658d5dd68a29500d2a53afa97, 295 words, lines 249-256
  257  ## Update — 2026-12-17T04:45:31Z   … unchanged since 0a54ccab45c2fc1658d5dd68a29500d2a53afa97, 314 words, lines 257-260
  261  ## Update — 2026-12-20T15:44:06Z   … unchanged since 0a54ccab45c2fc1658d5dd68a29500d2a53afa97, 132 words, lines 261-264
  265  ## Update — 2026-12-31T04:34:42Z
  266  
  267  CISA added CVE-2026-149566 to its exploited catalogue on 30 December ([CISA, 2026-12-30](https://www.cisa.gov/news-events/alerts/2026/12/30/cisa-adds-eight-known-exploited-vulnerabilities-catalog)). It is an OS command injection needing administrator privileges and network access, with no workaround, and Broadcom's advisory, which reports no exploitation, fixes it only in vCenter 9.1.2.0100, 9.0.2.0400 and 8.0 U3n ([Broadcom, 2026-12-17](https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39937)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 0a54ccab45c2fc1658d5dd68a29500d2a53afa97: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -5 +5 @@ title: "VMSA-2026-0011, VMware vCenter CVE-2026-123903 Directory Service authent
headline: [-"vCenter-]{+"vCenter:+} CVE-2026-123903[-auth bypass is on CISA KEV-] and {+CVE-2026-149566 are listed as+} exploited; [-ESX I/O filter flaws may allow code execution"-]{+move to the VMSA-2026-0012 builds"+}
@@ -7,8 +7,5 @@ summary: >
  CISA [-added-]{+lists+} vCenter [-CVE-2026-123903, the second Directory Service authentication bypass after-]
[-  CVE-2026-123890 (CVSS 3.1 9.8), to its KEV catalogue on 2026-12-15.-]{+CVE-2026-123903 (authentication bypass, CVSS 9.8) as exploited, and since+}
{+  30 December 2026 also CVE-2026-149566, a command injection needing an administrator.+} Hive Pro
  reported[-on-]
[-  2026-12-10 that-] an AI-assisted actor [-used a public proof of concept against-]{+exploiting+} an unpatched[-internet-facing-] vCenter in [-Japan, created an administrator and extracted the SAML signing and-]
[-  Kerberos master keys. vCenter 9.1.2, 9.0.2.0300 and 8.0 U3m fix it, as do-]{+Japan.+} VMSA-2026-0012's[-vCenter-] 9.1.2.0100,
  9.0.2.0400 and 8.0 [-U3n, needed for three further flaws; VMSA-2026-0011's-]{+U3n fix both; the+} ESX I/O filter flaws CVE-2026-123910 and CVE-2026-123911 [-(9.8 each)-]{+(9.8)+}
  may [-let an attacker with network access-]
[-  execute-]{+allow+} code {+execution+} on the host.
@@ -16 +13 @@ discovered_at: "2026-11-25T04:41:00Z"
updated_at: [-"2026-12-20T15:44:06Z"-]{+"2026-12-31T04:34:42Z"+}
@@ -21 +18 @@ immediate_action:
  title: [-"Patch-]{+"Update+} vCenter [-CVE-2026-123903-]{+to the VMSA-2026-0012 builds+} and check SSO for a planted administrator today"
@@ -23 +20,3 @@ immediate_action:
[-CISA lists the vCenter Directory Service authentication bypass CVE-2026-123903 as exploited, and Hive Pro reports an intruder who used it to create an SSO administrator and extract the SAML signing key.-]    Update {+every+} vCenter to 9.1.2.0100, 9.0.2.0400 or 8.0 U3n, [-the VMSA-2026-0012 builds that also carry this fix,-]{+which fix both exploited flaws, CVE-2026-123903+}
    and [-take vCenter's-]{+CVE-2026-149566. Take its+} directory, management and web ports off untrusted [-networks. Review the-]{+networks and check+} SSO
    [-administrator groups-]{+administrators+} for [-accounts nobody approved, and rotate the STS signing certificate and key if vCenter was reachable before the update.-]{+planted accounts.+}
@@ -82 +81 @@ cves:
    status: [-[patch-available]-]{+[exploited, cisa-kev, patch-available]+}
@@ -146,0 +146,4 @@ sources:
  {+- url: "https://www.cisa.gov/news-events/alerts/2026/12/30/cisa-adds-eight-known-exploited-vulnerabilities-catalog"+}
{+    publisher: "CISA"+}
{+    date: "2026-12-30"+}
{+    role: corroborating+}
@@ -157,0 +161,3 @@ evidence:
  {+- quote: "Broadcom VMware vCenter OS Command Injection Vulnerability"+}
{+    publisher: "CISA"+}
{+    source_url: "https://www.cisa.gov/news-events/alerts/2026/12/30/cisa-adds-eight-known-exploited-vulnerabilities-catalog"+}
@@ -168,0 +175,5 @@ classification:
{+rule_admission:+}
{+  ids: ["due-dfe17f9e"]+}
{+  rule: "exploited-in-a-well-known-product"+}
{+  family: "virtualization"+}
{+  computed_at: "2026-12-31T03:56:06Z"+}
@@ -171 +182 @@ actions:
  - "Update every vCenter below[-9.1.2, 9.0.2.0300 or 8.0 U3m now, preferably to-] 9.1.2.0100, 9.0.2.0400 or 8.0 [-U3n, the VMSA-2026-0012-]{+U3n now, November+} builds [-that also carry these fixes,-]{+included,+} and block vCenter's LDAP, directory RPC, appliance management, SSH and web ports from untrusted networks, because CISA lists CVE-2026-123903 {+and CVE-2026-149566+} as exploited and Broadcom lists no workaround."
@@ -211,0 +223,9 @@ updates:
  {+- at: "2026-12-31T04:34:42Z"+}
{+    run_id: 2026-12-31T0355Z-intel+}
{+    type: update+}
{+    change:+}
{+      kind: exploited+}
{+      line: "CVE-2026-149566 is now listed as exploited. November vCenter builds stay vulnerable: update to 9.1.2.0100, 9.0.2.0400 or 8.0 U3n."+}
{+    summary: >+}
{+      CISA added CVE-2026-149566 to its exploited catalogue on 30 December.+}
{+    fields: [actions, cves, evidence, headline, immediate_action, rule_admission, sources, summary]+}
@@ -243,0 +264,4 @@ Broadcom's VMSA-2026-0012 of 2026-12-17 fixes three further vCenter flaws, CVE-2

{+## Update — 2026-12-31T04:34:42Z+}

{+CISA added CVE-2026-149566 to its exploited catalogue on 30 December ([CISA, 2026-12-30](https://www.cisa.gov/news-events/alerts/2026/12/30/cisa-adds-eight-known-exploited-vulnerabilities-catalog)). … (46 words, whole in the current state above) … fixes it only in vCenter 9.1.2.0100, 9.0.2.0400 and 8.0 U3n ([Broadcom, 2026-12-17](https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39937)).+}

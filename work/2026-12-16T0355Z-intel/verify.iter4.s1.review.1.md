# review entries/2026-11-25/vmsa-2026-0011-vcenter-bypass-esx-io-filter-rce.md against 29bd48b087c2e1f368deedca9c6a7c31cc1e1817 for 2026-12-16T0355Z-intel: current state and every change whole; collapsed: sources 5/10, evidence 0/2, updates 1/2, sections 1/2 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "VMSA-2026-0011, VMware vCenter CVE-2026-123903 Directory Service authentication bypass (CVSS 9.8), listed by CISA as exploited, and two ESX flaws (9.8)"
    5  headline: "vCenter CVE-2026-123903 auth bypass is on CISA KEV and exploited; ESX I/O filter flaws may allow code execution"
    6  summary: >
    7    CISA added vCenter CVE-2026-123903, the second Directory Service authentication bypass after CVE-2026-123890 (CVSS 3.1 9.8, no workaround), to its Known Exploited Vulnerabilities catalogue on 2026-12-15. Hive Pro reported on 2026-12-10 that an unattributed, AI-assisted actor used a public proof of concept against an unpatched internet-facing vCenter in Japan, created an administrator and extracted the SAML signing key and the Kerberos master key. vCenter 9.1.2, 9.0.2.0300 and 8.0 U3m fix it; the advisory also fixes ESX I/O filter flaws CVE-2026-123910 and CVE-2026-123911 (9.8 each) that may let an attacker with network access execute code on the host.
    8  discovered_at: "2026-11-25T04:41:00Z"
    9  updated_at: "2026-12-16T04:42:42Z"
   10  event_date: "2026-11-24"
   11  run_id: 2026-11-25T0356Z-intel
   12  priority: critical
   13  immediate_action:
   14    title: "Patch vCenter CVE-2026-123903 and check SSO for a planted administrator today"
   15    action: >
   16      CISA lists the vCenter Directory Service authentication bypass CVE-2026-123903 as exploited, and Hive Pro reports an intruder who used it to create an SSO administrator and extract the SAML signing key. Update vCenter to 9.1.2, 9.0.2.0300 or 8.0 U3m (a 9.x vCenter on the earlier advisory's build is still affected) and take vCenter's directory, management and web ports off untrusted networks. Review the SSO administrator groups for accounts nobody approved, and rotate the STS signing certificate and key if vCenter was reachable before the update.
   17  tags: [vulnerabilities, auth-bypass, rce, pre-auth, actively-exploited, cisa-kev, patch-available, poc-public]
   18  regions: [global]
   19  sectors: [technology]
   20  entities: [product:vmware-vcenter-server, product:vmware-esxi, product:vmware-workstation, product:vmware-fusion, product:vmware-cloud-foundation]
   21  techniques: [T1190, T1611, T1136, T1552.004, T1110.002]
   22  affected_products: ["VMware vCenter Server", "VMware ESX", "VMware Workstation", "VMware Fusion", "VMware Cloud Foundation"]
   23  cves:
   24    - id: CVE-2026-123903
   25      cvss: "9.8"
   26      epss: null
   27      type: auth-bypass
   28      vector: zero-click
   29      auth: pre-auth
   30      status: [exploited, cisa-kev, poc-public, patch-available]
   31      affected: "vCenter 9.1.x before 9.1.2, 9.0.x before 9.0.2.0300, 8.0 before 8.0 U3m, 7.0, VCF 5.x before 5.2.5"
   32      fixed: "9.1.2, 9.0.2.0300, 8.0 U3m, VCF 5.2.5 (KB88287); 7.0 has no public fix"
   33    - id: CVE-2026-123910
   34      cvss: "9.8"
   35      epss: null
   36      type: memory-corruption
   37      vector: zero-click
   38      auth: pre-auth
   39      status: [patch-available]
   40      affected: "ESX 9.1.x before ESXi-9.1.2.0-25946735, 9.0.x before ESXi-9.0.2.0200-25953133, 8.0 before ESXi80U3m-25926933, 7.0, VCF 5.x before 5.2.5"
   41      fixed: "ESXi-9.1.2.0-25946735, ESXi-9.0.2.0200-25953133, ESXi80U3m-25926933, VCF 5.2.5; 7.0 has no public fix"
   42    - id: CVE-2026-123911
   43      cvss: "9.8"
   44      epss: null
   45      type: memory-corruption
   46      vector: zero-click
   47      auth: pre-auth
   48      status: [patch-available]
   49      affected: "ESX 9.1.x before ESXi-9.1.2.0-25946735, 9.0.x before ESXi-9.0.2.0200-25953133, 8.0 before ESXi80U3m-25926933, 7.0, VCF 5.x before 5.2.5"
   50      fixed: "ESXi-9.1.2.0-25946735, ESXi-9.0.2.0200-25953133, ESXi80U3m-25926933, VCF 5.2.5; 7.0 has no public fix"
   51    - id: CVE-2026-123912
   52      cvss: "9.3"
   53      epss: null
   54      type: memory-corruption
   55      vector: local
   56      auth: admin-required
   57      status: [patch-available]
   58      affected: "Workstation 25H2, Fusion 25H2 and the ESX builds above"
   59      fixed: "Workstation and Fusion 26H1u1; ESX as above"
   60  sources:
        … 4 sources record(s) unchanged since 29bd48b087c2e1f368deedca9c6a7c31cc1e1817, lines 61-76
   77    - url: "https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-1/release-notes/vmware-cloud-foundation-9-1-2-0-release-notes/vcenter-9-1-2-0-release-notes.html"
   78      publisher: "Broadcom (vCenter 9.1.2.0 release notes)"
   79      date: "2026-12-14"
   80      role: corroborating
   81    - url: "https://techdocs.broadcom.com/us/en/vmware-cis/vsphere/vsphere/8-0/release-notes/vcenter-server-update-and-patch-release-notes/vsphere-vcenter-server-80u3m-release-notes.html"
   82      publisher: "Broadcom (vCenter 8.0 U3m release notes)"
   83      date: "2026-12-08"
   84      role: corroborating
   85    - url: "https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-0/release-notes/patch-releases-9-0-0-x/vsphere/vcenter/vcenter-9-0-2-0300-release-notes.html"
   86      publisher: "Broadcom (vCenter 9.0.2.0300 release notes)"
   87      date: "2026-12-14"
   88      role: corroborating
        … 1 sources record(s) unchanged since 29bd48b087c2e1f368deedca9c6a7c31cc1e1817, lines 89-92
   93    - url: "https://www.hivepro.com/threat-advisory/ai-driven-actor-hijacks-vcenter-sso-via-cve-2026-123903"
   94      publisher: "Hive Pro (threat advisory)"
   95      date: "2026-12-10"
   96      role: corroborating
   97    - url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
   98      publisher: "CISA Known Exploited Vulnerabilities catalogue"
   99      date: "2026-12-15"
  100      role: corroborating
  101  closed_sources: []
  102  evidence:
  103    - quote: "An unattributed, AI-assisted threat actor weaponized CVE-2026-123903"
  104      publisher: "Hive Pro"
  105      source_url: "https://www.hivepro.com/threat-advisory/ai-driven-actor-hijacks-vcenter-sso-via-cve-2026-123903"
  106    - quote: "Broadcom VMware vCenter Server Improper Authentication Vulnerability"
  107      publisher: "CISA Known Exploited Vulnerabilities catalogue"
  108      source_url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
  109  verification: multi-source
  110  sourcing_note: "Broadcom is the vendor; CISA lists the flaw as exploited, and the exploitation details rest on Hive Pro's advisory alone, which does not say how it obtained them and names no victim beyond the target country, Japan. Where Broadcom's release notes and response matrices disagree on which CVEs a build resolves, the advisory's response matrices are the vendor's stated source of truth."
  111  confidence: high
  112  references:
  113    - 2026-11-20/vmware-vcenter-cve-2026-123890-auth-bypass-exploited-gtig
  114  deep_dive: false
  115  deep_dive_category: null
  116  org_triage: null
  117  classification:
  118    reliability: A
  119    credibility: 2
  120  watchlist_hit: false
  121  actions:
  122    - "Update every vCenter to 9.1.2, 9.0.2.0300 or 8.0 U3m now, including 9.x vCenters already on 9.1.1.0200 or 9.0.2.0200, and block vCenter's LDAP, directory RPC, appliance management, SSH and web ports from untrusted networks, because CISA lists CVE-2026-123903 as exploited and Broadcom lists no workaround."
  123    - "On every vCenter that was reachable from an untrusted network before the update, review the SSO Administrators, SystemConfiguration.Administrators, LicenseService.Administrators and BashShellAdministrators groups for accounts nobody approved, rotate the STS signing certificate and key, and reset vCenter and ESX credentials, because Hive Pro reports an intruder who created an administrator, extracted the SAML signing key and harvested password verifiers, and patching removes none of it."
  124    - "Update every ESX host to ESXi-9.1.2.0-25946735, ESXi-9.0.2.0200-25953133 or ESXi80U3m-25926933 and, on ESX 8.x hosts that must wait, restrict TCP 9080 on the host firewall to the vCenter Server address as KB463535 describes, because CVE-2026-123910 and CVE-2026-123911 may let an attacker with network access execute code on the host and the restriction resolves only a small portion of the advisory's issues."
  125  updates:
  126  … 2026-11-29T14:46:55Z update: Rapid7 validated a public proof of concept for the vCenter Directory Service bypass CVE-2026-123903, reachable over LDAP, and reports no exploitation; the vCenter update joins the action list, including 9.x vCenters already on the earlier advisory's builds.
  134    - at: "2026-12-16T04:42:42Z"
  135      run_id: 2026-12-16T0355Z-intel
  136      type: update
  137      summary: >
  138        CISA added the vCenter Directory Service authentication bypass CVE-2026-123903 to its Known
  139        Exploited Vulnerabilities catalogue on 2026-12-15, and Hive Pro reports an unattributed, AI-assisted
  140        actor used it with a public proof of concept against an unpatched internet-facing vCenter in Japan,
  141        creating an administrator and extracting the SAML signing key. Hive Pro advises rotating the STS
  142        signing key and notes that patching does not remove planted accounts. As read on 2026-12-16, Broadcom's release notes for vCenter 9.0.2.0300 list the flaw among those resolved, while the 9.1.2 and 8.0 U3m notes do not.
  143      fields: [actions, body, cves, evidence, headline, immediate_action, priority, sources, sourcing_note, summary, tags, techniques, title, verification]
  144  migrated_from: null
  145  ---
  146  
  147  Broadcom's VMSA-2026-0011 of 2026-11-24 fixes 23 flaws across vCenter, ESX, Workstation, Fusion, VMware Tools and Avi Load Balancer, rated Critical, and Broadcom's questions and answers treat the critical issues as an emergency change ([Broadcom, 2026-11-24](https://github.com/vmware/vcf-security-and-compliance-guidelines/blob/main/security-advisories/vmsa-2026-0011/README.md)). CVE-2026-123903 is an authentication bypass in vCenter's VMware Directory Service, CVSS 3.1 9.8, reachable with network access to vCenter and no credentials, with no workaround; Broadcom calls it distinct from CVE-2026-123890 in the same component ([Broadcom, 2026-11-24](https://github.com/vmware/vcf-security-and-compliance-guidelines/blob/main/security-advisories/vmsa-2026-0011/README.md); [Broadcom, 2026-11-24](https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39626)). CVE-2026-123910 (heap out-of-bounds write) and CVE-2026-123911 (use-after-free) are flaws in the ESX I/O filter service, each 9.8 with network access to the host, and CVE-2026-123912 is an out-of-bounds write in the XHCI USB controller that may let an administrator inside a virtual machine execute code as the VMX process, CVSS 9.3 in Workstation and Fusion and 8.4 in ESX, where the questions and answers say 8.5 ([Broadcom, 2026-11-24](https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39626); [Broadcom, 2026-11-24](https://github.com/vmware/vcf-security-and-compliance-guidelines/blob/main/security-advisories/vmsa-2026-0011/README.md)).
  148  
  149  Fixed builds: vCenter 9.1.2, 9.0.2.0300 and 8.0 U3m, VMware Cloud Foundation 5.x through 5.2.5 (KB88287), with no public fix for vCenter 7.0 or ESX 7.0; ESX ESXi-9.1.2.0-25946735, ESXi-9.0.2.0200-25953133 and ESXi80U3m-25926933; Workstation and Fusion 26H1u1 ([Broadcom, 2026-11-24](https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39626)). Broadcom says 8.0 U3m from the earlier advisory needs no further vCenter update but 9.1.x does, and for 9.0.x tells customers to compare their version with the advisory's fixed version ([Broadcom, 2026-11-24](https://github.com/vmware/vcf-security-and-compliance-guidelines/blob/main/security-advisories/vmsa-2026-0011/README.md)); VMSA-2026-0009 lists 9.1.1.0200 and 9.0.2.0200 for CVE-2026-123890, both earlier than these fixes ([Broadcom, 2026-11-19](https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39495)). For ESX 8.x only, KB463535 restricts TCP 9080, where the I/O filter service listens, to the vCenter address; Broadcom says limiting access to the service resolves only a small portion of the issues in the advisory and may affect cluster operation ([Broadcom, 2026-11-24](https://knowledge.broadcom.com/external/article/463535/manual-interim-workaround-for-cve2026123.html); [Broadcom, 2026-11-24](https://github.com/vmware/vcf-security-and-compliance-guidelines/blob/main/security-advisories/vmsa-2026-0011/README.md)). CISA added CVE-2026-123903 to its Known Exploited Vulnerabilities catalogue on 2026-12-15 ([CISA, 2026-12-15](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json)), and Hive Pro reported on 2026-12-10 that an unattributed, AI-assisted actor used a public proof of concept against an unpatched internet-facing vCenter appliance in Japan five days after Broadcom's disclosure ([Hive Pro, 2026-12-10](https://www.hivepro.com/threat-advisory/ai-driven-actor-hijacks-vcenter-sso-via-cve-2026-123903)).
  150  
  151  **Exposure:** any vCenter Server reachable over the network, with the build shown in the appliance's version summary, and any ESX host whose I/O filter service port is reachable; on ESX 8.x that service listens on TCP 9080 and KB463535 says only vCenter should reach it.
  152  
  153  **Detection:** Broadcom publishes no indicators. Hive Pro's pattern to hunt in directory and LDAP logs: a failed SASL SRP bind for a privileged identity followed by directory writes, group changes or large subtree searches, and reads of the directory's signing-key, Kerberos-key and SRP-secret attributes; a planted administrator logs in with its own password, so its access outlives the patch ([Hive Pro, 2026-12-10](https://www.hivepro.com/threat-advisory/ai-driven-actor-hijacks-vcenter-sso-via-cve-2026-123903)). Flows to TCP 9080 on ESX hosts from any address other than the vCenter Server are outside the pattern KB463535 describes.
  154  
  155  **Defender takeaway:** treat it as an emergency: move vCenter and ESX to the builds above, re-patch any 9.x vCenter that stopped at the earlier advisory's build, and keep management and directory ports off untrusted networks. On any vCenter that was reachable before patching, assume the SAML signing key may be stolen, rotate it and review the SSO administrator groups, because patching removes neither a planted account nor a stolen key ([Hive Pro, 2026-12-10](https://www.hivepro.com/threat-advisory/ai-driven-actor-hijacks-vcenter-sso-via-cve-2026-123903)). vCenter 7.0 and ESX 7.0 have no public fix and Broadcom directs extended-support customers to its support, so isolation is the interim lever there.
  156  
  157  ## Update — 2026-11-29T14:46:55Z   … unchanged since 29bd48b087c2e1f368deedca9c6a7c31cc1e1817, 70 words, lines 157-160
  161  ## Update — 2026-12-16T04:42:42Z
  162  
  163  CISA added CVE-2026-123903 to its Known Exploited Vulnerabilities catalogue on 2026-12-15 ([CISA, 2026-12-15](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json)). Hive Pro's advisory of 2026-12-10 reports that an unattributed, AI-assisted actor used a public proof of concept against an unpatched internet-facing vCenter appliance in Japan five days after Broadcom's disclosure ([Hive Pro, 2026-12-10](https://www.hivepro.com/threat-advisory/ai-driven-actor-hijacks-vcenter-sso-via-cve-2026-123903)). By Hive Pro's account the exploit claims the SSO administrator identity in a SASL SRP bind and sends a deliberately invalid proof of 20 zero bytes; the server rejects the bind but never clears the claimed identity, so every later LDAP request on that TCP session runs with full administrator rights ([Hive Pro, 2026-12-10](https://www.hivepro.com/threat-advisory/ai-driven-actor-hijacks-vcenter-sso-via-cve-2026-123903)).
  164  
  165  On that session the actor created a directory user named to look like a service account, added it to the Administrators group and logged in with its own password, dumped more than 1,500 SSO directory entries within 69 seconds, extracted the STS SAML signing private key and the Kerberos master key, and harvested the SRP password verifiers of 28 accounts ([Hive Pro, 2026-12-10](https://www.hivepro.com/threat-advisory/ai-driven-actor-hijacks-vcenter-sso-via-cve-2026-123903)). Hive Pro says offline cracking recovered no passwords, that a Golden SAML plan was drafted but no forgery was seen, and that attempts to turn directory control into access through the vSphere Client, REST API, appliance management interface and SSH failed ([Hive Pro, 2026-12-10](https://www.hivepro.com/threat-advisory/ai-driven-actor-hijacks-vcenter-sso-via-cve-2026-123903)). It advises rotating the STS signing certificate and key where vCenter was exposed before the fix, resetting vCenter and ESX credentials, and notes that patching does not remove planted accounts ([Hive Pro, 2026-12-10](https://www.hivepro.com/threat-advisory/ai-driven-actor-hijacks-vcenter-sso-via-cve-2026-123903)). CISA's listing names no victim, actor, technique or key theft and describes administrator creation only as a possible outcome.
  166  
  167  As read on 2026-12-16, Broadcom's release notes agree with the advisory for vCenter 9.0.2.0300, which lists CVE-2026-123903 among the flaws it resolves ([Broadcom, 2026-12-14](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-0/release-notes/patch-releases-9-0-0-x/vsphere/vcenter/vcenter-9-0-2-0300-release-notes.html)). The 9.1.2 notes list four other vCenter flaws and not this bypass ([Broadcom, 2026-12-14](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-1/release-notes/vmware-cloud-foundation-9-1-2-0-release-notes/vcenter-9-1-2-0-release-notes.html)) and the 8.0 U3m notes only CVE-2026-123890 ([Broadcom, 2026-12-08](https://techdocs.broadcom.com/us/en/vmware-cis/vsphere/vsphere/8-0/release-notes/vcenter-server-update-and-patch-release-notes/vsphere-vcenter-server-80u3m-release-notes.html)), so the advisory, not the release notes, is the list to patch against for those builds.

## This fire's changes, word by word (git diff -U0 --word-diff=plain 29bd48b087c2e1f368deedca9c6a7c31cc1e1817: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -4,2 +4,2 @@ kind: vulnerability
title: "VMSA-2026-0011, VMware vCenter [-and ESX: a second-]{+CVE-2026-123903+} Directory Service authentication bypass [-in vCenter (CVE-2026-123903)-]{+(CVSS 9.8), listed by CISA as exploited,+} and two[-I/O filter service flaws in-] ESX [-that give code execution from network access (CVE-2026-123910, CVE-2026-123911), all CVSS 3.1 9.8; no workaround for vCenter, fixed in vCenter 9.1.2, 9.0.2.0300 and 8.0 U3m, no exploitation reported"-]{+flaws (9.8)"+}
headline: [-"Broadcom VMSA-2026-0011: second vCenter-]{+"vCenter CVE-2026-123903+} auth bypass {+is on CISA KEV+} and {+exploited;+} ESX I/O filter [-RCE, all 9.8; the earlier fix does not cover 9.x"-]{+flaws may allow code execution"+}
@@ -7 +7 @@ summary: >
  [-Broadcom's VMSA-2026-0011 of 2026-11-24 fixes 23 flaws, among them-]{+CISA added vCenter+} CVE-2026-123903, [-a-]{+the+} second[-authentication bypass in vCenter's-] Directory Service [-that needs only network access-]{+authentication bypass after CVE-2026-123890+} (CVSS 3.1 9.8, no workaround), {+to its Known Exploited Vulnerabilities catalogue on 2026-12-15. Hive Pro reported on 2026-12-10 that an unattributed, AI-assisted actor used a public proof of concept against an unpatched internet-facing vCenter in Japan, created an administrator+} and [-CVE-2026-123910-]{+extracted the SAML signing key+} and [-CVE-2026-123911, I/O filter service flaws in ESX that give code execution from network access (9.8 each).-]{+the Kerberos master key.+} vCenter 9.1.2, 9.0.2.0300 and 8.0 U3m fix {+it;+} the [-vCenter flaw, so a 9.x vCenter already on the build that fixed the exploited CVE-2026-123890 (9.1.1.0200 or 9.0.2.0200) is still affected. Rapid7 has validated a public proof of concept for CVE-2026-123903, which is reachable over LDAP,-]{+advisory also fixes ESX I/O filter flaws CVE-2026-123910+} and [-reports no exploitation; no source reports exploitation of-]{+CVE-2026-123911 (9.8 each) that may let an attacker with network access execute code on+} the [-other flaws.-]{+host.+}
@@ -9 +9 @@ discovered_at: "2026-11-25T04:41:00Z"
updated_at: [-"2026-11-29T14:46:55Z"-]{+"2026-12-16T04:42:42Z"+}
@@ -12,3 +12,6 @@ run_id: 2026-11-25T0356Z-intel
priority: [-high-]{+critical+}
immediate_action:
  [-null-]{+title: "Patch vCenter CVE-2026-123903 and check SSO for a planted administrator today"+}
{+  action: >+}
{+CISA lists the vCenter Directory Service authentication bypass CVE-2026-123903 as exploited, and … (85 words, whole in the current state above) … STS signing certificate and key if vCenter was reachable before the update.+}
tags: [vulnerabilities, auth-bypass, rce, pre-auth, {+actively-exploited, cisa-kev,+} patch-available, poc-public]
@@ -18 +21 @@ entities: [product:vmware-vcenter-server, product:vmware-esxi, product:vmware-wo
techniques: [T1190, [-T1611]-]{+T1611, T1136, T1552.004, T1110.002]+}
@@ -27 +30 @@ cves:
    status: [-[poc-public,-]{+[exploited, cisa-kev, poc-public,+} patch-available]
@@ -76 +79 @@ sources:
    date: [-"2026-11-24"-]{+"2026-12-14"+}
@@ -80 +83 @@ sources:
    date: [-"2026-11-19"-]{+"2026-12-08"+}
@@ -84 +87 @@ sources:
    date: [-"2026-11-24"-]{+"2026-12-14"+}
@@ -89,0 +93,8 @@ sources:
  {+- url: "https://www.hivepro.com/threat-advisory/ai-driven-actor-hijacks-vcenter-sso-via-cve-2026-123903"+}
{+    publisher: "Hive Pro (threat advisory)"+}
{+    date: "2026-12-10"+}
{+    role: corroborating+}
{+  - url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"+}
{+    publisher: "CISA Known Exploited Vulnerabilities catalogue"+}
{+    date: "2026-12-15"+}
{+    role: corroborating+}
@@ -91,3 +102,9 @@ closed_sources: []
evidence:
  [-[]-]{+- quote: "An unattributed, AI-assisted threat actor weaponized CVE-2026-123903"+}
{+    publisher: "Hive Pro"+}
{+    source_url: "https://www.hivepro.com/threat-advisory/ai-driven-actor-hijacks-vcenter-sso-via-cve-2026-123903"+}
{+  - quote: "Broadcom VMware vCenter Server Improper Authentication Vulnerability"+}
{+    publisher: "CISA Known Exploited Vulnerabilities catalogue"+}
{+    source_url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"+}
verification: [-single-source-]{+multi-source+}
sourcing_note: "Broadcom is the [-vendor-]{+vendor; CISA lists the flaw as exploited,+} and the [-only source; CVE records for these ids were not yet published-]{+exploitation details rest+} on [-2026-11-25, so scores, versions-]{+Hive Pro's advisory alone, which does not say how it obtained them+} and [-prerequisites come from-]{+names no victim beyond+} the [-advisory's response matrices. The advisory's-]{+target country, Japan. Where Broadcom's+} release notes [-disagree with its-]{+and response+} matrices {+disagree+} on which CVEs [-some builds resolve;-]{+a build resolves,+} the {+advisory's response+} matrices[-and the questions and answers-] are the vendor's stated source of truth."
@@ -105,2 +122,3 @@ actions:
  - "Update every vCenter to 9.1.2, 9.0.2.0300 or 8.0 [-U3m,-]{+U3m now,+} including 9.x vCenters already [-patched for CVE-2026-123890 at-]{+on+} 9.1.1.0200 or 9.0.2.0200, {+and block vCenter's LDAP, directory RPC, appliance management, SSH and web ports from untrusted networks,+} because [-Rapid7 has validated a public proof of concept for the Directory Service bypass-]{+CISA lists+} CVE-2026-123903 {+as exploited+} and Broadcom lists no workaround."
  - {+"On every vCenter that was reachable from an untrusted network before the … (64 words, whole in the current state above) … signing key and harvested password verifiers, and patching removes none of it."+}
{+  -+} "Update every ESX host to ESXi-9.1.2.0-25946735, ESXi-9.0.2.0200-25953133 or ESXi80U3m-25926933 and, … vCenter Server address as KB463535 describes, because CVE-2026-123910 and CVE-2026-123911 [-give code execution from-]{+may let an attacker with+} network access {+execute code on the host+} and the restriction resolves only a small portion of the …
@@ -115,0 +134,10 @@ updates:
  {+- at: "2026-12-16T04:42:42Z"+}
{+    run_id: 2026-12-16T0355Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      CISA added the vCenter Directory Service authentication bypass CVE-2026-123903 to its Known+}
{+      Exploited Vulnerabilities catalogue on 2026-12-15, and Hive Pro reports an unattributed, AI-assisted+}
{+      actor used it with a public proof of concept against an unpatched internet-facing vCenter in Japan,+}
{+      creating an administrator and extracting the SAML signing key. Hive Pro advises rotating the STS+}
{+      signing key and notes that patching does not remove planted accounts. As read on 2026-12-16, Broadcom's release notes for vCenter 9.0.2.0300 list the flaw among those resolved, while the 9.1.2 and 8.0 U3m notes do not.+}
{+    fields: [actions, body, cves, evidence, headline, immediate_action, priority, sources, sourcing_note, summary, tags, techniques, title, verification]+}
@@ -119 +147 @@ migrated_from: null
… vCenter and no credentials, with no workaround; Broadcom calls it[-a new and-] distinct[-issue-] from[-the exploited-] CVE-2026-123890 in the same component ([Broadcom, 2026-11-24](https://github.com/vmware/vcf-security-and-compliance-guidelines/blob/main/security-advisories/vmsa-2026-0011/README.md); [Broadcom, 2026-11-24](https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39626)). CVE-2026-123910 … is an out-of-bounds write in the XHCI USB controller that [-gives code execution as the VMX process to-]{+may let+} an administrator inside a virtual [-machine,-]{+machine execute code as the VMX process,+} CVSS 9.3 in Workstation and Fusion and 8.4 in [-ESX-]{+ESX, where the questions and answers say 8.5+} ([Broadcom, [-2026-11-24](https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39626)).-]{+2026-11-24](https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39626); [Broadcom, 2026-11-24](https://github.com/vmware/vcf-security-and-compliance-guidelines/blob/main/security-advisories/vmsa-2026-0011/README.md)).+}
@@ -121 +149 @@ Broadcom's VMSA-2026-0011 of 2026-11-24 fixes 23 flaws across vCenter, ESX, Work
… and ESXi80U3m-25926933; Workstation and Fusion 26H1u1 ([Broadcom, 2026-11-24](https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39626)). Broadcom says[-a vCenter on-] 8.0 U3m from the earlier advisory needs no further {+vCenter+} update but[-vCenter-] 9.1.x does, and for 9.0.x {+tells customers to compare their version with+} the {+advisory's+} fixed version[-in the new advisory (9.0.2.0300) governs, so 9.1.1.0200 and 9.0.2.0200 do not carry the fix-] ([Broadcom, 2026-11-24](https://github.com/vmware/vcf-security-and-compliance-guidelines/blob/main/security-advisories/vmsa-2026-0011/README.md)); VMSA-2026-0009 lists [-them-]{+9.1.1.0200 and 9.0.2.0200+} for [-CVE-2026-123890-]{+CVE-2026-123890, both earlier than these fixes+} ([Broadcom, 2026-11-19](https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39495)). For ESX 8.x only, KB463535 restricts TCP 9080, … of the issues in the advisory and may affect cluster [-operation, and tells customers to apply the updates-]{+operation+} ([Broadcom, 2026-11-24](https://knowledge.broadcom.com/external/article/463535/manual-interim-workaround-for-cve2026123.html); [Broadcom, 2026-11-24](https://github.com/vmware/vcf-security-and-compliance-guidelines/blob/main/security-advisories/vmsa-2026-0011/README.md)). [-Broadcom's release notes disagree with-]{+CISA added CVE-2026-123903 to+} its [-response matrices in places: the vCenter 9.1.2 notes list only four vCenter CVEs, not the authentication bypass that the matrix says 9.1.2 fixes ([Broadcom, 2026-11-24](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-1/release-notes/vmware-cloud-foundation-9-1-2-0-release-notes/vcenter-9-1-2-0-release-notes.html)), the 8.0 U3m notes list only the earlier exploited flaw ([Broadcom, 2026-11-19](https://techdocs.broadcom.com/us/en/vmware-cis/vsphere/vsphere/8-0/release-notes/vcenter-server-update-and-patch-release-notes/vsphere-vcenter-server-80u3m-release-notes.html)) and the 9.0.2.0300 notes list ESX flaws ([Broadcom, 2026-11-24](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-0/release-notes/patch-releases-9-0-0-x/vsphere/vcenter/vcenter-9-0-2-0300-release-notes.html)), and the questions and answers score CVE-2026-123912 at 8.5 for ESX where the response matrix prints 8.4, and Broadcom names the advisory as the source of truth for affected versions and patches ([Broadcom, 2026-11-24](https://github.com/vmware/vcf-security-and-compliance-guidelines/blob/main/security-advisories/vmsa-2026-0011/README.md)). Neither the advisory nor the questions and answers say any flaw is exploited,-]{+Known Exploited Vulnerabilities catalogue on 2026-12-15 ([CISA, 2026-12-15](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json)),+} and [-no source reports it as-]{+Hive Pro reported on 2026-12-10 that an unattributed, AI-assisted actor used a public proof+} of [-2026-11-25.-]{+concept against an unpatched internet-facing vCenter appliance in Japan five days after Broadcom's disclosure ([Hive Pro, 2026-12-10](https://www.hivepro.com/threat-advisory/ai-driven-actor-hijacks-vcenter-sso-via-cve-2026-123903)).+}
@@ -125 +153 @@ Fixed builds: vCenter 9.1.2, 9.0.2.0300 and 8.0 U3m, VMware Cloud Foundation 5.x
**Detection:** Broadcom publishes no indicators. {+Hive Pro's pattern to hunt in directory and LDAP logs: a failed … (57 words, whole in the current state above) … its own password, so its access outlives the patch ([Hive Pro, 2026-12-10](https://www.hivepro.com/threat-advisory/ai-driven-actor-hijacks-vcenter-sso-via-cve-2026-123903)).+} Flows to TCP 9080 on ESX hosts from any address other than the vCenter Server are outside the pattern KB463535 [-describes, and administrator sessions or account changes on a vCenter that was reachable before patching deserve the review described for the earlier Directory Service bypass.-]{+describes.+}
@@ -127 +155 @@ Fixed builds: vCenter 9.1.2, 9.0.2.0300 and 8.0 U3m, VMware Cloud Foundation 5.x
**Defender takeaway:** treat it as [-the emergency change Broadcom describes:-]{+an emergency:+} move vCenter and ESX to the builds above, re-patch any … that stopped at the earlier advisory's build, and keep management[-interfaces-] and [-the ESX I/O filter port-]{+directory ports+} off untrusted [-networks until then;-]{+networks. On any vCenter that was reachable before patching, assume the SAML signing key may be stolen, rotate it and review the SSO administrator groups, because patching removes neither a planted account nor a stolen key ([Hive Pro, 2026-12-10](https://www.hivepro.com/threat-advisory/ai-driven-actor-hijacks-vcenter-sso-via-cve-2026-123903)).+} vCenter 7.0 and ESX 7.0 have no public fix and …
@@ -131,0 +160,8 @@ Rapid7 reports that a public proof-of-concept exploit for CVE-2026-123903 is ava

{+## Update — 2026-12-16T04:42:42Z+}

{+CISA added CVE-2026-123903 to its Known Exploited Vulnerabilities catalogue on 2026-12-15 ([CISA, … (100 words, whole in the current state above) … on that TCP session runs with full administrator rights ([Hive Pro, 2026-12-10](https://www.hivepro.com/threat-advisory/ai-driven-actor-hijacks-vcenter-sso-via-cve-2026-123903)).+}

{+On that session the actor created a directory user named to look … (159 words, whole in the current state above) … or key theft and describes administrator creation only as a possible outcome.+}

{+As read on 2026-12-16, Broadcom's release notes agree with the advisory for … (63 words, whole in the current state above) … the release notes, is the list to patch against for those builds.+}

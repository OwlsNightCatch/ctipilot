# review entries/2026-11-25/vmsa-2026-0011-vcenter-bypass-esx-io-filter-rce.md against 2e6553b57105a0f4a10dc939fc1e11dc6e61ec95 for 2026-12-17T0355Z-intel: current state and every change whole; collapsed: sources 10/11, evidence 2/3, updates 2/3, sections 2/3 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "VMSA-2026-0011, VMware vCenter CVE-2026-123903 Directory Service authentication bypass (CVSS 9.8), listed by CISA as exploited, and two ESX flaws (9.8)"
    5  headline: "vCenter CVE-2026-123903 auth bypass is on CISA KEV and exploited; ESX I/O filter flaws may allow code execution"
    6  summary: >
    7    CISA added vCenter CVE-2026-123903, the second Directory Service authentication bypass after CVE-2026-123890 (CVSS 3.1 9.8, no workaround), to its Known Exploited Vulnerabilities catalogue on 2026-12-15. Hive Pro reported on 2026-12-10 that an unattributed, AI-assisted actor used a public proof of concept against an unpatched internet-facing vCenter in Japan, created an administrator and extracted the SAML signing key and the Kerberos master key. vCenter 9.1.2, 9.0.2.0300 and 8.0 U3m fix it; the advisory also fixes ESX I/O filter flaws CVE-2026-123910 and CVE-2026-123911 (9.8 each) that may let an attacker with network access execute code on the host.
    8  discovered_at: "2026-11-25T04:41:00Z"
    9  updated_at: "2026-12-17T04:45:31Z"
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
        … 10 sources record(s) unchanged since 2e6553b57105a0f4a10dc939fc1e11dc6e61ec95, lines 61-100
  101    - url: "https://www.lupovis.io/blog/vcenter-cve-2026-123903-exploitation-before-kev"
  102      publisher: "Lupovis"
  103      date: "2026-12-16"
  104      role: corroborating
  105  closed_sources: []
  106  evidence:
        … 2 evidence record(s) unchanged since 2e6553b57105a0f4a10dc939fc1e11dc6e61ec95, lines 107-112
  113    - quote: "By 10 December we had logged 23 of these binds from 13 sources"
  114      publisher: "Lupovis"
  115      source_url: "https://www.lupovis.io/blog/vcenter-cve-2026-123903-exploitation-before-kev"
  116  verification: multi-source
  117  sourcing_note: "Broadcom is the vendor and CISA lists the flaw as exploited; the intrusion details rest on Hive Pro's advisory, which does not say how it obtained them and names no victim beyond the target country, Japan, while Lupovis's sensor telemetry names no victim either. Where Broadcom's release notes and response matrices disagree on which CVEs a build resolves, Broadcom's advisory says the versions in its response matrix are the latest available and contain all the fixes."
  118  confidence: high
  119  references:
  120    - 2026-11-20/vmware-vcenter-cve-2026-123890-auth-bypass-exploited-gtig
  121  deep_dive: false
  122  deep_dive_category: null
  123  org_triage: null
  124  classification:
  125    reliability: A
  126    credibility: 2
  127  watchlist_hit: false
  128  actions:
  129    - "Update every vCenter to 9.1.2, 9.0.2.0300 or 8.0 U3m now, including 9.x vCenters already on 9.1.1.0200 or 9.0.2.0200, and block vCenter's LDAP, directory RPC, appliance management, SSH and web ports from untrusted networks, because CISA lists CVE-2026-123903 as exploited and Broadcom lists no workaround."
  130    - "On every vCenter that was reachable from an untrusted network before the update, review the SSO Administrators, SystemConfiguration.Administrators, LicenseService.Administrators and BashShellAdministrators groups for accounts nobody approved, rotate the STS signing certificate and key, and reset vCenter and ESX credentials, because Hive Pro reports an intruder who created an administrator, extracted the SAML signing key and harvested password verifiers, and patching removes none of it."
  131    - "Update every ESX host to ESXi-9.1.2.0-25946735, ESXi-9.0.2.0200-25953133 or ESXi80U3m-25926933 and, on ESX 8.x hosts that must wait, restrict TCP 9080 on the host firewall to the vCenter Server address as KB463535 describes, because CVE-2026-123910 and CVE-2026-123911 may let an attacker with network access execute code on the host and the restriction resolves only a small portion of the advisory's issues."
  132  updates:
  133  … 2026-11-29T14:46:55Z update: Rapid7 validated a public proof of concept for the vCenter Directory Service bypass CVE-2026-123903, reachable over LDAP, and reports no exploitation; the vCenter update joins the action list, including 9.x vCenters already on the earlier advisory's builds.
  141  … 2026-12-16T04:42:42Z update: CISA added the vCenter Directory Service authentication bypass CVE-2026-123903 to its Known Exploited Vulnerabilities catalogue on 2026-12-15, and Hive Pro reports an unattributed, AI-assisted actor used it with a public proof of concept against an unpatched internet-facing vCenter in Japan, creating an administrator and extracting the SAML signing key. Hive Pro advises rotating the STS signing key and notes that patching does not remove planted accounts. As read on 2026-12-16, Broadcom's release notes for vCenter 9.0.2.0300 list the flaw among those resolved, while the 9.1.2 and 8.0 U3m notes do not.
  151    - at: "2026-12-17T04:45:31Z"
  152      run_id: 2026-12-17T0355Z-intel
  153      type: update
  154      summary: >
  155        Lupovis's sensors logged the first exploitation attempt against CVE-2026-123903 on 2026-11-27, 18
  156        days before the KEV listing, from 13 sources by 2026-12-10, and on 2026-12-16 four sources used the
  157        session the bind leaves, three of them creating SSO administrator accounts and attempting to log in
  158        within seconds.
  159      fields: [body, evidence, sources, sourcing_note]
  160  migrated_from: null
  161  ---
  162  
  163  Broadcom's VMSA-2026-0011 of 2026-11-24 fixes 23 flaws across vCenter, ESX, Workstation, Fusion, VMware Tools and Avi Load Balancer, rated Critical ([Broadcom, 2026-11-24](https://github.com/vmware/vcf-security-and-compliance-guidelines/blob/main/security-advisories/vmsa-2026-0011/README.md)). CVE-2026-123903 is an authentication bypass in vCenter's VMware Directory Service, CVSS 3.1 9.8, reachable with network access to vCenter and no credentials, with no workaround; Broadcom calls it distinct from CVE-2026-123890 in the same component ([Broadcom, 2026-11-24](https://github.com/vmware/vcf-security-and-compliance-guidelines/blob/main/security-advisories/vmsa-2026-0011/README.md); [Broadcom, 2026-11-24](https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39626)). CVE-2026-123910 and CVE-2026-123911 are 9.8 flaws in the ESX I/O filter service reachable over the network, and CVE-2026-123912 is an out-of-bounds write in the XHCI USB controller that may let an administrator inside a virtual machine execute code as the VMX process, CVSS 9.3 in Workstation and Fusion and 8.4 in ESX, where the questions and answers say 8.5 ([Broadcom, 2026-11-24](https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39626); [Broadcom, 2026-11-24](https://github.com/vmware/vcf-security-and-compliance-guidelines/blob/main/security-advisories/vmsa-2026-0011/README.md)).
  164  
  165  Fixed builds: vCenter 9.1.2, 9.0.2.0300 and 8.0 U3m, VMware Cloud Foundation 5.x through 5.2.5 (KB88287), with no public fix for vCenter 7.0 or ESX 7.0; ESX ESXi-9.1.2.0-25946735, ESXi-9.0.2.0200-25953133 and ESXi80U3m-25926933; Workstation and Fusion 26H1u1 ([Broadcom, 2026-11-24](https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39626)). Broadcom says 8.0 U3m from the earlier advisory needs no further vCenter update but 9.1.x does, and for 9.0.x tells customers to compare their version with the advisory's fixed version ([Broadcom, 2026-11-24](https://github.com/vmware/vcf-security-and-compliance-guidelines/blob/main/security-advisories/vmsa-2026-0011/README.md)); VMSA-2026-0009 lists 9.1.1.0200 and 9.0.2.0200 for CVE-2026-123890, both earlier than these fixes ([Broadcom, 2026-11-19](https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39495)). For ESX 8.x only, KB463535 restricts TCP 9080, where the I/O filter service listens, to the vCenter address; Broadcom says limiting access to the service resolves only a small portion of the issues in the advisory and may affect cluster operation ([Broadcom, 2026-11-24](https://knowledge.broadcom.com/external/article/463535/manual-interim-workaround-for-cve2026123.html); [Broadcom, 2026-11-24](https://github.com/vmware/vcf-security-and-compliance-guidelines/blob/main/security-advisories/vmsa-2026-0011/README.md)). CISA added CVE-2026-123903 to its Known Exploited Vulnerabilities catalogue on 2026-12-15 ([CISA, 2026-12-15](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json)), and Hive Pro reported on 2026-12-10 that an unattributed, AI-assisted actor used a public proof of concept against an unpatched internet-facing vCenter appliance in Japan ([Hive Pro, 2026-12-10](https://www.hivepro.com/threat-advisory/ai-driven-actor-hijacks-vcenter-sso-via-cve-2026-123903)).
  166  
  167  **Exposure:** any vCenter Server reachable over the network and any ESX host whose I/O filter service port is reachable; on ESX 8.x that service listens on TCP 9080 and KB463535 says only vCenter should reach it.
  168  
  169  **Detection:** Broadcom publishes no indicators. Hive Pro's pattern to hunt in directory and LDAP logs: a failed SASL SRP bind for a privileged identity followed by directory writes, group changes or large subtree searches, and reads of the directory's signing-key, Kerberos-key and SRP-secret attributes ([Hive Pro, 2026-12-10](https://www.hivepro.com/threat-advisory/ai-driven-actor-hijacks-vcenter-sso-via-cve-2026-123903)). Lupovis adds a network signal: an SRP bind on plain LDAP (TCP 389) from a host that is not a vCenter node is the attack itself, followed by an account created over LDAP with a non-expiring password and added to Administrators in the same second; a server reachable and unpatched after 2026-11-24 is to be treated as compromised until shown otherwise ([Lupovis, 2026-12-16](https://www.lupovis.io/blog/vcenter-cve-2026-123903-exploitation-before-kev)). Flows to TCP 9080 on ESX hosts from any address other than the vCenter Server are outside the pattern KB463535 describes.
  170  
  171  **Defender takeaway:** treat it as an emergency: move vCenter and ESX to the builds above, re-patch any 9.x vCenter that stopped at the earlier advisory's build, and keep management and directory ports off untrusted networks. On any vCenter that was reachable before patching, assume the SAML signing key may be stolen, rotate it and review the SSO administrator groups, because patching removes neither a planted account nor a stolen key ([Hive Pro, 2026-12-10](https://www.hivepro.com/threat-advisory/ai-driven-actor-hijacks-vcenter-sso-via-cve-2026-123903)). vCenter 7.0 and ESX 7.0 have no public fix, so isolation is the interim lever there.
  172  
  173  ## Update — 2026-11-29T14:46:55Z   … unchanged since 2e6553b57105a0f4a10dc939fc1e11dc6e61ec95, 70 words, lines 173-176
  177  ## Update — 2026-12-16T04:42:42Z   … unchanged since 2e6553b57105a0f4a10dc939fc1e11dc6e61ec95, 322 words, lines 177-184
  185  ## Update — 2026-12-17T04:45:31Z
  186  
  187  Lupovis reports that its sensors logged the first exploitation attempt against CVE-2026-123903 at 00:11 UTC on 2026-11-27, 18 days before the KEV listing: an LDAP bind claiming to be the vCenter administrator that matches the first step of the public proof of concept. By 2026-12-10 it had logged 23 such binds from 13 sources, and some of the same sources were trying the earlier Directory Service bug CVE-2026-123890 within hours ([Lupovis, 2026-12-16](https://www.lupovis.io/blog/vcenter-cve-2026-123903-exploitation-before-kev)). On 2026-12-16, between 12:35 and 14:20 UTC, four sources got past the bind on its sensors, ignored the error it returned and kept using the session: they checked the Administrators group, and three of them created a user account with a non-expiring password, added it to that group in the same second and tried to log in with it within one to two seconds through the REST, older REST, SOAP and LDAP interfaces, under three seconds from first bind to a login attempt as the new administrator ([Lupovis, 2026-12-16](https://www.lupovis.io/blog/vcenter-cve-2026-123903-exploitation-before-kev)). Two of them then spent about an hour changing one variable at a time (the password, how it was written, the user-name format, the login endpoint) when the new accounts would not log in, and one source requested the virtual machine inventory. The three account-creating sources shared a password shape and an account-naming pattern, which Lupovis reads as one operator or several sharing a tool. The telemetry comes from Lupovis's sensors and names no victim, so it shows the timing and the playbook of the exploitation; Lupovis names an unpatched vCenter reachable on the LDAP port 389 as what the sequence needs ([Lupovis, 2026-12-16](https://www.lupovis.io/blog/vcenter-cve-2026-123903-exploitation-before-kev)). Its hunting guidance adds that ordinary clients do not bind with SRP on plain LDAP, that writes to the SRP-secret attribute and LDAP Password Modify operations from hosts that are not vCenter nodes are among its new indicators, and that a server reachable and unpatched after 2026-11-24 should be treated as compromised until shown otherwise ([Lupovis, 2026-12-16](https://www.lupovis.io/blog/vcenter-cve-2026-123903-exploitation-before-kev)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 2e6553b57105a0f4a10dc939fc1e11dc6e61ec95: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -9 +9 @@ discovered_at: "2026-11-25T04:41:00Z"
updated_at: [-"2026-12-16T04:42:42Z"-]{+"2026-12-17T04:45:31Z"+}
@@ -100,0 +101,4 @@ sources:
  {+- url: "https://www.lupovis.io/blog/vcenter-cve-2026-123903-exploitation-before-kev"+}
{+    publisher: "Lupovis"+}
{+    date: "2026-12-16"+}
{+    role: corroborating+}
@@ -108,0 +113,3 @@ evidence:
  {+- quote: "By 10 December we had logged 23 of these binds from 13 sources"+}
{+    publisher: "Lupovis"+}
{+    source_url: "https://www.lupovis.io/blog/vcenter-cve-2026-123903-exploitation-before-kev"+}
@@ -110 +117 @@ verification: multi-source
sourcing_note: "Broadcom is the [-vendor;-]{+vendor and+} CISA lists the flaw as [-exploited, and-]{+exploited;+} the [-exploitation-]{+intrusion+} details rest on Hive Pro's [-advisory alone,-]{+advisory,+} which does not say how it obtained them and names no victim beyond the target country, [-Japan.-]{+Japan, while Lupovis's sensor telemetry names no victim either.+} Where Broadcom's release notes and response matrices disagree on which CVEs a build resolves, {+Broadcom's advisory says+} the [-advisory's-]{+versions in its+} response [-matrices-]{+matrix+} are the [-vendor's stated source of truth."-]{+latest available and contain all the fixes."+}
@@ -143,0 +151,9 @@ updates:
  {+- at: "2026-12-17T04:45:31Z"+}
{+    run_id: 2026-12-17T0355Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      Lupovis's sensors logged the first exploitation attempt against CVE-2026-123903 on 2026-11-27, 18+}
{+      days before the KEV listing, from 13 sources by 2026-12-10, and on 2026-12-16 four sources used the+}
{+      session the bind leaves, three of them creating SSO administrator accounts and attempting to log in+}
{+      within seconds.+}
{+    fields: [body, evidence, sources, sourcing_note]+}
@@ -147 +163 @@ migrated_from: null
… ESX, Workstation, Fusion, VMware Tools and Avi Load Balancer, rated [-Critical, and Broadcom's questions and answers treat the critical issues as an emergency change-]{+Critical+} ([Broadcom, 2026-11-24](https://github.com/vmware/vcf-security-and-compliance-guidelines/blob/main/security-advisories/vmsa-2026-0011/README.md)). CVE-2026-123903 is an authentication bypass in vCenter's VMware … CVE-2026-123890 in the same component ([Broadcom, 2026-11-24](https://github.com/vmware/vcf-security-and-compliance-guidelines/blob/main/security-advisories/vmsa-2026-0011/README.md); [Broadcom, 2026-11-24](https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39626)). CVE-2026-123910[-(heap out-of-bounds write)-] and CVE-2026-123911[-(use-after-free)-] are {+9.8+} flaws in the ESX I/O filter [-service, each 9.8 with network access to-]{+service reachable over+} the [-host,-]{+network,+} and CVE-2026-123912 is an out-of-bounds write in the XHCI USB …
@@ -149 +165 @@ Broadcom's VMSA-2026-0011 of 2026-11-24 fixes 23 flaws across vCenter, ESX, Work
… of concept against an unpatched internet-facing vCenter appliance in Japan[-five days after Broadcom's disclosure-] ([Hive Pro, 2026-12-10](https://www.hivepro.com/threat-advisory/ai-driven-actor-hijacks-vcenter-sso-via-cve-2026-123903)).
@@ -151 +167 @@ Fixed builds: vCenter 9.1.2, 9.0.2.0300 and 8.0 U3m, VMware Cloud Foundation 5.x
**Exposure:** any vCenter Server reachable over the [-network, with the build shown in the appliance's version summary,-]{+network+} and any ESX host whose I/O filter service port is …
@@ -153 +169 @@ Fixed builds: vCenter 9.1.2, 9.0.2.0300 and 8.0 U3m, VMware Cloud Foundation 5.x
… searches, and reads of the directory's signing-key, Kerberos-key and SRP-secret [-attributes; a planted administrator logs in with its own password, so its access outlives the patch-]{+attributes+} ([Hive Pro, 2026-12-10](https://www.hivepro.com/threat-advisory/ai-driven-actor-hijacks-vcenter-sso-via-cve-2026-123903)). {+Lupovis adds a network signal: an SRP bind on plain LDAP (TCP … (63 words, whole in the current state above) … 2026-11-24 is to be treated as compromised until shown otherwise ([Lupovis, 2026-12-16](https://www.lupovis.io/blog/vcenter-cve-2026-123903-exploitation-before-kev)).+} Flows to TCP 9080 on ESX hosts from any address …
@@ -155 +171 @@ Fixed builds: vCenter 9.1.2, 9.0.2.0300 and 8.0 U3m, VMware Cloud Foundation 5.x
… Pro, 2026-12-10](https://www.hivepro.com/threat-advisory/ai-driven-actor-hijacks-vcenter-sso-via-cve-2026-123903)). vCenter 7.0 and ESX 7.0 have no public [-fix and Broadcom directs extended-support customers to its support,-]{+fix,+} so isolation is the interim lever there.
@@ -167,0 +184,4 @@ As read on 2026-12-16, Broadcom's release notes agree with the advisory for vCen

{+## Update — 2026-12-17T04:45:31Z+}

{+Lupovis reports that its sensors logged the first exploitation attempt against CVE-2026-123903 … (322 words, whole in the current state above) … after 2026-11-24 should be treated as compromised until shown otherwise ([Lupovis, 2026-12-16](https://www.lupovis.io/blog/vcenter-cve-2026-123903-exploitation-before-kev)).+}

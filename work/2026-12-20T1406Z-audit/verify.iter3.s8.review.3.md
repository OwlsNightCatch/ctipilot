# review entries/2026-11-25/vmsa-2026-0011-vcenter-bypass-esx-io-filter-rce.md against ccc202add47dabdf239dd37ccb8f46ecef5bba49 for 2026-12-20T1406Z-audit: current state and every change whole; collapsed: sources 9/13, evidence 3/3, updates 3/4, sections 2/4 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "VMSA-2026-0011, VMware vCenter CVE-2026-123903 Directory Service authentication bypass (CVSS 9.8), listed by CISA as exploited, and two ESX flaws (9.8)"
    5  headline: "vCenter CVE-2026-123903 auth bypass is on CISA KEV and exploited; ESX I/O filter flaws may allow code execution"
    6  summary: >
    7    CISA added vCenter CVE-2026-123903, the second Directory Service authentication bypass after
    8    CVE-2026-123890 (CVSS 3.1 9.8), to its KEV catalogue on 2026-12-15. Hive Pro reported on
    9    2026-12-10 that an AI-assisted actor used a public proof of concept against an unpatched
   10    internet-facing vCenter in Japan, created an administrator and extracted the SAML signing and
   11    Kerberos master keys. vCenter 9.1.2, 9.0.2.0300 and 8.0 U3m fix it, as do VMSA-2026-0012's vCenter
   12    9.1.2.0100, 9.0.2.0400 and 8.0 U3n, needed for three further flaws; the advisory's ESX I/O filter
   13    flaws CVE-2026-123910 and CVE-2026-123911 (9.8 each) may let an attacker with network access
   14    execute code on the host.
   15  discovered_at: "2026-11-25T04:41:00Z"
   16  updated_at: "2026-12-20T15:44:06Z"
   17  event_date: "2026-11-24"
   18  run_id: 2026-11-25T0356Z-intel
   19  priority: critical
   20  immediate_action:
   21    title: "Patch vCenter CVE-2026-123903 and check SSO for a planted administrator today"
   22    action: >
   23      CISA lists the vCenter Directory Service authentication bypass CVE-2026-123903 as exploited, and Hive Pro reports an intruder who used it to create an SSO administrator and extract the SAML signing key. Update vCenter to 9.1.2.0100, 9.0.2.0400 or 8.0 U3n, the VMSA-2026-0012 builds that also carry this fix, and take vCenter's directory, management and web ports off untrusted networks. Review the SSO administrator groups for accounts nobody approved, and rotate the STS signing certificate and key if vCenter was reachable before the update.
   24  tags: [vulnerabilities, auth-bypass, rce, pre-auth, actively-exploited, cisa-kev, patch-available, poc-public]
   25  regions: [global]
   26  sectors: [technology]
   27  entities: [product:vmware-vcenter-server, product:vmware-esxi, product:vmware-workstation, product:vmware-fusion, product:vmware-cloud-foundation]
   28  techniques: [T1190, T1611, T1136, T1552.004, T1110.002]
   29  affected_products: ["VMware vCenter Server", "VMware ESX", "VMware Workstation", "VMware Fusion", "VMware Cloud Foundation"]
   30  cves:
   31    - id: CVE-2026-123903
   32      cvss: "9.8"
   33      epss: null
   34      type: auth-bypass
   35      vector: zero-click
   36      auth: pre-auth
   37      status: [exploited, cisa-kev, poc-public, patch-available]
   38      affected: "vCenter 9.1.x before 9.1.2, 9.0.x before 9.0.2.0300, 8.0 before 8.0 U3m, 7.0, VCF 5.x before 5.2.5"
   39      fixed: "9.1.2, 9.0.2.0300, 8.0 U3m, VCF 5.2.5 (KB88287); 7.0 has no public fix"
   40    - id: CVE-2026-123910
   41      cvss: "9.8"
   42      epss: null
   43      type: memory-corruption
   44      vector: zero-click
   45      auth: pre-auth
   46      status: [patch-available]
   47      affected: "ESX 9.1.x before ESXi-9.1.2.0-25946735, 9.0.x before ESXi-9.0.2.0200-25953133, 8.0 before ESXi80U3m-25926933, 7.0, VCF 5.x before 5.2.5"
   48      fixed: "ESXi-9.1.2.0-25946735, ESXi-9.0.2.0200-25953133, ESXi80U3m-25926933, VCF 5.2.5; 7.0 has no public fix"
   49    - id: CVE-2026-123911
   50      cvss: "9.8"
   51      epss: null
   52      type: memory-corruption
   53      vector: zero-click
   54      auth: pre-auth
   55      status: [patch-available]
   56      affected: "ESX 9.1.x before ESXi-9.1.2.0-25946735, 9.0.x before ESXi-9.0.2.0200-25953133, 8.0 before ESXi80U3m-25926933, 7.0, VCF 5.x before 5.2.5"
   57      fixed: "ESXi-9.1.2.0-25946735, ESXi-9.0.2.0200-25953133, ESXi80U3m-25926933, VCF 5.2.5; 7.0 has no public fix"
   58    - id: CVE-2026-123912
   59      cvss: "9.3"
   60      epss: null
   61      type: memory-corruption
   62      vector: local
   63      auth: admin-required
   64      status: [patch-available]
   65      affected: "Workstation 25H2, Fusion 25H2 and the ESX builds above"
   66      fixed: "Workstation and Fusion 26H1u1; ESX as above"
   67    - id: CVE-2026-149565
   68      cvss: "8.8"
   69      epss: null
   70      type: rce
   71      vector: user-interaction
   72      auth: pre-auth
   73      status: [patch-available]
   74      affected: "vCenter 9.1.x, 9.0.x and 8.0 before the VMSA-2026-0012 builds (attacker needs write access to the file-based backup repository)"
   75      fixed: "vCenter 9.1.2.0100, 9.0.2.0400, 8.0 U3n (VMSA-2026-0012); VCF 5.x: async patch to 8.0 U3n (KB344935); Telco Cloud Platform and Infrastructure: KB467817"
   76    - id: CVE-2026-149566
   77      cvss: "7.2"
   78      epss: null
   79      type: rce
   80      vector: zero-click
   81      auth: admin-required
   82      status: [patch-available]
   83      affected: "vCenter 9.1.x, 9.0.x and 8.0 before the VMSA-2026-0012 builds"
   84      fixed: "vCenter 9.1.2.0100, 9.0.2.0400, 8.0 U3n (VMSA-2026-0012); VCF 5.x: async patch to 8.0 U3n (KB344935); Telco Cloud Platform and Infrastructure: KB467817"
   85    - id: CVE-2026-149567
   86      cvss: "7.2"
   87      epss: null
   88      type: ssrf
   89      vector: zero-click
   90      auth: pre-auth
   91      status: [patch-available]
   92      affected: "vCenter 9.1.x, 9.0.x and 8.0 before the VMSA-2026-0012 builds"
   93      fixed: "vCenter 9.1.2.0100, 9.0.2.0400, 8.0 U3n (VMSA-2026-0012); VCF 5.x: async patch to 8.0 U3n (KB344935); Telco Cloud Platform and Infrastructure: KB467817"
   94  sources:
        … 4 sources record(s) unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, lines 95-110
  111    - url: "https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-1/release-notes/vmware-cloud-foundation-9-1-2-0-release-notes/vcenter-9-1-2-0-release-notes.html"
  112      publisher: "Broadcom (vCenter 9.1.2.0 release notes)"
  113      date: "2026-12-17"
  114      role: corroborating
        … 1 sources record(s) unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, lines 115-118
  119    - url: "https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-0/release-notes/patch-releases-9-0-0-x/vsphere/vcenter/vcenter-9-0-2-0300-release-notes.html"
  120      publisher: "Broadcom (vCenter 9.0.2.0300 release notes)"
  121      date: "2026-12-18"
  122      role: corroborating
        … 4 sources record(s) unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, lines 123-138
  139    - url: "https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39937"
  140      publisher: "Broadcom (VMSA-2026-0012)"
  141      date: "2026-12-17"
  142      role: primary
  143    - url: "https://brcm.tech/vmsa-2026-0012-qna"
  144      publisher: "Broadcom (VMSA-2026-0012 questions and answers)"
  145      date: "2026-12-17"
  146      role: corroborating
  147  closed_sources: []
  148  evidence:
        … 3 evidence record(s) unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, lines 149-157
  158  verification: multi-source
  159  sourcing_note: "Broadcom is the vendor and CISA lists the flaw as exploited; the intrusion details rest on Hive Pro's advisory, which does not say how it obtained them and names no victim beyond the target country, Japan, while Lupovis's sensor telemetry names no victim either. Where Broadcom's release notes and response matrices disagree on which CVEs a build resolves, Broadcom's advisory says the versions in its response matrix are the latest available and contain all the fixes."
  160  confidence: high
  161  references:
  162    - 2026-11-20/vmware-vcenter-cve-2026-123890-auth-bypass-exploited-gtig
  163  deep_dive: false
  164  deep_dive_category: null
  165  org_triage: null
  166  classification:
  167    reliability: A
  168    credibility: 2
  169  watchlist_hit: false
  170  actions:
  171    - "Update every vCenter below 9.1.2, 9.0.2.0300 or 8.0 U3m now, preferably to 9.1.2.0100, 9.0.2.0400 or 8.0 U3n, the VMSA-2026-0012 builds that also carry these fixes, and block vCenter's LDAP, directory RPC, appliance management, SSH and web ports from untrusted networks, because CISA lists CVE-2026-123903 as exploited and Broadcom lists no workaround."
  172    - "On every vCenter that was reachable from an untrusted network before the update, review the SSO Administrators, SystemConfiguration.Administrators, LicenseService.Administrators and BashShellAdministrators groups for accounts nobody approved, rotate the STS signing certificate and key, and reset vCenter and ESX credentials, because Hive Pro reports an intruder who created an administrator, extracted the SAML signing key and harvested password verifiers, and patching removes none of it."
  173    - "Update every ESX host to ESXi-9.1.2.0-25946735, ESXi-9.0.2.0200-25953133 or ESXi80U3m-25926933 and, on ESX 8.x hosts that must wait, restrict TCP 9080 on the host firewall to the vCenter Server address as KB463535 describes, because CVE-2026-123910 and CVE-2026-123911 may let an attacker with network access execute code on the host and the restriction resolves only a small portion of the advisory's issues."
  174  updates:
  175  … 2026-11-29T14:46:55Z update: Rapid7 validated a public proof of concept for the vCenter Directory Service bypass CVE-2026-123903, reachable over LDAP, and reports no exploitation; the vCenter update joins the action list, including 9.x vCenters already on the earlier advisory's builds.
  183  … 2026-12-16T04:42:42Z update: CISA added the vCenter Directory Service authentication bypass CVE-2026-123903 to its Known Exploited Vulnerabilities catalogue on 2026-12-15, and Hive Pro reports an unattributed, AI-assisted actor used it with a public proof of concept against an unpatched internet-facing vCenter in Japan, creating an administrator and extracting the SAML signing key. Hive Pro advises rotating the STS signing key and notes that patching does not remove planted accounts. As read on 2026-12-16, Broadcom's release notes for vCenter 9.0.2.0300 list the flaw among those resolved, while the 9.1.2 and 8.0 U3m notes do not.
  193  … 2026-12-17T04:45:31Z update: Lupovis's sensors logged the first exploitation attempt against CVE-2026-123903 on 2026-11-27, 18 days before the KEV listing, from 13 sources by 2026-12-10, and on 2026-12-16 four sources used the session the bind leaves, three of them creating SSO administrator accounts and attempting to log in within seconds.
  202    - at: "2026-12-20T15:44:06Z"
  203      run_id: 2026-12-20T1406Z-audit
  204      type: update
  205      summary: >
  206        Broadcom's VMSA-2026-0012 fixes three further vCenter flaws in vCenter 9.1.2.0100, 8.0 U3n and, from
  207        its 2026-12-18 revision, 9.0.2.0400, builds that also carry this advisory's fixes, and a vCenter on
  208        9.1.2 or 8.0 U3m still needs it; the same advisory fixes Workstation and Fusion in 26H2 and Remote
  209        Console in 13.1.2. VCF 5.x reaches the vCenter fix through an async patch to 8.0 U3n, and Telco
  210        Cloud Platform and Infrastructure through KB467817.
  211      fields: [actions, body, cves, immediate_action, sources, summary]
  212  migrated_from: null
  213  ---
  214  
  215  Broadcom's VMSA-2026-0011 of 2026-11-24 fixes 23 flaws across vCenter, ESX, Workstation, Fusion, VMware Tools and Avi Load Balancer, rated Critical ([Broadcom, 2026-11-24](https://github.com/vmware/vcf-security-and-compliance-guidelines/blob/main/security-advisories/vmsa-2026-0011/README.md)). CVE-2026-123903 is an authentication bypass in vCenter's VMware Directory Service, CVSS 3.1 9.8, reachable with network access to vCenter and no credentials, with no workaround; Broadcom calls it distinct from CVE-2026-123890 in the same component ([Broadcom, 2026-11-24](https://github.com/vmware/vcf-security-and-compliance-guidelines/blob/main/security-advisories/vmsa-2026-0011/README.md); [Broadcom, 2026-11-24](https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39626)). CVE-2026-123910 and CVE-2026-123911 are 9.8 flaws in the ESX I/O filter service reachable over the network, and CVE-2026-123912 is an out-of-bounds write in the XHCI USB controller that may let an administrator inside a virtual machine execute code as the VMX process, CVSS 9.3 in Workstation and Fusion and 8.4 in ESX ([Broadcom, 2026-11-24](https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39626); [Broadcom, 2026-11-24](https://github.com/vmware/vcf-security-and-compliance-guidelines/blob/main/security-advisories/vmsa-2026-0011/README.md)).
  216  
  217  Fixed builds: vCenter 9.1.2, 9.0.2.0300 and 8.0 U3m, VMware Cloud Foundation 5.x through 5.2.5 (KB88287), with no public fix for vCenter 7.0 or ESX 7.0; ESX ESXi-9.1.2.0-25946735, ESXi-9.0.2.0200-25953133 and ESXi80U3m-25926933; Workstation and Fusion 26H1u1 ([Broadcom, 2026-11-24](https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39626)). Broadcom's README for this advisory now points vCenter customers to VMSA-2026-0012, whose fixed vCenter versions also contain these fixes ([Broadcom, 2026-11-24](https://github.com/vmware/vcf-security-and-compliance-guidelines/blob/main/security-advisories/vmsa-2026-0011/README.md)); VMSA-2026-0009 lists 9.1.1.0200 and 9.0.2.0200 for CVE-2026-123890, both earlier than these fixes ([Broadcom, 2026-11-19](https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39495)). For ESX 8.x only, KB463535 restricts TCP 9080, where the I/O filter service listens, to the vCenter address; Broadcom says limiting access to the service resolves only a small portion of the issues in the advisory and may affect cluster operation ([Broadcom, 2026-11-24](https://knowledge.broadcom.com/external/article/463535/manual-interim-workaround-for-cve2026123.html); [Broadcom, 2026-11-24](https://github.com/vmware/vcf-security-and-compliance-guidelines/blob/main/security-advisories/vmsa-2026-0011/README.md)). CISA added CVE-2026-123903 to its Known Exploited Vulnerabilities catalogue on 2026-12-15 ([CISA, 2026-12-15](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json)), and Hive Pro reported on 2026-12-10 that an unattributed, AI-assisted actor used a public proof of concept against an unpatched internet-facing vCenter appliance in Japan ([Hive Pro, 2026-12-10](https://www.hivepro.com/threat-advisory/ai-driven-actor-hijacks-vcenter-sso-via-cve-2026-123903)).
  218  
  219  **Exposure:** any vCenter Server reachable over the network and any ESX host whose I/O filter service port is reachable; on ESX 8.x that service listens on TCP 9080 and KB463535 says only vCenter should reach it.
  220  
  221  **Detection:** Broadcom publishes no indicators. Hive Pro's pattern to hunt in directory and LDAP logs: a failed SASL SRP bind for a privileged identity followed by directory writes, group changes or large subtree searches, and reads of the directory's signing-key, Kerberos-key and SRP-secret attributes ([Hive Pro, 2026-12-10](https://www.hivepro.com/threat-advisory/ai-driven-actor-hijacks-vcenter-sso-via-cve-2026-123903)). Lupovis adds a network signal: an SRP bind on plain LDAP (TCP 389) from a host that is not a vCenter node is the attack itself, followed by an account created over LDAP with a non-expiring password and added to Administrators in the same second; a server reachable and unpatched after 2026-11-24 is to be treated as compromised until shown otherwise ([Lupovis, 2026-12-16](https://www.lupovis.io/blog/vcenter-cve-2026-123903-exploitation-before-kev)). Flows to TCP 9080 on ESX hosts from any address other than the vCenter Server are outside the pattern KB463535 describes.
  222  
  223  **Defender takeaway:** treat it as an emergency: move ESX to the builds above and vCenter to VMSA-2026-0012's 9.1.2.0100, 9.0.2.0400 or 8.0 U3n, and keep management and directory ports off untrusted networks. On any vCenter that was reachable before patching, assume the SAML signing key may be stolen, rotate it and review the SSO administrator groups, because patching removes neither a planted account nor a stolen key ([Hive Pro, 2026-12-10](https://www.hivepro.com/threat-advisory/ai-driven-actor-hijacks-vcenter-sso-via-cve-2026-123903)). vCenter 7.0 and ESX 7.0 have no public fix, so isolation is the interim lever there.
  224  
  225  ## Update — 2026-11-29T14:46:55Z   … unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, 70 words, lines 225-228
  229  ## Update — 2026-12-16T04:42:42Z
  230  
  231  CISA added CVE-2026-123903 to its Known Exploited Vulnerabilities catalogue on 2026-12-15 ([CISA, 2026-12-15](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json)). Hive Pro's advisory of 2026-12-10 reports that an unattributed, AI-assisted actor used a public proof of concept against an unpatched internet-facing vCenter appliance in Japan five days after Broadcom's disclosure ([Hive Pro, 2026-12-10](https://www.hivepro.com/threat-advisory/ai-driven-actor-hijacks-vcenter-sso-via-cve-2026-123903)). By Hive Pro's account the exploit claims the SSO administrator identity in a SASL SRP bind and sends a deliberately invalid proof of 20 zero bytes; the server rejects the bind but never clears the claimed identity, so every later LDAP request on that TCP session runs with full administrator rights ([Hive Pro, 2026-12-10](https://www.hivepro.com/threat-advisory/ai-driven-actor-hijacks-vcenter-sso-via-cve-2026-123903)).
  232  
  233  On that session the actor created a directory user named to look like a service account, added it to the Administrators group and logged in with its own password, dumped more than 1,500 SSO directory entries within 69 seconds, extracted the STS SAML signing private key and the Kerberos master key, and harvested the SRP password verifiers of 28 accounts ([Hive Pro, 2026-12-10](https://www.hivepro.com/threat-advisory/ai-driven-actor-hijacks-vcenter-sso-via-cve-2026-123903)). Hive Pro says offline cracking recovered no passwords, that a Golden SAML plan was drafted but no forgery was seen, and that attempts to turn directory control into access through the vSphere Client, REST API, appliance management interface and SSH failed ([Hive Pro, 2026-12-10](https://www.hivepro.com/threat-advisory/ai-driven-actor-hijacks-vcenter-sso-via-cve-2026-123903)). It advises rotating the STS signing certificate and key where vCenter was exposed before the fix, resetting vCenter and ESX credentials, and notes that patching does not remove planted accounts ([Hive Pro, 2026-12-10](https://www.hivepro.com/threat-advisory/ai-driven-actor-hijacks-vcenter-sso-via-cve-2026-123903)). CISA's listing names no victim, actor, technique or key theft and describes administrator creation only as a possible outcome.
  234  
  235  Broadcom's release notes agree with the advisory for vCenter 9.0.2.0300, which lists CVE-2026-123903 among the flaws it resolves ([Broadcom, 2026-12-18](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-0/release-notes/patch-releases-9-0-0-x/vsphere/vcenter/vcenter-9-0-2-0300-release-notes.html)). The 9.1.2 notes list four other vCenter flaws and not this bypass ([Broadcom, 2026-12-17](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-1/release-notes/vmware-cloud-foundation-9-1-2-0-release-notes/vcenter-9-1-2-0-release-notes.html)) and the 8.0 U3m notes only CVE-2026-123890 ([Broadcom, 2026-12-08](https://techdocs.broadcom.com/us/en/vmware-cis/vsphere/vsphere/8-0/release-notes/vcenter-server-update-and-patch-release-notes/vsphere-vcenter-server-80u3m-release-notes.html)), so the advisory, not the release notes, is the list to patch against for those builds.
  236  
  237  ## Update — 2026-12-17T04:45:31Z   … unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, 322 words, lines 237-240
  241  ## Update — 2026-12-20T15:44:06Z
  242  
  243  Broadcom's VMSA-2026-0012 of 2026-12-17 fixes three further vCenter flaws, CVE-2026-149565, CVE-2026-149566 and CVE-2026-149567 (CVSS up to 8.8), in vCenter 9.1.2.0100 and 8.0 U3n, and its revision VMSA-2026-0012.1 of 2026-12-18 adds 9.0.2.0400 as the fixed 9.0 build; the same advisory fixes Workstation and Fusion flaws in 26H2 and a Remote Console flaw in 13.1.2 ([Broadcom, 2026-12-17](https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39937)). Broadcom's README for this advisory says VMSA-2026-0012's fixed vCenter versions also contain these fixes ([Broadcom, 2026-11-24](https://github.com/vmware/vcf-security-and-compliance-guidelines/blob/main/security-advisories/vmsa-2026-0011/README.md)). Its questions and answers say that a vCenter on 9.1.2 or 8.0 U3m from this advisory still needs the new update, while hosts already on this advisory's fixed ESX builds need no further ESX update ([Broadcom, 2026-12-17](https://brcm.tech/vmsa-2026-0012-qna)). For the vCenter in VMware Cloud Foundation 5.x the fix is an async patch to 8.0 U3n (KB344935), and Telco Cloud Platform and Telco Cloud Infrastructure fix it per KB467817 ([Broadcom, 2026-12-17](https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39937)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain ccc202add47dabdf239dd37ccb8f46ecef5bba49: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -7 +7,8 @@ summary: >
  CISA added vCenter CVE-2026-123903, the second Directory Service authentication bypass after
  CVE-2026-123890 (CVSS 3.1 [-9.8, no workaround),-]{+9.8),+} to its [-Known Exploited Vulnerabilities-]{+KEV+} catalogue on 2026-12-15. Hive Pro reported on
  2026-12-10 that an[-unattributed,-] AI-assisted actor used a public proof of concept against an …
… in Japan, created an administrator and extracted the SAML signing[-key-] and[-the-]
  Kerberos master [-key.-]{+keys.+} vCenter 9.1.2, 9.0.2.0300 and 8.0 U3m fix [-it;-]{+it, as do VMSA-2026-0012's vCenter+}
{+  9.1.2.0100, 9.0.2.0400 and 8.0 U3n, needed for three further flaws;+} the [-advisory also fixes-]{+advisory's+} ESX I/O filter
  flaws CVE-2026-123910 and CVE-2026-123911 (9.8 each)[-that-] may let an attacker with network access
  execute code on the host.
@@ -9 +16 @@ discovered_at: "2026-11-25T04:41:00Z"
updated_at: [-"2026-12-17T04:45:31Z"-]{+"2026-12-20T15:44:06Z"+}
@@ -16 +23 @@ immediate_action:
… administrator and extract the SAML signing key. Update vCenter to [-9.1.2, 9.0.2.0300-]{+9.1.2.0100, 9.0.2.0400+} or 8.0 [-U3m (a 9.x vCenter on-]{+U3n,+} the [-earlier advisory's build is still affected)-]{+VMSA-2026-0012 builds that also carry this fix,+} and take vCenter's directory, management and web ports off untrusted …
@@ -59,0 +67,27 @@ cves:
  {+- id: CVE-2026-149565+}
{+    cvss: "8.8"+}
{+    epss: null+}
{+    type: rce+}
{+    vector: user-interaction+}
{+    auth: pre-auth+}
{+    status: [patch-available]+}
{+    affected: "vCenter 9.1.x, 9.0.x and 8.0 before the VMSA-2026-0012 builds (attacker needs write access to the file-based backup repository)"+}
{+    fixed: "vCenter 9.1.2.0100, 9.0.2.0400, 8.0 U3n (VMSA-2026-0012); VCF 5.x: async patch to 8.0 U3n (KB344935); Telco Cloud Platform and Infrastructure: KB467817"+}
{+  - id: CVE-2026-149566+}
{+    cvss: "7.2"+}
{+    epss: null+}
{+    type: rce+}
{+    vector: zero-click+}
{+    auth: admin-required+}
{+    status: [patch-available]+}
{+    affected: "vCenter 9.1.x, 9.0.x and 8.0 before the VMSA-2026-0012 builds"+}
{+    fixed: "vCenter 9.1.2.0100, 9.0.2.0400, 8.0 U3n (VMSA-2026-0012); VCF 5.x: async patch to 8.0 U3n (KB344935); Telco Cloud Platform and Infrastructure: KB467817"+}
{+  - id: CVE-2026-149567+}
{+    cvss: "7.2"+}
{+    epss: null+}
{+    type: ssrf+}
{+    vector: zero-click+}
{+    auth: pre-auth+}
{+    status: [patch-available]+}
{+    affected: "vCenter 9.1.x, 9.0.x and 8.0 before the VMSA-2026-0012 builds"+}
{+    fixed: "vCenter 9.1.2.0100, 9.0.2.0400, 8.0 U3n (VMSA-2026-0012); VCF 5.x: async patch to 8.0 U3n (KB344935); Telco Cloud Platform and Infrastructure: KB467817"+}
@@ -79 +113 @@ sources:
    date: [-"2026-12-14"-]{+"2026-12-17"+}
@@ -87 +121 @@ sources:
    date: [-"2026-12-14"-]{+"2026-12-18"+}
@@ -104,0 +139,8 @@ sources:
  {+- url: "https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39937"+}
{+    publisher: "Broadcom (VMSA-2026-0012)"+}
{+    date: "2026-12-17"+}
{+    role: primary+}
{+  - url: "https://brcm.tech/vmsa-2026-0012-qna"+}
{+    publisher: "Broadcom (VMSA-2026-0012 questions and answers)"+}
{+    date: "2026-12-17"+}
{+    role: corroborating+}
@@ -129 +171 @@ actions:
  - "Update every vCenter [-to-]{+below+} 9.1.2, 9.0.2.0300 or 8.0 U3m now, [-including 9.x vCenters already on 9.1.1.0200-]{+preferably to 9.1.2.0100, 9.0.2.0400+} or [-9.0.2.0200,-]{+8.0 U3n, the VMSA-2026-0012 builds that also carry these fixes,+} and block vCenter's LDAP, directory RPC, appliance management, SSH and …
@@ -159,0 +202,10 @@ updates:
  {+- at: "2026-12-20T15:44:06Z"+}
{+    run_id: 2026-12-20T1406Z-audit+}
{+    type: update+}
{+    summary: >+}
{+      Broadcom's VMSA-2026-0012 fixes three further vCenter flaws in vCenter 9.1.2.0100, 8.0 U3n and, from+}
{+      its 2026-12-18 revision, 9.0.2.0400, builds that also carry this advisory's fixes, and a vCenter on+}
{+      9.1.2 or 8.0 U3m still needs it; the same advisory fixes Workstation and Fusion in 26H2 and Remote+}
{+      Console in 13.1.2. VCF 5.x reaches the vCenter fix through an async patch to 8.0 U3n, and Telco+}
{+      Cloud Platform and Infrastructure through KB467817.+}
{+    fields: [actions, body, cves, immediate_action, sources, summary]+}
@@ -163 +215 @@ migrated_from: null
… process, CVSS 9.3 in Workstation and Fusion and 8.4 in [-ESX, where the questions and answers say 8.5-]{+ESX+} ([Broadcom, 2026-11-24](https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39626); [Broadcom, 2026-11-24](https://github.com/vmware/vcf-security-and-compliance-guidelines/blob/main/security-advisories/vmsa-2026-0011/README.md)).
@@ -165 +217 @@ Broadcom's VMSA-2026-0011 of 2026-11-24 fixes 23 flaws across vCenter, ESX, Work
… ESXi-9.1.2.0-25946735, ESXi-9.0.2.0200-25953133 and ESXi80U3m-25926933; Workstation and Fusion 26H1u1 ([Broadcom, 2026-11-24](https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39626)). [-Broadcom says 8.0 U3m from the earlier-]{+Broadcom's README for this+} advisory [-needs no further-]{+now points+} vCenter[-update but 9.1.x does, and for 9.0.x tells-] customers to [-compare their version with the advisory's-]{+VMSA-2026-0012, whose+} fixed [-version-]{+vCenter versions also contain these fixes+} ([Broadcom, 2026-11-24](https://github.com/vmware/vcf-security-and-compliance-guidelines/blob/main/security-advisories/vmsa-2026-0011/README.md)); VMSA-2026-0009 lists 9.1.1.0200 and 9.0.2.0200 for CVE-2026-123890, both …
@@ -171 +223 @@ Fixed builds: vCenter 9.1.2, 9.0.2.0300 and 8.0 U3m, VMware Cloud Foundation 5.x
**Defender takeaway:** treat it as an emergency: move[-vCenter and-] ESX to the builds [-above, re-patch any 9.x-]{+above and+} vCenter [-that stopped at the earlier advisory's build,-]{+to VMSA-2026-0012's 9.1.2.0100, 9.0.2.0400 or 8.0 U3n,+} and keep management and directory ports off untrusted networks. On …
@@ -183 +235 @@ On that session the actor created a directory user named to look like a service
[-As read on 2026-12-16,-]Broadcom's release notes agree with the advisory for vCenter 9.0.2.0300, which lists CVE-2026-123903 among the flaws it resolves ([Broadcom, [-2026-12-14](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-0/release-notes/patch-releases-9-0-0-x/vsphere/vcenter/vcenter-9-0-2-0300-release-notes.html)).-]{+2026-12-18](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-0/release-notes/patch-releases-9-0-0-x/vsphere/vcenter/vcenter-9-0-2-0300-release-notes.html)).+} The 9.1.2 notes list four other vCenter flaws and not this bypass ([Broadcom, [-2026-12-14](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-1/release-notes/vmware-cloud-foundation-9-1-2-0-release-notes/vcenter-9-1-2-0-release-notes.html))-]{+2026-12-17](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-1/release-notes/vmware-cloud-foundation-9-1-2-0-release-notes/vcenter-9-1-2-0-release-notes.html))+} and the 8.0 U3m notes only CVE-2026-123890 ([Broadcom, 2026-12-08](https://techdocs.broadcom.com/us/en/vmware-cis/vsphere/vsphere/8-0/release-notes/vcenter-server-update-and-patch-release-notes/vsphere-vcenter-server-80u3m-release-notes.html)), so …
@@ -187,0 +240,4 @@ Lupovis reports that its sensors logged the first exploitation attempt against C

{+## Update — 2026-12-20T15:44:06Z+}

{+Broadcom's VMSA-2026-0012 of 2026-12-17 fixes three further vCenter flaws, CVE-2026-149565, CVE-2026-149566 and … (140 words, whole in the current state above) … Cloud Platform and Telco Cloud Infrastructure fix it per KB467817 ([Broadcom, 2026-12-17](https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39937)).+}

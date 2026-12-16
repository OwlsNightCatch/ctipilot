---
schema: 1
kind: vulnerability
title: "VMSA-2026-0011, VMware vCenter CVE-2026-123903 Directory Service authentication bypass (CVSS 9.8), listed by CISA as exploited, and two ESX flaws (9.8)"
headline: "vCenter CVE-2026-123903 auth bypass is on CISA KEV and exploited; ESX I/O filter flaws may allow code execution"
summary: >
  CISA added vCenter CVE-2026-123903, the second Directory Service authentication bypass after CVE-2026-123890 (CVSS 3.1 9.8, no workaround), to its Known Exploited Vulnerabilities catalogue on 2026-12-15. Hive Pro reported on 2026-12-10 that an unattributed, AI-assisted actor used a public proof of concept against an unpatched internet-facing vCenter in Japan, created an administrator and extracted the SAML signing key and the Kerberos master key. vCenter 9.1.2, 9.0.2.0300 and 8.0 U3m fix it; the advisory also fixes ESX I/O filter flaws CVE-2026-123910 and CVE-2026-123911 (9.8 each) that may let an attacker with network access execute code on the host.
discovered_at: "2026-11-25T04:41:00Z"
updated_at: "2026-12-16T04:42:42Z"
event_date: "2026-11-24"
run_id: 2026-11-25T0356Z-intel
priority: critical
immediate_action:
  title: "Patch vCenter CVE-2026-123903 and check SSO for a planted administrator today"
  action: >
    CISA lists the vCenter Directory Service authentication bypass CVE-2026-123903 as exploited, and Hive Pro reports an intruder who used it to create an SSO administrator and extract the SAML signing key. Update vCenter to 9.1.2, 9.0.2.0300 or 8.0 U3m (a 9.x vCenter on the earlier advisory's build is still affected) and take vCenter's directory, management and web ports off untrusted networks. Review the SSO administrator groups for accounts nobody approved, and rotate the STS signing certificate and key if vCenter was reachable before the update.
tags: [vulnerabilities, auth-bypass, rce, pre-auth, actively-exploited, cisa-kev, patch-available, poc-public]
regions: [global]
sectors: [technology]
entities: [product:vmware-vcenter-server, product:vmware-esxi, product:vmware-workstation, product:vmware-fusion, product:vmware-cloud-foundation]
techniques: [T1190, T1611, T1136, T1552.004, T1110.002]
affected_products: ["VMware vCenter Server", "VMware ESX", "VMware Workstation", "VMware Fusion", "VMware Cloud Foundation"]
cves:
  - id: CVE-2026-123903
    cvss: "9.8"
    epss: null
    type: auth-bypass
    vector: zero-click
    auth: pre-auth
    status: [exploited, cisa-kev, poc-public, patch-available]
    affected: "vCenter 9.1.x before 9.1.2, 9.0.x before 9.0.2.0300, 8.0 before 8.0 U3m, 7.0, VCF 5.x before 5.2.5"
    fixed: "9.1.2, 9.0.2.0300, 8.0 U3m, VCF 5.2.5 (KB88287); 7.0 has no public fix"
  - id: CVE-2026-123910
    cvss: "9.8"
    epss: null
    type: memory-corruption
    vector: zero-click
    auth: pre-auth
    status: [patch-available]
    affected: "ESX 9.1.x before ESXi-9.1.2.0-25946735, 9.0.x before ESXi-9.0.2.0200-25953133, 8.0 before ESXi80U3m-25926933, 7.0, VCF 5.x before 5.2.5"
    fixed: "ESXi-9.1.2.0-25946735, ESXi-9.0.2.0200-25953133, ESXi80U3m-25926933, VCF 5.2.5; 7.0 has no public fix"
  - id: CVE-2026-123911
    cvss: "9.8"
    epss: null
    type: memory-corruption
    vector: zero-click
    auth: pre-auth
    status: [patch-available]
    affected: "ESX 9.1.x before ESXi-9.1.2.0-25946735, 9.0.x before ESXi-9.0.2.0200-25953133, 8.0 before ESXi80U3m-25926933, 7.0, VCF 5.x before 5.2.5"
    fixed: "ESXi-9.1.2.0-25946735, ESXi-9.0.2.0200-25953133, ESXi80U3m-25926933, VCF 5.2.5; 7.0 has no public fix"
  - id: CVE-2026-123912
    cvss: "9.3"
    epss: null
    type: memory-corruption
    vector: local
    auth: admin-required
    status: [patch-available]
    affected: "Workstation 25H2, Fusion 25H2 and the ESX builds above"
    fixed: "Workstation and Fusion 26H1u1; ESX as above"
sources:
  - url: "https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39626"
    publisher: "Broadcom"
    date: "2026-11-24"
    role: primary
  - url: "https://www.rapid7.com/blog/post/etr-cve-2026-123903-critical-vmware-directory-service-authentication-bypass-affects-vcenter"
    publisher: "Rapid7"
    date: "2026-11-25"
    role: corroborating
  - url: "https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39495"
    publisher: "Broadcom (VMSA-2026-0009)"
    date: "2026-11-19"
    role: corroborating
  - url: "https://github.com/vmware/vcf-security-and-compliance-guidelines/blob/main/security-advisories/vmsa-2026-0011/README.md"
    publisher: "Broadcom (VMSA-2026-0011 questions and answers)"
    date: "2026-11-24"
    role: corroborating
  - url: "https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-1/release-notes/vmware-cloud-foundation-9-1-2-0-release-notes/vcenter-9-1-2-0-release-notes.html"
    publisher: "Broadcom (vCenter 9.1.2.0 release notes)"
    date: "2026-12-14"
    role: corroborating
  - url: "https://techdocs.broadcom.com/us/en/vmware-cis/vsphere/vsphere/8-0/release-notes/vcenter-server-update-and-patch-release-notes/vsphere-vcenter-server-80u3m-release-notes.html"
    publisher: "Broadcom (vCenter 8.0 U3m release notes)"
    date: "2026-12-08"
    role: corroborating
  - url: "https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-0/release-notes/patch-releases-9-0-0-x/vsphere/vcenter/vcenter-9-0-2-0300-release-notes.html"
    publisher: "Broadcom (vCenter 9.0.2.0300 release notes)"
    date: "2026-12-14"
    role: corroborating
  - url: "https://knowledge.broadcom.com/external/article/463535/manual-interim-workaround-for-cve2026123.html"
    publisher: "Broadcom"
    date: "2026-11-24"
    role: corroborating
  - url: "https://www.hivepro.com/threat-advisory/ai-driven-actor-hijacks-vcenter-sso-via-cve-2026-123903"
    publisher: "Hive Pro (threat advisory)"
    date: "2026-12-10"
    role: corroborating
  - url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
    publisher: "CISA Known Exploited Vulnerabilities catalogue"
    date: "2026-12-15"
    role: corroborating
closed_sources: []
evidence:
  - quote: "An unattributed, AI-assisted threat actor weaponized CVE-2026-123903"
    publisher: "Hive Pro"
    source_url: "https://www.hivepro.com/threat-advisory/ai-driven-actor-hijacks-vcenter-sso-via-cve-2026-123903"
  - quote: "Broadcom VMware vCenter Server Improper Authentication Vulnerability"
    publisher: "CISA Known Exploited Vulnerabilities catalogue"
    source_url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
verification: multi-source
sourcing_note: "Broadcom is the vendor; CISA lists the flaw as exploited, and the exploitation details rest on Hive Pro's advisory alone, which does not say how it obtained them and names no victim beyond the target country, Japan. Where Broadcom's release notes and response matrices disagree on which CVEs a build resolves, the advisory's response matrices are the vendor's stated source of truth."
confidence: high
references:
  - 2026-11-20/vmware-vcenter-cve-2026-123890-auth-bypass-exploited-gtig
deep_dive: false
deep_dive_category: null
org_triage: null
classification:
  reliability: A
  credibility: 2
watchlist_hit: false
actions:
  - "Update every vCenter to 9.1.2, 9.0.2.0300 or 8.0 U3m now, including 9.x vCenters already on 9.1.1.0200 or 9.0.2.0200, and block vCenter's LDAP, directory RPC, appliance management, SSH and web ports from untrusted networks, because CISA lists CVE-2026-123903 as exploited and Broadcom lists no workaround."
  - "On every vCenter that was reachable from an untrusted network before the update, review the SSO Administrators, SystemConfiguration.Administrators, LicenseService.Administrators and BashShellAdministrators groups for accounts nobody approved, rotate the STS signing certificate and key, and reset vCenter and ESX credentials, because Hive Pro reports an intruder who created an administrator, extracted the SAML signing key and harvested password verifiers, and patching removes none of it."
  - "Update every ESX host to ESXi-9.1.2.0-25946735, ESXi-9.0.2.0200-25953133 or ESXi80U3m-25926933 and, on ESX 8.x hosts that must wait, restrict TCP 9080 on the host firewall to the vCenter Server address as KB463535 describes, because CVE-2026-123910 and CVE-2026-123911 may let an attacker with network access execute code on the host and the restriction resolves only a small portion of the advisory's issues."
updates:
  - at: "2026-11-29T14:46:55Z"
    run_id: 2026-11-29T1406Z-audit
    type: update
    summary: >
      Rapid7 validated a public proof of concept for the vCenter Directory Service bypass CVE-2026-123903,
      reachable over LDAP, and reports no exploitation; the vCenter update joins the action list,
      including 9.x vCenters already on the earlier advisory's builds.
    fields: [summary, tags, cves, sources, actions, body]
  - at: "2026-12-16T04:42:42Z"
    run_id: 2026-12-16T0355Z-intel
    type: update
    summary: >
      CISA added the vCenter Directory Service authentication bypass CVE-2026-123903 to its Known
      Exploited Vulnerabilities catalogue on 2026-12-15, and Hive Pro reports an unattributed, AI-assisted
      actor used it with a public proof of concept against an unpatched internet-facing vCenter in Japan,
      creating an administrator and extracting the SAML signing key. Hive Pro advises rotating the STS
      signing key and notes that patching does not remove planted accounts. As read on 2026-12-16, Broadcom's release notes for vCenter 9.0.2.0300 list the flaw among those resolved, while the 9.1.2 and 8.0 U3m notes do not.
    fields: [actions, body, cves, evidence, headline, immediate_action, priority, sources, sourcing_note, summary, tags, techniques, title, verification]
migrated_from: null
---

Broadcom's VMSA-2026-0011 of 2026-11-24 fixes 23 flaws across vCenter, ESX, Workstation, Fusion, VMware Tools and Avi Load Balancer, rated Critical, and Broadcom's questions and answers treat the critical issues as an emergency change ([Broadcom, 2026-11-24](https://github.com/vmware/vcf-security-and-compliance-guidelines/blob/main/security-advisories/vmsa-2026-0011/README.md)). CVE-2026-123903 is an authentication bypass in vCenter's VMware Directory Service, CVSS 3.1 9.8, reachable with network access to vCenter and no credentials, with no workaround; Broadcom calls it distinct from CVE-2026-123890 in the same component ([Broadcom, 2026-11-24](https://github.com/vmware/vcf-security-and-compliance-guidelines/blob/main/security-advisories/vmsa-2026-0011/README.md); [Broadcom, 2026-11-24](https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39626)). CVE-2026-123910 (heap out-of-bounds write) and CVE-2026-123911 (use-after-free) are flaws in the ESX I/O filter service, each 9.8 with network access to the host, and CVE-2026-123912 is an out-of-bounds write in the XHCI USB controller that may let an administrator inside a virtual machine execute code as the VMX process, CVSS 9.3 in Workstation and Fusion and 8.4 in ESX, where the questions and answers say 8.5 ([Broadcom, 2026-11-24](https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39626); [Broadcom, 2026-11-24](https://github.com/vmware/vcf-security-and-compliance-guidelines/blob/main/security-advisories/vmsa-2026-0011/README.md)).

Fixed builds: vCenter 9.1.2, 9.0.2.0300 and 8.0 U3m, VMware Cloud Foundation 5.x through 5.2.5 (KB88287), with no public fix for vCenter 7.0 or ESX 7.0; ESX ESXi-9.1.2.0-25946735, ESXi-9.0.2.0200-25953133 and ESXi80U3m-25926933; Workstation and Fusion 26H1u1 ([Broadcom, 2026-11-24](https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39626)). Broadcom says 8.0 U3m from the earlier advisory needs no further vCenter update but 9.1.x does, and for 9.0.x tells customers to compare their version with the advisory's fixed version ([Broadcom, 2026-11-24](https://github.com/vmware/vcf-security-and-compliance-guidelines/blob/main/security-advisories/vmsa-2026-0011/README.md)); VMSA-2026-0009 lists 9.1.1.0200 and 9.0.2.0200 for CVE-2026-123890, both earlier than these fixes ([Broadcom, 2026-11-19](https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39495)). For ESX 8.x only, KB463535 restricts TCP 9080, where the I/O filter service listens, to the vCenter address; Broadcom says limiting access to the service resolves only a small portion of the issues in the advisory and may affect cluster operation ([Broadcom, 2026-11-24](https://knowledge.broadcom.com/external/article/463535/manual-interim-workaround-for-cve2026123.html); [Broadcom, 2026-11-24](https://github.com/vmware/vcf-security-and-compliance-guidelines/blob/main/security-advisories/vmsa-2026-0011/README.md)). CISA added CVE-2026-123903 to its Known Exploited Vulnerabilities catalogue on 2026-12-15 ([CISA, 2026-12-15](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json)), and Hive Pro reported on 2026-12-10 that an unattributed, AI-assisted actor used a public proof of concept against an unpatched internet-facing vCenter appliance in Japan five days after Broadcom's disclosure ([Hive Pro, 2026-12-10](https://www.hivepro.com/threat-advisory/ai-driven-actor-hijacks-vcenter-sso-via-cve-2026-123903)).

**Exposure:** any vCenter Server reachable over the network, with the build shown in the appliance's version summary, and any ESX host whose I/O filter service port is reachable; on ESX 8.x that service listens on TCP 9080 and KB463535 says only vCenter should reach it.

**Detection:** Broadcom publishes no indicators. Hive Pro's pattern to hunt in directory and LDAP logs: a failed SASL SRP bind for a privileged identity followed by directory writes, group changes or large subtree searches, and reads of the directory's signing-key, Kerberos-key and SRP-secret attributes; a planted administrator logs in with its own password, so its access outlives the patch ([Hive Pro, 2026-12-10](https://www.hivepro.com/threat-advisory/ai-driven-actor-hijacks-vcenter-sso-via-cve-2026-123903)). Flows to TCP 9080 on ESX hosts from any address other than the vCenter Server are outside the pattern KB463535 describes.

**Defender takeaway:** treat it as an emergency: move vCenter and ESX to the builds above, re-patch any 9.x vCenter that stopped at the earlier advisory's build, and keep management and directory ports off untrusted networks. On any vCenter that was reachable before patching, assume the SAML signing key may be stolen, rotate it and review the SSO administrator groups, because patching removes neither a planted account nor a stolen key ([Hive Pro, 2026-12-10](https://www.hivepro.com/threat-advisory/ai-driven-actor-hijacks-vcenter-sso-via-cve-2026-123903)). vCenter 7.0 and ESX 7.0 have no public fix and Broadcom directs extended-support customers to its support, so isolation is the interim lever there.

## Update — 2026-11-29T14:46:55Z

Rapid7 reports that a public proof-of-concept exploit for CVE-2026-123903 is available and that it validated it to achieve an authentication bypass, with no known public reports of exploitation in the wild as of its post; it notes that CVE-2026-123890 was reachable over RPC while CVE-2026-123903 is reachable over LDAP, and recommends remediating exposed systems outside normal patching cycles because attackers are known to target the VMware Directory Service ([Rapid7, 2026-11-25](https://www.rapid7.com/blog/post/etr-cve-2026-123903-critical-vmware-directory-service-authentication-bypass-affects-vcenter)).

## Update — 2026-12-16T04:42:42Z

CISA added CVE-2026-123903 to its Known Exploited Vulnerabilities catalogue on 2026-12-15 ([CISA, 2026-12-15](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json)). Hive Pro's advisory of 2026-12-10 reports that an unattributed, AI-assisted actor used a public proof of concept against an unpatched internet-facing vCenter appliance in Japan five days after Broadcom's disclosure ([Hive Pro, 2026-12-10](https://www.hivepro.com/threat-advisory/ai-driven-actor-hijacks-vcenter-sso-via-cve-2026-123903)). By Hive Pro's account the exploit claims the SSO administrator identity in a SASL SRP bind and sends a deliberately invalid proof of 20 zero bytes; the server rejects the bind but never clears the claimed identity, so every later LDAP request on that TCP session runs with full administrator rights ([Hive Pro, 2026-12-10](https://www.hivepro.com/threat-advisory/ai-driven-actor-hijacks-vcenter-sso-via-cve-2026-123903)).

On that session the actor created a directory user named to look like a service account, added it to the Administrators group and logged in with its own password, dumped more than 1,500 SSO directory entries within 69 seconds, extracted the STS SAML signing private key and the Kerberos master key, and harvested the SRP password verifiers of 28 accounts ([Hive Pro, 2026-12-10](https://www.hivepro.com/threat-advisory/ai-driven-actor-hijacks-vcenter-sso-via-cve-2026-123903)). Hive Pro says offline cracking recovered no passwords, that a Golden SAML plan was drafted but no forgery was seen, and that attempts to turn directory control into access through the vSphere Client, REST API, appliance management interface and SSH failed ([Hive Pro, 2026-12-10](https://www.hivepro.com/threat-advisory/ai-driven-actor-hijacks-vcenter-sso-via-cve-2026-123903)). It advises rotating the STS signing certificate and key where vCenter was exposed before the fix, resetting vCenter and ESX credentials, and notes that patching does not remove planted accounts ([Hive Pro, 2026-12-10](https://www.hivepro.com/threat-advisory/ai-driven-actor-hijacks-vcenter-sso-via-cve-2026-123903)). CISA's listing names no victim, actor, technique or key theft and describes administrator creation only as a possible outcome.

As read on 2026-12-16, Broadcom's release notes agree with the advisory for vCenter 9.0.2.0300, which lists CVE-2026-123903 among the flaws it resolves ([Broadcom, 2026-12-14](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-0/release-notes/patch-releases-9-0-0-x/vsphere/vcenter/vcenter-9-0-2-0300-release-notes.html)). The 9.1.2 notes list four other vCenter flaws and not this bypass ([Broadcom, 2026-12-14](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-1/release-notes/vmware-cloud-foundation-9-1-2-0-release-notes/vcenter-9-1-2-0-release-notes.html)) and the 8.0 U3m notes only CVE-2026-123890 ([Broadcom, 2026-12-08](https://techdocs.broadcom.com/us/en/vmware-cis/vsphere/vsphere/8-0/release-notes/vcenter-server-update-and-patch-release-notes/vsphere-vcenter-server-80u3m-release-notes.html)), so the advisory, not the release notes, is the list to patch against for those builds.

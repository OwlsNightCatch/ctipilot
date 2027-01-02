---
schema: 1
kind: vulnerability
title: "VMSA-2026-0011, VMware vCenter CVE-2026-123903 Directory Service authentication bypass (CVSS 9.8), listed by CISA as exploited, and two ESX flaws (9.8)"
headline: "vCenter: CVE-2026-123903 and CVE-2026-149566 are listed as exploited; move to the VMSA-2026-0012 builds"
summary: >
  CISA lists vCenter CVE-2026-123903 (authentication bypass, CVSS 9.8) as exploited, and since
  30 December 2026 also CVE-2026-149566, a command injection needing an administrator. Hive Pro reported an AI-assisted actor who exploited an unpatched vCenter in Japan, created an administrator and extracted the SAML signing and Kerberos master keys. VMSA-2026-0012's 9.1.2.0100,
  9.0.2.0400 and 8.0 U3n fix both; the ESX I/O filter flaws CVE-2026-123910 and CVE-2026-123911 (9.8)
  may allow code execution on the host.
discovered_at: "2026-11-25T04:41:00Z"
updated_at: "2026-12-31T04:34:42Z"
event_date: "2026-11-24"
run_id: 2026-11-25T0356Z-intel
priority: critical
immediate_action:
  title: "Update vCenter to the VMSA-2026-0012 builds and check SSO for a planted administrator today"
  action: >
    Update every vCenter to 9.1.2.0100, 9.0.2.0400 or 8.0 U3n, which fix both exploited flaws, CVE-2026-123903
    and CVE-2026-149566. Take its directory, management and web ports off untrusted networks, check SSO administrators for planted accounts, and rotate the STS signing certificate and key if vCenter was reachable before the update.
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
  - id: CVE-2026-149565
    cvss: "8.8"
    epss: null
    type: rce
    vector: user-interaction
    auth: pre-auth
    status: [patch-available]
    affected: "vCenter 9.1.x, 9.0.x and 8.0 before the VMSA-2026-0012 builds (attacker needs write access to the file-based backup repository)"
    fixed: "vCenter 9.1.2.0100, 9.0.2.0400, 8.0 U3n (VMSA-2026-0012); VCF 5.x: async patch to 8.0 U3n (KB344935); Telco Cloud Platform and Infrastructure: KB467817"
  - id: CVE-2026-149566
    cvss: "7.2"
    epss: null
    type: rce
    vector: zero-click
    auth: admin-required
    status: [exploited, cisa-kev, patch-available]
    affected: "vCenter 9.1.x, 9.0.x and 8.0 before the VMSA-2026-0012 builds"
    fixed: "vCenter 9.1.2.0100, 9.0.2.0400, 8.0 U3n (VMSA-2026-0012); VCF 5.x: async patch to 8.0 U3n (KB344935); Telco Cloud Platform and Infrastructure: KB467817"
  - id: CVE-2026-149567
    cvss: "7.2"
    epss: null
    type: ssrf
    vector: zero-click
    auth: pre-auth
    status: [patch-available]
    affected: "vCenter 9.1.x, 9.0.x and 8.0 before the VMSA-2026-0012 builds"
    fixed: "vCenter 9.1.2.0100, 9.0.2.0400, 8.0 U3n (VMSA-2026-0012); VCF 5.x: async patch to 8.0 U3n (KB344935); Telco Cloud Platform and Infrastructure: KB467817"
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
    date: "2026-12-17"
    role: corroborating
  - url: "https://techdocs.broadcom.com/us/en/vmware-cis/vsphere/vsphere/8-0/release-notes/vcenter-server-update-and-patch-release-notes/vsphere-vcenter-server-80u3m-release-notes.html"
    publisher: "Broadcom (vCenter 8.0 U3m release notes)"
    date: "2026-12-08"
    role: corroborating
  - url: "https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-0/release-notes/patch-releases-9-0-0-x/vsphere/vcenter/vcenter-9-0-2-0300-release-notes.html"
    publisher: "Broadcom (vCenter 9.0.2.0300 release notes)"
    date: "2026-12-18"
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
  - url: "https://www.lupovis.io/blog/vcenter-cve-2026-123903-exploitation-before-kev"
    publisher: "Lupovis"
    date: "2026-12-16"
    role: corroborating
  - url: "https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39937"
    publisher: "Broadcom (VMSA-2026-0012)"
    date: "2026-12-17"
    role: primary
  - url: "https://brcm.tech/vmsa-2026-0012-qna"
    publisher: "Broadcom (VMSA-2026-0012 questions and answers)"
    date: "2026-12-17"
    role: corroborating
  - url: "https://www.cisa.gov/news-events/alerts/2026/12/30/cisa-adds-eight-known-exploited-vulnerabilities-catalog"
    publisher: "CISA"
    date: "2026-12-30"
    role: corroborating
closed_sources: []
evidence:
  - quote: "An unattributed, AI-assisted threat actor weaponized CVE-2026-123903"
    publisher: "Hive Pro"
    source_url: "https://www.hivepro.com/threat-advisory/ai-driven-actor-hijacks-vcenter-sso-via-cve-2026-123903"
  - quote: "Broadcom VMware vCenter Server Improper Authentication Vulnerability"
    publisher: "CISA Known Exploited Vulnerabilities catalogue"
    source_url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
  - quote: "By 10 December we had logged 23 of these binds from 13 sources"
    publisher: "Lupovis"
    source_url: "https://www.lupovis.io/blog/vcenter-cve-2026-123903-exploitation-before-kev"
  - quote: "Broadcom VMware vCenter OS Command Injection Vulnerability"
    publisher: "CISA"
    source_url: "https://www.cisa.gov/news-events/alerts/2026/12/30/cisa-adds-eight-known-exploited-vulnerabilities-catalog"
verification: multi-source
sourcing_note: "Broadcom is the vendor and CISA lists the flaw as exploited; the intrusion details rest on Hive Pro's advisory, which does not say how it obtained them and names no victim beyond the target country, Japan, while Lupovis's sensor telemetry names no victim either. Where Broadcom's release notes and response matrices disagree on which CVEs a build resolves, Broadcom's advisory says the versions in its response matrix are the latest available and contain all the fixes."
confidence: high
references:
  - 2026-11-20/vmware-vcenter-cve-2026-123890-auth-bypass-exploited-gtig
deep_dive: false
deep_dive_category: null
org_triage: null
classification:
  reliability: A
  credibility: 2
rule_admission:
  ids: ["due-dfe17f9e"]
  rule: "exploited-in-a-well-known-product"
  family: "virtualization"
  computed_at: "2026-12-31T03:56:06Z"
watchlist_hit: false
actions:
  - "Update every vCenter below 9.1.2.0100, 9.0.2.0400 or 8.0 U3n now, November builds included, and block vCenter's LDAP, directory RPC, appliance management, SSH and web ports from untrusted networks, because CISA lists CVE-2026-123903 and CVE-2026-149566 as exploited and Broadcom lists no workaround."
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
  - at: "2026-12-17T04:45:31Z"
    run_id: 2026-12-17T0355Z-intel
    type: update
    summary: >
      Lupovis's sensors logged the first exploitation attempt against CVE-2026-123903 on 2026-11-27, 18
      days before the KEV listing, from 13 sources by 2026-12-10, and on 2026-12-16 four sources used the
      session the bind leaves, three of them creating SSO administrator accounts and attempting to log in
      within seconds.
    fields: [body, evidence, sources, sourcing_note]
  - at: "2026-12-20T15:44:06Z"
    run_id: 2026-12-20T1406Z-audit
    type: update
    summary: >
      Broadcom's VMSA-2026-0012 fixes three further vCenter flaws in vCenter 9.1.2.0100, 8.0 U3n and, from
      its 2026-12-18 revision, 9.0.2.0400, builds that also carry this advisory's fixes, and a vCenter on
      9.1.2 or 8.0 U3m still needs it; the same advisory fixes Workstation and Fusion in 26H2 and Remote
      Console in 13.1.2. VCF 5.x reaches the vCenter fix through an async patch to 8.0 U3n, and Telco
      Cloud Platform and Infrastructure through KB467817.
    fields: [actions, body, cves, immediate_action, sources, summary]
  - at: "2026-12-31T04:34:42Z"
    run_id: 2026-12-31T0355Z-intel
    type: update
    change:
      kind: exploited
      line: "CVE-2026-149566 is now listed as exploited. November vCenter builds stay vulnerable: update to 9.1.2.0100, 9.0.2.0400 or 8.0 U3n."
    summary: >
      CISA added CVE-2026-149566 to its exploited catalogue on 30 December.
    fields: [actions, cves, evidence, headline, immediate_action, rule_admission, sources, summary, body]
migrated_from: null
---

Broadcom's VMSA-2026-0011 of 2026-11-24 fixes 23 flaws across vCenter, ESX, Workstation, Fusion, VMware Tools and Avi Load Balancer, rated Critical ([Broadcom, 2026-11-24](https://github.com/vmware/vcf-security-and-compliance-guidelines/blob/main/security-advisories/vmsa-2026-0011/README.md)). CVE-2026-123903 is an authentication bypass in vCenter's VMware Directory Service, CVSS 3.1 9.8, reachable with network access to vCenter and no credentials, with no workaround; Broadcom calls it distinct from CVE-2026-123890 in the same component ([Broadcom, 2026-11-24](https://github.com/vmware/vcf-security-and-compliance-guidelines/blob/main/security-advisories/vmsa-2026-0011/README.md); [Broadcom, 2026-11-24](https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39626)). CVE-2026-123910 and CVE-2026-123911 are 9.8 flaws in the ESX I/O filter service reachable over the network, and CVE-2026-123912 is an out-of-bounds write in the XHCI USB controller that may let an administrator inside a virtual machine execute code as the VMX process, CVSS 9.3 in Workstation and Fusion and 8.4 in ESX ([Broadcom, 2026-11-24](https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39626); [Broadcom, 2026-11-24](https://github.com/vmware/vcf-security-and-compliance-guidelines/blob/main/security-advisories/vmsa-2026-0011/README.md)).

Fixed builds: vCenter 9.1.2, 9.0.2.0300 and 8.0 U3m, VMware Cloud Foundation 5.x through 5.2.5 (KB88287), with no public fix for vCenter 7.0 or ESX 7.0; ESX ESXi-9.1.2.0-25946735, ESXi-9.0.2.0200-25953133 and ESXi80U3m-25926933; Workstation and Fusion 26H1u1 ([Broadcom, 2026-11-24](https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39626)). Broadcom's README for this advisory since 2026-12-17 points vCenter customers to VMSA-2026-0012, whose fixed vCenter versions also contain these fixes ([Broadcom, 2026-11-24](https://github.com/vmware/vcf-security-and-compliance-guidelines/blob/main/security-advisories/vmsa-2026-0011/README.md)); VMSA-2026-0009 lists 9.1.1.0200 and 9.0.2.0200 for CVE-2026-123890, both earlier than these fixes ([Broadcom, 2026-11-19](https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39495)). For ESX 8.x only, KB463535 restricts TCP 9080, where the I/O filter service listens, to the vCenter address; Broadcom says limiting access to the service resolves only a small portion of the issues in the advisory and may affect cluster operation ([Broadcom, 2026-11-24](https://knowledge.broadcom.com/external/article/463535/manual-interim-workaround-for-cve2026123.html); [Broadcom, 2026-11-24](https://github.com/vmware/vcf-security-and-compliance-guidelines/blob/main/security-advisories/vmsa-2026-0011/README.md)). CISA added CVE-2026-123903 to its Known Exploited Vulnerabilities catalogue on 2026-12-15 ([CISA, 2026-12-15](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json)), and Hive Pro reported on 2026-12-10 that an unattributed, AI-assisted actor used a public proof of concept against an unpatched internet-facing vCenter appliance in Japan ([Hive Pro, 2026-12-10](https://www.hivepro.com/threat-advisory/ai-driven-actor-hijacks-vcenter-sso-via-cve-2026-123903)).

**Exposure:** any vCenter Server reachable over the network and any ESX host whose I/O filter service port is reachable; on ESX 8.x that service listens on TCP 9080 and KB463535 says only vCenter should reach it.

**Detection:** Broadcom publishes no indicators. Hive Pro's pattern to hunt in directory and LDAP logs: a failed SASL SRP bind for a privileged identity followed by directory writes, group changes or large subtree searches, and reads of the directory's signing-key, Kerberos-key and SRP-secret attributes ([Hive Pro, 2026-12-10](https://www.hivepro.com/threat-advisory/ai-driven-actor-hijacks-vcenter-sso-via-cve-2026-123903)). Lupovis adds a network signal: an SRP bind on plain LDAP (TCP 389) from a host that is not a vCenter node is the attack itself, followed by an account created over LDAP with a non-expiring password and added to Administrators in the same second; a server reachable and unpatched after 2026-11-24 is to be treated as compromised until shown otherwise ([Lupovis, 2026-12-16](https://www.lupovis.io/blog/vcenter-cve-2026-123903-exploitation-before-kev)). Flows to TCP 9080 on ESX hosts from any address other than the vCenter Server are outside the pattern KB463535 describes.

**Defender takeaway:** treat it as an emergency: move ESX to the builds above and vCenter to VMSA-2026-0012's 9.1.2.0100, 9.0.2.0400 or 8.0 U3n, and keep management and directory ports off untrusted networks. On any vCenter that was reachable before patching, assume the SAML signing key may be stolen, rotate it and review the SSO administrator groups, because patching removes neither a planted account nor a stolen key ([Hive Pro, 2026-12-10](https://www.hivepro.com/threat-advisory/ai-driven-actor-hijacks-vcenter-sso-via-cve-2026-123903)). vCenter 7.0 and ESX 7.0 have no public fix, so isolation is the interim lever there.

## Update — 2026-11-29T14:46:55Z

Rapid7 reports that a public proof-of-concept exploit for CVE-2026-123903 is available and that it validated it to achieve an authentication bypass, with no known public reports of exploitation in the wild as of its post; it notes that CVE-2026-123890 was reachable over RPC while CVE-2026-123903 is reachable over LDAP, and recommends remediating exposed systems outside normal patching cycles because attackers are known to target the VMware Directory Service ([Rapid7, 2026-11-25](https://www.rapid7.com/blog/post/etr-cve-2026-123903-critical-vmware-directory-service-authentication-bypass-affects-vcenter)).

## Update — 2026-12-16T04:42:42Z

CISA added CVE-2026-123903 to its Known Exploited Vulnerabilities catalogue on 2026-12-15 ([CISA, 2026-12-15](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json)). Hive Pro's advisory of 2026-12-10 reports that an unattributed, AI-assisted actor used a public proof of concept against an unpatched internet-facing vCenter appliance in Japan five days after Broadcom's disclosure ([Hive Pro, 2026-12-10](https://www.hivepro.com/threat-advisory/ai-driven-actor-hijacks-vcenter-sso-via-cve-2026-123903)). By Hive Pro's account the exploit claims the SSO administrator identity in a SASL SRP bind and sends a deliberately invalid proof of 20 zero bytes; the server rejects the bind but never clears the claimed identity, so every later LDAP request on that TCP session runs with full administrator rights ([Hive Pro, 2026-12-10](https://www.hivepro.com/threat-advisory/ai-driven-actor-hijacks-vcenter-sso-via-cve-2026-123903)).

On that session the actor created a directory user named to look like a service account, added it to the Administrators group and logged in with its own password, dumped more than 1,500 SSO directory entries within 69 seconds, extracted the STS SAML signing private key and the Kerberos master key, and harvested the SRP password verifiers of 28 accounts ([Hive Pro, 2026-12-10](https://www.hivepro.com/threat-advisory/ai-driven-actor-hijacks-vcenter-sso-via-cve-2026-123903)). Hive Pro says offline cracking recovered no passwords, that a Golden SAML plan was drafted but no forgery was seen, and that attempts to turn directory control into access through the vSphere Client, REST API, appliance management interface and SSH failed ([Hive Pro, 2026-12-10](https://www.hivepro.com/threat-advisory/ai-driven-actor-hijacks-vcenter-sso-via-cve-2026-123903)). It advises rotating the STS signing certificate and key where vCenter was exposed before the fix, resetting vCenter and ESX credentials, and notes that patching does not remove planted accounts ([Hive Pro, 2026-12-10](https://www.hivepro.com/threat-advisory/ai-driven-actor-hijacks-vcenter-sso-via-cve-2026-123903)). CISA's listing names no victim, actor, technique or key theft and describes administrator creation only as a possible outcome.

Broadcom's release notes agree with the advisory for vCenter 9.0.2.0300, which lists CVE-2026-123903 among the flaws it resolves ([Broadcom, 2026-12-18](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-0/release-notes/patch-releases-9-0-0-x/vsphere/vcenter/vcenter-9-0-2-0300-release-notes.html)). The 9.1.2 notes list four other vCenter flaws and not this bypass ([Broadcom, 2026-12-17](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-1/release-notes/vmware-cloud-foundation-9-1-2-0-release-notes/vcenter-9-1-2-0-release-notes.html)) and the 8.0 U3m notes only CVE-2026-123890 ([Broadcom, 2026-12-08](https://techdocs.broadcom.com/us/en/vmware-cis/vsphere/vsphere/8-0/release-notes/vcenter-server-update-and-patch-release-notes/vsphere-vcenter-server-80u3m-release-notes.html)), so the advisory, not the release notes, is the list to patch against for those builds.

## Update — 2026-12-17T04:45:31Z

Lupovis reports that its sensors logged the first exploitation attempt against CVE-2026-123903 at 00:11 UTC on 2026-11-27, 18 days before the KEV listing: an LDAP bind claiming to be the vCenter administrator that matches the first step of the public proof of concept. By 2026-12-10 it had logged 23 such binds from 13 sources, and some of the same sources were trying the earlier Directory Service bug CVE-2026-123890 within hours ([Lupovis, 2026-12-16](https://www.lupovis.io/blog/vcenter-cve-2026-123903-exploitation-before-kev)). On 2026-12-16, between 12:35 and 14:20 UTC, four sources got past the bind on its sensors, ignored the error it returned and kept using the session: they checked the Administrators group, and three of them created a user account with a non-expiring password, added it to that group in the same second and tried to log in with it within one to two seconds through the REST, older REST, SOAP and LDAP interfaces, under three seconds from first bind to a login attempt as the new administrator ([Lupovis, 2026-12-16](https://www.lupovis.io/blog/vcenter-cve-2026-123903-exploitation-before-kev)). Two of them then spent about an hour changing one variable at a time (the password, how it was written, the user-name format, the login endpoint) when the new accounts would not log in, and one source requested the virtual machine inventory. The three account-creating sources shared a password shape and an account-naming pattern, which Lupovis reads as one operator or several sharing a tool. The telemetry comes from Lupovis's sensors and names no victim, so it shows the timing and the playbook of the exploitation; Lupovis names an unpatched vCenter reachable on the LDAP port 389 as what the sequence needs ([Lupovis, 2026-12-16](https://www.lupovis.io/blog/vcenter-cve-2026-123903-exploitation-before-kev)). Its hunting guidance adds that ordinary clients do not bind with SRP on plain LDAP, that writes to the SRP-secret attribute and LDAP Password Modify operations from hosts that are not vCenter nodes are among its new indicators, and that a server reachable and unpatched after 2026-11-24 should be treated as compromised until shown otherwise ([Lupovis, 2026-12-16](https://www.lupovis.io/blog/vcenter-cve-2026-123903-exploitation-before-kev)).

## Update — 2026-12-20T15:44:06Z

Broadcom's VMSA-2026-0012 of 2026-12-17 fixes three further vCenter flaws, CVE-2026-149565, CVE-2026-149566 and CVE-2026-149567 (CVSS up to 8.8), in vCenter 9.1.2.0100 and 8.0 U3n, and its revision VMSA-2026-0012.1 of 2026-12-18 adds 9.0.2.0400 as the fixed 9.0 build; the same advisory fixes Workstation and Fusion flaws in 26H2 and a Remote Console flaw in 13.1.2 ([Broadcom, 2026-12-17](https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39937)). Broadcom's README for this advisory says VMSA-2026-0012's fixed vCenter versions also contain these fixes ([Broadcom, 2026-11-24](https://github.com/vmware/vcf-security-and-compliance-guidelines/blob/main/security-advisories/vmsa-2026-0011/README.md)). Its questions and answers say that a vCenter on 9.1.2 or 8.0 U3m from this advisory still needs the new update, while hosts already on this advisory's fixed ESX builds need no further ESX update ([Broadcom, 2026-12-17](https://brcm.tech/vmsa-2026-0012-qna)). For the vCenter in VMware Cloud Foundation 5.x the fix is an async patch to 8.0 U3n (KB344935), and Telco Cloud Platform and Telco Cloud Infrastructure fix it per KB467817 ([Broadcom, 2026-12-17](https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39937)).

## Update — 2026-12-31T04:34:42Z

CISA added CVE-2026-149566 to its exploited catalogue on 30 December ([CISA, 2026-12-30](https://www.cisa.gov/news-events/alerts/2026/12/30/cisa-adds-eight-known-exploited-vulnerabilities-catalog)). It is an OS command injection needing administrator privileges and network access, with no workaround, and Broadcom's advisory, which reports no exploitation, fixes it only in vCenter 9.1.2.0100, 9.0.2.0400 and 8.0 U3n ([Broadcom, 2026-12-17](https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39937)).

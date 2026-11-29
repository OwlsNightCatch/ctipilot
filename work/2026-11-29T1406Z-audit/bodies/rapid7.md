---
title: Rapid7
author: Rapid7
url: https://www.rapid7.com/blog/post/etr-cve-2026-123903-critical-vmware-directory-service-authentication-bypass-affects-vcenter/
hostname: rapid7.com
description: On November 24, 2026, Broadcom released VMware Security Advisory VMSA-2026-0011 to address several new vulnerabilities, including CVE-2026-123903, a critical authentication bypass in the VMware Directory Service component of vCenter. Broadcom assigned it a CVSSv3.1 score of 9.8 Critical. An attacker who can reach an affected vCenter’s VMware Directory Service (vmdir) over the network can gain access without authenticating.
sitename: Rapid7
date: "2026-11-25"
categories: ['Vulnerabilities and Exploits']
tags: ['cybersecurity company', 'managed detection and response', 'exposure management', 'managed security solutions', 'vulnerability management', 'exposure assessment platform']
fingerprint: fca15b52bdedc69f
language: en
image: https://www.rapid7.com/cdn/images/blt65a432ba319f4043/6846abddaf18306debe6cf4d/ETR.webp
pagetype: website
filedate: "2026-11-29"
---
## Overview

On November 24, 2026, Broadcom released [VMware Security Advisory VMSA-2026-0011](https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39626) to address several new vulnerabilities, including [CVE-2026-123903](https://www.cve.org/CVERecord?id=CVE-2026-123903), a critical authentication bypass in the VMware Directory Service component of vCenter. Broadcom assigned it a CVSSv3.1 score of [9.8 Critical](https://www.first.org/cvss/calculator/3.1#CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H). An attacker who can reach an affected vCenter’s VMware Directory Service (vmdir) over the network can gain access without authenticating.

Broadcom's [supplemental FAQ](https://github.com/vmware/vcf-security-and-compliance-guidelines/blob/main/security-advisories/vmsa-2026-0011/README.md) distinguishes CVE-2026-123903 from an older vulnerability [CVE-2026-123890](https://www.cve.org/CVERecord?id=CVE-2026-123890), which [Rapid7 covered previously](https://www.rapid7.com/blog/post/etr-cve-2026-123890-critical-authentication-bypass-vmware-vcenter/) when CVE-2026-123890 was reported as being exploited in the wild. Both of these vulnerabilities affect the VMware Directory Service in vCenter and can give an attacker access to the vCenter without credentials. CVE-2026-123890 was reachable over RPC while CVE-2026-123903 is reachable over LDAP.

As of this writing, there are no known public reports of exploitation of CVE-2026-123903 in the wild. A public proof-of-concept exploit is available and has been validated by Rapid7 to successfully achieve an authentication bypass.

Attackers are known to be targeting vulnerabilities in the VMware Directory Service, therefore Rapid7 recommends remediating exposed systems on an urgent basis outside of normal patching cycles.

## Mitigation guidance

Vendor updates are available for CVE-2026-123903. Broadcom lists [no workaround](https://github.com/vmware/vcf-security-and-compliance-guidelines/blob/main/security-advisories/vmsa-2026-0011/README.md#23-are-there-workarounds-for-these-vulnerabilities), and these vCenter updates are [not eligible](https://github.com/vmware/vcf-security-and-compliance-guidelines/blob/main/security-advisories/vmsa-2026-0011/README.md#35-are-these-updates-compatible-with-vcenter-quick-patch) for Quick Patch. Rapid7 recommends updating affected deployments on an urgent basis, outside normal patch cycles, using the standard update mechanism for the deployment.

Broadcom lists the following available fixed versions to remediating CVE-2026-123903. These fixed versions also remediate several other high and medium severity CVEs from the same advisory (CVE-2026-123904, CVE-2026-123905, CVE-2026-123906, CVE-2026-123907, CVE-2026-123908, CVE-2026-123909):

| **VMware Product** | **Affected Version** | **Fixed Version / Patch** | 
| VMware Cloud Foundation, VMware vSphere Foundation | 9.1.x.x | [9.1.2](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-1/release-notes/vmware-cloud-foundation-9-1-2-0-release-notes/vcenter-9-1-2-0-release-notes.html) | 
| VMware Cloud Foundation, VMware vSphere Foundation | 9.0.x.x | [9.0.2.0300](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-0/release-notes/patch-releases-9-0-0-x/vsphere/vcenter/vcenter-9-0-2-0300-release-notes.html) | 
| VMware vCenter | 8.0 | [8.0 U3m](https://techdocs.broadcom.com/us/en/vmware-cis/vsphere/vsphere/8-0/release-notes/vcenter-server-update-and-patch-release-notes/vsphere-vcenter-server-80u3m-release-notes.html) | 
| VMware vCenter | 7.0 | Contact Broadcom Support (extended-support customers) | 
| VMware Cloud Foundation | 5.x | [5.2.5](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-5-2-and-earlier/5-2/vcf-release-notes/vmware-cloud-foundation-525-release-notes.html) | 
| VMware Telco Cloud Platform | 3.0, 4.x, 5.0.x, 5.1.x, 5.2 | [KB463501](https://knowledge.broadcom.com/external/article/463501) | 
| VMware Telco Cloud Infrastructure | 3.0 | [KB463501](https://knowledge.broadcom.com/external/article/463501) | 

Note that if vCenter 8.0 U3m was previously installed when remediating CVE-2026-123890, it also fixes CVE-2026-123903 and no further vCenter update is needed.

For the latest affected-version and remediation guidance, refer to [Broadcom's security advisory](https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39626) and [supplemental FAQ](https://github.com/vmware/vcf-security-and-compliance-guidelines/blob/main/security-advisories/vmsa-2026-0011/README.md).

## Rapid7 customers

### Exposure Command, Vulnerability Management, and Nexpose

Exposure Command, Vulnerability Management (InsightVM), and Nexpose customers can assess exposure to CVE-2026-123903 on VMware vCenter Server with an unauthenticated vulnerability check expected to be available in the November 25, 2026 content release.

### Intelligence Hub

Customers leveraging Rapid7’s Intelligence Hub can access Suricata detection rules for detection of the public CVE-2026-123903 exploit.

## Updates

- **November 25, 2026:** Initial publication.
- **November 25, 2026:** Add Intelligence Hub section.

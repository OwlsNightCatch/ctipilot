---
title: SSA-272816
url: https://cert-portal.siemens.com/productcert/html/ssa-272816.html
hostname: siemens.com
sitename: cert-portal.siemens.com
date: "2026-11-18"
fingerprint: "349bdf52a5315f85"
filedate: "2026-11-29"
---
| Publication Date: |  | 
| Last Update: |  | 
| Current Version: | V1.1 | 
| CVSS v3.1 Base Score: | 8.1 | 

| Affected Product and Versions | Remediation | 
|---|---|
| All versions affected by [CVE-2026-114938](https://cert-portal.siemens.com/productcert/html/ssa-272816.html#cve-2026-114938) | Currently no fix is available | 
| All versions affected by [CVE-2026-114938](https://cert-portal.siemens.com/productcert/html/ssa-272816.html#cve-2026-114938) | Currently no fix is available | 
| All versions affected by [CVE-2026-114938](https://cert-portal.siemens.com/productcert/html/ssa-272816.html#cve-2026-114938) | Currently no fix is available | 

| Known Not Affected Products | Reason | 
|---|---|
| All versions not affected by [CVE-2026-114938](https://cert-portal.siemens.com/productcert/html/ssa-272816.html#cve-2026-114938) | Java not included in their delivery. (Component Not Present) | 
| All versions not affected by [CVE-2026-114938](https://cert-portal.siemens.com/productcert/html/ssa-272816.html#cve-2026-114938) | Running on different platform (Component Not Present) | 

- **Block direct internet access to IEM Pro / IEM Virtual**
IEMs should not be directly accessible from the Internet without restrictions. Inbound access should be limited to authorized sources through appropriate firewall rules, while outbound Internet connectivity should remain enabled for IEM Pro.

Please follow the [General Security Recommendations](https://cert-portal.siemens.com/productcert/html/ssa-272816.html#general-recommendations).

As a general security measure, Siemens strongly recommends to protect network access to devices with appropriate mechanisms. In order to operate the devices in a protected IT environment, Siemens recommends to configure the environment according to Siemens' operational guidelines for Industrial Security (Download: [https://www.siemens.com/cert/operational-guidelines-industrial-security](https://www.siemens.com/cert/operational-guidelines-industrial-security)), and to follow the recommendations in the product manuals.
Additional information on Industrial Security by Siemens can be found at: [https://www.siemens.com/industrialsecurity](https://www.siemens.com/industrialsecurity)


This chapter describes all vulnerabilities (CVE-IDs) addressed in this security advisory. Wherever applicable, it also documents the product-specific impact of the individual vulnerabilities.

| CVSS v3.1 Base Score | 8.1 | 
| CVSS v3.1 Vector | CVSS:3.1/AV:N/AC:H/PR:N/UI:N/S:U/C:H/I:H/A:H | 
| CWE | CWE-122: Heap-based Buffer Overflow | 

| V1.0 (2026-11-18): | Publication Date | 
| V1.1 (2026-11-23): | Adjusted Mitigation section |

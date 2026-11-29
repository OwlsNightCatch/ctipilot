---
title: Mitel Product Security Advisory MISA-2026-0014
url: https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0014
hostname: mitel.com
sitename: Mitel
date: "2026-11-19"
fingerprint: "245143c6f7b9787f"
language: en
image: https://www.mitel.com/sites/default/files/2026-03/social-hero-home-2-1200x630px.jpg
filedate: "2026-11-29"
---
# Mitel Product Security Advisory MISA-2026-0014

## OpenJDK Heap-Based Buffer Overflow Vulnerability (java4shell, CVE-2026-114938)

Advisory ID: MISA-2026-0014

First Issue Date: 2026-11-19

Last Updated: 2026-11-24

Revision: 2.0


## **Summary**

In November 2026, a heap-based buffer overflow vulnerability in the OpenJDK and Oracle Java SE Runtime Environment was publicly disclosed.

A heap-based buffer overflow vulnerability, CVE-2026-114938 (java4shell), has been identified in OpenJDK and Oracle Java SE Runtime Environment, which if successfully exploited, could allow an unauthenticated attacker to conduct a remote code execution attack due to improper validation of specially crafted Base64 input. The vulnerability severity is rated as high, based on the assessment provided in the CVE record.

## **Affected Products and Solutions**

Mitel is actively investigating the impact of CVE-2026-114938 on Mitel software and hardware appliances. Mitel will provide updates as more information becomes available.

Mitel is investigating all Mitel operated cloud SaaS services and will apply updates as required.

Product statements are related only to supported product versions. Products which have reached End of Support status are not considered.

This security advisory provides information on the following products:


**Platforms, Solutions and Gateways**

| **PRODUCT NAME**  | **STATUS**  | **VERSION(S) AFFECTED**  | **SOLUTION(S)**  | 
| Mitel Standard Linux | Not Affected |  |  | 
| Mitel SMB Controller | Not Affected |  |  | 
| MiVoice 5000 | Not Affected |  |  | 
| MiVoice 5000 Gateways XL XS XD | Not Affected |  |  | 
| MiVoice Border Gateway | Not Affected |  |  | 
| MiVoice Business | Investigating |  |  | 
| MiVoice Business Solution Virtual Instance | Investigating |  |  | 
| MiVoice Connect | Not Affected |  |  | 
| MiVoice MX-ONE | Investigating |  |  | 
| MiVoice Office 400 | Not Affected |  |  | 
| OpenScape 4000 | Investigating |  |  | 
| OpenScape Branch | Investigating |  |  | 
| OpenScape Business | Not Affected |  |  | 
| OpenScape SBC | Not Affected |  |  | 
| OpenScape Voice | Not Affected |  |  | 
| OpenScape Xpert | Not Affected |  |  | 
| Mitel AG41xxAnalog Gateways | Not Affected |  |  | 
| Mitel EX Controller and Mitel GX Gateway | Not Affected |  |  | 


**Applications**

| **PRODUCT NAME**  | **STATUS**  | **VERSION(S) AFFECTED**  | **SOLUTION(S)**  | 
| MiCollab | Investigating |  |  | 
| MiCollab Advanced Messaging | Investigating |  |  | 
| Mitel Alarm Server | Not Affected |  |  | 
| Mitel Business Analytics | Investigating |  |  | 
| Mitel Business CTI and Meta Directory | Investigating |  |  | 
| Mitel Collaboration Management (CMG) | Not Affected |  |  | 
| Mitel Virtual Reception | Investigating |  |  | 
| Mitel InAttend | Not Affected |  |  | 
| Mitel Performance Analytics | Affected | 3.6.0 to 3.6.4 | Planned update for v3.6.5. Workaround available, see article: [KB000129351](https://mitel.service-now.com/mitel?id=kb_article&sys_id=462a1905c3385b107785f6db05013121) | 
| Mitel Revolution | Not Affected |  |  | 
| Mitel Open Integration Gateway | Not Affected |  |  | 
| MiCloud Management Portal | Not Affected |  |  | 
| OpenScape Accounting Management | Not Affected |  |  | 
| OpenScape Alarm Response | Not Affected |  |  | 
| OpenScape Backup and Recovery Services | Investigating |  |  | 
| OpenScape Common Management Platform | Not Affected |  |  | 
| OpenScape Composer | Not Affected |  |  | 
| OpenScape Fault Management | Not Affected |  |  | 
| OpenScape SESAP | Not Affected |  |  | 
| OpenScape UC Application | Investigating |  |  | 
| OpenScape Voice Trace Manager | Not Affected |  |  | 
| OpenScape Xpressions | Investigating |  |  | 
| AC-Win | Not Affected |  |  | 
| BLF-Win | Not Affected |  |  | 
| DS-Win | Not Affected |  |  | 
| MiTeam Meetings | Not Affected |  |  | 
| Mitel Assistant | Not Affected |  |  | 
| MitelOne | Investigating |  |  | 
| MiVoice Business Console | Not Affected |  |  | 
| OpenScape Diagnostic Data Collector | Not Affected |  |  | 
| OpenScape Fusion for Office | Investigating |  |  | 


**Contact Centers**

| **PRODUCT NAME**  | **STATUS**  | **VERSION(S) AFFECTED**  | **SOLUTION(S)**  | 
| MiContact Center Business | Investigating |  |  | 
| Mitel CX | Investigating |  |  | 
| Mitel CX Continuity | Not Affected |  |  | 
| MiContact Center Enterprise | Not Affected |  |  | 
| MiContact Center High Availability | Not Affected |  |  | 
| MiContact Center Outbound | Not Affected |  |  | 
| Mitel Interaction Recording | Affected | 8.0 | Workaround available, see KB article: [KB000129318](https://mitel.service-now.com/mitel?id=kb_article&sys_id=d672026f97a05f50451176300153af7b)  | 
| Mitel Workforce Management | Investigating |  |  | 
| OpenScape Concierge | Investigating |  |  | 
| OpenScape Contact Center | Investigating |  |  | 
| OpenScape Contact Media Service | Investigating |  |  | 


**Devices**

| **PRODUCT NAME**  | **STATUS**  | **VERSION(S) AFFECTED**  | **SOLUTION(S)**    | 
| Mitel 6800/6900 IP Phone Series | Not Affected |  |  | 
| Mitel 5634 Wi-Fi Phone | Investigating |  |  | 
| Mitel IP-DECT | Investigating |  |  | 
| Mitel RFP12/RFP14 DECT | Investigating |  |  | 
| Mitel SIP DECT | Not Affected |  |  | 
| Mitel DECT Phones | Investigating |  |  | 
| Mitel 700 DECT Handset | Investigating |  |  | 
| Mitel TA7100 Series | Investigating |  |  | 
| OpenScape Cordless Enterprise | Not Affected |  |  | 
| OpenScape Cordless IP | Not Affected |  |  | 
| OpenScape DECT Phone | Investigating |  |  | 
| OpenScape Desk Phones CP | Investigating |  |  | 
| OpenScape Deployment Service | Not Affected |  |  | 
| OpenScape Endpoint Management | Not Affected |  |  | 
| OpenScape WLAN Phone | Investigating |  |  | 
| OpenScape Xpert Clients 6010P/6020P | Not Affected |  |  | 

This section will be updated as Mitel’s investigation continues.



## **Vulnerability Severity**

The following products have been identified as affected:

| **CVE ID**  | **SEVERITY**  | **CVSS 3.1 BASE SCORE**  | 
| CVE-2026-114938 | High / 8.1 | AV:N/AC:H/PR:N/UI:N/S:U/C:H/I:H/A:H | 

Note: The impact on Mitel products has been reviewed and may differ from the original severity rating provided by the third party due to differences in product architecture and implementation.



## **Solution/ Recommended Action**

Mitel is actively investigating the impact of CVE-2026-114938 on our products and will provide updates as more information becomes available.

Please see Mitel Security Knowledge Base article [KB000129351](https://mitel.service-now.com/mitel?id=kb_article&sys_id=462a1905c3385b107785f6db05013121), OpenJDK heap-based buffer overflow vulnerability "Java4Shell" (CVE-2026-114938)

If you do not have access to the Mitel Security Knowledge Base article links, please contact your Mitel Authorized Partner for support.

For further information, please contact Mitel Product Support.

This advisory will be updated as further information is available.



### **References**

CVE-2026-114938



### **Revision History**

| **Version** | **Date** | **Description** | 
| 1.0 | 2026-11-19 | Initial version | 
| 2.0 | 2026-11-24 | Updated product status information for MiVoice Border Gateway, MiVoice Connect, MiVoice Office 400, OpenScape SBC, Mitel AG41xxAnalog Gateways, Mitel EX Controller and Mitel GX Gateway, Mitel Performance Analytics, Mitel Open Integration Gateway, MiCloud Management Portal, OpenScape Alarm Response, OpenScape Fault Management, OpenScape SESAP, AC-Win, BLF-Win, DS-Win, MiVoice Business Console, OpenScape Diagnostic Data Collector, MiContact Center Enterprise, Mitel Interaction Recording, OpenScape Cordless Enterprise, OpenScape Cordless IP and OpenScape Deployment Service. | 


## **Publisher and Legal Disclaimer**

**Publisher: Mitel PSIRT / [\[email protected\]](https://www.mitel.com/cdn-cgi/l/email-protection)**

The information provided in this advisory is provided "as is" without warranty of any kind. The information is subject to change without notice. Mitel and its affiliates do not guarantee and accept no legal liability whatsoever arising from or connected to the accuracy, reliability, currency or completeness of the information provided. No part of this document can be reproduced or transmitted in any form or by any means - electronic or mechanical - for any purpose without written permission from Mitel Networks Corporation.

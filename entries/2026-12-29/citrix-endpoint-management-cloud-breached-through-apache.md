---
schema: 1
kind: incident
title: "Citrix Endpoint Management cloud breached through Apache Axis CVE-2026-90436; self-hosted XenMobile Server also exploited"
headline: "Citrix: Endpoint Management cloud data copied; rotate stored secrets and patch self-hosted XenMobile"
summary: >
  An attacker exploited CVE-2026-90436 to copy customer data from Citrix's Endpoint Management cloud; the flaw is also
  exploited against unmitigated self-hosted XenMobile Server. Cloud customers must rotate every configured secret;
  self-hosted servers need the Rolling Patch Hotfix.
discovered_at: "2026-12-29T04:33:00Z"
updated_at: null
event_date: "2026-12-24"
run_id: 2026-12-29T0355Z-intel
priority: critical
immediate_action:
  title: "Rotate Citrix Endpoint Management secrets; patch XenMobile"
  action: >
    Citrix reports stolen CEM cloud customer data and exploits against self-hosted XenMobile Server. Cloud customers:
    rotate every configured credential now; self-hosted: install the 10.15 RP15 or 10.16 RP10 Hotfix.
tags: [data-breach, cloud, identity, mobile, vulnerabilities, actively-exploited, cisa-kev, pre-auth, rce, patch-available]
regions: [global]
sectors: [technology]
entities:
  - product:citrix-endpoint-management
  - product:apache-axis
  - incident:citrix-endpoint-management-cloud-breach-2026-12
techniques: [T1190, T1552, T1213]
affected_products: ["Citrix Endpoint Management", "Apache Axis"]
cves:
  - id: CVE-2026-90436
    cvss: null
    cvss_version: null
    type: deserialization
    vector: zero-click
    auth: pre-auth
    status: [exploited, cisa-kev, patch-available]
    affected: "XenMobile Server before 10.15 Rolling Patch 15 and before 10.16 Rolling Patch 10; CEM cloud (remediated by Citrix)"
    fixed: "10.15 Rolling Patch 15 Hotfix and later; 10.16 Rolling Patch 10 Hotfix and later"
sources:
  - url: "https://community.citrix.com/techzone-blogs/110_security-updates/notice-of-security-incident-citrix-endpoint-management-cloud-service-r1675/"
    publisher: "Citrix (Cloud Software Group)"
    date: "2026-12-28"
    role: primary
  - url: "https://support.citrix.com/external/article/CTX697472"
    publisher: "Citrix (Cloud Software Group)"
    date: "2026-12-28"
    role: primary
  - url: "https://thehackernews.com/2026/12/citrix-says-hacker-stole-customer-data.html"
    publisher: "The Hacker News"
    date: "2026-12-29"
    role: corroborating
  - url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
    publisher: "CISA KEV catalogue"
    date: "2026-11-18"
    role: corroborating
closed_sources: []
evidence:
  - quote: "Exploits of CVE-2026-90436 on unmitigated Citrix Endpoint Management - XenMobile Server instances have been observed."
    publisher: "Citrix (Cloud Software Group)"
    source_url: "https://support.citrix.com/external/article/CTX697472"
  - quote: "copied customer data last Thursday, Citrix said on Monday."
    publisher: "The Hacker News"
    source_url: "https://thehackernews.com/2026/12/citrix-says-hacker-stole-customer-data.html"
verification: single-source-victim
sourcing_note: "Citrix's incident notice and bulletin are first-hand; The Hacker News corroborates and adds the re-enrolment caution."
confidence: high
references:
  - 2026-11-11/confluence-dc-cve-2026-90436-apache-axis-remote-api-rce
  - 2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline
  - 2026-12-26/cve-2026-103052-rsa-authentication-manager-ct-kip
  - 2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce
deep_dive: false
deep_dive_category: null
org_triage: null
classification:
  reliability: B
  credibility: 2
surface_hit: false
actions:
  - "If you use Citrix Endpoint Management cloud: rotate configured API keys and tokens (Apple VPP and DEP included), replace certificates (renew APNs under the same Apple ID), reset AD and Entra ID credentials set up through it (LDAP bind account included), and change policy-pushed Wi-Fi and VPN passwords."
  - "Review devices enrolled and accounts set up through Citrix Endpoint Management cloud for unrecognised activity since 24 December 2026, warn users to expect phishing that uses their contact data, and check for data-protection notification duties."
  - "Self-hosted XenMobile Server: install 10.15 Rolling Patch 15 Hotfix or 10.16 Rolling Patch 10 Hotfix (or later), confirming it on hosts already on the base rolling patch, then check servers that were reachable before the fix: logs that keep request bodies (WAF or proxy body logging) for requests carrying a SOAP Fault, and shells or download tools started by the Java process."
updates: []
migrated_from: null
---

An attacker took over one Citrix Endpoint Management (CEM) cloud server through CVE-2026-90436 in Apache Axis 1.4, reached service credentials, customer databases and backup data, and copied customer data on 24 December 2026 ([Citrix, 2026-12-28](https://community.citrix.com/techzone-blogs/110_security-updates/notice-of-security-incident-citrix-endpoint-management-cloud-service-r1675/)). Depending on the customer this can include user and device details with location history and directory and gateway settings. It can also include configured credentials, tokens, certificates and keys; Citrix treats every stored credential and key of an affected customer as exposed, encrypted values included. Axis loads a class named in an incoming request before authentication checks run ([The Hacker News, 2026-12-29](https://thehackernews.com/2026/12/citrix-says-hacker-stole-customer-data.html)). Exploits of the same flaw against unmitigated self-hosted XenMobile Server have been observed ([Citrix, 2026-12-28](https://support.citrix.com/external/article/CTX697472)). CISA has listed the flaw as known exploited since 18 November 2026 ([CISA KEV, 2026-11-18](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json)).

**Exposure:** CEM cloud customers (Citrix says some are affected and that it notified them directly, [Citrix, 2026-12-28](https://community.citrix.com/techzone-blogs/110_security-updates/notice-of-security-incident-citrix-endpoint-management-cloud-service-r1675/); it gives no number, [The Hacker News, 2026-12-29](https://thehackernews.com/2026/12/citrix-says-hacker-stole-customer-data.html)), and self-hosted XenMobile Server before 10.15 Rolling Patch 15 or before 10.16 Rolling Patch 10 ([Citrix, 2026-12-28](https://support.citrix.com/external/article/CTX697472)). The data theft did not involve self-hosted servers ([Citrix, 2026-12-28](https://community.citrix.com/techzone-blogs/110_security-updates/notice-of-security-incident-citrix-endpoint-management-cloud-service-r1675/)). The base rolling patches list no security fixes, so a server on Rolling Patch 15 or 10 should confirm the Hotfix is installed ([The Hacker News, 2026-12-29](https://thehackernews.com/2026/12/citrix-says-hacker-stole-customer-data.html)).

**Detection:**

- Cloud customers: devices enrolled and accounts set up through the service, for unrecognised activity since 24 December ([The Hacker News, 2026-12-29](https://thehackernews.com/2026/12/citrix-says-hacker-stole-customer-data.html)).
- Self-hosted servers: the bulletin gives no compromise check ([Citrix, 2026-12-28](https://support.citrix.com/external/article/CTX697472)). Look for inbound requests carrying a SOAP Fault element, which only logs that keep request bodies show ([CISA KEV, 2026-11-18](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json)), and for shells or download tools started by the Java application server.

**Defender takeaway:** updated NetScaler Web App Firewall signatures help mitigate CVE-2026-90436 but do not replace the Hotfix ([Citrix, 2026-12-28](https://support.citrix.com/external/article/CTX697472)). Renew the APNs certificate under the same organisation name and Apple ID; a different Apple ID means re-enrolling devices ([The Hacker News, 2026-12-29](https://thehackernews.com/2026/12/citrix-says-hacker-stole-customer-data.html)).

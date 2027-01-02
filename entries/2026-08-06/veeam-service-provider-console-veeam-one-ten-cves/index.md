---
schema: 1
kind: vulnerability
title: "Veeam Service Provider Console and Veeam ONE: eleven CVEs, headed by an unauthenticated CVSS 10.0 remote code execution on the Veeam ONE agent host"
headline: "Veeam fixes eleven flaws in its backup console and monitoring platform; CISA lists two console flaws as exploited"
summary: >
  Veeam's security bulletins of 2026-08-04 list eleven vulnerabilities in Veeam ONE and Service Provider Console,
  headed by CVE-2026-64633, an unauthenticated remote code execution on the Veeam ONE agent host (CVSS v4.0 10.0),
  while in the console CVE-2026-58073 (9.5) lets an unauthenticated attacker impersonate a managed agent and
  CVE-2026-58072 (9.0) allows arbitrary file write that can lead to code execution. Fixed builds are Veeam ONE 13.1.0.7034,
  13.0.2.7159 and, on version 12, 12.3.0.7165, and Service Provider Console 9.3.0.35057. CISA added the two console
  flaws to its Known Exploited Vulnerabilities catalogue on 2026-12-16.
discovered_at: "2026-08-06T04:11:48Z"
updated_at: "2026-12-17T04:35:42Z"
event_date: "2026-08-04"
run_id: 2026-08-06T0411Z-intel
priority: high
immediate_action: null
tags: [vulnerabilities, rce, pre-auth, auth-bypass, sqli, patch-available, actively-exploited, cisa-kev]
regions: [global]
sectors: [technology, public-sector, healthcare, finance]
entities: []
techniques: [T1190, T1068]
affected_products: ["Veeam Service Provider Console", "Veeam ONE"]
cves:
  - id: CVE-2026-64633
    cvss: "10.0"
    epss: null
    type: rce
    vector: zero-click
    auth: pre-auth
    status: [patch-available]
    affected: "Veeam ONE 13.0.2.6723 and all earlier version 13 builds"
    fixed: "13.1.0.7034 and 13.0.2.7159"
  - id: CVE-2026-58073
    cvss: "9.5"
    epss: null
    type: auth-bypass
    vector: zero-click
    auth: pre-auth
    status: [exploited, cisa-kev, patch-available]
    affected: "Veeam Service Provider Console 9.2.1.33875 and all earlier version 9 builds"
    fixed: "9.3.0.35057"
  - id: CVE-2026-58072
    cvss: "9.0"
    epss: null
    type: rce
    vector: zero-click
    auth: post-auth
    status: [exploited, cisa-kev, patch-available]
    affected: "Veeam Service Provider Console 9.2.1.33875 and all earlier version 9 builds"
    fixed: "9.3.0.35057"
  - id: CVE-2026-58075
    cvss: "8.7"
    epss: null
    type: info-disclosure
    vector: zero-click
    auth: pre-auth
    status: [patch-available]
    affected: "Veeam ONE 13.0.2.6723 and all earlier version 13 builds"
    fixed: "13.1.0.7034 and 13.0.2.7159"
  - id: CVE-2026-58067
    cvss: "8.7"
    epss: null
    type: dos
    vector: zero-click
    auth: pre-auth
    status: [patch-available]
    affected: "Veeam Service Provider Console 9.2.1.33875 and all earlier version 9 builds"
    fixed: "9.3.0.35057"
  - id: CVE-2026-58074
    cvss: "8.6"
    epss: null
    type: rce
    vector: zero-click
    auth: admin-required
    status: [patch-available]
    affected: "Veeam ONE 13.0.2.6723 and all earlier version 13 builds and Veeam ONE 12.3.0.4670 and all earlier version 12 builds"
    fixed: "13.1.0.7034, 13.0.2.7159 and 12.3.0.7165"
  - id: CVE-2026-64631
    cvss: "8.6"
    epss: null
    type: sqli
    vector: zero-click
    auth: post-auth
    status: [patch-available]
    affected: "Veeam ONE 13.0.2.6723 and all earlier version 13 builds and Veeam ONE 12.3.0.4670 and all earlier version 12 builds"
    fixed: "13.1.0.7034, 13.0.2.7159 and 12.3.0.7165"
  - id: CVE-2026-64632
    cvss: "8.5"
    epss: null
    type: info-disclosure
    vector: zero-click
    auth: post-auth
    status: [patch-available]
    affected: "Veeam ONE 13.0.2.6723 and all earlier version 13 builds and Veeam ONE 12.3.0.4670 and all earlier version 12 builds"
    fixed: "13.1.0.7034, 13.0.2.7159 and 12.3.0.7165"
  - id: CVE-2026-64634
    cvss: "8.4"
    epss: null
    type: priv-esc
    vector: local
    auth: admin-required
    status: [patch-available]
    affected: "Veeam ONE 13.0.2.6723 and all earlier version 13 builds"
    fixed: "13.1.0.7034 and 13.0.2.7159"
  - id: CVE-2026-58071
    cvss: "8.2"
    epss: null
    type: auth-bypass
    vector: zero-click
    auth: pre-auth
    status: [patch-available]
    affected: "Veeam Service Provider Console 9.2.1.33875 and all earlier version 9 builds"
    fixed: "9.3.0.35057"
  - id: CVE-2026-64630
    cvss: "5.3"
    epss: null
    type: info-disclosure
    vector: zero-click
    auth: post-auth
    status: [patch-available]
    affected: "Veeam ONE 13.0.2.6723 and all earlier version 13 builds"
    fixed: "13.1.0.7034 and 13.0.2.7159"
sources:
  - url: "https://www.veeam.com/kb4892"
    publisher: "Veeam (KB4892)"
    date: "2026-08-04"
    role: primary
  - url: "https://www.veeam.com/kb4893"
    publisher: "Veeam (KB4893)"
    date: "2026-08-04"
    role: primary
  - url: "https://www.cert.ssi.gouv.fr/avis/CERTFR-2026-AVI-0968/"
    publisher: "CERT-FR"
    date: "2026-08-05"
    role: corroborating
  - url: "https://advisories.ncsc.nl/advisory?id=NCSC-2026-0276"
    publisher: "NCSC-NL"
    date: "2026-08-05"
    role: corroborating
  - url: "https://cyber.gc.ca/en/alerts-advisories/veeam-security-advisory-av26-777"
    publisher: "Canadian Centre for Cyber Security (AV26-777)"
    date: "2026-08-04"
    role: corroborating
  - url: "https://bishopfox.com/blog/a-guid-is-not-a-credential-unauthenticated-rce-in-veeam-service-provider-console"
    publisher: "Bishop Fox"
    date: "2026-08-26"
    role: corroborating
  - url: "https://www.cisa.gov/news-events/alerts/2026/12/16/cisa-adds-22-known-exploited-vulnerabilities-catalog"
    publisher: "CISA"
    date: "2026-12-16"
    role: corroborating
closed_sources: []
evidence:
  - quote: "A vulnerability allowing remote unauthenticated code execution on the agent host."
    publisher: "Veeam (KB4892)"
  - quote: "impersonate a managed agent and obtain that agent's credentials"
    publisher: "Veeam (KB4893)"
  - quote: "Open-source reporting indicates that CVE-2026-58072 and CVE-2026-58073 are being exploited in the wild."
    publisher: "Canadian Centre for Cyber Security (AV26-777)"
    source_url: "https://cyber.gc.ca/en/alerts-advisories/veeam-security-advisory-av26-777"
  - quote: "Veeam Service Provider Console Authentication Bypass Using an Alternate Path or Channel Vulnerability"
    publisher: "CISA"
    source_url: "https://www.cisa.gov/news-events/alerts/2026/12/16/cisa-adds-22-known-exploited-vulnerabilities-catalog"
verification: multi-source
sourcing_note: "Veeam's two KB articles carry the CVSS v4.0 scores and the affected and fixed builds; CERT-FR restates the affected versions and NCSC-NL the vulnerability descriptions. The exploitation of the two console flaws rests on CISA's catalogue listing of 2026-12-16, which gives no evidence, and on the Canadian Centre's statement of 2026-12-02 citing unnamed open-source reporting; where CERT-FR dates the Veeam ONE bulletin 29 July 2026 and Veeam's page prints 2026-08-04, Veeam's page is followed."
confidence: high
references: []
deep_dive: false
deep_dive_category: null
org_triage: null
classification:
  reliability: A
  credibility: 2
watchlist_hit: false
actions:
  - "Upgrade Veeam Service Provider Console to 9.3.0.35057 now (no 9.2.x backport), because CISA lists CVE-2026-58072 and CVE-2026-58073 as exploited, then search the console's agent-communication logs for a certificate validation failure followed within seconds by a channel replacement for the same agent and a certificate issuance, and open a Veeam support case on a hit."
  - "Upgrade Veeam ONE to 13.1.0.7034, 13.0.2.7159 or, on version 12, 12.3.0.7165."
updates:
  - at: "2026-12-02T21:12:25Z"
    run_id: 2026-12-02T2049Z-intel
    type: update
    summary: >
      The Canadian Centre for Cyber Security says open-source reporting indicates exploitation of
      CVE-2026-58072 and CVE-2026-58073 in Veeam Service Provider Console and names no source. Bishop Fox
      shows that the two console flaws chain into unauthenticated code execution and that the fix has no
      9.2.x backport, and Veeam's Veeam ONE bulletin lists seven CVEs including CVE-2026-64632 and fixed
      builds for versions 13.0.2 and 12.3.
    fields: [body, evidence, sources, sourcing_note, summary, title, headline, cves, actions]
  - at: "2026-12-17T04:35:42Z"
    run_id: 2026-12-17T0355Z-intel
    type: update
    summary: >
      CISA added Veeam Service Provider Console CVE-2026-58072 and CVE-2026-58073 to its Known Exploited
      Vulnerabilities catalogue on 2026-12-16, a second authority for the exploitation the Canadian Centre
      for Cyber Security reported on 2026-12-02.
    fields: [actions, body, cves, evidence, headline, priority, sources, sourcing_note, summary, tags]
migrated_from: null
---

Veeam's two security bulletins of 2026-08-04 list eleven vulnerabilities as of 2026-08-25, the Veeam ONE page's last modification: seven in Veeam ONE and four in Service Provider Console ([Veeam, 2026-08-04](https://www.veeam.com/kb4892)) ([Veeam, 2026-08-04](https://www.veeam.com/kb4893)). CERT-FR carried both products ([CERT-FR, 2026-08-05](https://www.cert.ssi.gouv.fr/avis/CERTFR-2026-AVI-0968/)), NCSC-NL only Service Provider Console ([NCSC-NL, 2026-08-05](https://advisories.ncsc.nl/advisory?id=NCSC-2026-0276)). In Veeam ONE, CVE-2026-64633 allows remote unauthenticated code execution on the agent host and is scored CVSS v4.0 10.0 ([Veeam, 2026-08-04](https://www.veeam.com/kb4892)). Its six siblings score 8.7 to 5.3: an unauthenticated arbitrary file read (CVE-2026-58075), SQL injection (CVE-2026-64631) and capture of the Reporter service account's NTLM credentials (CVE-2026-64632) by a low-privileged user, code execution by a high-privileged user (CVE-2026-58074), local privilege escalation (CVE-2026-64634) and report data retrieved outside a shared link's scope (CVE-2026-64630) ([Veeam, 2026-08-04](https://www.veeam.com/kb4892)). All affect Veeam ONE 13.0.2.6723 and all earlier version 13 builds, with first fixed builds 13.1.0.7034 and 13.0.2.7159, and CVE-2026-58074, CVE-2026-64631 and CVE-2026-64632 also affect 12.3.0.4670 and all earlier version 12 builds, fixed in 12.3.0.7165 ([Veeam, 2026-08-04](https://www.veeam.com/kb4892)).

In Veeam Service Provider Console, CVE-2026-58073 (CVSS v4.0 9.5) allows an unauthenticated attacker to impersonate a managed agent and obtain that agent's credentials, though the vendor's own vector records high attack complexity ([Veeam, 2026-08-04](https://www.veeam.com/kb4893)). CVE-2026-58072 (9.0) permits arbitrary file write on the management server, which can lead to remote code execution; CVE-2026-58067 (8.7) is an unauthenticated memory-exhaustion denial of service; and CVE-2026-58071 (8.2) gives unauthenticated access to the proxied appliance API as Portal Administrator in a short window after an administrator session begins ([Veeam, 2026-08-04](https://www.veeam.com/kb4893)). These affect Service Provider Console 9.2.1.33875 and all earlier version 9 builds, resolved in 9.3.0.35057 ([Veeam, 2026-08-04](https://www.veeam.com/kb4893)).

The Canadian Centre for Cyber Security revised its advisory AV26-777 on 2026-12-02 to say that open-source reporting indicates CVE-2026-58072 and CVE-2026-58073, both in Service Provider Console, are being exploited in the wild, and names no source or victim ([CCCS, 2026-08-04](https://cyber.gc.ca/en/alerts-advisories/veeam-security-advisory-av26-777)). Service Provider Console is the multi-tenant console that managed service providers use to run backups across all of their customers ([Bishop Fox, 2026-08-26](https://bishopfox.com/blog/a-guid-is-not-a-credential-unauthenticated-rce-in-veeam-service-provider-console)).

**Exposure:** the agent channel is TCP/9999, usually internal, while the agents of a provider's customers reach the console through a Veeam Cloud Connect gateway on TCP/6180, internet-facing by design, and the impersonation also needs a currently logged-in agent whose GUID the attacker knows ([Bishop Fox, 2026-08-26](https://bishopfox.com/blog/a-guid-is-not-a-credential-unauthenticated-rce-in-veeam-service-provider-console)).

**Detection:** on an unpatched console the impersonation leaves a certificate validation failure in the console's logs, then a channel replacement for the same agent and a certificate issuance, all inside a second or two, and a 9.3.0 console logs write guards at error level, one of which Bishop Fox treats as the signature of an attempted CVE-2026-58072 exploit ([Bishop Fox, 2026-08-26](https://bishopfox.com/blog/a-guid-is-not-a-credential-unauthenticated-rce-in-veeam-service-provider-console)). Patching does not revoke an agent certificate the console already issued, which Bishop Fox read from the code without reproducing it in the lab, so a hit is a case for Veeam support ([Bishop Fox, 2026-08-26](https://bishopfox.com/blog/a-guid-is-not-a-credential-unauthenticated-rce-in-veeam-service-provider-console)).

**Defender takeaway:** establish which Veeam ONE agent hosts and Service Provider Console instances are reachable from outside the management segment at all, since the unauthenticated flaws decide your risk. Above all these are CVE-2026-64633 on the Veeam ONE agent host ([Veeam, 2026-08-04](https://www.veeam.com/kb4892)) and CVE-2026-58073, which chains with CVE-2026-58072 into unauthenticated code execution on the console ([Bishop Fox, 2026-08-26](https://bishopfox.com/blog/a-guid-is-not-a-credential-unauthenticated-rce-in-veeam-service-provider-console)). CISA lists both console flaws as exploited, so upgrade that console first ([CISA, 2026-12-16](https://www.cisa.gov/news-events/alerts/2026/12/16/cisa-adds-22-known-exploited-vulnerabilities-catalog)). After upgrading, run the log check above.

## Update — 2026-12-02T21:12:25Z

The Canadian Centre for Cyber Security revised its advisory AV26-777 on 2026-12-02 (Update 1) to say that open-source reporting indicates CVE-2026-58072 and CVE-2026-58073 are being exploited in the wild, and names no source, victim or date ([CCCS, 2026-08-04](https://cyber.gc.ca/en/alerts-advisories/veeam-security-advisory-av26-777)).

Bishop Fox shows that the two console flaws chain into unauthenticated remote code execution on the console, proved end to end against Veeam's own binaries, and that the fix ships only in 9.3.0.35057 with no 9.2.x backport ([Bishop Fox, 2026-08-26](https://bishopfox.com/blog/a-guid-is-not-a-credential-unauthenticated-rce-in-veeam-service-provider-console)).

Veeam's Veeam ONE bulletin, last modified 2026-08-25, lists seven CVEs, among them CVE-2026-64632 (CVSS v4.0 8.5), the capture of the Reporter service account's NTLM credentials by a low-privileged user, and the fixed builds 13.0.2.7159 and, for three of the seven, 12.3.0.7165 besides 13.1.0.7034 ([Veeam, 2026-08-04](https://www.veeam.com/kb4892)).

## Update — 2026-12-17T04:35:42Z

CISA added CVE-2026-58072, listed as Veeam Service Provider Console Path Traversal, and CVE-2026-58073, listed as Veeam Service Provider Console Authentication Bypass Using an Alternate Path or Channel, to its Known Exploited Vulnerabilities catalogue on 2026-12-16, on evidence of active exploitation ([CISA, 2026-12-16](https://www.cisa.gov/news-events/alerts/2026/12/16/cisa-adds-22-known-exploited-vulnerabilities-catalog)). The alert names no actor or victim. It is a second authority for the exploitation the Canadian Centre for Cyber Security reported on 2026-12-02 from unnamed open-source reporting ([CCCS, 2026-08-04](https://cyber.gc.ca/en/alerts-advisories/veeam-security-advisory-av26-777)).

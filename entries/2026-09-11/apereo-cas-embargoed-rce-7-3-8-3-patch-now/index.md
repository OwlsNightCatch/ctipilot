---
schema: 1
kind: vulnerability
title: "Apereo CAS 7.3.x: unauthenticated remote code execution through the theme header, fixed in 7.3.8.3, likely used in three SSO compromises in October 2026, no CVE"
headline: "Apereo CAS RCE likely used in three SSO compromises, about 9,000 TOTP seeds taken; no CVE, update to 7.3.9 or 8.0.5"
summary: >
  Apereo's advisory of 2026-09-08 describes an unauthenticated remote code execution flaw in every CAS 7.3.x deployment, reachable through a crafted theme header sent to the public login endpoint, fixed in 7.3.8.3 and without a CVE. CrowdStrike reported on 2026-12-07 three compromises of CAS servers between 2026-10-04 and 2026-10-09 whose likely entry point matches that flaw, one of which took about 9,000 TOTP seeds and SAML and OAuth signing keys. A second Apereo advisory of 2026-12-04 adds fixes in 7.3.9 and 8.0.5 for servers acting as a SAML2 identity provider or an OAuth or OpenID Connect provider.
discovered_at: "2026-09-11T04:36:00Z"
updated_at: "2026-12-10T05:01:51Z"
event_date: "2026-09-08"
run_id: 2026-09-11T0410Z-intel
priority: critical
immediate_action:
  title: "Update every Apereo CAS server, then check it for compromise and rotate what it could read"
  action: >
    CrowdStrike reports three compromises of Apereo CAS single sign-on deployments in October 2026 whose likely entry point is an unauthenticated remote code execution flaw that Apereo fixed in 7.3.8.3 on 2026-09-08 and that has no CVE, so a CVE-keyed scanner does not list it.
    Update every CAS 7.3.x server to 7.3.9 and every 8.0.x server to 8.0.5 now, then on each server that ran a build before 7.3.8.3 with a login endpoint untrusted hosts could reach, review child processes of the Java CAS process and outbound connections, and rotate the SAML and OAuth signing keys, Kerberos keytabs, TOTP secrets and service credentials the server could read wherever anything shows.
tags: [vulnerabilities, rce, pre-auth, actively-exploited, patch-available, ai-abuse]
regions: [global, europe]
sectors: [public-sector, education, technology, finance]
entities: ["product:apereo-cas"]
techniques: [T1190, T1059.004, T1552.004, T1098.004, T1572, T1558.003, T1070.004]
affected_products: ["Apereo CAS"]
cves: []
sources:
  - url: "https://apereo.github.io/2026/09/08/vuln/"
    publisher: "Apereo Community Blog (CAS project)"
    date: "2026-09-08"
    role: primary
  - url: "https://www.crowdstrike.com/en-us/blog/crowdstrike-observed-llm-assisted-campaign-against-apereo-cas/"
    publisher: "CrowdStrike Counter Adversary Operations"
    date: "2026-12-07"
    role: primary
  - url: "https://apereo.github.io/2026/12/04/vuln/"
    publisher: "Apereo Community Blog (CAS project)"
    date: "2026-12-04"
    role: primary
  - url: "https://www.cert.ssi.gouv.fr/avis/CERTFR-2026-AVI-1150/"
    publisher: "CERT-FR / ANSSI (CERTFR-2026-AVI-1150)"
    date: "2026-09-10"
    role: corroborating
closed_sources: []
evidence:
  - quote: "The issue addressed here is not tied or connected to a specific feature or extension of the CAS software, and ultimately will lead to remote code execution attempts. While the affected area largely has to do with UI, the specific nature of the issue has nothing to do with whether the CAS deployment has customized the user interface or runs with a custom theme."
    publisher: "Apereo Community Blog (CAS project)"
    source_url: "https://apereo.github.io/2026/09/08/vuln/"
  - quote: "You are affected if you simply run CAS."
    publisher: "Apereo Community Blog (CAS project)"
    source_url: "https://apereo.github.io/2026/09/08/vuln/"
  - quote: "The issues were originally reported to the CAS project on September 4th, 2026 and fixed on September 8th, 2026."
    publisher: "Apereo Community Blog (CAS project)"
    source_url: "https://apereo.github.io/2026/09/08/vuln/"
  - quote: "The issues (almost entirely driven by AI analysis) were reported to the CAS project by third-party researchers (who decided to remain anonymous) and were then further validated and tested by the CAS security team."
    publisher: "Apereo Community Blog (CAS project)"
    source_url: "https://apereo.github.io/2026/09/08/vuln/"
  - quote: "A vulnerability has been discovered in Apereo CAS. It allows an attacker to cause arbitrary remote code execution. (translated from French)"
    original: "Une vulnérabilité a été découverte dans Apereo CAS. Elle permet à un attaquant de provoquer une exécution de code arbitraire à distance."
    publisher: "CERT-FR / ANSSI"
    source_url: "https://www.cert.ssi.gouv.fr/avis/CERTFR-2026-AVI-1150/"
  - quote: "This vulnerability allows an unauthenticated attacker to execute arbitrary commands on a CAS server by sending a crafted `theme` header to the public login endpoint."
    publisher: "Apereo Community Blog (CAS project)"
    source_url: "https://apereo.github.io/2026/09/08/vuln/"
  - quote: "The likely initial vector was an unauthenticated Spring Expression Language (SpEL) injection vulnerability in Apereo CAS with no assigned CVE"
    publisher: "CrowdStrike Counter Adversary Operations"
    source_url: "https://www.crowdstrike.com/en-us/blog/crowdstrike-observed-llm-assisted-campaign-against-apereo-cas/"
  - quote: "In one case, the threat actor re-exploited the same CAS instance using a SpEL injection in the CAS theme-resolution mechanism"
    publisher: "CrowdStrike Counter Adversary Operations"
    source_url: "https://www.crowdstrike.com/en-us/blog/crowdstrike-observed-llm-assisted-campaign-against-apereo-cas/"
verification: multi-source
sourcing_note: >
  The flaw and the fixes come from Apereo's own advisories and the intrusions from CrowdStrike's first-hand report, which calls the match to the September flaw likely because it did not observe the first exploit directly. CERT-FR also published the September advisory.
confidence: medium
references: []
deep_dive: false
deep_dive_category: null
org_triage: null
classification:
  reliability: A
  credibility: 2
watchlist_hit: false
actions:
  - "Update every Apereo CAS 7.3.x server to 7.3.9 and every 8.0.x server to 8.0.5, with release 7.3.8.3 the floor for the theme-header flaw, and read the running version directly because the flaw has no CVE for a scanner to match, since CrowdStrike links three SSO compromises to it as the likely entry point."
updates:
  - at: "2026-12-10T05:01:51Z"
    run_id: 2026-12-10T0355Z-intel
    type: update
    summary: >
      CrowdStrike reported on 2026-12-07 three compromises of Apereo CAS single sign-on servers between
      2026-10-04 and 2026-10-09 that it links, as the likely entry point, to Apereo's 2026-09-08 advisory,
      which has no CVE, and that advisory now describes the mechanism. A second Apereo advisory of
      2026-12-04 adds fixes in 7.3.9 and 8.0.5 for servers acting as a SAML2, OAuth or OpenID Connect
      provider.
    fields: [actions, body, entities, evidence, headline, immediate_action, priority, sectors, sources, sourcing_note, summary, tags, techniques, title]
migrated_from: null
---

Apereo's advisory of 2026-09-08 describes an unauthenticated remote code execution flaw in the CAS server: a crafted `theme` header sent to the public login endpoint reaches Thymeleaf as part of a view name and ends in unrestricted Spring expression evaluation, so commands run with the privileges of the CAS service account, with no credentials, optional module or user interaction needed; every 7.3.x deployment is affected whatever its configuration and release 7.3.8.3 fixes it ([Apereo, 2026-09-08](https://apereo.github.io/2026/09/08/vuln/)). Anonymous third-party researchers reported the issues on 2026-09-04, which Apereo describes as almost entirely driven by AI analysis ([Apereo, 2026-09-08](https://apereo.github.io/2026/09/08/vuln/)), and CERT-FR carried the advisory on 2026-09-10 ([CERT-FR, 2026-09-10](https://www.cert.ssi.gouv.fr/avis/CERTFR-2026-AVI-1150/)).

CrowdStrike reported on 2026-12-07 three successive compromises of CAS servers between 2026-10-04 and 2026-10-09, at a US logistics company, a multinational insurer and a US insurer, by one unattributed operator that it describes as LLM-assisted and human-guided ([CrowdStrike, 2026-12-07](https://www.crowdstrike.com/en-us/blog/crowdstrike-observed-llm-assisted-campaign-against-apereo-cas/)). It did not observe the first exploit, but every command the operator issued was a child of the Java CAS process, and in one case the operator re-exploited the instance through a theme-resolution expression injection whose characteristics closely match the September advisory, which CrowdStrike takes as the likely entry point in all three and notes has no assigned CVE ([CrowdStrike, 2026-12-07](https://www.crowdstrike.com/en-us/blog/crowdstrike-observed-llm-assisted-campaign-against-apereo-cas/)).

At the logistics company the operator dumped the directory, overwrote four account passwords and generated SSO tickets for six downstream applications. At the multinational insurer it took around 9,000 TOTP seeds from the Oracle MFA database, Kerberos keytabs and SAML and OAuth signing keys, added an SSH key for the service account, tried reverse tunnels through the corporate HTTP proxy and then cleaned up. At the US insurer, on three load-balanced servers, it decrypted stored credentials, Kerberoasted six service accounts, extracted a LAPS password and took a wildcard TLS private key ([CrowdStrike, 2026-12-07](https://www.crowdstrike.com/en-us/blog/crowdstrike-observed-llm-assisted-campaign-against-apereo-cas/)). A second Apereo advisory of 2026-12-04 covers further vulnerabilities in 7.3.x and 8.0.x when the server is a SAML2 identity provider or an OAuth or OpenID Connect provider, with details withheld and fixes in 7.3.9 and 8.0.5 ([Apereo, 2026-12-04](https://apereo.github.io/2026/12/04/vuln/)).

**Exposure:** a CAS 7.3.x server before 7.3.8.3 whose login endpoint untrusted hosts can reach, whatever its configuration ([Apereo, 2026-09-08](https://apereo.github.io/2026/09/08/vuln/)), and for the December advisory a 7.3.x or 8.0.x server below 7.3.9 or 8.0.5 that acts as a SAML2, OAuth or OpenID Connect provider ([Apereo, 2026-12-04](https://apereo.github.io/2026/12/04/vuln/)). The September flaw has no assigned CVE, which CrowdStrike says makes it harder for vulnerability scanners and patch management to detect or prioritize ([CrowdStrike, 2026-12-07](https://www.crowdstrike.com/en-us/blog/crowdstrike-observed-llm-assisted-campaign-against-apereo-cas/)).

**Detection:** process-creation telemetry for children of the Java CAS process, which CrowdStrike says to monitor, and, because it advises egress allowlists for CAS hosts, egress logs for connections the server does not normally make, the corporate proxy included ([CrowdStrike, 2026-12-07](https://www.crowdstrike.com/en-us/blog/crowdstrike-observed-llm-assisted-campaign-against-apereo-cas/)); also new keys in the service account's authorized-keys file, password overwrites and unexpected ticket issuance in directory and CAS logs, and bursts of Kerberos service-ticket requests, which follow from the operator's steps. An update does not invalidate the keys, TOTP seeds and keytabs already taken, so a server exposed before updating needs that review as well.

**Defender takeaway:** update every CAS server to 7.3.9 or 8.0.5 now, check the running version directly, and on any server exposed before updating review children of the CAS process and egress and rotate the signing keys, TOTP secrets, keytabs and service credentials it could read if anything shows.

## Update — 2026-12-10T05:01:51Z

CrowdStrike's report of 2026-12-07 links three compromises of CAS servers between 2026-10-04 and 2026-10-09 to the September flaw as the likely entry point, in one of which the operator re-exploited the instance through a theme-resolution injection whose characteristics closely match the September advisory, and at a multinational insurer the operator took around 9,000 TOTP seeds, Kerberos keytabs and SAML and OAuth signing keys ([CrowdStrike, 2026-12-07](https://www.crowdstrike.com/en-us/blog/crowdstrike-observed-llm-assisted-campaign-against-apereo-cas/)). CrowdStrike recommends updating to release 7.3.8.3 or later, egress allowlists for CAS instances, monitoring for anomalous child processes of the Java CAS process, and suggests considering minimal containers with only the runtime dependencies required and disabling or restricting interpreters such as JShell and Python where not operationally required ([CrowdStrike, 2026-12-07](https://www.crowdstrike.com/en-us/blog/crowdstrike-observed-llm-assisted-campaign-against-apereo-cas/)).

The 2026-09-08 advisory, as read on 2026-12-10, states the mechanism: a crafted theme header sent to the public login endpoint reaches Thymeleaf as part of a view name and ends in unrestricted Spring expression evaluation, with command execution as the CAS service account ([Apereo, 2026-09-08](https://apereo.github.io/2026/09/08/vuln/)). Apereo's advisory of 2026-12-04 covers a series of further vulnerabilities in 7.3.x and 8.0.x that apply when the server is a SAML2 identity provider or an OAuth or OpenID Connect provider, with details withheld and fixes in 7.3.9 and 8.0.5 ([Apereo, 2026-12-04](https://apereo.github.io/2026/12/04/vuln/)).

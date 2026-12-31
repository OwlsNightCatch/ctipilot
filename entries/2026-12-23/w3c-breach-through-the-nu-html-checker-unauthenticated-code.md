---
schema: 1
kind: incident
title: "W3C breach through the Nu HTML Checker: unauthenticated code execution in the self-hosted validator service (CVE-2026-161211)"
headline: "W3C: an attacker entered through its HTML validator; self-hosted checker services need 26.12.22"
summary: >
  W3C says an attacker ran commands on its Nu HTML Checker servers on 2026-12-19 and over 32 hours moved through internal systems, copying hashed account passwords and copying or reading a number of staff and board mailboxes; W3C says it discovered a second, smaller intrusion on 26 December. The project rates the flaw CVSS 9.8, under CVE-2026-161211: anyone running the checker as a web service should upgrade to 26.12.22 and treat an exposed instance as possibly compromised.
discovered_at: "2026-12-23T04:27:00Z"
updated_at: "2026-12-29T04:46:00Z"
event_date: "2026-12-19"
run_id: 2026-12-23T0355Z-intel
priority: notable
immediate_action: null
tags: [vulnerabilities, rce, pre-auth, data-breach, patch-available, actively-exploited, cisa-kev]
regions: [global]
sectors: [technology]
entities: ["incident:w3c-infrastructure-intrusion-2026-12"]
techniques: [T1190, T1059, T1078, T1552.001, T1552.004, T1021.004, T1114.002]
affected_products: ["Nu HTML Checker"]
cves:
  - id: CVE-2026-161211
    cvss: "9.8"
    cvss_version: "3.1"
    type: rce
    vector: zero-click
    auth: pre-auth
    status: [exploited, patch-available, cisa-kev]
    affected: "Nu HTML Checker before 26.12.22 run as a web service"
    fixed: "26.12.22"
sources:
  - url: "https://www.w3.org/blog/2026/security-incident-of-19-20-december-2026/"
    publisher: "W3C"
    date: "2026-12-21"
    role: primary
  - url: "https://github.com/validator/validator/security/advisories/GHSA-h42g-x9f9-rgvr"
    publisher: "validator/validator project advisory"
    date: "2026-12-22"
    role: corroborating
  - url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
    publisher: "CISA Known Exploited Vulnerabilities catalogue"
    date: "2026-12-29"
    role: corroborating
closed_sources: []
evidence:
  - quote: "The attacker got in through a vulnerability in one of our public web services, the Nu HTML Checker"
    publisher: "W3C"
  - quote: "Treat a server that’s been reachable this way as possibly compromised."
    publisher: "validator/validator project advisory"
  - quote: "Validator Nu.Validator Improper Control of Generation of Code Vulnerability"
    publisher: "CISA Known Exploited Vulnerabilities catalogue"
    source_url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
verification: single-source-victim
sourcing_note: >
  The intrusion rests on W3C's own report alone; the flaw, its conditions and the fix rest on the checker project's advisory, which scores it CVSS 9.8.
confidence: high
references: []
deep_dive: false
deep_dive_category: null
org_triage: null
classification:
  reliability: B
  credibility: 2
watchlist_hit: false
actions:
  - "Find every Nu HTML Checker run as a web service (servlet, vnu.war or Docker image), and any service passing untrusted schema URLs to vnu or SimpleDocumentValidator, and upgrade it to 26.12.22, or until then keep it from untrusted clients or have a reverse proxy reject schema and preset values not in the presets file, in query strings and POST bodies; on instances untrusted clients could reach, rotate every credential the checker's service user could read."
updates:
  - at: "2026-12-29T04:46:00Z"
    run_id: 2026-12-29T0355Z-intel
    type: update
    change:
      kind: exploited
      line: "W3C says it discovered a second, smaller intrusion on 26 December; the validator flaw now has CVE-2026-161211, fixed in 26.12.22."
    summary: >
      An update to W3C's post says it discovered a secondary intrusion of smaller scope on 26 December and
      has temporarily disabled more public services, publication tools among them, expecting to reopen
      them in early January. The validator flaw now has CVE-2026-161211, rated critical and fixed in
      26.12.22.
    fields: [body, cves, sourcing_note, summary, title]
  - at: "2026-12-31T04:51:00Z"
    run_id: 2026-12-31T0355Z-intel
    type: update
    internal: true
    summary: >
      CISA lists CVE-2026-161211 in its Known Exploited Vulnerabilities catalog, which the CVE status now
      records.
    fields: [cves, evidence, sources, tags]
migrated_from: null
---
On 19 December an attacker used a flaw in W3C's public Nu HTML Checker to run commands on the validator servers, then over 32 hours reached many internal servers, configuration management and source repositories with SSH keys and system passwords found on the way ([W3C, 2026-12-21](https://www.w3.org/blog/2026/security-incident-of-19-20-december-2026/)). W3C says the directory holding account password hashes was copied, a number of staff and board mailboxes were copied or read, and it detected the intrusion on 20 December through an alert about an access token it had not created ([W3C, 2026-12-21](https://www.w3.org/blog/2026/security-incident-of-19-20-december-2026/)). A later update to the post says W3C discovered a secondary intrusion of smaller scope on 26 December and disabled more public services, publication tools among them, expecting to reopen them in early January ([W3C, 2026-12-21](https://www.w3.org/blog/2026/security-incident-of-19-20-december-2026/)). The project's advisory says that when the checker runs as a web service (`nu.validator.servlet.Main`, `vnu.war` or the Docker image), an unauthenticated request can run arbitrary commands as the service user: the checker fetched and compiled any schema the `schema` and `preset` parameters named, and a Schematron schema became XSLT run by the bundled Saxon 9.1 with Java extension functions enabled ([validator project, 2026-12-22](https://github.com/validator/validator/security/advisories/GHSA-h42g-x9f9-rgvr)). W3C also says internal databases with member and participant records were exposed ([W3C, 2026-12-21](https://www.w3.org/blog/2026/security-incident-of-19-20-december-2026/)). The fix is 26.12.22; the command-line checker is not affected by itself, but a service that passes untrusted schema URLs to it, or to the library class SimpleDocumentValidator, is ([validator project, 2026-12-22](https://github.com/validator/validator/security/advisories/GHSA-h42g-x9f9-rgvr)).

**Exposure:** a self-hosted checker service that untrusted clients can reach; an instance built with the Maven artifact and its Saxon-HE version refuses the Java calls but still lets the request read local files ([validator project, 2026-12-22](https://github.com/validator/validator/security/advisories/GHSA-h42g-x9f9-rgvr)).

**Detection:** access logs of the checker or its reverse proxy for `schema` or `preset` values that are not from the presets file, bearing in mind that a POST body usually does not appear in access logs ([validator project, 2026-12-22](https://github.com/validator/validator/security/advisories/GHSA-h42g-x9f9-rgvr)); on the host, process execution by the checker's service user and new tokens or keys.

**Defender takeaway:** upgrade; until then, either keep the service away from untrusted clients or have a reverse proxy reject every `schema` or `preset` value not in the presets file, in query strings and POST bodies, and treat a server that was reachable as possibly compromised ([validator project, 2026-12-22](https://github.com/validator/validator/security/advisories/GHSA-h42g-x9f9-rgvr)). W3C asks account holders to change their password and any other that reused it, and warns of phishing quoting real W3C conversations and of requests to change bank details ([W3C, 2026-12-21](https://www.w3.org/blog/2026/security-incident-of-19-20-december-2026/)).

## Update — 2026-12-29T04:46:00Z

An update to W3C's post says it discovered a secondary intrusion of smaller scope on 26 December and has temporarily disabled more public services, publication tools among them, expecting to reopen them in early January ([W3C, 2026-12-21](https://www.w3.org/blog/2026/security-incident-of-19-20-december-2026/)). The flaw W3C says its 19 December attacker used now has CVE-2026-161211, which the checker project's advisory, updated 28 December, rates critical and fixes in 26.12.22 ([W3C, 2026-12-21](https://www.w3.org/blog/2026/security-incident-of-19-20-december-2026/), [validator project, 2026-12-22](https://github.com/validator/validator/security/advisories/GHSA-h42g-x9f9-rgvr)).

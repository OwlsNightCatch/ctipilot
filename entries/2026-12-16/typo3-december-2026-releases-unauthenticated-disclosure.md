---
schema: 1
kind: vulnerability
title: "TYPO3 December 2026 release: unauthenticated Form Framework disclosure (CVE-2026-138254) and StaticFileCache PHP injection (CVE-2026-149917)"
headline: "TYPO3 fixes unauthenticated Form Framework disclosure and StaticFileCache PHP injection"
summary: >
  TYPO3's security team published core advisories on 2026-12-15 (fixed in 10.4.64 ELTS, 11.5.58 ELTS, 12.4.53 ELTS, 13.4.42 LTS and 14.3.14 LTS), led by CVE-2026-138254, rated Critical, which lets an unauthenticated visitor read server parameters, environment variables and the site configuration through Form Framework placeholders. The StaticFileCache extension flaw CVE-2026-149917 (Critical) lets an unauthenticated attacker inject PHP on installations with the PHP file generator and the sendCacheControlHeaderRedirectAfterCacheTimeout setting enabled (the default since 15.2.0); it is fixed in 15.2.4 and 16.3.2. No source reports exploitation or a public proof of concept as of 2026-12-16.
discovered_at: "2026-12-16T04:36:30Z"
updated_at: null
event_date: "2026-12-15"
run_id: 2026-12-16T0355Z-intel
priority: notable
immediate_action: null
tags: [vulnerabilities, pre-auth, info-disclosure, rce, patch-available]
regions: [global]
sectors: [public-sector]
entities: ["product:typo3-cms", "product:typo3-staticfilecache"]
techniques: [T1190]
affected_products: ["TYPO3 CMS", "TYPO3 StaticFileCache"]
cves:
  - id: CVE-2026-138254
    cvss: null
    epss: null
    type: info-disclosure
    vector: zero-click
    auth: pre-auth
    status: [patch-available]
    affected: "10.0.0 to 10.4.63, 11.0.0 to 11.5.57, 12.0.0 to 12.4.52, 13.0.0 to 13.4.41, 14.0.0 to 14.3.13"
    fixed: "10.4.64 ELTS, 11.5.58 ELTS, 12.4.53 ELTS, 13.4.42 LTS, 14.3.14 LTS"
  - id: CVE-2026-149821
    cvss: null
    epss: null
    type: logic-flaw
    vector: zero-click
    auth: post-auth
    status: [patch-available]
    affected: "10.0.0 to 10.4.63, 11.0.0 to 11.5.57, 12.0.0 to 12.4.52, 13.0.0 to 13.4.41, 14.0.0 to 14.3.13"
    fixed: "10.4.64 ELTS, 11.5.58 ELTS, 12.4.53 ELTS, 13.4.42 LTS, 14.3.14 LTS"
  - id: CVE-2026-149849
    cvss: null
    epss: null
    type: logic-flaw
    vector: zero-click
    auth: admin-required
    status: [patch-available]
    affected: "10.0.0 to 10.4.63, 11.0.0 to 11.5.57, 12.0.0 to 12.4.52, 13.0.0 to 13.4.41, 14.0.0 to 14.3.13"
    fixed: "10.4.64 ELTS, 11.5.58 ELTS, 12.4.53 ELTS, 13.4.42 LTS, 14.3.14 LTS"
  - id: CVE-2026-149917
    cvss: null
    epss: null
    type: rce
    vector: zero-click
    auth: pre-auth
    status: [patch-available]
    affected: "StaticFileCache 13.0.0 to 15.2.3 and 16.0.0 to 16.3.1, with the PHP file generator in use"
    fixed: "15.2.4, 16.3.2"
sources:
  - url: "https://news.typo3.com/security/advisory/typo3-core-sa-2026-035"
    publisher: "TYPO3 Security Team (TYPO3-CORE-SA-2026-035)"
    date: "2026-12-15"
    role: primary
  - url: "https://news.typo3.com/security/advisory/typo3-core-sa-2026-036"
    publisher: "TYPO3 Security Team (TYPO3-CORE-SA-2026-036)"
    date: "2026-12-15"
    role: primary
  - url: "https://news.typo3.com/security/advisory/typo3-core-sa-2026-040"
    publisher: "TYPO3 Security Team (TYPO3-CORE-SA-2026-040)"
    date: "2026-12-15"
    role: primary
  - url: "https://news.typo3.com/security/advisory/typo3-ext-sa-2026-054"
    publisher: "TYPO3 Security Team (TYPO3-EXT-SA-2026-054)"
    date: "2026-12-15"
    role: primary
closed_sources: []
evidence: []
verification: single-source
sourcing_note: >
  TYPO3's security team is the disclosing vendor and the only source; its advisories give severity and a suggested vector but no CVSS score, and none reports exploitation.
confidence: high
references: ["2026-11-18/typo3-core-security-releases-2026-11-17-installer-chain"]
deep_dive: false
deep_dive_category: null
org_triage: null
classification:
  reliability: A
  credibility: 2
watchlist_hit: false
actions: []
updates:
  - at: "2026-12-20T15:50:14Z"
    run_id: 2026-12-20T1406Z-audit
    type: correction
    summary: >
      The file deletion in TYPO3-CORE-SA-2026-035 needs an upload field in the form, not a combination
      with SA-2026-036, which requires a backend account; where a form has an upload field, the file
      storage is checked for deleted files after updating.
    fields: [body]
migrated_from: null
---

TYPO3-CORE-SA-2026-035 (CVE-2026-138254, rated Critical) says Form Framework finisher options resolved placeholders a second time against the form runtime, which disclosed server parameters, including environment variables, and the site configuration; exploiting it does not require authentication ([TYPO3 Security Team, 2026-12-15](https://news.typo3.com/security/advisory/typo3-core-sa-2026-035)). It affects 10.0.0 to 10.4.63, 11.0.0 to 11.5.57, 12.0.0 to 12.4.52, 13.0.0 to 13.4.41 and 14.0.0 to 14.3.13 and is fixed in 10.4.64 ELTS, 11.5.58 ELTS, 12.4.53 ELTS, 13.4.42 LTS and 14.3.14 LTS ([TYPO3 Security Team, 2026-12-15](https://news.typo3.com/security/advisory/typo3-core-sa-2026-035)). TYPO3-CORE-SA-2026-036 (CVE-2026-149821, High) needs a valid backend user account with access to the form editor or the form content element ([TYPO3 Security Team, 2026-12-15](https://news.typo3.com/security/advisory/typo3-core-sa-2026-036)); TYPO3-CORE-SA-2026-035 adds that, if the form also contains an upload field, unauthenticated attackers can delete files and folders in the file storage up to the storage root ([TYPO3 Security Team, 2026-12-15](https://news.typo3.com/security/advisory/typo3-core-sa-2026-035)). TYPO3-CORE-SA-2026-040 (CVE-2026-149849, High) says a client could switch any request to the Development context unless TYPO3_CONTEXT is set explicitly on the server; in that context all backend administrators are treated as system maintainers and sudo-mode verification is skipped, and the escalation needs a valid backend administrator account ([TYPO3 Security Team, 2026-12-15](https://news.typo3.com/security/advisory/typo3-core-sa-2026-040)).

The StaticFileCache extension advisory TYPO3-EXT-SA-2026-054 (CVE-2026-149917, Critical) says unauthenticated attackers can inject PHP code into a cache file through a crafted request URI if sendCacheControlHeaderRedirectAfterCacheTimeout is enabled, the default since 15.2.0, and only on installations with the PHP file generator enabled ([TYPO3 Security Team, 2026-12-15](https://news.typo3.com/security/advisory/typo3-ext-sa-2026-054)). It affects 13.0.0 to 15.2.3 and 16.0.0 to 16.3.1 and is fixed in 15.2.4 and 16.3.2 ([TYPO3 Security Team, 2026-12-15](https://news.typo3.com/security/advisory/typo3-ext-sa-2026-054)).

**Exposure:** TYPO3 sites on the listed core versions that use the Form Framework with finisher options that reference form fields (a confirmation message or an email subject, for example), where a form that also has an upload field lets an unauthenticated attacker delete files in the file storage, and sites running StaticFileCache with its PHP file generator (`enableGeneratorPhp`) enabled ([TYPO3 Security Team, 2026-12-15](https://news.typo3.com/security/advisory/typo3-core-sa-2026-035); [TYPO3 Security Team, 2026-12-15](https://news.typo3.com/security/advisory/typo3-ext-sa-2026-054)).

**Detection:** web logs for form submissions whose field values contain template-placeholder syntax such as `{request.serverParams}` ([TYPO3 Security Team, 2026-12-15](https://news.typo3.com/security/advisory/typo3-core-sa-2026-035)), requests that carry a `TYPO3-Context` HTTP header ([TYPO3 Security Team, 2026-12-15](https://news.typo3.com/security/advisory/typo3-core-sa-2026-040)), and requests with PHP-like content in the URI on StaticFileCache sites; cache files in typo3temp/assets/tx_staticfilecache/ whose request-URI-derived content holds PHP code, which the update does not clean up ([TYPO3 Security Team, 2026-12-15](https://news.typo3.com/security/advisory/typo3-ext-sa-2026-054)).

**Defender takeaway:** update the core and the extension, then remove all generated static files by flushing the StaticFileCache, because cache files written before the update may still contain injected code ([TYPO3 Security Team, 2026-12-15](https://news.typo3.com/security/advisory/typo3-ext-sa-2026-054)); on an exposed Form Framework site, rotate the secrets held in environment variables and the site configuration after updating, because the flaw lets an unauthenticated visitor read them, and where a form has an upload field, check the file storage against a backup for deleted files and folders ([TYPO3 Security Team, 2026-12-15](https://news.typo3.com/security/advisory/typo3-core-sa-2026-035)), and set TYPO3_CONTEXT explicitly in the server environment, which TYPO3 advises ([TYPO3 Security Team, 2026-12-15](https://news.typo3.com/security/advisory/typo3-core-sa-2026-040)). No source reports exploitation or a public proof of concept as of 2026-12-16.

## Correction — 2026-12-20T15:50:14Z

TYPO3-CORE-SA-2026-035 does not tie the file deletion to SA-2026-036: if the form also contains an upload field, an attacker can delete files and folders in the file storage up to the storage root, and no authentication is needed ([TYPO3 Security Team, 2026-12-15](https://news.typo3.com/security/advisory/typo3-core-sa-2026-035)). Where a form has an upload field, check the file storage against a backup for deleted files and folders after updating ([TYPO3 Security Team, 2026-12-15](https://news.typo3.com/security/advisory/typo3-core-sa-2026-035)).

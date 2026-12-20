# review entries/2026-12-16/typo3-december-2026-releases-unauthenticated-disclosure.md against ccc202add47dabdf239dd37ccb8f46ecef5bba49 for 2026-12-20T1406Z-audit: current state and every change whole; collapsed: sources 4/4, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "TYPO3 December 2026 release: unauthenticated Form Framework disclosure (CVE-2026-138254) and StaticFileCache PHP injection (CVE-2026-149917)"
    5  headline: "TYPO3 fixes unauthenticated Form Framework disclosure and StaticFileCache PHP injection"
    6  summary: >
    7    TYPO3's security team published core advisories on 2026-12-15 (fixed in 10.4.64 ELTS, 11.5.58 ELTS, 12.4.53 ELTS, 13.4.42 LTS and 14.3.14 LTS), led by CVE-2026-138254, rated Critical, which lets an unauthenticated visitor read server parameters, environment variables and the site configuration through Form Framework placeholders. The StaticFileCache extension flaw CVE-2026-149917 (Critical) lets an unauthenticated attacker inject PHP on installations with the PHP file generator and the sendCacheControlHeaderRedirectAfterCacheTimeout setting enabled (the default since 15.2.0); it is fixed in 15.2.4 and 16.3.2. No source reports exploitation or a public proof of concept as of 2026-12-16.
    8  discovered_at: "2026-12-16T04:36:30Z"
    9  updated_at: null
   10  event_date: "2026-12-15"
   11  run_id: 2026-12-16T0355Z-intel
   12  priority: notable
   13  immediate_action: null
   14  tags: [vulnerabilities, pre-auth, info-disclosure, rce, patch-available]
   15  regions: [global]
   16  sectors: [public-sector]
   17  entities: ["product:typo3-cms", "product:typo3-staticfilecache"]
   18  techniques: [T1190]
   19  affected_products: ["TYPO3 CMS", "TYPO3 StaticFileCache"]
   20  cves:
   21    - id: CVE-2026-138254
   22      cvss: null
   23      epss: null
   24      type: info-disclosure
   25      vector: zero-click
   26      auth: pre-auth
   27      status: [patch-available]
   28      affected: "10.0.0 to 10.4.63, 11.0.0 to 11.5.57, 12.0.0 to 12.4.52, 13.0.0 to 13.4.41, 14.0.0 to 14.3.13"
   29      fixed: "10.4.64 ELTS, 11.5.58 ELTS, 12.4.53 ELTS, 13.4.42 LTS, 14.3.14 LTS"
   30    - id: CVE-2026-149821
   31      cvss: null
   32      epss: null
   33      type: logic-flaw
   34      vector: zero-click
   35      auth: post-auth
   36      status: [patch-available]
   37      affected: "10.0.0 to 10.4.63, 11.0.0 to 11.5.57, 12.0.0 to 12.4.52, 13.0.0 to 13.4.41, 14.0.0 to 14.3.13"
   38      fixed: "10.4.64 ELTS, 11.5.58 ELTS, 12.4.53 ELTS, 13.4.42 LTS, 14.3.14 LTS"
   39    - id: CVE-2026-149849
   40      cvss: null
   41      epss: null
   42      type: logic-flaw
   43      vector: zero-click
   44      auth: admin-required
   45      status: [patch-available]
   46      affected: "10.0.0 to 10.4.63, 11.0.0 to 11.5.57, 12.0.0 to 12.4.52, 13.0.0 to 13.4.41, 14.0.0 to 14.3.13"
   47      fixed: "10.4.64 ELTS, 11.5.58 ELTS, 12.4.53 ELTS, 13.4.42 LTS, 14.3.14 LTS"
   48    - id: CVE-2026-149917
   49      cvss: null
   50      epss: null
   51      type: rce
   52      vector: zero-click
   53      auth: pre-auth
   54      status: [patch-available]
   55      affected: "StaticFileCache 13.0.0 to 15.2.3 and 16.0.0 to 16.3.1, with the PHP file generator in use"
   56      fixed: "15.2.4, 16.3.2"
   57  sources:
        … 4 sources record(s) unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, lines 58-73
   74  closed_sources: []
   75  evidence: []
   76  verification: single-source
   77  sourcing_note: >
   78    TYPO3's security team is the disclosing vendor and the only source; its advisories give severity and a suggested vector but no CVSS score, and none reports exploitation.
   79  confidence: high
   80  references: ["2026-11-18/typo3-core-security-releases-2026-11-17-installer-chain"]
   81  deep_dive: false
   82  deep_dive_category: null
   83  org_triage: null
   84  classification:
   85    reliability: A
   86    credibility: 2
   87  watchlist_hit: false
   88  actions: []
   89  updates:
   90    - at: "2026-12-20T15:50:14Z"
   91      run_id: 2026-12-20T1406Z-audit
   92      type: correction
   93      summary: >
   94        The file deletion in TYPO3-CORE-SA-2026-035 needs an upload field in the form, not a combination
   95        with SA-2026-036, which requires a backend account; where a form has an upload field, the file
   96        storage is checked for deleted files after updating.
   97      fields: [body]
   98  migrated_from: null
   99  ---
  100  
  101  TYPO3-CORE-SA-2026-035 (CVE-2026-138254, rated Critical) says Form Framework finisher options resolved placeholders a second time against the form runtime, which disclosed server parameters, including environment variables, and the site configuration; exploiting it does not require authentication ([TYPO3 Security Team, 2026-12-15](https://news.typo3.com/security/advisory/typo3-core-sa-2026-035)). It affects 10.0.0 to 10.4.63, 11.0.0 to 11.5.57, 12.0.0 to 12.4.52, 13.0.0 to 13.4.41 and 14.0.0 to 14.3.13 and is fixed in 10.4.64 ELTS, 11.5.58 ELTS, 12.4.53 ELTS, 13.4.42 LTS and 14.3.14 LTS ([TYPO3 Security Team, 2026-12-15](https://news.typo3.com/security/advisory/typo3-core-sa-2026-035)). TYPO3-CORE-SA-2026-036 (CVE-2026-149821, High) needs a valid backend user account with access to the form editor or the form content element ([TYPO3 Security Team, 2026-12-15](https://news.typo3.com/security/advisory/typo3-core-sa-2026-036)); TYPO3-CORE-SA-2026-035 adds that, if the form also contains an upload field, unauthenticated attackers can delete files and folders in the file storage up to the storage root ([TYPO3 Security Team, 2026-12-15](https://news.typo3.com/security/advisory/typo3-core-sa-2026-035)). TYPO3-CORE-SA-2026-040 (CVE-2026-149849, High) says a client could switch any request to the Development context unless TYPO3_CONTEXT is set explicitly on the server; in that context all backend administrators are treated as system maintainers and sudo-mode verification is skipped, and the escalation needs a valid backend administrator account ([TYPO3 Security Team, 2026-12-15](https://news.typo3.com/security/advisory/typo3-core-sa-2026-040)).
  102  
  103  The StaticFileCache extension advisory TYPO3-EXT-SA-2026-054 (CVE-2026-149917, Critical) says unauthenticated attackers can inject PHP code into a cache file through a crafted request URI if sendCacheControlHeaderRedirectAfterCacheTimeout is enabled, the default since 15.2.0, and only on installations with the PHP file generator enabled ([TYPO3 Security Team, 2026-12-15](https://news.typo3.com/security/advisory/typo3-ext-sa-2026-054)). It affects 13.0.0 to 15.2.3 and 16.0.0 to 16.3.1 and is fixed in 15.2.4 and 16.3.2 ([TYPO3 Security Team, 2026-12-15](https://news.typo3.com/security/advisory/typo3-ext-sa-2026-054)).
  104  
  105  **Exposure:** TYPO3 sites on the listed core versions that use the Form Framework with finisher options that reference form fields (a confirmation message or an email subject, for example), where a form that also has an upload field lets an unauthenticated attacker delete files in the file storage, and sites running StaticFileCache with its PHP file generator (`enableGeneratorPhp`) enabled ([TYPO3 Security Team, 2026-12-15](https://news.typo3.com/security/advisory/typo3-core-sa-2026-035); [TYPO3 Security Team, 2026-12-15](https://news.typo3.com/security/advisory/typo3-ext-sa-2026-054)).
  106  
  107  **Detection:** web logs for form submissions whose field values contain template-placeholder syntax such as `{request.serverParams}` ([TYPO3 Security Team, 2026-12-15](https://news.typo3.com/security/advisory/typo3-core-sa-2026-035)), requests that carry a `TYPO3-Context` HTTP header ([TYPO3 Security Team, 2026-12-15](https://news.typo3.com/security/advisory/typo3-core-sa-2026-040)), and requests with PHP-like content in the URI on StaticFileCache sites; cache files in typo3temp/assets/tx_staticfilecache/ whose request-URI-derived content holds PHP code, which the update does not clean up ([TYPO3 Security Team, 2026-12-15](https://news.typo3.com/security/advisory/typo3-ext-sa-2026-054)).
  108  
  109  **Defender takeaway:** update the core and the extension, then remove all generated static files by flushing the StaticFileCache, because cache files written before the update may still contain injected code ([TYPO3 Security Team, 2026-12-15](https://news.typo3.com/security/advisory/typo3-ext-sa-2026-054)); on an exposed Form Framework site, rotate the secrets held in environment variables and the site configuration after updating, because the flaw lets an unauthenticated visitor read them, and where a form has an upload field, check the file storage against a backup for deleted files and folders ([TYPO3 Security Team, 2026-12-15](https://news.typo3.com/security/advisory/typo3-core-sa-2026-035)), and set TYPO3_CONTEXT explicitly in the server environment, which TYPO3 advises ([TYPO3 Security Team, 2026-12-15](https://news.typo3.com/security/advisory/typo3-core-sa-2026-040)). No source reports exploitation or a public proof of concept as of 2026-12-16.
  110  
  111  ## Correction — 2026-12-20T15:50:14Z
  112  
  113  TYPO3-CORE-SA-2026-035 does not tie the file deletion to SA-2026-036: if the form also contains an upload field, an attacker can delete files and folders in the file storage up to the storage root, and no authentication is needed ([TYPO3 Security Team, 2026-12-15](https://news.typo3.com/security/advisory/typo3-core-sa-2026-035)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain ccc202add47dabdf239dd37ccb8f46ecef5bba49: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -89 +89,9 @@ actions: []
updates:
  [-[]-]{+- at: "2026-12-20T15:50:14Z"+}
{+    run_id: 2026-12-20T1406Z-audit+}
{+    type: correction+}
{+    summary: >+}
{+      The file deletion in TYPO3-CORE-SA-2026-035 needs an upload field in the form, not a combination+}
{+      with SA-2026-036, which requires a backend account; where a form has an upload field, the file+}
{+      storage is checked for deleted files after updating.+}
{+    fields: [body]+}
@@ -93 +101 @@ migrated_from: null
… form content element ([TYPO3 Security Team, 2026-12-15](https://news.typo3.com/security/advisory/typo3-core-sa-2026-036)); TYPO3-CORE-SA-2026-035 adds that, [-combined with 036,-]{+if the form also contains an upload field,+} unauthenticated attackers [-could also-]{+can+} delete files and folders in the file storage {+up to the storage root+} ([TYPO3 Security Team, 2026-12-15](https://news.typo3.com/security/advisory/typo3-core-sa-2026-035)). TYPO3-CORE-SA-2026-040 (CVE-2026-149849, High) says a client …
@@ -97 +105 @@ The StaticFileCache extension advisory TYPO3-EXT-SA-2026-054 (CVE-2026-149917, C
… fields (a confirmation message or an email subject, for example), {+where a form that also has an upload field lets an unauthenticated attacker delete files in the file storage,+} and sites running StaticFileCache with its PHP file generator (`enableGeneratorPhp`) …
@@ -101 +109,5 @@ The StaticFileCache extension advisory TYPO3-EXT-SA-2026-054 (CVE-2026-149917, C
… after updating, because the flaw lets an unauthenticated visitor read [-them-]{+them, and where a form has an upload field, check the file storage against a backup for deleted files and folders+} ([TYPO3 Security Team, 2026-12-15](https://news.typo3.com/security/advisory/typo3-core-sa-2026-035)), and set TYPO3_CONTEXT explicitly in the …

{+## Correction — 2026-12-20T15:50:14Z+}

{+TYPO3-CORE-SA-2026-035 does not tie the file deletion to SA-2026-036: if the form … (42 words, whole in the current state above) … the storage root, and no authentication is needed ([TYPO3 Security Team, 2026-12-15](https://news.typo3.com/security/advisory/typo3-core-sa-2026-035)).+}

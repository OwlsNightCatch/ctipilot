# review entries/2026-12-29/cve-2026-160819-and-cve-2026-160938-xwiki-guest-code.md against f218f53cb69b0c1cddd97e6c03f48dd232f86e91 for 2026-12-27T1406Z-audit: current state and every change whole; collapsed: sources 5/9, evidence 2/2, updates 1/2, sections 1/2 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "XWiki: guest code execution through WikiManager.CreateWiki, dashboards and notification preferences, and OIDC login with unverified tokens"
    5  headline: "XWiki: guest code execution and an OIDC login bypass; upgrade platform and authenticator"
    6  summary: >
    7    By default, unauthenticated visitors can run code on XWiki through WikiManager.CreateWiki and two further flaws, and the OpenID Connect Authenticator can accept unverified tokens. Upgrade XWiki and move the authenticator to 2.26.0.
    8  discovered_at: "2026-12-29T04:39:00Z"
    9  updated_at: "2026-12-31T04:50:55Z"
   10  event_date: "2026-12-28"
   11  run_id: 2026-12-29T0355Z-intel
   12  priority: notable
   13  immediate_action: null
   14  tags: [vulnerabilities, rce, auth-bypass, pre-auth, default-config, poc-public, patch-available]
   15  regions: [global]
   16  sectors: [technology]
   17  entities:
   18    - product:xwiki
   19    - product:xwiki-openid-connect-authenticator
   20  techniques: [T1190, T1606]
   21  affected_products: ["XWiki Platform", "XWiki OpenID Connect Authenticator"]
   22  cves:
   23    - id: CVE-2026-160819
   24      cvss: "9.3"
   25      cvss_version: "4.0"
   26      type: rce
   27      vector: zero-click
   28      auth: pre-auth
   29      status: [patch-available]
   30      affected: "XWiki 5.4 before 16.10.18; 17.0.0-rc-1 before 17.10.9; 18.0.0-rc-1 before 18.4.0-rc-1"
   31      fixed: "16.10.18, 17.10.9, 18.4.0-rc-1"
   32    - id: CVE-2026-160938
   33      cvss: "9.3"
   34      cvss_version: "4.0"
   35      type: auth-bypass
   36      vector: zero-click
   37      auth: pre-auth
   38      status: [patch-available]
   39      affected: "OpenID Connect Authenticator 2.8.1 before 2.26.0, on instances that authenticate users with it"
   40      fixed: "2.26.0"
   41    - id: CVE-2026-161903
   42      cvss: null
   43      type: rce
   44      vector: zero-click
   45      auth: pre-auth
   46      status: [patch-available]
   47      affected: "XWiki since 3.0-milestone-1 (dashboard gadget titles)"
   48      fixed: "16.10.18, 17.10.9, 18.4.0"
   49    - id: CVE-2026-161908
   50      cvss: null
   51      type: rce
   52      vector: zero-click
   53      auth: pre-auth
   54      status: [patch-available]
   55      affected: "XWiki since 13.2-rc-1 (notification preferences sheet)"
   56      fixed: "16.10.18, 17.10.9, 18.4.0"
   57    - id: CVE-2026-152679
   58      cvss: "9.3"
   59      cvss_version: "4.0"
   60      type: rce
   61      vector: zero-click
   62      auth: pre-auth
   63      status: [poc-public, patch-available]
   64      affected: "XWiki from 5.3-milestone-2 (WikiManager pages)"
   65      fixed: "16.10.18, 17.10.9, 18.4.0"
   66    - id: CVE-2026-148717
   67      cvss: "9.2"
   68      cvss_version: "4.0"
   69      type: rce
   70      vector: zero-click
   71      auth: pre-auth
   72      status: [patch-available]
   73      affected: "XWiki from 3.5-milestone-1, only with the Extension Repository Application and Server installed, which is not the default"
   74      fixed: "16.10.18, 17.10.10, 18.4.1, 18.5.0-rc-1"
   75    - id: CVE-2026-149710
   76      cvss: "9.2"
   77      cvss_version: "4.0"
   78      type: rce
   79      vector: zero-click
   80      auth: pre-auth
   81      status: [patch-available]
   82      affected: "XWiki from 1.1-rc-2, only when the wiki uses several languages and shows the EditTranslations panel"
   83      fixed: "16.10.18, 17.10.10, 18.4.1, 18.5.0-rc-1"
   84  sources:
        … 5 sources record(s) unchanged since f218f53cb69b0c1cddd97e6c03f48dd232f86e91, lines 85-104
  105    - url: "https://github.com/xwiki/xwiki-platform/security/advisories/GHSA-p7gw-pf6q-2q8x"
  106      publisher: "XWiki (project advisory)"
  107      date: "2026-12-15"
  108      role: primary
  109    - url: "https://security-hub.ncsc.admin.ch/#/posts/13402"
  110      publisher: "NCSC Switzerland (Cyber Security Hub)"
  111      date: "2026-12-21"
  112      role: corroborating
  113    - url: "https://github.com/xwiki/xwiki-platform/security/advisories/GHSA-r68m-9j4f-xcvp"
  114      publisher: "XWiki (project advisory)"
  115      date: "2026-12-09"
  116      role: primary
  117    - url: "https://github.com/xwiki/xwiki-platform/security/advisories/GHSA-hcvw-m582-qfw5"
  118      publisher: "XWiki (project advisory)"
  119      date: "2026-12-10"
  120      role: primary
  121  closed_sources: []
  122  evidence:
        … 2 evidence record(s) unchanged since f218f53cb69b0c1cddd97e6c03f48dd232f86e91, lines 123-128
  129  verification: single-source
  130  sourcing_note: "Each flaw rests on the project's own advisory."
  131  confidence: high
  132  references: []
  133  deep_dive: false
  134  deep_dive_category: null
  135  org_triage: null
  136  classification:
  137    reliability: A
  138    credibility: 2
  139  surface_hit: false
  140  actions:
  141    - "Upgrade XWiki to the current release of your branch (16.10.18, 17.10.10 or 18.4.1 fix these guest flaws); where wikis are not created, delete the page WikiManager.CreateWiki now."
  142    - "Upgrade the OpenID Connect Authenticator to 2.26.0 (2.25.3 is a partial fix and there is no workaround)."
  143  updates:
  144  … 2026-12-31T04:50:55Z update: XWiki published two more flaws that need no account on 29 December, CVE-2026-161903 (dashboard gadget titles) and CVE-2026-161908 (notification preferences sheet); fixes are in 16.10.18, 17.10.9 and 18.4.0.
  152    - at: "2026-12-31T07:44:21Z"
  153      run_id: 2026-12-27T1406Z-audit
  154      type: improvement
  155      summary: >
  156        A proof of concept exists for another flaw that lets guests run code in a standard setup,
  157        CVE-2026-152679 (CVSS 9.3).
  158      fields: [actions, body, cves, sources, tags]
  159  migrated_from: null
  160  ---
  161  
  162  Anyone with view right on the page `WikiManager.CreateWiki`, which unauthenticated users have by default, can run code on the server with the rights of that page's author through the `wikiId` URL parameter ([XWiki, 2026-12-28](https://github.com/xwiki/xwiki-platform/security/advisories/GHSA-4q5f-cqm8-gc83)). Separately, the OpenID Connect Authenticator can accept an ID token without verifying its signature, so an unauthenticated attacker can log in as any user, administrators included, and then run code ([XWiki contrib, 2026-12-28](https://github.com/xwiki-contrib/oidc/security/advisories/GHSA-89rh-j7g3-3hrm)).
  163  
  164  **Exposure:** XWiki before the fixed releases: the wiki-creation flaw from 5.4 ([XWiki (project advisory), 2026-12-28](https://github.com/xwiki/xwiki-platform/security/advisories/GHSA-4q5f-cqm8-gc83)), gadget titles from 3.0-milestone-1 and notification preferences from 13.2-rc-1 ([XWiki, 2026-12-29](https://github.com/xwiki/xwiki-platform/security/advisories/GHSA-wf4j-mqqr-3jm2); [XWiki, 2026-12-29](https://github.com/xwiki/xwiki-platform/security/advisories/GHSA-rjhx-rfp9-55j5)); the OpenID Connect flaw (CVE-2026-160938) only on instances that authenticate users with the authenticator from 2.8.1 before 2.26.0 ([XWiki contrib, 2026-12-28](https://github.com/xwiki-contrib/oidc/security/advisories/GHSA-89rh-j7g3-3hrm)).
  165  
  166  **Detection:** web access logs for requests to `WikiManager/CreateWiki` carrying a `wikiId` value from anonymous clients, for guest requests to the JoinWiki, LeaveWiki and WikiActivityServiceCode pages with macro braces in `wikiId` or `wikiName` ([NCSC Switzerland, 2026-12-21](https://security-hub.ncsc.admin.ch/#/posts/13402)), and administrator sign-ins that no identity-provider log explains.
  167  
  168  **Defender takeaway:** move off 16.10: four flaws published in 2026 have no fix there. Releases 17.10.11, 18.4.3 or 18.10.0 and later (on 18.5 to 18.9, from 18.7.0) fix all 13 advisories of 15 to 17 December, of which 16.10.18 covers 12, and as of 17 December current releases listed further embargoed fixes ([WZ-IT, 2026-12-18](https://wz-it.com/en/blog/xwiki-vulnerabilities-december-2026-unauthenticated-rce/)).
  169  
  170  ## Update — 2026-12-31T04:50:55Z   … unchanged since f218f53cb69b0c1cddd97e6c03f48dd232f86e91, 50 words, lines 170-173
  174  ## Improvement — 2026-12-31T07:44:21Z
  175  
  176  A proof of concept exists for another flaw that lets guests run code in a standard setup, CVE-2026-152679 (CVSS 9.3) ([NCSC Switzerland, 2026-12-21](https://security-hub.ncsc.admin.ch/#/posts/13402)). It is fixed in 16.10.18, 17.10.9 and 18.4.0 ([XWiki, 2026-12-15](https://github.com/xwiki/xwiki-platform/security/advisories/GHSA-p7gw-pf6q-2q8x)).
  177  
  178  Two more need the later 17.10.10 or 18.4.1 on the newer branches: CVE-2026-148717, where the Extension Repository Application is installed ([XWiki, 2026-12-09](https://github.com/xwiki/xwiki-platform/security/advisories/GHSA-r68m-9j4f-xcvp)), and CVE-2026-149710, on multilingual wikis that show the translation panel ([XWiki, 2026-12-10](https://github.com/xwiki/xwiki-platform/security/advisories/GHSA-hcvw-m582-qfw5)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain f218f53cb69b0c1cddd97e6c03f48dd232f86e91: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -14 +14 @@ immediate_action: null
tags: [vulnerabilities, rce, auth-bypass, pre-auth, default-config, {+poc-public,+} patch-available]
@@ -56,0 +57,27 @@ cves:
  {+- id: CVE-2026-152679+}
{+    cvss: "9.3"+}
{+    cvss_version: "4.0"+}
{+    type: rce+}
{+    vector: zero-click+}
{+    auth: pre-auth+}
{+    status: [poc-public, patch-available]+}
{+    affected: "XWiki from 5.3-milestone-2 (WikiManager pages)"+}
{+    fixed: "16.10.18, 17.10.9, 18.4.0"+}
{+  - id: CVE-2026-148717+}
{+    cvss: "9.2"+}
{+    cvss_version: "4.0"+}
{+    type: rce+}
{+    vector: zero-click+}
{+    auth: pre-auth+}
{+    status: [patch-available]+}
{+    affected: "XWiki from 3.5-milestone-1, only with the Extension Repository Application and Server installed, which is not the default"+}
{+    fixed: "16.10.18, 17.10.10, 18.4.1, 18.5.0-rc-1"+}
{+  - id: CVE-2026-149710+}
{+    cvss: "9.2"+}
{+    cvss_version: "4.0"+}
{+    type: rce+}
{+    vector: zero-click+}
{+    auth: pre-auth+}
{+    status: [patch-available]+}
{+    affected: "XWiki from 1.1-rc-2, only when the wiki uses several languages and shows the EditTranslations panel"+}
{+    fixed: "16.10.18, 17.10.10, 18.4.1, 18.5.0-rc-1"+}
@@ -77,0 +105,16 @@ sources:
  {+- url: "https://github.com/xwiki/xwiki-platform/security/advisories/GHSA-p7gw-pf6q-2q8x"+}
{+    publisher: "XWiki (project advisory)"+}
{+    date: "2026-12-15"+}
{+    role: primary+}
{+  - url: "https://security-hub.ncsc.admin.ch/#/posts/13402"+}
{+    publisher: "NCSC Switzerland (Cyber Security Hub)"+}
{+    date: "2026-12-21"+}
{+    role: corroborating+}
{+  - url: "https://github.com/xwiki/xwiki-platform/security/advisories/GHSA-r68m-9j4f-xcvp"+}
{+    publisher: "XWiki (project advisory)"+}
{+    date: "2026-12-09"+}
{+    role: primary+}
{+  - url: "https://github.com/xwiki/xwiki-platform/security/advisories/GHSA-hcvw-m582-qfw5"+}
{+    publisher: "XWiki (project advisory)"+}
{+    date: "2026-12-10"+}
{+    role: primary+}
@@ -98 +141 @@ actions:
… "Upgrade XWiki to the current release of your branch (16.10.18, [-17.10.9-]{+17.10.10+} or [-18.4.0-]{+18.4.1+} fix these guest flaws); where wikis are not created, delete …
@@ -108,0 +152,7 @@ updates:
  {+- at: "2026-12-31T07:44:21Z"+}
{+    run_id: 2026-12-27T1406Z-audit+}
{+    type: improvement+}
{+    summary: >+}
{+      A proof of concept exists for another flaw that lets guests run code in a standard setup,+}
{+      CVE-2026-152679 (CVSS 9.3).+}
{+    fields: [actions, body, cves, sources, tags]+}
@@ -116 +166 @@ Anyone with view right on the page `WikiManager.CreateWiki`, which unauthenticat
… requests to `WikiManager/CreateWiki` carrying a `wikiId` value from anonymous clients, {+for guest requests to the JoinWiki, LeaveWiki and WikiActivityServiceCode pages with macro braces in `wikiId` or `wikiName` ([NCSC Switzerland, 2026-12-21](https://security-hub.ncsc.admin.ch/#/posts/13402)),+} and administrator sign-ins that no identity-provider log explains.
@@ -122,0 +173,6 @@ XWiki published two more flaws that need no account on 29 December: code executi

{+## Improvement — 2026-12-31T07:44:21Z+}

{+A proof of concept exists for another flaw that lets guests run code in a standard setup, CVE-2026-152679 (CVSS 9.3) ([NCSC Switzerland, 2026-12-21](https://security-hub.ncsc.admin.ch/#/posts/13402)). It is fixed in 16.10.18, 17.10.9 and 18.4.0 ([XWiki, 2026-12-15](https://github.com/xwiki/xwiki-platform/security/advisories/GHSA-p7gw-pf6q-2q8x)).+}

{+Two more need the later 17.10.10 or 18.4.1 on the newer branches: CVE-2026-148717, where the Extension Repository Application is installed ([XWiki, 2026-12-09](https://github.com/xwiki/xwiki-platform/security/advisories/GHSA-r68m-9j4f-xcvp)), and CVE-2026-149710, on multilingual wikis that show the translation panel ([XWiki, 2026-12-10](https://github.com/xwiki/xwiki-platform/security/advisories/GHSA-hcvw-m582-qfw5)).+}

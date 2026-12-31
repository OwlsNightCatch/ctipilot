# review entries/2026-12-29/cve-2026-160819-and-cve-2026-160938-xwiki-guest-code.md against 0a54ccab45c2fc1658d5dd68a29500d2a53afa97 for 2026-12-31T0355Z-intel: current state and every change whole; collapsed: sources 3/5, evidence 2/2, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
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
   14  tags: [vulnerabilities, rce, auth-bypass, pre-auth, default-config, patch-available]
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
   57  sources:
        … 3 sources record(s) unchanged since 0a54ccab45c2fc1658d5dd68a29500d2a53afa97, lines 58-69
   70    - url: "https://github.com/xwiki/xwiki-platform/security/advisories/GHSA-wf4j-mqqr-3jm2"
   71      publisher: "XWiki (project advisory)"
   72      date: "2026-12-29"
   73      role: primary
   74    - url: "https://github.com/xwiki/xwiki-platform/security/advisories/GHSA-rjhx-rfp9-55j5"
   75      publisher: "XWiki (project advisory)"
   76      date: "2026-12-29"
   77      role: primary
   78  closed_sources: []
   79  evidence:
        … 2 evidence record(s) unchanged since 0a54ccab45c2fc1658d5dd68a29500d2a53afa97, lines 80-85
   86  verification: single-source
   87  sourcing_note: "Each flaw rests on the project's own advisory."
   88  confidence: high
   89  references: []
   90  deep_dive: false
   91  deep_dive_category: null
   92  org_triage: null
   93  classification:
   94    reliability: A
   95    credibility: 2
   96  surface_hit: false
   97  actions:
   98    - "Upgrade XWiki to the current release of your branch (16.10.18, 17.10.9 or 18.4.0 fix these guest flaws); where wikis are not created, delete the page WikiManager.CreateWiki now."
   99    - "Upgrade the OpenID Connect Authenticator to 2.26.0 (2.25.3 is a partial fix and there is no workaround)."
  100  updates:
  101    - at: "2026-12-31T04:50:55Z"
  102      run_id: 2026-12-31T0355Z-intel
  103      type: update
  104      summary: >
  105        XWiki published two more flaws that need no account on 29 December: code execution through dashboard
  106        gadget titles (CVE-2026-161903, no workaround) and through the notification preferences sheet
  107        (CVE-2026-161908, workaround: escape the document reference in
  108        XWiki.Notifications.Code.XWikiUserNotificationsSheet).
  109      fields: [actions, body, cves, sources, summary, title]
  110  migrated_from: null
  111  ---
  112  
  113  Anyone with view right on the page `WikiManager.CreateWiki`, which unauthenticated users have by default, can run code on the server with the rights of that page's author through the `wikiId` URL parameter ([XWiki, 2026-12-28](https://github.com/xwiki/xwiki-platform/security/advisories/GHSA-4q5f-cqm8-gc83)). Separately, the OpenID Connect Authenticator can accept an ID token without verifying its signature, so an unauthenticated attacker can log in as any user, administrators included, and then run code ([XWiki contrib, 2026-12-28](https://github.com/xwiki-contrib/oidc/security/advisories/GHSA-89rh-j7g3-3hrm)).
  114  
  115  **Exposure:** XWiki before the fixed releases: the wiki-creation flaw from 5.4 ([XWiki (project advisory), 2026-12-28](https://github.com/xwiki/xwiki-platform/security/advisories/GHSA-4q5f-cqm8-gc83)), gadget titles from 3.0-milestone-1 and notification preferences from 13.2-rc-1 ([XWiki, 2026-12-29](https://github.com/xwiki/xwiki-platform/security/advisories/GHSA-wf4j-mqqr-3jm2); [XWiki, 2026-12-29](https://github.com/xwiki/xwiki-platform/security/advisories/GHSA-rjhx-rfp9-55j5)); the OpenID Connect flaw (CVE-2026-160938) only on instances that authenticate users with the authenticator from 2.8.1 before 2.26.0 ([XWiki contrib, 2026-12-28](https://github.com/xwiki-contrib/oidc/security/advisories/GHSA-89rh-j7g3-3hrm)).
  116  
  117  **Detection:** web access logs for requests to `WikiManager/CreateWiki` carrying a `wikiId` value from anonymous clients, and administrator sign-ins that no identity-provider log explains.
  118  
  119  **Defender takeaway:** move off 16.10: four flaws published in 2026 have no fix there. Releases 17.10.11, 18.4.3 or 18.10.0 and later (on 18.5 to 18.9, from 18.7.0) fix all 13 advisories of 15 to 17 December, of which 16.10.18 covers 12, and as of 17 December current releases listed further embargoed fixes ([WZ-IT, 2026-12-18](https://wz-it.com/en/blog/xwiki-vulnerabilities-december-2026-unauthenticated-rce/)).
  120  
  121  ## Update — 2026-12-31T04:50:55Z
  122  
  123  XWiki published two more flaws that need no account on 29 December: code execution through dashboard gadget titles (CVE-2026-161903, no workaround) and through the notification preferences sheet (CVE-2026-161908, workaround: escape the document reference in `XWiki.Notifications.Code.XWikiUserNotificationsSheet`). The project rates both Critical; their package tables list fixes in 16.10.18, 17.10.9 and 18.4.0 ([XWiki, 2026-12-29](https://github.com/xwiki/xwiki-platform/security/advisories/GHSA-wf4j-mqqr-3jm2); [XWiki, 2026-12-29](https://github.com/xwiki/xwiki-platform/security/advisories/GHSA-rjhx-rfp9-55j5)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 0a54ccab45c2fc1658d5dd68a29500d2a53afa97: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -4 +4 @@ kind: vulnerability
title: [-"CVE-2026-160819 and CVE-2026-160938, XWiki:-]{+"XWiki:+} guest code [-injection via WikiManager.CreateWiki-]{+execution through WikiManager.CreateWiki, dashboards and notification preferences,+} and OIDC login with unverified [-tokens (CVSS 9.3)"-]{+tokens"+}
@@ -7 +7 @@ summary: >
  By default, unauthenticated visitors can run code on XWiki through [-WikiManager.CreateWiki,-]{+WikiManager.CreateWiki and two further flaws,+} and the OpenID Connect Authenticator can accept unverified tokens. Upgrade …
@@ -9 +9 @@ discovered_at: "2026-12-29T04:39:00Z"
updated_at: [-null-]{+"2026-12-31T04:50:55Z"+}
@@ -40,0 +41,16 @@ cves:
  {+- id: CVE-2026-161903+}
{+    cvss: null+}
{+    type: rce+}
{+    vector: zero-click+}
{+    auth: pre-auth+}
{+    status: [patch-available]+}
{+    affected: "XWiki since 3.0-milestone-1 (dashboard gadget titles)"+}
{+    fixed: "16.10.18, 17.10.9, 18.4.0"+}
{+  - id: CVE-2026-161908+}
{+    cvss: null+}
{+    type: rce+}
{+    vector: zero-click+}
{+    auth: pre-auth+}
{+    status: [patch-available]+}
{+    affected: "XWiki since 13.2-rc-1 (notification preferences sheet)"+}
{+    fixed: "16.10.18, 17.10.9, 18.4.0"+}
@@ -53,0 +70,8 @@ sources:
  {+- url: "https://github.com/xwiki/xwiki-platform/security/advisories/GHSA-wf4j-mqqr-3jm2"+}
{+    publisher: "XWiki (project advisory)"+}
{+    date: "2026-12-29"+}
{+    role: primary+}
{+  - url: "https://github.com/xwiki/xwiki-platform/security/advisories/GHSA-rjhx-rfp9-55j5"+}
{+    publisher: "XWiki (project advisory)"+}
{+    date: "2026-12-29"+}
{+    role: primary+}
@@ -74 +98 @@ actions:
… to the current release of your branch (16.10.18, 17.10.9 or [-18.4.0-rc-1-]{+18.4.0+} fix [-the-]{+these+} guest [-flaw);-]{+flaws);+} where wikis are not created, delete the page WikiManager.CreateWiki now."
@@ -76 +100,10 @@ actions:
updates:
  [-[]-]{+- at: "2026-12-31T04:50:55Z"+}
{+    run_id: 2026-12-31T0355Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      XWiki published two more flaws that need no account on 29 December: code execution through dashboard+}
{+      gadget titles (CVE-2026-161903, no workaround) and through the notification preferences sheet+}
{+      (CVE-2026-161908, workaround: escape the document reference in+}
{+      XWiki.Notifications.Code.XWikiUserNotificationsSheet).+}
{+    fields: [actions, body, cves, sources, summary, title]+}
@@ -82 +115 @@ Anyone with view right on the page `WikiManager.CreateWiki`, which unauthenticat
**Exposure:** XWiki[-from 5.4-] before the fixed [-releases-]{+releases: the wiki-creation flaw from 5.4+} ([XWiki (project advisory), [-2026-12-28](https://github.com/xwiki/xwiki-platform/security/advisories/GHSA-4q5f-cqm8-gc83));-]{+2026-12-28](https://github.com/xwiki/xwiki-platform/security/advisories/GHSA-4q5f-cqm8-gc83)), gadget titles from 3.0-milestone-1 and notification preferences from 13.2-rc-1 ([XWiki, 2026-12-29](https://github.com/xwiki/xwiki-platform/security/advisories/GHSA-wf4j-mqqr-3jm2); [XWiki, 2026-12-29](https://github.com/xwiki/xwiki-platform/security/advisories/GHSA-rjhx-rfp9-55j5));+} the [-second-]{+OpenID Connect+} flaw {+(CVE-2026-160938)+} only on instances that authenticate users with the authenticator from …
@@ -86,0 +120,4 @@ Anyone with view right on the page `WikiManager.CreateWiki`, which unauthenticat

{+## Update — 2026-12-31T04:50:55Z+}

{+XWiki published two more flaws that need no account on 29 December: … (54 words, whole in the current state above) … tables list fixes in 16.10.18, 17.10.9 and 18.4.0 ([XWiki, 2026-12-29](https://github.com/xwiki/xwiki-platform/security/advisories/GHSA-wf4j-mqqr-3jm2); [XWiki, 2026-12-29](https://github.com/xwiki/xwiki-platform/security/advisories/GHSA-rjhx-rfp9-55j5)).+}

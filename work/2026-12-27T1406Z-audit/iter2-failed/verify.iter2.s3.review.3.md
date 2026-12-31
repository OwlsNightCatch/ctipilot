# review entries/2026-12-24/cve-2026-154967-yootheme-pro-unauthenticated-php-function.md against 2fa6ea32897234577429083bac346b7f1c0f298b for 2026-12-27T1406Z-audit: current state and every change whole; collapsed: sources 2/2, evidence 1/2, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-154967, YOOtheme Pro: unauthenticated PHP function execution on Joomla (CVSS 9.3)"
    5  headline: "YOOtheme Pro flaw exploited: web shells found on Joomla sites since 24 December survive the update to 5.0.60"
    6  summary: >
    7    CVE-2026-154967 (CVSS 9.3) in YOOtheme Pro let a visitor with no account make a Joomla site run a PHP function of
    8    their choosing. Since 24 December mySites.guru has found web shells on sites that ran an affected version, and the
    9    update does not remove them. Fixed in 5.0.60, 4.5.38 and 5.1.0 Beta 4; WordPress sites need 5.0.60 too.
   10  discovered_at: "2026-12-24T04:34:29Z"
   11  updated_at: "2026-12-27T15:02:57Z"
   12  event_date: "2026-12-23"
   13  run_id: 2026-12-24T0355Z-intel
   14  priority: high
   15  immediate_action: null
   16  tags: [vulnerabilities, rce, pre-auth, actively-exploited, patch-available]
   17  regions: [global]
   18  sectors: [technology]
   19  entities: [product:yootheme-pro-for-joomla]
   20  techniques: [T1190, T1059, T1505.003]
   21  affected_products: ["YOOtheme Pro for Joomla", "YOOtheme Pro for WordPress"]
   22  cves:
   23    - id: CVE-2026-154967
   24      cvss: "9.3"
   25      epss: null
   26      type: rce
   27      vector: zero-click
   28      auth: pre-auth
   29      status: [exploited, patch-available]
   30      affected: "4.5.0 to 4.5.36; 5.0.0 to 5.0.59; 5.1.0 Beta 1 to Beta 3"
   31      fixed: "4.5.38; 5.0.60; 5.1.0 Beta 4"
   32  sources:
        … 2 sources record(s) unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, lines 33-40
   41  closed_sources: []
   42  evidence:
        … 1 evidence record(s) unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, lines 43-44
   45    - quote: "Since 24 December 2026 we have seen Joomla sites that ran an affected YOOtheme Pro version compromised."
   46      publisher: "mySites.guru"
   47  verification: multi-source
   48  sourcing_note: null
   49  confidence: high
   50  references: []
   51  deep_dive: false
   52  deep_dive_category: null
   53  org_triage: null
   54  classification:
   55    reliability: B
   56    credibility: 1
   57  watchlist_hit: false
   58  actions:
   59    - "Update every Joomla and WordPress site running YOOtheme Pro to 5.0.60, or 5.1.0 Beta 4 on the beta line (4.5.38 by manual zip install on Joomla 3), then search every site in the same hosting account for web shells and clean them together, because one hacked site can write the files back to the others."
   60  updates:
   61    - at: "2026-12-27T15:02:57Z"
   62      run_id: 2026-12-27T1406Z-audit
   63      type: update
   64      change:
   65        kind: exploited
   66        line: "Exploited: web shells found since 24 December, and the update leaves them in place. Check every site in the hosting account and clean them together."
   67      summary: >
   68        mySites.guru has found web shells since 24 December 2026 on Joomla sites that ran an affected
   69        version. The update removes none of them, and one kit restores itself until its loader line is
   70        removed first.
   71      fields: [actions, body, cves, evidence, headline, priority, summary, tags, techniques]
   72  migrated_from: null
   73  ---
   74  
   75  YOOtheme fixed CVE-2026-154967, insufficient validation of directives in GraphQL queries, in YOOtheme Pro 5.0.60 on 2026-12-23 ([YOOtheme changelog, 2026-12-23](https://yootheme.com/support/yootheme-pro/changelog)). mySites.guru, which confirmed it on default Joomla installs of 5.0.36 and 5.0.59, explains that the customizer route in 5.0.59 signed a preview session token for anyone, and a layout submitted with it could name a PHP function in a GraphQL "call" directive, so a visitor with no account could make the site run a function of their choosing; the Joomla CNA scores it 9.3 (CVSS 4.0) for 5.0.0 to 5.0.59 and 4.5.0 to 4.5.36 ([mySites.guru, 2026-12-23](https://mysites.guru/blog/yootheme-pro-5-0-60-security-release/)). On 4.5.35 mySites.guru found, in a short test, no way for a guest to get a token, but the CVE record scores both lines the same.
   76  
   77  **Exposure:** every Joomla site running YOOtheme Pro 4.5.0 to 4.5.36, 5.0.0 to 5.0.59 or 5.1.0 Beta 1 to Beta 3 (4.5.37 already carries the fix), and every WordPress site below 5.0.60, whose release carries the same GraphQL fix; no setting protects an unpatched site, and Joomla 3 sites on 4.5.x are offered no update and need the 4.5.38 zip installed by hand. Sites below 5.0.53 are also open to October's unauthenticated remote code execution flaw CVE-2026-102785 ([mySites.guru, 2026-12-23](https://mysites.guru/blog/yootheme-pro-5-0-60-security-release/)).
   78  
   79  **Detection:** web access logs for guest requests to the theme's customizer and preview routes, and on disk files that no update or administrator placed, and in particular PHP files directly in Joomla's `/templates/` folder or in `/images/`, `/media/` and `/tmp/`, and an `auto_prepend_file` line in a `.user.ini` that loads a hidden PHP file ([mySites.guru, 2026-12-23](https://mysites.guru/blog/yootheme-pro-5-0-60-security-release/)).
   80  
   81  **Defender takeaway:** treat the update as an out-of-band patch for every public site on YOOtheme Pro, do not rely on Joomla to offer it on the 4.5.x line, and treat a site that ran an affected version as possibly compromised until its files are checked.
   82  
   83  ## Update — 2026-12-27T15:02:57Z
   84  
   85  mySites.guru has found web shells since 24 December 2026 on Joomla sites that ran an affected version. Two of the files name CVE-2026-154967, but mySites.guru has no access log of the exploit request itself. In its 26 December update it says that 43.5% of the 5.0.x sites it flagged and that are still marked hacked already run 5.0.60, because the update removes nothing ([mySites.guru, 2026-12-23](https://mysites.guru/blog/yootheme-pro-5-0-60-security-release/)).
   86  
   87  One kit restores itself through an `auto_prepend_file` line: remove that line first, wait five minutes, then delete all its files at once. Check cron jobs and administrator accounts, and change the Joomla secret and the database, administrator, FTP and hosting passwords ([mySites.guru, 2026-12-23](https://mysites.guru/blog/yootheme-pro-5-0-60-security-release/)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 2fa6ea32897234577429083bac346b7f1c0f298b: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -5 +5 @@ title: "CVE-2026-154967, YOOtheme Pro: unauthenticated PHP function execution on
headline: "YOOtheme Pro[-fixes a-] flaw [-that let visitors with no account run PHP functions-]{+exploited: web shells found+} on Joomla [-sites"-]{+sites since 24 December survive the update to 5.0.60"+}
@@ -8,2 +8,2 @@ summary: >
  their choosing. {+Since 24 December mySites.guru has found web shells on sites that ran an affected version, and the+}
{+  update does not remove them.+} Fixed in 5.0.60, 4.5.38 and 5.1.0 Beta 4; WordPress sites need 5.0.60 [-too, and Joomla 3 sites on-]
[-  4.5.x get no update prompt. mySites.guru knew of no exploitation reports as of 2026-12-23.-]{+too.+}
@@ -11 +11 @@ discovered_at: "2026-12-24T04:34:29Z"
updated_at: [-null-]{+"2026-12-27T15:02:57Z"+}
@@ -14 +14 @@ run_id: 2026-12-24T0355Z-intel
priority: [-notable-]{+high+}
@@ -16 +16 @@ immediate_action: null
tags: [vulnerabilities, rce, pre-auth, {+actively-exploited,+} patch-available]
@@ -20 +20 @@ entities: [product:yootheme-pro-for-joomla]
techniques: [T1190, [-T1059]-]{+T1059, T1505.003]+}
@@ -29 +29 @@ cves:
    status: [-[patch-available]-]{+[exploited, patch-available]+}
@@ -45 +45 @@ evidence:
  - quote: [-"We know of no reports of exploitation as of 23-]{+"Since 24+} December [-2026."-]{+2026 we have seen Joomla sites that ran an affected YOOtheme Pro version compromised."+}
@@ -59,2 +59,13 @@ actions:
… line (4.5.38 by manual zip install on Joomla 3), then [-check-]{+search every site in+} the [-web root-]{+same hosting account+} for {+web shells and clean them together, because one hacked site can write the+} files [-that should not be there."-]{+back to the others."+}
updates:
  [-[]-]{+- at: "2026-12-27T15:02:57Z"+}
{+    run_id: 2026-12-27T1406Z-audit+}
{+    type: update+}
{+    change:+}
{+      kind: exploited+}
{+      line: "Exploited: web shells found since 24 December, and the update leaves them in place. Check every site in the hosting account and clean them together."+}
{+    summary: >+}
{+      mySites.guru has found web shells since 24 December 2026 on Joomla sites that ran an affected+}
{+      version. The update removes none of them, and one kit restores itself until its loader line is+}
{+      removed first.+}
{+    fields: [actions, body, cves, evidence, headline, priority, summary, tags, techniques]+}
@@ -68 +79 @@ YOOtheme fixed CVE-2026-154967, insufficient validation of directives in GraphQL
… and on disk files that no update or administrator placed, [-which mySites.guru advises checking for because no login was needed-]{+and in particular PHP files directly in Joomla's `/templates/` folder or in `/images/`, `/media/` and `/tmp/`, and an `auto_prepend_file` line in a `.user.ini` that loads a hidden PHP file+} ([mySites.guru, 2026-12-23](https://mysites.guru/blog/yootheme-pro-5-0-60-security-release/)).
@@ -70 +81,7 @@ YOOtheme fixed CVE-2026-154967, insufficient validation of directives in GraphQL
… an out-of-band patch for every public site on YOOtheme Pro,[-and-] do not rely on Joomla to offer it on the 4.5.x [-line.-]{+line, and treat a site that ran an affected version as possibly compromised until its files are checked.+}

{+## Update — 2026-12-27T15:02:57Z+}

{+mySites.guru has found web shells since 24 December 2026 on Joomla sites … (65 words, whole in the current state above) … marked hacked already run 5.0.60, because the update removes nothing ([mySites.guru, 2026-12-23](https://mysites.guru/blog/yootheme-pro-5-0-60-security-release/)).+}

{+One kit restores itself through an `auto_prepend_file` line: remove that line first, … (43 words, whole in the current state above) … Joomla secret and the database, administrator, FTP and hosting passwords ([mySites.guru, 2026-12-23](https://mysites.guru/blog/yootheme-pro-5-0-60-security-release/)).+}

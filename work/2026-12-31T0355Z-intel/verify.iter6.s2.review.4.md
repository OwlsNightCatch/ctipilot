# review entries/2026-12-24/cve-2026-154967-yootheme-pro-unauthenticated-php-function.md against 0a54ccab45c2fc1658d5dd68a29500d2a53afa97 for 2026-12-31T0355Z-intel: current state and every change whole; collapsed: sources 2/3, evidence 2/2, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-154967, YOOtheme Pro: unauthenticated PHP function execution on Joomla (CVSS 9.3)"
    5  headline: "YOOtheme Pro flaw: Joomla sites are being compromised; update and hunt for web shells"
    6  summary: >
    7    CVE-2026-154967 in YOOtheme Pro lets a visitor with no account run PHP functions; mySites.guru has seen
    8    compromised Joomla sites since 24 December. Update, then clean up before changing passwords.
    9  discovered_at: "2026-12-24T04:34:29Z"
   10  updated_at: "2026-12-31T04:47:15Z"
   11  event_date: "2026-12-23"
   12  run_id: 2026-12-24T0355Z-intel
   13  priority: high
   14  immediate_action: null
   15  tags: [vulnerabilities, actively-exploited, rce, pre-auth, patch-available]
   16  regions: [global]
   17  sectors: [technology]
   18  entities: [product:yootheme-pro-for-joomla]
   19  techniques: [T1190, T1059, T1505.003, T1552.001]
   20  affected_products: ["YOOtheme Pro for Joomla", "YOOtheme Pro for WordPress"]
   21  cves:
   22    - id: CVE-2026-154967
   23      cvss: "9.3"
   24      epss: null
   25      type: rce
   26      vector: zero-click
   27      auth: pre-auth
   28      status: [exploited, patch-available]
   29      affected: "4.5.0 to 4.5.36; 5.0.0 to 5.0.59; 5.1.0 Beta 1 to Beta 3"
   30      fixed: "4.5.37 (install 4.5.39); 5.0.60; 5.1.0 Beta 4"
   31  sources:
        … 2 sources record(s) unchanged since 0a54ccab45c2fc1658d5dd68a29500d2a53afa97, lines 32-39
   40    - url: "https://mysites.guru/blog/yootheme-hack-check-templates-folder-again/"
   41      publisher: "mySites.guru"
   42      date: "2026-12-29"
   43      role: corroborating
   44  closed_sources: []
   45  evidence:
        … 2 evidence record(s) unchanged since 0a54ccab45c2fc1658d5dd68a29500d2a53afa97, lines 46-49
   50  verification: multi-source
   51  sourcing_note: null
   52  confidence: high
   53  references: []
   54  deep_dive: false
   55  deep_dive_category: null
   56  org_triage: null
   57  classification:
   58    reliability: B
   59    credibility: 1
   60  watchlist_hit: false
   61  actions:
   62    - "Update every Joomla and WordPress site running YOOtheme Pro to 5.0.60, or 5.1.0 Beta 4 on the beta line (4.5.39 by manual zip install on Joomla 3)."
   63    - "On every Joomla site that ran an affected version: keep files and logs, remove the auto_prepend_file line naming a hidden file from both .user.ini files, wait 5 minutes, have the host stop attacker processes running from /tmp (one can restore deleted files), delete all attacker files across the account together, remove cron jobs and administrator accounts you did not create, then change database, Joomla, SMTP, admin, FTP and hosting secrets."
   64  updates:
   65    - at: "2026-12-31T04:47:15Z"
   66      run_id: 2026-12-31T0355Z-intel
   67      type: update
   68      change:
   69        kind: exploited
   70        line: "YOOtheme Pro Joomla sites are being compromised since 24 December: update, hunt for web shells, then rotate credentials."
   71      summary: >
   72        mySites.guru's post, updated 29 December, reports that Joomla sites that ran an affected YOOtheme
   73        Pro version have been compromised since 24 December, with web shells and a self-restoring kit that
   74        updating does not remove, and readable copies of configuration.php under /templates/.
   75      fields: [actions, body, cves, headline, priority, sources, summary, tags, techniques]
   76  migrated_from: null
   77  ---
   78  
   79  YOOtheme fixed CVE-2026-154967, insufficient validation of directives in GraphQL queries, in YOOtheme Pro 5.0.60 on 2026-12-23 ([YOOtheme changelog, 2026-12-23](https://yootheme.com/support/yootheme-pro/changelog)). mySites.guru, which confirmed it on default Joomla installs of 5.0.36 and 5.0.59, explains that the customizer route in 5.0.59 signed a preview session token for anyone, and a layout submitted with it could name a PHP function in a GraphQL "call" directive, so a visitor with no account could make the site run a function of their choosing; the Joomla CNA scores it 9.3 (CVSS 4.0) for 5.0.0 to 5.0.59 and 4.5.0 to 4.5.36 ([mySites.guru, 2026-12-23](https://mysites.guru/blog/yootheme-pro-5-0-60-security-release/)). On 4.5.35 mySites.guru found, in a short test, no way for a guest to get a token, but the CVE record scores both lines the same.
   80  
   81  mySites.guru's post, updated 29 December, says that since 24 December it has found web shells and a hidden kit that restores its own files on Joomla sites that ran an affected version; updating does not remove them, and it has no access log showing the exploit request itself ([mySites.guru, 2026-12-23](https://mysites.guru/blog/yootheme-pro-5-0-60-security-release/)). On 29 December it added that attackers leave readable copies of `configuration.php` under `/templates/` ([mySites.guru, 2026-12-29](https://mysites.guru/blog/yootheme-hack-check-templates-folder-again/)).
   82  
   83  **Exposure:** every Joomla site running YOOtheme Pro 4.5.0 to 4.5.36, 5.0.0 to 5.0.59 or 5.1.0 Beta 1 to Beta 3 (4.5.37 already carries the fix), and every WordPress site below 5.0.60, whose release carries the same GraphQL fix; no setting protects an unpatched site, and Joomla 3 sites on 4.5.x are offered no update and need the 4.5.39 zip installed by hand. Sites below 5.0.53 are also open to October's unauthenticated remote code execution flaw CVE-2026-102785 ([mySites.guru, 2026-12-23](https://mysites.guru/blog/yootheme-pro-5-0-60-security-release/)).
   84  
   85  **Detection:** web access logs for guest requests to the theme's customizer and preview routes; on disk, any PHP file directly in `/templates/` and a `.user.ini` whose `auto_prepend_file` line names a hidden file ([mySites.guru, 2026-12-23](https://mysites.guru/blog/yootheme-pro-5-0-60-security-release/)), and text files holding `class JConfig` ([mySites.guru, 2026-12-29](https://mysites.guru/blog/yootheme-hack-check-templates-folder-again/)).
   86  
   87  **Defender takeaway:** treat any site that ran an affected version since 24 December as possibly compromised, and do not rely on Joomla to offer the fix on the 4.5.x line.
   88  
   89  ## Update — 2026-12-31T04:47:15Z
   90  
   91  mySites.guru's post, updated 29 December, reports that Joomla sites that ran an affected YOOtheme Pro version have been compromised since 24 December, with web shells and a self-restoring kit that updating does not remove ([mySites.guru, 2026-12-23](https://mysites.guru/blog/yootheme-pro-5-0-60-security-release/)), and readable copies of `configuration.php` under `/templates/`. Delete the attacker files before changing passwords ([mySites.guru, 2026-12-29](https://mysites.guru/blog/yootheme-hack-check-templates-folder-again/)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 0a54ccab45c2fc1658d5dd68a29500d2a53afa97: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -5 +5 @@ title: "CVE-2026-154967, YOOtheme Pro: unauthenticated PHP function execution on
headline: "YOOtheme Pro [-fixes a flaw that let visitors with no account run PHP functions on-]{+flaw:+} Joomla [-sites"-]{+sites are being compromised; update and hunt for web shells"+}
@@ -7,3 +7,2 @@ summary: >
  CVE-2026-154967[-(CVSS 9.3)-] in YOOtheme Pro [-let-]{+lets+} a visitor with no account[-make a Joomla site-] run[-a-] PHP [-function of-]
[-  their choosing. Fixed in 5.0.60, 4.5.38 and 5.1.0 Beta 4; WordPress sites need 5.0.60 too, and-]{+functions; mySites.guru has seen+}
{+  compromised+} Joomla[-3-] sites [-on-]
[-  4.5.x get no update prompt. mySites.guru knew of no exploitation reports as of 2026-12-23.-]{+since 24 December. Update, then clean up before changing passwords.+}
@@ -11 +10 @@ discovered_at: "2026-12-24T04:34:29Z"
updated_at: [-null-]{+"2026-12-31T04:47:15Z"+}
@@ -14 +13 @@ run_id: 2026-12-24T0355Z-intel
priority: [-notable-]{+high+}
@@ -16 +15 @@ immediate_action: null
tags: [vulnerabilities, {+actively-exploited,+} rce, pre-auth, patch-available]
@@ -20 +19 @@ entities: [product:yootheme-pro-for-joomla]
techniques: [T1190, [-T1059]-]{+T1059, T1505.003, T1552.001]+}
@@ -29 +28 @@ cves:
    status: [-[patch-available]-]{+[exploited, patch-available]+}
@@ -31 +30 @@ cves:
    fixed: [-"4.5.38;-]{+"4.5.37 (install 4.5.39);+} 5.0.60; 5.1.0 Beta 4"
@@ -40,0 +40,4 @@ sources:
  {+- url: "https://mysites.guru/blog/yootheme-hack-check-templates-folder-again/"+}
{+    publisher: "mySites.guru"+}
{+    date: "2026-12-29"+}
{+    role: corroborating+}
@@ -59,2 +62,14 @@ actions:
… to 5.0.60, or 5.1.0 Beta 4 on the beta line [-(4.5.38-]{+(4.5.39+} by manual zip install on Joomla [-3), then check-]{+3)."+}
{+  - "On every Joomla site that ran an affected version: keep files and logs, remove+} the [-web root for-]{+auto_prepend_file line naming a hidden file from both .user.ini files, wait 5 minutes, have the host stop attacker processes running from /tmp (one can restore deleted files), delete all attacker+} files [-that should-]{+across the account together, remove cron jobs and administrator accounts you did+} not [-be there."-]{+create, then change database, Joomla, SMTP, admin, FTP and hosting secrets."+}
updates:
  [-[]-]{+- at: "2026-12-31T04:47:15Z"+}
{+    run_id: 2026-12-31T0355Z-intel+}
{+    type: update+}
{+    change:+}
{+      kind: exploited+}
{+      line: "YOOtheme Pro Joomla sites are being compromised since 24 December: update, hunt for web shells, then rotate credentials."+}
{+    summary: >+}
{+      mySites.guru's post, updated 29 December, reports that Joomla sites that ran an affected YOOtheme+}
{+      Pro version have been compromised since 24 December, with web shells and a self-restoring kit that+}
{+      updating does not remove, and readable copies of configuration.php under /templates/.+}
{+    fields: [actions, body, cves, headline, priority, sources, summary, tags, techniques]+}
@@ -66 +81,7 @@ YOOtheme fixed CVE-2026-154967, insufficient validation of directives in GraphQL
{+mySites.guru's post, updated 29 December, says that since 24 December it has … (66 words, whole in the current state above) … added that attackers leave readable copies of `configuration.php` under `/templates/` ([mySites.guru, 2026-12-29](https://mysites.guru/blog/yootheme-hack-check-templates-folder-again/)).+}

… sites on 4.5.x are offered no update and need the [-4.5.38-]{+4.5.39+} zip installed by hand. Sites below 5.0.53 are also open …

{+**Detection:** web access logs for guest requests to the theme's customizer and … (42 words, whole in the current state above) … hidden file ([mySites.guru, 2026-12-23](https://mysites.guru/blog/yootheme-pro-5-0-60-security-release/)), and text files holding `class JConfig` ([mySites.guru, 2026-12-29](https://mysites.guru/blog/yootheme-hack-check-templates-folder-again/)).+}

{+**Defender takeaway:** treat any site that ran an affected version since 24 December as possibly compromised, and do not rely on Joomla to offer the fix on the 4.5.x line.+}
@@ -68 +89 @@ YOOtheme fixed CVE-2026-154967, insufficient validation of directives in GraphQL
[-**Detection:** web access logs for guest requests to the theme's customizer and preview routes, and on disk files that no update or administrator placed, which mySites.guru advises checking for because no login was needed ([mySites.guru, 2026-12-23](https://mysites.guru/blog/yootheme-pro-5-0-60-security-release/)).-]{+## Update — 2026-12-31T04:47:15Z+}
@@ -70 +91 @@ YOOtheme fixed CVE-2026-154967, insufficient validation of directives in GraphQL
[-**Defender takeaway:** treat the update as-]{+mySites.guru's post, updated 29 December, reports that Joomla sites that ran+} an [-out-of-band patch for every public site on-]{+affected+} YOOtheme [-Pro,-]{+Pro version have been compromised since 24 December, with web shells+} and [-do-]{+a self-restoring kit that updating does+} not [-rely on Joomla to offer it on-]{+remove ([mySites.guru, 2026-12-23](https://mysites.guru/blog/yootheme-pro-5-0-60-security-release/)), and readable copies of `configuration.php` under `/templates/`. Delete+} the [-4.5.x line.-]{+attacker files before changing passwords ([mySites.guru, 2026-12-29](https://mysites.guru/blog/yootheme-hack-check-templates-folder-again/)).+}

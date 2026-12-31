# review entries/2026-08-28/sourcerer-joomla-unauth-rce-patch-bypass-of-patch-bypass.md against 2fa6ea32897234577429083bac346b7f1c0f298b for 2026-12-27T1406Z-audit: current state and every change whole; collapsed: sources 0/1, evidence 3/3, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "Sourcerer for Joomla: unauthenticated RCE exploited in the wild since before a working fix existed — the vendor's first two patches did not close it, and the CVE was re-scoped in place to widen the affected range"
    5  headline: "Sourcerer for Joomla: run 18.0.0; the August fix 16.0.0 closed the exploited flaw but is affected by two later ones"
    6  summary: >
    7    CVE-2026-74253 (CVSS 4.0 10.0) in Regular Labs' Sourcerer, the Joomla extension that renders
    8    embedded PHP/JS/CSS, has been exploited since roughly 2026-08-19 per the Joomla
    9    Security Strike Team — two days after the vendor's first "fix" shipped and seven days before a
   10    working one existed. 16.0.0 (26 Aug) was the first release to close it, but it is affected by two later
   11    flaws, and the discloser now says to run 18.0.0. The Joomla CNA re-scoped the CVE's affected
   12    range in place from 1.0.0-13.1.1 to 1.0.0-15.0.0, meaning sites that updated to 14.0.0, 14.0.1 or
   13    15.0.0 in good faith were exploitable throughout.
   14  discovered_at: "2026-08-28T05:35:00Z"
   15  updated_at: "2026-12-27T15:11:41Z"
   16  event_date: "2026-08-19"
   17  run_id: 2026-08-28T0409Z-intel
   18  priority: high
   19  immediate_action: null
   20  tags: [vulnerabilities, rce, pre-auth, actively-exploited, patch-available]
   21  regions: [global]
   22  sectors: [public-sector]
   23  entities: [trend:joomla-extension-file-upload-rce-wave]
   24  techniques: [T1190, T1059]
   25  affected_products: ["Sourcerer for Joomla (plg_system_sourcerer, plg_editors-xtd_sourcerer)"]
   26  cves:
   27    - id: CVE-2026-74253
   28      cvss: "10.0"
   29      epss: null
   30      type: rce
   31      vector: zero-click
   32      auth: pre-auth
   33      status: [exploited, patch-available]
   34      affected: "Sourcerer 1.0.0–15.0.0 (re-scoped in place from an original 1.0.0–13.1.1; 14.0.0, 14.0.1 and 15.0.0 were affected despite being presented as fixes)"
   35      fixed: "16.0.0"
   36    - id: CVE-2026-64796
   37      cvss: null
   38      epss: null
   39      type: rce
   40      vector: zero-click
   41      auth: pre-auth
   42      status: [patch-available]
   43      affected: "Sourcerer 1.0.0–12.2.8 — closed only the article-content path, does not protect against CVE-2026-74253"
   44      fixed: "13.0.0"
   45  sources:
   46    - url: "https://mysites.guru/blog/sourcerer-14-unverified-content-php-execution/"
   47      publisher: "mySites.guru"
   48      date: "2026-08-17"
   49      role: primary
   50  closed_sources: []
   51  evidence:
        … 3 evidence record(s) unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, lines 52-57
   58  verification: single-source
   59  sourcing_note: >
   60    mySites.guru is the technical source, and it relays the Joomla Security Strike Team's confirmation of
   61    exploitation from its own correspondence with a member of that team.
   62  confidence: high
   63  references: []
   64  deep_dive: false
   65  deep_dive_category: null
   66  org_triage: null
   67  classification:
   68    reliability: B
   69    credibility: 2
   70  watchlist_hit: false
   71  actions:
   72    - "Upgrade Sourcerer to 18.0.0 on every Joomla site, with ReReplacer 16.4.0, Snippets 11.2.0, Users Anywhere 3.1.0 and Articles Anywhere 20.1.1 or later where installed, and treat any site that updated to 14.0.0, 14.0.1 or 15.0.0 between 17 and 26 August as having been exploitable the entire window regardless of what the extension manager reported: check it for administrator accounts you did not create and for files that changed outside a deployment."
   73    - "Do not rely on HTML-escaping as a compensating control while awaiting the upgrade — Sourcerer decodes HTML entities inside its own tags by design, so escaped input still executes."
   74  updates:
   75    - at: "2026-12-27T15:11:41Z"
   76      run_id: 2026-12-27T1406Z-audit
   77      type: update
   78      summary: >
   79        Sourcerer 16.0.0 is no longer enough: two later flaws run PHP that companion extensions insert.
   80        Update to 18.0.0, and update the companion extensions with it.
   81      fields: [actions, body, headline, sources, sourcing_note, summary]
   82  migrated_from: null
   83  ---
   84  
   85  CVE-2026-74253 (Regular Labs' Sourcerer, the Joomla extension that renders PHP, JS and CSS embedded in content) is CWE-94 (Improper Control of Generation of Code), CVSS 4.0 10.0 (`AV:N/AC:L/AT:N/PR:N/UI:N/VC:H/VI:H/VA:H/SC:H/SI:H/SA:H` — every metric at its worst), credited to finder Lukasz Rybak. Before Sourcerer 14.0.0, only article-text content had its origin verified before Sourcerer would execute embedded code; code reaching the page through a module, component, page head, or any other rendering position ran unconditionally. 14.0.0 (17 Aug) added trust-marking for article content and unmodified custom-module output, but did not close every route by which untrusted content could reach the render — URL and form parameters, raw request bodies, uploads, cookies and headers all remained live — and the CVE record originally scoped the fix as "<14.0.0", affected 1.0.0–13.1.1.
   86  
   87  The flaw has been under active exploitation since roughly 2026-08-19 per the Joomla Security Strike Team: "Exploited Yes, in the wild since roughly 19 August 2026 per the Joomla Security Strike Team, confirmed to us 24 August 2026" ([mySites.guru, citing the Joomla Security Strike Team, 2026-08-17](https://mysites.guru/blog/sourcerer-14-unverified-content-php-execution/)) — two days after the first "fix" shipped and seven days before a working one existed. Sourcerer 15.0.0, also never tagged a security release, also failed to close it. Only 16.0.0 (26 Aug) closes the untrusted-input-delivery routes and additionally blocks common filesystem-write PHP functions by default. On 2026-08-26 the Joomla CNA re-scoped CVE-2026-74253 in place, widening the affected range from 1.0.0–13.1.1 to 1.0.0–15.0.0: "the Joomla CNA widened CVE-2026-74253 from 'Sourcerer < 14.0.0' to 'Sourcerer < 16.0.0', moving the affected range from 1.0.0-13.1.1 to 1.0.0-15.0.0, after the vendor's first two attempts at a fix turned out not to close the flaw" ([mySites.guru, 2026-08-17](https://mysites.guru/blog/sourcerer-14-unverified-content-php-execution/)) — meaning every site that updated to 14.0.0, 14.0.1 or 15.0.0 in good faith, told by both its extension manager and the CVE record itself that it was patched, was exploitable the entire time.
   88  
   89  HTML-escaping input is explicitly not a mitigation here, and the reason is design rather than oversight: "code written in a WYSIWYG editor arrives with its angle brackets converted to HTML entities. So that code still runs, Sourcerer decodes entities inside its own tags before handling the contents" ([mySites.guru, 2026-08-17](https://mysites.guru/blog/sourcerer-14-unverified-content-php-execution/)) — the decoding cannot distinguish administrator-typed code from attacker-supplied text. PHP execution is enabled by default; the default forbidden-function list blocks shell-exec functions but not file-write functions. A separate, earlier CVE, CVE-2026-64796 (fixed in 13.0.0, affected 1.0.0–12.2.8), closed only the article-content path and does not protect against this one.
   90  
   91  **Triage:** any site that "patched" Sourcerer to 14.x or 15.0.0 between 17 and 26 August must be brought to 18.0.0 and treated as having been exposed the entire window regardless of what its extension manager reported. Look for PHP execution originating from content-rendering code paths outside article bodies — module output, page-head injection, or request-parameter-derived content reaching Sourcerer's render function — since that is exactly the delivery route the 14.0.0/15.0.0 fixes failed to close. A web-server process spawning a shell or writing new PHP files to disk from within Joomla's content-rendering pipeline has no legitimate explanation.
   92  
   93  ## Update — 2026-12-27T15:11:41Z
   94  
   95  Sourcerer 16.0.0 is no longer enough. It closes CVE-2026-74253, but two later flaws run PHP that companion extensions insert: CVE-2026-102802 with Articles Anywhere, and CVE-2026-129425 with ReReplacer, Snippets or Users Anywhere. The page's update of 23 November 2026 says to run Sourcerer 18.0.0, and ReReplacer 16.4.0, Snippets 11.2.0 and Users Anywhere 3.1.0 where they are installed. Articles Anywhere needs 20.1.1 ([mySites.guru, 2026-08-17](https://mysites.guru/blog/sourcerer-14-unverified-content-php-execution/)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 2fa6ea32897234577429083bac346b7f1c0f298b: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -5 +5 @@ title: "Sourcerer for Joomla: unauthenticated RCE exploited in the wild since be
headline: [-"Every site that 'patched' Sourcerer between 17 and 26-]{+"Sourcerer for Joomla: run 18.0.0; the+} August [-was exploitable-]{+fix 16.0.0 closed+} the [-entire time, and its own extension manager said otherwise"-]{+exploited flaw but is affected by two later ones"+}
@@ -8 +8 @@ summary: >
  embedded PHP/JS/CSS, has been [-under active exploitation-]{+exploited+} since roughly 2026-08-19 per the Joomla
@@ -10 +10,2 @@ summary: >
  working one existed.[-Only-] 16.0.0 (26 Aug) [-closes it;-]{+was+} the {+first release to close it, but it is affected by two later+}
{+  flaws, and the discloser now says to run 18.0.0. The+} Joomla CNA re-scoped the CVE's affected
@@ -14 +15 @@ discovered_at: "2026-08-28T05:35:00Z"
updated_at: [-null-]{+"2026-12-27T15:11:41Z"+}
@@ -47 +48 @@ sources:
    date: [-"2026-08-26"-]{+"2026-08-17"+}
@@ -59,4 +60,2 @@ sourcing_note: >
  mySites.guru is the[-primary-] technical [-source;-]{+source, and it relays+} the Joomla Security Strike Team's confirmation of[-in-the-wild-]
  exploitation [-is reported via mySites.guru's-]{+from its+} own[-direct-] correspondence with [-JSST-]{+a+} member [-David Jardin rather than an independent JSST publication this run could locate — carried-]
[-  as reported.-]{+of that team.+}
@@ -73,3 +72,10 @@ actions:
  - "Upgrade Sourcerer to [-16.0.0 immediately-]{+18.0.0+} on every Joomla site, {+with ReReplacer 16.4.0, Snippets 11.2.0, Users Anywhere 3.1.0 and Articles Anywhere 20.1.1 or later where installed,+} and treat any site that updated to 14.0.0, 14.0.1 or … exploitable the entire window regardless of what the extension manager [-reported — the CVE's own affected range was widened after the fact to admit this."-]{+reported: check it for administrator accounts you did not create and for files that changed outside a deployment."+}
… rely on HTML-escaping as a compensating control while awaiting the[-16.0.0-] upgrade — Sourcerer decodes HTML entities inside its own tags …
updates:
  [-[]-]{+- at: "2026-12-27T15:11:41Z"+}
{+    run_id: 2026-12-27T1406Z-audit+}
{+    type: update+}
{+    summary: >+}
{+      Sourcerer 16.0.0 is no longer enough: two later flaws run PHP that companion extensions insert.+}
{+      Update to 18.0.0, and update the companion extensions with it.+}
{+    fields: [actions, body, headline, sources, sourcing_note, summary]+}
@@ -81 +87 @@ CVE-2026-74253 (Regular Labs' Sourcerer, the Joomla extension that renders PHP,
… 24 August 2026" ([mySites.guru, citing the Joomla Security Strike Team, [-2026-08-26](https://mysites.guru/blog/sourcerer-14-unverified-content-php-execution/))-]{+2026-08-17](https://mysites.guru/blog/sourcerer-14-unverified-content-php-execution/))+} — two days after the first "fix" shipped and seven … a fix turned out not to close the flaw" ([mySites.guru, [-2026-08-26](https://mysites.guru/blog/sourcerer-14-unverified-content-php-execution/))-]{+2026-08-17](https://mysites.guru/blog/sourcerer-14-unverified-content-php-execution/))+} — meaning every site that updated to 14.0.0, 14.0.1 or …
@@ -83 +89 @@ The flaw has been under active exploitation since roughly 2026-08-19 per the Joo
… entities inside its own tags before handling the contents" ([mySites.guru, [-2026-08-26](https://mysites.guru/blog/sourcerer-14-unverified-content-php-execution/))-]{+2026-08-17](https://mysites.guru/blog/sourcerer-14-unverified-content-php-execution/))+} — the decoding cannot distinguish administrator-typed code from attacker-supplied text. …
@@ -85 +91,5 @@ HTML-escaping input is explicitly not a mitigation here, and the reason is desig
… 14.x or 15.0.0 between 17 and 26 August must be [-re-verified against 16.0.0-]{+brought to 18.0.0+} and treated as having been exposed the entire window regardless …

{+## Update — 2026-12-27T15:11:41Z+}

{+Sourcerer 16.0.0 is no longer enough. It closes CVE-2026-74253, but two later … (62 words, whole in the current state above) … Anywhere 3.1.0 where they are installed. Articles Anywhere needs 20.1.1 ([mySites.guru, 2026-08-17](https://mysites.guru/blog/sourcerer-14-unverified-content-php-execution/)).+}

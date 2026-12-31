# review entries/2026-11-20/php-8-5-13-release-fpm-request-smuggling-session-flaws.md against 2fa6ea32897234577429083bac346b7f1c0f298b for 2026-12-27T1406Z-audit: current state and every change whole; collapsed: sources 13/14, updates 4/5, sections 2/4 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "PHP 8.5.13, 8.4.28, 8.3.37 and 8.2.36: CVE-2026-129289 lets an unauthenticated request smuggle a second FastCGI request into PHP-FPM and run PHP code when the front end reuses FastCGI connections; the release also fixes the session flaw left open in October and follow-ups to an incomplete earlier fix (CVSS 4.0 9.2)"
    5  headline: "PHP 8.5.13, 8.4.28, 8.3.37, 8.2.36: FPM request smuggling to code execution; the open session flaw is fixed"
    6  summary: >
    7    The PHP project released 8.5.13, 8.4.28, 8.3.37, 8.2.36 and 8.6.0 on 2026-11-19 with fixes for up to 18 CVEs per branch. The most direct is CVE-2026-129289: PHP-FPM keeps unread php://input bytes on a persistent FastCGI connection, so an unauthenticated multipart request can plant a second FastCGI request and run PHP code as the worker, but only behind a front end that reuses FastCGI connections, which standard nginx and Apache setups do not. The release also fixes CVE-2026-115560, left open in October, and follow-ups to the incomplete fix for the exploited PHP2Shell flaw CVE-2026-109619; no source reports exploitation of this release's CVEs or a public proof of concept.
    8  discovered_at: "2026-11-20T05:04:00Z"
    9  updated_at: "2026-12-27T15:13:50Z"
   10  event_date: "2026-11-19"
   11  run_id: 2026-11-20T0356Z-intel
   12  priority: notable
   13  immediate_action: null
   14  tags: [vulnerabilities, rce, pre-auth, patch-available]
   15  regions: [global]
   16  sectors: [public-sector, technology]
   17  entities: ["product:php", "product:cisco-expressway-series", "product:cisco-expressway-select-series", "product:cisco-ultra-reliable-wireless-backhaul", "product:cisco-unified-industrial-wireless-software", "product:cisco-duo-access-gateway"]
   18  techniques: [T1190, T1059, T1068]
   19  affected_products: ["PHP", "Cisco Expressway Series", "Cisco Expressway Select Series", "Cisco Ultra-Reliable Wireless Backhaul", "Cisco Unified Industrial Wireless Software", "Cisco Duo Access Gateway"]
   20  cves:
   21    - id: CVE-2026-129289
   22      cvss: "9.2"
   23      epss: null
   24      type: rce
   25      vector: zero-click
   26      auth: pre-auth
   27      status: [patch-available]
   28      affected: "PHP-FPM before 8.2.36, 8.3.37, 8.4.28 and 8.5.13 behind a front end that reuses FastCGI backend connections and an application path that opens php://input without reading it fully; the CNA range has no lower bound, so 8.1 and older are affected"
   29      fixed: "8.2.36; 8.3.37; 8.4.28; 8.5.13; 8.6.0; no upstream fix for 8.1 and older"
   30    - id: CVE-2026-115560
   31      cvss: "9.2"
   32      epss: null
   33      type: deserialization
   34      vector: zero-click
   35      auth: pre-auth
   36      status: [patch-available]
   37      affected: "PHP before 8.2.36, 8.3.37, 8.4.28 and 8.5.13 with session upload progress enabled, session data that is written with one serializer and read with another, and an object gadget chain"
   38      fixed: "8.2.36; 8.3.37; 8.4.28; 8.5.13; 8.6.0"
   39    - id: CVE-2026-151113
   40      cvss: "9.2"
   41      epss: null
   42      type: memory-corruption
   43      vector: zero-click
   44      auth: pre-auth
   45      status: [patch-available]
   46      affected: "PHP before 8.2.37, 8.3.38, 8.4.29, 8.5.14 and 8.6.1 run as an Apache module (mod_php)"
   47      fixed: "8.2.37; 8.3.38; 8.4.29; 8.5.14; 8.6.1"
   48    - id: CVE-2026-126714
   49      cvss: "9.2"
   50      epss: null
   51      type: deserialization
   52      vector: zero-click
   53      auth: pre-auth
   54      status: [patch-available]
   55      affected: "PHP before 8.2.36, 8.3.37, 8.4.28 and 8.5.13 with the default files session handler and an object gadget chain in the application"
   56      fixed: "8.2.36; 8.3.37; 8.4.28; 8.5.13; 8.6.0"
   57    - id: CVE-2026-129481
   58      cvss: "9.2"
   59      epss: null
   60      type: memory-corruption
   61      vector: zero-click
   62      auth: pre-auth
   63      status: [patch-available]
   64      affected: "PHP 8.3 before 8.3.37, 8.4 before 8.4.28 and 8.5 before 8.5.13, where a fatal error interrupts session shutdown; PHP 8.2 does not carry the affected field"
   65      fixed: "8.3.37; 8.4.28; 8.5.13; 8.6.0"
   66    - id: CVE-2026-129182
   67      cvss: "9.2"
   68      epss: null
   69      type: memory-corruption
   70      vector: zero-click
   71      auth: pre-auth
   72      status: [patch-available]
   73      affected: "PHP 8.5 before 8.5.13"
   74      fixed: "8.5.13; 8.6.0"
   75    - id: CVE-2026-129474
   76      cvss: "9.2"
   77      epss: null
   78      type: memory-corruption
   79      vector: zero-click
   80      auth: pre-auth
   81      status: [patch-available]
   82      affected: "PHP 8.5 before 8.5.13 on the built-in defaults (fatal error backtraces on, arguments included) with an application path that enters a magic method and request control over allocation size; php.ini-production (zend.exception_ignore_args=1) or fatal_error_backtraces=0 prevents the attack"
   83      fixed: "8.5.13; 8.6.0"
   84    - id: CVE-2026-129496
   85      cvss: "9.2"
   86      epss: null
   87      type: memory-corruption
   88      vector: zero-click
   89      auth: pre-auth
   90      status: [patch-available]
   91      affected: "PHP before 8.2.36, 8.3.37, 8.4.28 and 8.5.13 in non-thread-safe builds that write a startup diagnostic through a file-based error_log"
   92      fixed: "8.2.36; 8.3.37; 8.4.28; 8.5.13; 8.6.0"
   93    - id: CVE-2026-129291
   94      cvss: "8.8"
   95      epss: null
   96      type: lpe
   97      vector: local
   98      auth: post-auth
   99      status: [patch-available]
  100      affected: "PHP-FPM 8.2.7 to 8.2.35, 8.3 before 8.3.37, 8.4 before 8.4.28 and 8.5 before 8.5.13 with catch_workers_output enabled; 8.1.20 to 8.1.34 is affected with no fix"
  101      fixed: "8.2.36; 8.3.37; 8.4.28; 8.5.13; 8.6.0; none for 8.1"
  102  sources:
        … 4 sources record(s) unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, lines 103-118
  119    - url: "https://github.com/php/php-src/security/advisories/GHSA-6mvj-rw88-vq2q"
  120      publisher: "PHP project (GitHub advisory)"
  121      date: "2026-12-17"
  122      role: corroborating
        … 9 sources record(s) unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, lines 123-158
  159  closed_sources: []
  160  evidence: []
  161  verification: multi-source
  162  sourcing_note: >
  163    The PHP project is the disclosing party for its own software and its advisories and changelog are the primary; the CVSS 4.0 numbers come from the PHP CNA records, because the advisory pages show a severity label and a vector and NCSC.ch states that no numeric scores were published in the advisories it references. NCSC.ch restates the release and lists the exploitation status as unknown; The Register carries the October background.
  164  confidence: high
  165  references: ["2026-10-21/php-critical-release-pre-announced-cve-2026-109618-109619"]
  166  deep_dive: false
  167  deep_dive_category: null
  168  org_triage: null
  169  classification:
  170    reliability: A
  171    credibility: 2
  172  watchlist_hit: false
  173  actions:
  174    - "On every PHP-FPM server behind nginx with fastcgi_keep_conn on, Apache mod_proxy_fcgi with enablereuse=on or HAProxy in FastCGI mode, switch FastCGI backend connection reuse off until the server runs 8.2.36, 8.3.37, 8.4.28 or 8.5.13, because CVE-2026-129289 gives an unauthenticated request code execution as the worker wherever a connection is reused and an application path leaves php://input unread."
  175  updates:
  176  … 2026-11-22T14:58:11Z improvement: Two of the release's CVEs close gaps in the fix for CVE-2026-109619, the PHP2Shell flaw CISA has listed as exploited since 2026-10-26; no exploitation of this release's own CVEs is reported.
  183  … 2026-11-29T14:35:32Z correction internal: Citation placement: PHP's advisory now carries the clause on CVE-2026-129481, so the CISA catalogue citation vouches only for the CVE-2026-109619 listing; no statement changes.
  191  … 2026-12-06T15:02:20Z update: Cisco's advisory, final on 2026-12-01, lists Expressway and Expressway Select (fix X15.5.23, December 2026), Ultra-Reliable Wireless Backhaul and Unified Industrial Wireless Software (26.2.1b and 27.1.1) and Duo Access Gateway (3.3.0) as shipping the PHP affected by CVE-2026-126714, with no malicious use known to Cisco.
  200  … 2026-12-20T16:02:22Z correction: The watchTowr FAQ on CVE-2026-115560, the source of a statement that no exploitation was reported as of 2026-11-20, is no longer online; The Register reports that the identifier was reserved in October for an RCE bug, and NCSC.ch lists exploitation as unknown.
  208    - at: "2026-12-27T15:13:50Z"
  209      run_id: 2026-12-27T1406Z-audit
  210      type: update
  211      summary: >
  212        PHP 8.6.1, 8.5.14, 8.4.29, 8.3.38 and 8.2.37 of 17 December replace the November builds as the
  213        versions to run and fix the critical mod_php flaw CVE-2026-151113. Applications that share a session
  214        store with different serializers are also exposed to CVE-2026-115560.
  215      fields: [body, cves, sources]
  216  migrated_from: null
  217  ---
  218  
  219  PHP released 8.5.13, 8.4.28, 8.3.37, 8.2.36 and 8.6.0 on 2026-11-19, with up to 18 CVEs per branch ([PHP, 2026-11-19](https://www.php.net/ChangeLog-8.php)). The most direct is CVE-2026-129289: when php://input was opened but not read to the end, PHP-FPM leaves the unread request bytes on a persistent FastCGI connection, so a malformed multipart body can place a second FastCGI request inside the first, and an unauthenticated attacker can bypass front-end routing and execute attacker-controlled PHP code with the privileges of the worker ([PHP, 2026-11-19](https://github.com/php/php-src/security/advisories/GHSA-qc49-hpvq-g2w6)). It requires a front end that enables persistent backend connections and an application path that opens php://input without reading it fully; standard nginx and Apache configurations that close the FastCGI connection after each request are not affected by the demonstrated attack ([PHP, 2026-11-19](https://github.com/php/php-src/security/advisories/GHSA-qc49-hpvq-g2w6)).
  220  
  221  The release fixes two session flaws: CVE-2026-115560, the RCE identifier reserved in October and left open by the October emergency release ([The Register, 2026-11-18](https://theregister.com/patches/2026/11/18/another-critical-php-security-release-has-dropped/5310911)), where upload-progress session data is written in one serializer format and read in another, and CVE-2026-126714, where an interrupted write by the default files handler leaves a mixed old and new session file; both end in object injection and need an object gadget chain in the application ([PHP, 2026-11-19](https://github.com/php/php-src/security/advisories/GHSA-658j-r8rw-q6mx); [PHP, 2026-11-19](https://github.com/php/php-src/security/advisories/GHSA-fm2m-fjf5-v3cp)). The fix for the first disables upload progress by default ([PHP, 2026-11-19](https://github.com/php/php-src/security/advisories/GHSA-658j-r8rw-q6mx)). CVE-2026-129481, a use-after-free of a stale session filename after an interrupted shutdown, is in PHP's words an incomplete fix for CVE-2026-109619 ([PHP, 2026-11-19](https://github.com/php/php-src/security/advisories/GHSA-g3vh-838c-65v7)), the PHP2Shell flaw CISA has listed as exploited since 2026-10-26 ([CISA, 2026-11-20](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json)), and affects PHP 8.3 onward, and CVE-2026-129182, for PHP 8.5 only, covers further scenarios after the 8.5.12 fix ([PHP, 2026-11-19](https://github.com/php/php-src/security/advisories/GHSA-g3vh-838c-65v7); [PHP, 2026-11-19](https://github.com/php/php-src/security/advisories/GHSA-2fjv-p558-g82m)).
  222  
  223  CVE-2026-129474, PHP 8.5 only, is exposed on the built-in defaults, because fatal error backtraces are on in 8.5 and the default includes arguments, and php.ini-production, which sets zend.exception_ignore_args=1, or fatal_error_backtraces=0 prevents the attack; PHP confirmed code execution on 8.5 ([PHP, 2026-11-19](https://github.com/php/php-src/security/advisories/GHSA-8mjj-2r7p-4hg2)). CVE-2026-129496 needs a startup diagnostic written through a file-based error_log in a non-thread-safe build ([PHP, 2026-11-19](https://github.com/php/php-src/security/advisories/GHSA-gr4f-wgx5-jpfv)). CVE-2026-129291, an epoll use-after-free in PHP-FPM, gives root from a worker where catch_workers_output is on and the FPM master runs as root ([PHP, 2026-11-19](https://github.com/php/php-src/security/advisories/GHSA-jm4m-qfqx-967m)). NCSC.ch lists exploitation as unknown with no public proof of concept referenced ([NCSC.ch, 2026-11-19](https://security-hub.ncsc.admin.ch/#/posts/13212)).
  224  
  225  **Exposure:** PHP 8.5 without php.ini-production settings is exposed to CVE-2026-129474 on the defaults, when an application path enters a magic method ([PHP, 2026-11-19](https://github.com/php/php-src/security/advisories/GHSA-8mjj-2r7p-4hg2)). For CVE-2026-129289, PHP-FPM servers whose front end keeps FastCGI backend connections open (nginx fastcgi_keep_conn on, Apache mod_proxy_fcgi enablereuse=on, HAProxy in FastCGI mode) and whose applications open php://input without consuming it, which the PHP advisory says some frameworks do; standard setups are outside the demonstrated attack ([PHP, 2026-11-19](https://github.com/php/php-src/security/advisories/GHSA-qc49-hpvq-g2w6)). The session flaws need an object gadget chain in the application, and the version is shown by `php -v` on the host or in the container image.
  226  
  227  **Detection:** in web and proxy access logs, malformed multipart/form-data bodies sent to endpoints whose application opens php://input without consuming it, followed by PHP execution that no logged request explains; in process telemetry, a shell or network tool spawned by the PHP-FPM worker, which follows from worker-level code execution.
  228  
  229  **Defender takeaway:** move the PHP runtime, not the CMS or its plugins, to the fixed build of its branch and restart PHP-FPM; where that waits, turn FastCGI connection reuse off ([PHP, 2026-11-19](https://github.com/php/php-src/security/advisories/GHSA-qc49-hpvq-g2w6)). PHP 8.1 hosts need a newer branch for CVE-2026-129291 ([PHP, 2026-11-19](https://github.com/php/php-src/security/advisories/GHSA-jm4m-qfqx-967m)).
  230  
  231  ## Improvement — 2026-11-22T14:58:11Z
  232  
  233  CVE-2026-129481 and CVE-2026-129182 follow up the fix for CVE-2026-109619 ([PHP, 2026-11-19](https://github.com/php/php-src/security/advisories/GHSA-g3vh-838c-65v7); [PHP, 2026-11-19](https://github.com/php/php-src/security/advisories/GHSA-2fjv-p558-g82m)), the PHP2Shell session flaw that CISA has listed as exploited since 2026-10-26 ([CISA, 2026-11-20](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json)); hosts still on the October builds of 8.3 and later remain on the incomplete fix for an exploited flaw. No source reports exploitation of the follow-ups themselves.
  234  
  235  ## Update — 2026-12-06T15:02:20Z   … unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, 111 words, lines 235-238
  239  ## Correction — 2026-12-20T16:02:22Z   … unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, 62 words, lines 239-242
  243  ## Update — 2026-12-27T15:13:50Z
  244  
  245  PHP 8.6.1, 8.5.14, 8.4.29, 8.3.38 and 8.2.37 of 17 December replace the November builds as the versions to run. They fix 15 more flaws ([PHP, 2026-11-19](https://www.php.net/ChangeLog-8.php)). In CVE-2026-151113, rated critical, one unauthenticated request can crash a worker and may run code where Apache runs PHP in-process (mod_php). PHP demonstrated it with a local `ErrorDocument 400` that points to a PHP script, and says the underlying problem is wider. Until the update, set `ErrorDocument 400 default` and `ErrorDocument 500 default` there, which does not cover every path; PHP-FPM is not affected ([PHP, 2026-12-17](https://github.com/php/php-src/security/advisories/GHSA-6mvj-rw88-vq2q)).
  246  
  247  For CVE-2026-115560, applications that share one session store but use different serializers are exposed too, not only one that switches at runtime. Where upload progress is enabled explicitly, all of them must use the same `session.serialize_handler`, even after the update ([PHP, 2026-11-19](https://github.com/php/php-src/security/advisories/GHSA-658j-r8rw-q6mx)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 2fa6ea32897234577429083bac346b7f1c0f298b: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -9 +9 @@ discovered_at: "2026-11-20T05:04:00Z"
updated_at: [-"2026-12-06T15:02:20Z"-]{+"2026-12-27T15:13:50Z"+}
@@ -37 +37 @@ cves:
… before 8.2.36, 8.3.37, 8.4.28 and 8.5.13 with session upload progress [-enabled-]{+enabled, session data that is written with one serializer and read with another,+} and an object gadget [-chain in the application"-]{+chain"+}
@@ -38,0 +39,9 @@ cves:
  {+- id: CVE-2026-151113+}
{+    cvss: "9.2"+}
{+    epss: null+}
{+    type: memory-corruption+}
{+    vector: zero-click+}
{+    auth: pre-auth+}
{+    status: [patch-available]+}
{+    affected: "PHP before 8.2.37, 8.3.38, 8.4.29, 8.5.14 and 8.6.1 run as an Apache module (mod_php)"+}
{+    fixed: "8.2.37; 8.3.38; 8.4.29; 8.5.14; 8.6.1"+}
@@ -109,0 +119,4 @@ sources:
  {+- url: "https://github.com/php/php-src/security/advisories/GHSA-6mvj-rw88-vq2q"+}
{+    publisher: "PHP project (GitHub advisory)"+}
{+    date: "2026-12-17"+}
{+    role: corroborating+}
@@ -194,0 +208,8 @@ updates:
  {+- at: "2026-12-27T15:13:50Z"+}
{+    run_id: 2026-12-27T1406Z-audit+}
{+    type: update+}
{+    summary: >+}
{+      PHP 8.6.1, 8.5.14, 8.4.29, 8.3.38 and 8.2.37 of 17 December replace the November builds as the+}
{+      versions to run and fix the critical mod_php flaw CVE-2026-151113. Applications that share a session+}
{+      store with different serializers are also exposed to CVE-2026-115560.+}
{+    fields: [body, cves, sources]+}
@@ -212 +233 @@ CVE-2026-129474, PHP 8.5 only, is exposed on the built-in defaults, because fata
… since 2026-10-26 ([CISA, 2026-11-20](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json)); hosts still on the October builds {+of 8.3 and later+} remain on the incomplete fix for an exploited flaw. No …
@@ -220,0 +242,6 @@ The watchTowr FAQ on CVE-2026-115560, cited for the flaw's October background an

{+## Update — 2026-12-27T15:13:50Z+}

{+PHP 8.6.1, 8.5.14, 8.4.29, 8.3.38 and 8.2.37 of 17 December replace the … (92 words, whole in the current state above) … which does not cover every path; PHP-FPM is not affected ([PHP, 2026-12-17](https://github.com/php/php-src/security/advisories/GHSA-6mvj-rw88-vq2q)).+}

{+For CVE-2026-115560, applications that share one session store but use different serializers … (42 words, whole in the current state above) … them must use the same `session.serialize_handler`, even after the update ([PHP, 2026-11-19](https://github.com/php/php-src/security/advisories/GHSA-658j-r8rw-q6mx)).+}

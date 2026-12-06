# review entries/2026-11-20/php-8-5-13-release-fpm-request-smuggling-session-flaws.md against 08fbd88231e9971af78932bea5c00a5e5298f9f9 for 2026-12-06T1406Z-audit: current state and every change whole; collapsed: updates 2/3, sections 1/2 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "PHP 8.5.13, 8.4.28, 8.3.37 and 8.2.36: CVE-2026-129289 lets an unauthenticated request smuggle a second FastCGI request into PHP-FPM and run PHP code when the front end reuses FastCGI connections; the release also fixes the session flaw left open in October and follow-ups to an incomplete earlier fix (CVSS 4.0 9.2)"
    5  headline: "PHP 8.5.13, 8.4.28, 8.3.37, 8.2.36: FPM request smuggling to code execution; the open session flaw is fixed"
    6  summary: >
    7    The PHP project released 8.5.13, 8.4.28, 8.3.37, 8.2.36 and 8.6.0 on 2026-11-19 with fixes for up to 18 CVEs per branch. The most direct is CVE-2026-129289: PHP-FPM keeps unread php://input bytes on a persistent FastCGI connection, so an unauthenticated multipart request can plant a second FastCGI request and run PHP code as the worker, but only behind a front end that reuses FastCGI connections, which standard nginx and Apache setups do not. The release also fixes CVE-2026-115560, left open in October, and follow-ups to the incomplete fix for the exploited PHP2Shell flaw CVE-2026-109619; no source reports exploitation of this release's CVEs or a public proof of concept.
    8  discovered_at: "2026-11-20T05:04:00Z"
    9  updated_at: "2026-12-06T15:02:20Z"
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
   37      affected: "PHP before 8.2.36, 8.3.37, 8.4.28 and 8.5.13 with session upload progress enabled and an object gadget chain in the application"
   38      fixed: "8.2.36; 8.3.37; 8.4.28; 8.5.13; 8.6.0"
   39    - id: CVE-2026-126714
   40      cvss: "9.2"
   41      epss: null
   42      type: deserialization
   43      vector: zero-click
   44      auth: pre-auth
   45      status: [patch-available]
   46      affected: "PHP before 8.2.36, 8.3.37, 8.4.28 and 8.5.13 with the default files session handler and an object gadget chain in the application"
   47      fixed: "8.2.36; 8.3.37; 8.4.28; 8.5.13; 8.6.0"
   48    - id: CVE-2026-129481
   49      cvss: "9.2"
   50      epss: null
   51      type: memory-corruption
   52      vector: zero-click
   53      auth: pre-auth
   54      status: [patch-available]
   55      affected: "PHP 8.3 before 8.3.37, 8.4 before 8.4.28 and 8.5 before 8.5.13, where a fatal error interrupts session shutdown; PHP 8.2 does not carry the affected field"
   56      fixed: "8.3.37; 8.4.28; 8.5.13; 8.6.0"
   57    - id: CVE-2026-129182
   58      cvss: "9.2"
   59      epss: null
   60      type: memory-corruption
   61      vector: zero-click
   62      auth: pre-auth
   63      status: [patch-available]
   64      affected: "PHP 8.5 before 8.5.13"
   65      fixed: "8.5.13; 8.6.0"
   66    - id: CVE-2026-129474
   67      cvss: "9.2"
   68      epss: null
   69      type: memory-corruption
   70      vector: zero-click
   71      auth: pre-auth
   72      status: [patch-available]
   73      affected: "PHP 8.5 before 8.5.13 on the built-in defaults (fatal error backtraces on, arguments included) with an application path that enters a magic method and request control over allocation size; php.ini-production (zend.exception_ignore_args=1) or fatal_error_backtraces=0 prevents the attack"
   74      fixed: "8.5.13; 8.6.0"
   75    - id: CVE-2026-129496
   76      cvss: "9.2"
   77      epss: null
   78      type: memory-corruption
   79      vector: zero-click
   80      auth: pre-auth
   81      status: [patch-available]
   82      affected: "PHP before 8.2.36, 8.3.37, 8.4.28 and 8.5.13 in non-thread-safe builds that write a startup diagnostic through a file-based error_log"
   83      fixed: "8.2.36; 8.3.37; 8.4.28; 8.5.13; 8.6.0"
   84    - id: CVE-2026-129291
   85      cvss: "8.8"
   86      epss: null
   87      type: lpe
   88      vector: local
   89      auth: post-auth
   90      status: [patch-available]
   91      affected: "PHP-FPM 8.2.7 to 8.2.35, 8.3 before 8.3.37, 8.4 before 8.4.28 and 8.5 before 8.5.13 with catch_workers_output enabled; 8.1.20 to 8.1.34 is affected with no fix"
   92      fixed: "8.2.36; 8.3.37; 8.4.28; 8.5.13; 8.6.0; none for 8.1"
   93  sources:
   94    - url: "https://www.php.net/ChangeLog-8.php"
   95      publisher: "PHP project (ChangeLog)"
   96      date: "2026-11-19"
   97      role: primary
   98    - url: "https://github.com/php/php-src/security/advisories/GHSA-qc49-hpvq-g2w6"
   99      publisher: "PHP project (GHSA-qc49-hpvq-g2w6)"
  100      date: "2026-11-19"
  101      role: primary
  102    - url: "https://github.com/php/php-src/security/advisories/GHSA-658j-r8rw-q6mx"
  103      publisher: "PHP project (GHSA-658j-r8rw-q6mx)"
  104      date: "2026-11-19"
  105      role: primary
  106    - url: "https://github.com/php/php-src/security/advisories/GHSA-fm2m-fjf5-v3cp"
  107      publisher: "PHP project (GHSA-fm2m-fjf5-v3cp)"
  108      date: "2026-11-19"
  109      role: primary
  110    - url: "https://github.com/php/php-src/security/advisories/GHSA-g3vh-838c-65v7"
  111      publisher: "PHP project (GHSA-g3vh-838c-65v7)"
  112      date: "2026-11-19"
  113      role: primary
  114    - url: "https://github.com/php/php-src/security/advisories/GHSA-2fjv-p558-g82m"
  115      publisher: "PHP project (GHSA-2fjv-p558-g82m)"
  116      date: "2026-11-19"
  117      role: primary
  118    - url: "https://github.com/php/php-src/security/advisories/GHSA-8mjj-2r7p-4hg2"
  119      publisher: "PHP project (GHSA-8mjj-2r7p-4hg2)"
  120      date: "2026-11-19"
  121      role: primary
  122    - url: "https://github.com/php/php-src/security/advisories/GHSA-gr4f-wgx5-jpfv"
  123      publisher: "PHP project (GHSA-gr4f-wgx5-jpfv)"
  124      date: "2026-11-19"
  125      role: primary
  126    - url: "https://github.com/php/php-src/security/advisories/GHSA-jm4m-qfqx-967m"
  127      publisher: "PHP project (GHSA-jm4m-qfqx-967m)"
  128      date: "2026-11-19"
  129      role: primary
  130    - url: "https://security-hub.ncsc.admin.ch/#/posts/13212"
  131      publisher: "NCSC.ch Cyber Security Hub"
  132      date: "2026-11-19"
  133      role: corroborating
  134    - url: "https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-phpaftershell-nov-2026-kT9pL4Xe"
  135      publisher: "Cisco PSIRT (cisco-sa-phpaftershell-nov-2026, version 1.2 of 2026-12-01)"
  136      date: "2026-11-23"
  137      role: corroborating
  138    - url: "https://watchtowr.com/intelligence/php-cve-2026-115560-faq/"
  139      publisher: "watchTowr"
  140      date: "2026-11-20"
  141      role: corroborating
  142    - url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
  143      publisher: "CISA KEV catalog"
  144      date: "2026-11-20"
  145      role: corroborating
  146  closed_sources: []
  147  evidence: []
  148  verification: multi-source
  149  sourcing_note: >
  150    The PHP project is the disclosing party for its own software and its advisories and changelog are the primary; the CVSS 4.0 numbers come from the PHP CNA records, because the advisory pages show a severity label and a vector and NCSC.ch states that no numeric scores were published in the advisories it references. NCSC.ch and watchTowr restate the release and add the exploitation status.
  151  confidence: high
  152  references: ["2026-10-21/php-critical-release-pre-announced-cve-2026-109618-109619"]
  153  deep_dive: false
  154  deep_dive_category: null
  155  org_triage: null
  156  classification:
  157    reliability: A
  158    credibility: 2
  159  watchlist_hit: false
  160  actions:
  161    - "On every PHP-FPM server behind nginx with fastcgi_keep_conn on, Apache mod_proxy_fcgi with enablereuse=on or HAProxy in FastCGI mode, switch FastCGI backend connection reuse off until the server runs 8.2.36, 8.3.37, 8.4.28 or 8.5.13, because CVE-2026-129289 gives an unauthenticated request code execution as the worker wherever a connection is reused and an application path leaves php://input unread."
  162  updates:
  163  … 2026-11-22T14:58:11Z improvement: Two of the release's CVEs close gaps in the fix for CVE-2026-109619, the PHP2Shell flaw CISA has listed as exploited since 2026-10-26; no exploitation of this release's own CVEs is reported.
  170  … 2026-11-29T14:35:32Z correction internal: Citation placement: PHP's advisory now carries the clause on CVE-2026-129481, so the CISA catalogue citation vouches only for the CVE-2026-109619 listing; no statement changes.
  178    - at: "2026-12-06T15:02:20Z"
  179      run_id: 2026-12-06T1406Z-audit
  180      type: update
  181      summary: >
  182        Cisco's advisory, final on 2026-12-01, lists Expressway and Expressway Select (fix X15.5.23,
  183        December 2026), Ultra-Reliable Wireless Backhaul and Unified Industrial Wireless Software (26.2.1b
  184        and 27.1.1) and Duo Access Gateway (3.3.0) as shipping the PHP affected by CVE-2026-126714, with no
  185        malicious use known to Cisco.
  186      fields: [affected_products, body, entities, sources]
  187  migrated_from: null
  188  ---
  189  
  190  PHP released 8.5.13, 8.4.28, 8.3.37, 8.2.36 and 8.6.0 on 2026-11-19, with up to 18 CVEs per branch ([PHP, 2026-11-19](https://www.php.net/ChangeLog-8.php)). The most direct is CVE-2026-129289: when php://input was opened but not read to the end, PHP-FPM leaves the unread request bytes on a persistent FastCGI connection, so a malformed multipart body can place a second FastCGI request inside the first, and an unauthenticated attacker can bypass front-end routing and execute attacker-controlled PHP code with the privileges of the worker ([PHP, 2026-11-19](https://github.com/php/php-src/security/advisories/GHSA-qc49-hpvq-g2w6)). It requires a front end that enables persistent backend connections and an application path that opens php://input without reading it fully; standard nginx and Apache configurations that close the FastCGI connection after each request are not affected by the demonstrated attack ([PHP, 2026-11-19](https://github.com/php/php-src/security/advisories/GHSA-qc49-hpvq-g2w6)).
  191  
  192  Two session flaws close the item the October release left open ([watchTowr, 2026-11-20](https://watchtowr.com/intelligence/php-cve-2026-115560-faq/)): CVE-2026-115560, where upload-progress session data is written in one serializer format and read in another, and CVE-2026-126714, where an interrupted write by the default files handler leaves a mixed old and new session file; both end in object injection and need an object gadget chain in the application ([PHP, 2026-11-19](https://github.com/php/php-src/security/advisories/GHSA-658j-r8rw-q6mx); [PHP, 2026-11-19](https://github.com/php/php-src/security/advisories/GHSA-fm2m-fjf5-v3cp)). The fix for the first disables upload progress by default ([PHP, 2026-11-19](https://github.com/php/php-src/security/advisories/GHSA-658j-r8rw-q6mx)). CVE-2026-129481, a use-after-free of a stale session filename after an interrupted shutdown, is in PHP's words an incomplete fix for CVE-2026-109619 ([PHP, 2026-11-19](https://github.com/php/php-src/security/advisories/GHSA-g3vh-838c-65v7)), the PHP2Shell flaw CISA has listed as exploited since 2026-10-26 ([CISA, 2026-11-20](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json)), and affects PHP 8.3 onward, and CVE-2026-129182, for PHP 8.5 only, covers further scenarios after the 8.5.12 fix ([PHP, 2026-11-19](https://github.com/php/php-src/security/advisories/GHSA-g3vh-838c-65v7); [PHP, 2026-11-19](https://github.com/php/php-src/security/advisories/GHSA-2fjv-p558-g82m)).
  193  
  194  CVE-2026-129474, PHP 8.5 only, is exposed on the built-in defaults, because fatal error backtraces are on in 8.5 and the default includes arguments, and php.ini-production, which sets zend.exception_ignore_args=1, or fatal_error_backtraces=0 prevents the attack; PHP confirmed code execution on 8.5 ([PHP, 2026-11-19](https://github.com/php/php-src/security/advisories/GHSA-8mjj-2r7p-4hg2)). CVE-2026-129496 needs a startup diagnostic written through a file-based error_log in a non-thread-safe build ([PHP, 2026-11-19](https://github.com/php/php-src/security/advisories/GHSA-gr4f-wgx5-jpfv)). CVE-2026-129291, an epoll use-after-free in PHP-FPM, gives root from a worker where catch_workers_output is on and the FPM master runs as root ([PHP, 2026-11-19](https://github.com/php/php-src/security/advisories/GHSA-jm4m-qfqx-967m)). NCSC.ch lists exploitation as unknown with no public proof of concept referenced, and watchTowr reports none as of 2026-11-20 ([NCSC.ch, 2026-11-19](https://security-hub.ncsc.admin.ch/#/posts/13212); [watchTowr, 2026-11-20](https://watchtowr.com/intelligence/php-cve-2026-115560-faq/)).
  195  
  196  **Exposure:** PHP 8.5 without php.ini-production settings is exposed to CVE-2026-129474 on the defaults, when an application path enters a magic method ([PHP, 2026-11-19](https://github.com/php/php-src/security/advisories/GHSA-8mjj-2r7p-4hg2)). For CVE-2026-129289, PHP-FPM servers whose front end keeps FastCGI backend connections open (nginx fastcgi_keep_conn on, Apache mod_proxy_fcgi enablereuse=on, HAProxy in FastCGI mode) and whose applications open php://input without consuming it, which the PHP advisory says some frameworks do; standard setups are outside the demonstrated attack ([PHP, 2026-11-19](https://github.com/php/php-src/security/advisories/GHSA-qc49-hpvq-g2w6)). The session flaws need an object gadget chain in the application, and the version is shown by `php -v` on the host or in the container image.
  197  
  198  **Detection:** in web and proxy access logs, malformed multipart/form-data bodies sent to endpoints whose application opens php://input without consuming it, followed by PHP execution that no logged request explains; in process telemetry, a shell or network tool spawned by the PHP-FPM worker, which follows from worker-level code execution.
  199  
  200  **Defender takeaway:** move the PHP runtime, not the CMS or its plugins, to the fixed build of its branch and restart PHP-FPM; where that waits, turn FastCGI connection reuse off ([PHP, 2026-11-19](https://github.com/php/php-src/security/advisories/GHSA-qc49-hpvq-g2w6)). PHP 8.1 hosts need a newer branch for CVE-2026-129291 ([PHP, 2026-11-19](https://github.com/php/php-src/security/advisories/GHSA-jm4m-qfqx-967m)).
  201  
  202  ## Improvement — 2026-11-22T14:58:11Z   … unchanged since 08fbd88231e9971af78932bea5c00a5e5298f9f9, 50 words, lines 202-205
  206  ## Update — 2026-12-06T15:02:20Z
  207  
  208  Cisco's advisory on CVE-2026-126714, the PHP session flaw it references as phpAfterShell, reached its final version on 2026-12-01 and lists the Cisco products known to include the affected PHP: Expressway and Expressway Select Series, fixed in X15.5.23 with an estimated date of December 2026; Ultra-Reliable Wireless Backhaul and Unified Industrial Wireless Software, fixed in 26.2.1b (December 2026) and 27.1.1 (March 2027); and Duo Access Gateway, fixed in 3.3.0 ([Cisco PSIRT, 2026-11-23](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-phpaftershell-nov-2026-kT9pL4Xe)). Any workaround is documented per product in the Cisco bug records, and Cisco lists its firewall software, ISE, IOS XE, IOS XR, NX-OS and Catalyst SD-WAN components as not affected ([Cisco PSIRT, 2026-11-23](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-phpaftershell-nov-2026-kT9pL4Xe)). Cisco is not aware of public announcements or malicious use of the flaw ([Cisco PSIRT, 2026-11-23](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-phpaftershell-nov-2026-kT9pL4Xe)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 08fbd88231e9971af78932bea5c00a5e5298f9f9: removed [-...-], added {+...+}, @@ gives the line numbers)

@@ -9 +9 @@ discovered_at: "2026-11-20T05:04:00Z"
updated_at: [-null-]{+"2026-12-06T15:02:20Z"+}
@@ -17 +17 @@ sectors: [public-sector, technology]
entities: [-["product:php"]-]{+["product:php", "product:cisco-expressway-series", "product:cisco-expressway-select-series", "product:cisco-ultra-reliable-wireless-backhaul", "product:cisco-unified-industrial-wireless-software", "product:cisco-duo-access-gateway"]+}
@@ -19 +19 @@ techniques: [T1190, T1059, T1068]
affected_products: [-["PHP"]-]{+["PHP", "Cisco Expressway Series", "Cisco Expressway Select Series", "Cisco Ultra-Reliable Wireless Backhaul", "Cisco Unified Industrial Wireless Software", "Cisco Duo Access Gateway"]+}
@@ -133,0 +134,4 @@ sources:
  {+- url: "https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-phpaftershell-nov-2026-kT9pL4Xe"+}
{+    publisher: "Cisco PSIRT (cisco-sa-phpaftershell-nov-2026, version 1.2 of 2026-12-01)"+}
{+    date: "2026-11-23"+}
{+    role: corroborating+}
@@ -173,0 +178,9 @@ updates:
  {+- at: "2026-12-06T15:02:20Z"+}
{+    run_id: 2026-12-06T1406Z-audit+}
{+    type: update+}
{+    summary: >+}
{+      Cisco's advisory, final on 2026-12-01, lists Expressway and Expressway Select (fix X15.5.23,+}
{+      December 2026), Ultra-Reliable Wireless Backhaul and Unified Industrial Wireless Software (26.2.1b+}
{+      and 27.1.1) and Duo Access Gateway (3.3.0) as shipping the PHP affected by CVE-2026-126714, with no+}
{+      malicious use known to Cisco.+}
{+    fields: [affected_products, body, entities, sources]+}
@@ -191,0 +205,4 @@ CVE-2026-129481 and CVE-2026-129182 follow up the fix for CVE-2026-109619 ([PHP,

{+## Update — 2026-12-06T15:02:20Z+}

{+Cisco's advisory on CVE-2026-126714, the PHP session flaw it references as phpAfterShell, reached its final version on 2026-12-01 and lists the Cisco products known to include the affected PHP: Expressway and Expressway Select Series, fixed in X15.5.23 with an estimated date of December 2026; Ultra-Reliable Wireless Backhaul and Unified Industrial Wireless Software, fixed in 26.2.1b (December 2026) and 27.1.1 (March 2027); and Duo Access Gateway, fixed in 3.3.0 ([Cisco PSIRT, 2026-11-23](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-phpaftershell-nov-2026-kT9pL4Xe)). Any workaround is documented per product in the Cisco bug records, and Cisco lists its firewall software, ISE, IOS XE, IOS XR, NX-OS and Catalyst SD-WAN components as not affected ([Cisco PSIRT, 2026-11-23](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-phpaftershell-nov-2026-kT9pL4Xe)). Cisco is not aware of public announcements or malicious use of the flaw ([Cisco PSIRT, 2026-11-23](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-phpaftershell-nov-2026-kT9pL4Xe)).+}

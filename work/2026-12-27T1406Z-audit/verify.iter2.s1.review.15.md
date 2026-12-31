# review entries/2026-08-19/cve-2026-15748-forminator-forms-unauth-file-upload-rce.md against f218f53cb69b0c1cddd97e6c03f48dd232f86e91 for 2026-12-27T1406Z-audit: current state and every change whole; collapsed: sources 4/4, evidence 5/5, updates 1/2, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-15748, Forminator Forms (WordPress): unauthenticated file upload to code execution through forged upload field settings (CVSS 9.8)"
    5  headline: "Forminator upload flaw now exploited: update to 1.56.2 and check upload folders for PHP files"
    6  summary: >
    7    Censys saw an operator exploit CVE-2026-15748 in Forminator Forms; two sites stored its webshell files
    8    but did not execute them. Update 1.56.1 and earlier to 1.56.2 and check upload folders.
    9  discovered_at: "2026-08-19T05:25:00Z"
   10  updated_at: "2026-12-26T04:33:19Z"
   11  event_date: "2026-08-17"
   12  run_id: 2026-08-19T0410Z-intel
   13  priority: high
   14  immediate_action: null
   15  tags: [vulnerabilities, rce, pre-auth, actively-exploited, patch-available]
   16  regions: [global, europe, switzerland]
   17  sectors: [public-sector, education, technology]
   18  entities: []
   19  techniques: [T1190, T1505.003]
   20  affected_products: ["WPMU DEV Forminator Forms"]
   21  cves:
   22    - id: CVE-2026-15748
   23      cvss: "9.8"
   24      epss: null
   25      type: rce
   26      vector: zero-click
   27      auth: pre-auth
   28      status: [exploited, patch-available]
   29      affected: "Forminator Forms ≤ 1.56.1"
   30      fixed: "1.56.2 (released 2026-07-31)"
   31  sources:
        … 4 sources record(s) unchanged since f218f53cb69b0c1cddd97e6c03f48dd232f86e91, lines 32-47
   48  closed_sources: []
   49  evidence:
        … 5 evidence record(s) unchanged since f218f53cb69b0c1cddd97e6c03f48dd232f86e91, lines 50-60
   61  verification: multi-source
   62  sourcing_note: >
   63    Wordfence is the sole assessor of the mechanism and other publishers relay it; Censys alone reports the exploitation.
   64  confidence: high
   65  references: []
   66  deep_dive: false
   67  deep_dive_category: null
   68  org_triage: null
   69  classification:
   70    reliability: B
   71    credibility: 2
   72  watchlist_hit: false
   73  actions:
   74    - "Update every Forminator Forms site at or below 1.56.1 to 1.56.2 or later, and check upload folders, including any custom storage root, for PHP files nobody added."
   75    - "On any Forminator site configured with a Custom File Upload Storage root, verify that directory carries the .htaccess file blocking PHP execution; Wordfence states the protection can be missing there even though the default upload path has it."
   76  updates:
   77  … 2026-12-26T04:33:19Z update: An operator exploited CVE-2026-15748 in December: the exploit went to 23 Forminator sites; two stored a webshell file but did not execute it.
   87    - at: "2026-12-31T07:44:21Z"
   88      run_id: 2026-12-27T1406Z-audit
   89      type: improvement
   90      internal: true
   91      summary: >
   92        Cites the Wordfence post for its own publication date and the date of the fix.
   93      fields: [body]
   94  migrated_from: null
   95  ---
   96  
   97  Wordfence published the technical write-up for CVE-2026-15748 on 2026-08-17, seventeen days after the fix shipped ([Wordfence Intelligence, 2026-08-17](https://malware.news/t/600-000-wordpress-sites-affected-by-arbitrary-file-upload-vulnerability-in-forminator-forms-wordpress-plugin/124864)), and Switzerland's NCSC relayed it the following day alongside three other WordPress plugin flaws ([NCSC-CH Cyber Security Hub, 2026-08-18](https://security-hub.ncsc.admin.ch/#/posts/12860)). The flaw affects the Forminator Forms plugin, which carries more than 600,000 active installs, and it is rated CVSS 9.8 with Wordfence acting as CVE Naming Authority: "The Forminator Forms plugin for WordPress is vulnerable to Arbitrary File Upload in all versions up to, and including, 1.56.1 via the handle_file_upload function" ([Wordfence Intelligence, 2026-08-17](https://malware.news/t/600-000-wordpress-sites-affected-by-arbitrary-file-upload-vulnerability-in-forminator-forms-wordpress-plugin/124864)).
   98  
   99  The mechanism is two defects meeting. The upload screen is a blocklist of dangerous extensions matched against MIME-type keys, and it compares those keys exactly — so a key expressed in pipe-alternative form is simply not found in the list and the file passes. Separately, the public submission handler trusts the upload field's type configuration as submitted, which means a forged value in a Select field on the same form can rewrite what the upload field is willing to accept. Wordfence's own description puts both halves together: the blocklist "performs exact-key matching that is bypassed by pipe-alternative MIME type keys, combined with a public submission handler that trusts attacker-controlled upload field configuration injected via a forged Select field value" ([Wordfence Intelligence, 2026-08-17](https://malware.news/t/600-000-wordpress-sites-affected-by-arbitrary-file-upload-vulnerability-in-forminator-forms-wordpress-plugin/124864)). The consequence is a PHP file written into the site and executed — full site compromise, with no authentication required.
  100  
  101  Two preconditions decide which of those 600,000 sites actually matter, and they are unusually easy to check. First, the form itself: "The vulnerability is only exploitable on sites that have a form containing both a File Upload field and a Select field" ([Wordfence Intelligence, 2026-08-17](https://malware.news/t/600-000-wordpress-sites-affected-by-arbitrary-file-upload-vulnerability-in-forminator-forms-wordpress-plugin/124864)) — an installation with no such form is not reachable by this path. Second, and cutting the other way, the built-in mitigation is not always present. By default uploads land in a directory whose `.htaccess` file blocks PHP execution, but Wordfence notes that "if an administrator has configured a Custom File Upload Storage root, that root can end up without the .htaccess protection because it is created only when it is first needed" during a frontend request where the helper that writes that file is not loaded ([Wordfence Intelligence, 2026-08-17](https://malware.news/t/600-000-wordpress-sites-affected-by-arbitrary-file-upload-vulnerability-in-forminator-forms-wordpress-plugin/124864)). A site that looks hardened by default configuration may not be, and the deciding factor is an administrator setting rather than the plugin version.
  102  
  103  Wordfence's published timeline records the submission from the researcher credited as daroo arriving through its bug-bounty programme on 2026-07-11, validation and full disclosure to the vendor on 2026-07-14, the vendor submitting a patch for review on 2026-07-20, release of the fully patched 1.56.2 on 2026-07-31, and the root-cause write-up on 2026-08-17 ([Wordfence Intelligence, 2026-08-17](https://malware.news/t/600-000-wordpress-sites-affected-by-arbitrary-file-upload-vulnerability-in-forminator-forms-wordpress-plugin/124864)). Neither Wordfence's post nor the Swiss advisory reported observed exploitation at disclosure, and NCSC-CH recorded the exploitation status of its bundle as unknown ([NCSC-CH Cyber Security Hub, 2026-08-18](https://security-hub.ncsc.admin.ch/#/posts/12860)).
  104  
  105  Detection concentrates on the file-system outcome, because the request that produces it is an ordinary form submission. In web and file-integrity telemetry, the durable signals are new or modified `.php` files appearing anywhere under the WordPress root — especially inside upload directories, which should never contain executable code — and subsequent direct HTTP requests to those paths, which is the step that turns an uploaded file into execution. In access logs, POST submissions to the plugin's public form-submission endpoint followed within seconds by a GET to a newly created path under the uploads tree is the sequence worth alerting on. **Triage:** legitimate form traffic uploads files to those same directories all day, so an upload event alone is meaningless — the discriminators are the file extension, whether the file is subsequently requested directly rather than only referenced by an administrator viewing the submission, and whether the storage directory carries its execution-blocking configuration. Hardening beyond the update is the same control the default configuration already relies on: ensure PHP execution is blocked in every directory that receives uploads, including any custom storage root.
  106  
  107  ## Update — 2026-12-26T04:33:19Z
  108  
  109  An operator exploited CVE-2026-15748 in December: the exploit went to 23 Forminator sites; two stored a webshell file but did not execute it ([Censys, 2026-12-23](https://censys.com/blog/operator-mass-exploits-wordpress-file-upload-plugins-university-firewall/)). Of the 23 sites, 12 ran version 1.56.2 or later ([Censys, 2026-12-23](https://censys.com/blog/operator-mass-exploits-wordpress-file-upload-plugins-university-firewall/)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain f218f53cb69b0c1cddd97e6c03f48dd232f86e91: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -86,0 +87,7 @@ updates:
  {+- at: "2026-12-31T07:44:21Z"+}
{+    run_id: 2026-12-27T1406Z-audit+}
{+    type: improvement+}
{+    internal: true+}
{+    summary: >+}
{+      Cites the Wordfence post for its own publication date and the date of the fix.+}
{+    fields: [body]+}
@@ -90 +97 @@ migrated_from: null
… write-up for CVE-2026-15748 on 2026-08-17, seventeen days after the fix [-shipped,-]{+shipped ([Wordfence Intelligence, 2026-08-17](https://malware.news/t/600-000-wordpress-sites-affected-by-arbitrary-file-upload-vulnerability-in-forminator-forms-wordpress-plugin/124864)),+} and Switzerland's NCSC relayed [-the disclosure to its own constituency-]{+it+} the following day alongside three other WordPress plugin flaws ([NCSC-CH …

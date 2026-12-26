# review entries/2026-08-19/cve-2026-15748-forminator-forms-unauth-file-upload-rce.md against f55a481b5f06b4880e0759331a3fcb67f524048e for 2026-12-26T0355Z-intel: current state and every change whole; collapsed: sources 3/4, evidence 4/5, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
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
        … 3 sources record(s) unchanged since f55a481b5f06b4880e0759331a3fcb67f524048e, lines 32-43
   44    - url: "https://censys.com/blog/operator-mass-exploits-wordpress-file-upload-plugins-university-firewall/"
   45      publisher: "Censys"
   46      date: "2026-12-23"
   47      role: corroborating
   48  closed_sources: []
   49  evidence:
        … 4 evidence record(s) unchanged since f55a481b5f06b4880e0759331a3fcb67f524048e, lines 50-57
   58    - quote: "Twelve more host names stored an uploaded file without running it: ten through Ninja Forms File Uploads and two through Forminator."
   59      publisher: "Censys"
   60      source_url: "https://censys.com/blog/operator-mass-exploits-wordpress-file-upload-plugins-university-firewall/"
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
   77    - at: "2026-12-26T04:33:19Z"
   78      run_id: 2026-12-26T0355Z-intel
   79      type: update
   80      change:
   81        kind: exploited
   82        line: "Exploited in December: webshell files were stored, but not run, on two sites. Update to 1.56.2 and check upload folders for PHP files."
   83      summary: >
   84        An operator exploited CVE-2026-15748 in December: the exploit went to 23 Forminator sites; two
   85        stored a webshell file but did not execute it.
   86      fields: [actions, body, cves, evidence, headline, sources, sourcing_note, summary, tags, title]
   87  migrated_from: null
   88  ---
   89  
   90  Wordfence published the technical write-up for CVE-2026-15748 on 2026-08-17, seventeen days after the fix shipped, and Switzerland's NCSC relayed the disclosure to its own constituency the following day alongside three other WordPress plugin flaws ([NCSC-CH Cyber Security Hub, 2026-08-18](https://security-hub.ncsc.admin.ch/#/posts/12860)). The flaw affects the Forminator Forms plugin, which carries more than 600,000 active installs, and it is rated CVSS 9.8 with Wordfence acting as CVE Naming Authority: "The Forminator Forms plugin for WordPress is vulnerable to Arbitrary File Upload in all versions up to, and including, 1.56.1 via the handle_file_upload function" ([Wordfence Intelligence, 2026-08-17](https://malware.news/t/600-000-wordpress-sites-affected-by-arbitrary-file-upload-vulnerability-in-forminator-forms-wordpress-plugin/124864)).
   91  
   92  The mechanism is two defects meeting. The upload screen is a blocklist of dangerous extensions matched against MIME-type keys, and it compares those keys exactly — so a key expressed in pipe-alternative form is simply not found in the list and the file passes. Separately, the public submission handler trusts the upload field's type configuration as submitted, which means a forged value in a Select field on the same form can rewrite what the upload field is willing to accept. Wordfence's own description puts both halves together: the blocklist "performs exact-key matching that is bypassed by pipe-alternative MIME type keys, combined with a public submission handler that trusts attacker-controlled upload field configuration injected via a forged Select field value" ([Wordfence Intelligence, 2026-08-17](https://malware.news/t/600-000-wordpress-sites-affected-by-arbitrary-file-upload-vulnerability-in-forminator-forms-wordpress-plugin/124864)). The consequence is a PHP file written into the site and executed — full site compromise, with no authentication required.
   93  
   94  Two preconditions decide which of those 600,000 sites actually matter, and they are unusually easy to check. First, the form itself: "The vulnerability is only exploitable on sites that have a form containing both a File Upload field and a Select field" ([Wordfence Intelligence, 2026-08-17](https://malware.news/t/600-000-wordpress-sites-affected-by-arbitrary-file-upload-vulnerability-in-forminator-forms-wordpress-plugin/124864)) — an installation with no such form is not reachable by this path . Second, and cutting the other way, the built-in mitigation is not always present. By default uploads land in a directory whose `.htaccess` file blocks PHP execution, but Wordfence notes that "if an administrator has configured a Custom File Upload Storage root, that root can end up without the .htaccess protection because it is created only when it is first needed" during a frontend request where the helper that writes that file is not loaded ([Wordfence Intelligence, 2026-08-17](https://malware.news/t/600-000-wordpress-sites-affected-by-arbitrary-file-upload-vulnerability-in-forminator-forms-wordpress-plugin/124864)). A site that looks hardened by default configuration may not be, and the deciding factor is an administrator setting rather than the plugin version.
   95  
   96  Wordfence's published timeline records the submission from the researcher credited as daroo arriving through its bug-bounty programme on 2026-07-11, validation and full disclosure to the vendor on 2026-07-14, the vendor submitting a patch for review on 2026-07-20, release of the fully patched 1.56.2 on 2026-07-31, and the root-cause write-up on 2026-08-17 ([Wordfence Intelligence, 2026-08-17](https://malware.news/t/600-000-wordpress-sites-affected-by-arbitrary-file-upload-vulnerability-in-forminator-forms-wordpress-plugin/124864)). Neither Wordfence's post nor the Swiss advisory reported observed exploitation at disclosure, and NCSC-CH recorded the exploitation status of its bundle as unknown ([NCSC-CH Cyber Security Hub, 2026-08-18](https://security-hub.ncsc.admin.ch/#/posts/12860)).
   97  
   98  Detection concentrates on the file-system outcome, because the request that produces it is an ordinary form submission. In web and file-integrity telemetry, the durable signals are new or modified `.php` files appearing anywhere under the WordPress root — especially inside upload directories, which should never contain executable code — and subsequent direct HTTP requests to those paths, which is the step that turns an uploaded file into execution. In access logs, POST submissions to the plugin's public form-submission endpoint followed within seconds by a GET to a newly created path under the uploads tree is the sequence worth alerting on. **Triage:** legitimate form traffic uploads files to those same directories all day, so an upload event alone is meaningless — the discriminators are the file extension, whether the file is subsequently requested directly rather than only referenced by an administrator viewing the submission, and whether the storage directory carries its execution-blocking configuration. Hardening beyond the update is the same control the default configuration already relies on: ensure PHP execution is blocked in every directory that receives uploads, including any custom storage root.
   99  
  100  ## Update — 2026-12-26T04:33:19Z
  101  
  102  An operator exploited CVE-2026-15748 in December: the exploit went to 23 Forminator sites; two stored a webshell file but did not execute it ([Censys, 2026-12-23](https://censys.com/blog/operator-mass-exploits-wordpress-file-upload-plugins-university-firewall/)). Of the 23 sites, 12 ran version 1.56.2 or later ([Censys, 2026-12-23](https://censys.com/blog/operator-mass-exploits-wordpress-file-upload-plugins-university-firewall/)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain f55a481b5f06b4880e0759331a3fcb67f524048e: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -4,2 +4,2 @@ kind: vulnerability
title: [-"CVE-2026-15748 —-]{+"CVE-2026-15748,+} Forminator Forms [-(600,000+ WordPress sites): a-]{+(WordPress): unauthenticated file upload to code execution through+} forged[-Select-field value overrides the-] upload [-allow-list, and the root cause went public seventeen days after the patch-]{+field settings+} (CVSS 9.8)"
headline: [-"The blocklist matches MIME keys exactly, so a pipe-alternative key walks a-]{+"Forminator upload flaw now exploited: update to 1.56.2 and check upload folders for+} PHP [-file past it"-]{+files"+}
@@ -7,9 +7,2 @@ summary: >
  [-Wordfence published the root cause of CVE-2026-15748 on 2026-08-17,-]{+Censys saw+} an [-unauthenticated arbitrary-file-upload-]
[-  flaw-]{+operator exploit CVE-2026-15748+} in[-the-] Forminator [-Forms plugin for WordPress affecting all versions up to and including 1.56.1 —-]
[-  600,000+ active installs, CVSS 9.8, Wordfence acting as CVE Naming Authority. The plugin's-]
[-  handle_file_upload function screens uploads against a dangerous-extension blocklist that matches MIME-type-]
[-  keys exactly, so a pipe-alternative key is-]{+Forms; two sites stored its webshell files+}
{+  but did+} not [-matched, and a forged Select-field value lets an-]
[-  unauthenticated submitter override the upload field's own type configuration — together yielding a PHP file-]
[-  on disk and remote code execution. Exploitable only on forms carrying both a File Upload field-]{+execute them. Update 1.56.1+} and [-a Select-]
[-  field. Patched in-]{+earlier to+} 1.56.2[-on 2026-07-31; neither Wordfence nor the Swiss advisory reports any observed exploitation,-] and [-the advisory records the exploitation status for its whole bundle as unknown. Switzerland's NCSC put the disclosure-]
[-  in front of its constituency on 2026-08-18.-]{+check upload folders.+}
@@ -16,0 +10 @@ discovered_at: "2026-08-19T05:25:00Z"
{+updated_at: "2026-12-26T04:33:19Z"+}
@@ -21 +15 @@ immediate_action: null
tags: [vulnerabilities, rce, pre-auth, {+actively-exploited,+} patch-available]
@@ -34 +28 @@ cves:
    status: [-[patch-available]-]{+[exploited, patch-available]+}
@@ -49,0 +44,4 @@ sources:
  {+- url: "https://censys.com/blog/operator-mass-exploits-wordpress-file-upload-plugins-university-firewall/"+}
{+    publisher: "Censys"+}
{+    date: "2026-12-23"+}
{+    role: corroborating+}
@@ -59,0 +58,3 @@ evidence:
  {+- quote: "Twelve more host names stored an uploaded file without running it: ten through Ninja Forms File Uploads and two through Forminator."+}
{+    publisher: "Censys"+}
{+    source_url: "https://censys.com/blog/operator-mass-exploits-wordpress-file-upload-plugins-university-firewall/"+}
@@ -62,14 +63 @@ sourcing_note: >
  Wordfence is the [-discovering researcher's programme operator and the CVE Naming Authority for this record,-]
[-  so it is the single-]{+sole+} assessor [-behind-]{+of+} the mechanism[-— wordfence.com itself refused every transport available-]
[-  this run (WebFetch returned an empty body, the direct bridge an anti-bot challenge shell, and the reader-]
[-  proxy is credit-exhausted), so its text is quoted from a syndication feed that reproduces the post verbatim,-]
[-  cross-checked against the CVE description Wordfence supplied as CNA and against The Hacker News quoting-]
[-  Wordfence directly. Switzerland's NCSC is cited as the primary because it is a national authority-]
[-  publishing to this constituency,-] and [-it is the reason the item is in window; its own advisory records the-]
[-  exploitation status for the bundle as unknown. Credibility is 2 rather than 1 because the several-]{+other+} publishers[-here-] relay [-one assessor rather than corroborate it independently. The literal payload pattern-]
[-  Wordfence publishes is deliberately omitted. One inconsistency inside that source is recorded rather than-]
[-  silently resolved: its opening paragraph dates the bug-bounty submission to 14 July while its own-]
[-  structured disclosure timeline dates it to 11 July, with 14 July given as validation and vendor-]
[-  disclosure. This entry follows the structured timeline, which is the more specific of the two and is-]
[-  internally consistent with-]{+it; Censys alone reports+} the [-remaining dates.-]{+exploitation.+}
@@ -77 +64,0 @@ confidence: high
[-update_of: null-]
@@ -87 +74 @@ actions:
  - [-"Inventory WordPress sites running-]{+"Update every+} Forminator [-Forms, update any-]{+Forms site+} at or below 1.56.1 to 1.56.2 or later, and[-for sites that were exposed since 2026-07-31-] check [-whether-]{+upload folders, including+} any [-form combines a File Upload field with a Select field — that pairing is the precondition and tells you which sites were actually reachable."-]{+custom storage root, for PHP files nobody added."+}
@@ -88,0 +76,11 @@ actions:
{+updates:+}
{+  - at: "2026-12-26T04:33:19Z"+}
{+    run_id: 2026-12-26T0355Z-intel+}
{+    type: update+}
{+    change:+}
{+      kind: exploited+}
{+      line: "Exploited in December: webshell files were stored, but not run, on two sites. Update to 1.56.2 and check upload folders for PHP files."+}
{+    summary: >+}
{+      An operator exploited CVE-2026-15748 in December: the exploit went to 23 Forminator sites; two+}
{+      stored a webshell file but did not execute it.+}
{+    fields: [actions, body, cves, evidence, headline, sources, sourcing_note, summary, tags, title]+}
@@ -94 +92 @@ Wordfence published the technical write-up for CVE-2026-15748 on 2026-08-17, sev
… and executed — full site compromise, with no authentication required.[-The concrete payload pattern Wordfence publishes is omitted here.-]
@@ -96 +94 @@ The mechanism is two defects meeting. The upload screen is a blocklist of danger
… installation with no such form is not reachable by this [-path, which turns a plugin-version sweep into a much smaller, form-level triage.-]{+path .+} Second, and cutting the other way, the built-in mitigation is …
@@ -98 +96 @@ Two preconditions decide which of those 600,000 sites actually matter, and they
[-The timeline is what puts this in scope now rather than in July.-]Wordfence's published timeline records the submission from the researcher credited … ([Wordfence Intelligence, 2026-08-17](https://malware.news/t/600-000-wordpress-sites-affected-by-arbitrary-file-upload-vulnerability-in-forminator-forms-wordpress-plugin/124864)). Neither Wordfence's post nor the Swiss advisory [-reports-]{+reported+} observed exploitation [-— Wordfence makes no statement either way about attempts in the wild,-]{+at disclosure,+} and NCSC-CH [-records-]{+recorded+} the exploitation status [-for-]{+of+} its[-whole four-CVE-] bundle as unknown ([NCSC-CH Cyber Security Hub, 2026-08-18](https://security-hub.ncsc.admin.ch/#/posts/12860)).[-That absence is not reassurance here: the mechanism is now public in enough detail to rebuild, the affected estate is large, publicly enumerable and largely unmanaged, and WordPress plugin flaws of this class are routinely mass-scanned within days of a write-up. This pipeline has already covered Swiss websites compromised through a WordPress chain and repurposed to serve paste-and-run lures, so the downstream consequence for this constituency is not theoretical.-]
@@ -100,0 +99,4 @@ Detection concentrates on the file-system outcome, because the request that prod

{+## Update — 2026-12-26T04:33:19Z+}

{+An operator exploited CVE-2026-15748 in December: the exploit went to 23 Forminator sites; two stored a webshell file but did not execute it ([Censys, 2026-12-23](https://censys.com/blog/operator-mass-exploits-wordpress-file-upload-plugins-university-firewall/)). Of the 23 sites, 12 ran version 1.56.2 or later ([Censys, 2026-12-23](https://censys.com/blog/operator-mass-exploits-wordpress-file-upload-plugins-university-firewall/)).+}

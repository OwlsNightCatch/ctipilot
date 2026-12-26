# review entries/2026-08-28/elementor-pro-unauth-file-upload-rce-validator-desync.md against f55a481b5f06b4880e0759331a3fcb67f524048e for 2026-12-26T0355Z-intel: current state and every change whole; collapsed: sources 2/5, evidence 2/3, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-32475, Elementor Pro (WordPress): unauthenticated file upload to code execution through the Forms File Upload field (CVSS 9.0)"
    5  headline: "Elementor Pro upload flaw exploited since August: upgrade to 4.2.2 and check the upload folder for PHP"
    6  summary: >
    7    Attackers have exploited CVE-2026-32475, unauthenticated PHP upload through Elementor Pro's form file field,
    8    since 19 August. Upgrade to 4.2.2 and check wp-content/uploads/elementor/forms/ for PHP files.
    9  discovered_at: "2026-08-28T05:45:00Z"
   10  updated_at: "2026-12-26T04:32:26Z"
   11  event_date: "2026-08-19"
   12  run_id: 2026-08-28T0409Z-intel
   13  priority: high
   14  immediate_action: null
   15  tags: [vulnerabilities, rce, pre-auth, actively-exploited, patch-available]
   16  regions: [global]
   17  sectors: [public-sector, technology]
   18  entities: []
   19  techniques: [T1190, T1505.003]
   20  affected_products: ["Elementor Pro (WordPress plugin)"]
   21  cves:
   22    - id: CVE-2026-32475
   23      cvss: "9.0"
   24      epss: null
   25      type: rce
   26      vector: zero-click
   27      auth: pre-auth
   28      status: [exploited, patch-available]
   29      affected: "Elementor Pro ≤4.2.1"
   30      fixed: "4.2.2"
   31  sources:
        … 2 sources record(s) unchanged since f55a481b5f06b4880e0759331a3fcb67f524048e, lines 32-39
   40    - url: "https://www.bleepingcomputer.com/news/security/critical-elementor-pro-flaw-exploited-to-take-over-wordpress-sites/"
   41      publisher: "BleepingComputer"
   42      date: "2026-09-03"
   43      role: corroborating
   44    - url: "https://www.securityweek.com/elementor-pro-wordpress-plugin-vulnerability-exploited-to-hack-sites/"
   45      publisher: "SecurityWeek"
   46      date: "2026-09-05"
   47      role: corroborating
   48    - url: "https://censys.com/blog/operator-mass-exploits-wordpress-file-upload-plugins-university-firewall/"
   49      publisher: "Censys"
   50      date: "2026-12-23"
   51      role: corroborating
   52  closed_sources: []
   53  evidence:
        … 2 evidence record(s) unchanged since f55a481b5f06b4880e0759331a3fcb67f524048e, lines 54-57
   58    - quote: "activity exploiting CVE-2026-32475 started on August 19, the same day Elementor released version 4.2.2 that addressed the vulnerability."
   59      publisher: "BleepingComputer"
   60      source_url: "https://www.bleepingcomputer.com/news/security/critical-elementor-pro-flaw-exploited-to-take-over-wordpress-sites/"
   61  verification: multi-source
   62  sourcing_note: >
   63    Patchstack disclosed the flaw; BleepingComputer and SecurityWeek relay Wordfence on exploitation, and Censys observed one operator. SecurityWeek prints CVSS 9.8; 9.0 is Patchstack's score as assigning authority.
   64  confidence: high
   65  references: []
   66  deep_dive: false
   67  deep_dive_category: null
   68  org_triage: null
   69  classification:
   70    reliability: B
   71    credibility: 1
   72  watchlist_hit: false
   73  actions:
   74    - "Upgrade Elementor Pro to 4.2.2 or later on every WordPress site now, and audit wp-content/uploads/elementor/forms/ for any .php file as a compromise check regardless of current patch level — any published page with a Form widget carrying a File Upload field (Required toggle off by default) has been exposed since before this disclosure."
   75  updates:
   76    - at: "2026-12-26T04:32:26Z"
   77      run_id: 2026-12-26T0355Z-intel
   78      type: update
   79      change:
   80        kind: exploited
   81        line: Exploited since 19 August. Upgrade to 4.2.2 and check the Elementor forms upload folder for PHP files.
   82      summary: >
   83        Attackers have exploited CVE-2026-32475 since 19 August, the day 4.2.2 shipped, according to
   84        Wordfence. One operator sent the exploit to 90 sites in December and 13 forms accepted it.
   85      fields: [cves, evidence, headline, sources, sourcing_note, summary, tags, title, body]
   86  migrated_from: null
   87  ---
   88  
   89  CVE-2026-32475 (CVSS 9.0) affects Elementor Pro ≤4.2.1, fixed in 4.2.2 (patched 19 August, patch reviewed and confirmed effective by Patchstack). The Forms module's File Upload field (`modules/forms/fields/upload.php`) validates an upload's extension in one loop (`validation()`) and moves accepted files to a public directory in a separate loop (`process_field()`) — and the two loops disagree about what an empty file entry (`UPLOAD_ERR_NO_FILE`) means. `validation()` does `if (!required && UPLOAD_ERR_NO_FILE) return;` — an empty first entry makes it abandon checking the entire field, including every later entry. `process_field()` instead does `if (UPLOAD_ERR_NO_FILE) continue;` — it skips only the empty entry and still moves everything after it: "an empty first entry makes validation() return before it ever type-checks the .php entry that follows it. process_field(), meanwhile, only continues past that empty entry and moves the .php one anyway. The validator reports a clean submission because it stopped reading; the mover proceeds because it did not" ([Patchstack, 2026-08-19](https://patchstack.com/articles/critical-unauthenticated-file-upload-to-rce-in-elementor-pro-plugin/)).
   90  
   91  Submitting two file parts for one File Upload field — an empty first part, then a `.php` payload as the second — makes the validator report a clean submission (it stopped reading before reaching the `.php` entry) while the mover still processes and moves that `.php` file. The blocklist check (`is_file_type_valid()`, which does correctly reject php/phtml/asp/etc.) never runs against the payload at all: "the .php file lands in wp-content/uploads/elementor/forms/, a public, web-accessible directory, letting a fully unauthenticated visitor place executable PHP on the server and, by requesting the file directly, achieve remote code execution" ([Patchstack, 2026-08-19](https://patchstack.com/articles/critical-unauthenticated-file-upload-to-rce-in-elementor-pro-plugin/)).
   92  
   93  The only prerequisite is any published Elementor page containing a Form widget with a File Upload field (Required toggle off by default) — an everyday configuration such as a job-application, support-ticket, or "attach a document" form. Every value the exploit needs (`post_id`, `form_id`, the field's `form_fields[ID]` name) is visible in the page's public HTML, and the request goes through the `elementor_pro_forms_send_form` AJAX action with no cookie or nonce required. Recovering the stored filename — always `uniqid().extension`, discarding the submitted name — is cheap: the 8 hex "seconds" digits come straight from the server's own `Date:` response header, leaving only 5 hex microsecond digits to brute-force, or, on forms with an autoresponder email action enabled (common on the same job-application/support-ticket forms), Elementor's own default notification template discloses the exact upload URL to the attacker-controlled email address with zero brute-forcing. The fix in 4.2.2 synchronizes the two loops' empty-entry handling and additionally re-checks the extension inside `process_field()` itself, immediately before the move, so the blocklist now guards the sink directly.
   94  
   95  **Triage:** any `.php` (or other server-executable) file under `wp-content/uploads/elementor/forms/` is a compromise indicator regardless of current patch level. On the request side, form submissions to `elementor_pro_forms_send_form` carrying multiple file parts for a single File Upload field — one empty, one non-empty — are the delivery shape; a legitimate single-file upload never needs a leading empty part, so its presence has no benign explanation.
   96  
   97  ## Update — 2026-12-26T04:32:26Z
   98  
   99  Attackers have exploited CVE-2026-32475 since 19 August, the day 4.2.2 shipped, according to Wordfence ([BleepingComputer, 2026-09-03](https://www.bleepingcomputer.com/news/security/critical-elementor-pro-flaw-exploited-to-take-over-wordpress-sites/)). Any PHP file in `/wp-content/uploads/elementor/forms/` is a strong sign of compromise; if one is there, look for backdoors ([SecurityWeek, 2026-09-05](https://www.securityweek.com/elementor-pro-wordpress-plugin-vulnerability-exploited-to-hack-sites/)). One operator sent the exploit to 90 sites in December and 13 forms accepted it ([Censys, 2026-12-23](https://censys.com/blog/operator-mass-exploits-wordpress-file-upload-plugins-university-firewall/)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain f55a481b5f06b4880e0759331a3fcb67f524048e: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -4,2 +4,2 @@ kind: vulnerability
title: [-"Elementor-]{+"CVE-2026-32475, Elementor+} Pro (WordPress): unauthenticated[-arbitrary-] file upload to [-RCE via a validator/mover desynchronization in-]{+code execution through+} the Forms File Upload field [-(CVE-2026-32475, CVSS-]{+(CVSS+} 9.0)"
headline: [-"Two loops in the same file disagree about what an empty-]{+"Elementor Pro+} upload [-field means,-]{+flaw exploited since August: upgrade to 4.2.2+} and {+check+} the [-disagreement is remote code execution"-]{+upload folder for PHP"+}
@@ -7,5 +7,2 @@ summary: >
  [-CVE-2026-32475 (CVSS 9.0) affects Elementor Pro ≤4.2.1, fixed in 4.2.2. A validator/mover-]
[-  desynchronization in the Forms module's File Upload field lets an-]{+Attackers have exploited CVE-2026-32475,+} unauthenticated [-visitor-]{+PHP+} upload [-a .php payload to any published page carrying a Form widget with a File Upload field — an-]
[-  everyday configuration such as a job-application or support-ticket-]{+through Elementor Pro's+} form [-— with no session or-]
[-  nonce required,-]{+file field,+}
{+  since 19 August. Upgrade to 4.2.2+} and [-the stored filename is recoverable from the server's own Date header.-]{+check wp-content/uploads/elementor/forms/ for PHP files.+}
@@ -13 +10 @@ discovered_at: "2026-08-28T05:45:00Z"
updated_at: [-null-]{+"2026-12-26T04:32:26Z"+}
@@ -18 +15 @@ immediate_action: null
tags: [vulnerabilities, rce, pre-auth, {+actively-exploited,+} patch-available]
@@ -31 +28 @@ cves:
    status: [-[patch-available]-]{+[exploited, patch-available]+}
@@ -42,0 +40,12 @@ sources:
  {+- url: "https://www.bleepingcomputer.com/news/security/critical-elementor-pro-flaw-exploited-to-take-over-wordpress-sites/"+}
{+    publisher: "BleepingComputer"+}
{+    date: "2026-09-03"+}
{+    role: corroborating+}
{+  - url: "https://www.securityweek.com/elementor-pro-wordpress-plugin-vulnerability-exploited-to-hack-sites/"+}
{+    publisher: "SecurityWeek"+}
{+    date: "2026-09-05"+}
{+    role: corroborating+}
{+  - url: "https://censys.com/blog/operator-mass-exploits-wordpress-file-upload-plugins-university-firewall/"+}
{+    publisher: "Censys"+}
{+    date: "2026-12-23"+}
{+    role: corroborating+}
@@ -48,0 +58,3 @@ evidence:
  {+- quote: "activity exploiting CVE-2026-32475 started on August 19, the same day Elementor released version 4.2.2 that addressed the vulnerability."+}
{+    publisher: "BleepingComputer"+}
{+    source_url: "https://www.bleepingcomputer.com/news/security/critical-elementor-pro-flaw-exploited-to-take-over-wordpress-sites/"+}
@@ -51,5 +63 @@ sourcing_note: >
  Patchstack [-is-]{+disclosed+} the [-discloser's own disclosure venue (Tin Pham/TF1T reported to Patchstack), read-]{+flaw; BleepingComputer+} and [-reviewed by Patchstack as the reproducing party who confirmed the patch effective; The Hacker-]
[-  News corroborates independently. Wordfence's own blog post naming the flaw was unreachable-]{+SecurityWeek relay Wordfence+} on [-every transport this run (persistent anti-bot response, jina reader credit-exhausted); this-]
[-  entry-]{+exploitation, and Censys observed one operator. SecurityWeek prints CVSS 9.8; 9.0+} is[-composed entirely from-] Patchstack's [-own technical account, not attributed to Wordfence.-]{+score as assigning authority.+}
@@ -67 +75,11 @@ actions:
updates:
  [-[]-]{+- at: "2026-12-26T04:32:26Z"+}
{+    run_id: 2026-12-26T0355Z-intel+}
{+    type: update+}
{+    change:+}
{+      kind: exploited+}
{+      line: Exploited since 19 August. Upgrade to 4.2.2 and check the Elementor forms upload folder for PHP files.+}
{+    summary: >+}
{+      Attackers have exploited CVE-2026-32475 since 19 August, the day 4.2.2 shipped, according to+}
{+      Wordfence. One operator sent the exploit to 90 sites in December and 13 forms accepted it.+}
{+    fields: [cves, evidence, headline, sources, sourcing_note, summary, tags, title, body]+}
@@ -77,0 +96,4 @@ The only prerequisite is any published Elementor page containing a Form widget w

{+## Update — 2026-12-26T04:32:26Z+}

{+Attackers have exploited CVE-2026-32475 since 19 August, the day 4.2.2 shipped, according … (53 words, whole in the current state above) … to 90 sites in December and 13 forms accepted it ([Censys, 2026-12-23](https://censys.com/blog/operator-mass-exploits-wordpress-file-upload-plugins-university-firewall/)).+}

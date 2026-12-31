# review entries/2026-08-28/elementor-pro-unauth-file-upload-rce-validator-desync.md against 2fa6ea32897234577429083bac346b7f1c0f298b for 2026-12-27T1406Z-audit: current state and every change whole; collapsed: sources 5/5, evidence 3/3, updates 1/2, sections 0/1 (Read the file at those lines for any of them)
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
        … 5 sources record(s) unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, lines 32-51
   52  closed_sources: []
   53  evidence:
        … 3 evidence record(s) unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, lines 54-60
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
   76  … 2026-12-26T04:32:26Z update: Attackers have exploited CVE-2026-32475 since 19 August, the day 4.2.2 shipped, according to Wordfence. One operator sent the exploit to 90 sites in December and 13 forms accepted it.
   86    - at: "2026-12-27T15:02:57Z"
   87      run_id: 2026-12-27T1406Z-audit
   88      type: improvement
   89      internal: true
   90      summary: >
   91        Cites Patchstack for the prerequisite and the fix, and says that current versions carry the second
   92        extension check.
   93      fields: [body]
   94  migrated_from: null
   95  ---
   96  
   97  CVE-2026-32475 (CVSS 9.0) affects Elementor Pro ≤4.2.1, fixed in 4.2.2 (patched 19 August, patch reviewed and confirmed effective by Patchstack). The Forms module's File Upload field (`modules/forms/fields/upload.php`) validates an upload's extension in one loop (`validation()`) and moves accepted files to a public directory in a separate loop (`process_field()`) — and the two loops disagree about what an empty file entry (`UPLOAD_ERR_NO_FILE`) means. `validation()` does `if (!required && UPLOAD_ERR_NO_FILE) return;` — an empty first entry makes it abandon checking the entire field, including every later entry. `process_field()` instead does `if (UPLOAD_ERR_NO_FILE) continue;` — it skips only the empty entry and still moves everything after it: "an empty first entry makes validation() return before it ever type-checks the .php entry that follows it. process_field(), meanwhile, only continues past that empty entry and moves the .php one anyway. The validator reports a clean submission because it stopped reading; the mover proceeds because it did not" ([Patchstack, 2026-08-19](https://patchstack.com/articles/critical-unauthenticated-file-upload-to-rce-in-elementor-pro-plugin/)).
   98  
   99  Submitting two file parts for one File Upload field — an empty first part, then a `.php` payload as the second — makes the validator report a clean submission (it stopped reading before reaching the `.php` entry) while the mover still processes and moves that `.php` file. The blocklist check (`is_file_type_valid()`, which does correctly reject php/phtml/asp/etc.) never runs against the payload at all: "the .php file lands in wp-content/uploads/elementor/forms/, a public, web-accessible directory, letting a fully unauthenticated visitor place executable PHP on the server and, by requesting the file directly, achieve remote code execution" ([Patchstack, 2026-08-19](https://patchstack.com/articles/critical-unauthenticated-file-upload-to-rce-in-elementor-pro-plugin/)).
  100  
  101  The only prerequisite is any published Elementor page containing a Form widget with a File Upload field (Required toggle off by default) — an everyday configuration such as a job-application, support-ticket, or "attach a document" form. Every value the exploit needs (`post_id`, `form_id`, the field's `form_fields[ID]` name) is visible in the page's public HTML, and the request goes through the `elementor_pro_forms_send_form` AJAX action with no cookie or nonce required. Recovering the stored filename — always `uniqid().extension`, discarding the submitted name — is cheap: the 8 hex "seconds" digits come straight from the server's own `Date:` response header, leaving only 5 hex microsecond digits to brute-force, or, on forms with an autoresponder email action enabled (common on the same job-application/support-ticket forms), Elementor's own default notification template discloses the exact upload URL to the attacker-controlled email address with zero brute-forcing. The fix in 4.2.2 synchronizes the two loops' empty-entry handling, and current versions also re-check the extension inside `process_field()` itself, immediately before the move, so the blocklist now guards the sink directly ([Patchstack, 2026-08-27](https://patchstack.com/articles/critical-unauthenticated-file-upload-to-rce-in-elementor-pro-plugin/)).
  102  
  103  **Triage:** any `.php` (or other server-executable) file under `wp-content/uploads/elementor/forms/` is a compromise indicator regardless of current patch level. On the request side, form submissions to `elementor_pro_forms_send_form` carrying multiple file parts for a single File Upload field — one empty, one non-empty — are the delivery shape; a legitimate single-file upload never needs a leading empty part, so its presence has no benign explanation.
  104  
  105  ## Update — 2026-12-26T04:32:26Z
  106  
  107  Attackers have exploited CVE-2026-32475 since 19 August, the day 4.2.2 shipped, according to Wordfence ([BleepingComputer, 2026-09-03](https://www.bleepingcomputer.com/news/security/critical-elementor-pro-flaw-exploited-to-take-over-wordpress-sites/)). Where the upload folder holds a PHP file, look for backdoors as well ([SecurityWeek, 2026-09-05](https://www.securityweek.com/elementor-pro-wordpress-plugin-vulnerability-exploited-to-hack-sites/)). One operator sent the exploit to 90 sites in December and 13 forms accepted it ([Censys, 2026-12-23](https://censys.com/blog/operator-mass-exploits-wordpress-file-upload-plugins-university-firewall/)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 2fa6ea32897234577429083bac346b7f1c0f298b: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -85,0 +86,8 @@ updates:
  {+- at: "2026-12-27T15:02:57Z"+}
{+    run_id: 2026-12-27T1406Z-audit+}
{+    type: improvement+}
{+    internal: true+}
{+    summary: >+}
{+      Cites Patchstack for the prerequisite and the fix, and says that current versions carry the second+}
{+      extension check.+}
{+    fields: [body]+}
@@ -93 +101 @@ Submitting two file parts for one File Upload field — an empty first part, the
… brute-forcing. The fix in 4.2.2 synchronizes the two loops' empty-entry [-handling-]{+handling,+} and [-additionally re-checks-]{+current versions also re-check+} the extension inside `process_field()` itself, immediately before the move, so the blocklist now guards the sink [-directly.-]{+directly ([Patchstack, 2026-08-27](https://patchstack.com/articles/critical-unauthenticated-file-upload-to-rce-in-elementor-pro-plugin/)).+}

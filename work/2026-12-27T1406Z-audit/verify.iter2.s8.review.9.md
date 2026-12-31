# review entries/2026-12-26/one-operator-mass-exploits-wordpress-file-upload-plugins.md against f218f53cb69b0c1cddd97e6c03f48dd232f86e91 for 2026-12-27T1406Z-audit: current state and every change whole; collapsed: sources 11/11, evidence 1/1, updates 0/1, sections 0/0 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: threat
    4  title: "Scripted mass exploitation of WordPress plugins: webshells that survive plugin cleanup (Censys)"
    5  headline: "Scripted attacks on WordPress plugins, one unpatched: check /wp-content/ for webshells"
    6  summary: >
    7    An operator scripted unauthenticated attacks against WordPress plugins and planted webshells on a few sites,
    8    Censys reports. Patch, remove LocateAndFilter, which has no fix, and check /wp-content/.
    9  discovered_at: "2026-12-26T04:30:00Z"
   10  updated_at: null
   11  event_date: "2026-12-23"
   12  run_id: 2026-12-26T0355Z-intel
   13  priority: notable
   14  immediate_action: null
   15  tags: [vulnerabilities, rce, pre-auth, actively-exploited, patch-available]
   16  regions: [global]
   17  sectors: [public-sector, healthcare]
   18  entities: ["product:wordpress", "product:ninja-forms-file-uploads", "product:elementor-pro-wordpress-plugin", "product:forminator"]
   19  techniques: [T1595.002, T1190, T1505.003, T1105, T1027]
   20  affected_products: ["Ninja Forms File Uploads", "Drag and Drop Multiple File Upload for Contact Form 7", "Podlove Podcast Publisher", "LocateAndFilter"]
   21  cves:
   22    - id: CVE-2026-0740
   23      cvss: "9.8"
   24      epss: null
   25      type: rce
   26      vector: zero-click
   27      auth: pre-auth
   28      status: [exploited, patch-available]
   29      affected: "Ninja Forms File Uploads before 3.3.27"
   30      fixed: "3.3.27"
   31    - id: CVE-2026-5718
   32      cvss: "8.1"
   33      epss: null
   34      type: rce
   35      vector: zero-click
   36      auth: pre-auth
   37      status: [exploited, patch-available]
   38      affected: "Drag and Drop Multiple File Upload for Contact Form 7 up to and including 1.3.9.7, with custom blacklist types configured"
   39      fixed: "1.3.9.8"
   40    - id: CVE-2026-13001
   41      cvss: "9.8"
   42      epss: null
   43      type: rce
   44      vector: zero-click
   45      auth: pre-auth
   46      status: [exploited, patch-available]
   47      affected: "Podlove Podcast Publisher up to and including 4.5.1"
   48      fixed: "4.5.2"
   49    - id: CVE-2026-116625
   50      cvss: "9.8"
   51      epss: null
   52      type: rce
   53      vector: zero-click
   54      auth: pre-auth
   55      status: [exploited, no-patch]
   56      affected: "LocateAndFilter up to and including 1.7.1"
   57      fixed: "no official patch"
   58  sources:
        … 11 sources record(s) unchanged since f218f53cb69b0c1cddd97e6c03f48dd232f86e91, lines 59-102
  103  closed_sources: []
  104  evidence:
        … 1 evidence record(s) unchanged since f218f53cb69b0c1cddd97e6c03f48dd232f86e91, lines 105-107
  108  verification: single-source
  109  sourcing_note: >
  110    Censys alone reports the campaign. The match between its CVE-less Locate and Filter flaw and CVE-2026-116625 is our assessment.
  111  confidence: high
  112  references: ["2026-08-28/elementor-pro-unauth-file-upload-rce-validator-desync", "2026-08-19/cve-2026-15748-forminator-forms-unauth-file-upload-rce"]
  113  deep_dive: false
  114  deep_dive_category: null
  115  org_triage: null
  116  classification:
  117    reliability: B
  118    credibility: 2
  119  watchlist_hit: false
  120  actions:
  121    - "Upgrade Ninja Forms File Uploads to 3.3.37 or later, the Contact Form 7 uploader to 1.4.2 or later and Podlove to 4.5.11 or later; remove LocateAndFilter, which has no patch."
  122  updates:
  123    - at: "2026-12-31T07:44:21Z"
  124      run_id: 2026-12-27T1406Z-audit
  125      type: improvement
  126      internal: true
  127      summary: >
  128        The first detection line names the folders where the operator's files were found, because plugins
  129        and themes keep PHP files of their own elsewhere under /wp-content/.
  130      fields: [body]
  131  migrated_from: null
  132  ---
  133  
  134  Censys analysed an operator's exposed working directory covering 12 to 23 December: scripts sent unauthenticated requests to WordPress file-upload endpoints to plant one Alfa Team webshell. It answered on six sites of five organisations, and twelve more host names stored an uploaded file without running it ([Censys, 2026-12-23](https://censys.com/blog/operator-mass-exploits-wordpress-file-upload-plugins-university-firewall/)). The plugins targeted include Ninja Forms File Uploads (CVE-2026-0740), the Contact Form 7 uploader (CVE-2026-5718), Podlove (CVE-2026-13001), plus Elementor Pro and Forminator. Censys lists no CVE for the Locate and Filter flaw ([Censys, 2026-12-23](https://censys.com/blog/operator-mass-exploits-wordpress-file-upload-plugins-university-firewall/)). LocateAndFilter's CVE-2026-116625, code execution in two unauthenticated requests, appears to be that flaw ([ENISA EUVD, 2026-12-10](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-152448)).
  135  
  136  **Exposure:** Ninja Forms File Uploads before 3.3.27 ([SecurityWeek, 2026-04-08](https://www.securityweek.com/hackers-targeting-critical-ninja-forms-bug-that-exposes-wordpress-sites-to-takeover/)). Later unauthenticated upload and file-deletion flaws are fixed in 3.3.35 ([Patchstack, 2026-10-01](https://patchstack.com/database/wordpress/plugin/ninja-forms-uploads/vulnerability/wordpress-ninja-forms-file-uploads-plugin-3-3-34-unauthenticated-arbitrary-file-upload-vulnerability)) and 3.3.37 ([Patchstack, 2026-11-11](https://patchstack.com/database/wordpress/plugin/ninja-forms-uploads/vulnerability/wordpress-ninja-forms-file-uploads-plugin-3-3-36-unauthenticated-arbitrary-file-deletion-vulnerability)). The Contact Form 7 uploader up to 1.3.9.7 with custom blacklist types configured ([ENISA EUVD, 2026-04-17](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-23459)), fixed in 1.3.9.8, with 1.3.9.9 closing another unauthenticated code execution and 1.4.2 hardening upload checks ([WordPress.org, 2026-11-22](https://wordpress.org/plugins/drag-and-drop-multiple-file-upload-contact-form-7/)). Podlove up to 4.5.1 ([ENISA EUVD, 2026-07-14](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-44402)), fixed in 4.5.2, with later releases up to 4.5.11 fixing further security flaws ([WordPress.org, 2026-12-25](https://wordpress.org/plugins/podlove-podcasting-plugin-for-wordpress/)). LocateAndFilter up to 1.7.1 with no patch ([Patchstack, 2026-12-09](https://patchstack.com/database/wordpress/plugin/locateandfilter/vulnerability/wordpress-locateandfilter-plugin-1-7-1-unauthenticated-remote-code-execution-vulnerability)), closed on WordPress.org since 4 December ([WordPress.org, 2026-12-04](https://wordpress.org/plugins/locateandfilter/)).
  137  
  138  **Detection:** for this operator, search from 12 December ([Censys, 2026-12-23](https://censys.com/blog/operator-mass-exploits-wordpress-file-upload-plugins-university-firewall/)):
  139  
  140  - PHP files (`.php`, `.phar`, or `.PHTML`, `.php7` or `.php.` where a site rejects `.php`) in the upload folders, directly in `/wp-content/` or under `/wp-content/cache/`, including `/wp-content/cache/podlove/`.
  141  - Webshell copies kept outside folders that a plugin cleans, and re-uploads after hourly cleanup.
  142  - `.htaccess` files in upload folders that turn PHP execution back on.
  143  - Web logs for unauthenticated requests to plugin endpoints followed by requests for the stored file.
  144  - `id`, `uname`, `wget` or `curl` started by the PHP or web-server process (Locate and Filter).
  145  
  146  **Defender takeaway:** patching does not remove a planted webshell, so check every site that ran an affected version.

## This fire's changes, word by word (git diff -U0 --word-diff=plain f218f53cb69b0c1cddd97e6c03f48dd232f86e91: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -122 +122,9 @@ actions:
updates:
  [-[]-]{+- at: "2026-12-31T07:44:21Z"+}
{+    run_id: 2026-12-27T1406Z-audit+}
{+    type: improvement+}
{+    internal: true+}
{+    summary: >+}
{+      The first detection line names the folders where the operator's files were found, because plugins+}
{+      and themes keep PHP files of their own elsewhere under /wp-content/.+}
{+    fields: [body]+}
@@ -132 +140 @@ Censys analysed an operator's exposed working directory covering 12 to 23 Decemb
… or `.PHTML`, `.php7` or `.php.` where a site rejects `.php`) [-anywhere-]{+in the upload folders, directly in `/wp-content/` or+} under [-`/wp-content/`,-]{+`/wp-content/cache/`,+} including `/wp-content/cache/podlove/`.

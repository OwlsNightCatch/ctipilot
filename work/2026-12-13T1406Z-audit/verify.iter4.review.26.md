# review entries/2026-11-18/typo3-core-security-releases-2026-11-17-installer-chain.md against bdc1ea148a9830f045f877004ffe840eeeb6ab50 for 2026-12-13T1406Z-audit: current state and every change whole; collapsed: sources 11/12, evidence 3/4, updates 0/1, sections 0/0 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "TYPO3 core security releases of 2026-11-17 (ten advisories): a low-privileged backend user can write a file into the web root and re-enable the unauthenticated installer, which creates an administrator and leads to code execution (SA-027 Critical), and TYPO3 states that a Form Framework flaw (SA-029) is actively exploited; fixed in 14.3.12, 13.4.40, 12.4.52 ELTS, 11.5.57 ELTS and 10.4.63 ELTS"
    5  headline: "TYPO3: backend user to installer to admin and RCE (SA-027 Critical); Form Framework flaw SA-029 exploited; update now"
    6  summary: >
    7    TYPO3 published ten core advisories on 2026-11-17 for 10.0.0 to 14.3.11, fixed in 14.3.12 LTS, 13.4.40 LTS, 12.4.52 ELTS, 11.5.57 ELTS and 10.4.63 ELTS. The one rated Critical (SA-027) lets a file named FIRST_INSTALL placed in the web root re-enable the installer without authentication, which creates an administrator and leads to remote code execution, and SA-026 lets any low-privileged backend user create such a file. TYPO3 states that SA-029, a Medium information disclosure in the Form Framework that can become cross-site scripting through uploaded HTML, is known to be actively exploited, naming no actor or victim.
    8  discovered_at: "2026-11-18T05:10:00Z"
    9  updated_at: null
   10  event_date: "2026-11-17"
   11  run_id: 2026-11-18T0356Z-intel
   12  priority: high
   13  immediate_action: null
   14  tags: [vulnerabilities, rce, auth-bypass, actively-exploited, patch-available]
   15  regions: [global]
   16  sectors: [technology]
   17  entities: []
   18  techniques: [T1190, T1078, T1136, T1552.001]
   19  affected_products: ["TYPO3 CMS"]
   20  cves:
   21    - id: CVE-2026-119623
   22      cvss: null
   23      epss: null
   24      type: auth-bypass
   25      vector: zero-click
   26      auth: post-auth
   27      status: [patch-available]
   28      affected: "TYPO3 10.0.0 to 10.4.62, 11.0.0 to 11.5.56, 12.0.0 to 12.4.51, 13.0.0 to 13.4.39, 14.0.0 to 14.3.11"
   29      fixed: "10.4.63 ELTS, 11.5.57 ELTS, 12.4.52 ELTS, 13.4.40 LTS, 14.3.12 LTS"
   30    - id: CVE-2026-119622
   31      cvss: null
   32      epss: null
   33      type: auth-bypass
   34      vector: zero-click
   35      auth: post-auth
   36      status: [patch-available]
   37      affected: "TYPO3 10.0.0 to 10.4.62, 11.0.0 to 11.5.56, 12.0.0 to 12.4.51, 13.0.0 to 13.4.39, 14.0.0 to 14.3.11"
   38      fixed: "10.4.63 ELTS, 11.5.57 ELTS, 12.4.52 ELTS, 13.4.40 LTS, 14.3.12 LTS"
   39    - id: CVE-2026-125160
   40      cvss: null
   41      epss: null
   42      type: info-disclosure
   43      vector: zero-click
   44      auth: pre-auth
   45      status: [exploited, patch-available, cisa-kev]
   46      affected: "TYPO3 10.0.0 to 10.4.62, 11.0.0 to 11.5.56, 12.0.0 to 12.4.51, 13.0.0 to 13.4.39, 14.0.0 to 14.3.11"
   47      fixed: "10.4.63 ELTS, 11.5.57 ELTS, 12.4.52 ELTS, 13.4.40 LTS, 14.3.12 LTS"
   48    - id: CVE-2026-119621
   49      cvss: null
   50      epss: null
   51      type: path-traversal
   52      vector: zero-click
   53      auth: admin-required
   54      status: [patch-available]
   55      affected: "TYPO3 10.0.0 to 10.4.62, 11.0.0 to 11.5.56, 12.0.0 to 12.4.51, 13.0.0 to 13.4.39, 14.0.0 to 14.3.11"
   56      fixed: "10.4.63 ELTS, 11.5.57 ELTS, 12.4.52 ELTS, 13.4.40 LTS, 14.3.12 LTS"
   57    - id: CVE-2026-125159
   58      cvss: null
   59      epss: null
   60      type: info-disclosure
   61      vector: zero-click
   62      auth: pre-auth
   63      status: [patch-available]
   64      affected: "TYPO3 10.0.0 to 10.4.62, 11.0.0 to 11.5.56, 12.0.0 to 12.4.51, 13.0.0 to 13.4.39, 14.0.0 to 14.3.11"
   65      fixed: "10.4.63 ELTS, 11.5.57 ELTS, 12.4.52 ELTS, 13.4.40 LTS, 14.3.12 LTS"
   66    - id: CVE-2026-125163
   67      cvss: null
   68      epss: null
   69      type: logic-flaw
   70      vector: zero-click
   71      auth: pre-auth
   72      status: [patch-available]
   73      affected: "TYPO3 10.0.0 to 10.4.62, 11.0.0 to 11.5.56, 12.0.0 to 12.4.51, 13.0.0 to 13.4.39, 14.0.0 to 14.3.11"
   74      fixed: "10.4.63 ELTS, 11.5.57 ELTS, 12.4.52 ELTS, 13.4.40 LTS, 14.3.12 LTS"
   75    - id: CVE-2026-125162
   76      cvss: null
   77      epss: null
   78      type: dos
   79      vector: zero-click
   80      auth: pre-auth
   81      status: [patch-available]
   82      affected: "TYPO3 10.0.0 to 10.4.62, 11.0.0 to 11.5.56, 12.0.0 to 12.4.51, 13.0.0 to 13.4.39, 14.0.0 to 14.3.11 with cHash validation not enforced"
   83      fixed: "10.4.63 ELTS, 11.5.57 ELTS, 12.4.52 ELTS, 13.4.40 LTS, 14.3.12 LTS"
   84    - id: CVE-2026-125164
   85      cvss: null
   86      epss: null
   87      type: info-disclosure
   88      vector: zero-click
   89      auth: pre-auth
   90      status: [patch-available]
   91      affected: "TYPO3 10.0.0 to 10.4.62, 11.0.0 to 11.5.56, 12.0.0 to 12.4.51, 13.0.0 to 13.4.39, 14.0.0 to 14.3.11"
   92      fixed: "10.4.63 ELTS, 11.5.57 ELTS, 12.4.52 ELTS, 13.4.40 LTS, 14.3.12 LTS"
   93    - id: CVE-2026-125161
   94      cvss: null
   95      epss: null
   96      type: logic-flaw
   97      vector: user-interaction
   98      auth: pre-auth
   99      status: [patch-available]
  100      affected: "TYPO3 10.0.0 to 10.4.62, 11.0.0 to 11.5.56, 12.0.0 to 12.4.51, 13.0.0 to 13.4.39, 14.0.0 to 14.3.11"
  101      fixed: "10.4.63 ELTS, 11.5.57 ELTS, 12.4.52 ELTS, 13.4.40 LTS, 14.3.12 LTS"
  102    - id: CVE-2026-125165
  103      cvss: null
  104      epss: null
  105      type: ssrf
  106      vector: zero-click
  107      auth: post-auth
  108      status: [patch-available]
  109      affected: "TYPO3 14.0.0 to 14.3.11"
  110      fixed: "14.3.12 LTS, with HTTP/allowed_hosts/dashboard_rss configured"
  111  sources:
        … 11 sources record(s) unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, lines 112-155
  156    - url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
  157      publisher: "CISA Known Exploited Vulnerabilities catalogue"
  158      date: "2026-11-30"
  159      role: corroborating
  160  closed_sources: []
  161  evidence:
        … 3 evidence record(s) unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, lines 162-170
  171    - quote: "TYPO3 CMS Information Disclosure Vulnerability"
  172      publisher: "CISA Known Exploited Vulnerabilities catalogue"
  173      source_url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
  174  verification: single-source
  175  sourcing_note: >
  176    TYPO3 is the disclosing party and its own CVE numbering authority, and its advisory pages carry CVSS 4.0 vectors but no scores, so the CVE records carry no score here. TYPO3 states that SA-029 is actively exploited and gives no actor, victim, number of sites or behaviour; its reporter is a member of the TYPO3 Security Team.
  177  confidence: high
  178  references: []
  179  deep_dive: false
  180  deep_dive_category: null
  181  org_triage: null
  182  classification:
  183    reliability: A
  184    credibility: 2
  185  watchlist_hit: false
  186  actions:
  187    - "Update every TYPO3 instance to 14.3.12, 13.4.40, 12.4.52 ELTS, 11.5.57 ELTS or 10.4.63 ELTS now, and on 14.x configure HTTP/allowed_hosts/dashboard_rss; until then check the public web root and the project root for unexpected files whose name starts with FIRST_INSTALL and the backend for administrator or system maintainer accounts nobody created, because a low-privileged backend user can re-enable the installer and TYPO3 states that one flaw in the same release is actively exploited."
  188  updates:
  189    - at: "2026-12-13T14:33:24Z"
  190      run_id: 2026-12-13T1406Z-audit
  191      type: update
  192      internal: true
  193      summary: >
  194        CISA lists CVE-2026-125160 in its Known Exploited Vulnerabilities catalog, which the CVE status now
  195        records. The CVSS scores were removed because TYPO3's advisories publish vectors without scores, and
  196        the sourcing note no longer cites the automated CISA record of release day that listed no
  197        exploitation. The title no longer reads as rating SA-026 Critical: only SA-027 is.
  198      fields: [cves, sourcing_note, sources, evidence, title]
  199  migrated_from: null
  200  ---
  201  
  202  TYPO3 released ten core advisories on 2026-11-17, fixed in 14.3.12 LTS, 13.4.40 LTS, 12.4.52 ELTS, 11.5.57 ELTS and 10.4.63 ELTS ([TYPO3, 2026-11-17](https://news.typo3.com/article/typo3-14312-13440-12452-11557-and-10463-security-releases-published)); versions 10.0.0 to 10.4.62, 11.0.0 to 11.5.56, 12.0.0 to 12.4.51, 13.0.0 to 13.4.39 and 14.0.0 to 14.3.11 are affected ([TYPO3 SA-027, 2026-11-17](https://news.typo3.com/security/advisory/typo3-core-sa-2026-027)). SA-027 is rated Critical: placing a file whose name starts with FIRST_INSTALL in the public web root or the project root re-enables the installer on a configured instance without authentication, which allows changing the database connection and creating a new administrator and system maintainer account, and that leads to remote code execution; leftover or restored marker files also work ([TYPO3 SA-027, 2026-11-17](https://news.typo3.com/security/advisory/typo3-core-sa-2026-027)). SA-026, rated High, supplies the file: the backend endpoint for adding online media accepts a target folder in the fallback storage, which points to the public web root, so any authenticated low-privileged backend user can create media files with a partially controllable name there ([TYPO3 SA-026, 2026-11-17](https://news.typo3.com/security/advisory/typo3-core-sa-2026-026)).
  203  
  204  TYPO3 states that SA-029, a Medium information disclosure in the Form Framework, is known to be actively exploited, and names no actor, victim or behaviour ([TYPO3 SA-029, 2026-11-17](https://news.typo3.com/security/advisory/typo3-core-sa-2026-029)). A failed upload shows the raw storage error with the upload sub-folder, so an attacker can derive the public URL of an uploaded file, and where the form accepts HTML this becomes cross-site scripting unless the web server applies TYPO3's recommended Content-Security-Policy to the upload folder ([TYPO3 SA-029, 2026-11-17](https://news.typo3.com/security/advisory/typo3-core-sa-2026-029)). SA-032 closes the matching gap, an empty allowedMimeTypes list that was treated as no restriction and let unauthenticated visitors upload HTML or SVG to a public folder ([TYPO3 SA-032, 2026-11-17](https://news.typo3.com/security/advisory/typo3-core-sa-2026-032)). SA-028 lets ImageMagick's MVG coder disclose any web-server-readable file through a processed image; it needs ImageMagick with its default configuration allowing the MVG coder, and unauthenticated visitors reach it where such an upload form exists ([TYPO3 SA-028, 2026-11-17](https://news.typo3.com/security/advisory/typo3-core-sa-2026-028)). SA-025 is an Import/Export path traversal that writes arbitrary files and needs an administrator or a user enabled for import ([TYPO3 SA-025, 2026-11-17](https://news.typo3.com/security/advisory/typo3-core-sa-2026-025)). Four lesser flaws are an incomplete open-redirect fix (SA-030), page-cache flooding where cHash validation is not enforced (SA-031), file-dump token reuse (SA-033) and an SSRF in the 14.x Dashboard RSS widget (SA-034) ([TYPO3 SA-030, 2026-11-17](https://news.typo3.com/security/advisory/typo3-core-sa-2026-030); [SA-031](https://news.typo3.com/security/advisory/typo3-core-sa-2026-031); [SA-033](https://news.typo3.com/security/advisory/typo3-core-sa-2026-033); [SA-034](https://news.typo3.com/security/advisory/typo3-core-sa-2026-034)).
  205  
  206  **Exposure:** any TYPO3 instance on an affected version; the installer chain needs only a low-privileged backend account, and the Form Framework flaws need a public form with an upload element ([TYPO3 SA-026, 2026-11-17](https://news.typo3.com/security/advisory/typo3-core-sa-2026-026); [TYPO3 SA-032, 2026-11-17](https://news.typo3.com/security/advisory/typo3-core-sa-2026-032)).
  207  
  208  **Detection:** files whose name starts with FIRST_INSTALL in the web root or project root, and administrator or system maintainer accounts nobody created ([TYPO3 SA-027, 2026-11-17](https://news.typo3.com/security/advisory/typo3-core-sa-2026-027)); HTML or SVG files in the form upload folder and web-server logs for direct requests to them ([TYPO3 SA-032, 2026-11-17](https://news.typo3.com/security/advisory/typo3-core-sa-2026-032)).
  209  
  210  **Defender takeaway:** update to the fixed release of each branch now. After updating, configure at least one allowed MIME type for every upload element, because an empty list now refuses uploads ([TYPO3 SA-032, 2026-11-17](https://news.typo3.com/security/advisory/typo3-core-sa-2026-032)); on 14.x configure the dashboard_rss allowed hosts, because the update alone does not mitigate SA-034 ([TYPO3 SA-034, 2026-11-17](https://news.typo3.com/security/advisory/typo3-core-sa-2026-034)); and deliver the form upload folder with a restrictive Content-Security-Policy, which nginx needs configured by hand ([TYPO3 SA-029, 2026-11-17](https://news.typo3.com/security/advisory/typo3-core-sa-2026-029)); and, after updating, configure image formats outside the default raster set, such as psd or ppm, explicitly in fileExtensionToMimeType so ImageMagick still processes them ([TYPO3 SA-028, 2026-11-17](https://news.typo3.com/security/advisory/typo3-core-sa-2026-028)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain bdc1ea148a9830f045f877004ffe840eeeb6ab50: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -4 +4 @@ kind: vulnerability
… installer, which creates an administrator and leads to code execution [-(SA-026, SA-027-]{+(SA-027+} Critical), and TYPO3 states that a Form Framework flaw (SA-029) …
@@ -22 +22 @@ cves:
    cvss: [-"9.4"-]{+null+}
@@ -31 +31 @@ cves:
    cvss: [-"7.1"-]{+null+}
@@ -40 +40 @@ cves:
    cvss: [-"6.3"-]{+null+}
@@ -45 +45 @@ cves:
    status: [exploited, [-patch-available]-]{+patch-available, cisa-kev]+}
@@ -49 +49 @@ cves:
    cvss: [-"7.7"-]{+null+}
@@ -58 +58 @@ cves:
    cvss: [-"8.2"-]{+null+}
@@ -67 +67 @@ cves:
    cvss: [-"6.3"-]{+null+}
@@ -76 +76 @@ cves:
    cvss: [-"8.2"-]{+null+}
@@ -85 +85 @@ cves:
    cvss: [-"6.3"-]{+null+}
@@ -94 +94 @@ cves:
    cvss: [-"5.3"-]{+null+}
@@ -103 +103 @@ cves:
    cvss: [-"5.3"-]{+null+}
@@ -155,0 +156,4 @@ sources:
  {+- url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"+}
{+    publisher: "CISA Known Exploited Vulnerabilities catalogue"+}
{+    date: "2026-11-30"+}
{+    role: corroborating+}
@@ -166,0 +171,3 @@ evidence:
  {+- quote: "TYPO3 CMS Information Disclosure Vulnerability"+}
{+    publisher: "CISA Known Exploited Vulnerabilities catalogue"+}
{+    source_url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"+}
@@ -169 +176 @@ sourcing_note: >
  TYPO3 is the disclosing party and its own CVE numbering [-authority; the-]{+authority, and its+} advisory pages carry[-the-] CVSS 4.0 vectors but no scores, so the[-scores in the-] CVE records [-are the ones TYPO3 published with the CVE records.-]{+carry no score here.+} TYPO3 states that SA-029 is actively exploited and gives no … behaviour; its reporter is a member of the TYPO3 Security [-Team, and an automated CISA ADP record made about twenty minutes after release lists exploitation as none. SA-027 is the only advisory rated Critical.-]{+Team.+}
@@ -181 +188,11 @@ actions:
updates:
  [-[]-]{+- at: "2026-12-13T14:33:24Z"+}
{+    run_id: 2026-12-13T1406Z-audit+}
{+    type: update+}
{+    internal: true+}
{+    summary: >+}
{+      CISA lists CVE-2026-125160 in its Known Exploited Vulnerabilities catalog, which the CVE status now+}
{+      records. The CVSS scores were removed because TYPO3's advisories publish vectors without scores, and+}
{+      the sourcing note no longer cites the automated CISA record of release day that listed no+}
{+      exploitation. The title no longer reads as rating SA-026 Critical: only SA-027 is.+}
{+    fields: [cves, sourcing_note, sources, evidence, title]+}

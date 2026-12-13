# review entries/2026-07-09/cve-2026-56291-balbooa-forms-joomla-unauth-file-upload-rce.md against bdc1ea148a9830f045f877004ffe840eeeb6ab50 for 2026-12-13T1406Z-audit: current state and every change whole; collapsed: sources 2/3, evidence 2/2, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-56291 — Balbooa Forms for Joomla: unauthenticated file-upload RCE exploited as a zero-day (CVSS 10.0)"
    5  headline: "Balbooa Forms for Joomla: upload RCE exploited as a zero-day, fixed in 2.4.1; later flaws make 2.4.3.4 the minimum"
    6  summary: >
    7    Balbooa Forms (the com_baforms Joomla component) up to and including 2.4.0 exposed its
    8    frontend attachment-upload handler to any anonymous visitor with no authentication, no CSRF
    9    token, and no file-extension allow-list, allowing a .php upload to be written into a
   10    web-served directory and executed — unauthenticated RCE (CWE-434). It was exploited as a
   11    zero-day before the 2.4.1 fix (9 July 2026) and attacks continue against unpatched sites.
   12    Later releases fixed further unauthenticated flaws, so update to 2.4.3.4 or later and check for tampering.
   13  discovered_at: "2026-07-09T12:20:00Z"
   14  updated_at: null
   15  event_date: "2026-07-08"
   16  run_id: 2026-07-09T1211Z-intel
   17  priority: high
   18  immediate_action: null
   19  tags: [vulnerabilities, rce, actively-exploited, zero-day, pre-auth, path-traversal, patch-available]
   20  regions: [global]
   21  sectors: [public-sector, technology]
   22  entities: [trend:joomla-extension-file-upload-rce-wave]
   23  techniques: [T1190, T1505.003]
   24  cves:
   25    - id: CVE-2026-56291
   26      cvss: "10.0"
   27      epss: null
   28      type: rce
   29      vector: zero-click
   30      auth: pre-auth
   31      status: [exploited, patch-available, cisa-kev]
   32      affected: "≤ 2.4.0"
   33      fixed: "2.4.1"
   34  sources:
        … 2 sources record(s) unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, lines 35-42
   43    - url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
   44      publisher: "CISA Known Exploited Vulnerabilities catalogue"
   45      date: "2026-07-10"
   46      role: corroborating
   47  closed_sources: []
   48  evidence:
        … 2 evidence record(s) unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, lines 49-52
   53  verification: multi-source
   54  sourcing_note: "Primary is the disclosing researcher (mySites.guru); CVE-2026-56291 confirmed on CVE.org/NVD (CWE-434, CVSS 4.0 base 10.0); the fix and affected/fixed versions confirmed against Balbooa's 2.4.1 changelog. No public proof-of-concept has been released."
   55  confidence: high
   56  references: []
   57  deep_dive: false
   58  deep_dive_category: null
   59  org_triage: null
   60  classification:
   61    reliability: B
   62    credibility: 2
   63  watchlist_hit: false
   64  actions:
   65    - "Inventory every Joomla site running Balbooa Forms and update all installs to 2.4.3.4 or later immediately — do not wait for a maintenance window; the flaw is being actively exploited."
   66    - "Treat any site that ran 2.4.0 or earlier while exposed as possibly compromised: check images/baforms/uploads/ (and other per-component upload folders) for unexpected .php/.phtml files and check Joomla for unexpected Super User accounts."
   67    - "Hunt access logs for POST requests to index.php?option=com_baforms&task=form.uploadAttachmentFile returning HTTP 200 followed by a GET to a newly created executable file under the upload directory."
   68  updates:
   69    - at: "2026-12-13T14:33:23Z"
   70      run_id: 2026-12-13T1406Z-audit
   71      type: correction
   72      summary: >
   73        Balbooa's changelog marks 2.4.1 as a security release for CVE-2026-56291 and tells site owners to
   74        remove unexpected PHP files from the upload directory; the analysis had said the changelog listed the
   75        fixes as ordinary items without the CVE. 2.4.1 is no longer a safe target: mySites.guru's update of 29
   76        September names 2.4.3.4 as the minimum after further security releases, among them 2.4.3, which fixed
   77        a second unauthenticated code-execution flaw, CVE-2026-65880. The claims that this was the third such
   78        Joomla flaw in two weeks, all found by one research outfit, were removed. CISA added CVE-2026-56291 to
   79        its Known Exploited Vulnerabilities catalogue on 2026-07-10.
   80      fields: [actions, body, classification, cves, headline, sources, summary, techniques]
   81  migrated_from: null
   82  ---
   83  
   84  Balbooa Forms is a widely deployed drag-and-drop form builder for Joomla, installed as the `com_baforms` component for contact, registration and survey forms on thousands of sites, including the SME and municipal/public-sector Joomla estates common across Switzerland and Europe. Up to and including version 2.4.0, its frontend attachment-upload task — reached at `index.php?option=com_baforms&task=form.uploadAttachmentFile` — ran for any anonymous visitor with no authentication check, no `Session::checkToken()` CSRF validation, and no allow-list on the uploaded file's extension ([mySites.guru, 2026-07-08](https://mysites.guru/blog/balbooa-forms-unauthenticated-file-upload-flaw/)). The write routine (`FormModel::uploadAttachmentFile`, around line 122 of the frontend `FormModel.php`) took the extension from the attacker-supplied filename and sanitised only the name portion with Joomla's `File::makeSafe()` — which strips dangerous characters but does not reject a `.php` extension — then rejoined the cleaned name with the untouched extension and wrote the file under `images/baforms/uploads/form-<id>/`, a directory that is served directly and executes PHP. The result is unauthenticated arbitrary-file-upload-to-RCE (CWE-434), the highest-severity web outcome, requiring no account of any kind; Joomla's CNA scored it CVSS 4.0 base 10.0 (`AV:N/AC:L/AT:N/PR:N/UI:N`).
   85  
   86  This was a genuine zero-day: it surfaced when a mySites.guru customer brought in a raw web-server access log after a Hetzner hosting-abuse report, showing a successful exploit attempt before any patch existed, and the researchers state the same attacks continue against unpatched sites, with no public proof-of-concept released ([mySites.guru, 2026-07-08](https://mysites.guru/blog/balbooa-forms-unauthenticated-file-upload-flaw/)). Balbooa fixed it the same day it was disclosed, shipping 2.4.1 on 9 July 2026 with four layered changes — a server-side extension allow-list per upload field, an optional MIME-type check, a server-generated stored filename (defeating double-extension tricks), and a CSRF token check ([Balbooa changelog, 2026-07-09](https://www.balbooa.com/help/joomla-forms-documentation/basics/changelog)); the flaw is tracked as CVE-2026-56291 (CWE-434, CVSS 4.0 base 10.0). The changelog marks 2.4.1 as a security release for CVE-2026-56291 and tells site owners to review `images/baforms/uploads/` and its subdirectories and remove any unexpected PHP files ([Balbooa changelog, 2026-07-09](https://www.balbooa.com/help/joomla-forms-documentation/basics/changelog)).
   87  
   88  mySites.guru says the generic upload detection that flagged this exploit also catches attempts against iCagenda, Page Builder CK and JCE ([mySites.guru, 2026-07-08](https://mysites.guru/blog/balbooa-forms-unauthenticated-file-upload-flaw/)), so the exposure is not one named component but the class of anonymous-facing upload endpoints across a Joomla estate's third-party extensions. Mapped to `T1190 Exploit Public-Facing Application` for the upload/execution and `T1505.003 Web Shell` once the uploaded file is used for persistence.
   89  
   90  **Defender takeaway:** 2.4.1 fixes this flaw, but update Balbooa Forms to 2.4.3.4 or later, the minimum mySites.guru names after later security releases ([mySites.guru, 2026-07-08](https://mysites.guru/blog/balbooa-forms-unauthenticated-file-upload-flaw/)); treat prior-version installs as possibly compromised, structurally deny PHP execution in upload directories and inventory every extension that accepts anonymous file uploads.
   91  
   92  ## Correction — 2026-12-13T14:33:23Z
   93  
   94  Balbooa's changelog marks 2.4.1 as a security release for CVE-2026-56291, lists 2.4.0 and earlier as affected and tells site owners to review `images/baforms/uploads/` and its subdirectories and remove any unexpected PHP files ([Balbooa changelog, 2026-07-09](https://www.balbooa.com/help/joomla-forms-documentation/basics/changelog)); the analysis had said the changelog listed the fixes as ordinary items without the CVE. 2.4.1 is no longer a safe update target: mySites.guru's update of 29 September names 2.4.3.4 as the minimum after further security releases, among them 2.4.3, which fixed a second unauthenticated remote code execution flaw, CVE-2026-65880 ([mySites.guru, 2026-07-08](https://mysites.guru/blog/balbooa-forms-unauthenticated-file-upload-flaw/)). The analysis no longer calls this the third such Joomla flaw in two weeks found by one research outfit, a claim no cited source made. CISA added CVE-2026-56291 to its Known Exploited Vulnerabilities catalogue on 2026-07-10 ([CISA KEV catalogue, 2026-07-10](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain bdc1ea148a9830f045f877004ffe840eeeb6ab50: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -5 +5 @@ title: "CVE-2026-56291 — Balbooa Forms for Joomla: unauthenticated file-upload
headline: "Balbooa[-patches an actively-exploited unauthenticated file-upload RCE in its Joomla-] Forms [-extension — the third such flaw-]{+for Joomla: upload RCE exploited as a zero-day, fixed+} in {+2.4.1; later flaws make 2.4.3.4+} the [-ecosystem in two weeks"-]{+minimum"+}
@@ -12 +12 @@ summary: >
  [-Anyone running Joomla with Balbooa Forms should-]{+Later releases fixed further unauthenticated flaws, so+} update to [-2.4.1 now-]{+2.4.3.4 or later+} and check for tampering.
@@ -13,0 +14 @@ discovered_at: "2026-07-09T12:20:00Z"
{+updated_at: null+}
@@ -21,0 +23 @@ entities: [trend:joomla-extension-file-upload-rce-wave]
{+techniques: [T1190, T1505.003]+}
@@ -29 +31 @@ cves:
    status: [exploited, [-patch-available]-]{+patch-available, cisa-kev]+}
@@ -40,0 +43,4 @@ sources:
  {+- url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"+}
{+    publisher: "CISA Known Exploited Vulnerabilities catalogue"+}
{+    date: "2026-07-10"+}
{+    role: corroborating+}
@@ -50 +55,0 @@ confidence: high
[-update_of: null-]
@@ -55 +60,3 @@ org_triage: null
classification:
  [-null-]{+reliability: B+}
{+  credibility: 2+}
@@ -58 +65 @@ actions:
… Joomla site running Balbooa Forms and update all installs to [-2.4.1-]{+2.4.3.4+} or later immediately — do not wait for a maintenance …
@@ -60 +66,0 @@ actions:
[-  - "At the web-server layer, deny PHP execution inside upload-only directories (nginx location block / Apache php_admin_flag engine off on images/ and media/ subpaths) regardless of vendor patch status — this closes the whole recurring bug class, not one component."-]
@@ -61,0 +68,13 @@ actions:
{+updates:+}
{+  - at: "2026-12-13T14:33:23Z"+}
{+    run_id: 2026-12-13T1406Z-audit+}
{+    type: correction+}
{+    summary: >+}
{+      Balbooa's changelog marks 2.4.1 as a security release for CVE-2026-56291 and tells site owners to+}
{+      remove unexpected PHP files from the upload directory; the analysis had said the changelog listed the+}
{+      fixes as ordinary items without the CVE. 2.4.1 is no longer a safe target: mySites.guru's update of 29+}
{+      September names 2.4.3.4 as the minimum after further security releases, among them 2.4.3, which fixed+}
{+      a second unauthenticated code-execution flaw, CVE-2026-65880. The claims that this was the third such+}
{+      Joomla flaw in two weeks, all found by one research outfit, were removed. CISA added CVE-2026-56291 to+}
{+      its Known Exploited Vulnerabilities catalogue on 2026-07-10.+}
{+    fields: [actions, body, classification, cves, headline, sources, summary, techniques]+}
@@ -67 +86,7 @@ Balbooa Forms is a widely deployed drag-and-drop form builder for Joomla, instal
… flaw is tracked as CVE-2026-56291 (CWE-434, CVSS 4.0 base 10.0). [-Notably, the-]{+The+} changelog [-lists these-]{+marks 2.4.1+} as [-ordinary "Fixed" items — one bullet mentions improving upload-]{+a+} security [-— but nowhere flags that they close an actively-exploited remote code execution flaw or references-]{+release for CVE-2026-56291 and tells site owners to review `images/baforms/uploads/` and its subdirectories and remove any unexpected PHP files ([Balbooa changelog, 2026-07-09](https://www.balbooa.com/help/joomla-forms-documentation/basics/changelog)).+}

{+mySites.guru says+} the [-CVE, so update-triage-]{+generic upload detection+} that [-waits-]{+flagged this exploit also catches attempts against iCagenda, Page Builder CK and … (42 words, whole in the current state above) … across a Joomla estate's third-party extensions. Mapped to `T1190 Exploit Public-Facing Application`+} for [-an explicit severity-]{+the upload/execution and `T1505.003 Web Shell` once the uploaded file is used for persistence.+}

{+**Defender takeaway:** 2.4.1 fixes this flaw, but update Balbooa Forms to 2.4.3.4+} or [-exploitation signal would leave-]{+later,+} the [-door open.-]{+minimum mySites.guru names after later security releases ([mySites.guru, 2026-07-08](https://mysites.guru/blog/balbooa-forms-unauthenticated-file-upload-flaw/)); treat prior-version installs as possibly compromised, structurally deny PHP execution in upload directories and inventory every extension that accepts anonymous file uploads.+}

{+## Correction — 2026-12-13T14:33:23Z+}
@@ -69 +94 @@ This was a genuine zero-day: it surfaced when a mySites.guru customer brought in
[-This is the third unrelated Joomla third-party extension disclosed with the identical unauthenticated file-upload-to-RCE class in roughly two weeks — following JoomShaper SP Page Builder (CVE-2026-48908)-]{+Balbooa's changelog marks 2.4.1 as a security release for CVE-2026-56291, lists 2.4.0+} and [-Joomlack Page Builder CK (CVE-2026-56290), both added to CISA KEV on 7 July-]{+earlier as affected+} and [-both covered by this pipeline on 2026-07-08 —-]{+tells site owners to review `images/baforms/uploads/`+} and[-all three were surfaced by the same research outfit. The pattern is now a defender action in-] its [-own right:-]{+subdirectories and remove any unexpected PHP files ([Balbooa changelog, 2026-07-09](https://www.balbooa.com/help/joomla-forms-documentation/basics/changelog));+} the [-exposure is not one named component but-]{+analysis had said+} the [-class of anonymous-facing upload endpoints across a Joomla estate's third-party extensions. Mapped to `T1190 Exploit Public-Facing Application` for-]{+changelog listed+} the [-upload/execution and `T1505.003 Web Shell` once-]{+fixes as ordinary items without+} the [-uploaded file-]{+CVE. 2.4.1+} is [-used for persistence. **Defender takeaway:** patch Balbooa Forms to ≥2.4.1 now, treat prior-version installs-]{+no longer a safe update target: mySites.guru's update of 29 September names 2.4.3.4+} as[-possibly compromised, and structurally deny PHP execution in upload directories and inventory every extension that accepts anonymous file uploads —-] the [-KEV-listed predecessors show-]{+minimum after further security releases, among them 2.4.3, which fixed a second unauthenticated remote code execution flaw, CVE-2026-65880 ([mySites.guru, 2026-07-08](https://mysites.guru/blog/balbooa-forms-unauthenticated-file-upload-flaw/)). The analysis no longer calls+} this [-class is being weaponised at scale, not opportunistically.-]{+the third such Joomla flaw in two weeks found by one research outfit, a claim no cited source made. CISA added CVE-2026-56291 to its Known Exploited Vulnerabilities catalogue on 2026-07-10 ([CISA KEV catalogue, 2026-07-10](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json)).+}

# review entries/2026-07-09/cve-2026-56291-balbooa-forms-joomla-unauth-file-upload-rce.md against ccc202add47dabdf239dd37ccb8f46ecef5bba49 for 2026-12-20T1406Z-audit: current state and every change whole; collapsed: sources 3/3, evidence 2/2, updates 1/2, sections 1/2 (Read the file at those lines for any of them)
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
   21  sectors: [technology]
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
        … 3 sources record(s) unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, lines 35-46
   47  closed_sources: []
   48  evidence:
        … 2 evidence record(s) unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, lines 49-52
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
   69  … 2026-12-13T14:33:23Z correction: Balbooa's changelog marks 2.4.1 as a security release for CVE-2026-56291 and tells site owners to remove unexpected PHP files from the upload directory; the analysis had said the changelog listed the fixes as ordinary items without the CVE. 2.4.1 is no longer a safe target: mySites.guru's update of 29 September names 2.4.3.4 as the minimum after further security releases, among them 2.4.3, which fixed a second unauthenticated code-execution flaw, CVE-2026-65880. The claims that this was the third such Joomla flaw in two weeks, all found by one research outfit, were removed. CISA added CVE-2026-56291 to its Known Exploited Vulnerabilities catalogue on 2026-07-10.
   81    - at: "2026-12-20T15:36:31Z"
   82      run_id: 2026-12-20T1406Z-audit
   83      type: correction
   84      summary: >
   85        mySites.guru dates Balbooa's 2.4.1 fix to 9 July 2026, the day after the disclosure, and names no
   86        public-sector or Swiss installation.
   87      fields: [body, sectors]
   88  migrated_from: null
   89  ---
   90  
   91  Balbooa Forms is a widely deployed drag-and-drop form builder for Joomla, installed as the `com_baforms` component for contact, registration and survey forms on thousands of sites. Up to and including version 2.4.0, its frontend attachment-upload task — reached at `index.php?option=com_baforms&task=form.uploadAttachmentFile` — ran for any anonymous visitor with no authentication check, no `Session::checkToken()` CSRF validation, and no allow-list on the uploaded file's extension ([mySites.guru, 2026-07-08](https://mysites.guru/blog/balbooa-forms-unauthenticated-file-upload-flaw/)). The write routine (`FormModel::uploadAttachmentFile`, around line 122 of the frontend `FormModel.php`) took the extension from the attacker-supplied filename and sanitised only the name portion with Joomla's `File::makeSafe()` — which strips dangerous characters but does not reject a `.php` extension — then rejoined the cleaned name with the untouched extension and wrote the file under `images/baforms/uploads/form-<id>/`, a directory that is served directly and executes PHP. The result is unauthenticated arbitrary-file-upload-to-RCE (CWE-434), the highest-severity web outcome, requiring no account of any kind; Joomla's CNA scored it CVSS 4.0 base 10.0 (`AV:N/AC:L/AT:N/PR:N/UI:N`).
   92  
   93  This was a genuine zero-day: it surfaced when a mySites.guru customer brought in a raw web-server access log after a Hetzner hosting-abuse report, showing a successful exploit attempt before any patch existed, and the researchers state the same attacks continue against unpatched sites, with no public proof-of-concept released ([mySites.guru, 2026-07-08](https://mysites.guru/blog/balbooa-forms-unauthenticated-file-upload-flaw/)). Balbooa replied the same day it was told and shipped 2.4.1 the next day, 9 July 2026 ([mySites.guru, 2026-07-08](https://mysites.guru/blog/balbooa-forms-unauthenticated-file-upload-flaw/)), with four layered changes — a server-side extension allow-list per upload field, an optional MIME-type check, a server-generated stored filename and a CSRF token check ([Balbooa changelog, 2026-07-09](https://www.balbooa.com/help/joomla-forms-documentation/basics/changelog)), the random filename defeating the classic double-extension trick according to mySites.guru ([mySites.guru, 2026-07-08](https://mysites.guru/blog/balbooa-forms-unauthenticated-file-upload-flaw/)); the flaw is tracked as CVE-2026-56291 (CWE-434, CVSS 4.0 base 10.0). The changelog marks 2.4.1 as a security release for CVE-2026-56291 and tells site owners to review `images/baforms/uploads/` and its subdirectories and remove any unexpected PHP files ([Balbooa changelog, 2026-07-09](https://www.balbooa.com/help/joomla-forms-documentation/basics/changelog)).
   94  
   95  mySites.guru says the generic upload detection that flagged this exploit also catches attempts against iCagenda, Page Builder CK and JCE ([mySites.guru, 2026-07-08](https://mysites.guru/blog/balbooa-forms-unauthenticated-file-upload-flaw/)), so the exposure is not one named component but the class of anonymous-facing upload endpoints across a Joomla estate's third-party extensions. Mapped to `T1190 Exploit Public-Facing Application` for the upload/execution and `T1505.003 Web Shell` once the uploaded file is used for persistence.
   96  
   97  **Defender takeaway:** 2.4.1 fixes this flaw, but update Balbooa Forms to 2.4.3.4 or later, the minimum mySites.guru names after later security releases ([mySites.guru, 2026-07-08](https://mysites.guru/blog/balbooa-forms-unauthenticated-file-upload-flaw/)); treat prior-version installs as possibly compromised, structurally deny PHP execution in upload directories and inventory every extension that accepts anonymous file uploads.
   98  
   99  ## Correction — 2026-12-13T14:33:23Z   … unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, 127 words, lines 99-102
  103  ## Correction — 2026-12-20T15:36:31Z
  104  
  105  mySites.guru dates the private disclosure and Balbooa's reply to 8 July and the 2.4.1 release to the next day, 9 July 2026, and says only that the extension runs on thousands of sites, without naming public-sector or Swiss installations ([mySites.guru, 2026-07-08](https://mysites.guru/blog/balbooa-forms-unauthenticated-file-upload-flaw/)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain ccc202add47dabdf239dd37ccb8f46ecef5bba49: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -21 +21 @@ regions: [global]
sectors: [-[public-sector, technology]-]{+[technology]+}
@@ -80,0 +81,7 @@ updates:
  {+- at: "2026-12-20T15:36:31Z"+}
{+    run_id: 2026-12-20T1406Z-audit+}
{+    type: correction+}
{+    summary: >+}
{+      mySites.guru dates Balbooa's 2.4.1 fix to 9 July 2026, the day after the disclosure, and names no+}
{+      public-sector or Swiss installation.+}
{+    fields: [body, sectors]+}
@@ -84 +91 @@ migrated_from: null
… component for contact, registration and survey forms on thousands of [-sites, including the SME and municipal/public-sector Joomla estates common across Switzerland and Europe.-]{+sites.+} Up to and including version 2.4.0, its frontend attachment-upload task …
@@ -86 +93 @@ Balbooa Forms is a widely deployed drag-and-drop form builder for Joomla, instal
… unpatched sites, with no public proof-of-concept released ([mySites.guru, 2026-07-08](https://mysites.guru/blog/balbooa-forms-unauthenticated-file-upload-flaw/)). Balbooa [-fixed it-]{+replied+} the same day it was [-disclosed, shipping-]{+told and shipped+} 2.4.1 [-on-]{+the next day,+} 9 July 2026 {+([mySites.guru, 2026-07-08](https://mysites.guru/blog/balbooa-forms-unauthenticated-file-upload-flaw/)),+} with four layered changes — a server-side extension allow-list per upload field, an optional MIME-type check, a server-generated stored filename[-(defeating double-extension tricks),-] and a CSRF token check ([Balbooa changelog, [-2026-07-09](https://www.balbooa.com/help/joomla-forms-documentation/basics/changelog));-]{+2026-07-09](https://www.balbooa.com/help/joomla-forms-documentation/basics/changelog)), the random filename defeating the classic double-extension trick according to mySites.guru ([mySites.guru, 2026-07-08](https://mysites.guru/blog/balbooa-forms-unauthenticated-file-upload-flaw/));+} the flaw is tracked as CVE-2026-56291 (CWE-434, CVSS 4.0 base …
@@ -94,0 +102,4 @@ Balbooa's changelog marks 2.4.1 as a security release for CVE-2026-56291, lists

{+## Correction — 2026-12-20T15:36:31Z+}

{+mySites.guru dates the private disclosure and Balbooa's reply to 8 July and … (41 words, whole in the current state above) … on thousands of sites, without naming public-sector or Swiss installations ([mySites.guru, 2026-07-08](https://mysites.guru/blog/balbooa-forms-unauthenticated-file-upload-flaw/)).+}

# review entries/2026-07-09/cve-2026-56291-balbooa-forms-joomla-unauth-file-upload-rce.md against bdc1ea148a9830f045f877004ffe840eeeb6ab50 for 2026-12-13T1406Z-audit: current state and every change whole; collapsed: sources 2/2, evidence 2/2, updates 0/1, sections 0/0 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-56291 — Balbooa Forms for Joomla: unauthenticated file-upload RCE exploited as a zero-day (CVSS 10.0)"
    5  headline: "Balbooa patches an actively-exploited unauthenticated file-upload RCE in its Joomla Forms extension — the third such flaw in the ecosystem in two weeks"
    6  summary: >
    7    Balbooa Forms (the com_baforms Joomla component) up to and including 2.4.0 exposed its
    8    frontend attachment-upload handler to any anonymous visitor with no authentication, no CSRF
    9    token, and no file-extension allow-list, allowing a .php upload to be written into a
   10    web-served directory and executed — unauthenticated RCE (CWE-434). It was exploited as a
   11    zero-day before the 2.4.1 fix (9 July 2026) and attacks continue against unpatched sites.
   12    Anyone running Joomla with Balbooa Forms should update to 2.4.1 now and check for tampering.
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
   43  closed_sources: []
   44  evidence:
        … 2 evidence record(s) unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, lines 45-48
   49  verification: multi-source
   50  sourcing_note: "Primary is the disclosing researcher (mySites.guru); CVE-2026-56291 confirmed on CVE.org/NVD (CWE-434, CVSS 4.0 base 10.0); the fix and affected/fixed versions confirmed against Balbooa's 2.4.1 changelog. No public proof-of-concept has been released."
   51  confidence: high
   52  references: []
   53  deep_dive: false
   54  deep_dive_category: null
   55  org_triage: null
   56  classification:
   57    reliability: B
   58    credibility: 2
   59  watchlist_hit: false
   60  actions:
   61    - "Inventory every Joomla site running Balbooa Forms and update all installs to 2.4.1 or later immediately — do not wait for a maintenance window; the flaw is being actively exploited."
   62    - "Treat any site that ran 2.4.0 or earlier while exposed as possibly compromised: check images/baforms/uploads/ (and other per-component upload folders) for unexpected .php/.phtml files and check Joomla for unexpected Super User accounts."
   63    - "Hunt access logs for POST requests to index.php?option=com_baforms&task=form.uploadAttachmentFile returning HTTP 200 followed by a GET to a newly created executable file under the upload directory."
   64  updates:
   65    - at: "2026-12-13T14:33:23Z"
   66      run_id: 2026-12-13T1406Z-audit
   67      type: update
   68      internal: true
   69      summary: >
   70        CISA lists CVE-2026-56291 in its Known Exploited Vulnerabilities catalog, which the CVE status now
   71        records. The entry also gains its Admiralty rating and its ATT&CK mapping (exploitation of the
   72        public-facing upload handler, web shell), a note on earlier coverage was cut from the analysis, the
   73        takeaway became its own paragraph, and the action on denying PHP execution in upload directories was
   74        dropped because the takeaway already carries it.
   75      fields: [actions, body, classification, cves, techniques]
   76  migrated_from: null
   77  ---
   78  
   79  Balbooa Forms is a widely deployed drag-and-drop form builder for Joomla, installed as the `com_baforms` component for contact, registration and survey forms on thousands of sites, including the SME and municipal/public-sector Joomla estates common across Switzerland and Europe. Up to and including version 2.4.0, its frontend attachment-upload task — reached at `index.php?option=com_baforms&task=form.uploadAttachmentFile` — ran for any anonymous visitor with no authentication check, no `Session::checkToken()` CSRF validation, and no allow-list on the uploaded file's extension ([mySites.guru, 2026-07-08](https://mysites.guru/blog/balbooa-forms-unauthenticated-file-upload-flaw/)). The write routine (`FormModel::uploadAttachmentFile`, around line 122 of the frontend `FormModel.php`) took the extension from the attacker-supplied filename and sanitised only the name portion with Joomla's `File::makeSafe()` — which strips dangerous characters but does not reject a `.php` extension — then rejoined the cleaned name with the untouched extension and wrote the file under `images/baforms/uploads/form-<id>/`, a directory that is served directly and executes PHP. The result is unauthenticated arbitrary-file-upload-to-RCE (CWE-434), the highest-severity web outcome, requiring no account of any kind; Joomla's CNA scored it CVSS 4.0 base 10.0 (`AV:N/AC:L/AT:N/PR:N/UI:N`).
   80  
   81  This was a genuine zero-day: it surfaced when a mySites.guru customer brought in a raw web-server access log after a Hetzner hosting-abuse report, showing a successful exploit attempt before any patch existed, and the researchers state the same attacks continue against unpatched sites, with no public proof-of-concept released ([mySites.guru, 2026-07-08](https://mysites.guru/blog/balbooa-forms-unauthenticated-file-upload-flaw/)). Balbooa fixed it the same day it was disclosed, shipping 2.4.1 on 9 July 2026 with four layered changes — a server-side extension allow-list per upload field, an optional MIME-type check, a server-generated stored filename (defeating double-extension tricks), and a CSRF token check ([Balbooa changelog, 2026-07-09](https://www.balbooa.com/help/joomla-forms-documentation/basics/changelog)); the flaw is tracked as CVE-2026-56291 (CWE-434, CVSS 4.0 base 10.0). Notably, the changelog lists these as ordinary "Fixed" items — one bullet mentions improving upload security — but nowhere flags that they close an actively-exploited remote code execution flaw or references the CVE, so update-triage that waits for an explicit severity or exploitation signal would leave the door open.
   82  
   83  This is the third unrelated Joomla third-party extension disclosed with the identical unauthenticated file-upload-to-RCE class in roughly two weeks — following JoomShaper SP Page Builder (CVE-2026-48908) and Joomlack Page Builder CK (CVE-2026-56290), both added to CISA KEV on 7 July — and all three were surfaced by the same research outfit. The pattern is now a defender action in its own right: the exposure is not one named component but the class of anonymous-facing upload endpoints across a Joomla estate's third-party extensions. Mapped to `T1190 Exploit Public-Facing Application` for the upload/execution and `T1505.003 Web Shell` once the uploaded file is used for persistence.
   84  
   85  **Defender takeaway:** patch Balbooa Forms to ≥2.4.1 now, treat prior-version installs as possibly compromised, and structurally deny PHP execution in upload directories and inventory every extension that accepts anonymous file uploads — the KEV-listed predecessors show this class is being weaponised at scale, not opportunistically.

## This fire's changes, word by word (git diff -U0 --word-diff=plain bdc1ea148a9830f045f877004ffe840eeeb6ab50: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -13,0 +14 @@ discovered_at: "2026-07-09T12:20:00Z"
{+updated_at: null+}
@@ -21,0 +23 @@ entities: [trend:joomla-extension-file-upload-rce-wave]
{+techniques: [T1190, T1505.003]+}
@@ -29 +31 @@ cves:
    status: [exploited, [-patch-available]-]{+patch-available, cisa-kev]+}
@@ -50 +51,0 @@ confidence: high
[-update_of: null-]
@@ -55 +56,3 @@ org_triage: null
classification:
  [-null-]{+reliability: B+}
{+  credibility: 2+}
@@ -60 +62,0 @@ actions:
[-  - "At the web-server layer, deny PHP execution inside upload-only directories (nginx location block / Apache php_admin_flag engine off on images/ and media/ subpaths) regardless of vendor patch status — this closes the whole recurring bug class, not one component."-]
@@ -61,0 +64,12 @@ actions:
{+updates:+}
{+  - at: "2026-12-13T14:33:23Z"+}
{+    run_id: 2026-12-13T1406Z-audit+}
{+    type: update+}
{+    internal: true+}
{+    summary: >+}
{+      CISA lists CVE-2026-56291 in its Known Exploited Vulnerabilities catalog, which the CVE status now+}
{+      records. The entry also gains its Admiralty rating and its ATT&CK mapping (exploitation of the+}
{+      public-facing upload handler, web shell), a note on earlier coverage was cut from the analysis, the+}
{+      takeaway became its own paragraph, and the action on denying PHP execution in upload directories was+}
{+      dropped because the takeaway already carries it.+}
{+    fields: [actions, body, classification, cves, techniques]+}
@@ -69 +83,3 @@ This was a genuine zero-day: it surfaced when a mySites.guru customer brought in
… CK (CVE-2026-56290), both added to CISA KEV on 7 July[-and both covered by this pipeline on 2026-07-08-] — and all three were surfaced by the same research …

**Defender takeaway:** patch Balbooa Forms to ≥2.4.1 now, treat prior-version installs as possibly compromised, and structurally deny PHP execution in upload directories and inventory every extension that accepts anonymous file uploads — the KEV-listed predecessors show this class is being weaponised at scale, not opportunistically.

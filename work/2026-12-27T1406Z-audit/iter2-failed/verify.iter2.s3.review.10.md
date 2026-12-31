# review entries/2026-07-10/cve-2026-48939-icagenda-joomla-unauth-file-upload-rce-kev.md against 2fa6ea32897234577429083bac346b7f1c0f298b for 2026-12-27T1406Z-audit: current state and every change whole; collapsed: sources 2/3, evidence 1/2, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-48939 — iCagenda for Joomla: unauthenticated file-upload-to-RCE, exploited as a zero-day, added to CISA KEV (CVSS 4.0 10.0)"
    5  headline: "Actively exploited unauthenticated file upload in the iCagenda Joomla extension gives RCE on Joomla 6"
    6  summary: >
    7    CISA lists CVE-2026-48939 as exploited. The flaw in iCagenda, a Joomla events extension, lets an unauthenticated
    8    visitor upload a PHP web shell through the public event form. On Joomla 6 this gives remote code execution, and the
    9    access-control bypass affects every Joomla version. It was exploited before a patch existed. A second flaw,
   10    CVE-2026-154499, lets anyone who holds a stored password hash log in as that user. Update to iCagenda 4.0.19 on
   11    Joomla 4 to 6 or PRO 3.9.18 on Joomla 3, and hunt for compromise from before the update.
   12  discovered_at: "2026-07-10T20:34:32Z"
   13  updated_at: "2026-12-27T15:22:50Z"
   14  event_date: "2026-07-10"
   15  run_id: 2026-07-10T2009Z-intel
   16  priority: high
   17  immediate_action: null
   18  tags: [vulnerabilities, rce, actively-exploited, pre-auth, zero-day, cisa-kev, poc-public, patch-available]
   19  regions: [global, europe]
   20  sectors: [public-sector, technology]
   21  entities: [trend:joomla-extension-file-upload-rce-wave]
   22  techniques: [T1190, T1505.003]
   23  affected_products: ["JoomliC iCagenda"]
   24  cves:
   25    - id: CVE-2026-48939
   26      cvss: "10.0"
   27      epss: null
   28      type: rce
   29      vector: zero-click
   30      auth: pre-auth
   31      status: [exploited, cisa-kev, poc-public, patch-available]
   32      affected: "3.2.1–3.9.14 and 4.0.0–4.0.7"
   33      fixed: "3.9.15 (legacy) / 4.0.8 (current)"
   34    - id: CVE-2026-154499
   35      cvss: "9.2"
   36      epss: null
   37      type: auth-bypass
   38      vector: zero-click
   39      auth: pre-auth
   40      status: [patch-available]
   41      affected: "3.2.0 to 4.0.18, with the Autologin plugin the installer enables"
   42      fixed: "4.0.19 (Joomla 4 to 6) / PRO 3.9.18 (Joomla 3)"
   43  sources:
        … 1 sources record(s) unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, lines 44-47
   48    - url: "https://mysites.guru/blog/icagenda-4-0-19-security-release/"
   49      publisher: "mySites.guru"
   50      date: "2026-12-22"
   51      role: corroborating
        … 1 sources record(s) unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, lines 52-55
   56  closed_sources: []
   57  evidence:
   58    - quote: "iCagenda did not maintain its own allow-list of permitted extensions on this path, did not block `.php`, and did not check that the file was the image type it said it was."
   59      publisher: "mySites.guru"
        … 1 evidence record(s) unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, lines 60-61
   62  verification: multi-source
   63  sourcing_note: "mySites.guru discovered and reproduced the file upload flaw, and CISA confirms its exploitation. The second flaw rests on mySites.guru's reading of the vendor's release and the CVE record."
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
   74    - "Update iCagenda to 4.0.19 on Joomla 4 to 6, or to PRO 3.9.18 on Joomla 3 (the free 3.9 edition has no fixed release), on every site now; unpublishing the component does not protect it — the submit endpoint and any uploaded files stay reachable."
   75    - "On Joomla 6 sites assume pre-patch compromise: hunt for any file that should not exist under images/icagenda/frontend/attachments/ (a .php file there is a web shell until proven otherwise), and if found, treat the whole site as compromised and rotate Joomla secrets."
   76    - "On Joomla 2.5–5 sites, check the event-submission queue for anonymously-created unapproved events as a sign the access bypass was used."
   77  updates:
   78    - at: "2026-12-27T15:22:50Z"
   79      run_id: 2026-12-27T1406Z-audit
   80      type: update
   81      summary: >
   82        iCagenda 4.0.19 and PRO 3.9.18 (22 December 2026) fix CVE-2026-154499: the Autologin plugin accepted
   83        a stored password hash as a login. The builds that fixed the exploited file upload are no longer
   84        enough.
   85      fields: [actions, body, cves, evidence, headline, sources, sourcing_note, summary]
   86  migrated_from: null
   87  ---
   88  
   89  iCagenda's frontend "Submit an Event" form processed uploaded attachments by keeping the visitor-supplied file extension and writing the file straight to `images/icagenda/frontend/attachments/` under the web root, with no extension allow-list and no content-type check ([mySites.guru, 2026-06-15](https://mysites.guru/blog/icagenda-zero-day-file-upload-rce/)). Crucially, the "who may submit an event" access check was applied only in the *view* that decides whether to draw the form, never in the *controller* that processed the submission — so an attacker harvested a form token from any public iCagenda page and POSTed directly to the processing endpoint, bypassing the "Registered users only" setting entirely with no account. On Joomla 6 the uploaded `.php` file is web-served and executes, giving unauthenticated remote code execution; on Joomla 2.5 through 5, core upload filtering blocks the shell, but the same authorization bypass still lets an anonymous visitor create unapproved events ([mySites.guru, 2026-06-15](https://mysites.guru/blog/icagenda-zero-day-file-upload-rce/)). CISA's dated alert confirms this as one of exactly two KEV additions on 2026-07-10 ([CISA, 2026-07-10](https://www.cisa.gov/news-events/alerts/2026/07/10/cisa-adds-two-known-exploited-vulnerabilities-catalog)).
   90  
   91  The other addition is an upload flaw of the same kind in Balbooa Forms, also a Joomla extension ([CISA, 2026-07-10](https://www.cisa.gov/news-events/alerts/2026/07/10/cisa-adds-two-known-exploited-vulnerabilities-catalog)), so check every third-party extension of a Joomla site.
   92  
   93  **Defender takeaway:** the reachable primary detection is in web/application access logs — an anonymous-session POST to the com_icagenda submission endpoint followed almost immediately by a GET fetching a `.php` path under the attachments directory is the exploitation sequence; file-integrity monitoring on upload directories that flags any newly-created executable-extension file is the durable, tool-independent signal. **Triage:** on a patched instance (4.0.8/3.9.15) the upload runs through Joomla's `MediaHelper` allow-list, so legitimate event submissions can only ever attach non-executable types (images, PDFs, documents) — any `.php` (or double-extension such as `.php.jpg`) file under `images/icagenda/frontend/attachments/` is not something a legitimate submission can produce and is the clean discriminator once that directory's baseline is known. Because exploitation predates the fix, patching stops the next attempt but does not remediate a shell dropped earlier — Joomla 6 sites must be checked regardless of current version.
   94  
   95  ## Update — 2026-12-27T15:22:50Z
   96  
   97  Versions 4.0.8 and 3.9.15 close the exploited file upload but not a newer flaw. Until iCagenda 4.0.19 and PRO 3.9.18, both released on 22 December 2026, the Autologin plugin accepted a username and the stored password hash as a login, so anyone with a hash from an old backup, a database dump or an SQL injection could sign in as that user, administrators included ([mySites.guru, 2026-12-22](https://mysites.guru/blog/icagenda-4-0-19-security-release/)). The installer switches the plugin on. PRO 3.9.18 also fixes an SQL injection in the registration form of the 3.x line, which a visitor without an account can reach. The free edition for Joomla 3 gets no fix, so move those sites to PRO or to a newer Joomla.

## This fire's changes, word by word (git diff -U0 --word-diff=plain 2fa6ea32897234577429083bac346b7f1c0f298b: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -5 +5 @@ title: "CVE-2026-48939 — iCagenda for Joomla: unauthenticated file-upload-to-R
headline: [-"CISA KEV-lists an actively-exploited unauth RCE-]{+"Actively exploited unauthenticated file upload+} in the iCagenda Joomla extension [-—-]{+gives+} RCE [-hits-]{+on+} Joomla [-6, auth bypass hits all versions"-]{+6"+}
@@ -7,7 +7,5 @@ summary: >
  CISA [-added-]{+lists+} CVE-2026-48939 [-to its Known Exploited Vulnerabilities catalog on 2026-07-10.-]{+as exploited.+} The flaw in iCagenda, a[-widely deployed-] Joomla [-events/calendar-]{+events+} extension, lets an unauthenticated
  visitor upload a PHP web shell through the public [-event-submission form; on-]{+event form. On+} Joomla 6 this [-yields-]{+gives+} remote code execution, and the[-underlying-]
  access-control bypass affects every Joomla version. It was exploited[-in the wild-] before a patch existed. [-Any Joomla site running-]{+A second flaw,+}
{+  CVE-2026-154499, lets anyone who holds a stored password hash log in as that user. Update to+} iCagenda [-≤ 4.0.7 (or ≤ 3.9.14-]{+4.0.19+} on
  [-the legacy branch)-]
[-  must update now-]{+Joomla 4 to 6 or PRO 3.9.18 on Joomla 3,+} and hunt for[-pre-patch-] compromise [-— relevant to-]{+from before+} the [-many Swiss and European municipal-]
[-  and public-sector sites built on Joomla.-]{+update.+}
@@ -14,0 +13 @@ discovered_at: "2026-07-10T20:34:32Z"
{+updated_at: "2026-12-27T15:22:50Z"+}
@@ -34,0 +34,9 @@ cves:
  {+- id: CVE-2026-154499+}
{+    cvss: "9.2"+}
{+    epss: null+}
{+    type: auth-bypass+}
{+    vector: zero-click+}
{+    auth: pre-auth+}
{+    status: [patch-available]+}
{+    affected: "3.2.0 to 4.0.18, with the Autologin plugin the installer enables"+}
{+    fixed: "4.0.19 (Joomla 4 to 6) / PRO 3.9.18 (Joomla 3)"+}
@@ -39,0 +48,4 @@ sources:
  {+- url: "https://mysites.guru/blog/icagenda-4-0-19-security-release/"+}
{+    publisher: "mySites.guru"+}
{+    date: "2026-12-22"+}
{+    role: corroborating+}
@@ -46 +58 @@ evidence:
… block `.php`, and did not check that the file was[-actually-] the image type it [-claimed to be."-]{+said it was."+}
@@ -51 +63 @@ verification: multi-source
sourcing_note: [-"Original discovery, reproduction-]{+"mySites.guru discovered+} and [-technical write-up by mySites.guru (the researcher who received-]{+reproduced+} the [-exploited client's access log-]{+file upload flaw,+} and[-reported it to the vendor);-] CISA[-KEV listing on 2026-07-10 independently-] confirms [-in-the-wild-]{+its+} exploitation. [-Vendor patch shipped 2026-06-15/16; CVE published by-]{+The second flaw rests on mySites.guru's reading of+} the [-Joomla security team 2026-06-20."-]{+vendor's release and the CVE record."+}
@@ -53 +64,0 @@ confidence: high
[-update_of: null-]
@@ -63 +74 @@ actions:
  - "Update iCagenda to [-≥ 4.0.8 (current branch)-]{+4.0.19 on Joomla 4 to 6,+} or [-≥ 3.9.15 (legacy branch)-]{+to PRO 3.9.18+} on[-every-] Joomla {+3 (the free 3.9 edition has no fixed release), on every+} site now; unpublishing the component does not protect it — …
@@ -65,0 +77,9 @@ actions:
{+updates:+}
{+  - at: "2026-12-27T15:22:50Z"+}
{+    run_id: 2026-12-27T1406Z-audit+}
{+    type: update+}
{+    summary: >+}
{+      iCagenda 4.0.19 and PRO 3.9.18 (22 December 2026) fix CVE-2026-154499: the Autologin plugin accepted+}
{+      a stored password hash as a login. The builds that fixed the exploited file upload are no longer+}
{+      enough.+}
{+    fields: [actions, body, cves, evidence, headline, sources, sourcing_note, summary]+}
@@ -71 +91 @@ iCagenda's frontend "Submit an Event" form processed uploaded attachments by kee
[-This-]{+The other addition+} is {+an upload flaw of+} the [-fourth-]{+same kind in Balbooa Forms, also a+} Joomla {+extension ([CISA, 2026-07-10](https://www.cisa.gov/news-events/alerts/2026/07/10/cisa-adds-two-known-exploited-vulnerabilities-catalog)), so check every+} third-party extension [-in roughly a month to ship the same unauthenticated-upload-to-RCE shape surfaced by the same researcher, after the SP Page Builder, Page Builder CK and Balbooa Forms cluster —-]{+of+} a[-recurring third-party-extension exposure for the-] Joomla [-estates common across Swiss and European municipal and public-sector web infrastructure.-]{+site.+}
@@ -73,0 +94,4 @@ This is the fourth Joomla third-party extension in roughly a month to ship the s

{+## Update — 2026-12-27T15:22:50Z+}

{+Versions 4.0.8 and 3.9.15 close the exploited file upload but not a … (115 words, whole in the current state above) … fix, so move those sites to PRO or to a newer Joomla.+}

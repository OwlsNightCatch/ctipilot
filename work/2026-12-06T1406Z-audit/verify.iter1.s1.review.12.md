# review entries/2026-12-02/vbulletin2shell-cve-2026-137330-unauthenticated-one-request.md against 08fbd88231e9971af78932bea5c00a5e5298f9f9 for 2026-12-06T1406Z-audit: current state and every change whole; collapsed: updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "vBulletin2Shell (CVE-2026-137330): unauthenticated one-request RCE in vBulletin before Patch Level 1 of 6.2.2, 6.2.3 and 6.2.4, CVSS 9.3, public PoC"
    5  headline: "vBulletin: one unauthenticated POST gives RCE, PoC public; install Patch Level 1 or block the route"
    6  summary: >
    7    Researcher Duarte Santos disclosed vBulletin2Shell, a PHP object injection in vBulletin's contententry_editor render route that lets a visitor who is not logged in run operating system commands as the web server user with one POST request, and VulnCheck's advisory for CVE-2026-137330 (CVSS 4.0 9.3) is dated 2026-12-02. The write-up carries a one-request proof of concept. The fixes are Patch Level 1 builds for 6.2.2, 6.2.3 and 6.2.4, released on 2026-11-19 in a vendor note that does not name this flaw, vBulletin Cloud is patched by the vendor. VulnCheck's advisory page lists the CVE in VulnCheck KEV, its catalogue of exploited vulnerabilities, without naming an exploitation report, and CISA's catalogue of 2026-12-04 does not list it.
    8  discovered_at: "2026-12-02T18:58:42Z"
    9  updated_at: "2026-12-06T14:56:58Z"
   10  event_date: "2026-12-01"
   11  run_id: 2026-12-02T1823Z-intel
   12  priority: notable
   13  immediate_action: null
   14  tags: [vulnerabilities, rce, pre-auth, poc-public, patch-available]
   15  regions: [global]
   16  sectors: []
   17  entities: ["product:vbulletin", "trend:vbulletin2shell-cve-2026-137330"]
   18  techniques: [T1190, T1059, T1552.001]
   19  affected_products: ["vBulletin"]
   20  cves:
   21    - id: CVE-2026-137330
   22      cvss: "9.3"
   23      epss: null
   24      type: deserialization
   25      vector: zero-click
   26      auth: pre-auth
   27      status: [poc-public, patch-available]
   28      affected: "vBulletin before 6.2.2 Patch Level 1, 6.2.3 before Patch Level 1, 6.2.4 before Patch Level 1"
   29      fixed: "Patch Level 1 for 6.2.2, 6.2.3 and 6.2.4; older versions upgrade to 6.2.4 Patch Level 1"
   30  sources:
   31    - url: "https://duartecsantos.github.io/posts/vbulletin2shell/"
   32      publisher: "Duarte Santos (vBulletin2Shell write-up)"
   33      date: "2026-12-01"
   34      role: primary
   35    - url: "https://forum.vbulletin.com/forum/vbulletin-announcements/vbulletin-announcements_aa/4513670-security-patch-released-for-self-hosted-vbulletin-6-2-4-6-2-3-and-6-2-2"
   36      publisher: "vBulletin (patch announcement for self-hosted 6.2.4, 6.2.3 and 6.2.2)"
   37      date: "2026-11-19"
   38      role: corroborating
   39    - url: "https://www.vulncheck.com/advisories/vbulletin-before-6.2.2-patch-level-1-6.2.3-patch-level-1-and-6.2.4-patch-level-1-unauthenticated-rce-via-php-object-injection-vbulletin2shell"
   40      publisher: "VulnCheck (advisory for CVE-2026-137330)"
   41      date: "2026-12-02"
   42      role: corroborating
   43    - url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
   44      publisher: "CISA KEV catalogue (release 2026.12.04)"
   45      date: "2026-12-04"
   46      role: corroborating
   47  closed_sources: []
   48  evidence: []
   49  verification: single-source
   50  sourcing_note: >-
   51    Duarte Santos's write-up of 2026-12-01 is the only source for the mechanism, proof of concept and
   52    mitigation, VulnCheck's advisory restates it, and the vendor's patch note of 2026-11-19 confirms
   53    the fixed builds without describing the code-execution flaw. VulnCheck's page lists the CVE in
   54    VulnCheck KEV without naming an exploitation report, and CISA's catalogue of 2026-12-04 does not
   55    list it, so exploitation stays unconfirmed.
   56  confidence: medium
   57  references: ["2026-07-28/cve-2026-61511-vbulletin-preauth-rce-public-exploit"]
   58  deep_dive: false
   59  deep_dive_category: null
   60  org_triage: null
   61  classification:
   62    reliability: B
   63    credibility: 2
   64  watchlist_hit: false
   65  actions:
   66    - "Install vBulletin Patch Level 1 for 6.2.2, 6.2.3 or 6.2.4 (upgrade older forums to 6.2.4 Patch Level 1) on every self-hosted forum, and until then block POST requests to /ajax/render/contententry_editor, including the routestring form, at the WAF, because one unauthenticated request with a public proof of concept runs OS commands."
   67  updates:
   68    - at: "2026-12-06T14:56:58Z"
   69      run_id: 2026-12-06T1406Z-audit
   70      type: update
   71      summary: >
   72        VulnCheck's advisory page now lists CVE-2026-137330 in VulnCheck KEV without naming an exploitation
   73        report, while CISA's catalogue of 2026-12-04 does not list it, so the entry no longer says that no
   74        source states exploitation.
   75      fields: [body, sources, sourcing_note, summary]
   76  migrated_from: null
   77  ---
   78  
   79  Researcher Duarte Santos disclosed vBulletin2Shell, an unauthenticated remote code execution in the vBulletin forum software: a visitor who is not logged in sends one POST request and the server runs any PHP function or operating system command they choose as the web server user, with the output returned in the same response ([Duarte Santos, 2026-12-01](https://duartecsantos.github.io/posts/vbulletin2shell/)). VulnCheck's advisory for CVE-2026-137330 scores it CVSS 4.0 9.3 and places it in BBCode attachment settings parsed through the contententry_editor render endpoint ([VulnCheck, 2026-12-02](https://www.vulncheck.com/advisories/vbulletin-before-6.2.2-patch-level-1-6.2.3-patch-level-1-and-6.2.4-patch-level-1-unauthenticated-rce-via-php-object-injection-vbulletin2shell)). VulnCheck's page lists the CVE in VulnCheck KEV without naming an exploitation report, and CISA's catalogue does not list it ([VulnCheck, 2026-12-02](https://www.vulncheck.com/advisories/vbulletin-before-6.2.2-patch-level-1-6.2.3-patch-level-1-and-6.2.4-patch-level-1-unauthenticated-rce-via-php-object-injection-vbulletin2shell); [CISA KEV, 2026-12-04](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json)).
   80  
   81  The root cause is PHP object injection (CWE-502): guests can render almost any template through the endpoint, and a value from the request reaches unserialize() with no class restriction ([Duarte Santos, 2026-12-01](https://duartecsantos.github.io/posts/vbulletin2shell/)). Classes that ship with vBulletin then turn the injected object into code execution, and the command output comes back base64-encoded inside an Undefined constant error in the JSON response ([Duarte Santos, 2026-12-01](https://duartecsantos.github.io/posts/vbulletin2shell/)). The web server user can read the forum's configuration file, and through it the database: private messages, email addresses and password hashes ([Duarte Santos, 2026-12-01](https://duartecsantos.github.io/posts/vbulletin2shell/)). The write-up includes a one-request curl proof of concept and says its research found six more vulnerabilities: CVE-2026-137328 and CVE-2026-137329, patched on 19 November, and four redacted until fixed ([Duarte Santos, 2026-12-01](https://duartecsantos.github.io/posts/vbulletin2shell/)).
   82  
   83  The fixed builds are Patch Level 1 for 6.2.2, 6.2.3 and 6.2.4, downloaded from the vendor's members area, and the patch makes unserialize() refuse all objects; on an older version the write-up says to upgrade to 6.2.4 Patch Level 1, and vBulletin Cloud is patched by the vendor ([Duarte Santos, 2026-12-01](https://duartecsantos.github.io/posts/vbulletin2shell/)). vBulletin's patch note of 2026-11-19 lists the same three builds but describes the release only as resolving search and private messaging API issues, without naming this flaw ([vBulletin, 2026-11-19](https://forum.vbulletin.com/forum/vbulletin-announcements/vbulletin-announcements_aa/4513670-security-patch-released-for-self-hosted-vbulletin-6-2-4-6-2-3-and-6-2-2)). If patching has to wait, the write-up advises a WAF block of POST requests to /ajax/render/contententry_editor, including the same route passed as a routestring parameter in the query string and the body ([Duarte Santos, 2026-12-01](https://duartecsantos.github.io/posts/vbulletin2shell/)).
   84  
   85  **Exposure:** self-hosted vBulletin before Patch Level 1 of 6.2.2, 6.2.3 or 6.2.4, or any older version; vBulletin Cloud needs no action ([Duarte Santos, 2026-12-01](https://duartecsantos.github.io/posts/vbulletin2shell/)). The generator meta tag in the forum's home page source shows the version but not the patch level, so a version read cannot show whether the patch is installed ([Duarte Santos, 2026-12-01](https://duartecsantos.github.io/posts/vbulletin2shell/)).
   86  
   87  **Detection:** the proof of concept carries its payload in the POST body, so web access logs show only an unauthenticated POST to /ajax/render/contententry_editor, or to a routestring parameter naming it, while WAF, reverse-proxy or full-request logging is needed to see an [ATTACH=CONFIG] tag and a serialized object in the body and, in the JSON response, an Undefined constant error with a long base64 string ([Duarte Santos, 2026-12-01](https://duartecsantos.github.io/posts/vbulletin2shell/)). On the server, a shell or other child process spawned by the web server or PHP worker is the matching host signal.
   88  
   89  **Defender takeaway:** install Patch Level 1 now, since one unauthenticated request with a public proof of concept gives command execution and database access, and block the route at the WAF where that waits ([Duarte Santos, 2026-12-01](https://duartecsantos.github.io/posts/vbulletin2shell/)). Where logs show an unauthenticated POST to the route that carried an attachment-settings payload before patching, treat the database credentials in the configuration file as exposed.
   90  
   91  ## Update — 2026-12-06T14:56:58Z
   92  
   93  VulnCheck's advisory page for CVE-2026-137330 lists the flaw in VulnCheck KEV, VulnCheck's catalogue of known exploited vulnerabilities, but names no exploitation report and shows no date for the listing ([VulnCheck, 2026-12-02](https://www.vulncheck.com/advisories/vbulletin-before-6.2.2-patch-level-1-6.2.3-patch-level-1-and-6.2.4-patch-level-1-unauthenticated-rce-via-php-object-injection-vbulletin2shell)). CISA's catalogue, release of 2026-12-04, does not list it, so exploitation is signalled but unconfirmed ([CISA KEV, 2026-12-04](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 08fbd88231e9971af78932bea5c00a5e5298f9f9: removed [-...-], added {+...+}, @@ gives the line numbers)

@@ -7 +7 @@ summary: >
  Researcher Duarte Santos disclosed vBulletin2Shell, a PHP object injection in vBulletin's contententry_editor render route that lets a visitor who is not logged in run operating system commands as the web server user with one POST request, and VulnCheck's advisory for CVE-2026-137330 (CVSS 4.0 9.3) is dated 2026-12-02. The write-up carries a one-request proof of concept. The fixes are Patch Level 1 builds for 6.2.2, 6.2.3 and 6.2.4, released on 2026-11-19 in a vendor note that does not name this flaw, vBulletin Cloud is patched by the [-vendor,-]{+vendor. VulnCheck's advisory page lists the CVE in VulnCheck KEV, its catalogue of exploited vulnerabilities, without naming an exploitation report,+} and [-neither source states exploitation.-]{+CISA's catalogue of 2026-12-04 does not list it.+}
@@ -9 +9 @@ discovered_at: "2026-12-02T18:58:42Z"
updated_at: [-null-]{+"2026-12-06T14:56:58Z"+}
@@ -42,0 +43,4 @@ sources:
  {+- url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"+}
{+    publisher: "CISA KEV catalogue (release 2026.12.04)"+}
{+    date: "2026-12-04"+}
{+    role: corroborating+}
@@ -46,2 +50,6 @@ verification: single-source
sourcing_note: [->-]{+>-+}
  Duarte [-Santos-]{+Santos's write-up of 2026-12-01+} is the[-discoverer and the-] only source for the mechanism,[-the-] proof of concept and
  [-the mitigation;-]{+mitigation,+} VulnCheck's advisory restates [-the flaw, the score-]{+it,+} and the[-affected builds from the same disclosure, so the sourcing is one assessor. The-] vendor's patch note of 2026-11-19 confirms
  the [-three Patch Level 1 builds and the upgrade advice for older versions but describes the release only as resolving search and private messaging API issues, so that these-]{+fixed+} builds [-fix-]{+without describing+} the code-execution [-flaw rests on the write-up and on-]{+flaw.+} VulnCheck's [-affected range. The write-up dates its public disclosure 1 December 2026, and VulnCheck's advisory dates-]{+page lists+} the CVE [-2 December 2026. Neither source states exploitation.-]{+in+}
{+  VulnCheck KEV without naming an exploitation report, and CISA's catalogue of 2026-12-04 does not+}
{+  list it, so exploitation stays unconfirmed.+}
@@ -59 +67,9 @@ actions:
updates:
  [-[]-]{+- at: "2026-12-06T14:56:58Z"+}
{+    run_id: 2026-12-06T1406Z-audit+}
{+    type: update+}
{+    summary: >+}
{+      VulnCheck's advisory page now lists CVE-2026-137330 in VulnCheck KEV without naming an exploitation+}
{+      report, while CISA's catalogue of 2026-12-04 does not list it, so the entry no longer says that no+}
{+      source states exploitation.+}
{+    fields: [body, sources, sourcing_note, summary]+}
@@ -63 +79 @@ migrated_from: null
Researcher Duarte Santos disclosed vBulletin2Shell, an unauthenticated remote code execution in the vBulletin forum software: a visitor who is not logged in sends one POST request and the server runs any PHP function or operating system command they choose as the web server user, with the output returned in the same response ([Duarte Santos, 2026-12-01](https://duartecsantos.github.io/posts/vbulletin2shell/)). VulnCheck's advisory for CVE-2026-137330 scores it CVSS 4.0 9.3[-(network, no privileges, no user interaction)-] and places it in BBCode attachment settings parsed through the contententry_editor render endpoint ([VulnCheck, 2026-12-02](https://www.vulncheck.com/advisories/vbulletin-before-6.2.2-patch-level-1-6.2.3-patch-level-1-and-6.2.4-patch-level-1-unauthenticated-rce-via-php-object-injection-vbulletin2shell)). {+VulnCheck's page lists the CVE in VulnCheck KEV without naming an exploitation report, and CISA's catalogue does not list it ([VulnCheck, 2026-12-02](https://www.vulncheck.com/advisories/vbulletin-before-6.2.2-patch-level-1-6.2.3-patch-level-1-and-6.2.4-patch-level-1-unauthenticated-rce-via-php-object-injection-vbulletin2shell); [CISA KEV, 2026-12-04](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json)).+}
@@ -67 +83 @@ The root cause is PHP object injection (CWE-502): guests can render almost any t
The fixed builds are Patch Level 1 for 6.2.2, 6.2.3 and 6.2.4, downloaded from the vendor's members area, and the patch makes unserialize() refuse all objects; on an older version the write-up says to upgrade to 6.2.4 Patch Level 1, and vBulletin Cloud is patched by the vendor ([Duarte Santos, 2026-12-01](https://duartecsantos.github.io/posts/vbulletin2shell/)). vBulletin's patch note of 2026-11-19 lists the same three builds but describes the release only as resolving search and private messaging API [-issues that could expose extraneous user information,-]{+issues,+} without naming this flaw ([vBulletin, 2026-11-19](https://forum.vbulletin.com/forum/vbulletin-announcements/vbulletin-announcements_aa/4513670-security-patch-released-for-self-hosted-vbulletin-6-2-4-6-2-3-and-6-2-2)). If patching has to wait, the write-up advises a WAF block of POST requests to /ajax/render/contententry_editor, including the same route passed as a routestring parameter in the query string and the body ([Duarte Santos, 2026-12-01](https://duartecsantos.github.io/posts/vbulletin2shell/)).
@@ -71 +87 @@ The fixed builds are Patch Level 1 for 6.2.2, 6.2.3 and 6.2.4, downloaded from t
**Detection:** the proof of concept carries its payload in the POST body, so web access logs show only an unauthenticated POST to /ajax/render/contententry_editor, or to a routestring parameter naming it, while WAF, reverse-proxy or full-request logging is needed to see an [ATTACH=CONFIG] tag and a serialized object in the body and, in the JSON response, an Undefined constant error with a long base64 [-string, all of which follow from the mechanism the write-up describes-]{+string+} ([Duarte Santos, 2026-12-01](https://duartecsantos.github.io/posts/vbulletin2shell/)). On the server, a shell or other child process spawned by the web server or PHP worker is the matching host signal.
@@ -73,0 +90,4 @@ The fixed builds are Patch Level 1 for 6.2.2, 6.2.3 and 6.2.4, downloaded from t

{+## Update — 2026-12-06T14:56:58Z+}

{+VulnCheck's advisory page for CVE-2026-137330 lists the flaw in VulnCheck KEV, VulnCheck's catalogue of known exploited vulnerabilities, but names no exploitation report and shows no date for the listing ([VulnCheck, 2026-12-02](https://www.vulncheck.com/advisories/vbulletin-before-6.2.2-patch-level-1-6.2.3-patch-level-1-and-6.2.4-patch-level-1-unauthenticated-rce-via-php-object-injection-vbulletin2shell)). CISA's catalogue, release of 2026-12-04, does not list it, so exploitation is signalled but unconfirmed ([CISA KEV, 2026-12-04](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json)).+}

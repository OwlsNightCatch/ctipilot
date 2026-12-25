# review entries/2026-12-24/cve-2026-125615-and-cve-2026-144980-movable-type-os-command.md against c80cf156a4ec483829dbef5fd9e43e07bc09268c for 2026-12-25T0355Z-intel: current state and every change whole; collapsed: sources 9/9, evidence 3/4, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-125615, CVE-2026-139968 and CVE-2026-144980, Movable Type: command injection, code execution and Data API exposure"
    5  headline: "Attackers are exploiting three Movable Type flaws; two may let unauthenticated attackers run code or commands"
    6  summary: >
    7    Six Apart says it has observed attacks on three Movable Type flaws: CVE-2026-125615, an unauthenticated OS
    8    command injection in the mt-wizard.cgi installer; CVE-2026-144980, through which hidden data could be
    9    retrieved via Data API list endpoints; and, as Six Apart added on 24 December, CVE-2026-139968, through which an
   10    unauthenticated attacker may execute Perl code. CISA added the first two to its exploited list on
   11    2026-12-23. Upgrade to 9.3.3, 9.0.13 or 8.8.9 (Premium 2.21); until you can, delete mt-wizard.cgi and
   12    restrict the Data API and mt.cgi.
   13  discovered_at: "2026-12-24T04:33:33Z"
   14  updated_at: "2026-12-25T04:28:47Z"
   15  event_date: "2026-12-22"
   16  run_id: 2026-12-24T0355Z-intel
   17  priority: notable
   18  immediate_action: null
   19  tags: [vulnerabilities, rce, info-disclosure, sqli, actively-exploited, cisa-kev, pre-auth, patch-available]
   20  regions: [global]
   21  sectors: [technology]
   22  entities: [product:movable-type]
   23  techniques: [T1190, T1059]
   24  affected_products: ["Six Apart Movable Type", "Six Apart Movable Type Premium", "Alfasado PowerCMS"]
   25  cves:
   26    - id: CVE-2026-125615
   27      cvss: "9.8"
   28      epss: null
   29      type: rce
   30      vector: zero-click
   31      auth: pre-auth
   32      status: [exploited, cisa-kev, patch-available]
   33      affected: "9.3.1, 9.0.11, 8.8.7 and Premium 2.19 and earlier; end-of-life 3.3 and later"
   34      fixed: "9.3.2, 9.0.12, 8.8.8; Premium 2.20"
   35    - id: CVE-2026-144980
   36      cvss: "7.5"
   37      epss: null
   38      type: info-disclosure
   39      vector: zero-click
   40      auth: pre-auth
   41      status: [exploited, cisa-kev, patch-available]
   42      affected: "9.3.2, 9.0.12, 8.8.8 and Premium 2.20 and earlier; end-of-life 5.1 and later"
   43      fixed: "9.3.3, 9.0.13, 8.8.9; Premium 2.21"
   44    - id: CVE-2026-139968
   45      cvss: "9.8"
   46      epss: null
   47      type: rce
   48      vector: zero-click
   49      auth: pre-auth
   50      status: [exploited, patch-available]
   51      affected: "9.3.2, 9.0.12, 8.8.8 and Premium 2.20 and earlier; end-of-life 5.1 and later"
   52      fixed: "9.3.3, 9.0.13, 8.8.9; Premium 2.21"
   53    - id: CVE-2026-154040
   54      cvss: "7.3"
   55      epss: null
   56      type: sqli
   57      vector: zero-click
   58      auth: pre-auth
   59      status: [patch-available]
   60      affected: "9.3.2, 9.0.12, 8.8.8 and Premium 2.20 and earlier; end-of-life 5.1 and later"
   61      fixed: "9.3.3, 9.0.13, 8.8.9; Premium 2.21"
   62    - id: CVE-2026-150519
   63      cvss: "5.3"
   64      epss: null
   65      type: logic-flaw
   66      vector: zero-click
   67      auth: pre-auth
   68      status: [patch-available]
   69      affected: "9.3.2, 9.0.12, 8.8.8 and Premium 2.20 and earlier; end-of-life 5.1 and later"
   70      fixed: "9.3.3, 9.0.13, 8.8.9; Premium 2.21"
   71  sources:
        … 9 sources record(s) unchanged since c80cf156a4ec483829dbef5fd9e43e07bc09268c, lines 72-107
  108  closed_sources: []
  109  evidence:
  110    - quote: "The developer states that attacks exploiting CVE-2026-139968 and CVE-2026-144980 have been observed."
  111      publisher: "JVN"
        … 3 evidence record(s) unchanged since c80cf156a4ec483829dbef5fd9e43e07bc09268c, lines 112-117
  118  verification: multi-source
  119  sourcing_note: null
  120  confidence: high
  121  references: []
  122  deep_dive: false
  123  deep_dive_category: null
  124  org_triage: null
  125  classification:
  126    reliability: A
  127    credibility: 1
  128  watchlist_hit: false
  129  actions:
  130    - "Upgrade every self-hosted Movable Type to 9.3.3, 9.0.13, 8.8.9 or Premium 2.21; where that cannot happen today, delete mt-wizard.cgi and disable or IP-restrict mt-data-api.cgi and mt.cgi. On self-hosted PowerCMS, delete mt-wizard.cgi."
  131    - "Search web access logs for suspicious requests to mt-wizard.cgi and mt-data-api.cgi; treat a successful mt-wizard.cgi request, or a suspicious Data API request, made while the host was unpatched as possible code or command execution and check for new files and processes under the web server account."
  132  updates:
  133    - at: "2026-12-25T04:28:47Z"
  134      run_id: 2026-12-25T0355Z-intel
  135      type: update
  136      summary: >
  137        Attacks on CVE-2026-139968, through which an unauthenticated attacker may execute Perl code, were
  138        reported on 24 December, so attacks are now reported on three of the Movable Type flaws; upgrade to
  139        the fixed releases as before.
  140      fields: [actions, body, cves, evidence, headline, summary, title]
  141  migrated_from: null
  142  ---
  143  
  144  Six Apart's Movable Type content management system has three flaws the vendor says are being attacked, and [CISA added two of them to its exploited list on 2026-12-23](https://www.cisa.gov/news-events/alerts/2026/12/23/cisa-adds-four-known-exploited-vulnerabilities-catalog). CVE-2026-125615 is an OS command injection in the installation wizard, mt-wizard.cgi, fixed on 2026-12-01: a malicious or malformed request could run arbitrary operating-system commands ([Six Apart, 2026-12-01](https://movabletype.org/news/2026/12/mt-932-released.html)), without login, and the developer states attacks have been observed ([JVN, 2026-12-01](https://jvn.jp/en/jp/JVN73624238/); CVSS 3.0 9.8). CVE-2026-144980 could let hidden information be retrieved through Data API list endpoints ([Six Apart, 2026-12-22](https://movabletype.org/news/2026/12/mt-933-released.html)) by a remote unauthenticated attacker, again with attacks observed ([JVN, 2026-12-22](https://jvn.jp/en/jp/JVN87281170/); CVSS 3.0 7.5). The 2026-12-22 releases also fix CVE-2026-139968, a flaw in the Listing Framework (used by the admin panel and Data API) that could allow arbitrary code execution, plus CVE-2026-154040 (SQL injection) and CVE-2026-150519 (text injection into password-reset e-mails) ([Six Apart, 2026-12-22](https://movabletype.org/news/2026/12/mt-933-released.html)). Attacks on CVE-2026-139968 were observed by 24 December, and JVN says a remote unauthenticated attacker may execute arbitrary Perl code through it ([Six Apart Japan, 2026-12-22](https://www.sixapart.jp/movabletype/news/2026/12/22-1100.html); [JVN, 2026-12-22](https://jvn.jp/en/jp/JVN87281170/)).
  145  
  146  **Exposure:** self-hosted Movable Type 3.3 or later with a reachable mt-wizard.cgi is exposed to CVE-2026-125615 up to 9.3.1, 9.0.11, 8.8.7 and Premium 2.19 ([JVN, 2026-12-01](https://jvn.jp/en/jp/JVN73624238/)); the 2026-12-22 flaws affect 5.1 and later up to 9.3.2, 9.0.12, 8.8.8 and Premium 2.20, end-of-life releases included, where the admin panel or Data API is reachable from the internet ([Six Apart, 2026-12-22](https://movabletype.org/news/2026/12/mt-933-released.html), [JVN, 2026-12-22](https://jvn.jp/en/jp/JVN87281170/)). Alfasado's PowerCMS 7.2 and earlier, 6.84 and earlier and 5.44 and earlier are also affected by CVE-2026-125615, as are PowerCMS Cloud, where mt-wizard.cgi had been disabled by 4 December, and the unsupported 4 series and older ([JVN, 2026-12-09](https://jvn.jp/en/jp/JVN47533099/)).
  147  
  148  **Detection:** review web access logs for suspicious requests to mt-wizard.cgi ([Six Apart Japan, 2026-12-01](https://www.sixapart.jp/movabletype/news/2026/12/01-1100.html)) and mt-data-api.cgi ([Six Apart Japan, 2026-12-22](https://www.sixapart.jp/movabletype/news/2026/12/22-1100.html)); on the host, processes or files created by the web server account after a wizard request point to command execution.
  149  
  150  **Defender takeaway:** upgrade now to 9.3.3, 9.0.13 or 8.8.9 (Premium 2.21) ([JVN, 2026-12-22](https://jvn.jp/en/jp/JVN87281170/)). Until then delete mt-wizard.cgi ([Six Apart, 2026-12-01](https://movabletype.org/news/2026/12/mt-932-released.html)) and disable mt-data-api.cgi or limit it and mt.cgi to trusted addresses; turning the Data API off in the administration interface still leaves it open to system administrators ([JPCERT/CC, 2026-12-22](https://www.jpcert.or.jp/english/at/2026/at260042.html)). On self-hosted PowerCMS, delete mt-wizard.cgi ([JVN, 2026-12-09](https://jvn.jp/en/jp/JVN47533099/)).
  151  
  152  ## Update — 2026-12-25T04:28:47Z
  153  
  154  Six Apart added on 24 December that it has observed attacks on CVE-2026-139968 as well, and asks for the fixed releases or the mitigations to be applied as quickly as possible ([Six Apart Japan, 2026-12-22](https://www.sixapart.jp/movabletype/news/2026/12/22-1100.html)). JVN updated its advisory the same day: the developer states that attacks exploiting CVE-2026-139968 and CVE-2026-144980 have been observed, and a remote unauthenticated attacker may execute arbitrary Perl code through CVE-2026-139968 ([JVN, 2026-12-22](https://jvn.jp/en/jp/JVN87281170/)). CISA's catalogue of 23 December does not list it ([CISA, 2026-12-23](https://www.cisa.gov/news-events/alerts/2026/12/23/cisa-adds-four-known-exploited-vulnerabilities-catalog)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain c80cf156a4ec483829dbef5fd9e43e07bc09268c: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -4,2 +4,2 @@ kind: vulnerability
title: [-"CVE-2026-125615-]{+"CVE-2026-125615, CVE-2026-139968+} and CVE-2026-144980, Movable Type:[-OS-] command [-injection-]{+injection, code execution+} and Data API exposure"
headline: "Attackers are exploiting [-two-]{+three+} Movable Type flaws; [-one-]{+two+} may let[-an-] unauthenticated [-attacker-]{+attackers+} run [-OS-]{+code or+} commands"
@@ -7,4 +7,6 @@ summary: >
  Six Apart says it has observed attacks on [-two-]{+three+} Movable Type flaws: CVE-2026-125615, an unauthenticated OS
  command injection in the mt-wizard.cgi [-installer, and-]{+installer;+} CVE-2026-144980, through which hidden data could be
  retrieved via Data API list [-endpoints.-]{+endpoints; and, as Six Apart added on 24 December, CVE-2026-139968, through which an+}
{+  unauthenticated attacker may execute Perl code.+} CISA added [-both-]{+the first two+} to its exploited list on
  2026-12-23. Upgrade to 9.3.3, 9.0.13 or 8.8.9 (Premium 2.21); until [-then-]{+you can,+} delete mt-wizard.cgi and[-disable or-]
  restrict the Data API and mt.cgi.
@@ -12 +14 @@ discovered_at: "2026-12-24T04:33:33Z"
updated_at: [-null-]{+"2026-12-25T04:28:47Z"+}
@@ -48 +50 @@ cves:
    status: [-[patch-available]-]{+[exploited, patch-available]+}
@@ -107,0 +110,2 @@ evidence:
  {+- quote: "The developer states that attacks exploiting CVE-2026-139968 and CVE-2026-144980 have been observed."+}
{+    publisher: "JVN"+}
@@ -127,2 +131,10 @@ actions:
… suspicious requests to mt-wizard.cgi and mt-data-api.cgi; treat a successful mt-wizard.cgi [-request-]{+request, or a suspicious Data API request,+} made while the host was unpatched as possible {+code or+} command execution and check for new files and processes under …
updates:
  [-[]-]{+- at: "2026-12-25T04:28:47Z"+}
{+    run_id: 2026-12-25T0355Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      Attacks on CVE-2026-139968, through which an unauthenticated attacker may execute Perl code, were+}
{+      reported on 24 December, so attacks are now reported on three of the Movable Type flaws; upgrade to+}
{+      the fixed releases as before.+}
{+    fields: [actions, body, cves, evidence, headline, summary, title]+}
@@ -132 +144 @@ migrated_from: null
Six Apart's Movable Type content management system has [-two-]{+three+} flaws the vendor says are being attacked, and [CISA added [-both-]{+two of them+} to its exploited list on 2026-12-23](https://www.cisa.gov/news-events/alerts/2026/12/23/cisa-adds-four-known-exploited-vulnerabilities-catalog). CVE-2026-125615 is an OS … plus CVE-2026-154040 (SQL injection) and CVE-2026-150519 (text injection into password-reset [-e-mails); Six Apart reports no attacks on these three-]{+e-mails)+} ([Six Apart, 2026-12-22](https://movabletype.org/news/2026/12/mt-933-released.html)). {+Attacks on CVE-2026-139968 were observed by 24 December, and JVN says a remote unauthenticated attacker may execute arbitrary Perl code through it ([Six Apart Japan, 2026-12-22](https://www.sixapart.jp/movabletype/news/2026/12/22-1100.html); [JVN, 2026-12-22](https://jvn.jp/en/jp/JVN87281170/)).+}
@@ -138,0 +151,4 @@ Six Apart's Movable Type content management system has two flaws the vendor says

{+## Update — 2026-12-25T04:28:47Z+}

{+Six Apart added on 24 December that it has observed attacks on … (79 words, whole in the current state above) … 2026-12-22](https://jvn.jp/en/jp/JVN87281170/)). CISA's catalogue of 23 December does not list it ([CISA, 2026-12-23](https://www.cisa.gov/news-events/alerts/2026/12/23/cisa-adds-four-known-exploited-vulnerabilities-catalog)).+}

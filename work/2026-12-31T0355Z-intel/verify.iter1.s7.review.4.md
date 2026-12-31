# review entries/2026-12-29/sogo-in-mailcow-unauthenticated-file-read-reported.md against 0a54ccab45c2fc1658d5dd68a29500d2a53afa97 for 2026-12-31T0355Z-intel: current state and every change whole; collapsed: sources 2/4, evidence 2/2, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-160795, SOGo: unauthenticated file read reported exploited, giving access to every mailbox"
    5  headline: "SOGo file read, reported exploited: update mailcow to 2026-12b, standalone SOGo to 5.12.15"
    6  summary: >
    7    A SOGo flaw lets anyone read server files without logging in and reach mailboxes; exploitation is
    8    reported. Update mailcow to 2026-12b, standalone SOGo and SOPE to 5.12.15.
    9  discovered_at: "2026-12-29T04:35:00Z"
   10  updated_at: "2026-12-31T04:44:48Z"
   11  event_date: "2026-12-28"
   12  run_id: 2026-12-29T0355Z-intel
   13  priority: critical
   14  immediate_action:
   15    title: "Update mailcow to 2026-12b or SOGo to 5.12.15"
   16    action: >
   17      mailcow reports exploitation of a SOGo flaw that gives access to every mailbox. Update to 2026-12b now, or set
   18      SKIP_SOGO=y and run docker compose up -d until you can; update standalone SOGo and SOPE to 5.12.15.
   19  tags: [vulnerabilities, actively-exploited, pre-auth, info-disclosure, default-config, patch-available]
   20  regions: [global]
   21  sectors: [technology]
   22  entities:
   23    - product:mailcow
   24    - product:sogo
   25  techniques: [T1190, T1552.001]
   26  affected_products: ["mailcow", "SOGo"]
   27  cves:
   28    - id: CVE-2026-160795
   29      type: path-traversal
   30      vector: zero-click
   31      auth: pre-auth
   32      status: [exploited, patch-available]
   33      affected: "SOGo 5.12.14 and earlier; mailcow before 2026-12b with SOGo enabled"
   34      fixed: "SOGo and SOPE 5.12.15; mailcow 2026-12b"
   35  sources:
        … 2 sources record(s) unchanged since 0a54ccab45c2fc1658d5dd68a29500d2a53afa97, lines 36-43
   44    - url: "https://github.com/Alinto/sogo/security/advisories/GHSA-q32f-prv7-wr9v"
   45      publisher: "Alinto (SOGo project)"
   46      date: "2026-12-29"
   47      role: primary
   48    - url: "https://www.sogo.nu/news/2026/sogo-v51215-released.html"
   49      publisher: "Alinto (SOGo project)"
   50      date: "2026-12-30"
   51      role: corroborating
   52  closed_sources: []
   53  evidence:
        … 2 evidence record(s) unchanged since 0a54ccab45c2fc1658d5dd68a29500d2a53afa97, lines 54-59
   60  verification: single-source
   61  sourcing_note: "Exploitation rests on mailcow's reports, which Alinto's advisory repeats; The Hacker News adds image versions."
   62  confidence: high
   63  references: []
   64  deep_dive: false
   65  deep_dive_category: null
   66  org_triage: null
   67  classification:
   68    reliability: A
   69    credibility: 2
   70  surface_hit: false
   71  actions:
   72    - "mailcow: update to 2026-12b on every installation with SOGo enabled, 2026-12 and 2026-12a included, confirm the sogo 5.12.14-2 and dovecot 2.3.21.1-7 images run, and if you set DOVECOT_MASTER_PASS by hand change it and run docker compose up -d."
   73    - "A mailcow server that cannot update now: set SKIP_SOGO=y and run docker compose up -d (turns off webmail, CalDAV, CardDAV and ActiveSync), or add the project's nginx rules and run docker compose restart."
   74    - "Standalone SOGo: update SOGo and SOPE to 5.12.15 and restart. On every exposed server, check web logs for the request forms the nginx rules block and Dovecot logs for master-user logins from elsewhere than SOGo or localhost; after a hit, change every secret in sogo.conf and the mail master password."
   75  updates:
   76    - at: "2026-12-31T04:44:48Z"
   77      run_id: 2026-12-31T0355Z-intel
   78      type: update
   79      change:
   80        kind: fix
   81        line: "Standalone SOGo now has a fix: update SOGo and SOPE to 5.12.15 and search web logs for successful backslash requests."
   82      summary: >
   83        SOGo 5.12.15 of 30 December fixes the file read, now CVE-2026-160795, for standalone installations
   84        too.
   85      fields: [actions, body, cves, headline, immediate_action, sources, sourcing_note, summary, title]
   86  migrated_from: null
   87  ---
   88  
   89  A bug in SOGo, the webmail and groupware service that mailcow enables by default, lets anyone read files of the SOGo container without logging in and through them get access to every mailbox. All installations with SOGo enabled are affected, and mailcow says it has reports of exploitation. The fix had been public in SOGo's sources for more than three weeks without a SOGo release, so mailcow cherry-picked it ([mailcow, 2026-12-28](https://github.com/mailcow/mailcow-dockerized/releases/tag/2026-12b)). The files can expose a Dovecot master credential ([The Hacker News, 2026-12-29](https://thehackernews.com/2026/12/mailcow-warns-of-attacks-targeting-sogo.html)). SOGo 5.12.15 of 30 December fixes the flaw as CVE-2026-160795 ([Alinto, 2026-12-30](https://www.sogo.nu/news/2026/sogo-v51215-released.html)).
   90  
   91  **Exposure:** mailcow before 2026-12b with SOGo enabled, including 2026-12 and 2026-12a, and SOGo 5.12.14 and earlier where the web server passes a raw backslash, such as nginx with a plain `proxy_pass` or Apache with `nocanon` ([Alinto, 2026-12-29](https://github.com/Alinto/sogo/security/advisories/GHSA-q32f-prv7-wr9v)). In mailcow a version check does not show the gap, since vulnerable and fixed builds both ship SOGo 5.12.14: compare the sogo and dovecot container images ([The Hacker News, 2026-12-29](https://thehackernews.com/2026/12/mailcow-warns-of-attacks-targeting-sogo.html)).
   92  
   93  **Detection:**
   94  
   95  - Web access logs: request URIs with, before any `?`, a backslash (raw or encoded) or an encoded null byte, a dot-dot segment (plain or encoded), or an encoded slash in the first path segment, which the interim nginx rules reject ([mailcow, 2026-12-28](https://github.com/mailcow/mailcow-dockerized/releases/tag/2026-12b)). A status 200 on a backslash request to SOGo's resource paths means a file was very probably read ([Alinto, 2026-12-29](https://github.com/Alinto/sogo/security/advisories/GHSA-q32f-prv7-wr9v)).
   96  - Dovecot logs: master-user logins from anywhere other than the SOGo container or localhost, apart from your own use of a hand-set master password ([The Hacker News, 2026-12-29](https://thehackernews.com/2026/12/mailcow-warns-of-attacks-targeting-sogo.html)).
   97  
   98  ## Update — 2026-12-31T04:44:48Z
   99  
  100  SOGo 5.12.15 of 30 December fixes the file read, now CVE-2026-160795, for standalone installations too ([Alinto, 2026-12-30](https://www.sogo.nu/news/2026/sogo-v51215-released.html)). Its advisory limits exposure to web servers that pass a raw backslash to SOGo, such as nginx with plain `proxy_pass` or Apache with `nocanon`; where logs show a successful request, change every password and secret in `sogo.conf` and the mail master password ([Alinto, 2026-12-29](https://github.com/Alinto/sogo/security/advisories/GHSA-q32f-prv7-wr9v)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 0a54ccab45c2fc1658d5dd68a29500d2a53afa97: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -4,2 +4,2 @@ kind: vulnerability
title: [-"SOGo in mailcow:-]{+"CVE-2026-160795, SOGo:+} unauthenticated file read reported exploited, giving access to every [-mailbox; fixed in mailcow 2026-12b"-]{+mailbox"+}
headline: [-"mailcow: SOGo-]{+"SOGo+} file read, reported [-exploited, reaches every mailbox;-]{+exploited:+} update {+mailcow to 2026-12b, standalone SOGo+} to [-2026-12b"-]{+5.12.15"+}
@@ -7,2 +7,2 @@ summary: >
  A {+SOGo+} flaw[-in SOGo, enabled by default in mailcow,-] lets anyone read [-container-]{+server+} files without logging in and reach [-every-]
[-  mailbox; mailcow has reports of exploitation.-]{+mailboxes; exploitation is+}
{+  reported.+} Update {+mailcow to 2026-12b, standalone SOGo and SOPE+} to [-2026-12b.-]{+5.12.15.+}
@@ -10 +10 @@ discovered_at: "2026-12-29T04:35:00Z"
updated_at: [-null-]{+"2026-12-31T04:44:48Z"+}
@@ -15 +15 @@ immediate_action:
  title: "Update mailcow to [-2026-12b"-]{+2026-12b or SOGo to 5.12.15"+}
@@ -18 +18 @@ immediate_action:
    SKIP_SOGO=y and run docker compose up -d until you [-can.-]{+can; update standalone SOGo and SOPE to 5.12.15.+}
@@ -27 +27,8 @@ affected_products: ["mailcow", "SOGo"]
cves:
  [-[]-]{+- id: CVE-2026-160795+}
{+    type: path-traversal+}
{+    vector: zero-click+}
{+    auth: pre-auth+}
{+    status: [exploited, patch-available]+}
{+    affected: "SOGo 5.12.14 and earlier; mailcow before 2026-12b with SOGo enabled"+}
{+    fixed: "SOGo and SOPE 5.12.15; mailcow 2026-12b"+}
@@ -36,0 +44,8 @@ sources:
  {+- url: "https://github.com/Alinto/sogo/security/advisories/GHSA-q32f-prv7-wr9v"+}
{+    publisher: "Alinto (SOGo project)"+}
{+    date: "2026-12-29"+}
{+    role: primary+}
{+  - url: "https://www.sogo.nu/news/2026/sogo-v51215-released.html"+}
{+    publisher: "Alinto (SOGo project)"+}
{+    date: "2026-12-30"+}
{+    role: corroborating+}
@@ -46 +61 @@ verification: single-source
sourcing_note: [-"mailcow speaks for its own suite;-]{+"Exploitation rests on mailcow's reports, which Alinto's advisory repeats;+} The Hacker News adds[-the-] image [-versions and the position of SOGo outside mailcow."-]{+versions."+}
@@ -59,2 +74,12 @@ actions:
  - [-"Check web-]{+"Standalone SOGo: update SOGo+} and [-Dovecot logs of-]{+SOPE to 5.12.15 and restart. On every+} exposed [-mailcow servers-]{+server, check web logs+} for[-requests-] the [-project's-]{+request forms the+} nginx rules[-would-] block and[-for-] Dovecot {+logs for+} master-user logins from [-anywhere other-]{+elsewhere+} than[-the-] SOGo[-container-] or [-localhost."-]{+localhost; after a hit, change every secret in sogo.conf and the mail master password."+}
updates:
  [-[]-]{+- at: "2026-12-31T04:44:48Z"+}
{+    run_id: 2026-12-31T0355Z-intel+}
{+    type: update+}
{+    change:+}
{+      kind: fix+}
{+      line: "Standalone SOGo now has a fix: update SOGo and SOPE to 5.12.15 and search web logs for successful backslash requests."+}
{+    summary: >+}
{+      SOGo 5.12.15 of 30 December fixes the file read, now CVE-2026-160795, for standalone installations+}
{+      too.+}
{+    fields: [actions, body, cves, headline, immediate_action, sources, sourcing_note, summary, title]+}
@@ -64 +89 @@ migrated_from: null
… ([mailcow, 2026-12-28](https://github.com/mailcow/mailcow-dockerized/releases/tag/2026-12b)). The files can expose a Dovecot master credential[-and the flaw has no CVE identifier-] ([The Hacker News, 2026-12-29](https://thehackernews.com/2026/12/mailcow-warns-of-attacks-targeting-sogo.html)). {+SOGo 5.12.15 of 30 December fixes the flaw as CVE-2026-160795 ([Alinto, 2026-12-30](https://www.sogo.nu/news/2026/sogo-v51215-released.html)).+}
@@ -66 +91 @@ A bug in SOGo, the webmail and groupware service that mailcow enables by default
… 2026-12b with SOGo enabled, including 2026-12 and 2026-12a, and SOGo [-outside mailcow, for which-]{+5.12.14 and earlier where+} the [-maintainer has no fixed release. A-]{+web server passes a raw backslash, such as nginx with a plain `proxy_pass` or Apache with `nocanon` ([Alinto, 2026-12-29](https://github.com/Alinto/sogo/security/advisories/GHSA-q32f-prv7-wr9v)). In mailcow a+} version check does not show the gap, since vulnerable and …
@@ -70 +95 @@ A bug in SOGo, the webmail and groupware service that mailcow enables by default
… path segment, which the interim nginx rules reject ([mailcow, 2026-12-28](https://github.com/mailcow/mailcow-dockerized/releases/tag/2026-12b)). {+A status 200 on a backslash request to SOGo's resource paths means a file was very probably read ([Alinto, 2026-12-29](https://github.com/Alinto/sogo/security/advisories/GHSA-q32f-prv7-wr9v)).+}
@@ -71,0 +97,4 @@ A bug in SOGo, the webmail and groupware service that mailcow enables by default

{+## Update — 2026-12-31T04:44:48Z+}

{+SOGo 5.12.15 of 30 December fixes the file read, now CVE-2026-160795, for … (61 words, whole in the current state above) … password and secret in `sogo.conf` and the mail master password ([Alinto, 2026-12-29](https://github.com/Alinto/sogo/security/advisories/GHSA-q32f-prv7-wr9v)).+}

# review entries/2026-12-29/sogo-in-mailcow-unauthenticated-file-read-reported.md against 0a54ccab45c2fc1658d5dd68a29500d2a53afa97 for 2026-12-31T0355Z-intel: current state and every change whole; collapsed: sources 2/5, evidence 2/2, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-160795, SOGo: unauthenticated file read reported exploited"
    5  headline: "SOGo file read, reported exploited: update mailcow to 2026-12b, standalone SOGo to 5.12.15"
    6  summary: >
    7    A SOGo flaw lets anyone read server files without logging in and may reach mailboxes (in mailcow,
    8    every mailbox); exploitation is reported. Update mailcow to 2026-12b, standalone SOGo and SOPE to 5.12.15.
    9  discovered_at: "2026-12-29T04:35:00Z"
   10  updated_at: "2026-12-31T04:44:48Z"
   11  event_date: "2026-12-28"
   12  run_id: 2026-12-29T0355Z-intel
   13  priority: critical
   14  immediate_action:
   15    title: "Update mailcow to 2026-12b or SOGo to 5.12.15"
   16    action: >
   17      mailcow reports exploitation of a SOGo flaw that gives access to every mailbox in mailcow. Update to 2026-12b now, or set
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
   52    - url: "https://github.com/Alinto/sogo/releases/tag/SOGo-5.12.15"
   53      publisher: "Alinto (SOGo project)"
   54      date: "2026-12-30"
   55      role: corroborating
   56  closed_sources: []
   57  evidence:
        … 2 evidence record(s) unchanged since 0a54ccab45c2fc1658d5dd68a29500d2a53afa97, lines 58-63
   64  verification: single-source
   65  sourcing_note: "Exploitation rests on mailcow's reports, which Alinto's advisory repeats; The Hacker News adds image versions."
   66  confidence: high
   67  references: []
   68  deep_dive: false
   69  deep_dive_category: null
   70  org_triage: null
   71  classification:
   72    reliability: A
   73    credibility: 2
   74  surface_hit: false
   75  actions:
   76    - "mailcow: update to 2026-12b on every installation with SOGo enabled, 2026-12 and 2026-12a included, confirm the sogo 5.12.14-2 and dovecot 2.3.21.1-7 images run, and if you set DOVECOT_MASTER_PASS by hand change it and run docker compose up -d."
   77    - "A mailcow server that cannot update now: set SKIP_SOGO=y and run docker compose up -d (turns off webmail, CalDAV, CardDAV and ActiveSync), or add the project's nginx rules and run docker compose restart. Standalone SOGo: make the sogod port unreachable from outside and add the advisory's Apache or nginx block rules."
   78    - "Standalone SOGo: update SOGo and SOPE to 5.12.15 and restart. On every exposed server, mailcow included, check web logs for the forms the nginx rules block, Dovecot logs (mailcow) for master-user logins not from SOGo or localhost, and database, LDAP and mail logs for unknown addresses; after a status 200 hit or a log gap, change sogo.conf secrets and the mail master password."
   79  updates:
   80    - at: "2026-12-31T04:44:48Z"
   81      run_id: 2026-12-31T0355Z-intel
   82      type: update
   83      change:
   84        kind: fix
   85        line: "Standalone SOGo now has a fix: update SOGo and SOPE to 5.12.15 and search web logs for successful backslash requests."
   86      summary: >
   87        SOGo 5.12.15 of 30 December fixes the file read, now CVE-2026-160795, for standalone installations
   88        too; update SOGo and SOPE, restart, and after a successful exploit request, or where logs fall short, change every password and secret in sogo.conf and the mail master password.
   89      fields: [actions, body, cves, headline, immediate_action, sources, sourcing_note, summary, title]
   90  migrated_from: null
   91  ---
   92  
   93  A bug in SOGo, the webmail and groupware service that mailcow enables by default, lets anyone read files of the SOGo container without logging in and, in mailcow, through them get access to every mailbox. All mailcow installations with SOGo enabled are affected, and mailcow says it has reports of exploitation. The fix had been public in SOGo's sources for more than three weeks without a SOGo release, so mailcow cherry-picked it ([mailcow, 2026-12-28](https://github.com/mailcow/mailcow-dockerized/releases/tag/2026-12b)). The files can expose a Dovecot master credential ([The Hacker News, 2026-12-29](https://thehackernews.com/2026/12/mailcow-warns-of-attacks-targeting-sogo.html)). SOGo 5.12.15 of 30 December fixes the flaw as CVE-2026-160795 ([Alinto, 2026-12-30](https://www.sogo.nu/news/2026/sogo-v51215-released.html)).
   94  
   95  **Exposure:** mailcow before 2026-12b with SOGo enabled, including 2026-12 and 2026-12a ([The Hacker News, 2026-12-29](https://thehackernews.com/2026/12/mailcow-warns-of-attacks-targeting-sogo.html)), and SOGo 5.12.14 and earlier where the web server passes a raw backslash, such as nginx with a plain `proxy_pass` or Apache with `nocanon`, which SOGo's default Apache configuration uses ([Alinto, 2026-12-29](https://github.com/Alinto/sogo/security/advisories/GHSA-q32f-prv7-wr9v)). In mailcow a version check does not show the gap, since vulnerable and fixed builds both ship SOGo 5.12.14: compare the sogo and dovecot container images ([The Hacker News, 2026-12-29](https://thehackernews.com/2026/12/mailcow-warns-of-attacks-targeting-sogo.html)).
   96  
   97  **Detection:**
   98  
   99  - Web access logs: request URIs with, before any `?`, a backslash (raw or encoded) or an encoded null byte, a dot-dot segment (plain or encoded), or an encoded slash in the first path segment, which the interim nginx rules reject ([mailcow, 2026-12-28](https://github.com/mailcow/mailcow-dockerized/releases/tag/2026-12b)). A status 200 on a backslash request to SOGo's resource paths means a file was very probably read ([Alinto, 2026-12-29](https://github.com/Alinto/sogo/security/advisories/GHSA-q32f-prv7-wr9v)).
  100  - Dovecot logs: master-user logins from anywhere other than the SOGo container or localhost, apart from your own use of a hand-set master password ([The Hacker News, 2026-12-29](https://thehackernews.com/2026/12/mailcow-warns-of-attacks-targeting-sogo.html)).
  101  
  102  ## Update — 2026-12-31T04:44:48Z
  103  
  104  SOGo 5.12.15 of 30 December fixes the file read, now CVE-2026-160795, for standalone installations too ([Alinto, 2026-12-30](https://www.sogo.nu/news/2026/sogo-v51215-released.html)); update SOGo and SOPE and restart ([Alinto, 2026-12-30](https://github.com/Alinto/sogo/releases/tag/SOGo-5.12.15)). Search web and SOGo logs for requests to `/SOGo/WebServerResources/` or `/SOGo/y/` with a backslash (raw or encoded) or an encoded slash: status 200 means a file was very probably read. Then, or if an exposed server's logs fall short, change every password and secret in `sogo.conf` and the mail master password ([Alinto, 2026-12-29](https://github.com/Alinto/sogo/security/advisories/GHSA-q32f-prv7-wr9v)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 0a54ccab45c2fc1658d5dd68a29500d2a53afa97: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -4,2 +4,2 @@ kind: vulnerability
title: [-"SOGo in mailcow:-]{+"CVE-2026-160795, SOGo:+} unauthenticated file read reported [-exploited, giving access to every mailbox; fixed in mailcow 2026-12b"-]{+exploited"+}
headline: [-"mailcow: SOGo-]{+"SOGo+} file read, reported [-exploited, reaches every mailbox;-]{+exploited:+} update {+mailcow to 2026-12b, standalone SOGo+} to [-2026-12b"-]{+5.12.15"+}
@@ -7,2 +7,2 @@ summary: >
  A {+SOGo+} flaw[-in SOGo, enabled by default in mailcow,-] lets anyone read [-container-]{+server+} files without logging in and {+may+} reach {+mailboxes (in mailcow,+}
  every [-mailbox; mailcow has reports of exploitation.-]{+mailbox); exploitation is reported.+} Update {+mailcow to 2026-12b, standalone SOGo and SOPE+} to [-2026-12b.-]{+5.12.15.+}
@@ -10 +10 @@ discovered_at: "2026-12-29T04:35:00Z"
updated_at: [-null-]{+"2026-12-31T04:44:48Z"+}
@@ -15 +15 @@ immediate_action:
  title: "Update mailcow to [-2026-12b"-]{+2026-12b or SOGo to 5.12.15"+}
@@ -17,2 +17,2 @@ immediate_action:
… exploitation of a SOGo flaw that gives access to every [-mailbox.-]{+mailbox in mailcow.+} Update to 2026-12b now, or set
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
@@ -36,0 +44,12 @@ sources:
  {+- url: "https://github.com/Alinto/sogo/security/advisories/GHSA-q32f-prv7-wr9v"+}
{+    publisher: "Alinto (SOGo project)"+}
{+    date: "2026-12-29"+}
{+    role: primary+}
{+  - url: "https://www.sogo.nu/news/2026/sogo-v51215-released.html"+}
{+    publisher: "Alinto (SOGo project)"+}
{+    date: "2026-12-30"+}
{+    role: corroborating+}
{+  - url: "https://github.com/Alinto/sogo/releases/tag/SOGo-5.12.15"+}
{+    publisher: "Alinto (SOGo project)"+}
{+    date: "2026-12-30"+}
{+    role: corroborating+}
@@ -46 +65 @@ verification: single-source
sourcing_note: [-"mailcow speaks for its own suite;-]{+"Exploitation rests on mailcow's reports, which Alinto's advisory repeats;+} The Hacker News adds[-the-] image [-versions and the position of SOGo outside mailcow."-]{+versions."+}
@@ -58,3 +77,13 @@ actions:
… or add the project's nginx rules and run docker compose [-restart."-]{+restart. Standalone SOGo: make the sogod port unreachable from outside and add the advisory's Apache or nginx block rules."+}
  - [-"Check web-]{+"Standalone SOGo: update SOGo+} and [-Dovecot logs of-]{+SOPE to 5.12.15 and restart. On every+} exposed {+server,+} mailcow [-servers-]{+included, check web logs+} for[-requests-] the [-project's-]{+forms the+} nginx rules [-would block and for-]{+block,+} Dovecot {+logs (mailcow) for+} master-user logins {+not+} from[-anywhere other than the-] SOGo[-container-] or [-localhost."-]{+localhost, and database, LDAP and mail logs for unknown addresses; after a status 200 hit or a log gap, change sogo.conf secrets and the mail master password."+}
updates:
  [-[]-]{+- at: "2026-12-31T04:44:48Z"+}
{+    run_id: 2026-12-31T0355Z-intel+}
{+    type: update+}
{+    change:+}
{+      kind: fix+}
{+      line: "Standalone SOGo now has a fix: update SOGo and SOPE to 5.12.15 and search web logs for successful backslash requests."+}
{+    summary: >+}
{+      SOGo 5.12.15 of 30 December fixes the file read, now CVE-2026-160795, for standalone installations+}
{+      too; update SOGo and SOPE, restart, and after a successful exploit request, or where logs fall short, change every password and secret in sogo.conf and the mail master password.+}
{+    fields: [actions, body, cves, headline, immediate_action, sources, sourcing_note, summary, title]+}
@@ -64 +93 @@ migrated_from: null
… anyone read files of the SOGo container without logging in [-and-]{+and, in mailcow,+} through them get access to every mailbox. All {+mailcow+} installations with SOGo enabled are affected, and mailcow says it … ([mailcow, 2026-12-28](https://github.com/mailcow/mailcow-dockerized/releases/tag/2026-12b)). The files can expose a Dovecot master credential[-and the flaw has no CVE identifier-] ([The Hacker News, 2026-12-29](https://thehackernews.com/2026/12/mailcow-warns-of-attacks-targeting-sogo.html)). {+SOGo 5.12.15 of 30 December fixes the flaw as CVE-2026-160795 ([Alinto, 2026-12-30](https://www.sogo.nu/news/2026/sogo-v51215-released.html)).+}
@@ -66 +95 @@ A bug in SOGo, the webmail and groupware service that mailcow enables by default
**Exposure:** mailcow before 2026-12b with SOGo enabled, including 2026-12 and [-2026-12a,-]{+2026-12a ([The Hacker News, 2026-12-29](https://thehackernews.com/2026/12/mailcow-warns-of-attacks-targeting-sogo.html)),+} and SOGo [-outside mailcow, for which-]{+5.12.14 and earlier where+} the [-maintainer has no fixed release. A-]{+web server passes a raw backslash, such as nginx with a plain `proxy_pass` or Apache with `nocanon`, which SOGo's default Apache configuration uses ([Alinto, 2026-12-29](https://github.com/Alinto/sogo/security/advisories/GHSA-q32f-prv7-wr9v)). In mailcow a+} version check does not show the gap, since vulnerable and …
@@ -70 +99 @@ A bug in SOGo, the webmail and groupware service that mailcow enables by default
… path segment, which the interim nginx rules reject ([mailcow, 2026-12-28](https://github.com/mailcow/mailcow-dockerized/releases/tag/2026-12b)). {+A status 200 on a backslash request to SOGo's resource paths means a file was very probably read ([Alinto, 2026-12-29](https://github.com/Alinto/sogo/security/advisories/GHSA-q32f-prv7-wr9v)).+}
@@ -71,0 +101,4 @@ A bug in SOGo, the webmail and groupware service that mailcow enables by default

{+## Update — 2026-12-31T04:44:48Z+}

{+SOGo 5.12.15 of 30 December fixes the file read, now CVE-2026-160795, for … (78 words, whole in the current state above) … password and secret in `sogo.conf` and the mail master password ([Alinto, 2026-12-29](https://github.com/Alinto/sogo/security/advisories/GHSA-q32f-prv7-wr9v)).+}

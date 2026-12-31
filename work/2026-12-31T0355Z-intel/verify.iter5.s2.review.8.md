# review entries/2026-12-29/cve-2026-160954-sogo-unauthenticated-sql-injection-through.md against 0a54ccab45c2fc1658d5dd68a29500d2a53afa97 for 2026-12-31T0355Z-intel: current state and every change whole; collapsed: sources 4/6, evidence 1/1, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-160954, SOGo: unauthenticated SQL injection through the session cookie (CVSS 9.3)"
    5  headline: "SOGo: unauthenticated SQL injection lets attackers sign in as users; upgrade to 5.12.15"
    6  summary: >
    7    An SQL injection in SOGo webmail lets anyone without a login change its database and sign in as existing users.
    8    Upgrade to 5.12.15, which fixes further SQL injections; Debian listed its bookworm and trixie packages vulnerable on 29 December.
    9  discovered_at: "2026-12-29T04:34:00Z"
   10  updated_at: "2026-12-31T04:44:48Z"
   11  event_date: "2026-12-28"
   12  run_id: 2026-12-29T0355Z-intel
   13  priority: high
   14  immediate_action: null
   15  tags: [vulnerabilities, sqli, pre-auth, auth-bypass, patch-available]
   16  regions: [global]
   17  sectors: [technology]
   18  entities:
   19    - product:sogo
   20  techniques: [T1190]
   21  affected_products: ["SOGo"]
   22  cves:
   23    - id: CVE-2026-160954
   24      cvss: "9.3"
   25      cvss_version: "4.0"
   26      type: sqli
   27      vector: zero-click
   28      auth: pre-auth
   29      status: [patch-available]
   30      affected: "SOGo 2.0.0 before 5.12.13"
   31      fixed: "5.12.13"
   32  sources:
        … 4 sources record(s) unchanged since 0a54ccab45c2fc1658d5dd68a29500d2a53afa97, lines 33-48
   49    - url: "https://www.sogo.nu/news/2026/sogo-v51215-released.html"
   50      publisher: "Alinto (SOGo project)"
   51      date: "2026-12-30"
   52      role: corroborating
   53    - url: "https://github.com/Alinto/sogo/releases/tag/SOGo-5.12.15"
   54      publisher: "Alinto (SOGo project)"
   55      date: "2026-12-30"
   56      role: corroborating
   57  closed_sources: []
   58  evidence:
        … 1 evidence record(s) unchanged since 0a54ccab45c2fc1658d5dd68a29500d2a53afa97, lines 59-61
   62  verification: single-source
   63  sourcing_note: "The flaw description is VulnCheck's; SOGo's release notes list SQL injections without CVE ids."
   64  confidence: high
   65  references: ["2026-12-29/sogo-in-mailcow-unauthenticated-file-read-reported"]
   66  deep_dive: false
   67  deep_dive_category: null
   68  org_triage: null
   69  classification:
   70    reliability: B
   71    credibility: 2
   72  surface_hit: false
   73  actions:
   74    - "Upgrade SOGo and SOPE on every server to 5.12.15 and restart SOGo; a distribution package listed as vulnerable needs an upstream or fixed build."
   75  updates:
   76    - at: "2026-12-31T04:44:48Z"
   77      run_id: 2026-12-31T0355Z-intel
   78      type: update
   79      change:
   80        kind: action
   81        line: "Upgrade SOGo and SOPE to 5.12.15, not 5.12.14: it fixes further SQL injections, some without authentication, and the exploited file read."
   82      summary: >
   83        SOGo 5.12.15 of 30 December fixes several further SQL injections, some reachable without
   84        authentication, memory corruption and the exploited file read; after the update, OpenID providers
   85        with self-signed or private-CA certificates block logins until trusted, and SAML2 or CAS logins need testing first.
   86      fields: [actions, body, headline, sources, summary]
   87  migrated_from: null
   88  ---
   89  
   90  SOGo passes the session key from the authentication cookie into SQL unescaped, so an attacker without credentials can read or modify the SOGo database and authenticate as existing users; the advisory reports no exploitation as of 29 December ([VulnCheck, 2026-12-28](https://www.vulncheck.com/advisories/sogo-2.0.0-before-5.12.13-unauthenticated-sql-injection-via-session-cookie)). SOGo 5.12.13 of 4 November 2026 lists SQL injection fixes and says the flaws affect any previous version ([Alinto, 2026-11-04](https://www.sogo.nu/news/2026/sogo-v51213-released.html)). The later release 5.12.14 fixes further flaws, some critical ([Alinto, 2026-11-24](https://github.com/Alinto/sogo/releases/tag/SOGo-5.12.14)). 5.12.15 of 30 December fixes more SQL injections, some without authentication, and the separate [exploited file read](2026-12-29/sogo-in-mailcow-unauthenticated-file-read-reported) ([Alinto, 2026-12-30](https://www.sogo.nu/news/2026/sogo-v51215-released.html)).
   91  
   92  **Exposure:** SOGo 2.0.0 before 5.12.13, including distribution packages that trail upstream: Debian listed its bookworm and trixie packages as vulnerable ([Debian, 2026-12-29](https://security-tracker.debian.org/tracker/CVE-2026-160954)).
   93  
   94  **Detection:** the injection travels in the authentication cookie, which default web access log formats do not record. Look in database query logs, where enabled, for session-record lookups whose session-key value contains quotes or SQL syntax, and for sessions without a matching login.
   95  
   96  ## Update — 2026-12-31T04:44:48Z
   97  
   98  SOGo 5.12.15 of 30 December fixes several further SQL injections, some reachable without authentication, memory corruption reachable by an unauthenticated request or a received mail, and the exploited unauthenticated file read ([Alinto, 2026-12-30](https://www.sogo.nu/news/2026/sogo-v51215-released.html)). Update SOGo and SOPE and restart; after the update, OpenID providers with a self-signed or private-CA certificate block logins until that authority is trusted, and SAML2 or CAS logins should be tested before production ([Alinto, 2026-12-30](https://github.com/Alinto/sogo/releases/tag/SOGo-5.12.15)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 0a54ccab45c2fc1658d5dd68a29500d2a53afa97: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -5 +5 @@ title: "CVE-2026-160954, SOGo: unauthenticated SQL injection through the session
… "SOGo: unauthenticated SQL injection lets attackers sign in as users; [-fixed in 5.12.13"-]{+upgrade to 5.12.15"+}
@@ -8 +8 @@ summary: >
  Upgrade to [-5.12.14; Debian's-]{+5.12.15, which fixes further SQL injections; Debian listed its+} bookworm and trixie packages[-were still listed-] vulnerable on 29 December.
@@ -10 +10 @@ discovered_at: "2026-12-29T04:34:00Z"
updated_at: [-null-]{+"2026-12-31T04:44:48Z"+}
@@ -49,3 +49,3 @@ sources:
  - url: [-"https://github.com/mailcow/mailcow-dockerized/releases/tag/2026-12b"-]{+"https://www.sogo.nu/news/2026/sogo-v51215-released.html"+}
    publisher: [-"mailcow"-]{+"Alinto (SOGo project)"+}
    date: [-"2026-12-28"-]{+"2026-12-30"+}
@@ -53,3 +53,3 @@ sources:
  - url: [-"https://thehackernews.com/2026/12/mailcow-warns-of-attacks-targeting-sogo.html"-]{+"https://github.com/Alinto/sogo/releases/tag/SOGo-5.12.15"+}
    publisher: [-"The Hacker News"-]{+"Alinto (SOGo project)"+}
    date: [-"2026-12-29"-]{+"2026-12-30"+}
@@ -74,2 +74,13 @@ actions:
  - "Upgrade[-every-] SOGo {+and SOPE on every+} server to [-5.12.14 (5.12.13 at minimum);-]{+5.12.15 and restart SOGo;+} a distribution package listed as vulnerable needs an upstream or fixed [-build. This does-]{+build."+}
{+updates:+}
{+  - at: "2026-12-31T04:44:48Z"+}
{+    run_id: 2026-12-31T0355Z-intel+}
{+    type: update+}
{+    change:+}
{+      kind: action+}
{+      line: "Upgrade SOGo and SOPE to 5.12.15,+} not [-close-]{+5.12.14: it fixes further SQL injections, some without authentication, and+} the [-separate-]{+exploited file read."+}
{+    summary: >+}
      SOGo [-file-read flaw, for which no SOGo release has a fix yet."-]
[-updates: []-]{+5.12.15 of 30 December fixes several further SQL injections, some reachable without+}
{+      authentication, memory corruption and the exploited file read; after the update, OpenID providers+}
{+      with self-signed or private-CA certificates block logins until trusted, and SAML2 or CAS logins need testing first.+}
{+    fields: [actions, body, headline, sources, summary]+}
@@ -79 +90 @@ migrated_from: null
… The later release 5.12.14 fixes further flaws, some critical ([Alinto, [-2026-11-24](https://github.com/Alinto/sogo/releases/tag/SOGo-5.12.14)), but not-]{+2026-11-24](https://github.com/Alinto/sogo/releases/tag/SOGo-5.12.14)). 5.12.15 of 30 December fixes more SQL injections, some without authentication, and+} the separate [-file-read flaw mailcow reports exploited: no SOGo release carries that fix yet ([mailcow, 2026-12-28](https://github.com/mailcow/mailcow-dockerized/releases/tag/2026-12b), [The Hacker News, 2026-12-29](https://thehackernews.com/2026/12/mailcow-warns-of-attacks-targeting-sogo.html)).-]{+[exploited file read](2026-12-29/sogo-in-mailcow-unauthenticated-file-read-reported) ([Alinto, 2026-12-30](https://www.sogo.nu/news/2026/sogo-v51215-released.html)).+}
@@ -83,0 +95,4 @@ SOGo passes the session key from the authentication cookie into SQL unescaped, s

{+## Update — 2026-12-31T04:44:48Z+}

{+SOGo 5.12.15 of 30 December fixes several further SQL injections, some reachable … (69 words, whole in the current state above) … and SAML2 or CAS logins should be tested before production ([Alinto, 2026-12-30](https://github.com/Alinto/sogo/releases/tag/SOGo-5.12.15)).+}

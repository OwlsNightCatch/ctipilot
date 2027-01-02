---
schema: 1
kind: vulnerability
title: "CVE-2026-160795, SOGo: unauthenticated file read reported exploited"
headline: "SOGo file read, reported exploited: update mailcow to 2026-12b, standalone SOGo to 5.12.15"
summary: >
  A SOGo flaw lets anyone read server files without logging in and may reach mailboxes (in mailcow,
  every mailbox); exploitation is reported. Update mailcow to 2026-12b, standalone SOGo and SOPE to 5.12.15.
discovered_at: "2026-12-29T04:35:00Z"
updated_at: "2026-12-31T04:44:48Z"
event_date: "2026-12-28"
run_id: 2026-12-29T0355Z-intel
priority: critical
immediate_action:
  title: "Update mailcow to 2026-12b or SOGo to 5.12.15"
  action: >
    mailcow reports exploitation of a SOGo flaw that gives access to every mailbox in mailcow. Update to 2026-12b now, or set
    SKIP_SOGO=y and run docker compose up -d until you can; update standalone SOGo and SOPE to 5.12.15.
tags: [vulnerabilities, actively-exploited, pre-auth, info-disclosure, default-config, patch-available]
regions: [global]
sectors: [technology]
entities:
  - product:mailcow
  - product:sogo
techniques: [T1190, T1552.001]
affected_products: ["mailcow", "SOGo"]
cves:
  - id: CVE-2026-160795
    type: path-traversal
    vector: zero-click
    auth: pre-auth
    status: [exploited, patch-available]
    affected: "SOGo 5.12.14 and earlier; mailcow before 2026-12b with SOGo enabled"
    fixed: "SOGo and SOPE 5.12.15; mailcow 2026-12b"
sources:
  - url: "https://github.com/mailcow/mailcow-dockerized/releases/tag/2026-12b"
    publisher: "mailcow"
    date: "2026-12-28"
    role: primary
  - url: "https://thehackernews.com/2026/12/mailcow-warns-of-attacks-targeting-sogo.html"
    publisher: "The Hacker News"
    date: "2026-12-29"
    role: corroborating
  - url: "https://github.com/Alinto/sogo/security/advisories/GHSA-q32f-prv7-wr9v"
    publisher: "Alinto (SOGo project)"
    date: "2026-12-29"
    role: primary
  - url: "https://www.sogo.nu/news/2026/sogo-v51215-released.html"
    publisher: "Alinto (SOGo project)"
    date: "2026-12-30"
    role: corroborating
  - url: "https://github.com/Alinto/sogo/releases/tag/SOGo-5.12.15"
    publisher: "Alinto (SOGo project)"
    date: "2026-12-30"
    role: corroborating
closed_sources: []
evidence:
  - quote: "A bug in SOGo lets anyone read files of the SOGo container without a login, and with them get access to every mailbox."
    publisher: "mailcow"
    source_url: "https://github.com/mailcow/mailcow-dockerized/releases/tag/2026-12b"
  - quote: "we have reports that the bug is already being exploited"
    publisher: "mailcow"
    source_url: "https://github.com/mailcow/mailcow-dockerized/releases/tag/2026-12b"
verification: single-source
sourcing_note: "Exploitation rests on mailcow's reports, which Alinto's advisory repeats; The Hacker News adds image versions."
confidence: high
references: []
deep_dive: false
deep_dive_category: null
org_triage: null
classification:
  reliability: A
  credibility: 2
surface_hit: false
actions:
  - "mailcow: update to 2026-12b on every installation with SOGo enabled, 2026-12 and 2026-12a included, confirm the sogo 5.12.14-2 and dovecot 2.3.21.1-7 images run, and if you set DOVECOT_MASTER_PASS by hand change it and run docker compose up -d."
  - "A mailcow server that cannot update now: set SKIP_SOGO=y and run docker compose up -d (turns off webmail, CalDAV, CardDAV and ActiveSync), or add the project's nginx rules and run docker compose restart. Standalone SOGo: make the sogod port unreachable from outside and add the advisory's Apache or nginx block rules."
  - "Standalone SOGo: update SOGo and SOPE to 5.12.15 and restart. On every exposed server, mailcow included, check web logs for the forms the nginx rules block, Dovecot logs (mailcow) for master-user logins not from SOGo or localhost, and database, LDAP and mail logs for unknown addresses; after a status 200 hit or a log gap, change sogo.conf secrets and the mail master password."
updates:
  - at: "2026-12-31T04:44:48Z"
    run_id: 2026-12-31T0355Z-intel
    type: update
    change:
      kind: fix
      line: "Standalone SOGo now has a fix: update SOGo and SOPE to 5.12.15 and search web logs for successful backslash requests."
    summary: >
      SOGo 5.12.15 of 30 December fixes the file read, now CVE-2026-160795, for standalone installations
      too; update SOGo and SOPE, restart, and after a successful exploit request, or where logs fall short, change every password and secret in sogo.conf and the mail master password.
    fields: [actions, body, cves, headline, immediate_action, sources, sourcing_note, summary, title]
migrated_from: null
---

A bug in SOGo, the webmail and groupware service that mailcow enables by default, lets anyone read files of the SOGo container without logging in and, in mailcow, through them get access to every mailbox. All mailcow installations with SOGo enabled are affected, and mailcow says it has reports of exploitation. The fix had been public in SOGo's sources for more than three weeks without a SOGo release, so mailcow cherry-picked it ([mailcow, 2026-12-28](https://github.com/mailcow/mailcow-dockerized/releases/tag/2026-12b)). The files can expose a Dovecot master credential ([The Hacker News, 2026-12-29](https://thehackernews.com/2026/12/mailcow-warns-of-attacks-targeting-sogo.html)). SOGo 5.12.15 of 30 December fixes the flaw as CVE-2026-160795 ([Alinto, 2026-12-30](https://www.sogo.nu/news/2026/sogo-v51215-released.html)).

**Exposure:** mailcow before 2026-12b with SOGo enabled, including 2026-12 and 2026-12a ([The Hacker News, 2026-12-29](https://thehackernews.com/2026/12/mailcow-warns-of-attacks-targeting-sogo.html)), and SOGo 5.12.14 and earlier where the web server passes a raw backslash, such as nginx with a plain `proxy_pass` or Apache with `nocanon`, which SOGo's default Apache configuration uses ([Alinto, 2026-12-29](https://github.com/Alinto/sogo/security/advisories/GHSA-q32f-prv7-wr9v)). In mailcow a version check does not show the gap, since vulnerable and fixed builds both ship SOGo 5.12.14: compare the sogo and dovecot container images ([The Hacker News, 2026-12-29](https://thehackernews.com/2026/12/mailcow-warns-of-attacks-targeting-sogo.html)).

**Detection:**

- Web access logs: request URIs with, before any `?`, a backslash (raw or encoded) or an encoded null byte, a dot-dot segment (plain or encoded), or an encoded slash in the first path segment, which the interim nginx rules reject ([mailcow, 2026-12-28](https://github.com/mailcow/mailcow-dockerized/releases/tag/2026-12b)). A status 200 on a backslash request to SOGo's resource paths means a file was very probably read ([Alinto, 2026-12-29](https://github.com/Alinto/sogo/security/advisories/GHSA-q32f-prv7-wr9v)).
- Dovecot logs: master-user logins from anywhere other than the SOGo container or localhost, apart from your own use of a hand-set master password ([The Hacker News, 2026-12-29](https://thehackernews.com/2026/12/mailcow-warns-of-attacks-targeting-sogo.html)).

## Update — 2026-12-31T04:44:48Z

SOGo 5.12.15 of 30 December fixes the file read, now CVE-2026-160795, for standalone installations too ([Alinto, 2026-12-30](https://www.sogo.nu/news/2026/sogo-v51215-released.html)); update SOGo and SOPE and restart ([Alinto, 2026-12-30](https://github.com/Alinto/sogo/releases/tag/SOGo-5.12.15)). Search web and SOGo logs for requests to `/SOGo/WebServerResources/` or `/SOGo/y/` with a backslash (raw or encoded) or an encoded slash: status 200 means a file was very probably read. Then, or if an exposed server's logs fall short, change every password and secret in `sogo.conf` and the mail master password ([Alinto, 2026-12-29](https://github.com/Alinto/sogo/security/advisories/GHSA-q32f-prv7-wr9v)).

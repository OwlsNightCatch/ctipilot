---
schema: 1
kind: vulnerability
title: "SOGo in mailcow: unauthenticated file read reported exploited, giving access to every mailbox; fixed in mailcow 2026-12b"
headline: "mailcow: SOGo file read, reported exploited, reaches every mailbox; update to 2026-12b"
summary: >
  A flaw in SOGo, enabled by default in mailcow, lets anyone read container files without logging in and reach every
  mailbox; mailcow has reports of exploitation. Update to 2026-12b.
discovered_at: "2026-12-29T04:35:00Z"
updated_at: null
event_date: "2026-12-28"
run_id: 2026-12-29T0355Z-intel
priority: critical
immediate_action:
  title: "Update mailcow to 2026-12b"
  action: >
    mailcow reports exploitation of a SOGo flaw that gives access to every mailbox. Update to 2026-12b now, or set
    SKIP_SOGO=y and run docker compose up -d until you can.
tags: [vulnerabilities, actively-exploited, pre-auth, info-disclosure, default-config, patch-available]
regions: [global]
sectors: [technology]
entities:
  - product:mailcow
  - product:sogo
techniques: [T1190, T1552.001]
affected_products: ["mailcow", "SOGo"]
cves: []
sources:
  - url: "https://github.com/mailcow/mailcow-dockerized/releases/tag/2026-12b"
    publisher: "mailcow"
    date: "2026-12-28"
    role: primary
  - url: "https://thehackernews.com/2026/12/mailcow-warns-of-attacks-targeting-sogo.html"
    publisher: "The Hacker News"
    date: "2026-12-29"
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
sourcing_note: "mailcow speaks for its own suite; The Hacker News adds the image versions and the position of SOGo outside mailcow."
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
  - "A mailcow server that cannot update now: set SKIP_SOGO=y and run docker compose up -d (turns off webmail, CalDAV, CardDAV and ActiveSync), or add the project's nginx rules and run docker compose restart."
  - "Check web and Dovecot logs of exposed mailcow servers for requests the project's nginx rules would block and for Dovecot master-user logins from anywhere other than the SOGo container or localhost."
updates: []
migrated_from: null
---

A bug in SOGo, the webmail and groupware service that mailcow enables by default, lets anyone read files of the SOGo container without logging in and through them get access to every mailbox. All installations with SOGo enabled are affected, and mailcow says it has reports of exploitation. The fix had been public in SOGo's sources for more than three weeks without a SOGo release, so mailcow cherry-picked it ([mailcow, 2026-12-28](https://github.com/mailcow/mailcow-dockerized/releases/tag/2026-12b)). The files can expose a Dovecot master credential and the flaw has no CVE identifier ([The Hacker News, 2026-12-29](https://thehackernews.com/2026/12/mailcow-warns-of-attacks-targeting-sogo.html)).

**Exposure:** mailcow before 2026-12b with SOGo enabled, including 2026-12 and 2026-12a, and SOGo outside mailcow, for which the maintainer has no fixed release. A version check does not show the gap, since vulnerable and fixed builds both ship SOGo 5.12.14: compare the sogo and dovecot container images ([The Hacker News, 2026-12-29](https://thehackernews.com/2026/12/mailcow-warns-of-attacks-targeting-sogo.html)).

**Detection:**

- Web access logs: request URIs with, before any `?`, a backslash (raw or encoded) or an encoded null byte, a dot-dot segment (plain or encoded), or an encoded slash in the first path segment, which the interim nginx rules reject ([mailcow, 2026-12-28](https://github.com/mailcow/mailcow-dockerized/releases/tag/2026-12b)).
- Dovecot logs: master-user logins from anywhere other than the SOGo container or localhost, apart from your own use of a hand-set master password ([The Hacker News, 2026-12-29](https://thehackernews.com/2026/12/mailcow-warns-of-attacks-targeting-sogo.html)).

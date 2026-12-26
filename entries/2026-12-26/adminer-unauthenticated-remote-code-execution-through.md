---
schema: 1
kind: vulnerability
title: "Adminer: argument injection on the login page lets visitors without an account run code where the PDO PostgreSQL driver is installed (CVSS 9.8, no CVE)"
headline: "Adminer flaw with public proof of concept runs code without login where PDO PostgreSQL is installed: update to 6.3.4"
summary: >
  A visitor without an account can run code on servers running Adminer through 6.3.3 with the PDO PostgreSQL
  driver installed, and a proof of concept is public. Update to 6.3.4.
discovered_at: "2026-12-26T04:28:00Z"
updated_at: null
event_date: "2026-12-25"
run_id: 2026-12-26T0355Z-intel
priority: high
immediate_action: null
tags: [vulnerabilities, rce, pre-auth, poc-public, patch-available]
regions: [global]
sectors: [public-sector, technology]
entities: ["product:adminer"]
techniques: [T1190]
affected_products: ["Adminer"]
cves: []
sources:
  - url: "https://github.com/vrana/adminer/security/advisories/GHSA-ppcf-545x-q33p"
    publisher: "Adminer (security advisory)"
    date: "2026-12-25"
    role: primary
  - url: "https://thehackernews.com/2026/12/adminer-fixes-critical-pre-auth-rce.html"
    publisher: "The Hacker News"
    date: "2026-12-25"
    role: corroborating
closed_sources: []
evidence:
  - quote: "A visitor without an account can run code on the web server through the login page."
    publisher: "Adminer"
    source_url: "https://github.com/vrana/adminer/security/advisories/GHSA-ppcf-545x-q33p"
verification: single-source
sourcing_note: >
  The flaw is described by Adminer's own advisory. The Hacker News restates it and checked the Docker image tags itself.
confidence: high
references: []
deep_dive: false
deep_dive_category: null
org_triage: null
classification:
  reliability: A
  credibility: 2
watchlist_hit: false
actions:
  - "Update Adminer to 6.3.4 everywhere it is deployed, and for containers check that the running image contains 6.3.4: on 25 December the latest tag still pointed at 6.3.2."
  - "Until updated, put HTTP authentication in front of Adminer or refuse requests with %00 in the query string (the maintainer has tested neither); the login-ip plugin does not stop the attack."
updates: []
migrated_from: null
---

Adminer, a single-file PHP database management tool, connects to whatever server a visitor names before it checks the login. In the PDO PostgreSQL driver a NUL byte in the database name drops the closing quote, so the user name is read as libpq options, one of which makes OpenSSL load a file the visitor uploaded in the same request ([Adminer, 2026-12-25](https://github.com/vrana/adminer/security/advisories/GHSA-ppcf-545x-q33p)). The maintainer publishes a working proof of concept, and no attacks on real installations had been publicly reported as of 25 December ([The Hacker News, 2026-12-25](https://thehackernews.com/2026/12/adminer-fixes-critical-pre-auth-rce.html)). The flaw has no CVE id ([Adminer, 2026-12-25](https://github.com/vrana/adminer/security/advisories/GHSA-ppcf-545x-q33p)).

**Exposure:** Adminer through 6.3.3, including the official Docker image. The database in use does not matter: an installation used only for MySQL can still have the driver ([The Hacker News, 2026-12-25](https://thehackernews.com/2026/12/adminer-fixes-critical-pre-auth-rce.html)). The attack needs the pdo_pgsql driver, an outbound connection from the web server to the attacker, a temporary directory not mounted noexec and OpenSSL 3.x with engines ([Adminer, 2026-12-25](https://github.com/vrana/adminer/security/advisories/GHSA-ppcf-545x-q33p)). The 5.x line is affected and no fixed 5.x release was listed ([The Hacker News, 2026-12-25](https://thehackernews.com/2026/12/adminer-fixes-critical-pre-auth-rce.html)).

**Detection:**

- Access logs, including from before the update, for a `db` parameter containing `%00` together with `sslkey` in `username` ([Adminer, 2026-12-25](https://github.com/vrana/adminer/security/advisories/GHSA-ppcf-545x-q33p)).
- Adminer files that differ from known-good copies; change database logins from any installation that may have been tampered with ([The Hacker News, 2026-12-25](https://thehackernews.com/2026/12/adminer-fixes-critical-pre-auth-rce.html)).
- Shells or other commands started by the PHP or web-server process that serves Adminer.

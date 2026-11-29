---
schema: 1
kind: vulnerability
title: "Cacti Core 1.2.31 (4HTTP2ROOT): an anonymous guest session reaches a stored SQL injection and command execution as the web or poller account in four requests, exploited in the wild per watchTowr, public proof of concept, no CVE id; Cacti has merged branch fixes ahead of 1.2.32, and a GitHub advisory describes the same flaw for any logged-in Normal User"
headline: "Cacti 1.2.31 4HTTP2ROOT exploited per watchTowr: apply the 1.2.31 branch fix, disable guest, restrict the UI"
summary: >
  A researcher published a proof of concept on 2026-11-26 that takes Cacti Core 1.2.31 from an anonymous guest session to command execution as the web or poller account in four requests; the chain needs the guest account enabled, which Cacti's documentation says is off by default, and no CVE id exists. watchTowr reports exploitation in the wild, captured on 2026-11-27. Cacti confirmed on 2026-11-28 that a fix is merged into the 1.2.31 maintenance branch, with the official fix expected in 1.2.32, and its GitHub advisory describes the same unvalidated setting reaching the query for any logged-in user with the default Normal User permissions. Cacti stores SNMP strings and device logins, so a compromised server is a pivot into the monitored network.
discovered_at: "2026-11-28T04:55:00Z"
updated_at: "2026-11-29T14:42:02Z"
event_date: "2026-11-26"
run_id: 2026-11-28T0355Z-intel
priority: high
immediate_action: null
tags: [vulnerabilities, rce, sqli, pre-auth, zero-day, poc-public, actively-exploited, patch-available]
regions: [global]
sectors: [technology]
entities: ["product:cacti", "tool:4http2root"]
techniques: [T1190, T1059]
affected_products: ["Cacti"]
cves: []
sources:
  - url: "https://github.com/ekomsSavior/Sad-Girls-0day-Club/tree/main/4http2shell"
    publisher: "ek0ms savi0r (Church of Malware)"
    date: "2026-11-26"
    role: primary
  - url: "https://watchtowr.com/intelligence/4http2root-cacti-zero-day-faq/"
    publisher: "watchTowr"
    date: "2026-11-26"
    role: corroborating
  - url: "https://ravenai.sh/blog/four-requests-to-shell-cacti"
    publisher: "RavenAI"
    date: "2026-11-26"
    role: corroborating
  - url: "https://thehackernews.com/2026/11/unpatched-cacti-zero-day-enables-rce-in.html"
    publisher: "The Hacker News"
    date: "2026-11-27"
    role: corroborating
  - url: "https://www.bleepingcomputer.com/news/security/unpatched-cacti-zero-day-with-public-poc-gives-remote-code-execution/"
    publisher: "BleepingComputer"
    date: "2026-11-27"
    role: corroborating
  - url: "https://blog.previdian.com/cacti-zero-day-what-we-know-so-far/"
    publisher: "Previdian Research"
    date: "2026-11-26"
    role: corroborating
  - url: "https://previdian.com/VULN-2026-0010"
    publisher: "Previdian (VULN-2026-0010)"
    date: "2026-11-26"
    role: corroborating
  - url: "https://github.com/Cacti/documentation/blob/develop/User-Management.md"
    publisher: "Cacti documentation (User Management, as read)"
    date: "2026-11-28"
    role: corroborating
  - url: "https://github.com/Cacti/cacti/releases"
    publisher: "Cacti releases (as read)"
    date: "2026-11-28"
    role: corroborating
  - url: "https://github.com/Cacti/cacti/security/advisories/GHSA-5x85-g4vc-gq53"
    publisher: "Cacti (GitHub security advisory GHSA-5x85-g4vc-gq53)"
    date: "2026-11-29"
    role: corroborating
closed_sources: []
evidence:
  - quote: "Cacti has not published a fixed version for this vulnerability"
    publisher: "watchTowr"
    source_url: "https://watchtowr.com/intelligence/4http2root-cacti-zero-day-faq/"
  - quote: "The guest account must be enabled, since the entire chain runs through the unauthenticated guest session."
    publisher: "watchTowr"
    source_url: "https://watchtowr.com/intelligence/4http2root-cacti-zero-day-faq/"
  - quote: "4HTTP2ROOT is being exploited in the wild, as reported by watchTowr."
    publisher: "watchTowr"
    source_url: "https://watchtowr.com/intelligence/4http2root-cacti-zero-day-faq/"
  - quote: "By default, Guest or Anonymous access is disabled in Cacti."
    publisher: "Cacti documentation (User Management, as read)"
    source_url: "https://github.com/Cacti/documentation/blob/develop/User-Management.md"
  - quote: "The researcher tested the exploit against Cacti Core 1.2.31, but it is unclear whether earlier versions are also vulnerable."
    publisher: "BleepingComputer"
    source_url: "https://www.bleepingcomputer.com/news/security/unpatched-cacti-zero-day-with-public-poc-gives-remote-code-execution/"
  - quote: "The requests contained time-based SQL injection payloads designed to test whether the newly disclosed vulnerability was exploitable. Successful remote command execution has not been confirmed."
    publisher: "Previdian Research"
    source_url: "https://blog.previdian.com/cacti-zero-day-what-we-know-so-far/"
verification: multi-source
sourcing_note: >
  The technical claims rest on one researcher's lab test of 1.2.31, restated by watchTowr, RavenAI, The Hacker News and BleepingComputer. The exploitation statement is watchTowr's alone, from its Attacker Eye capture, with no victim or volume given. Cacti confirmed the fix to BleepingComputer and published a GitHub advisory for the authenticated variant; no cited source names a CVE id. Previdian's two pages disagree on its honeypot counts (22 attempts from one address in its blog, 216 attempts from 21 addresses on its tracker page read on 2026-11-28 at about 04:35 UTC), and its counts keep changing. Previdian's tracker states a CVSS of 9.8 that it labels AI-generated, while its blog says no official score is available.
confidence: medium
references: []
deep_dive: false
deep_dive_category: null
org_triage: null
classification:
  reliability: B
  credibility: 2
watchlist_hit: false
actions:
  - "Apply Cacti's 1.2.31 maintenance-branch fix (pull request 9013) to every Cacti 1.2.31 server, or disable the guest account and restrict the web interface to trusted networks until it is in, and check each server's poller entries for unexpected commands, since watchTowr reports exploitation and the authenticated variant needs only a default Normal User login."
updates:
  - at: "2026-11-29T14:42:02Z"
    run_id: 2026-11-29T1406Z-audit
    type: update
    summary: >
      watchTowr reports 4HTTP2ROOT exploited in the wild from 2026-11-27; Cacti has merged the fix into
      the 1.2.31 maintenance branch ahead of 1.2.32, and its GitHub advisory covers an authenticated
      variant open to any user with default Normal User permissions, so disabling the guest account no
      longer closes the exposure.
    fields: [title, headline, summary, priority, tags, sources, evidence, sourcing_note, actions, body]
migrated_from: null
---

A researcher using the handle ek0ms savi0r published a write-up and proof of concept on 2026-11-26 for unauthenticated command execution on Cacti Core 1.2.31 in four HTTP requests that start from an anonymous guest session, a chain its repository calls 4HTTP2SHELL ([ek0ms savi0r, 2026-11-26](https://github.com/ekomsSavior/Sad-Girls-0day-Club/tree/main/4http2shell)) and watchTowr named 4HTTP2ROOT ([watchTowr, 2026-11-26](https://watchtowr.com/intelligence/4http2root-cacti-zero-day-faq/)). No release carries a fix: the project's releases page lists 1.2.31 as its newest release on 2026-11-28 ([BleepingComputer, 2026-11-27](https://www.bleepingcomputer.com/news/security/unpatched-cacti-zero-day-with-public-poc-gives-remote-code-execution/); [watchTowr, 2026-11-26](https://watchtowr.com/intelligence/4http2root-cacti-zero-day-faq/); [Cacti releases, 2026-11-28](https://github.com/Cacti/cacti/releases)).

As RavenAI and The Hacker News describe the chain, the guest profile page stores a non-numeric graph page size; a graph-preview request concatenates it into a query that accepts a second statement, which rewrites a poller entry's command; and a realtime-graph request runs that command inside the web request as the web server and poller account, often a low-privileged web user according to watchTowr ([RavenAI, 2026-11-26](https://ravenai.sh/blog/four-requests-to-shell-cacti); [The Hacker News, 2026-11-27](https://thehackernews.com/2026/11/unpatched-cacti-zero-day-enables-rce-in.html); [watchTowr, 2026-11-26](https://watchtowr.com/intelligence/4http2root-cacti-zero-day-faq/)). The guest account must be enabled for the chain to work, and Cacti's documentation says guest access is disabled by default ([watchTowr, 2026-11-26](https://watchtowr.com/intelligence/4http2root-cacti-zero-day-faq/); [Cacti documentation, 2026-11-28](https://github.com/Cacti/documentation/blob/develop/User-Management.md)). Cacti stores SNMP strings and device logins, so a compromised server is a foothold into the monitored network ([watchTowr, 2026-11-26](https://watchtowr.com/intelligence/4http2root-cacti-zero-day-faq/)).

watchTowr reports that 4HTTP2ROOT is being exploited in the wild, captured through its Attacker Eye platform on 2026-11-27 ([watchTowr, 2026-11-26](https://watchtowr.com/intelligence/4http2root-cacti-zero-day-faq/)); Previdian's honeypots recorded SQL-injection attempts from 2026-11-27 that it says do not show the target was vulnerable or that an attempt succeeded ([Previdian, 2026-11-26](https://blog.previdian.com/cacti-zero-day-what-we-know-so-far/); [Previdian tracker, 2026-11-26](https://previdian.com/VULN-2026-0010)). Cacti developer Sean Mancini confirmed to BleepingComputer that the fix is merged into the 1.2.31 maintenance branch ([BleepingComputer, 2026-11-27](https://www.bleepingcomputer.com/news/security/unpatched-cacti-zero-day-with-public-poc-gives-remote-code-execution/)); The Hacker News lists the commits for the 1.2.31 maintenance branch (pull request 9013), the 1.2.x branch and develop, with the official fix expected in 1.2.32 ([The Hacker News, 2026-11-27](https://thehackernews.com/2026/11/unpatched-cacti-zero-day-enables-rce-in.html)). Cacti's GitHub advisory describes the same flaw for any logged-in user with the default Normal User realms, ending in full administrator ([Cacti, 2026-11-29](https://github.com/Cacti/cacti/security/advisories/GHSA-5x85-g4vc-gq53)).

**Exposure:** Cacti Core 1.2.31 with the Guest user enabled and set as the anonymous user, reachable from wherever an attacker can load the web interface; with the guest account off, any account holding the default Normal User permissions reaches the same flaw ([Cacti, 2026-11-29](https://github.com/Cacti/cacti/security/advisories/GHSA-5x85-g4vc-gq53)).

**Detection:** in web access logs, one client requesting the guest profile page, a profile update, a graph preview and a realtime graph in sequence; in the application log, a PHP warning about a non-numeric value in a graph display setting; in the Cacti database, a poller entry whose command is anything other than a normal poller command; on the host, new files written by the poller or web account, a shell or marker file among them ([RavenAI, 2026-11-26](https://ravenai.sh/blog/four-requests-to-shell-cacti); [watchTowr, 2026-11-26](https://watchtowr.com/intelligence/4http2root-cacti-zero-day-faq/)). Treat stored SNMP strings and device logins as exposed on a hit.

**Triage:** each request alone is ordinary guest behavior, so the stronger pivots are the non-numeric display-setting warning and a changed poller entry followed by a realtime-graph request ([RavenAI, 2026-11-26](https://ravenai.sh/blog/four-requests-to-shell-cacti)).

**Defender takeaway:** apply the 1.2.31 maintenance-branch fix out of cycle, since exploitation is reported and 1.2.32 is not out; until then disable the guest account, restrict the web interface to trusted internal networks and review poller entries for unexpected commands ([watchTowr, 2026-11-26](https://watchtowr.com/intelligence/4http2root-cacti-zero-day-faq/); [The Hacker News, 2026-11-27](https://thehackernews.com/2026/11/unpatched-cacti-zero-day-enables-rce-in.html)). A disabled guest account does not remove the authenticated variant, so treat every Normal User login as a path to administrator until the fix is in.

## Update — 2026-11-29T14:42:02Z

watchTowr now reports that 4HTTP2ROOT is being exploited in the wild and lists active exploitation captured through its Attacker Eye platform on 2026-11-27 ([watchTowr, 2026-11-26](https://watchtowr.com/intelligence/4http2root-cacti-zero-day-faq/)); on 2026-11-28 the same FAQ still said no exploitation in the wild had been reported as of 2026-11-27, and it was revised afterwards. Cacti developer Sean Mancini confirmed on 2026-11-28 that the fix is merged into the 1.2.31 maintenance branch ([BleepingComputer, 2026-11-27](https://www.bleepingcomputer.com/news/security/unpatched-cacti-zero-day-with-public-poc-gives-remote-code-execution/)), and The Hacker News lists the commits for that branch (pull request 9013), the 1.2.x branch and develop, with the official fix expected in Cacti 1.2.32 ([The Hacker News, 2026-11-27](https://thehackernews.com/2026/11/unpatched-cacti-zero-day-enables-rce-in.html)). Cacti's GitHub advisory GHSA-5x85-g4vc-gq53 describes the same unvalidated profile setting as an authenticated flaw open to any user with the default Normal User permissions, ending in full administrator ([Cacti, 2026-11-29](https://github.com/Cacti/cacti/security/advisories/GHSA-5x85-g4vc-gq53)), so turning the guest account off no longer closes the exposure on its own.

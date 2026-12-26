# Your mission (S1)

Which vulnerabilities entered *confirmed* in-the-wild exploitation in-window? Which new flaws carry the imminent-exploitation profile (pre-auth RCE on an exposed edge class plus a public PoC plus verified scanning, or mechanics that force the timeline)? A flaw the regular patch cycle handles is a one-line drop, except one that gives an unauthenticated network attacker control of an edge, mail, identity or management product, which your definition returns as an item. For every scheduled multi-product release in the window (Patch Tuesday, Oracle, SAP, Adobe, Fortinet, Ivanti, Cisco bundles, a CERT's multi-product bundle), which CVEs are exploited, publicly disclosed, or pre-auth network-reachable at CVSS ≥ 9.0? Each returns as an item or with a one-line drop reason, read from the vendor's own structured table (risk matrix, CSAF, update guide: for Microsoft one `msrc triage <YYYY-Mon>` prints every row at this bar, and for Oracle one `oracle triage <YYYY-Mon>`). Did a vendor or CERT revise an advisory a recent entry cites, or one behind an entry that still marks a CVE no-patch (replaced hotfix, new exploitation status, incomplete fix)? The revision watch at the end of your slice, when it ran, answers it mechanically: every cited advisory that changed since an earlier fire read it, with the lines the publisher added. Each one that moves what a defender does is an `update-of` item. Watchlisted products (the definition's § Organization watchlist duties). Shape: exploitation ground truth first (KEV, EUVD), then advisories and exploit research. Every candidate CVE pivots to the vendor advisory for component, prerequisites, affected and fixed versions, exploitation status with the named cluster, and passages.

# Slice S1 — 32 records (window 26 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row). An item marked `[covered? <term> → <entry>]` names a story that in-window entry carries (its parenthesis: whether the entry cites this publisher, and whether the item is dated after the entry's last update, v4.122): open it only when its title promises a development the entry lacks, which an uncited publisher or a later date makes likely (`coverage_lookup.py check` prints the entry), and when the term is a false match, triage it as new. A mark reading `<CVE> (older entry)` names an entry outside the coverage window that carries the CVE: news on it is most likely a development, an update record on that entry when it clears PD-11.

## advisories-ncsc-nl — NCSC-NL — Security Advisories [essential/active, essential, lookback 26 h, rss, rel A]
url https://advisories.ncsc.nl/rss/advisories
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-24

## anssi-fr — ANSSI / CERT-FR [essential/active, essential, lookback 26 h, api, rel A]
url https://www.cert.ssi.gouv.fr/ · feed https://www.cert.ssi.gouv.fr/feed/
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-24

## bsi-de — BSI Germany — CERT-Bund WID [essential/active, essential, lookback 26 h, rss, rel A]
url https://wid.cert-bund.de/content/public/securityAdvisory/rss · recipe `bsi-rss --hours 48 --feed`, probed as `bsi-rss --hours 48 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-24

## cert-eu — CERT-EU [essential/active, essential, lookback 26 h, api, rel A]
url https://cert.europa.eu/publications/security-advisories · feed https://cert.europa.eu/publications/security-advisories-rss
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-21

## cisa-advisories — CISA Cybersecurity Advisories [essential/active, essential, lookback 26 h, bridge, rel A]
url https://www.cisa.gov/news-events/cybersecurity-advisories · feed https://www.cisa.gov/cybersecurity-advisories/all.xml · recipe `cisa csaf-recent 10`
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-23

## cisa-kev — CISA Known Exploited Vulnerabilities Catalog [essential/active, essential, lookback 26 h, api, rel A]
url https://www.cisa.gov/known-exploited-vulnerabilities-catalog
notes ….08.18 and the four 2026-08-18 additions; the feed path works when every cisa.gov HTML path 403s. | 2026-09-30 (v4.18): KEV stays on `cisa-kev`, which reads in-container with no reader. CLAUDE.md now allows WebFetch on cisa.gov pages that have no structured recipe (news, alerts, directives), so the older 'Do NOT call WebFetch on cisa.gov' line applies to the KEV feed only. (2026-09-30T0634Z-audit)

## enisa-euvd — ENISA EU Vulnerability Database (EUVD) [essential/active, essential, lookback 26 h, api, rel A]
url https://euvd.enisa.europa.eu/ · recipe `enisa-euvd window --hours 48`
notes …ads the window itself with `fetch_source.py enisa-euvd window --hours <window>` (the search API paged, every record at 9.0+ published in the window plus the exploited listing's updates, compact rows) and closes slice.S1.md with it, CVEs already in cves_seen folded. The `recent` listings return eight rows each and are a spot check only. Drill a row through the vendor advisory its record references.

## ncsc-ch-security-hub — NCSC Switzerland — Cyber Security Hub (CSH) / GovCERT.ch [essential/active, essential, lookback 26 h, api, rel A]
url https://security-hub.ncsc.admin.ch/#/dashboard · recipe `ncsc-csh recent 1 --json`, probed as `ncsc-csh recent 60 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-24

## ncsc-uk — NCSC UK [essential/active, essential, lookback 26 h, bridge, rel A]
url https://www.ncsc.gov.uk/section/keep-up-to-date/reports-advisories · feed https://www.ncsc.gov.uk/api/1/services/v1/all-rss-feed.xml
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-16

## fortinet-psirt — Fortinet FortiGuard PSIRT advisories [essential/active, essential, lookback 26 h, rss, rel A]
url https://fortiguard.fortinet.com/psirt · feed https://filestore.fortinet.com/fortiguard/rss/ir.xml
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-14

## msrc-update-guide — Microsoft Security Response Center, Security Update Guide [essential/active, essential, lookback 26 h, api, rel A]
url https://msrc.microsoft.com/update-guide · recipe `msrc recent 10`, probed as `msrc recent 60 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-23

## paloalto-psirt — Palo Alto Networks Security Advisories [essential/active, essential, lookback 26 h, rss, rel A]
url https://security.paloaltonetworks.com/ · feed https://security.paloaltonetworks.com/rss.xml
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-24

## watchtowr-intelligence — watchTowr Intel (Rapid Reaction bulletins and Vulnerability FAQ pages) [essential/active, essential, lookback 26 h, bridge, rel B]
url https://watchtowr.com/intelligence/ · feed https://watchtowr.com/feed/
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-17

## aikido-security — Aikido Security (aikido.dev) [standard/active, new, lookback 26 h, rss, rel B]
url https://www.aikido.dev/blog · feed https://www.aikido.dev/blog/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-25 Best deception technology vendors in 2027: 11 honeypot and decoy tools compared <https://www.aikido.dev/blog/deception-technology-vendors>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## depthfirst — depthfirst.com (security research blog) [standard/active, new, lookback 26 h, rss, rel C]
url https://depthfirst.com · feed https://depthfirst.com/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-25 The anacron Backdoor: How a Security Feature Hid a Path to Root <https://depthfirst.com/post/anacron-backdoor-debian-ubuntu>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## mysites-guru — mySites.guru (Joomla/WordPress fleet security) [standard/active, new, lookback 26 h, rss, rel B]
url https://mysites.guru/blog/ · feed https://mysites.guru/rss.xml
probe: new, 7 unseen in-window item(s)
  - 2026-12-26 How Not to Do a Security Release: JS Jobs 1.6.0 <https://mysites.guru/blog/js-jobs-1-6-0-security-release/>
  - 2026-12-25 How Not to Do a Security Release: ContentBuilder NG 6.1.23 <https://mysites.guru/blog/how-not-to-do-security-releases-contentbuilder-ng/>
  - 2026-12-25 Adminer 6.3.4 Fixes a Login Page Flaw That Lets Anyone Run Code on Your Server <https://mysites.guru/blog/adminer-6-3-4-pre-auth-rce/>
  - 2026-12-25 JS Jobs 1.5.9 for Joomla: Older Versions Let Anyone Download CVs <https://mysites.guru/blog/js-jobs-1-5-9-security-release/>
  - 2026-12-25 EasyCalcCheck Plus 5.2.6.2 and 6.2.1.1 Security Release <https://mysites.guru/blog/easycalccheck-plus-5-2-6-2-6-2-1-1-security-release/>
  - 2026-12-25 EasyDiscuss 5.0.19 Security Release: Ten Issues, and an Update Package With No Fixes <https://mysites.guru/blog/easydiscuss-5-0-19-security-release/>
  - 2026-12-25 TZ Portfolio+ 2.7.6 Fixes a No-Login SQL Injection, but Setup Fails on Joomla 4 <https://mysites.guru/blog/tz-portfolio-2-7-6-5-1-1-security-fixes/>
notes …udits (2026-07-26, 08-02, 08-24) recovered a miss from this stream. `https://mysites.guru/rss.xml` returns HTTP 200 with dated items over direct transport (verified 2026-08-24). Do NOT re-pin to jina.

## pwn-ai — PWN.AI (Nigusu Kasahun) [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://pwn.ai/blog/ · recipe `sitemap https://pwn.ai/sitemap.xml --prefix https://pwn.ai/blog/`
probe: new, 3 unseen in-window item(s), 1 already cited, 6 triaged and dropped by an earlier fire (`--items pwn-ai` lists them) — an earlier fire's probe listed every unseen page: each lastmod moved on an old page, a revision or a re-save, so open one only where a revision would matter (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-25 cve 2025 54322 zeroday unauthenticated root rce affecting 70 000 hosts <https://pwn.ai/blog/cve-2025-54322-zeroday-unauthenticated-root-rce-affecting-70-000-hosts> [listed before: its lastmod moved, not a new post]
  - 2026-12-25 select your own origin spoofing chrome s address bar with native ui <https://pwn.ai/blog/select-your-own-origin-spoofing-chrome-s-address-bar-with-native-ui> [listed before: its lastmod moved, not a new post]
  - 2026-12-25 the search for agi through security and novelity <https://pwn.ai/blog/the-search-for-agi-through-security-and-novelity> [listed before: its lastmod moved, not a new post]
notes …e health check reads it inside the container (extract+direct), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## tenable-research — Tenable Research [standard/active, new, lookback 26 h, rss, rel B]
url https://www.tenable.com/blog · feed https://feeds.feedburner.com/tenable/qaXL
probe: new, 2 unseen in-window item(s)
  - 2026-12-25 CVE-2026-159651: Frequently asked questions about the anacron supply chain backdoor <https://www.tenable.com/blog/cve-2026-159651-frequently-asked-questions-about-the-anacron-supply-chain-backdoor> [covered? CVE-2026-159651 → 2026-12-25/cve-2026-159651-backdoor-in-debian-anacron-since-december (publisher not cited, older than its last update)]
  - 2026-12-24 Frequently asked questions about PaperCut NG/MF zero-day vulnerabilities <https://www.tenable.com/blog/frequently-asked-questions-about-papercut-ngmf-zero-day-vulnerabilities> [covered? papercut ng → 2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing (publisher not cited, older than its last update)]
notes …with zero static post links, but the shell itself advertises the real feed: rss_url set to https://feeds.feedburner.com/tenable/qaXL (verified: 10 full-body dated items). fetch_method switched to rss.

## ruby-lang-news — Ruby (ruby-lang.org news and security announcements) [standard/active, new, lookback 26 h, rss, rel A]
url https://www.ruby-lang.org/en/news/ · feed https://www.ruby-lang.org/en/feeds/news.rss
probe: new, 1 unseen in-window item(s)
  - 2026-12-25 Ruby 4.1.0 Released <https://www.ruby-lang.org/en/news/2026/12/25/ruby-4-1-0-released/>
notes …26-10-23 advisory on the Onigmo regexp fixes behind four GitLab critical CVEs). PHP2Shell, Node2Shell and the Ruby regexp fixes in one week make runtime advisories a recurring gap beside php-net-news.

## oss-security — oss-security mailing list (openwall.com) [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.openwall.com/lists/oss-security/ · feed https://seclists.org/rss/oss-sec.rss
probe: new, 9 unseen in-window item(s)
  - 2026-12-25 Re: backdoor in upstream anacron since Dec 2025 <https://seclists.org/oss-sec/2026/q4/1336>
  - 2026-12-25 Re: backdoor in upstream anacron since Dec 2025 <https://seclists.org/oss-sec/2026/q4/1335>
  - 2026-12-25 Re: backdoor in upstream anacron since Dec 2025 <https://seclists.org/oss-sec/2026/q4/1334>
  - 2026-12-25 Re: figlet 2.2.5: heap out-of-bounds read in addchar() via crafted FIGfont (.flf) [CVE request] <https://seclists.org/oss-sec/2026/q4/1333>
  - 2026-12-25 Re: backdoor in upstream anacron since Dec 2025 <https://seclists.org/oss-sec/2026/q4/1332>
  - 2026-12-25 Re: backdoor in upstream anacron since Dec 2025 <https://seclists.org/oss-sec/2026/q4/1331>
  - 2026-12-25 Re: backdoor in upstream anacron since Dec 2025 <https://seclists.org/oss-sec/2026/q4/1330>
  - 2026-12-25 wolfSSL <= 5.9.4: client certificate authentication bypasses and out-of-bounds writes fixed without CVE; wolfCrypt FIPS 140-3 conformance <https://seclists.org/oss-sec/2026/q4/1329>
  - 2026-12-25 [No CVE] VotingWorks VxSuite: missing authorization, sync event forgery and unsigned configuration in VxPollbook; script execution in VxDesign <https://seclists.org/oss-sec/2026/q4/1328>
notes … index https://www.openwall.com/lists/oss-security/<YYYY>/<MM>/ reads cleanly with extract and lists every post of the month (from the demoted duplicate openwall-oss-security, 2026-12-02T2049Z-intel).

## picus-security-blog — Picus Security Blog [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.picussecurity.com/resource/blog · recipe `sitemap https://www.picussecurity.com/sitemap.xml --prefix https://www.picussecurity.com/resource/blog/`
probe: new, 4 unseen in-window item(s) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-25 mcp security testing how to test mcp servers and agent tools for abuse <https://www.picussecurity.com/resource/blog/mcp-security-testing-how-to-test-mcp-servers-and-agent-tools-for-abuse>
  - 2026-12-25 what changed in australias cyber crisis <https://www.picussecurity.com/resource/blog/what-changed-in-australias-cyber-crisis>
  - 2026-12-25 ctem vs vulnerability management vs rbvm what actually changes <https://www.picussecurity.com/resource/blog/ctem-vs-vulnerability-management-vs-rbvm-what-actually-changes> [listed before: its lastmod moved, not a new post]
  - 2026-12-25 how to measure a ctem program kpis roi and security posture <https://www.picussecurity.com/resource/blog/how-to-measure-a-ctem-program-kpis-roi-and-security-posture> [listed before: its lastmod moved, not a new post]
notes …urce` lists the posts. | 2026-12-02 (platform review, v4.40): health_cmd is a sitemap scoped to the publication path, so plan_sweep probes this feedless source and source_health reads the same listing

## ubuntu-usn — Ubuntu Security Notices (Canonical) [standard/active, new, lookback 26 h, rss, rel A]
url https://ubuntu.com/security/notices · feed https://ubuntu.com/security/notices/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-25 USN-9926-1: Anacron vulnerability <https://ubuntu.com/security/notices/USN-9926-1>
notes …y/CVE-<id> lists fixed builds per release and reads with `extract`. | 2026-11-24 intel fire (v4.25): promoted candidate to active: cited by 3 or more distinct runs (state digest sources.promotion_due)

## seppmail-status — SEPPmail status page (seppmail.statuspal.eu) [standard/candidate, rotation, lookback 29 h, bridge, rel A]
url https://seppmail.statuspal.eu/
notes …Added 2026-12-25T0355Z-intel: first-hand incident notices from the Swiss mail-gateway vendor (GINA attacks of 2026-12-23 published here before any advisory); reads with extract.

## calif-codex — Calif / Codex security research (blog.calif.io) [standard/active, rotation, lookback 26 h, bridge, rel B]
url https://calif.io/research · feed https://blog.calif.io/feed · recipe `extract https://calif.io/research`
probe: stale-feed — 2026-10-16
notes …ce.py extract https://calif.io/research` is a clean dated listing and a better recipe than the Substack feed (feed newest 2026-10-16, listing newest 2026-10-29). | 2026-12-16 2026-12-16 (2026-12-16T0355Z-intel): source_health read the Substack feed (newest 2026-10-16) while the research listing carries Java4Shell (2026-11-17) and OEMpocalypse Part 2 (2026-11-26); health_cmd now reads that listing.

## ccb-belgium — Centre for Cybersecurity Belgium (CCB) [standard/active, rotation, lookback 26 h, bridge, rel A]
url https://ccb.belgium.be/advisories
notes …ch exposes /advisories/<slug> hrefs and each warning page then reads with `extract`. | 2026-12-06 extract and url --direct 403 (Akamai), WebFetch 403; `fetch_source.py url <advisories URL>` without --direct (reader fallback) lists /advisories/<slug> hrefs with dates. | 2026-12-18 2026-12-18: working recipe is url https://ccb.belgium.be/advisories without --direct; the --direct transport is blocked

## censys-blog — Censys Research [standard/active, rotation, lookback 26 h, rss, rel B]
url https://censys.com/resources/blog/ · feed https://censys.com/feed/ · recipe `sitemap https://censys.com/blog/ --prefix https://censys.com/blog/`
probe: baseline — first read of a sitemap without dates: its 16 pages are recorded, and the next fire's probe lists the pages added since
notes …hod webfetch -> rss: its feed reads directly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled. | 2026-12-25 2026-12-25 platform review: feed misses research posts of 2026-12-22 and 12-23, the listing (undated, compared with the last read) carries them.

## ellio-threat-research — ELLIO Threat Research Lab [standard/candidate, rotation, lookback 26 h, bridge, rel B]
url https://ellio.tech/en/blog/ · feed https://ellio.tech/en/blog/feed.xml · recipe `extract https://ellio.tech/en/blog/node2shell-cve-2026-111497-rce-on-stock-nodejs-builds/`
probe: stale-feed — 2026-10-25
notes …xtract <post URL>` reads a post. Candidate: promote to active after 3 contributing runs. | 2026-12-02 2026-12-02 (platform review, v4.40): rss_url set from feed autodiscovery, so the probe reads this record every fire instead of waiting for rotation (29 dated items, newest 2026-10-25). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## hivepro-threat-advisories — Hive Pro (threat advisories) [standard/candidate, rotation, lookback 26 h, bridge, rel C]
url https://www.hivepro.com/threat-advisory/
notes …Added 2026-12-16T0355Z-intel: origin of the 2026-12-10 first-hand account of AI-assisted exploitation of vCenter CVE-2026-123903 (SSO directory dump, STS key theft) that the CISA KEV addition of 2026-12-15 corroborated, found only through the S1 ledger. The listing and article pages read cleanly with `extract`; no feed probed.

## horizon3-ai — Horizon3.ai (Attack Research / NodeZero) [standard/active, rotation, lookback 26 h, webfetch, rel B, health webfetch-only: read it with `WebFetch`]
url https://horizon3.ai/attack-research/ · feed https://horizon3.ai/feed/
probe: failed — feed unreadable: direct=(upstream HTTP 403), the reader was not tried (--no-jina)
  the host refuses or stalls this container: read the listing with `WebFetch` (the record's fetch method, outbound-links template), and each post with `extract` first
notes …rch listing returns each post's date and href with a truncated excerpt, enough to date posts and spot CVE ids. | 2026-12-20 2026-12-20 audit: WebFetch with the outbound-links template read the attack-research listing: items dated 2026-12-09 to 2026-12-14 (IIS CVE-2026-105519, NemesIIS, Cacti H3-2026-0093, WP Rocket, Jira, vCenter, Oracle EBS), current and on topic; every CVE among them is covered.

## karimi-honeypot-data — Adel Karimi (Perplexity), honeypot-data reports [standard/active, rotation, lookback 26 h, bridge, rel B]
url https://github.com/0x4D31/honeypot-data/tree/main/reports/php2shell · feed https://github.com/0x4D31/honeypot-data/commits/main.atom · recipe `url --direct https://api.github.com/repos/0x4D31/honeypot-data/commits?path=reports&per_page=3`
probe: stale-feed — 2026-10-26
notes …t` of the GitHub blob page (which falls through to the empty jina reader pool and reports needs-content-fix) to the dated commits API `url --direct 'https://api.github.com/repos/0x4D31/honeypot-data/commits?path=reports&per_page=3'`, which reads with no credit (newest commit 2026-10-26). | 2026-12-03 (platform review): the repository's commit Atom feed dates every report added. The probe reads it.

## msrc-blog — Microsoft Security Response Center (MSRC) [standard/active, rotation, lookback 26 h, bridge, rel A]
url https://www.microsoft.com/en-us/msrc/blog
notes …d 0 bytes in a probe when the jina key pool answered HTTP 402; retry after the pool is refilled or read posts with `extract`. | 2026-12-03 (platform review, v4.64): fetch_method webfetch -> bridge: the health check reads it inside the container (extract+direct), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## vulncheck-advisories — VulnCheck advisories (CNA) [standard/active, rotation, lookback 26 h, bridge, rel B]
url https://www.vulncheck.com/advisories
notes …Added 2026-12-19T0355Z-intel: CNA records for open-source products that vendors publish only as GitHub commits (Nextcloud 2FA bypass CVE-2026-155682 in this fire). Reads with extract. | 2026-12-19 (2026-12-19T0355Z-intel): promoted candidate to active, cited by published entries from 22 distinct runs (latest 2026-12-10T0355Z-intel; sources.promotion_due)

## enisa-euvd window (read by the planner: do not fetch the listings again)
Triage these lines like probe items: drill a record only when its product and mechanics can clear PD-11(b) (exploited, or pre-auth RCE on an exposed edge class with a public PoC and verified scanning, or mechanics that force the timeline, on a product the constituency runs), through the vendor advisory its record references. A CVE already in cves_seen is covered ground: `coverage_lookup.py check` before treating it as new.
critical (9.0+) published 2026-12-25T00:55 to 2026-12-26T03:55 UTC: 16 record(s), 16 with no CVE in cves_seen
  - EUVD-2026-167279 CVE-2026-150061 9.1 · Haivision  Streamhub <4.4.9 · published 2026-12-25T23:43 · ref https://www.haivision.com/products/streamhub-receiver-decoder/ · Haivision (Aviwest) Streamhub before 4.4.9 allows remote command execution. Poor neutralization/sanitization of an input
  - EUVD-2026-167278 CVE-2026-150062 9.8 · Haivision  Streamhub <4.0.0 · published 2026-12-25T23:42 · ref https://www.haivision.com/products/streamhub-receiver-decoder/ · Aviwest (Haivision) Streamhub before 4.0.0 allows authentication bypass . A hardcoded value can be used to forge a JWT, 
  - EUVD-2026-167330 CVE-2026-160086 9.3 · goauthentik authentik 2026.8.0 <2026.8.7; goauthentik authentik <2026.5.9 · published 2026-12-26T02:04 · ref https://github.com/goauthentik/authentik/security/advisories/GHSA-55mc-jpww-xm3p · authentik before 2026.5.9 and 2026.8.0 before 2026.8.7 contains an authentication bypass vulnerability in the proxy outp
  - EUVD-2026-167329 CVE-2026-160087 9.4 · goauthentik authentik 2026.8.0 <2026.8.7; goauthentik authentik <2026.5.9 · published 2026-12-26T02:04 · ref https://github.com/goauthentik/authentik/security/advisories/GHSA-6v2c-352p-ghmw · authentik before 2026.5.9 and 2026.8.0 before 2026.8.7 contains an authentication bypass vulnerability in OAuth2 federat
  - EUVD-2026-167270 CVE-2026-108172 9.6 · Docusnap <14.0.2895.26300; Docusnap 15 <15.0.528.26302 · published 2026-12-25T22:41 · ref https://www.redteam-pentesting.de/advisories/rt-sa-2026-002 · Docusnap Server 15 before 15.0.528.26302 used an insecure JSON deserialization setting for processing snapshots supplied
  - EUVD-2026-166945 CVE-2026-159640 9.4 · dokploy 0.28.0 <0.31.0 · published 2026-12-25T02:51 · ref https://github.com/Dokploy/dokploy/security/advisories/GHSA-phrr-h3mm-9vp6 · Dokploy 0.28.0 before 0.31.0 contains an OS command injection and path traversal vulnerability in generateApplyPatchesCo
  - EUVD-2026-167276 CVE-2026-112890 9.3 · InfoScale License Management Service <9.2.0 · published 2026-12-25T23:32 · ref https://www.infoscale.com · InfoScale License Management Service (LMS) 9 before 9.2.0 allows OS command injection.
  - EUVD-2026-167022 CVE-2026-113346 9.3 · NEC Platforms, Ltd UC Suite Contact Center, UC Suite InControl V7.7.3 and earlier · published 2026-12-25T05:29 · ref https://jpn.nec.com/security-info/secinfo/nv26-007_en.html · Missing Critical Step in Authentication in NEC Platforms,Ltd UNIVERGE SV9100 UC Suite V7.7.3 and earlier allows an unaut
  - EUVD-2026-167323 CVE-2026-160093 9.3 · OpenSignLabs OpenSign <3.3.1 · published 2026-12-26T02:04 · ref https://github.com/OpenSignLabs/OpenSign/commit/602c05caba444664b5978154afceadfbdca134a1 · OpenSign before 3.3.1 contains a missing authorization vulnerability in the Parse class defaultdata_Otp that allows unau
  - EUVD-2026-167280 CVE-2026-103052 9.8 · RSA Authentication Manager 8.9 <8.9 P4; RSA Authentication Manager <8.7 SP2 P8; RSA Authentication Manager 8.8 <8.8 P5 · published 2026-12-25T23:59 · ref https://community.rsa.com/s/article/RSA-Authentication-Manager-Patch-Updates · In RSA Authentication Manager before 8.9 P4, there is an unauthenticated remote code execution chain in the CT-KIP web s
  - EUVD-2026-167073 CVE-2026-143802 9.3 · Vestel Smart Life API 0.3.19.0 ≤0.3.49.0 · published 2026-12-25T06:59 · ref https://firebasestorage.googleapis.com/v0/b/vestel-shield.firebasestorage.app/o/PRODUCTION%2F5%2FVSA-5.pdf?alt=media · Authorization Bypass Through User-Controlled Key vulnerability in the Vestel Smart Life API, part of the vendor-hosted V
  - EUVD-2026-167334 CVE-2026-160082 9.1 · jackc pgx 5.0.0 <5.14.0 · published 2026-12-26T02:04 · ref https://github.com/jackc/pgx/security/advisories/GHSA-w722-7wvf-5whx · jackc pgx 5.0.0 before 5.14.0 contains an improper certificate host validation vulnerability in configTLS() in pgconn/co
  - EUVD-2026-167275 CVE-2026-110355 9.2 · pirobase-imperia imperia CMS <11.8.0 · published 2026-12-25T23:23 · ref https://www.pirobase-imperia.com/de/solutions/imperia-cms · In imperia CMS before 11.8.0, the unauthenticated cgi-bin/site_active.pl endpoint passes request parameters directly int
  - EUVD-2026-167326 CVE-2026-160090 9.4 · schorschii OCO-Server <1.3.0 · published 2026-12-26T02:04 · ref https://github.com/schorschii/OCO-Server/security/advisories/GHSA-x23j-pmvw-x9gj · OCO-Server before 1.3.0 contains an incorrect authorization vulnerability in CoreLogic::createDeploymentRule() and editD
  - EUVD-2026-167127 CVE-2026-159700 9.3 · OPNsense core 4.0.0 <4.6.5 · published 2026-12-25T11:05 · ref https://github.com/tastyigniter/TastyIgniter/security/advisories/GHSA-w28g-2xc8-2wgg · TastyIgniter core 4.0.0 before 4.6.5 contains a stored cross-site scripting vulnerability in the admin Table widget that
  - EUVD-2026-167328 CVE-2026-160088 9.2 · teableio teable <2026-11-26T23-38-15Z.4093 · published 2026-12-26T02:04 · ref https://github.com/teableio/teable/security/advisories/GHSA-qfcw-c8c7-m94m · Teable before 2026-11-26T23-38-15Z.4093 contains an improper authentication vulnerability in AppleStrategy.readProfile()
exploited listing, updated in the window: 0 record(s)

# Revised advisories behind covered entries — 13 changed of 359 watched (23 seeded, 9 unreadable, 314 unchanged)

Dated after its entry last moved (the page says it changed on a day after every citing entry's last update, and no fire compared that revision: its first snapshot came later). Read the page's update log or revision notes with `--grep` on the cached copy and triage the change like a revised advisory below:
- https://support.servicenow.com/kb?id=kb_article_view&sysparm_article=KB3241765 (2026-12-20/servicenow-ai-platform-cve-2026-138442-unauthenticated): the page says 2026-12-22, the entry last moved 2026-12-20
- https://www.papercut.com/kb/Main/advance-notice-papercut-ng-mf-security-update-scheduled-for-tuesday-29-december-2026/ (2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing): the page says 2026-12-29, the entry last moved 2026-12-25

Each page below is cited by the named entry and changed since the fire named read it. The fresh read is in this run's cache: `fetch_source.py --run <run-id> --grep '<term>' cached <URL>` prints its matching passages without a download (for a page shown `read as` a twin, pass the twin URL). Triage each on its added lines first: return an `update-of:<entry-id>` item only when the change moves what a defender does (exploitation status or attribution, a fixed version or its date added or replaced, a product or version moved into or out of the affected list, severity, a workaround withdrawn), after checking the entry does not already carry it, and name the revision as the page prints it. A line marked `!` is the publisher's own revision note, a dated note saying what the revision added or a row moving products or fixes: a clause resting on what it added names that revision and its date, and it is never churn until you have checked every product and version it names against the entry's wording. A page whose added lines name a product, a fixed build or an upgrade target is dropped only with its own reason (v4.148: the 2026-12-18 and 12-19 fires dropped Cisco ASA v1.1, Siemens SSA-810379 V1.2 and a Barracuda revision in a lumped list, and each had added a product, a configuration or a changed fix the entries lacked): name the line you checked and where the entry already says it. A fix counts as already in the entry only when the entry carries its condition too (a paid subscription, an edition, a branch, a configuration), not only the fixed version. Navigation, styling and re-dated boilerplate are dropped. Removed lines are counted, never stored (a snapshot keeps line hashes only, so no file holds the old text): compare the added lines with the entry's own wording, and `--grep` the cached page for the rest (`fetch_source.py --run <run-id> --grep '<regex>' cached <URL>`). Record the outcome in one source_ledger row `{ id: revision-watch, attempted: true, in_horizon_items: <changed>, returned: <items>, note: "<host>: <one-word reason>; …" }`.

## https://access.redhat.com/hydra/rest/securitydata/cve/CVE-2026-99362.json
entries 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root · +166/−1 lines since 2026-12-25T0355Z-intel (2026-12-25)
  + "affected_release": [
  + "package": "kpatch-patch",
  + "product_name": "Red Hat Enterprise Linux 10.0 Extended Update Support",
  + "product_name": "Red Hat Enterprise Linux 10.2 Extended Update Support",
  + "product_name": "Red Hat Enterprise Linux 8.4 Advanced Mission Critical Update Support",
  + "product_name": "Red Hat Enterprise Linux 8.4 Extended Update Support Long-Life Add-On",
  + "product_name": "Red Hat Enterprise Linux 8.6 Advanced Mission Critical Update Support",
  + "product_name": "Red Hat Enterprise Linux 8.6 Extended Update Support Long-Life Add-On",
  + … 158 more added lines (read the cached page)

## https://hol.org/blog/cve-2026-126124-ivanti-itsm-rce
entries 2026-12-13/cve-2026-126124-ivanti-it-service-management-unauthenticated · +4/−7 lines since 2026-12-25T0355Z-intel (2026-12-25)
  + date_modified: "2026-12-26" # JSON-LD dateModified
  + ## Know when something you run becomes a target
  + Pick what you run. New security issues in it arrive in your Slack, Teams or Discord.
  + [See the alerts](https://hol.org/security/alerts?source_surface=blog_bridge)

## https://mysites.guru/blog/regular-labs-library-joomla-3-file-include-cve-2026-149344/
entries 2026-12-18/cve-2026-149344-regular-labs-library-for-joomla-3 · +3/−2 lines since 2026-12-23T0355Z-intel (2026-12-23)
  + date_modified: "2026-12-25" # JSON-LD dateModified
  + On 25 December 2026 a site owner sent us a longer version of the name: `rl_` followed by eight characters, each 0 to 9 or a to f, in the web root of a Joomla 3 site running library 23.9.3039. The file was dated 22 Decemb
  + - `rl_` plus six digits, `rl_` plus eight characters from 0 to 9 and a to f, `rl_fm_` plus six digits, `rlu_q1.php`, `rlu_w2.php` or `xb33_v7.php` in the web root.

## https://previdian.com/CVE-2026-145705
entries 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · +11/−11 lines since 2026-12-25T0355Z-intel (2026-12-25)
  + Updated 26 Dec 2026
  + CVE-2026-145705 exploitation attempts over the last 18 days
  + Yes. Previdian sensors have observed 83 exploitation attempts, 16 unique attacker IPs, and 11 countries targeting CVE-2026-145705. First observed Dec 10, 2026; last observed Dec 25, 2026. Listed in CISA KEV. Also reporte
  + 83
  + 16
  + 26 Dec
  + 25 Dec 2026
  + First observed 10 Dec 2026 · Last observed 25 Dec 2026
  + … 3 more added lines (read the cached page)

## https://previdian.com/CVE-2026-155121
entries 2026-12-04/mitel-misa-2026-0015-micollab-and-mivb-svi-vulnerabilities · +9/−8 lines since 2026-12-25T0355Z-intel (2026-12-25)
  + Updated 26 Dec 2026
  + Yes. Previdian sensors have observed 175 exploitation attempts, 69 unique attacker IPs, and 19 countries targeting CVE-2026-155121. First observed Dec 24, 2026; last observed Dec 25, 2026. Confidence is confirmed.
  + 175
  + 69
  + 26 Dec
  + 2
  + "epss_score": 0.07027,
  + "sensor_telemetry": { "attempts": 175, "sensors": 29 }
  + … 1 more added lines (read the cached page)

## https://socradar.io/blog/us-government-exploitation-nemesiis-cve-2026-142748/
entries 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · +2/−2 lines since 2026-12-22T0355Z-intel (2026-12-22)
  + The files record access to the web servers themselves, with no sign of lateral movement, Active Directory compromise, [ransomware](https://socradar.io/glossary/ransomware/) or bulk data theft. Three details widen the ris
  + A second public NemesIIS tool, documented in Chinese, was cloned into its own folder and copied into the working directory. From there, the operator built **their own variants**: [WAF](https://socradar.io/glossary/web-ap

## https://watchtowr.com/intelligence/nfs2root-linux-nfs-cve-2026-99362-faq/
entries 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root · +7/−6 lines since 2026-12-06T1406Z-audit (2026-12-06)
  + date_modified: "2026-12-25" # JSON-LD dateModified
  + Update the Linux kernel to the fixed version for the running branch, such as 6.12.117, 6.18.61 or 7.3.2, then reboot. Distribution kernels need the vendor update listing this CVE. Workarounds exist: limit access to tcp p
  + 3. Update affected hosts to the fixed kernel version listed for their branch, or install the distribution update that lists this CVE.
  + 6. Restrict tcp port 2049 to the storage network or turn off NFSv4.1 and 4.2 on hosts that cannot be patched yet.
  + - [Rapid Reaction](https://watchtowr.com/platform/rapid-reaction/) identified exposure to this vulnerability across the watchTowr client base, giving teams the time they need to act.
  + | Linux kernel mainline | 3.16 up to but not including 7.4 | 7.4 |
  + 1. Identify all Linux hosts running the in-kernel NFS server, nfsd, with NFSv4.1 or 4.2 enabled.

## https://opensec.in/blog/nfs2root-cve-2026-99362
entries 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root · +0/−1 lines since 2026-12-14T0355Z-intel (2026-12-14) · no signal words

## https://security.business.xerox.com/wp-content/uploads/2026/11/Xerox_Security_Bulletin_XRX26-016_PHP2Shell_CVE-2026-109618_CVE-2026-109619_v8.pdf
entries 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november · +0/−11 lines since 2026-12-25T0355Z-intel (2026-12-25) · no signal words

## https://security.business.xerox.com/wp-content/uploads/2026/12/Xerox-Security-Bulletin-XRX26-023-for-NemesIIS-CVE-2026-142748.pdf
entries 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · +0/−11 lines since 2026-12-25T0355Z-intel (2026-12-25) · no signal words

## https://securitydocs.business.xerox.com/wp-content/uploads/2026/11/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v6.pdf
entries 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november · +0/−11 lines since 2026-12-25T0355Z-intel (2026-12-25) · no signal words

## https://securitydocs.business.xerox.com/wp-content/uploads/2026/11/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v7.pdf
entries 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november · +0/−11 lines since 2026-12-25T0355Z-intel (2026-12-25) · no signal words

## https://www.ncsc.gov.ie/pdfs/2612150283_CVE-2026-151937.pdf
entries 2026-12-16/cve-2026-151937-draytek-vigor2962-vigor3910-and-vigor3912 · +0/−11 lines since 2026-12-25T0355Z-intel (2026-12-25) · no signal words

Unreadable this fire (the snapshot keeps the last good read; open one by hand only when its entry's exploitation or fix status rests on it): https://status.n-able.com/2026/11/10/n-central-2026-4-hf2-release-notes/ (fetch_source: all transports failed for https://status.n-able.com/2026/11/10/n-central-2026-4-hf2-release-notes/: direct=(direct HTTP 403, 1863 B); trafilatura=); https://status.n-able.com/2026/11/16/n-central-2026-4-hf3-release-notes/ (fetch_source: all transports failed for https://status.n-able.com/2026/11/16/n-central-2026-4-hf3-release-notes/: direct=(direct HTTP 403, 1863 B); trafilatura=); https://status.n-able.com/2026/12/14/n-central-2026-4-2-release-notes/ (fetch_source: all transports failed for https://status.n-able.com/2026/12/14/n-central-2026-4-2-release-notes/: direct=(direct HTTP 403, 1863 B); trafilatura=(n); https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/dsa-2025-03-01/ (fetch_source: all transports failed for https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/dsa-2025); https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/dsa-2026-12-02/ (fetch_source: all transports failed for https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/dsa-2026); https://www.drupal.org/psa-2026-12-21 (fetch_source: all transports failed for https://www.drupal.org/psa-2026-12-21: direct=(direct hit returned an anti-bot/challenge body); trafilatura=(no readable); https://www.drupal.org/sa-core-2026-020 (fetch_source: all transports failed for https://www.drupal.org/sa-core-2026-020: direct=(direct hit returned an anti-bot/challenge body); trafilatura=(no readab); https://www.upwind.io/blog/java4shell-what-we-know-now-and-what-comes-next/ (fetch_source: all transports failed for https://www.upwind.io/blog/java4shell-what-we-know-now-and-what-comes-next/: direct=(direct HTTP 429, 25209 B); trafilat); https://www.w3.org/blog/2026/security-incident-of-19-20-december-2026/ (fetch_source: all transports failed for https://www.w3.org/blog/2026/security-incident-of-19-20-december-2026/: direct=(direct HTTP 403, 5991 B); trafilatura=(n)

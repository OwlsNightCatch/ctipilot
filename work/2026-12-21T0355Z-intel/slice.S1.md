# Your mission (S1)

Which vulnerabilities entered *confirmed* in-the-wild exploitation in-window? Which new flaws carry the imminent-exploitation profile (pre-auth RCE on an exposed edge class plus a public PoC plus verified scanning, or mechanics that force the timeline)? A flaw the regular patch cycle handles is a one-line drop. For every scheduled multi-product release in the window (Patch Tuesday, Oracle, SAP, Adobe, Fortinet, Ivanti, Cisco bundles, a CERT's multi-product bundle), which CVEs are exploited, publicly disclosed, or pre-auth network-reachable at CVSS ≥ 9.0? Each returns as an item or with a one-line drop reason, read from the vendor's own structured table (risk matrix, CSAF, update guide: for Microsoft one `msrc triage <YYYY-Mon>` prints every row at this bar, v4.115, and for Oracle one `oracle triage <YYYY-Mon>`, v4.117). Did a vendor or CERT revise an advisory a recent entry cites, or one behind an entry that still marks a CVE no-patch (replaced hotfix, new exploitation status, incomplete fix)? The revision watch at the end of your slice answers it mechanically: every cited advisory that changed since an earlier fire read it, with the lines the publisher added. Each one that moves what a defender does is an `update-of` item. Watchlisted products (the definition's § Organization watchlist duties). Shape: exploitation ground truth first (KEV, EUVD), then advisories and exploit research. Every candidate CVE pivots to the vendor advisory for component, prerequisites, affected and fixed versions, exploitation status with the named cluster, and passages.

# Slice S1 — 31 records (window 26 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row). An item marked `[covered? <term> → <entry>]` names a story that in-window entry carries (its parenthesis: whether the entry cites this publisher, and whether the item is dated after the entry's last update, v4.122): open it only when its title promises a development the entry lacks, which an uncited publisher or a later date makes likely (`coverage_lookup.py check` prints the entry), and when the term is a false match, triage it as new. A mark reading `<CVE> (older entry)` names an entry outside the coverage window that carries the CVE: news on it is most likely a development, an update record on that entry when it clears PD-11.

## advisories-ncsc-nl — NCSC-NL — Security Advisories [essential/active, essential, lookback 26 h, rss, rel A]
url https://advisories.ncsc.nl/rss/advisories
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-19

## anssi-fr — ANSSI / CERT-FR [essential/active, essential, lookback 26 h, api, rel A]
url https://www.cert.ssi.gouv.fr/ · feed https://www.cert.ssi.gouv.fr/feed/
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-18

## bsi-de — BSI Germany — CERT-Bund WID [essential/active, essential, lookback 26 h, rss, rel A]
url https://wid.cert-bund.de/content/public/securityAdvisory/rss · recipe `bsi-rss --hours 48 --feed`, probed as `bsi-rss --hours 48 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: quiet, 0 unseen in-window item(s) — feed read, zero items

## cert-eu — CERT-EU [essential/active, essential, lookback 26 h, api, rel A]
url https://cert.europa.eu/publications/security-advisories · feed https://cert.europa.eu/publications/security-advisories-rss
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-17

## cert-pl — CERT Polska / NASK [essential/active, essential, lookback 26 h, rss, rel A]
url https://cert.pl/en/news/ · feed https://cert.pl/en/rss.xml
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-18

## cisa-advisories — CISA Cybersecurity Advisories [essential/active, essential, lookback 26 h, bridge, rel A]
url https://www.cisa.gov/news-events/cybersecurity-advisories · feed https://www.cisa.gov/cybersecurity-advisories/all.xml · recipe `cisa csaf-recent 10`
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-18

## cisa-kev — CISA Known Exploited Vulnerabilities Catalog [essential/active, essential, lookback 26 h, api, rel A]
url https://www.cisa.gov/known-exploited-vulnerabilities-catalog
notes ….08.18 and the four 2026-08-18 additions; the feed path works when every cisa.gov HTML path 403s. | 2026-09-30 (v4.18): KEV stays on `cisa-kev`, which reads in-container with no reader. CLAUDE.md now allows WebFetch on cisa.gov pages that have no structured recipe (news, alerts, directives), so the older 'Do NOT call WebFetch on cisa.gov' line applies to the KEV feed only. (2026-09-30T0634Z-audit)

## enisa-euvd — ENISA EU Vulnerability Database (EUVD) [essential/active, essential, lookback 26 h, api, rel A]
url https://euvd.enisa.europa.eu/ · recipe `enisa-euvd window --hours 48`
notes …ads the window itself with `fetch_source.py enisa-euvd window --hours <window>` (the search API paged, every record at 9.0+ published in the window plus the exploited listing's updates, compact rows) and closes slice.S1.md with it, CVEs already in cves_seen folded. The `recent` listings return eight rows each and are a spot check only. Drill a row through the vendor advisory its record references.

## ncsc-ch-security-hub — NCSC Switzerland — Cyber Security Hub (CSH) / GovCERT.ch [essential/active, essential, lookback 26 h, api, rel A]
url https://security-hub.ncsc.admin.ch/#/dashboard · recipe `ncsc-csh recent 1 --json`, probed as `ncsc-csh recent 60 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-18

## ncsc-uk — NCSC UK [essential/active, essential, lookback 26 h, bridge, rel A]
url https://www.ncsc.gov.uk/section/keep-up-to-date/reports-advisories · feed https://www.ncsc.gov.uk/api/1/services/v1/all-rss-feed.xml
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-16

## watchtowr — watchTowr Labs [essential/active, essential, lookback 26 h, rss, rel B]
url https://labs.watchtowr.com/ · feed https://labs.watchtowr.com/rss/
probe: quiet, 0 unseen in-window item(s) — newest item 2026-11-05
notes …26-11-05, a quiet publisher); the intelligence FAQ on PHP CVE-2026-115560 the 2026-11-20 PHP entry cited now answers 404 and the /intelligence/ listing no longer lists it, so the entry was re-sourced.

## fortinet-psirt — Fortinet FortiGuard PSIRT advisories [essential/active, essential, lookback 26 h, rss, rel A]
url https://fortiguard.fortinet.com/psirt · feed https://filestore.fortinet.com/fortiguard/rss/ir.xml
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-14

## msrc-update-guide — Microsoft Security Response Center, Security Update Guide [essential/active, essential, lookback 26 h, api, rel A]
url https://msrc.microsoft.com/update-guide · recipe `msrc recent 10`, probed as `msrc recent 60 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-17

## paloalto-psirt — Palo Alto Networks Security Advisories [essential/active, essential, lookback 26 h, rss, rel A]
url https://security.paloaltonetworks.com/ · feed https://security.paloaltonetworks.com/rss.xml
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-19

## mysites-guru — mySites.guru (Joomla/WordPress fleet security) [standard/active, new, lookback 26 h, rss, rel B]
url https://mysites.guru/blog/ · feed https://mysites.guru/rss.xml
probe: new, 4 unseen in-window item(s)
  - 2026-12-20 A Work Log for the Time Your Client Sites Take <https://mysites.guru/blog/work-log-time-spent-on-client-sites/>
  - 2026-12-20 Client Reports, Rebuilt: A Builder, a Client Portal and a Year of History <https://mysites.guru/blog/client-reports-rebuilt-builder-portal-work-log/>
  - 2026-12-20 Phoca Download 6.1.9 quietly closes a guest file list leak <https://mysites.guru/blog/phoca-download-6-1-9-guest-file-disclosure/>
  - 2026-12-20 sigplus 1.5.0.310 quietly fixes a gallery path traversal in the Joomla extension <https://mysites.guru/blog/sigplus-1-5-0-310-security-release/>
notes …udits (2026-07-26, 08-02, 08-24) recovered a miss from this stream. `https://mysites.guru/rss.xml` returns HTTP 200 with dated items over direct transport (verified 2026-08-24). Do NOT re-pin to jina.

## pwn-ai — PWN.AI (Nigusu Kasahun) [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://pwn.ai/blog/ · recipe `sitemap https://pwn.ai/sitemap.xml --prefix https://pwn.ai/blog/`
probe: new, 7 unseen in-window item(s), 1 already cited — an earlier fire's probe listed every unseen page: each lastmod moved on an old page, a revision or a re-save, so open one only where a revision would matter (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-21 chrome escape <https://pwn.ai/blog/chrome-escape> [listed before: its lastmod moved, not a new post]
  - 2026-12-21 pwnescape <https://pwn.ai/blog/pwnescape> [listed before: its lastmod moved, not a new post]
  - 2026-12-21 click2shell <https://pwn.ai/blog/click2shell> [listed before: its lastmod moved, not a new post]
  - 2026-12-21 imagemagick from arbitrary file read to rce in every policy zeroday <https://pwn.ai/blog/imagemagick-from-arbitrary-file-read-to-rce-in-every-policy-zeroday> [listed before: its lastmod moved, not a new post]
  - 2026-12-21 kvmescape <https://pwn.ai/blog/kvmescape> [listed before: its lastmod moved, not a new post]
  - 2026-12-20 cve 2025 54322 zeroday unauthenticated root rce affecting 70 000 hosts <https://pwn.ai/blog/cve-2025-54322-zeroday-unauthenticated-root-rce-affecting-70-000-hosts> [listed before: its lastmod moved, not a new post]
  - 2026-12-20 firecracker escape <https://pwn.ai/blog/firecracker-escape> [listed before: its lastmod moved, not a new post]
notes …e health check reads it inside the container (extract+direct), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## ibm-support-security-bulletins — IBM Support security bulletins [standard/active, new, lookback 26 h, bridge, rel A]
url https://www.ibm.com/support/pages/security-bulletin-ibm-mq-vulnerable-unauthenticated-remote-code-execution-cve-2026-10747 · recipe `enisa-euvd vendor IBM --days 7 --feed`, probed as `enisa-euvd vendor IBM --days 7 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 5 unseen in-window item(s)
  - 2026-12-20 IBM: IBM Financial Transaction Manager · 4 CVE(s) CVE-2026-18088, CVE-2026-18138, CVE-2026-18183, CVE-2026-18939 · max 9.3 <https://www.ibm.com/support/pages/node/7300731>
  - 2026-12-20 IBM: IBM TRIRIGA Application Platform · 1 CVE(s) CVE-2026-108369 · max 7.5 <https://www.ibm.com/support/pages/node/7301239>
  - 2026-12-20 IBM: IBM TRIRIGA Application Platform · 1 CVE(s) CVE-2026-107374 · max 8.8 <https://www.ibm.com/support/pages/node/7301238>
  - 2026-12-20 IBM: IBM TRIRIGA Application Platform · 1 CVE(s) CVE-2026-108370 · max 9.8 <https://www.ibm.com/support/pages/node/7301287>
  - 2026-12-20 IBM: IBM mcp-context-forge · 1 CVE(s) CVE-2026-156321 · max 5.3 <https://github.com/IBM/mcp-context-forge/commit/a784f4ea967393d168ddb55174d741e4fc29b162>
notes …| 2026-12-07 (platform review, v4.96): health_cmd set so the planner probes this record mechanically, tested live: IBM's EUVD records (28 in the 14 days to 2026-12-07), like the other feedless PSIRTs.

## hpe-networking-psirt — HPE Networking (Aruba) Product Security Advisories (CSAF text) [standard/active, new, lookback 26 h, bridge, rel A]
url https://csaf.arubanetworking.hpe.com/2026/hpe_networking_-_hpesbnw05158.txt · recipe `enisa-euvd vendor HPE --days 7 --feed`, probed as `enisa-euvd vendor HPE --days 7 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 1 unseen in-window item(s)
  - 2026-12-20 Hewlett Packard Enterprise (HPE): HPE Integrated Lights-Out; Hewlett Packard Enterprise (HPE) HPE Integrated Lights-Out 7 (iLO 7) · 13 CVE(s) CVE-2026-155706, CVE-2026-155707, CVE-2026-155708, CVE-202 <https://support.hpe.com/hpesc/public/docDisplay?docId=hpesbhf05210en_us&docLocale=en_US>
notes …days, one item per advisory they cite (health_cmd). EUVD carries a CNA's records within hours of the advisory and at any score, where the S1 EUVD window stops at 9.0. Read the advisory the item links.

## safedep — SafeDep (open-source supply-chain research) [standard/active, new, lookback 26 h, rss, rel B]
url https://safedep.io/blog · feed https://safedep.io/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-20 Fork Pull Request Attack Returns With a New Account: Genesis, tRPC and Chakra UI Hit Again <https://safedep.io/blog/fork-pull-request-attack-returns-trpc-chakra-ui-genesis>
notes … `extract` reads each post. Candidate: promote to active after 3 contributing runs. | 2026-10-30 (2026-10-30T0255Z-intel): promoted to active, cited by published entries from at least 3 distinct runs.

## oss-security — oss-security mailing list (openwall.com) [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.openwall.com/lists/oss-security/ · feed https://seclists.org/rss/oss-sec.rss
probe: new, 3 unseen in-window item(s)
  - 2026-12-20 CVE-2026-151779: Cache::FileCache versions before 2.00 for Perl allow local users to run shell commands as the cache's user via file names planted in the cache directory <https://seclists.org/oss-sec/2026/q4/1256>
  - 2026-12-20 Samba 4.25.4, 4.24.11 and 4.23.15 Security Releases <https://seclists.org/oss-sec/2026/q4/1255> [covered? samba → 2026-12-20/cve-2026-125632-samba-anonymous-svcctl-memory-disclosure (publisher not cited, dated after its last update)]
  - 2026-12-20 Apache Traffic Server: Multiple vulnerabilities fixed in 9.2.17 and 10.2.2 <https://seclists.org/oss-sec/2026/q4/1254>
notes … index https://www.openwall.com/lists/oss-security/<YYYY>/<MM>/ reads cleanly with extract and lists every post of the month (from the demoted duplicate openwall-oss-security, 2026-12-02T2049Z-intel).

## debian-security-tracker — Debian Security Tracker [standard/active, new, lookback 26 h, bridge, rel A]
url https://security-tracker.debian.org/tracker/ · feed https://www.debian.org/security/dsa · recipe `extract https://security-tracker.debian.org/tracker/CVE-2026-99362`
probe: new, 1 unseen in-window item(s)
  - 2026-12-20 DSA-6723-1 chromium - security update <https://lists.debian.org/debian-security-announce/2026/msg00646.html>
notes …6-12-14 (S1): lists.debian.org and www.debian.org DSA pages answer extract with a proof-of-work challenge; extract security-tracker.debian.org/tracker/DSA-<n>-1 lists the DSA's CVEs and fixed version.

## calif-codex — Calif / Codex security research (blog.calif.io) [standard/active, rotation, lookback 26 h, bridge, rel B]
url https://calif.io/research · feed https://blog.calif.io/feed · recipe `extract https://calif.io/research`
probe: stale-feed — 2026-10-16
notes …ce.py extract https://calif.io/research` is a clean dated listing and a better recipe than the Substack feed (feed newest 2026-10-16, listing newest 2026-10-29). | 2026-12-16 2026-12-16 (2026-12-16T0355Z-intel): source_health read the Substack feed (newest 2026-10-16) while the research listing carries Java4Shell (2026-11-17) and OEMpocalypse Part 2 (2026-11-26); health_cmd now reads that listing.

## ccb-belgium — Centre for Cybersecurity Belgium (CCB) [standard/active, rotation, lookback 26 h, bridge, rel A]
url https://ccb.belgium.be/advisories
notes …ch exposes /advisories/<slug> hrefs and each warning page then reads with `extract`. | 2026-12-06 extract and url --direct 403 (Akamai), WebFetch 403; `fetch_source.py url <advisories URL>` without --direct (reader fallback) lists /advisories/<slug> hrefs with dates. | 2026-12-18 2026-12-18: working recipe is url https://ccb.belgium.be/advisories without --direct; the --direct transport is blocked

## hivepro-threat-advisories — Hive Pro (threat advisories) [standard/candidate, rotation, lookback 26 h, bridge, rel C]
url https://www.hivepro.com/threat-advisory/
notes …Added 2026-12-16T0355Z-intel: origin of the 2026-12-10 first-hand account of AI-assisted exploitation of vCenter CVE-2026-123903 (SSO directory dump, STS key theft) that the CISA KEV addition of 2026-12-15 corroborated, found only through the S1 ledger. The listing and article pages read cleanly with `extract`; no feed probed.

## horizon3-ai — Horizon3.ai (Attack Research / NodeZero) [standard/active, rotation, lookback 26 h, webfetch, rel B, health webfetch-only: read it with `WebFetch`]
url https://horizon3.ai/attack-research/ · feed https://horizon3.ai/feed/
probe: failed — feed unreadable: direct=(upstream HTTP 403), the reader was not tried (--no-jina)
  the host refuses or stalls this container: read the listing with `WebFetch` (the record's fetch method, outbound-links template), and each post with `extract` first
notes …rch listing returns each post's date and href with a truncated excerpt, enough to date posts and spot CVE ids. | 2026-12-20 2026-12-20 audit: WebFetch with the outbound-links template read the attack-research listing: items dated 2026-12-09 to 2026-12-14 (IIS CVE-2026-105519, NemesIIS, Cacti H3-2026-0093, WP Rocket, Jira, vCenter, Oracle EBS), current and on topic; every CVE among them is covered.

## lupovis-blog — Lupovis (blog) [standard/candidate, rotation, lookback 29 h, bridge, rel B]
url https://www.lupovis.io/blog
notes …Added 2026-12-15T0355Z-intel: sensor-based vendor whose post of 2026-12-13 gave the first observed second-implant detail on the Vite dev-server flaw (CVE-2026-140097) ahead of the trade press. No feed found (rss.xml, feed, feed.xml all 404); read the blog index and posts with `fetch_source.py extract <URL>`.

## msrc-blog — Microsoft Security Response Center (MSRC) [standard/active, rotation, lookback 26 h, bridge, rel A]
url https://www.microsoft.com/en-us/msrc/blog
notes …d 0 bytes in a probe when the jina key pool answered HTTP 402; retry after the pool is refilled or read posts with `extract`. | 2026-12-03 (platform review, v4.64): fetch_method webfetch -> bridge: the health check reads it inside the container (extract+direct), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## samba-security — Samba Team security advisories (samba.org/samba/security) [standard/candidate, rotation, lookback 26 h, bridge, rel A]
url https://www.samba.org/samba/security/
notes …s with extract. | 2026-12-20 2026-12-20 (2026-12-20T0355Z-intel): /samba/security/ is a meta-refresh stub that extract follows to /samba/history/security.html; per-CVE pages /samba/security/<CVE>.html read cleanly with extract and print no date (the advisory index table and BSI/Ubuntu carry 2026-12-17). The 2026-12-17 release (eight CVEs, one pre-auth) was first published as an entry on this fire.

## trellix-trust — Trellix Trust Center (trellix.com) [standard/candidate, rotation, lookback 29 h, bridge, rel A]
url https://www.trellix.com/trust/ · recipe `sitemap https://www.trellix.com/trust/ --prefix https://www.trellix.com/trust/`
probe: baseline — first read of a sitemap without dates: its 12 pages are recorded, and the next fire's probe lists the pages added since
notes …Added 2026-12-20T1406Z-audit: Trellix's first-party security updates for its appliances (the HX update of December 2026 confirmed an exploited zero-day that the store's Trellix entry did not carry until this audit). The trust hub reads as an undated HTML listing through the sitemap recipe (12 links, security updates among privacy pages); item pages read with extract.

## vulncheck-advisories — VulnCheck advisories (CNA) [standard/active, rotation, lookback 26 h, bridge, rel B]
url https://www.vulncheck.com/advisories
notes …Added 2026-12-19T0355Z-intel: CNA records for open-source products that vendors publish only as GitHub commits (Nextcloud 2FA bypass CVE-2026-155682 in this fire). Reads with extract. | 2026-12-19 (2026-12-19T0355Z-intel): promoted candidate to active, cited by published entries from 22 distinct runs (latest 2026-12-10T0355Z-intel; sources.promotion_due)

## wiz-blog — Wiz Research Blog [standard/active, rotation, lookback 26 h, rss, rel B]
url https://www.wiz.io/blog · feed https://www.wiz.io/api/feed/cloud-threat-landscape/rss.xml
probe: stale-feed — 2026-10-21
notes …iz CIRT posts on 2026-10-19 and 2026-10-20; it was in no slice this fire, so include it in the next rotation. | 2026-12-03 (platform review, v4.64): fetch_method webfetch -> rss: its feed reads directly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## enisa-euvd window (read by the planner: do not fetch the listings again)
Triage these lines like probe items: drill a record only when its product and mechanics can clear PD-11(b) (exploited, or pre-auth RCE on an exposed edge class with a public PoC and verified scanning, or mechanics that force the timeline, on a product the constituency runs), through the vendor advisory its record references. A CVE already in cves_seen is covered ground: `coverage_lookup.py check` before treating it as new.
critical (9.0+) published 2026-12-20T00:55 to 2026-12-21T03:55 UTC: 46 record(s), 46 with no CVE in cves_seen
  - Linksys: 13 records, max 10.0, Linksys MR6350; Linksys Velop LN1100; Linksys WRT320N · CVE-2026-155988, CVE-2026-155989, CVE-2026-155990, CVE-2026-155991, CVE-2026-156218, CVE-2026-156219, CVE-2026-156238, CVE-2026-156239, CVE-2026-156240, CVE-2026-156241, CVE-2026-156254, CVE-2026-156255 … 1 more · ref https://vuldb.com/vuln/462022 (a vendor batch: read the vendor's own bulletin, not each record)
  - TRENDnet: 5 records, max 10.0, TRENDnet TEW-921DAP · CVE-2026-155980, CVE-2026-155981, CVE-2026-155983, CVE-2026-155984, CVE-2026-156245 · ref https://vuldb.com/vuln/462014 (a vendor batch: read the vendor's own bulletin, not each record)
  - Totolink: 5 records, max 10.0, Totolink A3700R; Totolink A7100RU; Totolink A720R; Totolink N600R · CVE-2026-156196, CVE-2026-156197, CVE-2026-156211, CVE-2026-156212, CVE-2026-156232 · ref https://vuldb.com/vuln/462002 (a vendor batch: read the vendor's own bulletin, not each record)
  - DrayTek: 4 records, max 9.4, DrayTek Vigor2960 · CVE-2026-155966, CVE-2026-155967, CVE-2026-155968, CVE-2026-155969 · ref https://vuldb.com/vuln/461637 (a vendor batch: read the vendor's own bulletin, not each record)
  - Unknown: 4 records, max 10.0, Unknown Chat AI with Dispatcher; Unknown Photo & Video Reviews for WooCommerce — PVR Media Reviews; Unknown User Forms; Unknown WP Roster · CVE-2026-115234, CVE-2026-115238, CVE-2026-115258, CVE-2026-128900 · ref https://wpscan.com/vulnerability/af07f62d-3967-4bea-8976-6a6d7f1f95e9/ (a vendor batch: read the vendor's own bulletin, not each record)
  - EUVD-2026-162270 CVE-2026-156192 10.0 · Symetrix Edge Audio DSP 1.26 · published 2026-12-20T12:00 · ref https://vuldb.com/vuln/461785 · A security flaw has been discovered in Symetrix Edge Audio DSP 1.26. This issue affects the function IsUserAuthenticated
  - EUVD-2026-162266 CVE-2026-156191 10.0 · Symetrix Edge Audio DSP 1.26 · published 2026-12-20T11:45 · ref https://vuldb.com/vuln/461784 · A vulnerability was identified in Symetrix Edge Audio DSP 1.26. This vulnerability affects the function IsUserAuthentica
  - EUVD-2026-162265 CVE-2026-156190 10.0 · Symetrix Edge Audio DSP 1.26 · published 2026-12-20T11:30 · ref https://vuldb.com/vuln/461783 · A vulnerability was determined in Symetrix Edge Audio DSP 1.26. This affects an unknown part of the component arc_mix_cg
  - EUVD-2026-162320 CVE-2026-156216 9.4 · D-Link DAP-2310 1.00_o772 · published 2026-12-20T16:30 · ref https://vuldb.com/vuln/461984 · A weakness has been identified in D-Link DAP-2310 1.00_o772. Impacted is the function ExeShell of the file /sbin/atp of 
  - EUVD-2026-162319 CVE-2026-156215 9.4 · D-Link DIR-1260 4.5.1; D-Link DIR-1260 4.5.2; D-Link DIR-1260 4.5.0 · published 2026-12-20T16:15 · ref https://vuldb.com/vuln/461983 · A security flaw has been discovered in D-Link DIR-1260 up to 4.5.2. This issue affects the function action_ping/action_t
  - EUVD-2026-161503 CVE-2026-18088 9.3 · IBM Financial Transaction Manager 4.0.7.0; IBM Financial Transaction Manager 4.0.10.0; IBM Financial Transaction Manager 4.0.6.0 ≤4.0.6.0 iFix6 · published 2026-12-20T21:32 · ref https://www.ibm.com/support/pages/node/7300731 · IBM Financial Transaction Manager (FTM) 4.0.6.0 - 4.0.6.0 iFix6, 4.0.7.0, 4.0.8.0, 4.0.9.0, 4.0.10.0, and 4.0.11.0 - 4.0
  - EUVD-2026-161444 CVE-2026-108370 9.8 · IBM TRIRIGA Application Platform 5.0.0 ≤5.0.10 · published 2026-12-20T21:31 · ref https://www.ibm.com/support/pages/node/7301287 · IBM TRIRIGA Application Platform 5.0.0 through 5.0.10 could allow a remote unauthenticated attacker to execute arbitrary
  - EUVD-2026-162342 CVE-2026-156316 9.3 · floci-io floci 1.5.10 <2.7.0 · published 2026-12-20T16:14 · ref https://github.com/floci-io/floci/security/advisories/GHSA-rx5g-fxx9-fc5r · Floci 1.5.10 before 2.7.0 contains an improper privilege management vulnerability in CodeBuild emulation that allows una
  - EUVD-2026-162341 CVE-2026-156317 9.3 · floci-io floci 1.5.8 <2.7.0 · published 2026-12-20T16:14 · ref https://github.com/floci-io/floci/security/advisories/GHSA-jvv3-hmpf-c8qj · Floci 1.5.8 before 2.7.0 contains an external control of file path vulnerability in Lambda hot-reload that allows unauth
  - EUVD-2026-162376 CVE-2026-156225 9.3 · Edimax BR-6208AC 1.03 · published 2026-12-20T18:45 · ref https://vuldb.com/vuln/461995 · A vulnerability was detected in Edimax BR-6208AC up to 1.03. Impacted is the function formPPPoESetup of the file /www/fo
  - EUVD-2026-162074 CVE-2026-155970 9.4 · MitraStar GPT-2741GNAC ES_g8.10_110WVI0b47 · published 2026-12-20T03:15 · ref https://vuldb.com/vuln/461638 · A vulnerability was found in MitraStar GPT-2741GNAC ES_g8.10_110WVI0b47. Affected by this vulnerability is an unknown fu
  - EUVD-2026-162377 CVE-2026-156226 10.0 · Netis Systems NC63 3.0.0.3327 · published 2026-12-20T19:00 · ref https://vuldb.com/vuln/461996 · A flaw has been found in Netis NC63 3.0.0.3327. The affected element is the function FUN_00402f84 of the file netis.cgi.
  - EUVD-2026-162503 CVE-2026-156441 9.1 · Quantum CatDV <10.8.1 · published 2026-12-21T01:45 · ref https://www.quantum.com/en/service-support/security-bulletins/ · Quantum CatDV Server before 10.8.1 does not properly restrict creation of user accounts. A remote attacker can create an
  - EUVD-2026-162357 CVE-2026-156301 9.3 · saifyxpro HeadlessX <2.2.0 · published 2026-12-20T16:14 · ref https://github.com/saifyxpro/HeadlessX/releases/tag/v2.2.0 · HeadlessX before 2.2.0 contains a default credentials vulnerability where its Docker Compose stack exposes PostgreSQL an
  - EUVD-2026-162356 CVE-2026-156302 9.3 · securo-finance securo 0.15.0 <0.19.0 · published 2026-12-20T16:14 · ref https://github.com/securo-finance/securo/security/advisories/GHSA-jxf3-r7wj-8frj · Securo 0.15.0 before 0.19.0 contains a stored cross-site scripting vulnerability because _validate_file in attachment_se
exploited listing, updated in the window: 0 record(s)

# Revised advisories behind covered entries — 5 changed of 294 watched (0 seeded, 0 unreadable, 288 unchanged)

Each page below is cited by the named entry and changed since the fire named read it. The fresh read is in this run's cache: `fetch_source.py --run <run-id> --grep '<term>' cached <URL>` prints its matching passages without a download (for a page shown `read as` a twin, pass the twin URL). Triage each on its added lines first: return an `update-of:<entry-id>` item only when the change moves what a defender does (exploitation status or attribution, a fixed version or its date added or replaced, a product or version moved into or out of the affected list, severity, a workaround withdrawn), after checking the entry does not already carry it, and name the revision as the page prints it. A line marked `!` is the publisher's own revision note, a dated note saying what the revision added or a row moving products or fixes: a clause resting on what it added names that revision and its date, and it is never churn until you have checked every product and version it names against the entry's wording. A page whose added lines name a product, a fixed build or an upgrade target is dropped only with its own reason (v4.148: the 2026-12-18 and 12-19 fires dropped Cisco ASA v1.1, Siemens SSA-810379 V1.2 and a Barracuda revision in a lumped list, and each had added a product, a configuration or a changed fix the entries lacked): name the line you checked and where the entry already says it. Navigation, styling and re-dated boilerplate are dropped. Removed lines are counted, never stored (a snapshot keeps line hashes only, so no file holds the old text): compare the added lines with the entry's own wording, and `--grep` the cached page for the rest (`fetch_source.py --run <run-id> --grep '<regex>' cached <URL>`). Record the outcome in one source_ledger row `{ id: revision-watch, attempted: true, in_horizon_items: <changed>, returned: <items>, note: "<host>: <one-word reason>; …" }`.

## https://hol.org/blog/cve-2026-126124-ivanti-itsm-rce
entries 2026-12-13/cve-2026-126124-ivanti-it-service-management-unauthenticated · +1/−1 lines since 2026-12-20T0355Z-intel (2026-12-20)
  + date_modified: "2026-12-21" # JSON-LD dateModified

## https://previdian.com/CVE-2026-145705
entries 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · +4/−3 lines since 2026-12-20T1406Z-audit (2026-12-20)
  + Updated 21 Dec 2026
  + CVE-2026-145705 exploitation attempts over the last 13 days
  + 18 Dec
  + 21 Dec

## https://ubuntu.com/security/CVE-2026-99362
entries 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root · +3/−2 lines since 2026-12-20T0355Z-intel (2026-12-20)
  + | | 26.04 LTS resolute | Vulnerable work in progress |
  + | | 26.04 LTS resolute | Fixed in 7.3.0-1007.7 |
  + | | 24.04 LTS noble | Vulnerable work in progress in 7.0.0-56.56.1\~24.04.1 |

## https://www.upwind.io/blog/java4shell-what-we-know-now-and-what-comes-next/
entries 2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce · +2/−2 lines since 2026-12-20T1406Z-audit (2026-12-20)
  + To learn more about how Upwind finds exposed Java workloads and detects exploitation at runtime, [schedule a demo](https://www.upwind.io/contact).
  + - [schedule a demo](https://www.upwind.io/contact)

## https://socradar.io/blog/global-nemesiis-campaign-cve-2026-142748/
entries 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · +1/−1 lines since 2026-12-18T0355Z-intel (2026-12-18) · no signal words
  + The operator is unattributed. Operator notes, agent notes and LLM answers are in Chinese, which is not enough to name a group. The activity is consistent with espionage-style collection, and no [ransomware](https://socra

Re-rendered (almost no line matches the last read: a new layout or reader, re-seeded, not compared; open one by hand only when its entry's fix or exploitation status rests on it): https://news.typo3.com/security/advisory/typo3-core-sa-2026-040 (2026-12-16/typo3-december-2026-releases-unauthenticated-disclosure)

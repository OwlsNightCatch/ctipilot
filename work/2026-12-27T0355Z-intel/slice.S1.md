# Your mission (S1)

Which vulnerabilities entered *confirmed* in-the-wild exploitation in-window? Which new flaws carry the imminent-exploitation profile (pre-auth RCE on an exposed edge class plus a public PoC plus verified scanning, or mechanics that force the timeline)? A flaw the regular patch cycle handles is a one-line drop, except one that gives an unauthenticated network attacker control of an edge, mail, identity or management product, which your definition returns as an item. For every scheduled multi-product release in the window (Patch Tuesday, Oracle, SAP, Adobe, Fortinet, Ivanti, Cisco bundles, a CERT's multi-product bundle), which CVEs are exploited, publicly disclosed, or pre-auth network-reachable at CVSS ≥ 9.0? Each returns as an item or with a one-line drop reason, read from the vendor's own structured table (risk matrix, CSAF, update guide: for Microsoft one `msrc triage <YYYY-Mon>` prints every row at this bar, and for Oracle one `oracle triage <YYYY-Mon>`). Did a vendor or CERT revise an advisory a recent entry cites, or one behind an entry that still marks a CVE no-patch (replaced hotfix, new exploitation status, incomplete fix)? The revision watch at the end of your slice, when it ran, answers it mechanically: every cited advisory that changed since an earlier fire read it, with the lines the publisher added. Each one that moves what a defender does is an `update-of` item. Watchlisted products (the definition's § Organization watchlist duties). Shape: exploitation ground truth first (KEV, EUVD), then advisories and exploit research. Every candidate CVE pivots to the vendor advisory for component, prerequisites, affected and fixed versions, exploitation status with the named cluster, and passages.

# Slice S1 — 31 records (window 26 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row). An item marked `[covered? <term> → <entry>]` names a story that in-window entry carries (its parenthesis: whether the entry cites this publisher, and whether the item is dated after the entry's last update, v4.122): open it only when its title promises a development the entry lacks, which an uncited publisher or a later date makes likely (`coverage_lookup.py check` prints the entry), and when the term is a false match, triage it as new. A mark reading `<CVE> (older entry)` names an entry outside the coverage window that carries the CVE: news on it is most likely a development, an update record on that entry when it clears PD-11.

## advisories-ncsc-nl — NCSC-NL — Security Advisories [essential/active, essential, lookback 26 h, rss, rel A]
url https://advisories.ncsc.nl/rss/advisories
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-24

## anssi-fr — ANSSI / CERT-FR [essential/active, essential, lookback 26 h, api, rel A]
url https://www.cert.ssi.gouv.fr/ · feed https://www.cert.ssi.gouv.fr/feed/
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-24

## bsi-de — BSI Germany — CERT-Bund WID [essential/active, essential, lookback 26 h, rss, rel A]
url https://wid.cert-bund.de/content/public/securityAdvisory/rss · recipe `bsi-rss --hours 48 --feed`, probed as `bsi-rss --hours 48 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: quiet, 0 unseen in-window item(s) — feed read, zero items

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

## mysites-guru — mySites.guru (Joomla/WordPress fleet security) [standard/active, new, lookback 26 h, rss, rel B]
url https://mysites.guru/blog/ · feed https://mysites.guru/rss.xml
probe: new, 5 unseen in-window item(s)
  - 2026-12-26 Quantum Manager 3.3.3 Fixes Two Security Issues We Reported <https://mysites.guru/blog/quantum-manager-3-3-3-csrf-security-release/> [covered? quantum → 2026-12-21/quantum-catdv-server-cve-2026-156441-zero-day-exploited (publisher not cited, dated after its last update)]
  - 2026-12-26 JoomRecipe 6.11.1: Two Security Releases for Joomla Recipes in One Day <https://mysites.guru/blog/joomrecipe-6-11-1-security-release/>
  - 2026-12-26 SIGE 6.3.0.0 stops visitors fetching images outside your Joomla galleries <https://mysites.guru/blog/sige-6-3-0-0-5-3-1-3-security-release/>
  - 2026-12-26 Leftovers: The Old Extensions and Themes Your Updates Never Removed <https://mysites.guru/blog/leftovers-old-joomla-extensions-wordpress-themes/>
  - 2026-12-26 WordPress Updates Without the New Default Theme <https://mysites.guru/blog/skip-new-default-themes-wordpress-updates/>
notes …udits (2026-07-26, 08-02, 08-24) recovered a miss from this stream. `https://mysites.guru/rss.xml` returns HTTP 200 with dated items over direct transport (verified 2026-08-24). Do NOT re-pin to jina.

## pwn-ai — PWN.AI (Nigusu Kasahun) [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://pwn.ai/blog/ · recipe `sitemap https://pwn.ai/sitemap.xml --prefix https://pwn.ai/blog/`
probe: new, 6 unseen in-window item(s), 1 already cited, 3 triaged and dropped by an earlier fire (`--items pwn-ai` lists them) — an earlier fire's probe listed every unseen page: each lastmod moved on an old page, a revision or a re-save, so open one only where a revision would matter (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-27 pwnescape <https://pwn.ai/blog/pwnescape> [listed before: its lastmod moved, not a new post]
  - 2026-12-27 kvmescape <https://pwn.ai/blog/kvmescape> [listed before: its lastmod moved, not a new post]
  - 2026-12-27 firecracker escape <https://pwn.ai/blog/firecracker-escape> [listed before: its lastmod moved, not a new post]
  - 2026-12-26 click2shell <https://pwn.ai/blog/click2shell> [listed before: its lastmod moved, not a new post]
  - 2026-12-26 chrome escape <https://pwn.ai/blog/chrome-escape> [listed before: its lastmod moved, not a new post]
  - 2026-12-26 imagemagick from arbitrary file read to rce in every policy zeroday <https://pwn.ai/blog/imagemagick-from-arbitrary-file-read-to-rce-in-every-policy-zeroday> [listed before: its lastmod moved, not a new post]
notes …e health check reads it inside the container (extract+direct), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## safedep — SafeDep (open-source supply-chain research) [standard/active, new, lookback 26 h, rss, rel B]
url https://safedep.io/blog · feed https://safedep.io/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-26 Open Mercato CI Attack Exposes 29 Secrets in Two Minutes <https://safedep.io/blog/open-mercato-ci-secrets>
notes … `extract` reads each post. Candidate: promote to active after 3 contributing runs. | 2026-10-30 (2026-10-30T0255Z-intel): promoted to active, cited by published entries from at least 3 distinct runs.

## oss-security — oss-security mailing list (openwall.com) [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.openwall.com/lists/oss-security/ · feed https://seclists.org/rss/oss-sec.rss
probe: new, 15 unseen in-window item(s) · the feed reaches back only to 2026-12-26T16:24Z: read the listing for what the source published between the lookback start and then
  - 2026-12-26 Email-MIME versions before 1.955 for Perl (11 CVEs) <https://seclists.org/oss-sec/2026/q4/1352>
  - 2026-12-26 Email-MIME-ContentType versions before 1.029 for Perl (2 CVEs) <https://seclists.org/oss-sec/2026/q4/1351>
  - 2026-12-26 MooX-Cmd for Perl (2 CVEs) <https://seclists.org/oss-sec/2026/q4/1350>
  - 2026-12-26 Re: backdoor in upstream anacron since Dec 2025 <https://seclists.org/oss-sec/2026/q4/1349>
  - 2026-12-26 CVE-2026-147699: Apache MINA SSHD: Improper client-side authentication <https://seclists.org/oss-sec/2026/q4/1348>
  - 2026-12-26 CVE-2026-145781: Apache MINA SSHD: Server accepts multiple service requests for the same service <https://seclists.org/oss-sec/2026/q4/1347>
  - 2026-12-26 CVE-2026-133125: Apache MINA SSHD: Pre-auth OOM <https://seclists.org/oss-sec/2026/q4/1346>
  - 2026-12-26 CVE-2026-124322: Apache MINA SSHD: Possible memory exhaustion in server-side SCP with WinSCP clients <https://seclists.org/oss-sec/2026/q4/1345>
  - 2026-12-26 CVE-2026-120321: Apache MINA SSHD: File handle leak on error path in SFTP <https://seclists.org/oss-sec/2026/q4/1344>
  - 2026-12-26 CVE-2026-113878: Apache MINA SSHD: Missing critical step in gssapi-with-mic SSH authentication <https://seclists.org/oss-sec/2026/q4/1343>
  - 2026-12-26 MIME-Lite versions before 3.039 for Perl (4 CVEs) <https://seclists.org/oss-sec/2026/q4/1342>
  - 2026-12-26 CVE-2026-160301: Catalyst::Plugin::CSRFToken versions from 1.001 before 1.100 for Perl expose a stable CSRF token to a BREACH compression oracle <https://seclists.org/oss-sec/2026/q4/1341>
  - … 3 more: `python3 tools/plan_sweep.py <run-id> --items oss-security`
notes …s about a day or less, so the probe marks it partial when it falls short: read the openwall day index for the rest. Cite the openwall or seclists message URL. | 2026-12-03 (platform review): the month index https://www.openwall.com/lists/oss-security/<YYYY>/<MM>/ reads cleanly with extract and lists every post of the month (from the demoted duplicate openwall-oss-security, 2026-12-02T2049Z-intel).

## picus-security-blog — Picus Security Blog [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.picussecurity.com/resource/blog · recipe `sitemap https://www.picussecurity.com/sitemap.xml --prefix https://www.picussecurity.com/resource/blog/`
probe: new, 1 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items picus-security-blog` lists them) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-26 ai security testing how to validate the controls around your llm apps and agents <https://www.picussecurity.com/resource/blog/ai-security-testing-how-to-validate-the-controls-around-your-llm-apps-and-agents>
notes …urce` lists the posts. | 2026-12-02 (platform review, v4.40): health_cmd is a sitemap scoped to the publication path, so plan_sweep probes this feedless source and source_health reads the same listing

## cis-msisac-advisories — Center for Internet Security (MS-ISAC) Cybersecurity Advisories [standard/candidate, new, lookback 26 h, rss, rel B]
url https://www.cisecurity.org/advisory · feed https://www.cisecurity.org/feed/advisories
probe: new, 1 unseen in-window item(s)
  - 2026-12-25 A Vulnerability in Node.js Could Allow for Remote Code Execution <https://www.cisecurity.org/advisory/a-vulnerability-in-nodejs-could-allow-for-remote-code-execution_2026-165>
notes …l) and gives a dated cross-vendor release calendar that doubles as a scheduled-release check for S1. An aggregator of vendor advisories, so reliability B and each item traces to the vendor's own page.

## anthropic-research — Anthropic (anthropic.com/research), security research and disclosure writeups [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.anthropic.com/research · recipe `sitemap https://www.anthropic.com/sitemap.xml --prefix https://www.anthropic.com/research/`
probe: new, 1 unseen in-window item(s) — an earlier fire's probe listed every unseen page: each lastmod moved on an old page, a revision or a re-save, so open one only where a revision would matter (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-26 tools for a golden library <https://www.anthropic.com/research/tools-for-a-golden-library> [listed before: its lastmod moved, not a new post]
notes …ns) | 2026-12-03 (platform review): the probe reads the site's sitemap under the blog path, slug titles and lastmod dates, so a re-saved old post can show as new (take each post's date from its page).

## redteam-pentesting — RedTeam Pentesting (advisories) [standard/candidate, new, lookback 29 h, rss, rel B]
url https://www.redteam-pentesting.de/advisories/ · feed https://www.redteam-pentesting.de/en/feeds/advisories.xml
probe: undated, 8 item(s) with no date in the feed, so not known to be in the window: take each one's date from its page before triaging
  -  Remote Code Execution in Docusnap Snapshot Upload <https://www.redteam-pentesting.de/en/advisories/rt-sa-2026-002/> [covered? docusnap → 2026-12-26/cve-2026-108172-docusnap-server-unauthenticated-command (publisher cited)]
  -  Insecure Storage and Weak Encryption of Credentials in Rocket Remote Desktop <https://www.redteam-pentesting.de/en/advisories/rt-sa-2026-001/> [covered? rocket → 2026-12-26/cve-2026-155261-rocket-terminal-emulator-web-edition (publisher not cited)]
  -  Cross-Site Scripting in Nextcloud: Development files shipped in files_pdfviewer app <https://www.redteam-pentesting.de/en/advisories/rt-sa-2025-003/>
  -  Reflective Kerberos Relay Attack Against Domain-Joined Windows Clients and Servers <https://www.redteam-pentesting.de/en/advisories/rt-sa-2025-002/>
  -  Shopware Unfixed SQL Injection in Security Plugin 6 <https://www.redteam-pentesting.de/en/advisories/rt-sa-2025-001/>
  -  Docusnap Inventory Files Encrypted with Static Key <https://www.redteam-pentesting.de/en/advisories/rt-sa-2024-012/> [covered? docusnap → 2026-12-26/cve-2026-108172-docusnap-server-unauthenticated-command (publisher cited)]
  -  Moodle: Remote Code Execution via Calculated Questions <https://www.redteam-pentesting.de/en/advisories/rt-sa-2024-009/>
  -  WatchGuard SSO Client Denial-of-Service <https://www.redteam-pentesting.de/en/advisories/rt-sa-2024-008/>
notes …55Z-intel: German penetration-testing firm whose advisories are the primary for flaws in software used in the DACH region (Docusnap, CVE-2026-108172). Listing reads with extract and links an RSS feed.

## calif-codex — Calif / Codex security research (blog.calif.io) [standard/active, rotation, lookback 26 h, bridge, rel B]
url https://calif.io/research · feed https://blog.calif.io/feed · recipe `extract https://calif.io/research`
probe: stale-feed — 2026-10-16
notes …ce.py extract https://calif.io/research` is a clean dated listing and a better recipe than the Substack feed (feed newest 2026-10-16, listing newest 2026-10-29). | 2026-12-16 2026-12-16 (2026-12-16T0355Z-intel): source_health read the Substack feed (newest 2026-10-16) while the research listing carries Java4Shell (2026-11-17) and OEMpocalypse Part 2 (2026-11-26); health_cmd now reads that listing.

## ccb-belgium — Centre for Cybersecurity Belgium (CCB) [standard/active, rotation, lookback 26 h, bridge, rel A]
url https://ccb.belgium.be/advisories
notes …ch exposes /advisories/<slug> hrefs and each warning page then reads with `extract`. | 2026-12-06 extract and url --direct 403 (Akamai), WebFetch 403; `fetch_source.py url <advisories URL>` without --direct (reader fallback) lists /advisories/<slug> hrefs with dates. | 2026-12-18 2026-12-18: working recipe is url https://ccb.belgium.be/advisories without --direct; the --direct transport is blocked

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

## seppmail-status — SEPPmail status page (seppmail.statuspal.eu) [standard/candidate, rotation, lookback 26 h, bridge, rel A]
url https://seppmail.statuspal.eu/
notes …Added 2026-12-25T0355Z-intel: first-hand incident notices from the Swiss mail-gateway vendor (GINA attacks of 2026-12-23 published here before any advisory); reads with extract.

## synology-security-advisories — Synology PSIRT (product security advisories) [standard/active, rotation, lookback 26 h, bridge, rel A]
url https://www.synology.com/security/advisory · feed https://www.synology.com/api/rssfeed/security/en-global
probe: failed — feed unreadable via both transports: direct=(upstream HTTP 502); jina=(reader proxy failed: key …0xag-P: balance exhausted (HTTP 402); anonymous free t)
notes …ww.synology.com/security/advisory/Synology_SA_26_NN` reads one; `extract` of the listing returns only the newest advisory. | 2026-11-12: promoted to active, cited by published entries from at least three distinct runs (state digest promotion_due). | 2026-11-22: rss_url set; the feed returned dated SA items (SA-26:21 published 2026-11-19) on the direct transport. Advisory pages read with `extract`.

## vulncheck-advisories — VulnCheck advisories (CNA) [standard/active, rotation, lookback 26 h, bridge, rel B]
url https://www.vulncheck.com/advisories
notes …Added 2026-12-19T0355Z-intel: CNA records for open-source products that vendors publish only as GitHub commits (Nextcloud 2FA bypass CVE-2026-155682 in this fire). Reads with extract. | 2026-12-19 (2026-12-19T0355Z-intel): promoted candidate to active, cited by published entries from 22 distinct runs (latest 2026-12-10T0355Z-intel; sources.promotion_due)

## enisa-euvd window (read by the planner: do not fetch the listings again)
Triage these lines like probe items: drill a record only when its product and mechanics can clear PD-11(b) (exploited, or pre-auth RCE on an exposed edge class with a public PoC and verified scanning, or mechanics that force the timeline, on a product the constituency runs), through the vendor advisory its record references. A CVE already in cves_seen is covered ground: `coverage_lookup.py check` before treating it as new.
critical (9.0+) published 2026-12-26T00:55 to 2026-12-27T03:55 UTC: 23 record(s), 21 with no CVE in cves_seen, 4 of them already triaged by an earlier fire
  - EUVD-2026-167460 CVE-2026-160191 9.8 · PruvaSoft Apinizer API GW <2027.01.02 · published 2026-12-26T11:21 · ref https://siberguvenlik.gov.tr/guvenlik-bildirimleri/detay/tr-26-1820 · Use of hard-coded cryptographic key vulnerability in PruvaSoft Apinizer API GW allows Authentication Bypass. This issue 
  - EUVD-2026-167459 CVE-2026-160190 9.4 · PruvaSoft Apinizer API GW <2027.01.02 · published 2026-12-26T11:18 · ref https://siberguvenlik.gov.tr/guvenlik-bildirimleri/detay/tr-26-1820 · Missing authentication for critical function vulnerability in PruvaSoft Apinizer API GW allows Authentication Bypass. Th
  - EUVD-2026-167458 CVE-2026-160189 9.1 · PruvaSoft Apinizer API GW <2027.01.02 · published 2026-12-26T11:14 · ref https://siberguvenlik.gov.tr/guvenlik-bildirimleri/detay/tr-26-1820 · Improper verification of cryptographic signature vulnerability in PruvaSoft Apinizer API GW allows Authentication Bypass
  - EUVD-2026-167425 CVE-2026-105084 9.1 · MittagQI translate5 <7.40.6 · published 2026-12-26T05:21 · ref https://github.com/translate5/translate5/blob/master/docs/CHANGELOG.md · translate5 before 7.40.6 enables an obsolete worker API endpoint for background processing.
  - EUVD-2026-167623 CVE-2026-160414 9.3 · OpenSignLabs OpenSign ≤3.3.3 · published 2026-12-26T21:34 · ref https://github.com/OpenSignLabs/OpenSign/pull/2375#discussion_r4997855803 · OpenSign through 3.3.3 contains an authentication bypass vulnerability that allows unauthenticated attackers to log in a
  - EUVD-2026-167493 CVE-2026-160227 9.3 · PGYER codefever <21078db3eb0a32c872ebd1c4149b526595779733 · published 2026-12-26T13:28 · ref https://github.com/PGYER/codefever/pull/240 · PGYER CodeFever before commit 21078db contains an improper restriction of excessive authentication attempts vulnerabilit
  - EUVD-2026-167389 CVE-2026-146900 9.9 · Solace PubSub+ 9.4.0.78 <10.8.1.638; Solace PubSub+ 10.26.11 <10.26.11.15216; Solace PubSub+ 10.9 <10.25.0.435 · published 2026-12-26T02:44 · ref https://solace.com/support/cve-2026-146900-web-transport-heap-buffer-overflow-length-calculation/ · In Solace Event Broker before 10.26.11.15216, an integer overflow and resultant heap-based buffer overflow in the web tr
  - EUVD-2026-167498 CVE-2026-160222 9.3 · daq-tools kotori ≤0.29.1 · published 2026-12-26T13:29 · ref https://github.com/daq-tools/kotori/issues/318 · Kotori through 0.29.1 contains an eval injection vulnerability in get_timedelta() that allows unauthenticated attackers 
  - EUVD-2023-60747 CVE-2023-54430 9.1 · eventsource 1.0.0 <3.0.0 · published 2026-12-26T13:29 · ref https://github.com/EventSource/eventsource/issues/322 · eventsource 1.0.0 before 3.0.0 contains an improper certificate validation vulnerability in the EventSource constructor 
  - EUVD-2026-167580 CVE-2026-156691 9.2 · joomsky.com JS Jobs extension for Joomla 1.0.0-1.5.9 · published 2026-12-26T17:24 · ref https://www.joomsky.com/products/js-jobs.html · Joomla Extension - joomsky.com - Unauthenticated SQL injection in custom job field filters on PHP below 8.1 in JS Jobs e
  - EUVD-2026-167508 CVE-2026-160212 9.1 · mysql-net MySqlConnector 2.4.0 <3.1.0 · published 2026-12-26T13:29 · ref https://github.com/mysql-net/MySqlConnector/security/advisories/GHSA-7mx5-fvfm-f6jj · MySqlConnector 2.4.0 before 3.1.0 contains an improper certificate validation vulnerability in ServerSession that accept
  - EUVD-2026-167620 CVE-2026-160417 9.1 · robrichards xmlseclibs 4.0.0 <5.0.3; robrichards xmlseclibs <3.2.1 · published 2026-12-26T21:34 · ref https://github.com/robrichards/xmlseclibs/security/advisories/GHSA-mwcm-wf7h-hmgq · xmlseclibs before 3.2.1 and 4.0.0 before 5.0.3 contains an improper signature verification vulnerability in XMLSecurityK
  - EUVD-2026-167396 CVE-2026-160131 9.3 · smenikdov @smenikdov/libreoffice-convert <1.0.6 · published 2026-12-26T03:23 · ref https://github.com/smenikdov/libreoffice-convert/commit/87a69ce100c0ce14915982ada0931fa441232a9a · @smenikdov/libreoffice-convert before 1.0.6 contains an OS command injection vulnerability in convertWordFiles() that al
  - EUVD-2026-167588 CVE-2026-156692 9.3 · stackideas.com EasyDiscuss extension for Joomla 1.0.0-5.0.20 · published 2026-12-26T16:39 · ref https://stackideas.com/easydiscuss · Joomla Extension - stackideas.com - Unauthenticated SQL injection in comment loading in EasyDiscuss extension 1.0.0-5.0.
  - EUVD-2026-167470 CVE-2026-160205 9.3 · studio-dots-ai dots.ocr 06a4a1ba3ceae3ba1b9d59ec03986d2367d0f839 ≤36d7248878f181c6257dc1cbd799ae940970444f · published 2026-12-26T12:37 · ref https://github.com/studio-dots-ai/dots.ocr/issues/295 · dots.ocr through commit 36d7248 contains a code injection vulnerability in demo/demo_gradio_batch.py that allows unauthe
  - EUVD-2026-167622 CVE-2026-160415 9.3 · Volumio <4.264 · published 2026-12-26T21:34 · ref https://github.com/volumio/volumio3-backend/pull/368 · Volumio before 4.264 contains an OS command injection vulnerability that allows unauthenticated attackers to invoke plug
  - EUVD-2026-167485 CVE-2026-160235 9.3 · ycode 1.8.0 <1.43.0 · published 2026-12-26T13:28 · ref https://github.com/ycode/ycode/security/advisories/GHSA-g6pq-gm39-756x · Ycode 1.8.0 before 1.43.0 contains an authentication bypass vulnerability in verifyApiAuth() in proxy.ts that fails open
  - triaged and dropped by 2026-12-26T0355Z-intel (4, not covered since): CVE-2026-160093 (OpenSignLabs OpenSign), CVE-2026-160082 (jackc pgx), CVE-2026-160088 (teableio teable), CVE-2026-160090 (schorschii OCO-Server). Re-open one only on a new fact (exploitation, a vendor advisory, a PoC).
exploited listing, updated in the window: 0 record(s)
already in cves_seen (2): CVE-2026-160086 (2026-12-26), CVE-2026-160087 (2026-12-26)

# Revised advisories behind covered entries — 10 changed of 379 watched (0 seeded, 7 unreadable, 361 unchanged)

Each page below is cited by the named entry and changed since the fire named read it. The fresh read is in this run's cache: `fetch_source.py --run <run-id> --grep '<term>' cached <URL>` prints its matching passages without a download (for a page shown `read as` a twin, pass the twin URL). Triage each on its added lines first: return an `update-of:<entry-id>` item only when the change moves what a defender does (exploitation status or attribution, a fixed version or its date added or replaced, a product or version moved into or out of the affected list, severity, a workaround withdrawn), after checking the entry does not already carry it, and name the revision as the page prints it. A line marked `!` is the publisher's own revision note, a dated note saying what the revision added or a row moving products or fixes: a clause resting on what it added names that revision and its date, and it is never churn until you have checked every product and version it names against the entry's wording. A page whose added lines name a product, a fixed build or an upgrade target is dropped only with its own reason (v4.148: the 2026-12-18 and 12-19 fires dropped Cisco ASA v1.1, Siemens SSA-810379 V1.2 and a Barracuda revision in a lumped list, and each had added a product, a configuration or a changed fix the entries lacked): name the line you checked and where the entry already says it. A fix counts as already in the entry only when the entry carries its condition too (a paid subscription, an edition, a branch, a configuration), not only the fixed version. Navigation, styling and re-dated boilerplate are dropped. Removed lines are counted, never stored (a snapshot keeps line hashes only, so no file holds the old text): compare the added lines with the entry's own wording, and `--grep` the cached page for the rest (`fetch_source.py --run <run-id> --grep '<regex>' cached <URL>`). Record the outcome in one source_ledger row `{ id: revision-watch, attempted: true, in_horizon_items: <changed>, returned: <items>, note: "<host>: <one-word reason>; …" }`.

## https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-166916
entries 2026-12-25/cve-2026-159651-backdoor-in-debian-anacron-since-december · +1/−1 lines since 2026-12-25T0355Z-intel (2026-12-25)
  + anacron 2.3-46 through 2.3-53, including 2.3 before 2.3-50ubuntu1.1 in Ubuntu 26.10 (Stonking), has a local code-execution backdoor, exploitable by a user able to create /tmp content that matches a specific SHA-256 hash.

## https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-167280
entries 2026-12-26/cve-2026-103052-rsa-authentication-manager-ct-kip · +1/−1 lines since 2026-12-26T0355Z-intel (2026-12-26)
  + # EUVD-2026-167280 (CVE-2026-103052, GHSA-x4p2-9x73-xfp5)

## https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-167329
entries 2026-12-26/cve-2026-160086-and-cve-2026-160087-authentik-authentication · +1/−1 lines since 2026-12-26T0355Z-intel (2026-12-26)
  + # EUVD-2026-167329 (CVE-2026-160087, GHSA-hw37-rgv6-f8v5)

## https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-167330
entries 2026-12-26/cve-2026-160086-and-cve-2026-160087-authentik-authentication · +1/−1 lines since 2026-12-26T0355Z-intel (2026-12-26)
  + # EUVD-2026-167330 (CVE-2026-160086, GHSA-9m75-x7w8-mxpp)

## https://hol.org/blog/cve-2026-126124-ivanti-itsm-rce
entries 2026-12-13/cve-2026-126124-ivanti-it-service-management-unauthenticated · +3/−2 lines since 2026-12-26T0355Z-intel (2026-12-26)
  + date_modified: "2026-12-27" # JSON-LD dateModified
  + Skip pasting by hand: [Send a free test alert into Teams](https://hol.org/security/alerts?in=teams&cve=CVE-2026-126124&source_surface=appliance_brief_copy)
  + [See the alerts](https://hol.org/security/alerts?cve=CVE-2026-126124&source_surface=blog_bridge)

## https://previdian.com/CVE-2026-145705
entries 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · +3/−3 lines since 2026-12-26T0355Z-intel (2026-12-26)
  + Updated 27 Dec 2026
  + CVE-2026-145705 exploitation attempts over the last 19 days
  + 27 Dec

## https://previdian.com/CVE-2026-155121
entries 2026-12-04/mitel-misa-2026-0015-micollab-and-mivb-svi-vulnerabilities · +10/−10 lines since 2026-12-26T0355Z-intel (2026-12-26)
  + Updated 27 Dec 2026
  + Yes. Previdian sensors have observed 179 exploitation attempts, 71 unique attacker IPs, and 19 countries targeting CVE-2026-155121. First observed Dec 24, 2026; last observed Dec 26, 2026. Confidence is confirmed.
  + 179
  + 71
  + 30
  + 27 Dec
  + 26 Dec 2026
  + First observed 24 Dec 2026 · Last observed 26 Dec 2026
  + … 2 more added lines (read the cached page)

## https://seppmail.statuspal.eu/incidents/260837
entries 2026-12-25/seppmail-gina-self-registration-flaw-exploited-disable-gina · +11/−2 lines since 2026-12-26T0355Z-intel (2026-12-26)
  ! description: "[Resolved] **Update 26.12.2026**: Vorfall abgeschlossen. Die Sicherheitslücke in GINA ist mit Version 15.1.2.2 geschlossen. **SEPPMAIL.cloud**: Der Hotfix ist auf allen Systemen eingespielt, GINA steht wied
  ! **Update 26.12.2026**: Vorfall abgeschlossen. Die Sicherheitslücke in GINA ist mit Version 15.1.2.2 geschlossen.
  ! **Update 26 December 2026**: Incident closed. The security vulnerability in GINA has been fixed with version 15.1.2.2.
  + **SEPPMAIL.cloud**: Der Hotfix ist auf allen Systemen eingespielt, GINA steht wieder vollständig zur Verfügung. Cloud-Kunden müssen nichts tun.
  + **Appliances**: Wer den Hotfix noch nicht installiert hat, sollte dies umgehend nachholen und GINA bis dahin deaktiviert lassen. 15.1.2.1 reicht nicht aus. Bitte Logs weiterhin aufbewahren und nach der Installation das S
  + **SEPPMAIL.cloud**: The hotfix has been installed on all systems and GINA is fully available again. Cloud customers do not need to take any action.
  + **Appliances**: If you have not yet installed the hotfix, please do so immediately and keep GINA disabled until then. Version 15.1.2.1 is not sufficient. Please continue to retain your logs and check the scan result afte
  + [Resolved](https://seppmail.statuspal.eu/incidents/260837#activity-id-557092)
  + … 3 more added lines (read the cached page)

## https://socradar.io/blog/us-government-exploitation-nemesiis-cve-2026-142748/
entries 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · +2/−2 lines since 2026-12-26T0355Z-intel (2026-12-26)
  + The files record access to the web servers themselves, with no sign of lateral movement, Active Directory compromise, ransomware or bulk data theft. Three details widen the risk: shells ran under domain accounts on at le
  + A second public NemesIIS tool, documented in Chinese, was cloned into its own folder and copied into the working directory. From there, the operator built **their own variants**: WAF-evasion versions, a dual-mode version

## https://customercare.evidian.com/page/q009697
entries 2026-12-23/cve-2026-146670-evidian-web-access-manager-unauthenticated · +1/−1 lines since 2026-12-26T0355Z-intel (2026-12-26) · no signal words
  + <meta name="csrf-token" content="auPVbdzx-LO0QSUqgdHPKnHECeWkeKb37zD8">

Unreadable this fire (the snapshot keeps the last good read; open one by hand only when its entry's exploitation or fix status rests on it): https://status.n-able.com/2026/11/10/n-central-2026-4-hf2-release-notes/ (fetch_source: all transports failed for https://status.n-able.com/2026/11/10/n-central-2026-4-hf2-release-notes/: direct=(direct HTTP 403, 1863 B); trafilatura=); https://status.n-able.com/2026/11/16/n-central-2026-4-hf3-release-notes/ (fetch_source: all transports failed for https://status.n-able.com/2026/11/16/n-central-2026-4-hf3-release-notes/: direct=(direct HTTP 403, 1863 B); trafilatura=); https://status.n-able.com/2026/12/14/n-central-2026-4-2-release-notes/ (fetch_source: all transports failed for https://status.n-able.com/2026/12/14/n-central-2026-4-2-release-notes/: direct=(direct HTTP 403, 1863 B); trafilatura=(n); https://www.drupal.org/psa-2026-12-21 (fetch_source: all transports failed for https://www.drupal.org/psa-2026-12-21: direct=(direct hit returned an anti-bot/challenge body); trafilatura=(no readable); https://www.drupal.org/sa-core-2026-020 (fetch_source: all transports failed for https://www.drupal.org/sa-core-2026-020: direct=(direct hit returned an anti-bot/challenge body); trafilatura=(no readab); https://www.upwind.io/blog/java4shell-what-we-know-now-and-what-comes-next/ (fetch_source: all transports failed for https://www.upwind.io/blog/java4shell-what-we-know-now-and-what-comes-next/: direct=(direct HTTP 429, 25231 B); trafilat); https://www.w3.org/blog/2026/security-incident-of-19-20-december-2026/ (fetch_source: all transports failed for https://www.w3.org/blog/2026/security-incident-of-19-20-december-2026/: direct=(direct HTTP 403, 5992 B); trafilatura=(n)

Re-rendered (almost no line matches the last read: a new layout or reader, re-seeded, not compared; open one by hand only when its entry's fix or exploitation status rests on it): https://grafana.com/security/security-advisories/cve-2026-142621 (2026-12-23/cve-2026-142621-grafana-sql-expressions-memory-corruption)

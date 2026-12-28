# Your mission (S1)

Which vulnerabilities entered *confirmed* in-the-wild exploitation in-window? Which new flaws carry the imminent-exploitation profile (pre-auth RCE on an exposed edge class plus a public PoC plus verified scanning, or mechanics that force the timeline)? A flaw the regular patch cycle handles is a one-line drop, except one that gives an unauthenticated network attacker control of an edge, mail, identity or management product, which your definition returns as an item. For every scheduled multi-product release in the window (Patch Tuesday, Oracle, SAP, Adobe, Fortinet, Ivanti, Cisco bundles, a CERT's multi-product bundle), which CVEs are exploited, publicly disclosed, or pre-auth network-reachable at CVSS ≥ 9.0? Each returns as an item or with a one-line drop reason, read from the vendor's own structured table (risk matrix, CSAF, update guide: for Microsoft one `msrc triage <YYYY-Mon>` prints every row at this bar, and for Oracle one `oracle triage <YYYY-Mon>`). Did a vendor or CERT revise an advisory a recent entry cites, or one behind an entry that still marks a CVE no-patch (replaced hotfix, new exploitation status, incomplete fix)? The revision watch at the end of your slice, when it ran, answers it mechanically: every cited advisory that changed since an earlier fire read it, with the lines the publisher added. Each one that moves what a defender does is an `update-of` item. Products of the attack surface (the definition's § Attack surface duties). When `work/<run-id>/slice.S8.md` exists, a CVE in it is S8's: name it only when your source says more than its row. EUVD and the GitHub Advisory Database are read by the vulnerability stream and stand in no slice. Shape: exploitation ground truth first (KEV, the vendor's own word), then advisories and exploit research. Every candidate CVE pivots to the vendor advisory for component, prerequisites, affected and fixed versions, exploitation status with the named cluster, and passages.

# Slice S1 — 28 records (window 26 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row). An item marked `[covered? <term> → <entry>]` names a story that in-window entry carries (its parenthesis: whether the entry cites this publisher, and whether the item is dated after the entry's last update): open it only when its title promises a development the entry lacks, which an uncited publisher or a later date makes likely (`coverage_lookup.py check` prints the entry), and when the term is a false match, triage it as new. A mark reading `<CVE> (older entry)` names an entry outside the coverage window that carries the CVE: news on it is most likely a development, an update record on that entry when it clears PD-11.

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
probe: new, 2 unseen in-window item(s)
  - 2026-12-28 TZ Portfolio+ 2.7.7 Brings the SQL Injection Fix to Joomla 4 <https://mysites.guru/blog/tz-portfolio-2-7-7-5-1-2-security-release/>
  - 2026-12-27 Stop Pressing "I'll Do This Later" on Two-Factor Authentication <https://mysites.guru/blog/two-factor-authentication-for-agencies/>
notes …udits (2026-07-26, 08-02, 08-24) recovered a miss from this stream. `https://mysites.guru/rss.xml` returns HTTP 200 with dated items over direct transport (verified 2026-08-24). Do NOT re-pin to jina.

## pwn-ai — PWN.AI (Nigusu Kasahun) [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://pwn.ai/blog/ · recipe `sitemap https://pwn.ai/sitemap.xml --prefix https://pwn.ai/blog/`
probe: new, 3 unseen in-window item(s), 1 already cited, 6 triaged and dropped by an earlier fire (`--items pwn-ai` lists them) — an earlier fire's probe listed every unseen page: each lastmod moved on an old page, a revision or a re-save, so open one only where a revision would matter (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-28 the search for agi through security and novelity <https://pwn.ai/blog/the-search-for-agi-through-security-and-novelity> [listed before: its lastmod moved, not a new post]
  - 2026-12-28 cve 2025 54322 zeroday unauthenticated root rce affecting 70 000 hosts <https://pwn.ai/blog/cve-2025-54322-zeroday-unauthenticated-root-rce-affecting-70-000-hosts> [listed before: its lastmod moved, not a new post]
  - 2026-12-27 select your own origin spoofing chrome s address bar with native ui <https://pwn.ai/blog/select-your-own-origin-spoofing-chrome-s-address-bar-with-native-ui> [listed before: its lastmod moved, not a new post]
notes …e health check reads it inside the container (extract+direct), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## truesec — Truesec [standard/active, new, lookback 26 h, rss, rel B]
url https://www.truesec.com/hub/blog · feed https://www.truesec.com/hub/blog/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-27 PaperCut NG/MF Targeted by Exploitation of Multiple Zero-Day Vulnerabilities <https://www.truesec.com/hub/blog/papercut-ng-mf-zero-day-vulnerabilities-exploitation> [covered? papercut ng → 2026-12-27/cve-2026-94182-papercut-ng-mf-weak-authentication (publisher not cited, dated after its last update); papercut ng → 2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing (publisher not cited, dated after its last update)]
notes …ebfetch -> rss with that rss_url; drill into /hub/blog/{slug} per post for full bodies as before. The direct bridge also reaches the HTML listing with HTTP 200, so the 502 was transient at the origin.

## veeam-kb-security — Veeam Knowledge Base (security bulletins) [standard/active, new, lookback 26 h, rss, rel A]
url https://www.veeam.com/knowledge-base.html?type=security · feed https://www.veeam.com/services/open/kb/rss-feed
probe: new, 1 unseen in-window item(s)
  - 2026-12-28 Build Numbers and Versions of Veeam Backup for Salesforce <https://www.veeam.com/kb4372>
notes …f works (`feed https://www.veeam.com/services/open/kb/rss-feed 10` returns dated items) and carries the 'Vulnerabilities Resolved in ...' bulletins among them, so content_scope is set to general-news.

## oss-security — oss-security mailing list (openwall.com) [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.openwall.com/lists/oss-security/ · feed https://seclists.org/rss/oss-sec.rss
probe: new, 3 unseen in-window item(s)
  - 2026-12-28 CVE-2026-159183: SQL::Abstract versions from 1.69 before 2.000004 for Perl allow SQL injection via a hashref column value in insert and update <https://seclists.org/oss-sec/2026/q4/1355>
  - 2026-12-28 [vim-security] security advisories for Vim <https://seclists.org/oss-sec/2026/q4/1354>
  - 2026-12-27 Re: backdoor in upstream anacron since Dec 2025 <https://seclists.org/oss-sec/2026/q4/1353>
notes … index https://www.openwall.com/lists/oss-security/<YYYY>/<MM>/ reads cleanly with extract and lists every post of the month (from the demoted duplicate openwall-oss-security, 2026-12-02T2049Z-intel).

## debian-security-tracker — Debian Security Tracker [standard/active, new, lookback 26 h, bridge, rel A]
url https://security-tracker.debian.org/tracker/ · feed https://www.debian.org/security/dsa · recipe `extract https://security-tracker.debian.org/tracker/CVE-2026-99362`
probe: new, 1 unseen in-window item(s)
  - 2026-12-27 DSA-6733-1 emacs - security update <https://lists.debian.org/debian-security-announce/2026/msg00657.html>
notes …6-12-14 (S1): lists.debian.org and www.debian.org DSA pages answer extract with a proof-of-work challenge; extract security-tracker.debian.org/tracker/DSA-<n>-1 lists the DSA's CVEs and fixed version.

## field-effect — Field Effect (security intelligence blog) [standard/active, new, lookback 26 h, rss, rel B]
url https://fieldeffect.com/blog · feed https://fieldeffect.com/blog/rss.xml
probe: new, 2 unseen in-window item(s)
  - 2026-12-27 Halo2Shell could compromise Windows servers <https://fieldeffect.com/blog/halo2shell-could-compromise-windows-servers>
  - 2026-12-27 Rewst Classic US security incident <https://fieldeffect.com/blog/rewst-classic-us-security-incident>
notes …ies from 6 distinct runs (latest 2026-12-15T0355Z-intel; sources.promotion_due) | 2026-12-18 2026-12-18: declared feed /blog/feed 404s; working feed is /blog/rss.xml (items of 2026-12-17 read cleanly)

## vulncheck-advisories — VulnCheck advisories (CNA) [standard/active, rotation, lookback 29 h, bridge, rel B]
url https://www.vulncheck.com/advisories
notes …Added 2026-12-19T0355Z-intel: CNA records for open-source products that vendors publish only as GitHub commits (Nextcloud 2FA bypass CVE-2026-155682 in this fire). Reads with extract. | 2026-12-19 (2026-12-19T0355Z-intel): promoted candidate to active, cited by published entries from 22 distinct runs (latest 2026-12-10T0355Z-intel; sources.promotion_due)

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

# Revised advisories behind covered entries — 14 changed of 373 watched (0 seeded, 7 unreadable, 351 unchanged)

Each page below is cited by every entry named under it and changed since the fire named read it. An entry that cites a page is named whatever its age, so check each named entry on its own: one may already carry the change while an older one still states the opposite. The dedup lookup prints an older one as a single STORE line, so read its file `entries/<entry-id>.md`. The fresh read is in this run's cache: `fetch_source.py --run <run-id> --grep '<term>' cached <URL>` prints its matching passages without a download (for a page shown `read as` a twin, pass the twin URL). Triage each on its added lines first: return an `update-of:<entry-id>` item only when the change moves what a defender does (exploitation status or attribution, a fixed version or its date added or replaced, a product or version moved into or out of the affected list, severity, a workaround withdrawn), after checking the entry does not already carry it, and name the revision as the page prints it. A line marked `!` is the publisher's own revision note, a dated note saying what the revision added or a row moving products or fixes: a clause resting on what it added names that revision and its date, and it is never churn until you have checked every product and version it names against the entry's wording. A page whose added lines name a product, a fixed build or an upgrade target is dropped only with its own reason (the 2026-12-18 and 12-19 fires dropped Cisco ASA v1.1, Siemens SSA-810379 V1.2 and a Barracuda revision in a lumped list, and each had added a product, a configuration or a changed fix the entries lacked): name the line you checked and where the entry already says it. A fix counts as already in the entry only when the entry carries its condition too (a paid subscription, an edition, a branch, a configuration), not only the fixed version. Navigation, styling and re-dated boilerplate are dropped. Removed lines are counted, never stored (a snapshot keeps line hashes only, so no file holds the old text): compare the added lines with the entry's own wording, and `--grep` the cached page for the rest (`fetch_source.py --run <run-id> --grep '<regex>' cached <URL>`). Record the outcome in one source_ledger row `{ id: revision-watch, attempted: true, in_horizon_items: <changed>, returned: <items>, note: "<host>: <one-word reason>; …" }`.

## https://previdian.com/CVE-2026-145705
entries 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · +23/−22 lines since 2026-12-27T0355Z-intel (2026-12-27)
  + Updated 28 Dec 2026
  + date_modified: "2026-12-27" # JSON-LD dateModified
  + CVE-2026-145705 exploitation attempts over the last 20 days
  + Yes. Previdian sensors have observed 86 exploitation attempts, 19 unique attacker IPs, and 11 countries targeting CVE-2026-145705. First observed Dec 10, 2026; last observed Dec 27, 2026. Listed in CISA KEV. Also reporte
  + `CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:N/A:N`
  + 1. 15:03 UTC ### KEV confirmed by CSIRT Italia (ACN) Exploitation attempts reported by an external source
  + 2. 10:20 UTC ### KEV confirmed by ENISA Exploitation attempts reported by an external source
  + 3. 21:10 UTC ### Added to CISA KEV Listed in the CISA Known Exploited Vulnerabilities catalog
  + … 15 more added lines (read the cached page)

## https://previdian.com/CVE-2026-155121
entries 2026-12-04/mitel-misa-2026-0015-micollab-and-mivb-svi-vulnerabilities · +21/−15 lines since 2026-12-27T0355Z-intel (2026-12-27)
  + Updated 28 Dec 2026
  + date_modified: "2026-12-27" # JSON-LD dateModified
  + Yes. Previdian sensors have observed 180 exploitation attempts, 71 unique attacker IPs, and 19 countries targeting CVE-2026-155121. First observed Dec 24, 2026; last observed Dec 27, 2026. Also reported by third-party so
  + Previdian sensors observed exploitation attempts targeting this vulnerability before a third-party report.
  + 1. 14:42 UTC ### KEV confirmed by CSIRT Italia (ACN) Exploitation attempts reported by an external source
  + 3. 02:37 UTC ### Observed by Previdian sensors Previdian sensors observed exploitation attempts targeting this vulnerability.
  + 5. 19:20 UTC ### Added to the Previdian watchlist Previdian customers had 6 days of early warning before Previdian KEV.
  + 180
  + … 13 more added lines (read the cached page)

## https://previdian.com/CVE-2026-94182
entries 2026-12-27/cve-2026-94182-papercut-ng-mf-weak-authentication · +10/−9 lines since 2026-12-27T0355Z-intel (2026-12-27)
  + Updated 28 Dec 2026
  + CVE-2026-94182 exploitation attempts over the last 12 days
  + Yes. Previdian sensors have observed 366 exploitation attempts, 15 unique attacker IPs, and 13 countries targeting CVE-2026-94182. First observed Dec 18, 2026; last observed Dec 27, 2026. Confidence is confirmed.
  + 366
  + 15
  + AM · DE · FR · GB · HK · ID · KN · NL · PL · SA · SG · TR · US
  + 28 Dec
  + 4
  + … 2 more added lines (read the cached page)

## https://socradar.io/blog/us-government-exploitation-nemesiis-cve-2026-142748/
entries 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · +2/−2 lines since 2026-12-27T0355Z-intel (2026-12-27)
  + The files record access to the web servers themselves, with no sign of lateral movement, Active Directory compromise, [ransomware](https://socradar.io/glossary/ransomware/) or bulk data theft. Three details widen the ris
  + A second public NemesIIS tool, documented in Chinese, was cloned into its own folder and copied into the working directory. From there, the operator built **their own variants**: [WAF](https://socradar.io/glossary/web-ap

## https://ubuntu.com/security/CVE-2026-99362
entries 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root · +6/−5 lines since 2026-12-25T0355Z-intel (2026-12-25)
  + Last updated 27 December 2026
  + | | 20.04 LTS focal | Fixed in 5.15.0-1128.138\~20.04.1 (Fix available with Ubuntu Pro) |
  + | | 26.04 LTS resolute | Vulnerable work in progress in 7.0.0-1029.31 |
  + | | 24.04 LTS noble | Vulnerable work in progress in 7.0.0-1029.31\~24.04.1 |
  + | 20.04 LTS focal | Fixed in 5.15.0-1128.138~20.04.1 (Fix available with Ubuntu Pro) |
  + | 24.04 LTS noble | Vulnerable work in progress in 7.0.0-1029.31~24.04.1 |

## https://www.quantum.com/en/service-support/security-bulletins/december-2026-zero-day-catdv-vulnerability
entries 2026-12-21/quantum-catdv-server-cve-2026-156441-zero-day-exploited · +13/−4 lines since 2026-12-24T0355Z-intel (2026-12-24)
  + | [CVE-2026-156441](https://nvd.nist.gov/vuln/detail/cve-2026-156441) / [EUVD-2026-162503](https://euvd.enisa.europa.eu/enisa/EUVD-2026-162503) CatDV Server allows creation of user accounts without proper authorization. 
  + | CVE-2026-156442 / [EUVD-2026-162494](https://euvd.enisa.europa.eu/enisa/EUVD-2026-162494) CatDV Server SQL injection in reporting functionality allows arbitrary file write. | 7.7 HIGH | CVSS 3.1 - [AV:N/AC:H/PR:H/UI:N/
  + Quantum has observed exploitation of this vulnerability in the wild. The incident was reported under CRA Article 14. Customers should upgrade using the available fix immediately.
  + **Interim.** Quantum will update this bulletin as investigation of the products listed under Products Under Investigation is completed, and as fixes become available. This bulletin is posted at [<u>https://www.quantum.co
  + # December 2026 Zero-day CatDV Vulnerability Allowing Unauthorized Administrator Account Creation
  + ### Vulnerability Scoring Details
  + | CVE | Score | Vector |
  + |---|---|---|
  + … 5 more added lines (read the cached page)

## https://customercare.evidian.com/page/q009697
entries 2026-12-23/cve-2026-146670-evidian-web-access-manager-unauthenticated · +1/−1 lines since 2026-12-27T0355Z-intel (2026-12-27) · no signal words
  + <meta name="csrf-token" content="7LgN9aph-9GedNEho0Pl883omKpIaZYBkstw">

## https://mysites.guru/blog/regular-labs-library-joomla-3-file-include-cve-2026-149344/
entries 2026-12-18/cve-2026-149344-regular-labs-library-for-joomla-3 · +1/−1 lines since 2026-12-26T0355Z-intel (2026-12-26) · no signal words
  + [Written and edited by a human, with AI assistance. Our approach to AI](https://trust.mysites.guru/ai-statement/)

## https://security.business.xerox.com/wp-content/uploads/2026/11/Xerox_Security_Bulletin_XRX26-016_PHP2Shell_CVE-2026-109618_CVE-2026-109619_v8.pdf
entries 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november · +0/−11 lines since 2026-12-27T0355Z-intel (2026-12-27) · no signal words

## https://security.business.xerox.com/wp-content/uploads/2026/12/Xerox-Security-Bulletin-XRX26-023-for-NemesIIS-CVE-2026-142748.pdf
entries 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · +0/−11 lines since 2026-12-27T0355Z-intel (2026-12-27) · no signal words

## https://securitydocs.business.xerox.com/wp-content/uploads/2026/11/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v6.pdf
entries 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november · +0/−11 lines since 2026-12-27T0355Z-intel (2026-12-27) · no signal words

## https://securitydocs.business.xerox.com/wp-content/uploads/2026/11/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v7.pdf
entries 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november · +0/−11 lines since 2026-12-27T0355Z-intel (2026-12-27) · no signal words

## https://socradar.io/blog/global-nemesiis-campaign-cve-2026-142748/
entries 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · +1/−1 lines since 2026-12-24T0355Z-intel (2026-12-24) · no signal words
  + The operator is unattributed. Operator notes, agent notes and LLM answers are in Chinese, which is not enough to name a group. The activity is consistent with espionage-style collection, and no [ransomware](https://socra

## https://www.ncsc.gov.ie/pdfs/2612150283_CVE-2026-151937.pdf
entries 2026-12-16/cve-2026-151937-draytek-vigor2962-vigor3910-and-vigor3912 · +0/−11 lines since 2026-12-27T0355Z-intel (2026-12-27) · no signal words

Unreadable this fire (the snapshot keeps the last good read; open one by hand only when its entry's exploitation or fix status rests on it): https://status.n-able.com/2026/11/10/n-central-2026-4-hf2-release-notes/ (fetch_source: all transports failed for https://status.n-able.com/2026/11/10/n-central-2026-4-hf2-release-notes/: direct=(direct HTTP 403, 1863 B); trafilatura=); https://status.n-able.com/2026/11/16/n-central-2026-4-hf3-release-notes/ (fetch_source: all transports failed for https://status.n-able.com/2026/11/16/n-central-2026-4-hf3-release-notes/: direct=(direct HTTP 403, 1863 B); trafilatura=); https://status.n-able.com/2026/12/14/n-central-2026-4-2-release-notes/ (fetch_source: all transports failed for https://status.n-able.com/2026/12/14/n-central-2026-4-2-release-notes/: direct=(direct HTTP 403, 1863 B); trafilatura=(n); https://www.drupal.org/psa-2026-12-21 (fetch_source: all transports failed for https://www.drupal.org/psa-2026-12-21: direct=(direct hit returned an anti-bot/challenge body); trafilatura=(no readable); https://www.drupal.org/sa-core-2026-020 (fetch_source: all transports failed for https://www.drupal.org/sa-core-2026-020: direct=(direct hit returned an anti-bot/challenge body); trafilatura=(no readab); https://www.upwind.io/blog/java4shell-what-we-know-now-and-what-comes-next/ (fetch_source: all transports failed for https://www.upwind.io/blog/java4shell-what-we-know-now-and-what-comes-next/: direct=(direct HTTP 429, 25212 B); trafilat); https://www.w3.org/blog/2026/security-incident-of-19-20-december-2026/ (fetch_source: all transports failed for https://www.w3.org/blog/2026/security-incident-of-19-20-december-2026/: direct=(direct HTTP 403, 5991 B); trafilatura=(n)

Re-rendered (almost no line matches the last read: a new layout or reader, re-seeded, not compared; open one by hand only when its entry's fix or exploitation status rests on it): https://grafana.com/security/security-advisories/cve-2026-142621 (2026-12-23/cve-2026-142621-grafana-sql-expressions-memory-corruption)

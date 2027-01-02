# Your mission (S1)

Which vulnerabilities entered *confirmed* in-the-wild exploitation in-window? Which new flaws carry the imminent-exploitation profile (pre-auth RCE on an exposed edge class plus a public PoC plus verified scanning, or mechanics that force the timeline)? A flaw the regular patch cycle handles is a one-line drop, except one that gives an unauthenticated network attacker control of an edge, mail, identity or management product, which your definition returns as an item. For every scheduled multi-product release in the window (Patch Tuesday, Oracle, SAP, Adobe, Fortinet, Ivanti, Cisco bundles, a CERT's multi-product bundle), which CVEs are exploited, publicly disclosed, or pre-auth network-reachable at CVSS ≥ 9.0? Each returns as an item or with a one-line drop reason, read from the vendor's own structured table (risk matrix, CSAF, update guide: for Microsoft one `msrc triage <YYYY-Mon>` prints every row at this bar, and for Oracle one `oracle triage <YYYY-Mon>`). Did a vendor or CERT revise an advisory a recent entry cites, or one behind an entry that still marks a CVE no-patch (replaced hotfix, new exploitation status, incomplete fix)? The revision watch at the end of your slice, when it ran, answers it mechanically: every cited advisory that changed since an earlier fire read it, with the lines the publisher added. Each one that moves what a defender does is an `update-of` item. Products of the attack surface (the definition's § Attack surface duties). When `work/<run-id>/slice.S8.md` exists, a CVE in it is S8's: name it only when your source says more than its row. EUVD and the GitHub Advisory Database are read by the vulnerability stream and stand in no slice. Shape: exploitation ground truth first (KEV, the vendor's own word), then advisories and exploit research. Every candidate CVE pivots to the vendor advisory for component, prerequisites, affected and fixed versions, exploitation status with the named cluster, and passages.

# Slice S1 — 32 records (window 26 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row). An item marked `[covered? <term> → <entry>]` names a story that in-window entry carries (its parenthesis: whether the entry cites this publisher, and whether the item is dated after the entry's last update): open it only when its title promises a development the entry lacks, which an uncited publisher or a later date makes likely (`coverage_lookup.py check` prints the entry), and when the term is a false match, triage it as new. A mark reading `<CVE> (older entry)` names an entry outside the coverage window that carries the CVE: news on it is most likely a development, an update record on that entry when it clears PD-11.

## advisories-ncsc-nl — NCSC-NL — Security Advisories [essential/active, essential, lookback 26 h, rss, rel A]
url https://advisories.ncsc.nl/rss/advisories
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-30

## anssi-fr — ANSSI / CERT-FR [essential/active, essential, lookback 26 h, api, rel A]
url https://www.cert.ssi.gouv.fr/ · feed https://www.cert.ssi.gouv.fr/feed/
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-30

## bsi-de — BSI Germany — CERT-Bund WID [essential/active, essential, lookback 26 h, rss, rel A]
url https://wid.cert-bund.de/content/public/securityAdvisory/rss · recipe `bsi-rss --hours 48 --feed`, probed as `bsi-rss --hours 48 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-31

## cert-eu — CERT-EU [essential/active, essential, lookback 26 h, api, rel A]
url https://cert.europa.eu/publications/security-advisories · feed https://cert.europa.eu/publications/security-advisories-rss
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-21

## cisa-advisories — CISA Cybersecurity Advisories [essential/active, essential, lookback 26 h, bridge, rel A]
url https://www.cisa.gov/news-events/cybersecurity-advisories · feed https://www.cisa.gov/cybersecurity-advisories/all.xml · recipe `cisa csaf-recent 10`
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-31

## cisa-kev — CISA Known Exploited Vulnerabilities Catalog [essential/active, essential, lookback 26 h, api, rel A]
url https://www.cisa.gov/known-exploited-vulnerabilities-catalog
notes ….08.18 and the four 2026-08-18 additions; the feed path works when every cisa.gov HTML path 403s. | 2026-09-30 (v4.18): KEV stays on `cisa-kev`, which reads in-container with no reader. CLAUDE.md now allows WebFetch on cisa.gov pages that have no structured recipe (news, alerts, directives), so the older 'Do NOT call WebFetch on cisa.gov' line applies to the KEV feed only. (2026-09-30T0634Z-audit)

## ncsc-ch-security-hub — NCSC Switzerland — Cyber Security Hub (CSH) / GovCERT.ch [essential/active, essential, lookback 26 h, api, rel A]
url https://security-hub.ncsc.admin.ch/#/dashboard · recipe `ncsc-csh recent 1 --json`, probed as `ncsc-csh recent 60 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-31

## ncsc-uk — NCSC UK [essential/active, essential, lookback 26 h, bridge, rel A]
url https://www.ncsc.gov.uk/section/keep-up-to-date/reports-advisories · feed https://www.ncsc.gov.uk/api/1/services/v1/all-rss-feed.xml
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-30

## fortinet-psirt — Fortinet FortiGuard PSIRT advisories [essential/active, essential, lookback 26 h, rss, rel A]
url https://fortiguard.fortinet.com/psirt · feed https://filestore.fortinet.com/fortiguard/rss/ir.xml
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-14

## msrc-update-guide — Microsoft Security Response Center, Security Update Guide [essential/active, essential, lookback 26 h, api, rel A]
url https://msrc.microsoft.com/update-guide · recipe `msrc recent 10`, probed as `msrc recent 60 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-30

## paloalto-psirt — Palo Alto Networks Security Advisories [essential/active, essential, lookback 26 h, rss, rel A]
url https://security.paloaltonetworks.com/ · feed https://security.paloaltonetworks.com/rss.xml
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-24

## watchtowr-intelligence — watchTowr Intel (Rapid Reaction bulletins and Vulnerability FAQ pages) [essential/active, essential, lookback 26 h, bridge, rel B]
url https://watchtowr.com/intelligence/ · feed https://watchtowr.com/feed/
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-17

## mysites-guru — mySites.guru (Joomla/WordPress fleet security) [standard/active, new, lookback 26 h, rss, rel B]
url https://mysites.guru/blog/ · feed https://mysites.guru/rss.xml
probe: new, 7 unseen in-window item(s)
  - 2027-01-02 Phoca Gallery 6.1.11 fixes an RSS feed that showed private images <https://mysites.guru/blog/phoca-gallery-6-1-11-rss-feed-private-images/>
  - 2027-01-01 Attachments 5.0.2: Security Release for the Joomla Extension <https://mysites.guru/blog/attachments-5-0-2-security-release/>
  - 2027-01-01 Solidshop 1.11.0 Stops Visitors Reading and Voiding Shop Invoices <https://mysites.guru/blog/solidshop-1-11-0-security-release/>
  - 2027-01-01 SchuWeb Sitemap 5.3.3 Fixes a No-Login SQL Injection in the HTML Sitemap <https://mysites.guru/blog/schuweb-sitemap-5-3-3-security-release/>
  - 2027-01-01 Proclaim 10.7.21: Joomla Extension Let a Visitor Comment Run Admin Script <https://mysites.guru/blog/proclaim-10-7-21-security-release/>
  - 2027-01-01 MuRu Guard 4.8.1: Security Release for the Joomla Extension's Shield <https://mysites.guru/blog/muru-guard-4-8-1-security-release/>
  - 2027-01-01 Kunena 6.4.23 Came a Day After Support Ended, and Still Leaves Kunena 6 Behind 7.1.5 <https://mysites.guru/blog/kunena-6-4-23-security-release/>
notes …ed 2026-08-24). Do NOT re-pin to jina. | 2026-12-29 2026-12-29T0355Z-intel: the feed reads and is current; flagged irrelevant only because this week's titles carry one security term. No recipe change.

## pwn-ai — PWN.AI (Nigusu Kasahun) [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://pwn.ai/blog/ · recipe `sitemap https://pwn.ai/sitemap.xml --prefix https://pwn.ai/blog/`
probe: new, 3 unseen in-window item(s), 1 already cited, 6 triaged and dropped by an earlier fire (`--items pwn-ai` lists them) — an earlier fire's probe listed every unseen page: each lastmod moved on an old page, a revision or a re-save, so open one only where a revision would matter (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2027-01-01 select your own origin spoofing chrome s address bar with native ui <https://pwn.ai/blog/select-your-own-origin-spoofing-chrome-s-address-bar-with-native-ui> [listed before: its lastmod moved, not a new post]
  - 2027-01-01 cve 2025 54322 zeroday unauthenticated root rce affecting 70 000 hosts <https://pwn.ai/blog/cve-2025-54322-zeroday-unauthenticated-root-rce-affecting-70-000-hosts> [listed before: its lastmod moved, not a new post]
  - 2027-01-01 the search for agi through security and novelity <https://pwn.ai/blog/the-search-for-agi-through-security-and-novelity> [listed before: its lastmod moved, not a new post]
notes …e health check reads it inside the container (extract+direct), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## siemens-productcert — Siemens ProductCERT security advisories [standard/active, new, lookback 26 h, rss, rel A]
url https://cert-portal.siemens.com/productcert/ · feed https://cert-portal.siemens.com/productcert/rss/advisories.atom
probe: new, 1 unseen in-window item(s)
  - 2027-01-01 SSA-252411 V1.0: Authentication Bypass Vulnerability in Industrial Edge Management <https://cert-portal.siemens.com/productcert/html/ssa-252411.html> [listed late: the feed did not hold it at the last fire, so it lies in your lookback, whatever its date]
notes …26-11-29 intel run (S1): `extract` drops the first (product) column of the affected-products table; read the raw HTML with `url --direct` to get product names, the revision history survives `extract`.

## safedep — SafeDep (open-source supply-chain research) [standard/active, new, lookback 26 h, rss, rel B]
url https://safedep.io/blog · feed https://safedep.io/rss.xml
probe: new, 2 unseen in-window item(s)
  - 2027-01-01 The Supply Chain Gap in Agentic Pentesting <https://safedep.io/blog/agentic-pentesting-supply-chain-gap>
  - 2027-01-01 ProjectDiscovery Supply Chain Incident: What Nuclei Templates v10.5.6 and nuclei-action@v3 Exposed <https://safedep.io/blog/projectdiscovery-supply-chain-attack-nuclei-templates>
notes … `extract` reads each post. Candidate: promote to active after 3 contributing runs. | 2026-10-30 (2026-10-30T0255Z-intel): promoted to active, cited by published entries from at least 3 distinct runs.

## oss-security — oss-security mailing list (openwall.com) [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.openwall.com/lists/oss-security/ · feed https://seclists.org/rss/oss-sec.rss
probe: new, 12 unseen in-window item(s)
  - 2027-01-02 Re: LLMs reviewing LLM authored code and security gates (was: Northstar web browser) <https://seclists.org/oss-sec/2027/q1/9>
  - 2027-01-01 LLMs reviewing LLM authored code and security gates (was: Northstar web browser) <https://seclists.org/oss-sec/2027/q1/8>
  - 2027-01-01 Re: Qt 5.9 to 6.12.1: TLS certificate check can be bypassed for IPv6 addresses <https://seclists.org/oss-sec/2027/q1/7>
  - 2027-01-01 Re: Northstar web browser <https://seclists.org/oss-sec/2027/q1/6>
  - 2027-01-01 Re: Northstar web browser <https://seclists.org/oss-sec/2027/q1/5>
  - 2027-01-01 Northstar web browser <https://seclists.org/oss-sec/2027/q1/4>
  - 2027-01-01 Northstar etc. <https://seclists.org/oss-sec/2027/q1/3>
  - 2027-01-01 CVE-2026-102617: Apache Kyuubi: Remote code execution in the Hive JDBC driver <https://seclists.org/oss-sec/2027/q1/2>
  - 2027-01-01 CVE-2026-86266: Apache Kyuubi: LDAP authentication access-restriction bypass <https://seclists.org/oss-sec/2027/q1/1>
  - 2027-01-01 CPython [CVE-2026-159501] asyncio.StreamWriter.start_tls() reads plaintext buffered before a client-side TLS upgrade as TLS-protected data <https://seclists.org/oss-sec/2027/q1/0>
  - 2027-01-01 Re: US Government advisory on cryptographic algorithms <https://seclists.org/oss-sec/2026/q4/1427>
  - 2027-01-01 Northstar, abuse of supply chain infrastructure, and social engineering tactics against multiple Linux distributions <https://seclists.org/oss-sec/2026/q4/1426>
notes … index https://www.openwall.com/lists/oss-security/<YYYY>/<MM>/ reads cleanly with extract and lists every post of the month (from the demoted duplicate openwall-oss-security, 2026-12-02T2049Z-intel).

## redhat-product-security-cve — Red Hat Product Security (CVE pages and RHSA errata) [standard/active, new, lookback 26 h, bridge, rel A]
url https://access.redhat.com/security/cve/cve-2026-123710 · recipe `redhat-cve --days 14 --feed`, probed as `redhat-cve --days 14 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 1 unseen in-window item(s)
  - 2026-12-31 perl-cpanel-json-xs: perl-cpanel-json-xs: Memory corruption via crafted object deserialization (CVE-2026-163598, Red Hat critical, CVSS 9.8) <https://access.redhat.com/security/cve/cve-2026-163598> [covered? cpanel → 2026-12-04/acronis-backup-plugin-for-cpanel-whm-and-plesk-extension-cve (publisher not cited, dated after its last update)] [listed late: the feed did not hold it at the last fire, so it lies in your lookback, whatever its date]
notes …quiet days (the recipe lists Red Hat critical and important CVEs only) and the health check read the empty list as a shell; a 14-day window returns the current items (newest 2026-12-09 on 2026-12-13).

## broadcom-vmware-security-advisories — Broadcom security advisories (VMware VMSA, Tanzu, Symantec, CA enterprise software) [standard/active, new, lookback 26 h, api, rel A]
url https://support.broadcom.com/web/ecx/security-advisory?segment=VC · recipe `broadcom 20 --feed`, probed as `broadcom 20 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 1 unseen in-window item(s)
  - 2026-12-28 Security Advisory — Test Data Manager Portal 5.0.110.0 (High, 0 CVEs) <https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/40208> [listed late: the feed did not hold it at the last fire, so it lies in your lookback, whatever its date]
notes … `extract`. Symantec's and some IMS ones redirect to a Broadcom sign-in (2026-12-03: 39897, 39845, 39632): the listing line is the lead, the CVE's EUVD record or the product's KB article the citation.

## debian-security-tracker — Debian Security Tracker [standard/active, new, lookback 26 h, bridge, rel A]
url https://security-tracker.debian.org/tracker/ · feed https://www.debian.org/security/dsa · recipe `extract https://security-tracker.debian.org/tracker/CVE-2026-99362`
probe: new, 2 unseen in-window item(s)
  - 2027-01-02 DSA-6744-1 libimage-exiftool-perl - security update <https://lists.debian.org/debian-security-announce/2027/msg00001.html>
  - 2027-01-01 DSA-6743-1 linux - security update <https://lists.debian.org/debian-security-announce/2027/msg00000.html> [listed late: the feed did not hold it at the last fire, so it lies in your lookback, whatever its date]
notes …6-12-14 (S1): lists.debian.org and www.debian.org DSA pages answer extract with a proof-of-work challenge; extract security-tracker.debian.org/tracker/DSA-<n>-1 lists the DSA's CVEs and fixed version.

## euvd-exploited-vendor-watch — ENISA EUVD vendor watch (exploited edge, file-transfer, remote-access, webmail, print, identity, collaboration and AI-serving products without a feed) [standard/active, new, lookback 26 h, api, rel A]
url https://euvd.enisa.europa.eu/search · recipe `enisa-euvd vendor Progress Software SolarWinds Roundcube Fortra Juniper Networks Barracuda Networks BeyondTrust Commvault Cleo CrushFTP Gladinet SimpleHelp RARLAB CyberArk Nextcloud Moodle Jenkins PaperCut Ubiquiti SmarterTools geoserver Ping Identity Omnissa ownCloud ONLYOFFICE TrueConf Sangoma FreePBX Hikvision Ahsay Kentico BerriAI langflow --days 7 --feed`, probed as `enisa-euvd vendor Progress Software SolarWinds Roundcube Fortra Juniper Networks Barracuda Networks BeyondTrust Commvault Cleo CrushFTP Gladinet SimpleHelp RARLAB CyberArk Nextcloud Moodle Jenkins PaperCut Ubiquiti SmarterTools geoserver Ping Identity Omnissa ownCloud ONLYOFFICE TrueConf Sangoma FreePBX Hikvision Ahsay Kentico BerriAI langflow --days 7 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 1 unseen in-window item(s)
  - 2027-01-01 ONLYOFFICE: ONLYOFFICE Document Server · 1 CVE(s) CVE-2026-97727 · max 8.6 <https://github.com/ONLYOFFICE/DocumentServer/blob/master/CHANGELOG.md>
notes …ne-security-advisories), so the earlier remark that Zoho is covered through manageengine-metal no longer holds. Thirty-three vendors read in 14 s and listed 15 advisories for the 7 days to 2026-12-07.

## lupovis-blog — Lupovis (blog) [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.lupovis.io/blog · recipe `sitemap https://www.lupovis.io/blog --prefix https://www.lupovis.io/blog/`
probe: new, 2 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  Domain admin to ransomware in a car dealership: the full kill chain We obtained the working files of a crew that owned the Windows domain of a US car dealership group in December 2026. Its scripts sho <https://www.lupovis.io/blog/dealership-domain-admin-to-rhysida-ransomware-kill-chain>
  -  4.6 million identities: an AI agent's ledger from a Belgian insurer breach The breach of a major Belgian insurer was disclosed on 8 December. We obtained the working files of the AI agent behind the c <https://www.lupovis.io/blog/belgian-insurer-ai-agent-ledger-4-6-million-identities>
notes …2026-12-24 platform review 2026-12-24 (R6 of 2026-12-24T0355Z-intel): health_cmd lists the blog index post links, so the planner compares the listing with the last read and a quiet listing is skipped.

## orange-cyberdefense-advisories — Orange Cyberdefense advisories (advisories.orangecyberdefense.com) [standard/active, rotation, lookback 50 h, bridge, rel B]
url https://advisories.orangecyberdefense.com/api/advisories/
notes …es with an exploited-in-the-wild flag and fixed builds; carried the Systancia CyberElements chain and the Evidian fix detail. JSON list at /api/advisories/, one record at /api/advisories/<id>/; read with fetch_source.py extract. | 2026-12-31 (2026-12-31T0355Z-intel): promoted candidate to active, cited by published entries from 3 distinct runs (latest 2026-12-31T0355Z-intel; sources.promotion_due)

## vulncheck-advisories — VulnCheck advisories (CNA) [standard/active, rotation, lookback 50 h, bridge, rel B]
url https://www.vulncheck.com/advisories
notes …Added 2026-12-19T0355Z-intel: CNA records for open-source products that vendors publish only as GitHub commits (Nextcloud 2FA bypass CVE-2026-155682 in this fire). Reads with extract. | 2026-12-19 (2026-12-19T0355Z-intel): promoted candidate to active, cited by published entries from 22 distinct runs (latest 2026-12-10T0355Z-intel; sources.promotion_due)

## calif-codex — Calif / Codex security research (blog.calif.io) [standard/active, rotation, lookback 26 h, bridge, rel B]
url https://calif.io/research · feed https://blog.calif.io/feed · recipe `extract https://calif.io/research`
probe: stale-feed — 2026-10-16
notes …ce.py extract https://calif.io/research` is a clean dated listing and a better recipe than the Substack feed (feed newest 2026-10-16, listing newest 2026-10-29). | 2026-12-16 2026-12-16 (2026-12-16T0355Z-intel): source_health read the Substack feed (newest 2026-10-16) while the research listing carries Java4Shell (2026-11-17) and OEMpocalypse Part 2 (2026-11-26); health_cmd now reads that listing.

## ccb-belgium — Centre for Cybersecurity Belgium (CCB) [standard/active, rotation, lookback 26 h, bridge, rel A]
url https://ccb.belgium.be/advisories
notes …ch exposes /advisories/<slug> hrefs and each warning page then reads with `extract`. | 2026-12-06 extract and url --direct 403 (Akamai), WebFetch 403; `fetch_source.py url <advisories URL>` without --direct (reader fallback) lists /advisories/<slug> hrefs with dates. | 2026-12-18 2026-12-18: working recipe is url https://ccb.belgium.be/advisories without --direct; the --direct transport is blocked

## certvde — CERT@VDE (certvde.com), coordinated industrial and OT advisories [standard/active, rotation, lookback 26 h, bridge, rel A]
url https://certvde.com/en/advisories/ · recipe `sitemap https://certvde.com/sitemaps/sitemap-en.xml --prefix https://certvde.com/en/advisories/`
probe: stale-feed — 2026-11-02
notes … after 3 contributing runs. Promoted to active 2026-12-02 (v4.25): sources.promotion_due counted 3 contributing runs; VDE-2026-116 (the CmpWebServer advisory) was read with `url --direct` and folded into the CODESYS entry. | 2026-12-02 (platform review, v4.40): health_cmd is a sitemap scoped to the publication path, so plan_sweep probes this feedless source and source_health reads the same listing

## ellio-threat-research — ELLIO Threat Research Lab [standard/candidate, rotation, lookback 26 h, bridge, rel B]
url https://ellio.tech/en/blog/ · feed https://ellio.tech/en/blog/feed.xml · recipe `extract https://ellio.tech/en/blog/node2shell-cve-2026-111497-rce-on-stock-nodejs-builds/`
probe: stale-feed — 2026-10-25
notes …xtract <post URL>` reads a post. Candidate: promote to active after 3 contributing runs. | 2026-12-02 2026-12-02 (platform review, v4.40): rss_url set from feed autodiscovery, so the probe reads this record every fire instead of waiting for rotation (29 dated items, newest 2026-10-25). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## halo-status — Halo Service Solutions (status.haloservicesolutions.com) [standard/candidate, rotation, lookback 26 h, bridge, rel A]
url https://status.haloservicesolutions.com/
notes …Added 2026-12-28T0355Z-intel: the vendor's primary incident notices for HaloPSA (used by MSPs); reads with fetch_source.py extract on the incident URL.

## hivepro-threat-advisories — Hive Pro (threat advisories) [standard/candidate, rotation, lookback 26 h, bridge, rel C]
url https://www.hivepro.com/threat-advisory/
notes …Added 2026-12-16T0355Z-intel: origin of the 2026-12-10 first-hand account of AI-assisted exploitation of vCenter CVE-2026-123903 (SSO directory dump, STS key theft) that the CISA KEV addition of 2026-12-15 corroborated, found only through the S1 ledger. The listing and article pages read cleanly with `extract`; no feed probed.

## horizon3-ai — Horizon3.ai (Attack Research / NodeZero) [standard/active, rotation, lookback 26 h, webfetch, rel B, health webfetch-only: read it with `WebFetch`]
url https://horizon3.ai/attack-research/ · feed https://horizon3.ai/feed/
probe: failed — feed unreadable: direct=(upstream HTTP 403), the reader was not tried (--no-jina)
  the host refuses or stalls this container: read the listing with `WebFetch` (the record's fetch method, outbound-links template), and each post with `extract` first
notes …s and spot CVE ids. | 2026-12-20 2026-12-20 audit: WebFetch with the outbound-links template read the attack-research listing: items dated 2026-12-09 to 2026-12-14 (IIS CVE-2026-105519, NemesIIS, Cacti H3-2026-0093, WP Rocket, Jira, vCenter, Oracle EBS), current and on topic; every CVE among them is covered. | 2026-12-27 audit: read once with WebFetch, listing current, newest 2026-12-21, on topic.

## karimi-honeypot-data — Adel Karimi (Perplexity), honeypot-data reports [standard/active, rotation, lookback 26 h, bridge, rel B]
url https://github.com/0x4D31/honeypot-data/tree/main/reports/php2shell · feed https://github.com/0x4D31/honeypot-data/commits/main.atom · recipe `url --direct https://api.github.com/repos/0x4D31/honeypot-data/commits?path=reports&per_page=3`
probe: stale-feed — 2026-10-26
notes …t` of the GitHub blob page (which falls through to the empty jina reader pool and reports needs-content-fix) to the dated commits API `url --direct 'https://api.github.com/repos/0x4D31/honeypot-data/commits?path=reports&per_page=3'`, which reads with no credit (newest commit 2026-10-26). | 2026-12-03 (platform review): the repository's commit Atom feed dates every report added. The probe reads it.

# Revised advisories behind covered entries — 20 changed of 418 watched (0 seeded, 11 unreadable, 387 unchanged)

Each page below is cited by every entry named under it and changed since the fire named read it. An entry that cites a page is named whatever its age, so check each named entry on its own: one may already carry the change while an older one still states the opposite. The dedup lookup prints an older one as a single STORE line, so read its file `entries/<entry-id>.md`. The fresh read is in this run's cache: `fetch_source.py --run <run-id> --grep '<term>' cached <URL>` prints its matching passages without a download (for a page shown `read as` a twin, pass the twin URL). Triage each on its added lines first: return an `update-of:<entry-id>` item only when the change moves what a defender does (exploitation status or attribution, a fixed version or its date added or replaced, a product or version moved into or out of the affected list, severity, a workaround withdrawn), after checking the entry does not already carry it, and name the revision as the page prints it. A line marked `!` is the publisher's own revision note, a dated note saying what the revision added or a row moving products or fixes: a clause resting on what it added names that revision and its date, and it is never churn until you have checked every product and version it names against the entry's wording. A page whose added lines name a product, a fixed build or an upgrade target is dropped only with its own reason (the 2026-12-18 and 12-19 fires dropped Cisco ASA v1.1, Siemens SSA-810379 V1.2 and a Barracuda revision in a lumped list, and each had added a product, a configuration or a changed fix the entries lacked): name the line you checked and where the entry already says it. A fix counts as already in the entry only when the entry carries its condition too (a paid subscription, an edition, a branch, a configuration), not only the fixed version. Navigation, styling and re-dated boilerplate are dropped. Removed lines are counted, never stored (a snapshot keeps line hashes only, so no file holds the old text): compare the added lines with the entry's own wording, and `--grep` the cached page for the rest (`fetch_source.py --run <run-id> --grep '<regex>' cached <URL>`). Record the outcome in one source_ledger row `{ id: revision-watch, attempted: true, in_horizon_items: <changed>, returned: <items>, note: "<host>: <one-word reason>; …" }`.

## https://grafana.com/security/security-advisories/cve-2026-142621
entries 2026-12-23/cve-2026-142621-grafana-sql-expressions-memory-corruption · +5/−2 lines since 2027-01-01T0355Z-intel (2027-01-01)
  + title: "CVE-2026-142621: RCE in SQL Expressions via Memory Corruption"
  + url: https://grafana.com/security/security-advisories/cve-2026-142621/
  + description: A race condition in Grafana's SQL expressions feature could corrupt memory in the Grafana server. A user with the Viewer role, or an anonymous visitor…
  + tags: ['Logs', 'Grafana', 'Traces', 'Metrics', 'Observability', 'Monitoring', 'Analytics']
  + pagetype: website

## https://previdian.com/CVE-2026-110355
entries 2026-12-28/cve-2026-110355-imperia-cms-unauthenticated-server-side · +16/−16 lines since 2027-01-01T0355Z-intel (2027-01-01)
  + Updated 02 Jan 2027
  + CVE-2026-110355 exploitation attempts over the last 36 days
  + Yes. Previdian sensors have observed 20 exploitation attempts, 10 unique attacker IPs, and 7 countries targeting CVE-2026-110355. First observed Nov 29, 2026; last observed Jan 01, 2027. Confidence is confirmed.
  + 20
  + 10
  + 7
  + ID · LT · LU · NO · PK · RO · UA
  + 6 Dec
  + … 8 more added lines (read the cached page)

## https://previdian.com/CVE-2026-120706
entries 2026-12-31/cve-2026-120706-geoserver-wps-file-read-and-ssrf-sees · +2/−2 lines since 2027-01-01T0355Z-intel (2027-01-01)
  + Updated 02 Jan 2027
  + 2 Jan

## https://previdian.com/CVE-2026-145705
entries 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · +14/−14 lines since 2027-01-01T0355Z-intel (2027-01-01)
  + Updated 02 Jan 2027
  + CVE-2026-145705 exploitation attempts over the last 25 days
  + Yes. Previdian sensors have observed 115 exploitation attempts, 30 unique attacker IPs, and 16 countries targeting CVE-2026-145705. First observed Dec 10, 2026; last observed Jan 02, 2027. Listed in CISA KEV. Also report
  + 115
  + 30
  + 16
  + CH · CN · DE · FI · FR · HK · IN · KN · KR · NL · SA · SC · SG · TW · US · VN
  + 15
  + … 6 more added lines (read the cached page)

## https://previdian.com/CVE-2026-155121
entries 2026-12-04/mitel-misa-2026-0015-micollab-and-mivb-svi-vulnerabilities · +12/−13 lines since 2027-01-01T0355Z-intel (2027-01-01)
  + Updated 02 Jan 2027
  + CVE-2026-155121 exploitation attempts over the last 11 days
  + Yes. Previdian sensors have observed 193 exploitation attempts, 74 unique attacker IPs, and 19 countries targeting CVE-2026-155121. First observed Dec 24, 2026; last observed Jan 01, 2027. Also reported by third-party so
  + 193
  + 74
  + 31
  + 26 Dec
  + 2 Jan
  + … 4 more added lines (read the cached page)

## https://previdian.com/CVE-2026-19490
entries 2026-08-20/cve-2026-19490-netscaler-gateway-aaa-auth-bypass · +15/−15 lines since 2027-01-01T0355Z-intel (2027-01-01)
  + Updated 02 Jan 2027
  + Yes. Previdian sensors have observed 72 exploitation attempts, 20 unique attacker IPs, and 6 countries targeting CVE-2026-19490. First observed Sep 03, 2026; last observed Jan 02, 2027. Listed in CISA KEV. Also reported 
  + 72
  + 5
  + 4 Oct
  + 23 Oct
  + 11 Nov
  + 30 Nov
  + … 7 more added lines (read the cached page)

## https://previdian.com/CVE-2026-94182
entries 2026-12-27/cve-2026-94182-papercut-ng-mf-weak-authentication · +13/−13 lines since 2027-01-01T0355Z-intel (2027-01-01)
  + Updated 02 Jan 2027
  + CVE-2026-94182 exploitation attempts over the last 17 days
  + Yes. Previdian sensors have observed 496 exploitation attempts, 56 unique attacker IPs, and 22 countries targeting CVE-2026-94182. First observed Dec 18, 2026; last observed Jan 02, 2027. Listed in CISA KEV. Also reporte
  + 496
  + 56
  + 22
  + AM · AU · BD · BG · CA · CN · DE · FR · GB · GE · HK · ID · IL · JP · KN · LT · NL · PL · SA · SG · TR · US
  + 29 Dec
  + … 5 more added lines (read the cached page)

## https://security-tracker.debian.org/tracker/CVE-2026-125632
entries 2026-12-20/cve-2026-125632-samba-anonymous-svcctl-memory-disclosure · +1/−1 lines since 2026-12-31T0355Z-intel (2026-12-31)
  + | bookworm (security) | 2:4.17.12+dfsg-0+deb12u6 | fixed |

## https://security-tracker.debian.org/tracker/CVE-2026-126983
entries 2026-12-25/cve-2026-126983-windows-smb-signing-nonce-reuse-with-no · +1/−1 lines since 2026-12-31T0355Z-intel (2026-12-31)
  + | bookworm (security) | 2:4.17.12+dfsg-0+deb12u6 | fixed |

## https://security-tracker.debian.org/tracker/CVE-2026-135113
entries 2026-12-20/cve-2026-125632-samba-anonymous-svcctl-memory-disclosure · +1/−1 lines since 2026-12-31T0355Z-intel (2026-12-31)
  + | | bookworm (security) | 2:4.17.12+dfsg-0+deb12u6 | fixed |

## https://security-tracker.debian.org/tracker/CVE-2026-99362
entries 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root · +1/−1 lines since 2027-01-01T0355Z-intel (2027-01-01)
  + | | trixie (security) | 6.12.124-1 | fixed |

## https://security-tracker.debian.org/tracker/DLA-5016-1
entries 2026-12-20/cve-2026-125632-samba-anonymous-svcctl-memory-disclosure, 2026-12-25/cve-2026-126983-windows-smb-signing-nonce-reuse-with-no · +1/−1 lines since 2026-12-31T0355Z-intel (2026-12-31)
  + | | bookworm (security) | 2:4.17.12+dfsg-0+deb12u6 | fixed |

## https://security.business.xerox.com/wp-content/uploads/2026/11/Xerox_Security_Bulletin_XRX26-016_PHP2Shell_CVE-2026-109618_CVE-2026-109619_v8.pdf
entries 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november · +0/−11 lines since 2027-01-01T0355Z-intel (2027-01-01) · no signal words

## https://security.business.xerox.com/wp-content/uploads/2026/12/Xerox-Security-Bulletin-XRX26-023-for-NemesIIS-CVE-2026-142748.pdf
entries 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · +0/−11 lines since 2027-01-01T0355Z-intel (2027-01-01) · no signal words

## https://security.hitachivantara.com/api/v1/security-advisories/29294
entries 2026-12-29/cve-2026-160357-hitachi-content-platform · +1/−1 lines since 2027-01-01T0355Z-intel (2027-01-01) · no signal words
  + "trace_id": "9a4ceeb6d05530453112ae89558d21b7"

## https://securitydocs.business.xerox.com/wp-content/uploads/2026/11/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v6.pdf
entries 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november · +0/−11 lines since 2027-01-01T0355Z-intel (2027-01-01) · no signal words

## https://securitydocs.business.xerox.com/wp-content/uploads/2026/11/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v7.pdf
entries 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november · +0/−11 lines since 2027-01-01T0355Z-intel (2027-01-01) · no signal words

## https://socradar.io/blog/cve-2026-19490-netscaler-mass-exploitation/
entries 2026-08-20/cve-2026-19490-netscaler-gateway-aaa-auth-bypass · +1/−1 lines since 2026-12-31T0355Z-intel (2026-12-31) · no signal words
  + The operator is unattributed. The report is written in Russian, which shows a working language and says nothing certain about nationality or state backing. SOCRadar found no overlap with the IP addresses published in the

## https://socradar.io/blog/global-nemesiis-campaign-cve-2026-142748/
entries 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · +1/−1 lines since 2026-12-28T0355Z-intel (2026-12-28) · no signal words
  + The operator is unattributed. Operator notes, agent notes and LLM answers are in Chinese, which is not enough to name a group. The activity is consistent with espionage-style collection, and no ransomware or encryption w

## https://socradar.io/blog/us-government-exploitation-nemesiis-cve-2026-142748/
entries 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · +1/−1 lines since 2026-12-31T0355Z-intel (2026-12-31) · no signal words
  + - On **25 hosts**, the threat actor **recorded SYSTEM-level execution** through PrintSpoofer, EfsPotato and PrintNotifyPotato variants, with GodPotato staged on the payload server

Unreadable this fire (the snapshot keeps the last good read; open one by hand only when its entry's exploitation or fix status rests on it): https://activemq.apache.org/security-advisories.data/CVE-2026-149112-announcement.txt (fetch_source: all transports failed for https://activemq.apache.org/security-advisories.data/CVE-2026-149112-announcement.txt: direct=(); trafilatura=(no readab); https://activemq.apache.org/security-advisories.data/CVE-2026-149118-announcement.txt (fetch_source: all transports failed for https://activemq.apache.org/security-advisories.data/CVE-2026-149118-announcement.txt: direct=(); trafilatura=(no readab); https://activemq.apache.org/security-advisories.data/CVE-2026-154292-announcement.txt (fetch_source: all transports failed for https://activemq.apache.org/security-advisories.data/CVE-2026-154292-announcement.txt: direct=(); trafilatura=(no readab); https://docs.pexip.com/admin/security_bulletins.htm (fetch_source: all transports failed for https://docs.pexip.com/admin/security_bulletins.htm: direct=(<urlopen error [Errno 104] Connection reset by peer>); traf); https://status.n-able.com/2026/11/10/n-central-2026-4-hf2-release-notes/ (fetch_source: all transports failed for https://status.n-able.com/2026/11/10/n-central-2026-4-hf2-release-notes/: direct=(direct HTTP 403, 1863 B); trafilatura=); https://status.n-able.com/2026/11/16/n-central-2026-4-hf3-release-notes/ (fetch_source: all transports failed for https://status.n-able.com/2026/11/16/n-central-2026-4-hf3-release-notes/: direct=(direct HTTP 403, 1863 B); trafilatura=); https://status.n-able.com/2026/12/14/n-central-2026-4-2-release-notes/ (fetch_source: all transports failed for https://status.n-able.com/2026/12/14/n-central-2026-4-2-release-notes/: direct=(direct HTTP 403, 1863 B); trafilatura=(n); https://www.drupal.org/psa-2026-12-21 (fetch_source: all transports failed for https://www.drupal.org/psa-2026-12-21: direct=(direct hit returned an anti-bot/challenge body); trafilatura=(no readable); https://www.drupal.org/sa-core-2026-020 (fetch_source: all transports failed for https://www.drupal.org/sa-core-2026-020: direct=(direct hit returned an anti-bot/challenge body); trafilatura=(no readab); https://www.upwind.io/blog/java4shell-what-we-know-now-and-what-comes-next/ (fetch_source: all transports failed for https://www.upwind.io/blog/java4shell-what-we-know-now-and-what-comes-next/: direct=(direct HTTP 429, 25206 B); trafilat); … 1 more

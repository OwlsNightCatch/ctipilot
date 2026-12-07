# Your mission (S1)

Which vulnerabilities entered *confirmed* in-the-wild exploitation in-window? Which new flaws carry the imminent-exploitation profile (pre-auth RCE on an exposed edge class plus a public PoC plus verified scanning, or mechanics that force the timeline)? A flaw the regular patch cycle handles is a one-line drop. For every scheduled multi-product release in the window (Patch Tuesday, Oracle, SAP, Adobe, Fortinet, Ivanti, Cisco bundles, a CERT's multi-product bundle), which CVEs are exploited, publicly disclosed, or pre-auth network-reachable at CVSS ≥ 9.0? Each returns as an item or with a one-line drop reason, read from the vendor's own structured table (risk matrix, CSAF, update guide). Did a vendor or CERT revise an advisory a recent entry cites (replaced hotfix, new exploitation status, incomplete fix)? The revision watch at the end of your slice answers it mechanically: every cited advisory that changed since an earlier fire read it, with the lines the publisher added. Each one that moves what a defender does is an `update-of` item. Watchlisted products (the definition's § Organization watchlist duties). Shape: exploitation ground truth first (KEV, EUVD), then advisories and exploit research. Every candidate CVE pivots to the vendor advisory for component, prerequisites, affected and fixed versions, exploitation status with the named cluster, and passages.

# Slice S1 — 33 records (window 26 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row). An item marked `[covered? <term> → <entry>]` names a story that in-window entry carries: open it only when its title promises a development the entry lacks (`coverage_lookup.py check` prints the entry), and when the term is a false match, triage it as new. A mark reading `<CVE> (older entry)` names an entry outside the coverage window that carries the CVE: news on it is most likely a development, an update record on that entry when it clears PD-11.

## advisories-ncsc-nl — NCSC-NL — Security Advisories [essential/active, essential, lookback 26 h, rss, rel A]
url https://advisories.ncsc.nl/rss/advisories
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-04

## anssi-fr — ANSSI / CERT-FR [essential/active, essential, lookback 26 h, api, rel A]
url https://www.cert.ssi.gouv.fr/ · feed https://www.cert.ssi.gouv.fr/feed/
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-04

## bsi-de — BSI Germany — CERT-Bund WID [essential/active, essential, lookback 26 h, rss, rel A]
url https://wid.cert-bund.de/content/public/securityAdvisory/rss · recipe `bsi-rss --hours 48 --feed`
probe: quiet, 0 unseen in-window item(s) — feed read, zero items

## cert-eu — CERT-EU [essential/active, essential, lookback 26 h, api, rel A]
url https://cert.europa.eu/publications/security-advisories · feed https://cert.europa.eu/publications/security-advisories-rss
probe: quiet, 0 unseen in-window item(s) — newest item 2026-11-18

## cert-pl — CERT Polska / NASK [essential/active, essential, lookback 26 h, rss, rel A]
url https://cert.pl/en/news/ · feed https://cert.pl/en/rss.xml
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-04

## cisa-advisories — CISA Cybersecurity Advisories [essential/active, essential, lookback 26 h, bridge, rel A]
url https://www.cisa.gov/news-events/cybersecurity-advisories · feed https://www.cisa.gov/cybersecurity-advisories/all.xml · recipe `cisa csaf-recent 10`
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-04

## cisa-kev — CISA Known Exploited Vulnerabilities Catalog [essential/active, essential, lookback 26 h, api, rel A]
url https://www.cisa.gov/known-exploited-vulnerabilities-catalog
notes ….08.18 and the four 2026-08-18 additions; the feed path works when every cisa.gov HTML path 403s. | 2026-09-30 (v4.18): KEV stays on `cisa-kev`, which reads in-container with no reader. CLAUDE.md now allows WebFetch on cisa.gov pages that have no structured recipe (news, alerts, directives), so the older 'Do NOT call WebFetch on cisa.gov' line applies to the KEV feed only. (2026-09-30T0634Z-audit)

## enisa-euvd — ENISA EU Vulnerability Database (EUVD) [essential/active, essential, lookback 26 h, api, rel A]
url https://euvd.enisa.europa.eu/ · recipe `enisa-euvd window --hours 48`
notes …ads the window itself with `fetch_source.py enisa-euvd window --hours <window>` (the search API paged, every record at 9.0+ published in the window plus the exploited listing's updates, compact rows) and closes slice.S1.md with it, CVEs already in cves_seen folded. The `recent` listings return eight rows each and are a spot check only. Drill a row through the vendor advisory its record references.

## ncsc-ch-security-hub — NCSC Switzerland — Cyber Security Hub (CSH) / GovCERT.ch [essential/active, essential, lookback 26 h, api, rel A]
url https://security-hub.ncsc.admin.ch/#/dashboard · recipe `ncsc-csh recent 1 --json`
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-04

## ncsc-uk — NCSC UK [essential/active, essential, lookback 26 h, bridge, rel A]
url https://www.ncsc.gov.uk/section/keep-up-to-date/reports-advisories · feed https://www.ncsc.gov.uk/api/1/services/v1/all-rss-feed.xml
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-03

## watchtowr — watchTowr Labs [essential/active, essential, lookback 26 h, rss, rel B]
url https://labs.watchtowr.com/ · feed https://labs.watchtowr.com/rss/
probe: quiet, 0 unseen in-window item(s) — newest item 2026-11-05
notes …hTowr now publishes vulnerability FAQs under https://watchtowr.com/intelligence/ (the PHP2Shell FAQ is there and `extract` reads it); the labs RSS feed does not carry them, so the feed under-collects.

## fortinet-psirt — Fortinet FortiGuard PSIRT advisories [essential/active, essential, lookback 26 h, rss, rel A]
url https://www.fortiguard.com/psirt · feed https://filestore.fortinet.com/fortiguard/rss/ir.xml
probe: quiet, 0 unseen in-window item(s) — newest item 2026-11-20

## msrc-update-guide — Microsoft Security Response Center, Security Update Guide [essential/active, essential, lookback 26 h, api, rel A]
url https://msrc.microsoft.com/update-guide · recipe `msrc recent 10`
probe: new, 1 unseen in-window item(s)
  - 2026-12-06 CVE-2026-145693 Microsoft Exchange Server Spoofing Vulnerability [exploited] (CVSS 9.3) <https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-145693>
notes …in the last seven days, newest revision first, each revision with its text and the 'informational change only' ones left out. So a revised CVE (a product added, the exploited flag set) reaches S1 too.

## paloalto-psirt — Palo Alto Networks Security Advisories [essential/active, essential, lookback 26 h, rss, rel A]
url https://security.paloaltonetworks.com/ · feed https://security.paloaltonetworks.com/rss.xml
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-01

## mysites-guru — mySites.guru (Joomla/WordPress fleet security) [standard/active, new, lookback 26 h, rss, rel B]
url https://mysites.guru/blog/ · feed https://mysites.guru/rss.xml
probe: new, 3 unseen in-window item(s)
  - 2026-12-06 JoomBoost Fixes SQL Injection in JoomCRM, JoomMap and Easy Services Booking <https://mysites.guru/blog/joomboost-joomcrm-joommap-security-releases/>
  - 2026-12-06 GPTranslate 2.36 Fixes an Unauthenticated Stored XSS in the Joomla Extension <https://mysites.guru/blog/gptranslate-2-36-security-release/>
  - 2026-12-06 How to Secure Your mySites.guru Login <https://mysites.guru/blog/how-to-secure-your-mysites-guru-login/>
notes …udits (2026-07-26, 08-02, 08-24) recovered a miss from this stream. `https://mysites.guru/rss.xml` returns HTTP 200 with dated items over direct transport (verified 2026-08-24). Do NOT re-pin to jina.

## wordfence — Wordfence Threat Intelligence [standard/active, new, lookback 26 h, rss, rel B]
url https://www.wordfence.com/blog/ · feed https://www.wordfence.com/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-06 PSA: Supply Chain Compromise in ExtendThemes Ecosystem via Poisoned Notification Feeds <https://www.wordfence.com/blog/2026/12/extendthemes-supply-chain-compromise/>
notes …article-body recipe. | 2026-10-18 (S3): the feed https://www.wordfence.com/feed/ works directly and surfaced the Rank Math PSA within hours; `extract` of the blog is served through the metered reader.

## atlassian-security-advisories — Atlassian Security Advisories & Bulletins (Data Center / Server products) [standard/active, new, lookback 26 h, bridge, rel A]
url https://confluence.atlassian.com/security/security-advisories-bulletins-1236937381.html · feed https://jira.atlassian.com/sr/jira.issueviews:searchrequest-rss/temp/SearchRequest.xml?jqlQuery=labels%3Dsecurity+order+by+created+desc&tempMax=50
probe: new, 1 unseen in-window item(s)
  - 2026-12-06 [JSWSERVER-27106] Path Traversal (Arbitrary Read/Write) in Jira Software Data Center <https://jira.atlassian.com/browse/JSWSERVER-27106>
notes …c Jira as RSS, the security-labelled issues newest first (one ticket per product and flaw, with its CVE and fixed versions, the tickets the monthly bulletin collects). Cite the bulletin or the ticket.

## safedep — SafeDep (open-source supply-chain research) [standard/active, new, lookback 26 h, rss, rel B]
url https://safedep.io/blog · feed https://safedep.io/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-06 A Fake MIT AI API Makes Coding Agents Install StealC <https://safedep.io/blog/fake-mit-ai-api-coding-agents-stealc>
notes … `extract` reads each post. Candidate: promote to active after 3 contributing runs. | 2026-10-30 (2026-10-30T0255Z-intel): promoted to active, cited by published entries from at least 3 distinct runs.

## oss-security — oss-security mailing list (openwall.com) [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.openwall.com/lists/oss-security/ · feed https://seclists.org/rss/oss-sec.rss
probe: new, 2 unseen in-window item(s)
  - 2026-12-06 CVE-2026-145738: composer-patches vulnerable tmpdir handling <https://seclists.org/oss-sec/2026/q4/1021>
  - 2026-12-06 Text-Minify-XS versions before 0.7.10 for Perl (2 CVEs) <https://seclists.org/oss-sec/2026/q4/1020>
notes … index https://www.openwall.com/lists/oss-security/<YYYY>/<MM>/ reads cleanly with extract and lists every post of the month (from the demoted duplicate openwall-oss-security, 2026-12-02T2049Z-intel).

## cis-msisac-advisories — Center for Internet Security (MS-ISAC) Cybersecurity Advisories [standard/candidate, new, lookback 26 h, rss, rel B]
url https://www.cisecurity.org/advisory · feed https://www.cisecurity.org/feed/advisories
probe: new, 1 unseen in-window item(s)
  - 2026-12-06 A Vulnerability in Microsoft Azure API Management Could Allow for Privilege Escalation <https://www.cisecurity.org/advisory/a-vulnerability-in-microsoft-azure-api-management-could-allow-for-privilege-escalation_2026-144>
notes …l) and gives a dated cross-vendor release calendar that doubles as a scheduled-release check for S1. An aggregator of vendor advisories, so reliability B and each item traces to the vendor's own page.

## broadcom-vmware-security-advisories — Broadcom security advisories (VMware VMSA, Tanzu, Symantec, CA enterprise software) [standard/active, new, lookback 26 h, api, rel A]
url https://support.broadcom.com/web/ecx/security-advisory?segment=VC · recipe `broadcom 20 --feed`
probe: new, 1 unseen in-window item(s)
  - 2026-12-07 Tanzu Advisory for GHSA-cfvg-5q96-8mhm (RabbitMQ management plugin OAuth2 token proxy) (Critical, 0 CVEs, revised 2026-12-07, first published 2026-11-27) <https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39853>
notes … `extract`. Symantec's and some IMS ones redirect to a Broadcom sign-in (2026-12-03: 39897, 39845, 39632): the listing line is the lead, the CVE's EUVD record or the product's KB article the citation.

## ubuntu-usn — Ubuntu Security Notices (Canonical) [standard/active, new, lookback 26 h, rss, rel A]
url https://ubuntu.com/security/notices · feed https://ubuntu.com/security/notices/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-07 USN-9528-1: Redis vulnerabilities <https://ubuntu.com/security/notices/USN-9528-1>
notes …y/CVE-<id> lists fixed builds per release and reads with `extract`. | 2026-11-24 intel fire (v4.25): promoted candidate to active: cited by 3 or more distinct runs (state digest sources.promotion_due)

## debian-security-tracker — Debian Security Tracker [standard/active, new, lookback 26 h, bridge, rel A]
url https://security-tracker.debian.org/tracker/ · feed https://www.debian.org/security/dsa · recipe `extract https://security-tracker.debian.org/tracker/CVE-2026-99362`
probe: new, 3 unseen in-window item(s)
  - 2026-12-06 DSA-6687-1 corosync-qdevice - security update <https://lists.debian.org/debian-security-announce/2026/msg00609.html>
  - 2026-12-06 DSA-6686-1 prosody - security update <https://lists.debian.org/debian-security-announce/2026/msg00608.html>
  - 2026-12-06 DSA-6685-1 libde265 - security update <https://lists.debian.org/debian-security-announce/2026/msg00607.html>
notes … per-CVE pages before the record existed. | 2026-12-03 (platform review): the DSA RDF feed lists every Debian security advisory dated, linking the debian-security-announce message. The probe reads it.

## horizon3-ai — Horizon3.ai (Attack Research / NodeZero) [standard/active, rotation, lookback 50 h, webfetch, rel B]
url https://horizon3.ai/attack-research/ · feed https://horizon3.ai/feed/
probe: failed — feed unreadable via both transports: direct=(upstream HTTP 403); jina=(reader proxy relayed an upstream block/challenge)
  the host refuses or stalls this container: read the listing with `fetch_source.py extract <url>` once, and where that fails too, with `WebFetch` (the reader outside the container, outbound-links template)
notes …s detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled. | 2026-12-06 (2026-12-06T1406Z-audit) the host now answers HTTP 403 to the container on the feed and the listing, and the reader relays the same block; read the listing https://horizon3.ai/attack-research/ with WebFetch and the outbound-links template, and try extract on each post URL first.

## ibm-support-security-bulletins — IBM Support security bulletins [standard/active, rotation, lookback 50 h, bridge, rel A]
url https://www.ibm.com/support/pages/security-bulletin-ibm-mq-vulnerable-unauthenticated-remote-code-execution-cve-2026-10747 · recipe `extract https://www.ibm.com/support/pages/security-bulletin-ibm-mq-vulnerable-unauthenticated-remote-code-execution-cve-2026-10747`
notes …26-11-08T1309Z-audit): The record pins one bulletin and has no listing transport, so IBM's two API Connect bulletins of 2026-11-05 reached no fire. Working route: the ENISA EUVD score search (`url --direct 'https://euvdservices.enisa.europa.eu/api/search?fromScore=9&toScore=10&fromDate=<from>&toDate=<to>&size=100&page=<n>'`) for IBM rows, then `extract https://www.ibm.com/support/pages/node/<id>`.

## balbooa-blog — Balbooa (Gridbox vendor blog) [standard/candidate, rotation, lookback 26 h, bridge, rel A]
url https://www.balbooa.com/blog · recipe `extract https://www.balbooa.com/blog`
notes …ith `extract`, so the record URL moved there. The health probe's default read of the page is a JS shell, so `health_cmd` pins `extract`. With `extract` the page reads (dated 2026-11-04, five security-titled posts) but carries only one distinct security term because most of the newsroom is product news, so `content_scope: general-news` is set (the documented fix for a legitimately mixed publisher).

## ccb-belgium — Centre for Cybersecurity Belgium (CCB) [standard/active, rotation, lookback 26 h, bridge, rel A]
url https://ccb.belgium.be/advisories
notes …ct. | 2026-10-25 (S1): `extract https://ccb.belgium.be/advisories` returns only date lines without titles or hrefs; the raw `url` fetch exposes /advisories/<slug> hrefs and each warning page then reads with `extract`. | 2026-12-06 extract and url --direct 403 (Akamai), WebFetch 403; `fetch_source.py url <advisories URL>` without --direct (reader fallback) lists /advisories/<slug> hrefs with dates.

## cisa-directives — CISA Directives [standard/active, rotation, lookback 26 h, webfetch, rel A]
url https://www.cisa.gov/news-events/directives · recipe `sitemap https://www.cisa.gov/default/sitemap.xml --prefix https://www.cisa.gov/news-events/directives/`
probe: stale-feed — 2026-09-14
notes …s it relevant (12:31Z sweep); it reports webfetch-only only while the pool is empty. (2026-09-30T0634Z-audit) | 2026-11-17 intel run: the WebFetch listing carries no dates; each directive page must be drilled for its date. | 2026-12-02 (platform review, v4.40): health_cmd is a sitemap scoped to the publication path, so plan_sweep probes this feedless source and source_health reads the same listing

## exodus-intelligence — Exodus Intelligence (blog.exodusintel.com) [standard/active, rotation, lookback 26 h, rss, rel B]
url https://blog.exodusintel.com · feed https://blog.exodusintel.com/feed/
probe: stale-feed — 2026-07-27
notes …-29: recipe confirmed (feed https://blog.exodusintel.com/feed/ 20 returns 10 dated items; homepage, WP REST and sitemap agree). Publisher is quiet since 2026-07-27 (weekly Monday posts Jun 1-Jul 27 2026, before that 2025-10-20, 2025-08-04, 2024-12-02): bursty cadence, so max_staleness_days 260 (longest observed gap 245 d). Add rss_url so the probe and agents read the feed. (2026-09-29T2134Z-audit)

## github-advisory — GitHub Advisory Database [standard/active, rotation, lookback 26 h, bridge, rel B]
url https://github.com/advisories
notes …ies?severity=critical&per_page=30&sort=published&direction=desc'` works unauthenticated and was the only weekend-capable sweep. | 2026-11-25 intel fire (v4.25): recipe: `python3 tools/fetch_source.py url --direct "https://api.github.com/repos/<org>/<repo>/security-advisories?per_page=100&state=published"` returns GHSA records with no key and no reader credit (per_page=30 truncates a batch of 18+).

## msrc-blog — Microsoft Security Response Center (MSRC) [standard/active, rotation, lookback 26 h, bridge, rel A]
url https://www.microsoft.com/en-us/msrc/blog
notes …d 0 bytes in a probe when the jina key pool answered HTTP 402; retry after the pool is refilled or read posts with `extract`. | 2026-12-03 (platform review, v4.64): fetch_method webfetch -> bridge: the health check reads it inside the container (extract+direct), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## openjdk-vulnerability-advisories — OpenJDK Vulnerability Advisories [standard/candidate, rotation, lookback 26 h, bridge, rel A]
url https://openjdk.org/groups/vulnerability/advisories/
notes …-25 (2026-10-25T0256Z-intel): S1 candidate: first-party advisory of record for OpenJDK, quarterly on the third Tuesday plus off-cycle pages; the 2026-10-24 advisory for CVE-2026-114820 carried the exact affected builds before any news outlet covered the second Oracle alert. Pages read cleanly with `extract`; the index lists no hrefs in extracted form, so drill by date slug (advisories/YYYY-MM-DD).

## redhat-product-security-cve — Red Hat Product Security (CVE pages and RHSA errata) [standard/active, rotation, lookback 26 h, bridge, rel A]
url https://access.redhat.com/security/cve/cve-2026-123710
notes …ccess.redhat.com/hydra/rest/securitydata/cve/<CVE>.json and security.access.redhat.com/data/csaf/v2/vex/<year>/<cve>.json; `extract` drops CVE and fix lists on errata pages, use `url --direct` there. | Added 2026-11-14 as a candidate (promote to active after 3 contributing runs). | 2026-11-15: promoted to active, cited by published entries from 3 or more distinct runs (state digest promotion_due).

## enisa-euvd window (read by the planner: do not fetch the listings again)
Triage these lines like probe items: drill a record only when its product and mechanics can clear PD-11(b) (exploited, or pre-auth RCE on an exposed edge class with a public PoC and verified scanning, or mechanics that force the timeline, on a product the constituency runs), through the vendor advisory its record references. A CVE already in cves_seen is covered ground: `coverage_lookup.py check` before treating it as new.
critical (9.0+) published 2026-12-06T00:56 to 2026-12-07T03:56 UTC: 13 record(s), 12 with no CVE in cves_seen
  - Edimax: 5 records, max 10.0, Edimax BR-6288ACL · CVE-2026-145767, CVE-2026-145768, CVE-2026-145769, CVE-2026-145770, CVE-2026-145771 · ref https://vuldb.com/vuln/450823 (a vendor batch: read the vendor's own bulletin, not each record)
  - EUVD-2026-146515 CVE-2026-103639 9.3 · Genians Genian ZTNA V6.0 Genian ZTNA 6.0.47 Release(Revision 150095) <Genian ZTNA 6.0.47 Release(Revision 151667); Genians Genian ZTNA V6.0 Genian ZTNA 6.0.49 Release(Revision 151188) <Genian ZTNA 6.0.49 Release(Revision 151664); Genians Genian ZTNA V6.0 Genian ZTNA 6.0.35 LTS Release(Revision 136993) <Genian ZTNA 6.0.35 LTS Release(Revision 151668) · published 2026-12-07T02:07 · ref https://github.com/genians/security-research/security/advisories/GHSA-28jg-9x3h-w28j · Improper input validation vulnerability in Genians Genian ZTNA V6.0 allows Authentication Bypass and Privilege Escalatio
  - EUVD-2026-145956 CVE-2026-145826 9.1 · SERPRO Assinador Serpro <4.6.0 · published 2026-12-06T18:29 · ref https://artefatos-assinador.serpro.gov.br/downloads/4.6.0/RELEASE_NOTES_4.6.0.md · Assinador Serpro before 4.6.0 contains an improper certificate validation vulnerability that allows network-positioned a
  - EUVD-2026-145953 CVE-2026-145829 9.1 · edgelesssys contrast ≤1.28.1 · published 2026-12-06T18:29 · ref https://github.com/edgelesssys/contrast/blob/2e8d73ca82532ff2f9bf5ce812cb51d89a4a2501/internal/atls/reportdata/reportdata.go#L8-L10 · Edgeless Systems Contrast through 1.28.1 contains an attestation binding weakness in attested TLS that binds evidence to
  - EUVD-2026-145968 CVE-2026-145814 9.2 · metersphere 3.6.4-lts ≤3.6.10-lts · published 2026-12-06T18:29 · ref https://github.com/metersphere/metersphere/blob/v3.6.10-lts/backend/services/system-setting/src/main/java/io/metersphere/system/security/ApiKeyHandler.java#L47-L56 · MeterSphere 3.6.4-lts through 3.6.10-lts contains an authentication bypass vulnerability in ApiKeyHandler.getUser that a
  - EUVD-2026-145946 CVE-2026-145649 9.1 · n/a JeecgBoot <3.9.6 · published 2026-12-06T15:04 · ref https://github.com/jeecgboot/JeecgBoot/commit/22666de2ce01512c212ec26e68a4df0222b3dc76 · JeecgBoot before 3.9.6 fails to limit verification attempts for the 6-digit SMS code in the anonymous password-reset flo
  - EUVD-2026-145957 CVE-2026-145825 9.3 · superstreamlabs memphis ≤1.4.4 · published 2026-12-06T18:29 · ref https://github.com/superstreamlabs/memphis/blob/v1.4.4/conf/config.go#L81-L83 · Memphis through 1.4.4 contains a hardcoded default root password vulnerability that allows unauthenticated attackers to 
  - EUVD-2026-145972 CVE-2026-145810 9.3 · slackhq Nebula ≤3.8.0 · published 2026-12-06T18:29 · ref https://github.com/vesoft-inc/nebula/blob/v3.8.0/src/meta/processors/user/AuthenticationProcessor.cpp#L15-L44 · NebulaGraph through 3.8.0 contains a missing authentication vulnerability in the metad Thrift MetaService that allows un
exploited listing, updated in the window: 0 record(s)
already in cves_seen (1): CVE-2026-145755 (2026-12-06)

# Revised advisories behind covered entries — 1 changed of 200 watched (56 seeded, 2 unreadable, 140 unchanged)

Each page below is cited by the named entry and changed since the fire named read it. The fresh read is in this run's cache: `fetch_source.py --run <run-id> --grep '<term>' cached <URL>` prints its matching passages without a download (for a page shown `read as` a twin, pass the twin URL). Triage each on its added lines first: return an `update-of:<entry-id>` item only when the change moves what a defender does (exploitation status or attribution, a fixed version or its date added or replaced, a product or version moved into or out of the affected list, severity, a workaround withdrawn), after checking the entry does not already carry it, and name the revision as the page prints it. A line marked `!` is the publisher's own revision note about affected products or fixes: it is never churn until you have checked every product and version it names against the entry's wording. Navigation, styling and re-dated boilerplate are dropped. Removed lines are counted, never stored (a snapshot keeps line hashes only, so no file holds the old text): compare the added lines with the entry's own wording, and `--grep` the cached page for the rest (`fetch_source.py --run <run-id> --grep '<regex>' cached <URL>`). Record the outcome in one source_ledger row `{ id: revision-watch, attempted: true, in_horizon_items: <changed>, returned: <items>, note: "<host>: <one-word reason>; …" }`.

## https://security-tracker.debian.org/tracker/CVE-2026-99362
entries 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root · +1/−1 lines since 2026-12-06T0355Z-intel (2026-12-06)
  + | | sid | 7.3.8-1 | fixed |

Unreadable this fire (the snapshot keeps the last good read; open one by hand only when its entry's exploitation or fix status rests on it): https://security-advisory.acronis.com/advisories/SEC-12645 (script shell); https://watchtowr.com/intelligence/php-cve-2026-115560-faq/ (fetch_source: upstream HTTP 404 for https://watchtowr.com/intelligence/php-cve-2026-115560-faq/: the page does not exist at this address (the reader was not tri)

Re-rendered (almost no line matches the last read: a new layout or reader, re-seeded, not compared; open one by hand only when its entry's fix or exploitation status rests on it): https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/dsa-2025-08-01/ (2026-08-28/claroty-danfoss-ak-sm-800a-code-of-the-day-rce)

# Your mission (S1)

Which vulnerabilities entered *confirmed* in-the-wild exploitation in-window? Which new flaws carry the imminent-exploitation profile (pre-auth RCE on an exposed edge class plus a public PoC plus verified scanning, or mechanics that force the timeline)? A flaw the regular patch cycle handles is a one-line drop. For every scheduled multi-product release in the window (Patch Tuesday, Oracle, SAP, Adobe, Fortinet, Ivanti, Cisco bundles, a CERT's multi-product bundle), which CVEs are exploited, publicly disclosed, or pre-auth network-reachable at CVSS ≥ 9.0? Each returns as an item or with a one-line drop reason, read from the vendor's own structured table (risk matrix, CSAF, update guide: for Microsoft one `msrc triage <YYYY-Mon>` prints every row at this bar, v4.115, and for Oracle one `oracle triage <YYYY-Mon>`, v4.117). Did a vendor or CERT revise an advisory a recent entry cites, or one behind an entry that still marks a CVE no-patch (replaced hotfix, new exploitation status, incomplete fix)? The revision watch at the end of your slice answers it mechanically: every cited advisory that changed since an earlier fire read it, with the lines the publisher added. Each one that moves what a defender does is an `update-of` item. Watchlisted products (the definition's § Organization watchlist duties). Shape: exploitation ground truth first (KEV, EUVD), then advisories and exploit research. Every candidate CVE pivots to the vendor advisory for component, prerequisites, affected and fixed versions, exploitation status with the named cluster, and passages.

# Slice S1 — 21 records (window 26 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row). An item marked `[covered? <term> → <entry>]` names a story that in-window entry carries (its parenthesis: whether the entry cites this publisher, and whether the item is dated after the entry's last update, v4.122): open it only when its title promises a development the entry lacks, which an uncited publisher or a later date makes likely (`coverage_lookup.py check` prints the entry), and when the term is a false match, triage it as new. A mark reading `<CVE> (older entry)` names an entry outside the coverage window that carries the CVE: news on it is most likely a development, an update record on that entry when it clears PD-11.

## advisories-ncsc-nl — NCSC-NL — Security Advisories [essential/active, essential, lookback 26 h, rss, rel A]
url https://advisories.ncsc.nl/rss/advisories
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-11

## anssi-fr — ANSSI / CERT-FR [essential/active, essential, lookback 26 h, api, rel A]
url https://www.cert.ssi.gouv.fr/ · feed https://www.cert.ssi.gouv.fr/feed/
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-11

## bsi-de — BSI Germany — CERT-Bund WID [essential/active, essential, lookback 26 h, rss, rel A]
url https://wid.cert-bund.de/content/public/securityAdvisory/rss · recipe `bsi-rss --hours 48 --feed`, probed as `bsi-rss --hours 48 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: quiet, 0 unseen in-window item(s) — feed read, zero items

## cert-eu — CERT-EU [essential/active, essential, lookback 26 h, api, rel A]
url https://cert.europa.eu/publications/security-advisories · feed https://cert.europa.eu/publications/security-advisories-rss
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-10

## cert-pl — CERT Polska / NASK [essential/active, essential, lookback 26 h, rss, rel A]
url https://cert.pl/en/news/ · feed https://cert.pl/en/rss.xml
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-11

## cisa-advisories — CISA Cybersecurity Advisories [essential/active, essential, lookback 26 h, bridge, rel A]
url https://www.cisa.gov/news-events/cybersecurity-advisories · feed https://www.cisa.gov/cybersecurity-advisories/all.xml · recipe `cisa csaf-recent 10`
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-11

## cisa-kev — CISA Known Exploited Vulnerabilities Catalog [essential/active, essential, lookback 26 h, api, rel A]
url https://www.cisa.gov/known-exploited-vulnerabilities-catalog
notes ….08.18 and the four 2026-08-18 additions; the feed path works when every cisa.gov HTML path 403s. | 2026-09-30 (v4.18): KEV stays on `cisa-kev`, which reads in-container with no reader. CLAUDE.md now allows WebFetch on cisa.gov pages that have no structured recipe (news, alerts, directives), so the older 'Do NOT call WebFetch on cisa.gov' line applies to the KEV feed only. (2026-09-30T0634Z-audit)

## enisa-euvd — ENISA EU Vulnerability Database (EUVD) [essential/active, essential, lookback 26 h, api, rel A]
url https://euvd.enisa.europa.eu/ · recipe `enisa-euvd window --hours 48`
notes …ads the window itself with `fetch_source.py enisa-euvd window --hours <window>` (the search API paged, every record at 9.0+ published in the window plus the exploited listing's updates, compact rows) and closes slice.S1.md with it, CVEs already in cves_seen folded. The `recent` listings return eight rows each and are a spot check only. Drill a row through the vendor advisory its record references.

## ncsc-ch-security-hub — NCSC Switzerland — Cyber Security Hub (CSH) / GovCERT.ch [essential/active, essential, lookback 26 h, api, rel A]
url https://security-hub.ncsc.admin.ch/#/dashboard · recipe `ncsc-csh recent 1 --json`, probed as `ncsc-csh recent 60 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-11

## ncsc-uk — NCSC UK [essential/active, essential, lookback 26 h, bridge, rel A]
url https://www.ncsc.gov.uk/section/keep-up-to-date/reports-advisories · feed https://www.ncsc.gov.uk/api/1/services/v1/all-rss-feed.xml
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-09

## watchtowr — watchTowr Labs [essential/active, essential, lookback 26 h, rss, rel B]
url https://labs.watchtowr.com/ · feed https://labs.watchtowr.com/rss/
probe: quiet, 0 unseen in-window item(s) — newest item 2026-11-05
notes …`extract` reads it); the labs RSS feed does not carry them, so the feed under-collects. | 2026-12-13 2026-12-13 audit: RSS reads; newest post 2026-11-05, so the publisher was quiet through the window.

## fortinet-psirt — Fortinet FortiGuard PSIRT advisories [essential/active, essential, lookback 26 h, rss, rel A]
url https://fortiguard.fortinet.com/psirt · feed https://filestore.fortinet.com/fortiguard/rss/ir.xml
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-10

## msrc-update-guide — Microsoft Security Response Center, Security Update Guide [essential/active, essential, lookback 26 h, api, rel A]
url https://msrc.microsoft.com/update-guide · recipe `msrc recent 10`, probed as `msrc recent 60 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-11

## paloalto-psirt — Palo Alto Networks Security Advisories [essential/active, essential, lookback 26 h, rss, rel A]
url https://security.paloaltonetworks.com/ · feed https://security.paloaltonetworks.com/rss.xml
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-11

## mysites-guru — mySites.guru (Joomla/WordPress fleet security) [standard/active, new, lookback 26 h, rss, rel B]
url https://mysites.guru/blog/ · feed https://mysites.guru/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-13 JoomCRM 6.5.0: Guests Could Reach the CSV and Zip Import <https://mysites.guru/blog/joomcrm-6-5-0-security-release/>
notes …udits (2026-07-26, 08-02, 08-24) recovered a miss from this stream. `https://mysites.guru/rss.xml` returns HTTP 200 with dated items over direct transport (verified 2026-08-24). Do NOT re-pin to jina.

## atlassian-security-advisories — Atlassian Security Advisories & Bulletins (Data Center / Server products) [standard/active, new, lookback 26 h, bridge, rel A]
url https://confluence.atlassian.com/security/security-advisories-bulletins-1236937381.html · feed https://jira.atlassian.com/sr/jira.issueviews:searchrequest-rss/temp/SearchRequest.xml?jqlQuery=labels%3Dsecurity+order+by+created+desc&tempMax=50
probe: new, 18 unseen in-window item(s)
  - 2026-12-13 [BSERV-20800] Injection tar (node-tar) Dependency in Bitbucket Data Center <https://jira.atlassian.com/browse/BSERV-20800>
  - 2026-12-13 [BSERV-20799] DoS (Denial of Service) tar (node-tar) Dependency in Bitbucket Data Center <https://jira.atlassian.com/browse/BSERV-20799>
  - 2026-12-13 [BSERV-20798] File Inclusion tar (node-tar) Dependency in Bitbucket Data Center <https://jira.atlassian.com/browse/BSERV-20798>
  - 2026-12-13 [BSERV-20797] Injection tar (node-tar) Dependency in Bitbucket Data Center <https://jira.atlassian.com/browse/BSERV-20797>
  - 2026-12-13 [BSERV-20795] DoS (Denial of Service) tar (node-tar) Dependency in Bitbucket Data Center <https://jira.atlassian.com/browse/BSERV-20795>
  - 2026-12-13 [BSERV-20794] File Inclusion tar (node-tar) Dependency in Bitbucket Data Center <https://jira.atlassian.com/browse/BSERV-20794>
  - 2026-12-13 [BSERV-20793] File Inclusion tar (node-tar) Dependency in Bitbucket Data Center <https://jira.atlassian.com/browse/BSERV-20793>
  - 2026-12-13 [BSERV-20792] DoS (Denial of Service) tar (node-tar) Dependency in Bitbucket Data Center <https://jira.atlassian.com/browse/BSERV-20792>
  - 2026-12-13 [BSERV-20790] RCE (Remote Code Execution) tar (node-tar) Dependency in Bitbucket Data Center <https://jira.atlassian.com/browse/BSERV-20790>
  - 2026-12-13 [BSERV-20789] DoS (Denial of Service) tar (node-tar) Dependency in Bitbucket Data Center <https://jira.atlassian.com/browse/BSERV-20789>
  - 2026-12-13 [BSERV-20787] Injection tar (node-tar) Dependency in Bitbucket Data Center <https://jira.atlassian.com/browse/BSERV-20787>
  - 2026-12-13 [BSERV-20786] File Inclusion tar (node-tar) Dependency in Bitbucket Data Center <https://jira.atlassian.com/browse/BSERV-20786>
  - … 6 more: `python3 tools/plan_sweep.py <run-id> --items atlassian-security-advisories`
notes …c Jira as RSS, the security-labelled issues newest first (one ticket per product and flaw, with its CVE and fixed versions, the tickets the monthly bulletin collects). Cite the bulletin or the ticket.

## oss-security — oss-security mailing list (openwall.com) [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.openwall.com/lists/oss-security/ · feed https://seclists.org/rss/oss-sec.rss
probe: new, 6 unseen in-window item(s)
  - 2026-12-14 Re: MediaTek mt_wifi AP driver: WPA2/WPA3 authentication bypass, SAE key recovery, pre-auth DoS, and more <https://seclists.org/oss-sec/2026/q4/1140>
  - 2026-12-13 Mail-DKIM2 for Perl (4 CVEs) <https://seclists.org/oss-sec/2026/q4/1139>
  - 2026-12-13 ClearPress versions before 2026.12.13 for Perl (7 CVEs) <https://seclists.org/oss-sec/2026/q4/1138>
  - 2026-12-13 TimeDate versions before 2.37 for Perl (2 CVEs) <https://seclists.org/oss-sec/2026/q4/1137>
  - 2026-12-13 CVE-2026-151084: Image::ExifTool versions from 13.20 before 13.68 for Perl evaluate Perl code from a JSON object in image metadata when copying tags <https://seclists.org/oss-sec/2026/q4/1136>
  - 2026-12-13 Re: Dropbear 2026.95 release with fix to CVE-2026-146431 and more <https://seclists.org/oss-sec/2026/q4/1135>
notes … index https://www.openwall.com/lists/oss-security/<YYYY>/<MM>/ reads cleanly with extract and lists every post of the month (from the demoted duplicate openwall-oss-security, 2026-12-02T2049Z-intel).

## debian-security-tracker — Debian Security Tracker [standard/active, new, lookback 26 h, bridge, rel A]
url https://security-tracker.debian.org/tracker/ · feed https://www.debian.org/security/dsa · recipe `extract https://security-tracker.debian.org/tracker/CVE-2026-99362`
probe: new, 4 unseen in-window item(s)
  - 2026-12-13 DSA-6711-1 jcodings - security update <https://lists.debian.org/debian-security-announce/2026/msg00634.html>
  - 2026-12-13 DSA-6710-1 openvpn - security update <https://lists.debian.org/debian-security-announce/2026/msg00633.html>
  - 2026-12-13 DSA-6709-1 gst-plugins-good1.0 - security update <https://lists.debian.org/debian-security-announce/2026/msg00632.html>
  - 2026-12-13 DSA-6708-1 gst-plugins-base1.0 - security update <https://lists.debian.org/debian-security-announce/2026/msg00631.html>
notes … per-CVE pages before the record existed. | 2026-12-03 (platform review): the DSA RDF feed lists every Debian security advisory dated, linking the debian-security-announce message. The probe reads it.

## ccb-belgium — Centre for Cybersecurity Belgium (CCB) [standard/active, rotation, lookback 26 h, bridge, rel A]
url https://ccb.belgium.be/advisories
notes …ct. | 2026-10-25 (S1): `extract https://ccb.belgium.be/advisories` returns only date lines without titles or hrefs; the raw `url` fetch exposes /advisories/<slug> hrefs and each warning page then reads with `extract`. | 2026-12-06 extract and url --direct 403 (Akamai), WebFetch 403; `fetch_source.py url <advisories URL>` without --direct (reader fallback) lists /advisories/<slug> hrefs with dates.

## horizon3-ai — Horizon3.ai (Attack Research / NodeZero) [standard/active, rotation, lookback 26 h, webfetch, rel B]
url https://horizon3.ai/attack-research/ · feed https://horizon3.ai/feed/
probe: failed — feed unreadable: direct=(upstream HTTP 403), the reader was not tried (--no-jina)
  the host refuses or stalls this container: read the listing with `WebFetch` (the record's fetch method, outbound-links template), and each post with `extract` first
notes …re-saves (ten posts read 2026-12-03 that Google dates from late October on), so a post's date comes from its page. WebFetch of the listing stays the read. | 2026-12-13 2026-12-13 audit: WebFetch read the attack-research listing: posts of 2026-12-09 and 2026-12-11 (NemesIIS, Cacti H3-2026-0093, Jira CVE-2026-21606, vCenter, Oracle EBS, Drupal), current and on topic; every CVE among them is covered.

## msrc-blog — Microsoft Security Response Center (MSRC) [standard/active, rotation, lookback 26 h, bridge, rel A]
url https://www.microsoft.com/en-us/msrc/blog
notes …d 0 bytes in a probe when the jina key pool answered HTTP 402; retry after the pool is refilled or read posts with `extract`. | 2026-12-03 (platform review, v4.64): fetch_method webfetch -> bridge: the health check reads it inside the container (extract+direct), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## enisa-euvd window (read by the planner: do not fetch the listings again)
Triage these lines like probe items: drill a record only when its product and mechanics can clear PD-11(b) (exploited, or pre-auth RCE on an exposed edge class with a public PoC and verified scanning, or mechanics that force the timeline, on a product the constituency runs), through the vendor advisory its record references. A CVE already in cves_seen is covered ground: `coverage_lookup.py check` before treating it as new.
critical (9.0+) published 2026-12-13T00:55 to 2026-12-14T03:55 UTC: 8 record(s), 8 with no CVE in cves_seen
  - EUVD-2026-154859 CVE-2026-150724 9.4 · D-Link E15 1.20 · published 2026-12-13T16:00 · ref https://vuldb.com/vuln/457076 · A vulnerability was determined in D-Link E15 1.20. This vulnerability affects the function nf_handle_time of the file /b
  - EUVD-2026-154845 CVE-2026-151073 9.3 · D-Link DIR-820LW ≤1.01ALB12 · published 2026-12-13T15:12 · ref https://github.com/V0idTr4ce/iot-security-advisories/blob/bcaa37f7e033a77b761d6f8e58eeb1e376473cf0/github_public_refs/d-link/dir-820lw/2026.12.13-d-link-dir-820lw-mydlink-dispatcher-api-page-command-injection.md · D-Link DIR-820LW rev A1 firmware through 1.01ALB12 contains an os command injection vulnerability in the ncc2 mydlink di
  - EUVD-2026-155014 CVE-2026-151181 9.1 · Yurunsoft YurunHttp <5.2.0 · published 2026-12-14T02:22 · ref https://github.com/Yurunsoft/YurunHttp/commit/6eecc3b52401bd40ad19de78fd05ca3497fb8d65 · YurunHttp before 5.2.0 contains an improper certificate validation vulnerability because HttpRequest::$isVerifyCA defaul
  - EUVD-2026-155011 CVE-2026-151184 9.1 · Yurunsoft YurunHttp <5.1.1 · published 2026-12-14T02:22 · ref https://github.com/Yurunsoft/YurunHttp/commit/43cde7bd9ef345330e90eec95a83005b17c9c1f4 · YurunHttp before 5.1.1 contains an improper certificate validation vulnerability in the Swoole handler that skips TLS ve
  - EUVD-2026-154999 CVE-2026-151154 9.3 · FusionPBX ≤5.6.5 · published 2026-12-14T02:02 · ref https://github.com/fusionpbx/fusionpbx/commit/c6aa5c89e6e6fb394051b61fce4ee69adcd658b1 · FusionPBX through 5.6.5 contains an OS command injection vulnerability in the inbound fax hangup hook hangup_rx.lua that
  - EUVD-2026-154998 CVE-2026-151155 9.2 · NASA SBN-Client ≤v1.0_cfe_6.7 · published 2026-12-14T02:02 · ref https://github.com/nasa/SBN-Client/issues/11 · NASA SBN-Client through v1.0_cfe_6.7 contains a stack-based buffer overflow vulnerability in recv_msg() and ingest_app_m
  - EUVD-2026-154877 CVE-2026-150737 9.4 · Tenda AC8 02.03.01.90_multi · published 2026-12-13T17:30 · ref https://vuldb.com/vuln/457091 · A flaw has been found in Tenda AC8 02.03.01.90_multi. The impacted element is an unknown function of the file /goform/se
  - EUVD-2026-154850 CVE-2026-151064 9.1 · q2a question2answer ≤1.8.8 · published 2026-12-13T15:12 · ref https://github.com/q2a/question2answer/issues/1019 · Question2Answer through 1.8.8 contains a weak password recovery vulnerability that allows unauthenticated attackers to t
exploited listing, updated in the window: 0 record(s)

# Revised advisories behind covered entries — 4 changed of 262 watched (19 seeded, 1 unreadable, 1 gone, 229 unchanged)

Dated after its entry last moved (the page says it changed on a day after every citing entry's last update, and no fire compared that revision: its first snapshot came later). Read the page's update log or revision notes with `--grep` on the cached copy and triage the change like a revised advisory below:
- https://github.com/advisories/GHSA-4r4w-2wgp-w7cj (2026-07-10/open-webui-recurring-broken-access-control-cve-cluster): the page says 2026-07-20, the entry last moved 2026-07-10
- https://onapsis.com/blog/cve-2025-42884-sap-netweaver-jndi-injection-rce/ (2026-11-21/sap-netweaver-enterprise-portal-cve-2025-42884-kev): the page says 2026-12-04, the entry last moved 2026-12-02
- https://watchtowr.com/intelligence/jetbrains-teamcity-authentication-bypass-cve-2026-136858/ (2026-12-02/jetbrains-teamcity-on-premises-cve-2026-136858): the page says 2026-12-11, the entry last moved 2026-12-04
- https://www.rapid7.com/blog/post/ve-calendar-forgery-and-stored-xss-in-zimbra-part-2 (2026-12-02/zimbra-collaboration-suite-rapid7-pocs-for-nine-flaws): the page says 2026-12-10, the entry last moved 2026-12-05

Each page below is cited by the named entry and changed since the fire named read it. The fresh read is in this run's cache: `fetch_source.py --run <run-id> --grep '<term>' cached <URL>` prints its matching passages without a download (for a page shown `read as` a twin, pass the twin URL). Triage each on its added lines first: return an `update-of:<entry-id>` item only when the change moves what a defender does (exploitation status or attribution, a fixed version or its date added or replaced, a product or version moved into or out of the affected list, severity, a workaround withdrawn), after checking the entry does not already carry it, and name the revision as the page prints it. A line marked `!` is the publisher's own revision note about affected products or fixes: it is never churn until you have checked every product and version it names against the entry's wording. Navigation, styling and re-dated boilerplate are dropped. Removed lines are counted, never stored (a snapshot keeps line hashes only, so no file holds the old text): compare the added lines with the entry's own wording, and `--grep` the cached page for the rest (`fetch_source.py --run <run-id> --grep '<regex>' cached <URL>`). Record the outcome in one source_ledger row `{ id: revision-watch, attempted: true, in_horizon_items: <changed>, returned: <items>, note: "<host>: <one-word reason>; …" }`.

## https://hol.org/blog/cve-2026-126124-ivanti-itsm-rce
entries 2026-12-13/cve-2026-126124-ivanti-it-service-management-unauthenticated · +2/−3 lines since 2026-12-13T1406Z-audit (2026-12-13)
  + date_modified: "2026-12-14" # JSON-LD dateModified
  + Free dependency scanning in your CLI — continuous monitoring on Guard Cloud Solo.

## https://opensec.in/blog/nfs2root-cve-2026-99362
entries 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root · +17/−17 lines since 2026-12-13T1406Z-audit (2026-12-13)
  + ### Patch and reboot
  + ### Can't patch today? Close 2049
  + author: OI OpenSec Intelligence OpenSec's vulnerability research team
  + ## One connection, no login
  + ## Twelve years in a few lines of C
  + 2. 12 years Every kernel since 3.16 carries it: LTS, distribution and appliance kernels.
  + ## Watch it run
  + ## Root cause
  + … 9 more added lines (read the cached page)

## https://previdian.com/CVE-2026-145705
entries 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · +4/−4 lines since 2026-12-13T1406Z-audit (2026-12-13)
  + Updated 14 Dec 2026
  + 14 Dec
  + 74.0%
  + "epss_score": 0.73983,

## https://unit42.paloaltonetworks.com/nemesiis-cve-2026-142748/
entries 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · +45/−8 lines since 2026-12-13T1406Z-audit (2026-12-13)
  + Between Dec. 12 and 13, 2026, we observed four additional clusters, as shown in Figure 2, exploiting CVE-2026-142748 on our unpatched honeypot Exchange server, including:
  + The latter two attackers disabled the exploit path for everyone else without patching; therefore, a server that stops responding to NemesIIS probes is not necessarily patched.
  + #### **Cluster 1: Attackers Locking Out Competitors: Hidden Administrator Account**
  + On Dec. 12, an automated attack using "nms" tooling completed in about 75 seconds from a single source. Every stage ran as SYSTEM and the loader never touched disk:
  + - Used a self-deleting scheduled task to take ownership of the WinSxS folders the exploit depends on and rename default.aspx to defauIt.aspx (capital I).
  + Every later exploit attempt returned HTTP 404, including the Sorry operator's return about 4.5 hours later, yet the server remained unpatched and compromised. The account was never used, because RDP and WinRM were not re
  + On Dec. 13, the Sorry operator encrypted the server again, about 45 minutes after the exploit path reopened. This time the attack came directly from the payload host. An earlier attempt had failed with HTTP 404 because o
  + On Dec. 13, a different attacker using "YK" tooling installed a Monero miner with a new persistence component named PHOENIX. All traffic used HTTPS, and the tooling ran only in w3wp.exe memory, which we recovered from a 
  + … 37 more added lines (read the cached page)

Gone (HTTP 404 or 410: the publisher removed or moved the page, a dead citation the quality audit repoints, so open one only when its entry's fix or exploitation status rests on it alone): https://watchtowr.com/intelligence/php-cve-2026-115560-faq/ (2026-11-20/php-8-5-13-release-fpm-request-smuggling-session-flaws)

Unreadable this fire (the snapshot keeps the last good read; open one by hand only when its entry's exploitation or fix status rests on it): https://security-advisory.acronis.com/advisories/SEC-12645 (script shell)

Re-rendered (almost no line matches the last read: a new layout or reader, re-seeded, not compared; open one by hand only when its entry's fix or exploitation status rests on it): https://access.redhat.com/hydra/rest/securitydata/cve/CVE-2026-99362.json (2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root); https://security.business.xerox.com/wp-content/uploads/2026/12/Xerox-Security-Bulletin-XRX26-023-for-NemesIIS-CVE-2026-142748.pdf (2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net); https://securitydocs.business.xerox.com/wp-content/uploads/2026/11/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v6.pdf (2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november); https://securitydocs.business.xerox.com/wp-content/uploads/2026/11/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v7.pdf (2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november); https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/dsa-2023-08-01/ (2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack); https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/dsa-2025-03-01/ (2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack); https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/dsa-2026-12-01/ (2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack); https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/dsa-2026-12-02/ (2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack)

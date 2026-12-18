# Your mission (S1)

Which vulnerabilities entered *confirmed* in-the-wild exploitation in-window? Which new flaws carry the imminent-exploitation profile (pre-auth RCE on an exposed edge class plus a public PoC plus verified scanning, or mechanics that force the timeline)? A flaw the regular patch cycle handles is a one-line drop. For every scheduled multi-product release in the window (Patch Tuesday, Oracle, SAP, Adobe, Fortinet, Ivanti, Cisco bundles, a CERT's multi-product bundle), which CVEs are exploited, publicly disclosed, or pre-auth network-reachable at CVSS ≥ 9.0? Each returns as an item or with a one-line drop reason, read from the vendor's own structured table (risk matrix, CSAF, update guide: for Microsoft one `msrc triage <YYYY-Mon>` prints every row at this bar, v4.115, and for Oracle one `oracle triage <YYYY-Mon>`, v4.117). Did a vendor or CERT revise an advisory a recent entry cites, or one behind an entry that still marks a CVE no-patch (replaced hotfix, new exploitation status, incomplete fix)? The revision watch at the end of your slice answers it mechanically: every cited advisory that changed since an earlier fire read it, with the lines the publisher added. Each one that moves what a defender does is an `update-of` item. Watchlisted products (the definition's § Organization watchlist duties). Shape: exploitation ground truth first (KEV, EUVD), then advisories and exploit research. Every candidate CVE pivots to the vendor advisory for component, prerequisites, affected and fixed versions, exploitation status with the named cluster, and passages.

# Slice S1 — 64 records (window 26 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row). An item marked `[covered? <term> → <entry>]` names a story that in-window entry carries (its parenthesis: whether the entry cites this publisher, and whether the item is dated after the entry's last update, v4.122): open it only when its title promises a development the entry lacks, which an uncited publisher or a later date makes likely (`coverage_lookup.py check` prints the entry), and when the term is a false match, triage it as new. A mark reading `<CVE> (older entry)` names an entry outside the coverage window that carries the CVE: news on it is most likely a development, an update record on that entry when it clears PD-11.

## advisories-ncsc-nl — NCSC-NL — Security Advisories [essential/active, essential, lookback 26 h, rss, rel A]
url https://advisories.ncsc.nl/rss/advisories
probe: new, 4 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items advisories-ncsc-nl` lists them)
  - 2026-12-17 NCSC-2026-0588 [1.00] [M/H] Kwetsbaarheden verholpen in PHP <https://advisories.ncsc.nl/advisory?id=NCSC-2026-0588>
  - 2026-12-17 NCSC-2026-0550 [1.01] [H/H] Kwetsbaarheden verholpen in Microsoft .NET Framework en Windows HTTP.sys <https://advisories.ncsc.nl/advisory?id=NCSC-2026-0550> [covered? microsoft net framework → 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net (publisher not cited, dated after its last update)]
  - 2026-12-17 NCSC-2026-0587 [1.00] [H/H] Kwetsbaarheid verholpen in Barracuda Email Security Gateway <https://advisories.ncsc.nl/advisory?id=NCSC-2026-0587> [covered? barracuda email security gateway → 2026-12-17/cve-2026-151754-barracuda-email-security-gateway (publisher not cited, dated after its last update)]
  - 2026-12-17 NCSC-2026-0586 [1.00] [M/H] Kwetsbaarheden verholpen in Oracle Fusion Middleware <https://advisories.ncsc.nl/advisory?id=NCSC-2026-0586>
notes …orking read. | 2026-12-05 v4.67: `extract https://advisories.ncsc.nl/advisory?id=<id>` reads the advisory through its CSAF and caches it under that URL; `ncsc-nl csaf <id>` caches the same text there.

## anssi-fr — ANSSI / CERT-FR [essential/active, essential, lookback 26 h, api, rel A]
url https://www.cert.ssi.gouv.fr/ · feed https://www.cert.ssi.gouv.fr/feed/
probe: new, 4 unseen in-window item(s)
  - 2026-12-17 Evolution des publications vulnérabilités du CERT FR (17 décembre 2026) <https://www.cert.cyber.gouv.fr/actualite/CERTFR-2026-ACT-053/>
  - 2026-12-17 Vulnérabilité dans Drupal (17 décembre 2026) <https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1741/> [covered? drupal → 2026-12-17/drupal-core-sa-core-2026-020-cve-2026-154269-json-api-access (publisher not cited, older than its last update)]
  - 2026-12-17 Multiples vulnérabilités dans les produits Cisco (17 décembre 2026) <https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1742/>
  - 2026-12-17 Vulnérabilité dans Cisco ASA et FTD (17 décembre 2026) <https://www.cert.cyber.gouv.fr/alerte/CERTFR-2026-ALE-023/>
notes …record every fire instead of waiting for rotation (40 dated items, newest 2026-12-01). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## bsi-de — BSI Germany — CERT-Bund WID [essential/active, essential, lookback 26 h, rss, rel A]
url https://wid.cert-bund.de/content/public/securityAdvisory/rss · recipe `bsi-rss --hours 48 --feed`, probed as `bsi-rss --hours 48 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 42 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items bsi-de` lists them)
  - 2026-12-17 [NEU] [hoch] Rapid7 Velociraptor: Mehrere Schwachstellen (WID-SEC-2026-5383) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5383>
  - 2026-12-17 [NEU] [hoch] Red Hat Enterprise Linux (389-ds-base, iperf3, rnp): Mehrere Schwachstellen (WID-SEC-2026-5382) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5382>
  - 2026-12-17 [NEU] [mittel] Octopus Deploy: Mehrere Schwachstellen ermöglichen Erlangen von Benutzerrechten (WID-SEC-2026-5381) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5381>
  - 2026-12-17 [NEU] [hoch] Siemens SICAM: Schwachstelle ermöglicht Codeausführung (WID-SEC-2026-5380) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5380>
  - 2026-12-17 [NEU] [niedrig] Checkmk: Mehrere Schwachstellen ermöglichen Umgehen von Sicherheitsvorkehrungen (WID-SEC-2026-5379) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5379>
  - 2026-12-17 [NEU] [hoch] SQLite: Mehrere Schwachstellen (WID-SEC-2026-5378) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5378>
  - 2026-12-17 [NEU] [mittel] Kubernetes: Schwachstelle ermöglicht Umgehen von Sicherheitsvorkehrungen (WID-SEC-2026-5377) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5377>
  - 2026-12-17 [NEU] [niedrig] Strapi: Mehrere Schwachstellen ermöglichen Umgehen von Sicherheitsvorkehrungen (WID-SEC-2026-5376) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5376>
  - 2026-12-17 [NEU] [mittel] M-Files M-Files Server: Mehrere Schwachstellen ermöglichen Offenlegung von Informationen (WID-SEC-2026-5375) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5375>
  - 2026-12-17 [NEU] [hoch] PgBouncer: Mehrere Schwachstellen (WID-SEC-2026-5374) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5374>
  - 2026-12-17 [NEU] [hoch] expat: Schwachstelle ermöglicht Denial of Service und Manipulation von Daten (WID-SEC-2026-5373) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5373>
  - 2026-12-17 [NEU] [mittel] PJSIP: Mehrere Schwachstellen ermöglichen Denial of Service (WID-SEC-2026-5372) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5372>
  - … 30 more: `python3 tools/plan_sweep.py <run-id> --items bsi-de`
notes …ortal URL>` reads a WID-SEC advisory through its CSAF (notes, products, CVEs, references, revision history) and caches it under the portal URL entries cite; `bsi-csaf <id>` caches the same text there.

## cert-eu — CERT-EU [essential/active, essential, lookback 26 h, api, rel A]
url https://cert.europa.eu/publications/security-advisories · feed https://cert.europa.eu/publications/security-advisories-rss
probe: new, 2 unseen in-window item(s)
  - 2026-12-17 2026-029: Critical Vulnerability in Keycloak <https://cert.europa.eu/publications/security-advisories/2026-029/>
  - 2026-12-17 2026-028: Critical Vulnerability in Cisco ASA and FTD <https://cert.europa.eu/publications/security-advisories/2026-028/>
notes …3 (platform review, v4.64): the advisories RSS (the one `cert-eu recent` parses) is the probe feed, so a quiet day costs S1 no call. Its CET stamps read as UTC, an hour late, inside the window margin.

## cert-pl — CERT Polska / NASK [essential/active, essential, lookback 26 h, rss, rel A]
url https://cert.pl/en/news/ · feed https://cert.pl/en/rss.xml
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-16

## cisa-advisories — CISA Cybersecurity Advisories [essential/active, essential, lookback 26 h, bridge, rel A]
url https://www.cisa.gov/news-events/cybersecurity-advisories · feed https://www.cisa.gov/cybersecurity-advisories/all.xml · recipe `cisa csaf-recent 10`
probe: new, 12 unseen in-window item(s)
  - 2026-12-17 Inductive Automation Ignition <https://www.cisa.gov/news-events/ics-advisories/icsa-26-351-03>
  - 2026-12-17 Lantronix Inc. EDS5000 <https://www.cisa.gov/news-events/ics-advisories/icsa-26-351-05>
  - 2026-12-17 DPS Telecom NetGuardian832-G5 <https://www.cisa.gov/news-events/ics-advisories/icsa-26-351-02>
  - 2026-12-17 Crebri Technologies ERP <https://www.cisa.gov/news-events/ics-advisories/icsa-26-351-01>
  - 2026-12-17 Tenda Technology Co. HG15 <https://www.cisa.gov/news-events/ics-advisories/icsa-26-351-07>
  - 2026-12-17 CISA Adds Three Known Exploited Vulnerabilities to Catalog <https://www.cisa.gov/news-events/alerts/2026/12/17/cisa-adds-three-known-exploited-vulnerabilities-catalog>
  - 2026-12-17 Tozed Kangwei ZLT X300 5G CPE Router <https://www.cisa.gov/news-events/ics-advisories/icsa-26-351-08>
  - 2026-12-17 Tycon Systems TPDIN-SC48-20 <https://www.cisa.gov/news-events/ics-advisories/icsa-26-351-09>
  - 2026-12-17 OFFIS DCMTK <https://www.cisa.gov/news-events/ics-medical-advisories/icsma-26-351-01>
  - 2026-12-17 Netis Systems MW5360 <https://www.cisa.gov/news-events/ics-advisories/icsa-26-351-06>
  - 2026-12-17 Oxford Instruments Imaris Viewer <https://www.cisa.gov/news-events/ics-medical-advisories/icsma-26-351-02>
  - 2026-12-17 LPD-MAX LPD-503 <https://www.cisa.gov/news-events/ics-advisories/icsa-26-351-04>
notes …02 it carries the 2026-11-30 agentic-framework alert and the KEV-addition alerts, so no separate alerts feed is needed. The direct read works again, and the probe swept it as quiet in the 13:25Z fire.

## cisa-kev — CISA Known Exploited Vulnerabilities Catalog [essential/active, essential, lookback 26 h, api, rel A]
url https://www.cisa.gov/known-exploited-vulnerabilities-catalog
notes ….08.18 and the four 2026-08-18 additions; the feed path works when every cisa.gov HTML path 403s. | 2026-09-30 (v4.18): KEV stays on `cisa-kev`, which reads in-container with no reader. CLAUDE.md now allows WebFetch on cisa.gov pages that have no structured recipe (news, alerts, directives), so the older 'Do NOT call WebFetch on cisa.gov' line applies to the KEV feed only. (2026-09-30T0634Z-audit)

## enisa-euvd — ENISA EU Vulnerability Database (EUVD) [essential/active, essential, lookback 26 h, api, rel A]
url https://euvd.enisa.europa.eu/ · recipe `enisa-euvd window --hours 48`
notes …ads the window itself with `fetch_source.py enisa-euvd window --hours <window>` (the search API paged, every record at 9.0+ published in the window plus the exploited listing's updates, compact rows) and closes slice.S1.md with it, CVEs already in cves_seen folded. The `recent` listings return eight rows each and are a spot check only. Drill a row through the vendor advisory its record references.

## ncsc-ch-security-hub — NCSC Switzerland — Cyber Security Hub (CSH) / GovCERT.ch [essential/active, essential, lookback 26 h, api, rel A]
url https://security-hub.ncsc.admin.ch/#/dashboard · recipe `ncsc-csh recent 1 --json`, probed as `ncsc-csh recent 60 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 3 unseen in-window item(s)
  - 2026-12-17 [Advisory] PHP: Critical Remote Code Execution and SQL Injection Vulnerabilities <https://security-hub.ncsc.admin.ch/#/posts/13392>
  - 2026-12-17 [Advisory] Microsoft Windows HTTP.sys: Memory Disclosure Leading to RCE (CVE-2026-145705) (revised 2026-12-17) <https://security-hub.ncsc.admin.ch/#/posts/13349> [covered? CVE-2026-145705 → 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net (publisher not cited, dated after its last update)]
  - 2026-12-17 [Advisory] Barracuda Email Security Gateway: Unauthenticated Remote Command Execution (CVE-2026-151754) <https://security-hub.ncsc.admin.ch/#/posts/13390> [covered? CVE-2026-151754 → 2026-12-17/cve-2026-151754-barracuda-email-security-gateway (publisher not cited, dated after its last update)]
notes …nd `--feed` the dashboard listing in feed shape, which the planner probes (a revised post counts from its revision). Cited posts are living pages: the revision watch reads each through its API record.

## ncsc-uk — NCSC UK [essential/active, essential, lookback 26 h, bridge, rel A]
url https://www.ncsc.gov.uk/section/keep-up-to-date/reports-advisories · feed https://www.ncsc.gov.uk/api/1/services/v1/all-rss-feed.xml
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-16

## watchtowr — watchTowr Labs [essential/active, essential, lookback 26 h, rss, rel B]
url https://labs.watchtowr.com/ · feed https://labs.watchtowr.com/rss/
probe: quiet, 0 unseen in-window item(s) — newest item 2026-11-05
notes …`extract` reads it); the labs RSS feed does not carry them, so the feed under-collects. | 2026-12-13 2026-12-13 audit: RSS reads; newest post 2026-11-05, so the publisher was quiet through the window.

## fortinet-psirt — Fortinet FortiGuard PSIRT advisories [essential/active, essential, lookback 26 h, rss, rel A]
url https://fortiguard.fortinet.com/psirt · feed https://filestore.fortinet.com/fortiguard/rss/ir.xml
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-14

## msrc-update-guide — Microsoft Security Response Center, Security Update Guide [essential/active, essential, lookback 26 h, api, rel A]
url https://msrc.microsoft.com/update-guide · recipe `msrc recent 10`, probed as `msrc recent 60 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 14 unseen in-window item(s)
  - 2026-12-17 CVE-2026-136560 Azure Synapse Spoofing Vulnerability (CVSS 7.4) <https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-136560>
  - 2026-12-17 CVE-2026-139928 Microsoft Exchange Online Spoofing Vulnerability (CVSS 7.5) <https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-139928>
  - 2026-12-17 CVE-2026-125148 Microsoft Purview Elevation of Privilege Vulnerability (CVSS 9.8) <https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-125148>
  - 2026-12-17 CVE-2026-125457 M365 Copilot Information Disclosure Vulnerability (CVSS 8.1) <https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-125457>
  - 2026-12-17 CVE-2026-124132 M365 Copilot Information Disclosure Vulnerability (CVSS 8.2) <https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-124132>
  - 2026-12-17 CVE-2026-116716 Azure AI Foundry Information Disclosure Vulnerability (CVSS 8.6) <https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-116716>
  - 2026-12-17 CVE-2026-124115 M365 Copilot Information Disclosure Vulnerability (CVSS 8.6) <https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-124115>
  - 2026-12-17 CVE-2026-122186 Microsoft Dataverse Elevation of Privilege Vulnerability (CVSS 9.3) <https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-122186>
  - 2026-12-17 CVE-2026-109489 Microsoft Entra ID Elevation of Privilege Vulnerability (CVSS 8.1) <https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-109489>
  - 2026-12-17 CVE-2026-118732 Microsoft Office Excel Remote Code Execution Vulnerability (CVSS 8.8) (revised: Information published.) <https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-118732>
  - 2026-12-17 CVE-2026-119987 Microsoft Windows App Store Elevation of Privilege Vulnerability (CVSS 7.8) (revised: Information published.) <https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-119987>
  - 2026-12-17 CVE-2026-112720 Microsoft Office Word Information Disclosure Vulnerability (CVSS 5.5) (revised: Information published.) <https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-112720>
  - … 2 more in the probe, ranked below these: `python3 tools/fetch_source.py --run <run-id> msrc triage 2026-Dec` prints the release's every row at the bar in one call (never `--items` for a release day)
notes … every row of its seven-day window and ranks those rows first, so the twelve the slice shows on a Patch Tuesday (about 1,100 rows) lead with the zero-day. Never `msrc cvrf` for a triage (about 40 MB).

## paloalto-psirt — Palo Alto Networks Security Advisories [essential/active, essential, lookback 26 h, rss, rel A]
url https://security.paloaltonetworks.com/ · feed https://security.paloaltonetworks.com/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-18 PAN-SA-2026-0006 Informational Bulletin: Impact assessment of OSS CVEs in PAN-OS (Severity: INFORMATIONAL) <https://security.paloaltonetworks.com/PAN-SA-2026-0006>
notes …28 (S1): https://security.paloaltonetworks.com/json/CVE-<id> returns the advisory as CVE JSON with `exploits`, CVSS 4.0 metrics and a timestamped timeline; extract of the HTML page drops the Timeline.

## aikido-security — Aikido Security (aikido.dev) [standard/active, new, lookback 26 h, rss, rel B]
url https://www.aikido.dev/blog · feed https://www.aikido.dev/blog/rss.xml
probe: new, 2 unseen in-window item(s)
  - 2026-12-17 Critical Node.js JSON.parse() RCE (CVE-2026-143945) <https://www.aikido.dev/blog/nodejs-json-parse-rce-cve-2026-143945>
  - 2026-12-17 PHP critical security release, 17 December (CVE-2026-151070, CVE-2026-151113, CVE-2026-150630) <https://www.aikido.dev/blog/php-security-release-17-december-2026>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## chrome-releases — Chrome Releases (Security Updates) [standard/active, new, lookback 26 h, rss, rel A]
url https://chromereleases.googleblog.com/ · feed https://feeds.feedburner.com/GoogleChromeReleases · recipe `extract https://chromereleases.googleblog.com/search/label/Stable%20updates`
probe: new, 3 unseen in-window item(s)
  - 2026-12-17 Extended Stable Update for Desktop <https://chromereleases.googleblog.com/2026/12/extended-stable-update-for-desktop_01884818848.html>
  - 2026-12-17 Stable Channel Update for Desktop <https://chromereleases.googleblog.com/2026/12/stable-channel-update-for-desktop_01147941507.html>
  - 2026-12-17 Long Term Support Channel Update for ChromeOS <https://chromereleases.googleblog.com/2026/12/long-term-support-channel-update-for.html>
notes …m/2026/11/stable-channel-update-for-desktop.html) reads the full release notes. | 2026-11-23 run (2026-11-23T0355Z-intel): the post feed 302s: use the feedburner feed plus a raw url fetch on the post.

## cisco-psirt — Cisco PSIRT [standard/active, new, lookback 26 h, rss, rel A]
url https://sec.cloudapps.cisco.com/security/center/psirtrss20/CiscoSecurityAdvisory.xml
probe: new, 1 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items cisco-psirt` lists them)
  - 2026-12-17 Vulnerabilities in nginx Affecting Cisco Products: November 2026 <https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-nginx-nov-2026-e8jska2s?vs_f=Cisco%20Security%20Advisory%26vs_cat=Security%20Intelligence%26vs_type=RSS%26vs_p=Vulnerabilities%20in%20nginx%20Affecting%20Cisco%20Products:%20November%202026%26vs_k=1>
notes …psirtrss20/CiscoSecurityAdvisory.xml 25` returns dated items including Interim revisions; the advisory page reads with extract (prose) and `url --direct` (vulnerable-products table, revision history).

## esentire — eSentire (Threat Response Unit / TRU) [standard/active, new, lookback 26 h, rss, rel B]
url https://www.esentire.com/security-advisories · feed https://www.esentire.com/security-advisories/rss
probe: new, 2 unseen in-window item(s)
  - 2026-12-17 Oracle24Shell - Critical Oracle Database Vulnerability (CVE-2026-127507) <https://www.esentire.com/security-advisories/oracle24shell-critical-oracle-database-vulnerability-cve-2026-127507> [covered? CVE-2026-127507 → 2026-12-16/oracle-december-2026-critical-security-patch-update-27-cves (publisher not cited, older than its last update)]
  - 2026-12-17 Cisco Discloses Critical Vulnerability (CVE-2026-131524) in Cisco Secure Firewall ASA and FTD <https://www.esentire.com/security-advisories/cisco-discloses-critical-vulnerability-cve-2026-131524-in-cisco-secure-firewall-asa-and-ftd> [covered? CVE-2026-131524 → 2026-12-17/cisco-asa-and-ftd-cve-2026-131524-vpn-web-server-heap (publisher not cited, older than its last update)]
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## fbi-cyber-alerts — Federal Bureau of Investigation (Cyber Division) [standard/active, new, lookback 26 h, bridge, rel A]
url https://www.ic3.gov/PSA · feed https://www.ic3.gov/PSA/rss
probe: new, 1 unseen in-window item(s)
  - 2026-12-17 North Korean TraderTraitor Operated Fictitious Company "CITA Lab" to Target Blockchain and Cryptocurrency Company DevOps Employees <https://www.ic3.gov/PSA/2026/PSA261217>
notes … record every fire instead of waiting for rotation (5 dated items, newest 2026-12-01). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## hadrian-labs — Hadrian [standard/active, new, lookback 26 h, bridge, rel B]
url https://hadrian.io/blog · recipe `sitemap https://hadrian.io/sitemap.xml --prefix https://hadrian.io/blog/`
probe: new, 2 unseen in-window item(s) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-17 ai is lowering the barrier to exploitation 2027 <https://hadrian.io/blog/ai-is-lowering-the-barrier-to-exploitation-2027>
  - 2026-12-17 attack surface management vs vulnerability management <https://hadrian.io/blog/attack-surface-management-vs-vulnerability-management> [listed before: its lastmod moved, not a new post]
notes …nt. | 2026-12-03 (platform review): the probe reads the site's sitemap under the blog path, slug titles and lastmod dates, so a re-saved old post can show as new (take each post's date from its page).

## mysites-guru — mySites.guru (Joomla/WordPress fleet security) [standard/active, new, lookback 26 h, rss, rel B]
url https://mysites.guru/blog/ · feed https://mysites.guru/rss.xml
probe: new, 5 unseen in-window item(s)
  - 2026-12-17 Phoca Guestbook 6.1.3 fixes entry deletion, but Joomla's updater cannot see it <https://mysites.guru/blog/phoca-guestbook-6-1-3-entry-deletion-idor/>
  - 2026-12-17 AcyChecker 2.1.0 Stops Delegated Users Deleting Your Super Users <https://mysites.guru/blog/acychecker-2-1-0-security-release/>
  - 2026-12-17 DPMedia 1.22.1 and DPCalendar 11.1.0 close remote file and API data holes <https://mysites.guru/blog/dpcalendar-11-1-dpmedia-1-22-1-security-release/>
  - 2026-12-17 YOOtheme Pro 5.0.59 Fixes CVE-2026-149343: Guests Could View Articles as Another User <https://mysites.guru/blog/yootheme-pro-5-0-59-security-release/>
  - 2026-12-17 Regular Labs Library for Joomla 3 Has an Unpatched File Include, and It Is Being Used to Drop Webshells <https://mysites.guru/blog/regular-labs-library-joomla-3-file-include-cve-2026-149344/>
notes …udits (2026-07-26, 08-02, 08-24) recovered a miss from this stream. `https://mysites.guru/rss.xml` returns HTTP 200 with dated items over direct transport (verified 2026-08-24). Do NOT re-pin to jina.

## pwn-ai — PWN.AI (Nigusu Kasahun) [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://pwn.ai/blog/ · recipe `sitemap https://pwn.ai/sitemap.xml --prefix https://pwn.ai/blog/`
probe: new, 2 unseen in-window item(s), 1 already cited, 7 triaged and dropped by an earlier fire (`--items pwn-ai` lists them) — an earlier fire's probe listed every unseen page: each lastmod moved on an old page, a revision or a re-save, so open one only where a revision would matter (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-17 cve 2025 54322 zeroday unauthenticated root rce affecting 70 000 hosts <https://pwn.ai/blog/cve-2025-54322-zeroday-unauthenticated-root-rce-affecting-70-000-hosts> [listed before: its lastmod moved, not a new post]
  - 2026-12-17 the search for agi through security and novelity <https://pwn.ai/blog/the-search-for-agi-through-security-and-novelity> [listed before: its lastmod moved, not a new post]
notes …e health check reads it inside the container (extract+direct), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## rapid7-research — Rapid7 Research [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.rapid7.com/blog/ · feed https://www.rapid7.com/rss.xml · recipe `url --direct https://www.rapid7.com/blog/rss/`
probe: new, 3 unseen in-window item(s)
  - 2026-12-17 Outpacing a Zero-Day Outbreak: How Continuous Red Teaming Contained the NemesIIS Threat <https://www.rapid7.com/blog/post/so-outpacing-zero-day-outbreaks-continuous-red-teaming-contained-nemesiis-threat> [covered? nemesiis → 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net (publisher not cited, dated after its last update)]
  - 2026-12-17 Your 2027 Security Priorities: A Plan for the First 90 Days <https://www.rapid7.com/blog/post/it-2027-security-priorities-first-90-days>
  - 2026-12-17 Four Roads to Root: Local Privilege Escalation in Zimbra (Part 4) <https://www.rapid7.com/blog/post/ve-zimbra-privilege-escalation-and-email-to-root-part-4>
notes … through it. | 2026-12-01: the CVE-2026-125958 disclosure (2026-11-30) reads with `extract` and is the source of an update record on 2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline.

## socket-dev-blog — Socket Security (socket.dev blog) [standard/active, new, lookback 26 h, rss, rel B]
url https://socket.dev/blog · feed https://socket.dev/api/blog/feed.atom
probe: new, 2 unseen in-window item(s)
  - 2026-12-17 Node.js Patches Critical Remote Code Execution Vulnerability in JSON.parse() <https://socket.dev/blog/nodejs-json-parse-rce?utm_medium=feed>
  - 2026-12-17 Introducing the Socket Shield Partner Program <https://socket.dev/blog/socket-shield-partner-program?utm_medium=feed>
notes … (S4): `extract https://socket.dev/blog/litellm-attack-timeline` returns only the first paragraph (852 chars, article body is client-rendered); WebFetch read the full post. Recipe note for the record.

## sonatype — Sonatype (Software Supply Chain Research) [standard/active, new, lookback 26 h, rss, rel B]
url https://www.sonatype.com/blog · feed https://www.sonatype.com/blog/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-17 Why Your Artifact Repository Knows More Than Your Security Tools <https://www.sonatype.com/blog/why-your-artifact-repository-knows-more-than-your-security-tools>
notes … rss_url pinned to https://www.sonatype.com/blog/rss.xml (fetch_method is rss but the feed lived only in the notes, so it never reached the research slice). (2026-09-29 operator-directed setup review)

## tenable-research — Tenable Research [standard/active, new, lookback 26 h, rss, rel B]
url https://www.tenable.com/blog · feed https://feeds.feedburner.com/tenable/qaXL
probe: new, 3 unseen in-window item(s)
  - 2026-12-17 CVE-2026-131524: Frequently asked questions about the Cisco Secure Firewall ASA and FTD VPN web server RCE vulnerability <https://www.tenable.com/blog/cve-2026-131524-frequently-asked-questions-about-the-cisco-secure-firewall-asa-and-ftd-vpn-web> [covered? CVE-2026-131524 → 2026-12-17/cisco-asa-and-ftd-cve-2026-131524-vpn-web-server-heap (publisher not cited, dated after its last update)]
  - 2026-12-17 Supercharge your security program with open-source agentic AI: Meet the winners of the 2026 Agentic Cyber Awards <https://www.tenable.com/blog/meet-the-2026-agentic-cyber-award-winners>
  - 2026-12-17 Your data, your models, your terms: Tenable’s commitment to AI sovereignty <https://www.tenable.com/blog/tenable-commitment-to-ai-sovereignty>
notes …with zero static post links, but the shell itself advertises the real feed: rss_url set to https://feeds.feedburner.com/tenable/qaXL (verified: 10 full-body dated items). fetch_method switched to rss.

## trendmicro-research — Trend Micro Research [standard/active, new, lookback 26 h, rss, rel B]
url https://www.trendaisecurity.com/en-us/resources-insights/trendai-security-blog · feed https://www.trendaisecurity.com/en-us/resources-insights/trendai-security-blog/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-17 The Shrinking Safety Margin <https://www.trendaisecurity.com/en-us/resources-insights/trendai-security-blog/the-shrinking-safety-margin>
notes …the new listing carries 2026-10 posts (PHP2Shell, eMudhra); `extract` of the listing returns titles and links, and `extract` of each post returns its date (S3 2026-10-24, confirmed by the main agent).

## vulncheck — VulnCheck [standard/active, new, lookback 26 h, rss, rel B]
url https://www.vulncheck.com/blog · feed https://www.vulncheck.com/feed/blog/atom.xml
probe: new, 4 unseen in-window item(s)
  - 2026-12-17 A Rare View from the Adversary's Perspective <https://www.vulncheck.com/blog/adversarys-perspective>
  - 2026-12-17 Updates to VulnCheck’s coordinated vulnerability disclosure policy <https://www.vulncheck.com/blog/cvd-timeline-update-2027>
  - 2026-12-17 Close Enough: Unauthenticated Root on the NETGEAR D6400 <https://www.vulncheck.com/blog/netgear-d6400-soapaction-prefix-unauth-root>
  - 2026-12-17 NSPM-19: What Federal Agencies Must Do, and Where Exploit & Vulnerability Intelligence Fits <https://www.vulncheck.com/blog/nspm-19-exploit-intelligence>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## yeswehack — YesWeHack — Vulnerability Intelligence [standard/candidate, new, lookback 26 h, rss, rel B]
url https://www.yeswehack.com/blog · feed https://www.yeswehack.com/feed
probe: new, 1 unseen in-window item(s)
  - 2026-12-17 From APK to RCE: Exploiting dependency confusion in Flutter’s Android ecosystem <https://www.yeswehack.com/en/blog/flutter-dependency-confusion-rce>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## siemens-productcert — Siemens ProductCERT security advisories [standard/active, new, lookback 26 h, rss, rel A]
url https://cert-portal.siemens.com/productcert/ · feed https://cert-portal.siemens.com/productcert/rss/advisories.atom
probe: new, 2 unseen in-window item(s), 1 already cited
  - 2026-12-17 SSA-579716 V1.2 (Last Update: 2026-12-17): Insufficient Session Expiration Vulnerability in Mendix Runtime <https://cert-portal.siemens.com/productcert/html/ssa-579716.html>
  - 2026-12-17 SSA-135195 V1.0: Multiple IIS Vulnerabilities in Siemens Industrial Products <https://cert-portal.siemens.com/productcert/html/ssa-135195.html>
notes …26-11-29 intel run (S1): `extract` drops the first (product) column of the affected-products table; read the raw HTML with `url --direct` to get product names, the revision history survives `extract`.

## ibm-support-security-bulletins — IBM Support security bulletins [standard/active, new, lookback 26 h, bridge, rel A]
url https://www.ibm.com/support/pages/security-bulletin-ibm-mq-vulnerable-unauthenticated-remote-code-execution-cve-2026-10747 · recipe `enisa-euvd vendor IBM --days 7 --feed`, probed as `enisa-euvd vendor IBM --days 7 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 19 unseen in-window item(s)
  - 2026-12-17 IBM: IBM Engineering AI Hub · 3 CVE(s) CVE-2026-148256, CVE-2026-148257, CVE-2026-148258 · max 4.3 <https://www.ibm.com/support/pages/node/7301293>
  - 2026-12-17 IBM: IBM Guardium Data Protection · 1 CVE(s) CVE-2026-84029 · max 4.1 <https://www.ibm.com/support/pages/node/7299639>
  - 2026-12-17 IBM: IBM Guardium Data Protection · 4 CVE(s) CVE-2026-82831, CVE-2026-82886, CVE-2026-84033, CVE-2026-84227 · max 8.1 <https://www.ibm.com/support/pages/node/7299504>
  - 2026-12-17 IBM: IBM Guardium Data Protection - Windows S-TAP · 1 CVE(s) CVE-2026-82899 · max 5.6 <https://www.ibm.com/support/pages/node/7299630>
  - 2026-12-17 IBM: IBM Guardium Data Protection · 1 CVE(s) CVE-2026-84892 · max 6.4 <https://www.ibm.com/support/pages/node/7300001>
  - 2026-12-17 IBM: IBM Guardium Data Protection · 1 CVE(s) CVE-2026-84072 · max 5.6 <https://www.ibm.com/support/pages/node/7299642>
  - 2026-12-17 IBM: IBM Guardium Data Protection · 1 CVE(s) CVE-2026-84242 · max 5.6 <https://www.ibm.com/support/pages/node/7300011>
  - 2026-12-17 IBM: IBM Guardium Data Protection · 1 CVE(s) CVE-2026-84210 · max 5.6 <https://www.ibm.com/support/pages/node/7299632>
  - 2026-12-17 IBM: HP Inc CCX · 12 CVE(s) CVE-2026-119453, CVE-2026-119537, CVE-2026-119538, CVE-2026-119539 and 8 more · max 9.9 <https://www.ibm.com/support/pages/node/7298458>
  - 2026-12-17 IBM: HP Inc CCX · 16 CVE(s) CVE-2026-119583, CVE-2026-119588, CVE-2026-119589, CVE-2026-119590 and 12 more · max 8.8 <https://www.ibm.com/support/pages/node/7300914>
  - 2026-12-17 IBM: IBM WebSphere eXtreme Scale · 11 CVE(s) CVE-2026-101116, CVE-2026-102003, CVE-2026-102008, CVE-2026-102009 and 7 more · max 9.1 <https://www.ibm.com/support/pages/node/7299469>
  - 2026-12-17 IBM: IBM WebSphere Application Server · 1 CVE(s) CVE-2026-137661 · max 9.1 <https://www.ibm.com/support/pages/node/7300780>
  - … 7 more: `python3 tools/plan_sweep.py <run-id> --items ibm-support-security-bulletins`
notes …| 2026-12-07 (platform review, v4.96): health_cmd set so the planner probes this record mechanically, tested live: IBM's EUVD records (28 in the 14 days to 2026-12-07), like the other feedless PSIRTs.

## patchstack — Patchstack (WordPress vulnerability research and exploitation telemetry) [standard/active, new, lookback 26 h, rss, rel B]
url https://patchstack.com/articles/ · feed https://patchstack.com/feed/
probe: new, 3 unseen in-window item(s)
  - 2026-12-17 Node.js 26.15.1 Security Release: Critical Vulnerability Patched <https://patchstack.com/articles/node-js-26-15-1-security-release-critical-vulnerability-patched/>
  - 2026-12-17 PHP 8.6.1 Security Release: 15 Vulnerabilities, Default WordPress Sites Not Exposed <https://patchstack.com/articles/php-8-6-1-security-release-15-vulnerabilities-default-wordpress-sites-not-exposed/>
  - 2026-12-17 Exploitation Attempts Observed Against Meta Box AIO Privilege Escalation (CVE-2026-13355) <https://patchstack.com/articles/exploitation-attempts-observed-against-meta-box-aio-privilege-escalation-cve-2026-13355/>
notes …leanly. | 2026-11-29 intel run: the article of 2026-11-27 on WP Rocket CVE-2026-125812 (exploitation observed by Patchstack telemetry) was the primary of a published entry; `extract` reads it cleanly.

## cccs-alerts — Canadian Centre for Cyber Security, alerts and advisories feed [standard/active, new, lookback 26 h, rss, rel A]
url https://www.cyber.gc.ca/en/alerts-advisories · feed https://www.cyber.gc.ca/api/cccs/atom/v1/get?feed=alerts_advisories&lang=en
probe: new, 10 unseen in-window item(s), 1 already cited
  - 2026-12-17 Tenable security advisory (AV26-1283) <https://cyber.gc.ca/en/alerts-advisories/tenable-security-advisory-av26-1283>
  - 2026-12-17 Zimbra security advisory (AV26-1282) <https://cyber.gc.ca/en/alerts-advisories/zimbra-security-advisory-av26-1282>
  - 2026-12-17 Acronis security advisory (AV26-1281) <https://cyber.gc.ca/en/alerts-advisories/acronis-security-advisory-av26-1281> [covered? acronis → 2026-12-04/acronis-backup-plugin-for-cpanel-whm-and-plesk-extension-cve (publisher not cited, dated after its last update)]
  - 2026-12-17 Apache Software Foundation security advisory (AV26-1280) <https://cyber.gc.ca/en/alerts-advisories/apache-software-foundation-security-advisory-av26-1280>
  - 2026-12-17 VMware security advisory (AV26-1279) <https://cyber.gc.ca/en/alerts-advisories/vmware-security-advisory-av26-1279>
  - 2026-12-17 Drupal security advisory (AV26-1276) – Update 1 <https://cyber.gc.ca/en/alerts-advisories/drupal-security-advisory-av26-1276> [covered? drupal → 2026-12-17/drupal-core-sa-core-2026-020-cve-2026-154269-json-api-access (publisher not cited, dated after its last update)]
  - 2026-12-17 PHP security advisory (AV26-1278) <https://cyber.gc.ca/en/alerts-advisories/php-security-advisory-av26-1278>
  - 2026-12-17 SonicWall security advisory (AV26-1277) <https://cyber.gc.ca/en/alerts-advisories/sonicwall-security-advisory-av26-1277>
  - 2026-12-17 Barracuda security advisory (AV26-1275) – Update 1 <https://cyber.gc.ca/en/alerts-advisories/barracuda-security-advisory-av26-1275>
  - 2026-12-17 Microsoft security advisory – December 2026 monthly rollup (AV26-1243) – Update 2 <https://cyber.gc.ca/en/alerts-advisories/microsoft-security-advisory-december-2026-monthly-rollup-av26-1243>
notes …raw HTML with the text inside. | 2026-10-09 (2026-10-09T0255Z-intel): promoted candidate to active: cited by published entries from the promotion-due count in the state digest (sources.promotion_due).

## sonicwall-psirt — SonicWall PSIRT [standard/active, new, lookback 26 h, rss, rel A]
url https://psirt.global.sonicwall.com/vuln-list · feed https://psirtapi.global.sonicwall.com/api/v1/feed/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-17 SonicWall SMA 1000 Series Management API Authentication Bypass Vulnerability <https://psirt.global.sonicwall.com/vuln-detail/SNWLID-2026-0024>
notes …ID-YYYY-NNNN` returns JSON with the affected_products and fixed_software tables, credits and revision_history (extract drops the tables). fetch_method moves from jina (key pool dead, HTTP 402) to rss.

## arista-security-advisories — Arista Networks Security Advisories (incl. VeloCloud Orchestrator) [standard/active, new, lookback 26 h, bridge, rel A]
url https://www.arista.com/en/support/advisories-notices/security-advisory · feed https://www.arista.com/en/support/advisories-notices/security-advisory-rss
probe: new, 1 unseen in-window item(s)
  - 2026-12-17 Security Advisory 0241 <https://www.arista.com/en/support/advisories-notices/security-advisory/25289-security-advisory-0241>
notes …/data/SecurityAdvisories/CSAF/arista_networks_security_advisory_<n>_CSAF.json. | 2026-12-03 (platform review): the advisories RSS lists every Security Advisory dated, newest first. The probe reads it.

## nodejs-security-releases — Node.js project security releases (nodejs.org vulnerability blog) [standard/candidate, new, lookback 26 h, rss, rel A]
url https://nodejs.org/en/blog/vulnerability/ · feed https://nodejs.org/en/feed/vulnerability.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-17 Node.js 26.15.1 fixes a critical vulnerability in JSON.parse <https://nodejs.org/en/blog/vulnerability/december-2026-json-parse-vulnerability>
notes …etch_source.py feed` (dated items back to 2026-03-24) and the 2026-10-21 release carried CVE-2026-111497 (Node2Shell), which no source in the pipeline surfaced until NCSC-NL relayed it two days later.

## jfrog-security-research — JFrog Security Research [standard/active, new, lookback 26 h, rss, rel B]
url https://research.jfrog.com/ · feed https://research.jfrog.com/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-17 All You Need to Know About CVE-2026-143945 <https://research.jfrog.com/post/all-you-need-to-know-about-cve-2026-143945/>
notes …d article bodies read with `extract`. Candidate: promote to active after 3 contributing runs. | 2026-10-29: promoted to active (promotion_due: cited by published entries from 3 or more distinct runs).

## veeam-kb-security — Veeam Knowledge Base (security bulletins) [standard/active, new, lookback 26 h, rss, rel A]
url https://www.veeam.com/knowledge-base.html?type=security · feed https://www.veeam.com/services/open/kb/rss-feed
probe: new, 4 unseen in-window item(s)
  - 2026-12-17 Backup or Replication Job Skips the Veeam Software Appliance With Warning: The Veeam Software Appliance cannot be added to backup jobs to protect itself <https://www.veeam.com/kb4969>
  - 2026-12-17 Release Information for Veeam Backup for Microsoft 365 8.7 and Cumulative Patches <https://www.veeam.com/kb4982>
  - 2026-12-17 Shared Server Compatibility of Veeam Backup for Microsoft 365 and Veeam Backup & Replication <https://www.veeam.com/kb4325>
  - 2026-12-17 Build Numbers and Versions of Veeam Backup for Microsoft 365 <https://www.veeam.com/kb4106>
notes …f works (`feed https://www.veeam.com/services/open/kb/rss-feed 10` returns dated items) and carries the 'Vulnerabilities Resolved in ...' bulletins among them, so content_scope is set to general-news.

## safedep — SafeDep (open-source supply-chain research) [standard/active, new, lookback 26 h, rss, rel B]
url https://safedep.io/blog · feed https://safedep.io/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-17 How a Failed Conda Install Leaked Julia's CI Keys to an AI Attack Agent <https://safedep.io/blog/julia-sciml-ci-compromise>
notes … `extract` reads each post. Candidate: promote to active after 3 contributing runs. | 2026-10-30 (2026-10-30T0255Z-intel): promoted to active, cited by published entries from at least 3 distinct runs.

## xerox-security-bulletins — Xerox Security Bulletins (Xerox Security Content) [standard/candidate, new, lookback 26 h, bridge, rel A]
url https://security.business.xerox.com/en-us/documents/bulletins/ · feed https://security.business.xerox.com/en-us/documents/bulletins/feed
probe: new, 1 unseen in-window item(s)
  - 2026-12-17 Xerox Security Bulletin XRX26-025 for FreeFlow Print Server v24 – Windows 10 LTSB October 2026 Security Patch Update <https://security.business.xerox.com/wp-content/uploads/2026/12/Xerox-Security-Bulletin-XRX26-025-for-FreeFlow-Print-Server-v24-Windows-10-LTSB-October-2026-Security-Patch-Update.pdf> [covered? xerox → 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november (publisher cited, dated after its last update)]
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-12-01). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## aws-security-bulletins — AWS Security Bulletins [standard/active, new, lookback 26 h, rss, rel A]
url https://aws.amazon.com/security/security-bulletins/ · feed https://aws.amazon.com/security/security-bulletins/feed/
probe: new, 8 unseen in-window item(s)
  - 2026-12-17 PHP Foundation Security Releases – December 17, 2026 <https://aws.amazon.com/security/security-bulletins/rss/2026-232-aws/>
  - 2026-12-17 CVE-2026-154223 - Type confusion in the MQTT5 client acknowledgement handling in aws-c-mqtt <https://aws.amazon.com/security/security-bulletins/rss/2026-231-aws/>
  - 2026-12-17 Issues with Loom for AWS - Authorization, resource group isolation and cross-site scripting issues <https://aws.amazon.com/security/security-bulletins/rss/2026-230-aws/>
  - 2026-12-17 Issue with Strands Shell - URL path scope enforcement issues (CVE-2026-150292, CVE-2026-150370) <https://aws.amazon.com/security/security-bulletins/rss/2026-229-aws/>
  - 2026-12-17 CVE-2026-152764 - Allocation of resources without limits in aws-smithy-http-server request handling <https://aws.amazon.com/security/security-bulletins/rss/2026-227-aws/>
  - 2026-12-17 Issue with AWS CDK - OS command injection issues in Go and Python Lambda function bundling (CVE-2026-151627, CVE-2026-151628) <https://aws.amazon.com/security/security-bulletins/rss/2026-226-aws/>
  - 2026-12-17 Issue with Amazon RDS for Oracle - Oracle Database December 2026 Critical Security Patch Update (CVE-2026-127507, CVE-2026-127506, CVE-2026-127508) <https://aws.amazon.com/security/security-bulletins/rss/2026-225-aws/> [covered? CVE-2026-127507 → 2026-12-16/oracle-december-2026-critical-security-patch-update-27-cves (publisher not cited, dated after its last update)]
  - 2026-12-17 CVE-2026-149929 - Unverified ownership of the default S3 bucket in the SageMaker Python SDK <https://aws.amazon.com/security/security-bulletins/rss/2026-228-aws/>
notes …open items. Candidate: promote to active after 3 contributing runs. | 2026-11-24 intel fire (v4.25): promoted candidate to active: cited by 3 or more distinct runs (state digest sources.promotion_due)

## oss-security — oss-security mailing list (openwall.com) [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.openwall.com/lists/oss-security/ · feed https://seclists.org/rss/oss-sec.rss
probe: new, 14 unseen in-window item(s)
  - 2026-12-18 Template-Toolkit versions before 3.107 for Perl (12 CVEs) <https://seclists.org/oss-sec/2026/q4/1242>
  - 2026-12-17 Re: Node.js 26 is vulnerable to RCE <https://seclists.org/oss-sec/2026/q4/1241>
  - 2026-12-17 Node.js 26 is vulnerable to RCE <https://seclists.org/oss-sec/2026/q4/1240>
  - 2026-12-17 Fw: [racktables-users] RackTables 0.22.1 fixes CVE-2026-74910, please upgrade <https://seclists.org/oss-sec/2026/q4/1239>
  - 2026-12-17 Apache SpamAssassin 4.0.3 released: fixes for 60 security issues <https://seclists.org/oss-sec/2026/q4/1238>
  - 2026-12-17 [OSSA-2026-061] OpenStack Glance: Image ownership can be changed through the JSON-PATCH add operation (CVE-2026-145740) <https://seclists.org/oss-sec/2026/q4/1237>
  - 2026-12-17 [OSSA-2026-060] OpenStack glance_store: glance_store single-tenant Swift SSRF leaks configured application credential (CVE-2026-144710) <https://seclists.org/oss-sec/2026/q4/1236>
  - 2026-12-17 [OSSA-2026-059] OpenStack Manila: Manila IPv6 access rule injection exposes NFS server root file system (CVE-2026-154844) Errata 1 <https://seclists.org/oss-sec/2026/q4/1235>
  - 2026-12-17 CVE-2026-150738: Apache Jena Fuseki: SHACL SERVICE check bypass in Fuseki 6.3.0 <https://seclists.org/oss-sec/2026/q4/1234>
  - 2026-12-17 CVE-2026-150752: Apache Jena Fuseki: Possible bypass of guard for admin paths <https://seclists.org/oss-sec/2026/q4/1233>
  - 2026-12-17 CVE-2026-154815: Apache IoTDB MCP Server: IoTDB MCP Server strict read-only mode still lets SELECT ... INTO write data <https://seclists.org/oss-sec/2026/q4/1232>
  - 2026-12-17 Re: CVE-2026-145930 "Dirty Wrap": Linux privilege escalation on every kernel from v4.20 (2018) to v7.4-rc6 <https://seclists.org/oss-sec/2026/q4/1231> [covered? CVE-2026-145930 → 2026-12-17/dirty-wrap-cve-2026-145930-linux-ktls-page-cache-write-gives (publisher not cited, dated after its last update)]
  - … 2 more: `python3 tools/plan_sweep.py <run-id> --items oss-security`
notes … index https://www.openwall.com/lists/oss-security/<YYYY>/<MM>/ reads cleanly with extract and lists every post of the month (from the demoted duplicate openwall-oss-security, 2026-12-02T2049Z-intel).

## picus-security-blog — Picus Security Blog [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.picussecurity.com/resource/blog · recipe `sitemap https://www.picussecurity.com/sitemap.xml --prefix https://www.picussecurity.com/resource/blog/`
probe: new, 77 unseen in-window item(s) — 158 pages carry the lastmod 2026-12-17, a site-wide re-save rather than 158 new posts (81 listed by an earlier fire's probe and left out): take each post's date from the listing page before triaging (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-17 boost your threat detection with detection rule validation <https://www.picussecurity.com/resource/blog/boost-your-threat-detection-with-detection-rule-validation>
  - 2026-12-17 cisa alert aa24 249a russian military cyber actors target us and global critical infrastructure <https://www.picussecurity.com/resource/blog/cisa-alert-aa24-249a-russian-military-cyber-actors-target-us-and-global-critical-infrastructure>
  - 2026-12-17 why healthcare needs exposure validation not just assessment <https://www.picussecurity.com/resource/blog/why-healthcare-needs-exposure-validation-not-just-assessment>
  - … 74 more: `python3 tools/plan_sweep.py <run-id> --items picus-security-blog`
notes …urce` lists the posts. | 2026-12-02 (platform review, v4.40): health_cmd is a sitemap scoped to the publication path, so plan_sweep probes this feedless source and source_health reads the same listing

## censys-advisories — Censys (rapid-response advisories) [standard/active, new, lookback 26 h, bridge, rel B]
url https://censys.com/advisory/n-able-n-central/ · recipe `sitemap https://censys.com/advisory-sitemap.xml --prefix https://censys.com/advisory/`
probe: new, 1 unseen in-window item(s) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-17 cve 2026 151754 <https://censys.com/advisory/cve-2026-151754/> [covered? CVE-2026-151754 → 2026-12-17/cve-2026-151754-barracuda-email-security-gateway (publisher not cited, dated after its last update)]
notes …itemap. | 2026-12-06 health_cmd: the advisory sitemap (184 pages, dated by lastmod) makes the record probeable; the record URL stays one advisory page. Prompted by the 2026-12-06T0355Z-intel retro R5.

## github-blog-git — GitHub Blog (Git security announcements) [standard/active, new, lookback 26 h, bridge, rel A]
url https://github.blog/open-source/git/ · recipe `feed https://github.blog/open-source/git/feed/`
probe: new, 1 unseen in-window item(s)
  - 2026-12-17 How GitHub Copilot Fusion picks a model, and other questions from GitHub Copilot Day <https://blog.github.com/ai-and-ml/how-github-copilot-fusion-picks-a-model-and-other-questions-from-github-copilot-day/>
notes … distinct runs (state digest promotion_due). | 2026-12-06 health_cmd: the category's WordPress feed reads cleanly and is dated. Prompted by the platform review of 2026-12-06 (unprobed active records).

## cis-msisac-advisories — Center for Internet Security (MS-ISAC) Cybersecurity Advisories [standard/candidate, new, lookback 26 h, rss, rel B]
url https://www.cisecurity.org/advisory · feed https://www.cisecurity.org/feed/advisories
probe: new, 1 unseen in-window item(s)
  - 2026-12-17 Multiple Vulnerabilities in PHP Could Allow for Remote Code Execution <https://www.cisecurity.org/advisory/multiple-vulnerabilities-in-php-could-allow-for-remote-code-execution_2026-161>
notes …l) and gives a dated cross-vendor release calendar that doubles as a scheduled-release check for S1. An aggregator of vendor advisories, so reliability B and each item traces to the vendor's own page.

## mitel-security-advisories — Mitel Product Security Advisories [standard/active, new, lookback 26 h, bridge, rel A]
url https://www.mitel.com/support/security-advisories · recipe `sitemap https://www.mitel.com/support/security-advisories 20 --prefix https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-`
probe: new, 1 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  Microsoft IIS and .NET Framework Vulnerabilities (CVE-2026-142748 (NemesIIS), CVE-2026-145705 (IIS2Bleed), CVE-2026-105519) <https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0016> [covered? CVE-2026-105519 → 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw (publisher not cited); CVE-2026-142748 → 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net (publisher not cited)]
notes …. The listing prints no dates, so the first read is a baseline and a new MISA shows as a page new since the last fire's read. Updates to an advisory an entry cites reach S1 through the revision watch.

## broadcom-vmware-security-advisories — Broadcom security advisories (VMware VMSA, Tanzu, Symantec, CA enterprise software) [standard/active, new, lookback 26 h, api, rel A]
url https://support.broadcom.com/web/ecx/security-advisory?segment=VC · recipe `broadcom 20 --feed`, probed as `broadcom 20 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 6 unseen in-window item(s), 1 whose every CVE an entry covers
  - 2026-12-18 Tanzu Security Notice for CVE-2026-126533 (Kubernetes garbage collector token disclosure) (High, 1 CVEs) <https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/40173>
  - 2026-12-18 VMSA-2026-0013 : Kubernetes' server side request forgery (SSRF) vulnerability (CVE-2026-126533) (Critical, 1 CVEs, revised 2026-12-18, first published 2026-12-17) <https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/40167>
  - 2026-12-17 VMSA-2026-0012: VMware ESX, vCenter, Workstation, Fusion, and Remote Console updates address multiple vulnerabilities (CVE-2026-149556, CVE-2026-149557, CVE-2026-149558, CVE-2026-149559, CVE-2026-1495 <https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39937> [covered? vcenter → 2026-11-25/vmsa-2026-0011-vcenter-bypass-esx-io-filter-rce (publisher cited, older than its last update)]
  - 2026-12-17 Data Loss Prevention Security Advisory for Oracle24Shell (Critical, 0 CVEs) <https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/40172>
  - 2026-12-17 Enterprise Security Group Security Advisory for Oracle24Shell (Critical, 0 CVEs) <https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/40170>
  - 2026-12-17 Carbon Black App Control Server Security Advisory for NemesIIS and IIS2Bleed (Critical, 0 CVEs, revised 2026-12-17, first published 2026-12-09) <https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39930> [covered? nemesiis → 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net (publisher not cited, older than its last update)]
notes … `extract`. Symantec's and some IMS ones redirect to a Broadcom sign-in (2026-12-03: 39897, 39845, 39632): the listing line is the lead, the CVE's EUVD record or the product's KB article the citation.

## ubuntu-usn — Ubuntu Security Notices (Canonical) [standard/active, new, lookback 26 h, rss, rel A]
url https://ubuntu.com/security/notices · feed https://ubuntu.com/security/notices/rss.xml
probe: new, 8 unseen in-window item(s)
  - 2026-12-18 USN-9886-1: curl vulnerabilities <https://ubuntu.com/security/notices/USN-9886-1>
  - 2026-12-18 USN-9885-1: Samba vulnerabilities <https://ubuntu.com/security/notices/USN-9885-1>
  - 2026-12-18 USN-9884-1: Perl vulnerabilities <https://ubuntu.com/security/notices/USN-9884-1>
  - 2026-12-17 USN-9882-1: ldb vulnerability <https://ubuntu.com/security/notices/USN-9882-1>
  - 2026-12-17 USN-9881-1: talloc vulnerability <https://ubuntu.com/security/notices/USN-9881-1>
  - 2026-12-17 USN-9879-1: Qt vulnerabilities <https://ubuntu.com/security/notices/USN-9879-1>
  - 2026-12-17 USN-9880-1: Qt vulnerabilities <https://ubuntu.com/security/notices/USN-9880-1>
  - 2026-12-17 USN-9878-1: GStreamer vulnerability <https://ubuntu.com/security/notices/USN-9878-1>
notes …y/CVE-<id> lists fixed builds per release and reads with `extract`. | 2026-11-24 intel fire (v4.25): promoted candidate to active: cited by 3 or more distinct runs (state digest sources.promotion_due)

## nsm-no — Nasjonal sikkerhetsmyndighet (NSM, Norway) [standard/candidate, new, lookback 26 h, rss, rel A]
url https://nsm.no/aktuelt/ · feed https://nsm.no/rss/alle-oppdateringer-fra-nsm/
probe: new, 1 unseen in-window item(s)
  - 2026-12-17 Styrker arbeidet med sensitive teknologier <https://nsm.no/aktuelt/styrker-arbeidet-med-sensitive-teknologier>
notes … Norwegian national security authority; its 2026-11-20 post on the Azure API Management exploitation is the primary of a published entry. Feed verified; pages read with extract (Norwegian, translate).

## watchtowr-intelligence — watchTowr Intel (Rapid Reaction bulletins and Vulnerability FAQ pages) [standard/active, new, lookback 26 h, bridge, rel B]
url https://watchtowr.com/intelligence/ · feed https://watchtowr.com/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-17 Frequently Asked Questions About the Microsoft Windows Out-of-bounds Read (CVE-2026-145705) <https://watchtowr.com/intelligence/microsoft-windows-cve-2026-145705-faq/> [covered? CVE-2026-145705 → 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net (publisher cited, dated after its last update)]
notes … record every fire instead of waiting for rotation (9 dated items, newest 2026-11-26). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## eye-research — Eye Security Research (blog) [standard/candidate, new, lookback 26 h, rss, rel B]
url https://labs.eye.security/ · feed https://labs.eye.security/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-17 MFA for ESXi: Free Open-Source Prototype <https://labs.eye.security/esxi-mfa-prototype/>
notes …rity Research published the 2026-11-24 GeoServer unauthenticated code-execution disclosure that the store cites; the feed is reachable and reads cleanly with `feed https://labs.eye.security/feed/ 10`.

## debian-security-tracker — Debian Security Tracker [standard/active, new, lookback 26 h, bridge, rel A]
url https://security-tracker.debian.org/tracker/ · feed https://www.debian.org/security/dsa · recipe `extract https://security-tracker.debian.org/tracker/CVE-2026-99362`
probe: new, 4 unseen in-window item(s)
  - 2026-12-17 DSA-6722-1 dropbear - security update <https://lists.debian.org/debian-security-announce/2026/msg00645.html>
  - 2026-12-17 DSA-6721-1 libtomcrypt - security update <https://lists.debian.org/debian-security-announce/2026/msg00644.html>
  - 2026-12-17 DSA-6720-1 php8.4 - security update <https://lists.debian.org/debian-security-announce/2026/msg00643.html>
  - 2026-12-17 DSA-6719-1 samba - security update <https://lists.debian.org/debian-security-announce/2026/msg00642.html>
notes …6-12-14 (S1): lists.debian.org and www.debian.org DSA pages answer extract with a proof-of-work challenge; extract security-tracker.debian.org/tracker/DSA-<n>-1 lists the DSA's CVEs and fixed version.

## anthropic-research — Anthropic (anthropic.com/research), security research and disclosure writeups [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.anthropic.com/research · recipe `sitemap https://www.anthropic.com/sitemap.xml --prefix https://www.anthropic.com/research/`
probe: new, 1 unseen in-window item(s) — an earlier fire's probe listed every unseen page: each lastmod moved on an old page, a revision or a re-save, so open one only where a revision would matter (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-17 provable inference <https://www.anthropic.com/research/provable-inference> [listed before: its lastmod moved, not a new post]
notes …ns) | 2026-12-03 (platform review): the probe reads the site's sitemap under the blog path, slug titles and lastmod dates, so a re-saved old post can show as new (take each post's date from its page).

## jetbrains-teamcity-blog — JetBrains TeamCity blog (blog.jetbrains.com/teamcity) [standard/active, new, lookback 26 h, rss, rel A]
url https://blog.jetbrains.com/teamcity/ · feed https://blog.jetbrains.com/teamcity/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-17 TeamCity 2026.3.1 and 2026.2.4 Bug-fixes <https://blog.jetbrains.com/teamcity/2026/12/teamcity-2026-3-1-2026-2-4-bugfix/> [covered? teamcity → 2026-12-02/jetbrains-teamcity-on-premises-cve-2026-136858 (publisher cited, dated after its last update)]
notes …ire), then `extract <link>`. | 2026-12-04 (2026-12-04T0355Z-intel): promoted candidate to active, cited by published entries from 4 distinct runs (latest 2026-12-02T2329Z-intel; sources.promotion_due)

## euvd-exploited-vendor-watch — ENISA EUVD vendor watch (exploited edge, file-transfer, remote-access, webmail, print, identity, collaboration and AI-serving products without a feed) [standard/active, new, lookback 26 h, api, rel A]
url https://euvd.enisa.europa.eu/search · recipe `enisa-euvd vendor Progress Software SolarWinds Roundcube Fortra Juniper Networks Barracuda Networks BeyondTrust Commvault Cleo CrushFTP Gladinet SimpleHelp RARLAB CyberArk Nextcloud Moodle Jenkins PaperCut Ubiquiti SmarterTools geoserver Ping Identity Omnissa ownCloud ONLYOFFICE TrueConf Sangoma FreePBX Hikvision Ahsay Kentico BerriAI langflow --days 7 --feed`, probed as `enisa-euvd vendor Progress Software SolarWinds Roundcube Fortra Juniper Networks Barracuda Networks BeyondTrust Commvault Cleo CrushFTP Gladinet SimpleHelp RARLAB CyberArk Nextcloud Moodle Jenkins PaperCut Ubiquiti SmarterTools geoserver Ping Identity Omnissa ownCloud ONLYOFFICE TrueConf Sangoma FreePBX Hikvision Ahsay Kentico BerriAI langflow --days 7 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 4 unseen in-window item(s)
  - 2026-12-17 Ping Identity: Ping Identity PingAM · 1 CVE(s) CVE-2026-133146 · max 9.5 · exploited (EUVD) <https://support.pingidentity.com/s/article/SECADV202609-Privilege-Escalation-through-Self-Service-Registration-in-PingAM-and-ForgeOps-Platform-deployments>
  - 2026-12-17 berriai: berriai LiteLLM · 1 CVE(s) CVE-2026-154864 · max 5.3 <https://vuldb.com/vuln/460284>
  - 2026-12-17 Moodle: Moodle · 4 CVE(s) CVE-2026-149802, CVE-2026-149803, CVE-2026-149804, CVE-2026-149805 · max 5.4 <https://access.redhat.com/security/cve/CVE-2026-149802>
  - 2026-12-17 RARLAB: RARLAB UnRAR; RARLAB RAR · 12 CVE(s) CVE-2026-141223, CVE-2026-141224, CVE-2026-141225, CVE-2026-141226 and 8 more · max 8.5 <https://www.rarlab.com/rarnew.htm>
notes …ne-security-advisories), so the earlier remark that Zoho is covered through manageengine-metal no longer holds. Thirty-three vendors read in 14 s and listed 15 advisories for the 7 days to 2026-12-07.

## acronis-advisory-db — Acronis Security Advisory Database (security-advisory.acronis.com) [standard/candidate, new, lookback 26 h, rss, rel A]
url https://security-advisory.acronis.com/ · feed https://security-advisory.acronis.com/feed
probe: new, 13 unseen in-window item(s), 1 already cited
  - 2026-12-17 Acronis Backup extension for Plesk version 1.8.13 <https://security-advisory.acronis.com/updates/UPD-2612-2b75-effa> [covered? acronis → 2026-12-04/acronis-backup-plugin-for-cpanel-whm-and-plesk-extension-cve (publisher cited, dated after its last update)]
  - 2026-12-17 [MEDIUM] CVE-2026-152075 - Sensitive information disclosure due to improper authorization in operation results <https://security-advisory.acronis.com/advisories/SEC-12783>
  - 2026-12-17 [HIGH] CVE-2026-152076 - Sensitive information disclosure due to improper authorization in the file download endpoint <https://security-advisory.acronis.com/advisories/SEC-12784>
  - 2026-12-17 [HIGH] CVE-2026-152072 - Sensitive information disclosure due to insecure folder permissions <https://security-advisory.acronis.com/advisories/SEC-12787>
  - 2026-12-17 [HIGH] CVE-2026-152073 - Arbitrary file read due to improper symbolic link handling <https://security-advisory.acronis.com/advisories/SEC-12737>
  - 2026-12-17 [HIGH] CVE-2026-152074 - Local privilege escalation due to improper symbolic link handling <https://security-advisory.acronis.com/advisories/SEC-12738>
  - 2026-12-17 Acronis Cyber Protect Cloud Agent update C26.11 <https://security-advisory.acronis.com/updates/UPD-2611-ae05-31f8> [covered? acronis → 2026-12-04/acronis-backup-plugin-for-cpanel-whm-and-plesk-extension-cve (publisher cited, dated after its last update)]
  - 2026-12-17 [HIGH] CVE-2026-152070 - Local privilege escalation due to improper authorization in system log collection <https://security-advisory.acronis.com/advisories/SEC-12765>
  - 2026-12-17 [HIGH] CVE-2026-152078 - Arbitrary file modification due to improper symbolic link handling <https://security-advisory.acronis.com/advisories/SEC-12785>
  - 2026-12-17 [HIGH] CVE-2026-152077 - Stored cross-site scripting (XSS) in the File Manager <https://security-advisory.acronis.com/advisories/SEC-12776>
  - 2026-12-17 Acronis Cyber Protect 17 Update 2 <https://security-advisory.acronis.com/updates/UPD-2611-241e-4a23> [covered? acronis → 2026-12-04/acronis-backup-plugin-for-cpanel-whm-and-plesk-extension-cve (publisher cited, dated after its last update)]
  - 2026-12-17 [HIGH] CVE-2026-152080 - Local privilege escalation due to OS command injection vulnerability <https://security-advisory.acronis.com/advisories/SEC-12777>
  - … 1 more: `python3 tools/plan_sweep.py <run-id> --items acronis-advisory-db`
notes …shell; only the jina reader renders the text), but the atom feed lists every advisory and update with title, CVE id and date, enough to triage; read the advisory text through jina when a CVE needs it.

## calif-codex — Calif / Codex security research (blog.calif.io) [standard/active, rotation, lookback 26 h, bridge, rel B]
url https://calif.io/research · feed https://blog.calif.io/feed · recipe `extract https://calif.io/research`
probe: stale-feed — 2026-10-16
notes …ce.py extract https://calif.io/research` is a clean dated listing and a better recipe than the Substack feed (feed newest 2026-10-16, listing newest 2026-10-29). | 2026-12-16 2026-12-16 (2026-12-16T0355Z-intel): source_health read the Substack feed (newest 2026-10-16) while the research listing carries Java4Shell (2026-11-17) and OEMpocalypse Part 2 (2026-11-26); health_cmd now reads that listing.

## ccb-belgium — Centre for Cybersecurity Belgium (CCB) [standard/active, rotation, lookback 26 h, bridge, rel A]
url https://ccb.belgium.be/advisories
notes …ct. | 2026-10-25 (S1): `extract https://ccb.belgium.be/advisories` returns only date lines without titles or hrefs; the raw `url` fetch exposes /advisories/<slug> hrefs and each warning page then reads with `extract`. | 2026-12-06 extract and url --direct 403 (Akamai), WebFetch 403; `fetch_source.py url <advisories URL>` without --direct (reader fallback) lists /advisories/<slug> hrefs with dates.

## field-effect — Field Effect (security intelligence blog) [standard/active, rotation, lookback 29 h, rss, rel B]
url https://fieldeffect.com/blog · feed https://fieldeffect.com/blog/feed
probe: failed — feed unreadable: upstream HTTP 404, no feed at this address (the reader was not tried). Look for the feed link on the site's homepage.
notes …oC and exploitation analysis (2026-12-15) with the decoy and PoC-provenance detail the news relays lacked; threat briefs with affected builds and response steps. Blog pages read with extract; the feed answers through the bridge. | 2026-12-17 (2026-12-17T0355Z-intel): promoted candidate to active, cited by published entries from 6 distinct runs (latest 2026-12-15T0355Z-intel; sources.promotion_due)

## hivepro-threat-advisories — Hive Pro (threat advisories) [standard/candidate, rotation, lookback 26 h, bridge, rel C]
url https://www.hivepro.com/threat-advisory/
notes …Added 2026-12-16T0355Z-intel: origin of the 2026-12-10 first-hand account of AI-assisted exploitation of vCenter CVE-2026-123903 (SSO directory dump, STS key theft) that the CISA KEV addition of 2026-12-15 corroborated, found only through the S1 ledger. The listing and article pages read cleanly with `extract`; no feed probed.

## horizon3-ai — Horizon3.ai (Attack Research / NodeZero) [standard/active, rotation, lookback 26 h, webfetch, rel B, health webfetch-only: read it with `WebFetch`]
url https://horizon3.ai/attack-research/ · feed https://horizon3.ai/feed/
probe: failed — feed unreadable: direct=(upstream HTTP 403), the reader was not tried (--no-jina)
  the host refuses or stalls this container: read the listing with `WebFetch` (the record's fetch method, outbound-links template), and each post with `extract` first
notes … WebFetch read the attack-research listing: posts of 2026-12-09 and 2026-12-11 (NemesIIS, Cacti H3-2026-0093, Jira CVE-2026-21606, vCenter, Oracle EBS, Drupal), current and on topic; every CVE among them is covered. | 2026-12-14 2026-12-14 (S1): feed still 403; WebFetch of the attack-research listing returns each post's date and href with a truncated excerpt, enough to date posts and spot CVE ids.

## lupovis-blog — Lupovis (blog) [standard/candidate, rotation, lookback 26 h, bridge, rel B]
url https://www.lupovis.io/blog
notes …Added 2026-12-15T0355Z-intel: sensor-based vendor whose post of 2026-12-13 gave the first observed second-implant detail on the Vite dev-server flaw (CVE-2026-140097) ahead of the trade press. No feed found (rss.xml, feed, feed.xml all 404); read the blog index and posts with `fetch_source.py extract <URL>`.

## msrc-blog — Microsoft Security Response Center (MSRC) [standard/active, rotation, lookback 26 h, bridge, rel A]
url https://www.microsoft.com/en-us/msrc/blog
notes …d 0 bytes in a probe when the jina key pool answered HTTP 402; retry after the pool is refilled or read posts with `extract`. | 2026-12-03 (platform review, v4.64): fetch_method webfetch -> bridge: the health check reads it inside the container (extract+direct), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## enisa-euvd window (read by the planner: do not fetch the listings again)
Triage these lines like probe items: drill a record only when its product and mechanics can clear PD-11(b) (exploited, or pre-auth RCE on an exposed edge class with a public PoC and verified scanning, or mechanics that force the timeline, on a product the constituency runs), through the vendor advisory its record references. A CVE already in cves_seen is covered ground: `coverage_lookup.py check` before treating it as new.
critical (9.0+) published 2026-12-17T00:55 to 2026-12-18T03:55 UTC: 87 record(s), 87 with no CVE in cves_seen, 5 of them already triaged by an earlier fire
  - Apache Software Foundation: 9 records, max 10.0, Apache Software Foundation Apache Pinot; Apache Software Foundation Apache SpamAssassin; Apache Software Foundation Apache Traffic Server · CVE-2026-116373, CVE-2026-138228, CVE-2026-138352, CVE-2026-150523, CVE-2026-150531, CVE-2026-150532, CVE-2026-150536, CVE-2026-150537, CVE-2026-150549 · ref https://lists.apache.org/thread.html/7o6skkx9zto3jdtofrtns0qkwd8yoq99 (a vendor batch: read the vendor's own bulletin, not each record)
  - ?: 7 records, max 9.9, products unnamed · CVE-2026-147383, CVE-2026-147386, CVE-2026-152219, CVE-2026-154890, CVE-2026-154998, CVE-2026-155066, CVE-2026-155139 · ref https://access.redhat.com/kb/7151436 (a vendor batch: read the vendor's own bulletin, not each record)
  - Google: 5 records, max 9.6, Google Chrome · CVE-2026-141692, CVE-2026-141711, CVE-2026-141884, CVE-2026-141885, CVE-2026-155242 · ref https://chromereleases.googleblog.com/2026/12/stable-channel-update-for-desktop.html (a vendor batch: read the vendor's own bulletin, not each record)
  - PHP Group: 5 records, max 9.3, PHP Group PHP · CVE-2026-128988, CVE-2026-150630, CVE-2026-150691, CVE-2026-151070, CVE-2026-151113 · ref https://github.com/php/php-src/security/advisories/GHSA-2pc2-jj6q-5rph (a vendor batch: read the vendor's own bulletin, not each record)
  - Tenable, Inc.: 5 records, max 9.9, Tenable Nessus; Tenable Security Center; Tenable, Inc. Identity Exposure · CVE-2026-103947, CVE-2026-119314, CVE-2026-131888, CVE-2026-131889, CVE-2026-131897 · ref https://www.tenable.com/security/tns-2026-39 (a vendor batch: read the vendor's own bulletin, not each record)
  - DrayTek: 4 records, max 9.4, DrayTek Vigor2960 · CVE-2026-155178, CVE-2026-155181, CVE-2026-155182, CVE-2026-155183 · ref https://vuldb.com/vuln/460688 (a vendor batch: read the vendor's own bulletin, not each record)
  - IBM: 4 records, max 9.9, HP Inc CCX; IBM WebSphere Application Server; IBM WebSphere eXtreme Scale · CVE-2026-119540, CVE-2026-119541, CVE-2026-137380, CVE-2026-137661 · ref https://www.ibm.com/support/pages/node/7300780 (a vendor batch: read the vendor's own bulletin, not each record)
  - Tycon Systems: 4 records, max 9.9, Tycon Systems TPDIN-SC48-20 V3 (switch board firmware) · CVE-2026-149932, CVE-2026-149933, CVE-2026-149934, CVE-2026-149936 · ref https://www.tyconsystems.com/tpdin-sc48-20-v3-firmware (a vendor batch: read the vendor's own bulletin, not each record)
  - EUVD-2026-159977 CVE-2026-149557 9.3 · n/a VMware Fusion 26H1 <26H2; n/a VMware Workstation 26H1 <26H2 · published 2026-12-17T16:54 · ref https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39937 · VMware Workstation and Fusion contain a heap-overflow vulnerability in the 9PFS shared folders feature. A malicious acto
  - EUVD-2026-159978 CVE-2026-149558 9.3 · n/a VMware Workstation 26H1 <26H2; n/a VMware Fusion 26H1 <26H2 · published 2026-12-17T16:54 · ref https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39937 · VMware Workstation and Fusion contain an out-of-bounds write vulnerability in the VMXNET3 virtual network adapter. A mal
  - EUVD-2026-159976 CVE-2026-149556 9.3 · n/a VMware Fusion 26H1 <26H2; VMware Cloud Foundation (ESX) 5.x <5.2.5; VMware ESX 8.0 <ESXi80U3m-25926933 · published 2026-12-17T16:54 · ref https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39937 · VMware ESX, Workstation, and Fusion contain a heap out-of-bounds memory access vulnerability in the SVGA device. A malic
  - EUVD-2026-159852 CVE-2026-153857 9.1 · Eclipse Foundation Eclipse Vert.x 5.0.0 ≤5.2.4; Eclipse Foundation Eclipse Vert.x 4.0.0 ≤4.5.37 · published 2026-12-17T14:48 · ref https://github.com/eclipse-vertx/vertx-auth/security/advisories/GHSA-p4cv-gmpp-wv5h · In Eclipse Vert.x versions [4.0.0, 4.5.37] or [5.0.0,5.2.4], `LdapAuthentication.authenticate` in `vertx-auth-ldap` does
  - EUVD-2026-160026 CVE-2026-153824 9.1 · Eclipse Foundation Eclipse Vert.x 5.2.0 ≤5.2.4 · published 2026-12-17T16:14 · ref https://github.com/eclipse-vertx/vertx-sql-client/security/advisories/GHSA-2h7m-j69c-62vc · In Eclipse Vert.x versions [5.2.0,5.2.4], In the Vert.x PostgreSQL client, the `ChannelBinding.REQUIRE` option is not en
  - EUVD-2026-160024 CVE-2026-127225 9.3 · Govee Home cloud API (app2.govee.com) <2026-11-05; Govee Home ≤7.6.21 · published 2026-12-17T16:12 · ref https://play.google.com/store/apps/details?id=com.govee.home · The Govee Home Android application (com.govee.home) through 7.6.21 embeds the HS256 secret used to sign session tokens a
  - EUVD-2026-160025 CVE-2026-127226 9.3 · Govee Home cloud API (app2.govee.com) <2026-11-16 · published 2026-12-17T16:13 · ref https://play.google.com/store/apps/details?id=com.govee.home · The Govee Home cloud API (app2.govee.com) before November 16, 2026 contains an improper restriction of excessive authent
  - EUVD-2026-160389 CVE-2026-125148 9.8 · Microsoft Purview - · published 2026-12-17T22:32 · ref https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-125148 · Authentication bypass by spoofing in Microsoft Purview allows an unauthorized attacker to elevate privileges over a netw
  - EUVD-2026-160384 CVE-2026-122186 9.3 · Microsoft Dataverse - · published 2026-12-17T22:32 · ref https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-122186 · Improper neutralization of special elements used in an sql command ('sql injection') in Microsoft Dataverse allows an un
  - EUVD-2026-159907 CVE-2026-155113 9.3 · AnthonyGress lab-dash 1.0.9 <2.0.0 · published 2026-12-17T15:24 · ref https://github.com/AnthonyGress/lab-dash/releases#release-v2.0.0 · AnthonyGress lab-dash before version 2.0.0 contains a hard-coded JWT signing secret embedded across multiple backend sou
  - EUVD-2026-159748 CVE-2026-154860 10.0 · BiJetSoft BIOS Report 6.1 B20240815; BiJetSoft BIOS Report 7.0 B20260212 · published 2026-12-17T13:00 · ref https://vuldb.com/vuln/460279 · A vulnerability was found in BiJetSoft BIOS Report 6.1 B20240815/7.0 B20260212. Impacted is an unknown function of the f
  - EUVD-2026-160374 CVE-2026-147536 9.3 · Aureus ERP All versions · published 2026-12-17T21:43 · ref https://www.cisa.gov/news-events/ics-advisories/icsa-26-351-01 · In all versions of Crebri ERP, an unauthenticated attacker can access the password reset token for any user allowing the
  - EUVD-2026-160464 CVE-2026-134911 9.3 · DPS Telecom NetGuardian832-G5 v5.0B ≤v5.6I.0093 · published 2026-12-18T00:26 · ref https://www.cisa.gov/news-events/ics-advisories/icsa-26-351-02 · DPS Telecom NetGuardian 832A G5 associates web administrative authorization with the apparent source network address rat
  - EUVD-2026-159691 CVE-2026-154142 9.9 · HAVELSAN Liman MYS 2.3.5-1136 <2.3.7 · published 2026-12-17T12:25 · ref https://siberguvenlik.gov.tr/guvenlik-bildirimleri/detay/tr-26-1776 · Incorrect Authorization vulnerability in HAVELSAN A.Ş. Liman MYS allows Accessing Functionality Not Properly Constrained
  - EUVD-2026-159494 CVE-2026-115432 9.3 · Intercede MyID CMS 12.0.0 ≤12.18.0 · published 2026-12-17T09:05 · ref https://github.com/NCSC-Assess/Advisories/blob/main/advisories/2026/CVE-2026-115432/advisory.md · SQL injection in the webpiv database selection feature of Intercede MyID CMS versions 12.0.0 through 12.18.0 allows unau
  - EUVD-2026-160376 CVE-2026-123793 9.3 · LPD-MAX LPD-503 All versions · published 2026-12-17T21:45 · ref https://www.cisa.gov/news-events/ics-advisories/icsa-26-351-04 · An unauthenticated attacker can fully view and modify the device's network and Modbus configuration through unprotected 
  - EUVD-2026-160424 CVE-2026-144285 9.3 · Netis Systems MW5360 Router ≤1.0.1.7563 · published 2026-12-17T23:43 · ref https://www.netis-systems.com/about/contact.html · Netis Systems MW5360 Router contains a hidden, undocumented function in its web management interface, which could allow 
  - EUVD-2026-159450 CVE-2026-149288 9.8 · Nokia SR Linux Earlier than 25.10.6; Nokia SR Linux Earlier than 24.10.9; Nokia SR Linux Earlier than 26.7.3 · published 2026-12-17T08:43 · ref https://www.nokia.com/we-are-nokia/security/product-security-advisory/cve-2026-149288/ · A CLI command authorization RBAC vulnerability was discovered in Nokia SR Linux in versions earlier than 26.7.3, 25.10.6
  - EUVD-2026-159369 CVE-2026-154844 9.0 · OpenStack Manila 23.0.0 <23.0.2; OpenStack Manila 22.0.0 <22.0.3; OpenStack Manila 21.0.0 <21.0.4 · published 2026-12-17T05:23 · ref https://bugs.launchpad.net/bugs/2175658 · OpenStack Manila before 23.0.2 mishandles validation of IP access rules. By adding an access rule with a crafted IPv6 sc
  - EUVD-2026-160005 CVE-2026-133146 9.5 · Ping Identity PingAM 8.1.0 ≤8.1.1; Ping Identity PingAM 7.1.0 ≤7.1.4; Ping Identity PingAM 7.4.0 ≤7.4.2 · published 2026-12-17T16:05 · exploited since 2026-12-17 · ref https://support.pingidentity.com/s/article/SECADV202609-Privilege-Escalation-through-Self-Service-Registration-in-PingAM-and-ForgeOps-Platform-deployments · An improper validation vulnerability exists in default, unhardened self-hosted deployments of PingAM (including standalo
  - EUVD-2026-160055 CVE-2026-74910 9.9 · n/a RackTables 0.14.12 ≤0.22.0 · published 2026-12-17T17:39 · ref https://github.com/RackTables/racktables/commit/a3aa825f0689b1ac61b363024d46b217b132b83d · An unauthenticated remote code execution is possible in RackTables due to a combination of two weaknesses in the install
  - EUVD-2026-160281 CVE-2026-138442 9.3 · ServiceNow AI Platform <Australia Patch 6; ServiceNow AI Platform <Zurich Patch 10 Hot Fix 4b; ServiceNow AI Platform <Yokohama Patch 13 Hot Fix 5a · published 2026-12-17T19:46 · ref https://support.servicenow.com/kb?id=kb_article_view&sysparm_article=KB3241765 · ServiceNow has remediated a sandbox escape security issue that was identified in the ServiceNow AI Platform. This issue 
  - EUVD-2022-56096 CVE-2022-51036 9.3 · Shenzhen Landray Software Co., Ltd. Landray Office Automation (OA) · published 2026-12-17T19:05 · ref https://github.com/tangxiaofeng7/Landray-OA-Treexml-Rce · Landray OA contains an unauthenticated remote code execution vulnerability in the /data/sys-common/treexml.tmpl endpoint
  - EUVD-2026-160423 CVE-2026-134905 9.3 · Tenda Technology Co. Tenda HG15 AX1500 Wi-Fi VoIP XPON ONT ≤4.0.0-260302 · published 2026-12-17T23:38 · ref https://www.tendacn.com/support/office · Tenda HG15 AX1500 Wi-Fi VoIP XPON ONT ships with hard-coded credentials for the administrative interface, including the 
  - EUVD-2026-160360 CVE-2026-147761 9.4 · Tozed Kangwei ZLT X300 / X300A 5G CPE Router ≤V7.0.0.0 · published 2026-12-17T21:57 · ref https://www.firhttps://www.cisa.gov/news-events/ics-advisories/icsa-26-351-08 · The Tozed ZLT X300 5G CPE router contains an OS command injection vulnerability in the TR-069/CWMP client daemon. A spec
  - EUVD-2026-159431 CVE-2026-152656 9.8 · Wren Security Wren:IDM <7.3.4 · published 2026-12-17T07:51 · ref https://github.com/WrenSecurity/wrenidm/security/advisories/GHSA-8hm7-fj8j-95m8 · Wren:IDM before 7.3.4 allows an unauthenticated attacker to obtain administrator access when self-service user registrat
  - EUVD-2026-160062 CVE-2026-155172 9.1 · coaidev CoAI ≤4.0.0 · published 2026-12-17T17:59 · ref https://github.com/coaidev/coai/issues/418 · CoAI through 4.0.0 contains a rate limit bypass vulnerability that allows unauthenticated attackers to evade per-IP limi
  - EUVD-2026-159339 CVE-2026-110683 9.8 · davidfcarr RSVPMaker ≤12.3.7 · published 2026-12-17T02:03 · ref https://www.wordfence.com/threat-intel/vulnerabilities/id/5f681f7d-2ec1-4ac1-9ecb-ee8193553899?source=cve · The RSVPMaker plugin for WordPress is vulnerable to unauthorized modification of data that can lead to privilege escalat
  - EUVD-2026-160458 CVE-2026-97392 9.4 · dcostenco prism-coder < 19.2.5 · published 2026-12-18T00:08 · ref https://github.com/dcostenco/prism-coder/security/advisories/GHSA-g3wf-5xg2-c4vh · Prism Coder provides persistent session memory for AI coding agents. Prior to version 19.2.5, the HTTP bridge forwards n
  - EUVD-2026-159733 CVE-2026-155018 9.3 · edrys-org edrys ≤9aae4c801f1b1912961d842ff5f6165bacd449c0 · published 2026-12-17T12:32 · ref https://github.com/edrys-org/edrys/issues/26 · Edrys through commit 9aae4c8 contains an authentication bypass vulnerability that allows unauthenticated remote attacker
  - EUVD-2026-160254 CVE-2026-150239 9.2 · jedrichards rsyncwrapper <4.0.0 · published 2026-12-17T19:13 · ref https://github.com/jedrichards/rsyncwrapper/releases/tag/v4.0.0 · rsyncwrapper versions prior to 4.0.0 contain an OS command injection vulnerability in lib/rsyncwrapper.js. The library a
  - EUVD-2026-160380 CVE-2026-93417 9.0 · kata-containers 3.0.0, < 4.0.0 · published 2026-12-17T22:08 · ref https://github.com/kata-containers/kata-containers/security/advisories/GHSA-fgm4-mv68-h344 · Kata Containers is an open source implementation of lightweight Virtual Machines (VMs) that perform like containers. In 
  - EUVD-2026-159297 CVE-2026-154822 9.3 · minthcm <4.3.6 · published 2026-12-17T02:53 · ref https://github.com/minthcm/minthcm/security/advisories/GHSA-mw3g-j2v4-5qr8 · MintHCM before 4.3.6 contains a weak password recovery vulnerability in AuthController::resetForgetPassword() that allow
  - EUVD-2026-159292 CVE-2026-154827 9.3 · monoscope-tech monoscope <0.6.32 · published 2026-12-17T02:53 · ref https://github.com/monoscope-tech/monoscope/security/advisories/GHSA-cfm9-8f3r-vfmj · Monoscope before 0.6.32 contains an SQL injection vulnerability in the unauthenticated GET /chart_data_shot endpoint tha
  - EUVD-2026-160174 CVE-2026-143945 9.8 · nodejs Node 26.0.0 <26.15.1 · published 2026-12-17T18:44 · ref https://nodejs.org/en/blog/vulnerability/december-2026-json-parse-vulnerability · A use-after-free in the JSON parser of V8, the JavaScript engine bundled with Node.js, lets malformed input corrupt proc
  - EUVD-2026-159596 CVE-2026-149344 9.2 · regularlabs.com Regular Labs Library extension for Joomla 1.0.0-23.9.3039 · published 2026-12-17T10:53 · ref https://regularlabs.com/ · Joomla Extension - regularlabs.com - Unauthenticated local file inclusion leading to remote code execution via AJAX fiel
  - EUVD-2026-159741 CVE-2026-155010 9.1 · useSend <1.11.0 · published 2026-12-17T12:32 · ref https://github.com/usesend/useSend/security/advisories/GHSA-3xfc-489w-pv9m · useSend before 1.11.0 contains an improper restriction of excessive authentication attempts vulnerability in its email s
  - EUVD-2026-160378 CVE-2026-154293 9.2 · x-stream xstream 1.4.19 ≤1.4.21 · published 2026-12-17T21:53 · ref https://github.com/tomasilluminati/security-research/blob/main/CVE-2026-154293/README.md · XStream's RecordConverter incorrectly bypasses the configured type-permission whitelist when deserializing XML into Java
  - EUVD-2026-159597 CVE-2026-154961 9.3 · xwiki-platform 17.0.0-rc-1 <17.10.9; xwiki-platform 6.4-milestone-1 <16.10.18; xwiki-platform 18.0.0-rc-1 <18.4.0 · published 2026-12-17T10:56 · ref https://github.com/xwiki/xwiki-platform/security/advisories/GHSA-5h3w-2vfr-q9vr · XWiki Platform is a generic wiki platform. The Attachment Application is bundled with XWiki Standard, so every XWiki Sta
  - triaged and dropped by 2026-12-17T0355Z-intel (5, not covered since): CVE-2026-154724 (shibing624 agentica), CVE-2026-154738 (saifyxpro HeadlessX), CVE-2026-154729 (nette php-generator), CVE-2026-154730 (AnalogJ scrutiny), CVE-2026-154719 (remix-run @remix-run/data-table). Re-open one only on a new fact (exploitation, a vendor advisory, a PoC).
exploited listing, updated in the window: 6 record(s)
  - EUVD-2026-158841 CVE-2026-151754 9.2 · Barracuda Networks · published 2026-12-16T19:30 · exploited since 2026-12-17 · ref https://trust.barracuda.com/security/cve-2026-151754 · Improper neutralization of special elements used in an OS command in a mail log-related web endpoint in Barracuda Email  · in cves_seen since 2026-12-17
  - EUVD-2026-160005 CVE-2026-133146 9.5 · Ping Identity · published 2026-12-17T16:05 · exploited since 2026-12-17 · ref https://support.pingidentity.com/s/article/SECADV202609-Privilege-Escalation-through-Self-Service-Registration-in-PingAM-and-ForgeOps-Platform-deployments · An improper validation vulnerability exists in default, unhardened self-hosted deployments of PingAM (including standalo
  - EUVD-2026-160345 CVE-2026-154269 5.3 · Drupal · published 2026-12-17T20:24 · exploited since 2026-12-17 · ref https://www.drupal.org/sa-core-2026-020 · Incorrect Authorization vulnerability in Drupal Drupal core allows Forceful Browsing. This issue affects Drupal core ver · in cves_seen since 2026-12-17
  - EUVD-2026-85431 CVE-2026-86934 9.1 · Claris · published 2026-09-23T17:20 · exploited since 2026-11-23 · ref https://support.claris.com/s/answerview?anum=000049217&language=en_US · An authorization bypass vulnerability in the FileMaker Server Web Publishing Engine allowed requests containing an exten
  - EUVD-2026-148868 CVE-2026-145705 7.5 · Microsoft · published 2026-12-08T17:52 · exploited since 2026-12-16 · ref https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-145705 · Out-of-bounds read in Windows HTTP.sys allows an unauthorized attacker to disclose information over a network. · in cves_seen since 2026-12-10
  - EUVD-2026-52758 CVE-2026-58073 9.5 · Veeam · published 2026-08-04T15:56 · exploited since 2026-11-23 · ref https://www.veeam.com/kb4893 · A vulnerability in Veeam Service Provider Console allowing an unauthenticated attacker to impersonate a managed agent an · in cves_seen since 2026-08-06

# Revised advisories behind covered entries — 65 changed of 291 watched (1 seeded, 3 unreadable, 1 gone, 219 unchanged)

Each page below is cited by the named entry and changed since the fire named read it. The fresh read is in this run's cache: `fetch_source.py --run <run-id> --grep '<term>' cached <URL>` prints its matching passages without a download (for a page shown `read as` a twin, pass the twin URL). Triage each on its added lines first: return an `update-of:<entry-id>` item only when the change moves what a defender does (exploitation status or attribution, a fixed version or its date added or replaced, a product or version moved into or out of the affected list, severity, a workaround withdrawn), after checking the entry does not already carry it, and name the revision as the page prints it. A line marked `!` is the publisher's own revision note, a dated note saying what the revision added or a row moving products or fixes: a clause resting on what it added names that revision and its date, and it is never churn until you have checked every product and version it names against the entry's wording. Navigation, styling and re-dated boilerplate are dropped. Removed lines are counted, never stored (a snapshot keeps line hashes only, so no file holds the old text): compare the added lines with the entry's own wording, and `--grep` the cached page for the rest (`fetch_source.py --run <run-id> --grep '<regex>' cached <URL>`). Record the outcome in one source_ledger row `{ id: revision-watch, attempted: true, in_horizon_items: <changed>, returned: <items>, note: "<host>: <one-word reason>; …" }`.

## https://cert-portal.siemens.com/productcert/html/ssa-810379.html
entries 2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce · +9/−1 lines since 2026-12-17T0355Z-intel (2026-12-17)
  + | All versions >= V4.1.0.R affected by [CVE-2026-114938](https://cert-portal.siemens.com/productcert/html/ssa-810379.html#cve-2026-114938) | Currently no fix is available |
  + | All versions >= V13.0.0.R affected by [CVE-2026-114938](https://cert-portal.siemens.com/productcert/html/ssa-810379.html#cve-2026-114938) | Currently no fix is available |
  ! | V1.2 (2026-12-17): | Sinteso FS20 EN engineering and SWING tools added to the list of known affected products |
  + | F-FX2061-XL_xx_x (SWING) All versions >= V4.1.0.R affected by CVE-2026-114938 | Currently no fix is available See further recommendations from section Mitigations |
  + | F-FXS2002 Sinteso Works All versions >= V13.0.0.R affected by CVE-2026-114938 | Currently no fix is available See further recommendations from section Mitigations |
  + | F-FXS2009 SintesoView All versions >= V13.0.0.R affected by CVE-2026-114938 | Currently no fix is available See further recommendations from section Mitigations |
  + | F-FXS7009 Cerberus Remote All versions >= V13.0.0.R affected by CVE-2026-114938 | Currently no fix is available See further recommendations from section Mitigations |
  + | F-FXS7212 Cerberus Engineering tool All versions >= V13.0.0.R affected by CVE-2026-114938 | Currently no fix is available See further recommendations from section Mitigations |
  + … 1 more added lines (read the cached page)

## https://confluence.atlassian.com/security/security-bulletin-november-17-2026-1874690748.html
entries 2026-12-12/cve-2026-21606-and-cve-2026-21607-jira-software-data-center · +40/−0 lines since 2026-12-13T1406Z-audit (2026-12-13)
  + | Bamboo Data Center and Server | 12.1.0 to 12.1.12 (LTS) 12.0.0 to 12.0.2 11.0.0 to 11.0.8 10.2.0 to 10.2.24 (LTS) 10.1.0 to 10.1.1 | 13.0.1 Data Center Only 12.1.13 (LTS) recommended Data Center Only 10.2.26 (LTS) Data
  + | RCE (Remote Code Execution) at Spring dependency in Bamboo Data Center | CVE-2026-47890 | 9.8 CriticalThis is a vulnerability in a non-Atlassian Bamboo dependency. Atlassian's application of this dependency presents a 
  + | BASM (Broken Authentication & Session Management) org.apache.tomcat:tomcat-coyote-ffm Dependency in Bamboo Data Center | CVE-2026-86248 | 9.8 CriticalThis is a vulnerability in a non-Atlassian Bamboo dependency. Atlass
  + | BASM (Broken Authentication & Session Management) at Apache Tomcat in Bamboo Data Center | CVE-2026-76183 | 9.8 CriticalThis is a vulnerability in a non-Atlassian Bamboo dependency. Atlassian's application of this depe
  + | Race condition at Apache Tomcat dependency in Bamboo Data Center | CVE-2026-101356 | 9.1 CriticalThis is a vulnerability in a non-Atlassian Bamboo dependency. Atlassian's application of this dependency presents a lower
  + | BASM (Broken Authentication & Session Management) at Apache Tomcat dependency in Bamboo Data Center | CVE-2026-101296 | 9.1 CriticalThis is a vulnerability in a non-Atlassian Bamboo dependency. Atlassian's application 
  + | HTTP Request/Response smuggling at org.apache.tomcat:tomcat-coyote dependency in Bamboo Data Center | CVE-2026-86350 | 9.1 CriticalThis is a vulnerability in a non-Atlassian Bamboo dependency. Atlassian's application o
  + | Improper Control of Dynamically-Managed Code Resources at org.springframework:spring-expression in Bamboo Data Center | CVE-2026-59283 | 9.1 CriticalThis is a vulnerability in a non-Atlassian Bamboo dependency. Atlassi
  + … 32 more added lines (read the cached page)

## https://csaf.arubanetworking.hpe.com/2026/hpe_networking_-_hpesbnw05199.txt
entries 2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws · +80/−49 lines since 2026-12-02T1611Z-intel (2026-12-02)
  + Last Updated: 2026-Dec-18
  + Revision: 2
  + NGINX2root Vulnerabilities (CVE-2026-123633 and CVE-2026-123007)
  + unaffected.
  + Revision 1 / 2026-Dec-01 / Initial Publication
  ! Revision 2 / 2026-Dec-18 / Updated Affected Products,
  + Unaffected Products, and Resolution
  + NGINX2root Vulnerabilities (CVE-2026-123007, CVE-2026-123633)
  + … 72 more added lines (read the cached page)

## https://cyber.gc.ca/en/alerts-advisories/veeam-security-advisory-av26-777
entries 2026-08-06/veeam-service-provider-console-veeam-one-ten-cves · +7/−5 lines since 2026-12-06T1406Z-audit (2026-12-06)
  + **Updated:** December 17, 2026
  + title: Veeam security advisory (AV26-777) – Update 2
  + description: Veeam security advisory (AV26-777) – Update 2
  + date_modified: "2026-12-17" # meta dcterms.modified
  + ## Update 1
  + ## Update 2
  + On December 16, 2026, Cybersecurity and Infrastructure Security Agency (CISA) CVE-2026-58072 and CVE-2026-58073 to their Known Exploited Vulnerabilities (KEV) Database.

## https://equixly.com/blog/2026/11/17/cve-2026-114938-pre-auth-heap-overflow-in-java-17-21-and-25/
entries 2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce · +18/−0 lines since 2026-12-17T0355Z-intel (2026-12-17)
  + | Product | Affected | Fixed build |
  + | Eclipse Temurin 17, 21, 25, and 27 | 17.0.6 to 17.0.21+9, and 21, 25, and 27 before the fix | 17.0.21.1+2, 21.0.13.1+2, 25.0.5.1+2, and 27.0.1.1+4, released November 18. The official Docker images still ship the vulner
  + | Ubuntu OpenJDK packages | 17, 21, and 25 (and 27 on 26.10) | Fixed November 18 (USN-9155-1 to USN-9158-1); 20.04 and 18.04 through Ubuntu Pro |
  + | Debian OpenJDK packages | 17, 21, and 25 | openjdk-21 and openjdk-25 fixed in stable (trixie; DSA-6639-1 and DSA-6640-1); openjdk-17 in bookworm still vulnerable |
  + | Red Hat: RHEL 8, 9, and 10, Red Hat build of OpenJDK, and UBI images | 17, 21, and 25 | RHEL 8, 9, and 10 fixed November 19, Red Hat build of OpenJDK November 18 (RHSB-2026-018); some container images, including ubi10/
  + | Tail of the input | Output size computed | Room left in the array | Bytes written past it |
  + | =, X=, or XY= | −1 | 2 | 62 |
  + | == or X== | −2 | 1 | 63 |
  + … 10 more added lines (read the cached page)

## https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-141864
entries 2026-12-05/cve-2026-80325-and-cve-2026-80326-ping-identity-pingidm · +1/−1 lines since 2026-12-13T1406Z-audit (2026-12-13)
  + Assigner: Ping Identity. Published Dec 2, 2026, 8:46:50 PM, updated Dec 17, 2026, 8:13:22 PM.

## https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-141867
entries 2026-12-05/cve-2026-80325-and-cve-2026-80326-ping-identity-pingidm · +1/−1 lines since 2026-12-13T1406Z-audit (2026-12-13)
  + Assigner: Ping Identity. Published Dec 2, 2026, 8:48:10 PM, updated Dec 17, 2026, 8:13:41 PM.

## https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-145859
entries 2026-12-02/shibboleth-sp-opensaml-c-critical-forged-session-flaw-in-the · +1/−1 lines since 2026-12-13T1406Z-audit (2026-12-13)
  + Assigner: mitre. Published Dec 6, 2026, 8:07:04 AM, updated Dec 17, 2026, 7:02:54 PM.

## https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-152097
entries 2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path · +1/−1 lines since 2026-12-17T0355Z-intel (2026-12-17)
  + Assigner: fortinet. Published Dec 9, 2026, 9:58:39 PM, updated Dec 17, 2026, 4:55:49 AM.

## https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-155649
entries 2026-12-16/trellix-hx-console-10-0-5-three-unauthenticated-critical · +1/−1 lines since 2026-12-16T0355Z-intel (2026-12-16)
  + EPSS: <n>. Exploited since Dec 16, 2026, 12:00:00 AM.

## https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-155652
entries 2026-12-16/trellix-hx-console-10-0-5-three-unauthenticated-critical · +1/−1 lines since 2026-12-16T0355Z-intel (2026-12-16)
  + EPSS: <n>. Exploited since Dec 16, 2026, 12:00:00 AM.

## https://github.com/jburgess-r7/zimbra-vulnerability-tracker/blob/main/vulnerabilities/CVE-2026-50054.md
entries 2026-12-02/zimbra-collaboration-suite-rapid7-pocs-for-nine-flaws · +1/−1 lines since 2026-12-17T0355Z-intel (2026-12-17)
  + The [Zimbra advisory](https://wiki.zimbra.com/wiki/Zimbra_Security_Advisories) maps the 10.1.20 mailbox-delegation fix to this CVE. The account-handler change blocks the reported `GrantRightsRequest` path before ACE cons

## https://github.com/jburgess-r7/zimbra-vulnerability-tracker/blob/main/vulnerabilities/CVE-2026-93643.md
entries 2026-12-04/zimbra-onlyoffice-document-service-cve-2026-93643-and-cve · +8/−8 lines since 2026-12-17T0355Z-intel (2026-12-17)
  ! The [published CVE record](https://www.cve.org/CVERecord?id=CVE-2026-93643), updated on December 10, lists 10.1.16 through 10.1.21 as affected. The `docservice` binaries packaged with 10.1.20 and 10.1.21 are byte-identic
  + | confirmed\_vulnerable | ZCS 10.1.16 and 10.1.20 Network Edition; vendor-upgraded 10.1.22 and 10.1.23 with a zimbra-writable converter directory; OnlyOffice 7.2.1 build 0; x86-64 |
  + | affected\_versions | ZCS 10.1.16 through 10.1.23; the demonstrated loader route on 10.1.21 through 10.1.23 requires writable converter files, which extended permission repair can restore |
  + The `/opt/zimbra/[c-hj-ot-z]*` expansion includes `onlyoffice`. After that repair, the original library destination is writable again and the unchanged DownloadAs path can reach it. Both public-document-to-root operators
  + | confirmed_vulnerable | ZCS 10.1.16 and 10.1.20 Network Edition; vendor-upgraded 10.1.22 and 10.1.23 with a zimbra-writable converter directory; OnlyOffice 7.2.1 build 0; x86-64 |
  + | affected_versions | ZCS 10.1.16 through 10.1.23; the demonstrated loader route on 10.1.21 through 10.1.23 requires writable converter files, which extended permission repair can restore |
  + An August 17, 2026 capture of the cookie-free PoC returned this command result through public HTTPS:
  + The August 17, 2026 ordinary-account capture contains these relevant lines:

## https://github.com/jburgess-r7/zimbra-vulnerability-tracker/blob/main/vulnerabilities/CVE-2026-93646.md
entries 2026-12-04/zimbra-onlyoffice-document-service-cve-2026-93643-and-cve · +2/−2 lines since 2026-12-17T0355Z-intel (2026-12-17)
  + The packaged DocService authorization code is byte-identical between the compared 10.1.20 and 10.1.21 packages. The [DownloadAs package comparison](https://github.com/jburgess-r7/zimbra-vulnerability-tracker/blob/main/vu
  + ZCS 10.1.21 adds an explicit case-insensitive proxy block before the catch-all OnlyOffice route. ZCS 10.1.22 and 10.1.23 retain the same proxy configuration:

## https://github.com/vmware/vcf-security-and-compliance-guidelines/blob/main/security-advisories/vmsa-2026-0011/README.md
entries 2026-11-25/vmsa-2026-0011-vcenter-bypass-esx-io-filter-rce · +14/−11 lines since 2026-12-06T1406Z-audit (2026-12-06)
  + VMSA-2026-0012 was released on December 17, 2026, with updates for vCenter and other products. Its fixed vCenter versions also contain the fixes from this advisory. The ESX vulnerability in VMSA-2026-0012 was resolved in
  + This document reflects VMSA-2026-0011, the initial advisory, published November 24, 2026. On December 17, 2026, we updated this document to point readers to VMSA-2026-0012.
  + - Avi Load Balancer: CVE-2026-123919 (insecure deserialization), CVE-2026-123920 (local privilege escalation), CVE-2026-123921 (command injection), CVE-2026-123922 (disclosure of password hashes), CVE-2026-123923 (access
  + The advisory as a whole is rated Critical. Individual scores range from 3.4 to 9.8, scored using version 3.1 of the Common Vulnerability Scoring System (CVSS). CVE-2026-123912 has two scores: 9.3 for Workstation and Fusi
  + VMSA-2026-0012 resolves additional vCenter issues, and its fixed vCenter versions also contain these fixes. See the [VMSA-2026-0012 Questions & Answers](https://brcm.tech/vmsa-2026-0012-qna).
  + Yes. ESX is affected by CVE-2026-123910, CVE-2026-123911, CVE-2026-123912, CVE-2026-123913, CVE-2026-123914, CVE-2026-123915, and CVE-2026-123916. The fixed versions are ESX 9.1.2 for 9.1.x, the ESX 9.0.2 express patch f
  + The ESX vulnerability in VMSA-2026-0012 was resolved in the same patch set as this advisory, so hosts at these fixed versions do not need another update for it. See the [VMSA-2026-0012 Questions & Answers](https://brcm.t
  + No. VCF 9.1.1 is affected by the issues in this advisory. Update to the fixed versions listed in the VMSA. The advisory notes that some issues were first addressed in older releases, and that the versions in its response
  + … 6 more added lines (read the cached page)

## https://hol.org/blog/cve-2026-126124-ivanti-itsm-rce
entries 2026-12-13/cve-2026-126124-ivanti-it-service-management-unauthenticated · +3/−3 lines since 2026-12-17T0355Z-intel (2026-12-17)
  + date_modified: "2026-12-18" # JSON-LD dateModified
  + [Scan a package freeBrowser-based advisory scorecard for npm, PyPI, and GitHub targets — no install.Open the scanner](https://hol.org/guard/scan?cve=CVE-2026-126124&source_surface=blog_bridge)
  + HOL Guard is free to install. In most cases, simply running the appropriate installer from the [Guard install page](https://hol.org/guard/install) will be sufficient, with no terminal needed. This supports macOS 13 or gr

## https://openjdk.org/groups/vulnerability/advisories/2026-11-17
entries 2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce · +4/−0 lines since 2026-12-02T1611Z-intel (2026-12-02)
  + | CVE-2026-114941 | hotspot/compiler | 7.0NHNNULLH | • | • | • |
  + | CVE-2026-114947 | security-libs/javax.net.ssl | 3.7NHNNUNLN | • | • |
  + | CVE ID | Component | CVSSv3.1Vector | 21 | 25 | 27 |
  + | CVE-2026-86144 | javafx/web | 7.5NHNRUHHH | • | • | • |

## https://previdian.com/CVE-2026-145705
entries 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · +55/−20 lines since 2026-12-17T0355Z-intel (2026-12-17)
  + Updated 18 Dec 2026
  + CVE-2026-145705 exploitation attempts over the last 10 days
  + Yes. Previdian sensors have observed 76 exploitation attempts, 10 unique attacker IPs, and 8 countries targeting CVE-2026-145705. First observed Dec 10, 2026; last observed Dec 17, 2026. Listed in CISA KEV. Also reported
  + In this newsletter, Joe talks about our new reality of AOF-based attacks, what can we do for our responders, and how to stay sane.
  + Ravie LakshmananDec 17, 2026 How much work does a hacker actually have to do these days? Less than you might think. Taking over an account can be a matter of seconds. Finding vulnerable servers has become a numbers game.
  + 76
  + 10
  + CH · CN · DE · FI · IN · KR · SG · US
  + … 47 more added lines (read the cached page)

## https://redis.io/blog/security-incident-redis-development-systems-122026/
entries 2026-12-17/redis-development-systems-compromised-secret-dumping-github · +16/−2 lines since 2026-12-17T0355Z-intel (2026-12-17)
  + *Last updated: December 17, 2026, 23:26 UTC*
  + date_modified: "2026-12-17" # JSON-LD dateModified
  + We have completed our review of Redis software releases. The attacker did not modify, replace, or publish any Redis software. This covers Redis Open Source, Redis Software (Redis Enterprise), Redis Cloud, Redis modules, 
  + - **Redis Software (Redis Enterprise).** As noted in a prior update, the attacker's access to storage we use to distribute Redis Software was limited to reading a small number of existing artifacts. The audit records for
  + - **Redis Cloud.** We deployed no Redis Cloud release during the incident, and we found no attacker access to the systems that run customer databases. No production database was affected and no service was interrupted.
  + - **Redis modules.** The malicious workflows the attacker added to the public Redis Search, RedisJSON, and Redis Time Series repositories never ran: GitHub held them for approval and none were approved. Every file writte
  + - **Container images.** We reviewed Docker Hub activity for the redis and redislabs organizations and found no attacker activity.
  + - **Client libraries.** None of the official Redis client libraries were affected.
  + … 8 more added lines (read the cached page)

## https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-asaftd-authbypass-h79qD82x
entries 2026-12-17/cisco-asa-and-ftd-cve-2026-131524-vpn-web-server-heap · +10/−4 lines since 2026-12-17T0355Z-intel (2026-12-17)
  + - ## Vulnerable Products These vulnerabilities affect Cisco devices if they are running a vulnerable release of Cisco Secure Firewall ASA Software, Cisco Secure FTD Software, or Cisco Secure Access that is configured for
  + ### Determine the SSL Remote Access VPN Configuration If the running configuration contains the **webvpn** keyword and remote access SSL VPN is enabled on at least one interface, the configuration is potentially vulnerab
  + - If **any** tunnel group lists only **aaa** on this line (such as **authentication aaa**), the device is affected by this vulnerability.
  + 2. If that section includes **scep-enrollment enable** for **any** of these tunnel groups, the device is affected by this vulnerability.
  + Otherwise, the device is not affected by this vulnerability.
  ! - Version Description Section Status Date 1.1 Fixed inline Cisco Software Checker; added information about SAML and DefaultRAGroup. Vulnerable Products, Products Confirmed Not Vulnerable, Fixed Software Final 2026-DEC-17
  + ### Determine the Tunnel Group Configuration Use the command**show running-configuration all tunnel-group** on the device CLI. In the **webvpn-attributes** section of each tunnel group, including **DefaultRAGroup** and *
  + - If **all** tunnel groups include **certificate**, **multiple-certificate** or **saml** on this line (for example, **authentication certificate**, **authentication aaa certificate** or **authentication saml**), see the 
  + … 2 more added lines (read the cached page)

## https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-nginx-nov-2026-e8jska2s
entries 2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws · +14/−3 lines since 2026-12-15T0355Z-intel (2026-12-15)
  + 26.08-01 (Dec 2026)Vulnerability Management (formerly Kenna.VM) Affected 1.30.7 (Nov 2026) Webex Assistant for Meetings Affected 1.15.16 (Nov 2026) Webex Calling Affected Cloud remediated - no customer action required. W
  ! - Version Description Section Status Date 1.12 Added a fixed release to Catalyst Center. Added affected version information for Unified Contact Center Enterprise Cloud Connect. Affected Products Interim 2026-DEC-17 1.11 
  + | Identity Services Engine (ISE) | Only Release 3.5 is affectedCSCwx92289 | 3.5 Patch 5 (Dec 2026) |
  + | Crosswork Hierarchical Controller | Affected | 11.0.4 (Nov 2026)12.0.1 (Nov 2026) |
  + | Enterprise Network Function Virtualization Infrastructure Software | Affected | 4.18.6 (Dec 2026)26.2.2 (Dec 2026) |
  + | Unified Contact Center Enterprise Cloud Connect | 12.6(2) and earlier are not affectedCSCwx92297 | 15.0(1)SU3 (Jan 2027) |
  + [CSCwx92322](https://bst.cloudapps.cisco.com/bugsearch/bug/CSCwx92322)3.2.4 (TBD)
  + 3.3.3 (TBD)
  + … 6 more added lines (read the cached page)

## https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-oct2026-node-js-Jj3SQ19u
entries 2026-11-07/cve-2026-111497-brotli-desigo-cc-mitel-openscape-cisco-duo · +4/−0 lines since 2026-12-17T0355Z-intel (2026-12-17)
  + | Nexus 3000 Series Switches in standalone NX-OS (Guest Shell) | CSCwx56979 | Guestshell 4.9 or the following fixed NX-OS Software releases:10.3.11 (Dec 2026)10.4.9 (Feb 2027)10.5.7 (Dec 2026)10.6.5 (Jan 2027)10.7.1 (Dec
  + | Nexus 9000 Series Switches in standalone NX-OS (Guest Shell) | CSCwx56979 | Guestshell 4.9 or the following fixed NX-OS Software releases:10.3.11 (Dec 2026)10.4.9 (Feb 2027)10.5.7 (Dec 2026)10.6.5 (Jan 2027)10.7.1 (Dec
  + | Business Process Automation (BPA) | CSCwx48997 | 5.0 (Nov 2026)5.1 (Nov 2026) |
  + | Collaboration Endpoints running RoomOS Software (Board, Desk, and Room Series) | CSCwx44334 | RoomOS On-premises:11.41.2.326.7.4.3 RoomOS Cloud:September 2026 / 26.9.1 and later for the current generation11.41.1 and la

## https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-phpaftershell-nov-2026-kT9pL4Xe
entries 2026-11-20/php-8-5-13-release-fpm-request-smuggling-session-flaws · +2/−0 lines since 2026-12-06T1406Z-audit (2026-12-06)
  + | Duo Access Gateway | Affected | 3.3.0Duo Access Gateway - Release Notes |
  + | Ultra-Reliable Wireless Backhaul (URWB)Unified Industrial Wireless Software | CSCwx94501 | 26.2.1b (Dec 2026)27.1.1 (Mar 2027) |

## https://security-tracker.debian.org/tracker/CVE-2026-114938
entries 2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce · +9/−0 lines since 2026-12-06T0355Z-intel (2026-12-06)
  + | openjdk-17 (PTS) | bookworm | 17.0.19+10-1~deb12u2 | vulnerable |
  + | bookworm (security) | 17.0.21.1+2-1~deb12u1 | fixed |
  + | openjdk-21 (PTS) | trixie | 21.0.13+9-1~deb13u2 | vulnerable |
  + | trixie (security) | 21.0.13.1+2-1~deb13u1 | fixed |
  + | openjdk-25 (PTS) | trixie | 25.0.5+8-1~deb13u1 | vulnerable |
  + | trixie (security) | 25.0.5.1+2-1~deb13u1 | fixed |
  + | openjdk-17 | source | bookworm | 17.0.21.1+2-1~deb12u1 | DLA-4917-1 |
  + | openjdk-21 | source | trixie | 21.0.13.1+2-1~deb13u1 | DSA-6639-1 |
  + … 1 more added lines (read the cached page)

## https://security-tracker.debian.org/tracker/CVE-2026-99362
entries 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root · +3/−2 lines since 2026-12-17T0355Z-intel (2026-12-17)
  + | | forky, sid | 7.3.9-1 | fixed |
  + | linux-6.12 (PTS) | bookworm (security) | 6.12.121-1~deb12u1 | fixed |
  + | linux-6.12 | source | bookworm | 6.12.117-1~deb12u1 | DLA-4927-1 |

## https://trust.barracuda.com/security/cve-2026-151754
entries 2026-12-17/cve-2026-151754-barracuda-email-security-gateway · +4/−0 lines since 2026-12-17T0355Z-intel (2026-12-17)
  + | Email Security Gateway (ESG) | 9.1.x and earlier | Yes | No patch will be released. Upgrade to firmware version 9.4.0.033. |
  + | Email Security Gateway (ESG) | 9.4.x | Yes | BNSF-40690 |
  + | Email Security Gateway (ESG) | 9.3.x | Yes | BNSF-40690 |
  + | Email Security Gateway (ESG) | 9.2.x | Yes | BNSF-40690 |

## https://ubuntu.com/security/CVE-2026-114938
entries 2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce · +7/−0 lines since 2026-12-17T0355Z-intel (2026-12-17)
  + | openjdk-17 | 26.10 stonking | Fixed in 17.0.21.1+2-1~26.10.1 |
  + | openjdk-17-crac | 26.10 stonking | Fixed in 17.0.21.1+2-0ubuntu1~26.10.1 |
  + | openjdk-21 | 26.10 stonking | Fixed in 21.0.13.1+2-1~26.10.1 |
  + | openjdk-21-crac | 26.10 stonking | Fixed in 21.0.13.1+2-0ubuntu1~26.10.1 |
  + | openjdk-25 | 26.10 stonking | Fixed in 25.0.5.1+2-1~26.10.1 |
  + | openjdk-25-crac | 26.10 stonking | Fixed in 25.0.5.1+2-0ubuntu1~26.10.1 |
  + | openjdk-27 | 26.10 stonking | Fixed in 27.0.1.1+4-1~26.10.1 |

## https://ubuntu.com/security/CVE-2026-99362
entries 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root · +2/−2 lines since 2026-12-17T0355Z-intel (2026-12-17)
  + Last updated 17 December 2026
  + | linux-realtime | 26.10 stonking | Vulnerable work in progress in 7.3.0-23.23.1 |

## https://unit42.paloaltonetworks.com/nemesiis-cve-2026-142748/
entries 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · +12/−1 lines since 2026-12-15T0355Z-intel (2026-12-15)
  ! *Updated Dec. 17, 2026 at 11:50 a.m. PT to add information about the release of Autonomous Playbook by the Cortex Research Team in the product coverage section.*
  + date_modified: "2026-12-17" # meta article:modified_time
  + Additionally, The Cortex Research Team has released an Autonomous Playbook for NemesIIS that runs on alerts raised from the IIS worker process (w3wp.exe). The playbook analyzes the exploit request and checks the server’s
  + When it confirms a compromise, the playbook removes the attacker’s foothold automatically. It terminates malicious processes, removes persistence, blocks payloads and command-and-control (C2) addresses and recycles the a
  + | IPv4 | 168.144.137[.]247 | Exploit source |
  + | IPv4 | 198.211.104[.]54 | Payload host and encryptor communication; also an exploit source |
  + | URL | hxxp://198.211.104[.]54/data[.]js | Referenced in exploit requests |
  + | .NET module | single_any | In-memory loader |
  + … 4 more added lines (read the cached page)

## https://watchtowr.com/intelligence/active-exploitation-insights-from-nemesiis-cve-2026-142748/
entries 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · +4/−5 lines since 2026-12-17T0355Z-intel (2026-12-17)
  + NemesIIS (CVE-2026-142748) is a pre-authentication, logic-only remote code execution vulnerability in Microsoft IIS and ASP.NET, exploitable in a single, unauthenticated HTTP GET request.
  + - **A compiler injection.** When ASP.NET generates debug source for a page, it writes the file path into the VB.NET output *unescaped*. Because VB accepts curly quotes (`“` `”`) and Unicode separators (e.g. line `U+2028`
  + If the HTTP response returns carrying a `X-Marker: hackedhacked` header, the attacker’s code has successfully executed, and the bug is proven.
  + NemesIIS doesn’t fire blindly, a few things about the target path have to line up, and attackers must get them correct from an outside, blind perspective. This makes mass exploitation noisy and inefficient. It does not m

## https://watchtowr.com/intelligence/nemesiis-microsoft-iis-remote-code-execution-cve-2026-142748/
entries 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · +3/−3 lines since 2026-12-13T1406Z-audit (2026-12-13)
  + date_modified: "2026-12-17" # JSON-LD dateModified
  + Security teams should deal with internet-facing IIS servers that host ASP.NET applications first, since an attack needs only network access and no privileges. Servers that cannot patch or update immediately should apply 
  + Install the .NET Framework update that brings each server to the fixed version listed for its branch, then restart the server. Patching is the permanent fix. Microsoft has published Azure WAF custom rules as an interim m

## https://wiki.zimbra.com/wiki/Zimbra_Security_Advisories
entries 2026-08-20/cve-2026-73570-zimbra-snmp-command-injection-exploited · +61/−1 lines since 2026-12-07T0356Z-intel (2026-12-07)
  + | | Fixed a local privilege escalation vulnerability by restricting sudo permissions for the zmunbound utility. | [CVE-2026-93640](https://nvd.nist.gov/vuln/detail/CVE-2026-93640) | TBD | - | 10.1.23 | Jonah Burgess (Rap
  + | | Addressed an authorization bypass in mailbox delegation by decommissioning the legacy GrantPermissionRequest and RevokePermissionRequest SOAP handlers. | [CVE-2026-137843](https://nvd.nist.gov/vuln/detail/CVE-2026-13
  + | | Addressed a reflected XSS vulnerability on the login page via the zrememberme GET parameter by properly sanitizing user-controlled input. | [CVE-2026-93638](https://nvd.nist.gov/vuln/detail/CVE-2026-93638) | TBD | - 
  + | | Fixed a command injection vulnerability in the zmauditswatch component that could allow unauthorized system command execution when zimbra\_additional\_logging is enabled. | TBD | TBD | - | 10.1.23 | 2rpang Tom Lancas
  + | | Fixed an authenticated remote code execution (RCE) vulnerability in the Admin SOAP API by implementing strict validation for the zimbraMtaMyNetworks attribute. | TBD | TBD | - | 10.1.23 | Anh Nguyen |
  + | | Fixed an authenticated remote code execution (RCE) vulnerability by properly escaping the zimbraSpamSubjectTag attribute during configuration generation. | TBD | TBD | - | 10.1.23 | Anh Nguyen |
  + | | Fixed a security issue where external virtual accounts could bypass restrictions to send emails and incorrectly store them in the Sent folder of internal users by modifying SOAP requests. Server-side validation now e
  + | | Addressed multiple security vulnerabilities in the bundled PHP package (zimbra-php) by upgrading it to version 8.3.37. | [CVE-2026-109618](https://nvd.nist.gov/vuln/detail/CVE-2026-109618) [CVE-2026-109619](https://n
  + … 53 more added lines (read the cached page)

## https://www.lupovis.io/blog/vcenter-cve-2026-123903-exploitation-before-kev
entries 2026-11-25/vmsa-2026-0011-vcenter-bypass-esx-io-filter-rce · +28/−4 lines since 2026-12-17T0355Z-intel (2026-12-17)
  ! description: "Updated 17 December: a new operator used CVE-2026-123903 on our sensors to create a VW Admin administrator, cleaned up after itself and tested for a honeypot. First exploit packet 27 November, 18 days befor
  ! **Update, 17 December 2026, 10:00 UTC.** A new operator ran the full chain this morning under a third naming scheme, `VW Admin` and `vwsrp`, deleted its throwaway accounts, and finished with what looks like a test for a 
  ! **Update, 16 December 2026, 17:30 UTC.** This afternoon the attempts stopped being first steps. Between 12:35 and 14:20 UTC four sources got past the bind on our sensors and used the administrator session it left behind:
  + date_modified: "2026-12-17" # JSON-LD dateModified
  + Explore the attacker activity behind this research in the Lupovis Insights platform.
  + - **08:58 to 09:02**: DCE/RPC on 2012, binding in turn to the `vmdir`, `vmdirftp`, `vmdirdbcp` and `srp_verifier` interfaces: the same internal interfaces the CVE-2026-123890 chain uses, and the one that copies the direc
  + Nothing an attacker wants is behind a wrong password or an anonymous bind. Their only value is the reply: a real vmdir rejects the first, and what it allows an anonymous client is narrow and well known. An operator who h
  + First published 16 December 2026, updated the same day at 17:30 UTC with the full chain seen that afternoon, and on 17 December with a new operator. We will update this post as CVE-2026-123903 activity on our sensors cha
  + … 20 more added lines (read the cached page)

## https://www.microsoft.com/en-us/security/blog/2026/09/30/unauthenticated-command-injection-on-internet-facing-mail-servers-tracking-cve-2026-73570/
entries 2026-08-20/cve-2026-73570-zimbra-snmp-command-injection-exploited · +25/−0 lines since 2026-12-17T0355Z-intel (2026-12-17)
  + | Initial Access | Exploitation of an unauthenticated command-injection vulnerability in a Zimbra service-monitoring component (CVE-2026-73570), enabling remote command execution without credentials. | Microsoft Defender
  + | Persistence | Write access is granted to a Zimbra web-application directory, and a base64/gzip-encoded payload is decoded directly into a .jsp file inside it. | Microsoft Defender for EndpointExploit:Linux/SnmpTrapJspD
  + | Privilege Escalation | A symbolic link is created into the system’s PAM configuration directory (/etc/pam.d/) in conjunction with the Zimbra mailbox process (zmmailboxd). | Microsoft Defender for EndpointHackTool:Linux
  + | Execution | T1059.004 Command and Scripting Interpreter: Unix Shell | perl to dash or bash; de.sh, agent2.sh, and aliyun_update.tar.gz piped into a shell. |
  + | Privilege Escalation | T1068 Exploitation for Privilege Escalation | GitHub LPE toolkit staged as .lpe_core in tmpfs; quarantined as Looptik. |
  + | mexico-cashpay-test.s3.dualstack.mx-central-1.amazonaws[.]com/pakistan/2026/aliyun_update.tar.gz | S3-hosted URL | Tarball dropper; confirmed executed on one host, retried elsewhere |
  + | github[.]com/<redacted>/lpe-toolkit | Public GitHub release | Legitimate public tool repurposed as an attacker privilege-escalation payload |
  + | Command and Control | Backdoor components communicate over web-based channels disguised as mail-server traffic on dynamically-resolved domains, with a follow-on stage using separate infrastructure. | Microsoft Defender
  + … 17 more added lines (read the cached page)

## https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0010
entries 2026-11-07/cve-2026-111497-brotli-desigo-cc-mitel-openscape-cisco-duo · +11/−3 lines since 2026-12-02T1611Z-intel (2026-12-02)
  + Last Updated: 2026-12-17
  + Revision: 8.0
  + | OpenScape WLAN Phone | Not Affected | | |
  ! | 8.0 | 2026-12-17 | Updated product status information for OpenScape WLAN Phone. |
  + | MiVoice Business 1 | Affected | 10.6.0.7 and earlier | Planned update, see KB article: KB000129034 MXeIII, CXII and AX are not affected. |
  + | MiVoice Business Solution Virtual Instance 1 | Affected | 2.1.0.9 and earlier | Planned update, see KB article: KB000129034 |
  + | OpenScape Xpert 1 | Affected | V9 R0.2.0 and earlier | Planned update |
  + | OpenScape SESAP | Affected | V2 R1.1.9 and earlier | Planned update for V2 R1.1.10. Workaround available, see KB article: KB000129034 |
  + … 3 more added lines (read the cached page)

## https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0014
entries 2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce · +21/−19 lines since 2026-12-02T1611Z-intel (2026-12-02)
  + Last Updated: 2026-12-17
  + Revision: 3.0
  + | MiVoice Business | Not Affected | | |
  + | MiVoice MX-ONE | Affected | 8.x | Planned update for version 8.3 |
  + | OpenScape 4000 | Affected | V11R1.x and V11R2.x | Update to Hotfix: V11R1.26.6 or V11R2.14.1 |
  + | Mitel Business Analytics | Not Affected | | |
  + | Mitel Business CTI and Meta Directory | Not Affected | | |
  + | Mitel Virtual Reception | Affected | 9.3 - 9.4 SP1 | See KB article: KB000129314 |
  + … 13 more added lines (read the cached page)

## https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015
entries 2026-12-04/mitel-misa-2026-0015-micollab-and-mivb-svi-vulnerabilities · +52/−11 lines since 2026-12-11T0355Z-intel (2026-12-11)
  + Last Updated: 2026-12-17
  + Revision: 3.0
  + Mitel has become aware that vulnerabilities affecting Mitel MiCollab and MiVoice Business Solution Virtual Instance (MiVB SVI) are being actively exploited. Mitel has released security updates, which address the vulnerab
  + Partners and customers with MiCollab and MiVB SVI systems, particularly for systems accessible from untrusted networks, should upgrade to the available solutions and review the additional hardening measures to reduce exp
  + Mitel continues security testing and analysis of MiCollab, and issues identified through this work will be addressed with further security updates as appropriate. The additional hardening measures provided with MiCollab 
  + Mitel has confirmed active exploitation of CVE-2026-146888, CVE-2026-146879, CVE-2026-146868, CVE-2026-146859, CVE-2026-146857, CVE-2026-155117, CVE-2026-155111 and CVE-2026-155112. The remaining vulnerabilities were ide
  + An arbitrary file upload vulnerability, CVE-2026-146868, has been identified in the MiCollab Client Service component of Mitel MiCollab and MiVoice Business Solution Virtual Instance (MiVB SVI), which, if successfully ex
  + A command injection vulnerability, CVE-2026-155121, has been identified in the NuPoint Unified Messaging (NPM) component of Mitel MiCollab, which, if successfully exploited, could allow an unauthenticated attacker to exe
  + … 44 more added lines (read the cached page)

## https://www.rapid7.com/blog/post/ve-calendar-forgery-and-stored-xss-in-zimbra-part-2
entries 2026-12-02/zimbra-collaboration-suite-rapid7-pocs-for-nine-flaws · +16/−10 lines since 2026-12-14T0355Z-intel (2026-12-14)
  + date_modified: "2026-12-17" # JSON-LD dateModified
  + | [CVE-2026-93627](https://nvd.nist.gov/vuln/detail/CVE-2026-93627) | Meeting cancellation and modification | [5.3 Medium](https://www.first.org/cvss/calculator/3.1#CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:L/A:N) | No publ
  + | [CVE-2026-93628](https://nvd.nist.gov/vuln/detail/CVE-2026-93628) | RSVP status forgery | [5.3 Medium](https://www.first.org/cvss/calculator/3.1#CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:L/A:N) | No public fix as of 10.1.
  + | [CVE-2026-93629](https://nvd.nist.gov/vuln/detail/CVE-2026-93629) | Phantom meeting injection | [5.3 Medium](https://www.first.org/cvss/calculator/3.1#CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:L/A:N) | No public fix as of
  + | [CVE-2026-93648](https://nvd.nist.gov/vuln/detail/CVE-2026-93648) | Organizer Scheduler stored XSS | [9.3 Critical](https://www.first.org/cvss/calculator/3.1#CVSS:3.1/AV:N/AC:L/PR:N/UI:R/S:C/C:H/I:H/A:N) | ZCS 10.1.23 
  + | [CVE-2026-137843](https://github.com/jburgess-r7/zimbra-vulnerability-tracker/blob/main/vulnerabilities/CVE-2026-137843.md) | Legacy GrantPermission bypass | [8.1 High](https://www.first.org/cvss/calculator/3.1#CVSS:3.
  + The [patch](https://github.com/jburgess-r7/zimbra-vulnerability-tracker/blob/main/vulnerabilities/CVE-2026-93648.md#patch-analysis-and-mitigations) in ZCS 10.1.23 HTML-encodes the organizer address before expanding the S
  + The [patch](https://github.com/jburgess-r7/zimbra-vulnerability-tracker/blob/main/vulnerabilities/CVE-2026-50054.md#patch-diffing) in ZCS 10.1.20 blocks the original GrantRightsRequest path. ZCS 10.1.23 fixes the separat
  + … 8 more added lines (read the cached page)

## https://www.tenable.com/blog/cve-2026-105519-frequently-asked-questions-about-microsoft-iis-zero-day-vulnerability-patched
entries 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw · +2/−0 lines since 2026-12-17T0355Z-intel (2026-12-17)
  + | Has Tenable released product coverage? | Yes. Tenable has released Nessus and Web App Scanning plugins. See the CVE-2026-105519 plugins page for the full list. | December 15, 2026 |
  + | Has Tenable Research classified it in Vulnerability Watch? | Yes, as a Vulnerability of Interest. | December 10, 2026 |

## https://www.tenable.com/blog/oracle24shell-cve-2026-127507-frequently-asked-questions-about-remote-code-execution
entries 2026-12-16/oracle-december-2026-critical-security-patch-update-27-cves · +3/−0 lines since 2026-12-17T0355Z-intel (2026-12-17)
  + | Is a patch available? | Yes. Oracle’s December Critical Security Patch Update addresses CVE-2026-127507. | December 16, 2026 |
  + | Has Oracle24Shell been exploited in the wild? | Xint says it does not know whether the flaw has been used in real-world attacks. Its public demonstration used a test server. It is not in CISA’s Known Exploited Vulnerab
  + | How has Tenable Research classified Oracle24Shell in Vulnerability Watch? | Vulnerability of Interest (VOI). | December 16, 2026 |

## https://access.redhat.com/hydra/rest/securitydata/cve/CVE-2026-99362.json
entries 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root · +9/−3 lines since 2026-12-16T0355Z-intel (2026-12-16) · no signal words
  + "advisory": "RHSA-2026:113734",
  + "cpe": "cpe:/a:redhat:openshift:4.12::el8",
  + "package": "openshift/ose-rhel-coreos-8:412.86.202612111724-0",
  + "product_name": "Red Hat OpenShift Container Platform 4.12",
  + "release_date": "2026-12-17T00:00:00Z"
  + "advisory": "RHSA-2026:113726",
  + "cpe": "cpe:/a:redhat:openshift:4.14::el9",
  + "package": "openshift/ose-rhel-coreos-9:414.92.202612121047-0",
  + … 1 more added lines (read the cached page)

## https://certvde.com/en/advisories/VDE-2026-008/
entries 2026-08-02/phoenix-contact-charx-sec-3xxx-unauth-root-no-firmware-yet · +4/−0 lines since 2026-12-07T0356Z-intel (2026-12-07) · no signal words
  + | 1139022 | CHARX SEC-3000 | Firmware <FW 1.9.1 |
  + | 1139018 | CHARX SEC-3050 | Firmware <FW 1.9.1 |
  + | 1139012 | CHARX SEC-3100 | Firmware <FW 1.9.1 |
  + | 1138965 | CHARX SEC-3150 | Firmware <FW 1.9.1 |

## https://euvd.enisa.europa.eu/vulnerability/CVE-2026-73570
entries 2026-08-20/cve-2026-73570-zimbra-snmp-command-injection-exploited · +15/−36 lines since 2026-12-12T0356Z-intel (2026-12-12) · no signal words
  + [](https://euvd.enisa.europa.eu/homepage)
  + [Full vulnerability list](https://euvd.enisa.europa.eu/search)
  + Search vulnerabilities by ID Search vulnerabilities by ID
  + Search vulnerabilities by text Search vulnerabilities by text
  + [](https://csirtsnetwork.eu/)
  + [](https://www.enisa.europa.eu/topics/vulnerability-disclosure)
  + [](https://ciras.enisa.europa.eu/)
  + [About](https://euvd.enisa.europa.eu/about)[FAQ](https://euvd.enisa.europa.eu/faq)[API](https://euvd.enisa.europa.eu/apidoc)[Legal Notice](https://enisa.europa.eu/about-enisa/legal-notice/legal-notice)[Data Protection](h
  + … 7 more added lines (read the cached page)

## https://github.com/ConnectWise-Advisories/Disclosures/tree/main/CVE-2026-127063
entries 2026-11-12/screenconnect-sckit-toolkit-pushed-to-hundreds-of-endpoints · +1/−0 lines since 2026-12-17T0355Z-intel (2026-12-17) · no signal words
  + | Name | Name | Last commit message | Last commit date |

## https://github.com/alibaba/fastjson2/wiki/Security-Advisory:-Remote-Code-Execution-in-fastjson-1.2.68%E2%80%931.2.83
entries 2026-07-27/cve-2026-16723-fastjson-1x-spring-boot-fat-jar-rce-no-patch · +6/−0 lines since 2026-12-17T0355Z-intel (2026-12-17) · no signal words
  + | P0 | Upgrade to fastjson 1.2.84 | Fixes this vulnerability: com.alibaba:fastjson:1.2.84 (release notes) |
  + | P0 | Or enable SafeMode | -Dfastjson.parser.safeMode=true, or ParserConfig.getGlobalInstance().setSafeMode(true), or set in fastjson.properties |
  + | P0 | Or switch to a noneautotype build | Maven example: com.alibaba:fastjson:1.2.83_noneautotype |
  + | P0 | 升级至 fastjson 1.2.84 | 修复此漏洞：com.alibaba:fastjson:1.2.84（release notes） |
  + | P0 | 或启用 SafeMode | -Dfastjson.parser.safeMode=true，或 ParserConfig.getGlobalInstance().setSafeMode(true)，或在 fastjson.properties 中设置 |
  + | P0 | 或切换 noneautotype 版本 | Maven 坐标示例：com.alibaba:fastjson:1.2.83_noneautotype |

## https://github.com/guiimoraes/CVE-2025-15467
entries 2026-07-29/cve-2025-15467-siemens-desigo-cc-cms-overflow-v7-unfixed · +1/−0 lines since 2026-12-17T0355Z-intel (2026-12-17) · no signal words
  + | Name | Name | Last commit message | Last commit date |

## https://github.com/mandiant/Vulnerability-Disclosures/blob/master/2026/MNDT-2026-0048.md
entries 2026-11-19/idunno-anticsrf-cve-2026-131914-exploited-no-patch-w3wp-rce · +3/−0 lines since 2026-12-07T0356Z-intel (2026-12-07) · no signal words
  + | Idunno.AntiCsrf.dll (0.9.1.0 Official 2008 Release Build) | 69,632 | dba68f9a091242b70b31f12caf90fdf3 | 61c3b6250dd83b2ab018d01975b9123e09c0843f | da1efcfed182597ee946a9ef2895dfdfeab2bdff16855aeef01656d8158ead06 |
  + | Idunno.AntiCsrf.dll (Rebuild of CodePlex 0.9.1 Beta Source, Release) | 69,632 | 6160ca8df91abd964c93ea98216e81f9 | b594518539e2947fceb37befeab417ed30f9b600 | c5c994891783453ae85f3ef8efb48592b7c560aeb56f531ee9ea57365182
  + | Idunno.AntiCsrf.dll (Rebuild of CodePlex 0.9.1 Beta Source, Debug) | 70,144 | 48acb50c210ede14de69efaf035465ff | 5f7b617e39cfc6aec0e49b8ba9a63b36ca7ea36a | aa7bbad4a7ebc38519955ac65517716569508ee4f61fc2f1276086940501e9

## https://github.com/sfewer-r7/CVE-2026-123007
entries 2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws · +1/−0 lines since 2026-12-17T0355Z-intel (2026-12-17) · no signal words
  + | Name | Name | Last commit message | Last commit date |

## https://huntback.io/blog/zimbra-cve-2026-73570-botnet-kit-13231-mail-servers
entries 2026-08-20/cve-2026-73570-zimbra-snmp-command-injection-exploited · +16/−1 lines since 2026-12-17T0355Z-intel (2026-12-17) · no signal words
  + | /bins/1 | x86_64 | 512,728 |
  + | Collect | refill/cand_<port>.txt | One candidate list per product. cand_25.txt, the mail list, holds 13,231 addresses, every one on port 25 |
  + | Filter | refill/refill_queue.py | Drops the botnet's own 17 servers (infra.txt), the 4,027 addresses in roster_ips.txt, and anything already in an earlier batch |
  + | Command and Scripting Interpreter: Unix Shell | T1059.004 | The delivered command and the landing scripts A and i |
  + | Masquerading: Match Legitimate Name or Location | T1036.005 | Miner named ksoftirqd |
  + | Hide Artifacts | T1564 | Empty folder mounted over a process's /proc entry |
  + | Process Discovery | T1057 | Walk of /proc to find and kill rival malware |
  + | Proxy | T1090 | Relay binaries (c2relay) and jump servers kept apart from the download servers |
  + … 8 more added lines (read the cached page)

## https://kubiobuilder.com/security-incident-dec-5th/
entries 2026-12-07/extendthemes-plugin-vendor-feeds-poisoned-kubio-and-seven · +7/−0 lines since 2026-12-15T0355Z-intel (2026-12-15) · no signal words
  + | Cookie | Duration | Description |
  + | cookielawinfo-checkbox-analytics | 11 months | This cookie is set by GDPR Cookie Consent plugin. The cookie is used to store the user consent for the cookies in the category "Analytics". |
  + | cookielawinfo-checkbox-functional | 11 months | The cookie is set by GDPR cookie consent to record the user consent for the cookies in the category "Functional". |
  + | cookielawinfo-checkbox-necessary | 11 months | This cookie is set by GDPR Cookie Consent plugin. The cookies is used to store the user consent for the cookies in the category "Necessary". |
  + | cookielawinfo-checkbox-others | 11 months | This cookie is set by GDPR Cookie Consent plugin. The cookie is used to store the user consent for the cookies in the category "Other. |
  + | cookielawinfo-checkbox-performance | 11 months | This cookie is set by GDPR Cookie Consent plugin. The cookie is used to store the user consent for the cookies in the category "Performance". |
  + | viewed_cookie_policy | 11 months | The cookie is set by the GDPR Cookie Consent plugin and is used to store whether or not user has consented to the use of cookies. It does not store any personal data. |

## https://onapsis.com/blog/proxygate-cve-2026-89103-sap-netweaver-gateway-threat-advisory/
entries 2026-11-10/sap-november-2026-cna-records-four-unauth-cvss-10-rows · +1/−0 lines since 2026-12-17T0355Z-intel (2026-12-17) · no signal words
  + | 7.22 EXT, 7.22_EX2, 7.22_EX3 | Unicode and non-Unicode | 1612 |

## https://security.paloaltonetworks.com/CVE-2026-0342
entries 2026-12-10/cve-2026-0342-palo-alto-networks-pan-os-saml-signature-flaw · +15/−0 lines since 2026-12-17T0355Z-intel (2026-12-17) · no signal words
  + | PAN-OS 12.1 | < 12.1.4-h16< 12.1.7-h16< 12.1.10-h7< 12.1.11-h1 | >= 12.1.4-h16>= 12.1.7-h16>= 12.1.10-h7>= 12.1.11-h1 |
  + | PAN-OS 11.2 | < 11.2.4-h26< 11.2.7-h26< 11.2.10-h20< 11.2.13-h7< 11.2.16-h4 | >= 11.2.4-h26>= 11.2.7-h26>= 11.2.10-h20>= 11.2.13-h7>= 11.2.16-h4 |
  + | PAN-OS 11.1 | < 11.1.4-h41< 11.1.6-h43< 11.1.7-h15< 11.1.10-h39< 11.1.13-h19< 11.1.16-h8 | >= 11.1.4-h41>= 11.1.6-h43>= 11.1.7-h15>= 11.1.10-h39>= 11.1.13-h19>= 11.1.16-h8 |
  + | PAN-OS 10.2 | < 10.2.7-h42< 10.2.10-h46< 10.2.13-h30< 10.2.16-h15< 10.2.18-h16 | >= 10.2.7-h42>= 10.2.10-h46>= 10.2.13-h30>= 10.2.16-h15>= 10.2.18-h16 |
  + | Prisma Access 12.1 | < 12.1.10-h7* | >= 12.1.10-h7* |
  + | Prisma Access 11.2 | < 11.2.7-h26* | >= 11.2.7-h26* |
  + | Prisma Access 10.2 | < 10.2.10-h46* | >= 10.2.10-h46* |
  + | PAN-OS 12.2 | 12.2.0 through 12.2.4-h* | Upgrade to 12.2.4-h5 or later. |
  + … 7 more added lines (read the cached page)

## https://security.paloaltonetworks.com/CVE-2026-114938
entries 2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce · +2/−0 lines since 2026-12-13T1406Z-audit (2026-12-13) · no signal words
  + | Idira - Privilege Threat Analytics 15.0 | All* | None* |
  + | Idira - Secure Access with an HTML5 Gateway (On-Prem) | < 15.0.3.21< 15.2.2.17 | >= 15.0.3.21>= 15.2.2.17 |

## https://security.paloaltonetworks.com/CVE-2026-123633
entries 2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws · +7/−0 lines since 2026-12-17T0355Z-intel (2026-12-17) · no signal words
  + | PAN-OS 12.1 | >= 12.1.5< 12.1.7-h15< 12.1.10-h6 | < 12.1.5>= 12.1.7-h15>= 12.1.10-h6 |
  + | PAN-OS 11.2 | >= 11.2.8< 11.2.10-h19< 11.2.13-h6< 11.2.16-h3 | < 11.2.8>= 11.2.10-h19>= 11.2.13-h6>= 11.2.16-h3 |
  + | PAN-OS 12.2 | 12.2.0 through 12.2.4-h* | Upgrade to 12.2.4-h3 or later. |
  + | PAN-OS 12.1 | 12.1.8 through 12.1.10-h* | Upgrade to 12.1.10-h6 or later. |
  + | PAN-OS 11.2 | 11.2.15 through 11.2.16-h* | Upgrade to 11.2.16-h3 or later. |
  + | PAN-OS 11.1 | 11.1.0 through 11.1.* | No action needed. |
  + | PAN-OS 10.2 | 10.2.0 through 10.2.* | No action needed. |

## https://security.paloaltonetworks.com/json/CVE-2026-0342
entries 2026-12-10/cve-2026-0342-palo-alto-networks-pan-os-saml-signature-flaw · +24/−0 lines since 2026-12-17T0355Z-intel (2026-12-17) · no signal words
  + | PAN-OS 12.2\n | 12.2.0 through 12.2.4-h*\n | Upgrade to 12.2.4-h5 or later.\n |
  + | PAN-OS 12.1\n | 12.1.11 through 12.1.11-h*\n | Upgrade to 12.1.11-h1 or later.\n |
  + | \n | 12.1.8 through 12.1.10-h*\n | Upgrade to 12.1.10-h7 or 12.1.11-h1 or later.\n |
  + | \n | 12.1.5 through 12.1.7-h*\n | Upgrade to 12.1.7-h16 or 12.1.11-h1 or later.\n |
  + | \n | 12.1.2 through 12.1.4-h*\n | Upgrade to 12.1.4-h16 or 12.1.11-h1 or later.\n |
  + | PAN-OS 11.2\n | 11.2.15 through 11.2.16-h*\n | Upgrade to 11.2.16-h4 or later.\n |
  + | \n | 11.2.11 through 11.2.13-h*\n | Upgrade to 11.2.13-h7 or 11.2.16-h4 or later.\n |
  + | \n | 11.2.8 through 11.2.10-h*\n | Upgrade to 11.2.10-h20 or 11.2.16-h4 or later.\n |
  + … 16 more added lines (read the cached page)

## https://socradar.io/blog/global-nemesiis-campaign-cve-2026-142748/
entries 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · +3/−0 lines since 2026-12-17T0355Z-intel (2026-12-17) · no signal words
  + | HTTP header | X-Marker: zn[a-z0-9]{8} or zc[a-z0-9]{8} | Marker returned by injected code |
  + | HTTP path | /a.aspx, /cache_y3rso1.aspx, /ui/resources/vcshell.jsp | Loader routes; vCenter JSP shell |
  + | File (host) | C:\Windows\Temp\cs_sync.exe, cs.out, cs.err, deliver.out, srv.bin, px.txt, zcs.exe, recon2.bat, zc*.txt, zcj_sam.hiv, zcj_sys.hiv | chisel client, lateral-delivery output, staging and hive copies |

## https://unit42.paloaltonetworks.com/cve-2026-123633-nginx-http2-vulnerability/
entries 2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws · +1/−0 lines since 2026-12-17T0355Z-intel (2026-12-17) · no signal words
  + | Connection pressure with request-time DNS | NGINX logged "16 worker_connections are not enough, reusing connections" at warn level during the ASan test. | Correlate the warning with resolver traffic and connection pres

## https://unit42.paloaltonetworks.com/fortimanager-cve-2024-47575-peerstitch-malware/
entries 2026-10-16/peerstitch-fortigate-implant-cve-2025-61624-fortimanager · +13/−0 lines since 2026-12-14T0355Z-intel (2026-12-14) · no signal words
  + | Volatile memory | 16 KB RWX mmap region | Inspect memory maps (/proc/<pid>/maps) of /bin/miglogd and /bin/iked for anonymous 16,384-byte regions with rwxp permissions |
  + | System calls | Cross-PID /proc/mem access | Audit kernel syscall telemetry for open() and write() operations targeting /proc/<pid>/mem between miglogd and iked |
  + | IP address | 23.240.77[.]233 | Hosting installer and PEERSTITCH malware |
  + | IP address | 47.18.167[.]159 | Hosting installer and PEERSTITCH malware |
  + | IP address | 45.32.41[.]202 | Rogue FortiGate IP added to FortiManager |
  + | IP address | 198.199.122[.]22 | Rogue FortiGate IP added to FortiManager |
  + | URL | hxxp[:]//23.240.77[.]233:8085/pM.js | Hosting PEERSTITCH stager |
  + | URL | hxxp[:]//47.18.167[.]159:8085/pM.js | Hosting PEERSTITCH stager |
  + … 5 more added lines (read the cached page)

## https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/
entries 2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack · +4/−1 lines since 2026-12-17T0355Z-intel (2026-12-17) · no signal words
  + *
  + [Apps](https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/ "Apps")
  + My Apps
  + - You will have the option to use My apps once you login.

## https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/dsa-2025-03-01/
entries 2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack · +1/−3 lines since 2026-12-17T0355Z-intel (2026-12-17) · no signal words
  + - [Apps](https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/dsa-2025-03-01/ "Apps")

## https://www.elastic.co/security-labs/threat-command/command-injection-zimbra-cve-2026-73570
entries 2026-08-20/cve-2026-73570-zimbra-snmp-command-injection-exploited · +3/−0 lines since 2026-12-13T1406Z-audit (2026-12-13) · no signal words
  + | Delivery | Postfix | Malformed RCPT TO logged to /var/log/zimbra.log. |
  + | Execution | Perl dosnmp | Backticks pass $args{SERVICE} to /bin/sh. |
  + | Impact | zimbra user | Code execution, identity access. |

## https://www.rapid7.com/blog/post/etr-cve-2026-123903-critical-vmware-directory-service-authentication-bypass-affects-vcenter
entries 2026-11-25/vmsa-2026-0011-vcenter-bypass-esx-io-filter-rce · +3/−0 lines since 2026-12-16T0355Z-intel (2026-12-16) · no signal words
  + | VMware Cloud Foundation,VMware vSphere Foundation | 9.1.x.x | 9.1.2 |
  + | VMware Cloud Foundation,VMware vSphere Foundation | 9.0.x.x | 9.0.2.0300 |
  + | VMware Telco Cloud Platform | 3.0, 4.x, 5.0.x, 5.1.x,5.2 | KB463501 |

## https://www.synology.com/en-global/support/security/Synology_SA_26_20
entries 2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws · +2/−0 lines since 2026-12-10T0355Z-intel (2026-12-10) · no signal words
  + | DSM 7.2.2 | Critical | Upgrade to 7.2.2-72806-11 or above.(Upgrading to 7.3.2-86009-6 or above is recommended). |
  + | DSM 7.2.1 | Critical | Upgrade to 7.2.1-69057-14 or above.(Upgrading to 7.3.2-86009-6 or above is recommended). |

## https://www.synology.com/en-global/support/security/Synology_SA_26_21
entries 2026-11-22/synology-dsm-oauth-api-cve-2026-120382-unauth-file-write · +2/−0 lines since 2026-12-10T0355Z-intel (2026-12-10) · no signal words
  + | DSM 7.2.2 | Critical | Upgrade to 7.2.2-72806-11 or above.(Upgrading to 7.3.2-86009-6 or above is recommended). |
  + | DSM 7.2.1 | Critical | Upgrade to 7.2.1-69057-14 or above.(Upgrading to 7.3.2-86009-6 or above is recommended). |

## https://www.teamviewer.com/en/resources/trust-center/security-bulletins/tv-2026-1017/
entries 2026-12-10/cve-2026-125690-teamviewer-clients-network-code-execution · +22/−0 lines since 2026-12-17T0355Z-intel (2026-12-17) · no signal words
  + | TeamViewer Full Client | Windows, Linux, macOS | 15.84.7 | Download available |
  + | TeamViewer Host | Windows, Linux, macOS | 15.84.7 | Download available |
  + | TeamViewer QuickSupport | Windows, Linux, macOS | 15.84.7 | Download available |
  + | TeamViewer Portable | Windows | 15.84.7 | Download available |
  + | TeamViewer Windows ARM Client | Windows ARM | 15.84.7 | Download available |
  + | TeamViewer Assist AR Smartglasses | Android | 15.84.317 | Download available |
  + | TeamViewer Full Client v15.64 (Windows 7 & 8) | Windows | 15.64.12 | Download available |
  + | TeamViewer Host v15.64 (Windows 7 & 8) | Windows | 15.64.12 | Download available |
  + … 14 more added lines (read the cached page)

Gone (HTTP 404 or 410: the publisher removed or moved the page, a dead citation the quality audit repoints, so open one only when its entry's fix or exploitation status rests on it alone): https://watchtowr.com/intelligence/php-cve-2026-115560-faq/ (2026-11-20/php-8-5-13-release-fpm-request-smuggling-session-flaws)

Unreadable this fire (the snapshot keeps the last good read; open one by hand only when its entry's exploitation or fix status rests on it): https://psirt.global.sonicwall.com/vuln-detail/SNWLID-2026-0011 (fetch_source: all transports failed for https://psirt.global.sonicwall.com/vuln-detail/SNWLID-2026-0011: direct=(); trafilatura=(no readable body); jina=(reader); https://security-advisory.acronis.com/advisories/SEC-12645 (script shell); https://security-advisory.acronis.com/updates/UPD-2612-a721-d5bc (script shell)

Re-rendered (almost no line matches the last read: a new layout or reader, re-seeded, not compared; open one by hand only when its entry's fix or exploitation status rests on it): https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/dsa-2023-08-01/ (2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack); https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/dsa-2026-12-01/ (2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack)

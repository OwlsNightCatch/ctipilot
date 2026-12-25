# Your mission (S1)

Which vulnerabilities entered *confirmed* in-the-wild exploitation in-window? Which new flaws carry the imminent-exploitation profile (pre-auth RCE on an exposed edge class plus a public PoC plus verified scanning, or mechanics that force the timeline)? A flaw the regular patch cycle handles is a one-line drop. For every scheduled multi-product release in the window (Patch Tuesday, Oracle, SAP, Adobe, Fortinet, Ivanti, Cisco bundles, a CERT's multi-product bundle), which CVEs are exploited, publicly disclosed, or pre-auth network-reachable at CVSS ≥ 9.0? Each returns as an item or with a one-line drop reason, read from the vendor's own structured table (risk matrix, CSAF, update guide: for Microsoft one `msrc triage <YYYY-Mon>` prints every row at this bar, v4.115, and for Oracle one `oracle triage <YYYY-Mon>`, v4.117). Did a vendor or CERT revise an advisory a recent entry cites, or one behind an entry that still marks a CVE no-patch (replaced hotfix, new exploitation status, incomplete fix)? The revision watch at the end of your slice answers it mechanically: every cited advisory that changed since an earlier fire read it, with the lines the publisher added. Each one that moves what a defender does is an `update-of` item. Watchlisted products (the definition's § Organization watchlist duties). Shape: exploitation ground truth first (KEV, EUVD), then advisories and exploit research. Every candidate CVE pivots to the vendor advisory for component, prerequisites, affected and fixed versions, exploitation status with the named cluster, and passages.

# Slice S1 — 33 records (window 26 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row). An item marked `[covered? <term> → <entry>]` names a story that in-window entry carries (its parenthesis: whether the entry cites this publisher, and whether the item is dated after the entry's last update, v4.122): open it only when its title promises a development the entry lacks, which an uncited publisher or a later date makes likely (`coverage_lookup.py check` prints the entry), and when the term is a false match, triage it as new. A mark reading `<CVE> (older entry)` names an entry outside the coverage window that carries the CVE: news on it is most likely a development, an update record on that entry when it clears PD-11.

## advisories-ncsc-nl — NCSC-NL — Security Advisories [essential/active, essential, lookback 26 h, rss, rel A]
url https://advisories.ncsc.nl/rss/advisories
probe: new, 4 unseen in-window item(s)
  - 2026-12-24 NCSC-2026-0600 [1.00] [M/H] Kwetsbaarheden verholpen in IBM Langflow OSS <https://advisories.ncsc.nl/advisory?id=NCSC-2026-0600>
  - 2026-12-24 NCSC-2026-0599 [1.00] [M/H] Kwetsbaarheden verholpen in Apple iOS en iPadOS <https://advisories.ncsc.nl/advisory?id=NCSC-2026-0599>
  - 2026-12-24 NCSC-2026-0598 [1.00] [M/H] Kwetsbaarheden verholpen in Tanium producten <https://advisories.ncsc.nl/advisory?id=NCSC-2026-0598>
  - 2026-12-24 NCSC-2026-0597 [1.00] [H/H] kwetsbaarheden verholpen in IBM Security Verify Access en IBM Verify Identity Access <https://advisories.ncsc.nl/advisory?id=NCSC-2026-0597> [covered? ibm verify identity access → 2026-12-24/cve-2026-125351-ibm-verify-identity-access-unauthenticated (publisher not cited, dated after its last update)]
notes …orking read. | 2026-12-05 v4.67: `extract https://advisories.ncsc.nl/advisory?id=<id>` reads the advisory through its CSAF and caches it under that URL; `ncsc-nl csaf <id>` caches the same text there.

## anssi-fr — ANSSI / CERT-FR [essential/active, essential, lookback 26 h, api, rel A]
url https://www.cert.ssi.gouv.fr/ · feed https://www.cert.ssi.gouv.fr/feed/
probe: new, 2 unseen in-window item(s)
  - 2026-12-24 Vulnérabilité dans Apache Tomcat (24 décembre 2026) <https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1753/>
  - 2026-12-24 Multiples vulnérabilités dans les produits Papercut (24 décembre 2026) <https://www.cert.cyber.gouv.fr/alerte/CERTFR-2026-ALE-025/>
notes …record every fire instead of waiting for rotation (40 dated items, newest 2026-12-01). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## bsi-de — BSI Germany — CERT-Bund WID [essential/active, essential, lookback 26 h, rss, rel A]
url https://wid.cert-bund.de/content/public/securityAdvisory/rss · recipe `bsi-rss --hours 48 --feed`, probed as `bsi-rss --hours 48 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 29 unseen in-window item(s)
  - 2026-12-24 [NEU] [hoch] MongoDB Ops Manager, MCP Server und Compass: Mehrere Schwachstellen (WID-SEC-2026-5540) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5540>
  - 2026-12-24 [NEU] [hoch] Amazon Deep Java Library: Mehrere Schwachstellen ermöglichen Codeausführung (WID-SEC-2026-5539) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5539>
  - 2026-12-24 [NEU] [mittel] vllm: Schwachstellen ermöglicht Denial of Service (WID-SEC-2026-5538) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5538>
  - 2026-12-24 [NEU] [UNGEPATCHT] [mittel] Keycloak: Schwachstelle ermöglicht Umgehen von Sicherheitsvorkehrungen (WID-SEC-2026-5537) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5537> [covered? keycloak → 2026-12-19/cve-2026-127227-red-hat-keycloak-external-identity-brokering (publisher not cited, dated after its last update)]
  - 2026-12-24 [NEU] [hoch] Webmin: Mehrere Schwachstellen ermöglichen Erlangen von Administratorrechten (WID-SEC-2026-5536) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5536>
  - 2026-12-24 [NEU] [mittel] cpio: Schwachstelle ermöglicht Manipulation von Dateien (WID-SEC-2026-5535) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5535>
  - 2026-12-24 [NEU] [hoch] Citrix Systems UniconOS: Mehrere Schwachstellen (WID-SEC-2026-5534) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5534>
  - 2026-12-24 [NEU] [hoch] Uptime Kuma: Mehrere Schwachstellen (WID-SEC-2026-5533) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5533>
  - 2026-12-24 [NEU] [mittel] Microsoft Windows und Windows Server: Schwachstelle ermöglicht Umgehen von Sicherheitsvorkehrungen und Manipulation von Daten (WID-SEC-2026-5532) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5532>
  - 2026-12-24 [NEU] [mittel] DENX U-Boot: Mehrere Schwachstellen (WID-SEC-2026-5531) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5531>
  - 2026-12-24 [NEU] [mittel] MISP: Schwachstelle ermöglicht Cross-Site Scripting (WID-SEC-2026-5530) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5530>
  - 2026-12-24 [NEU] [UNGEPATCHT] [mittel] poppler: Mehrere Schwachstellen ermöglichen Cross-Site Scripting (WID-SEC-2026-5529) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5529>
  - … 17 more: `python3 tools/plan_sweep.py <run-id> --items bsi-de`
notes …ortal URL>` reads a WID-SEC advisory through its CSAF (notes, products, CVEs, references, revision history) and caches it under the portal URL entries cite; `bsi-csaf <id>` caches the same text there.

## cert-eu — CERT-EU [essential/active, essential, lookback 26 h, api, rel A]
url https://cert.europa.eu/publications/security-advisories · feed https://cert.europa.eu/publications/security-advisories-rss
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-21

## cert-pl — CERT Polska / NASK [essential/active, essential, lookback 26 h, rss, rel A]
url https://cert.pl/en/news/ · feed https://cert.pl/en/rss.xml
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-23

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
probe: new, 1 unseen in-window item(s)
  - 2026-12-24 Increased cyber threat posed by AI agents: Additional protective measures required during the holiday season <https://security-hub.ncsc.admin.ch/#/posts/13420>
notes …nd `--feed` the dashboard listing in feed shape, which the planner probes (a revised post counts from its revision). Cited posts are living pages: the revision watch reads each through its API record.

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
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-23

## paloalto-psirt — Palo Alto Networks Security Advisories [essential/active, essential, lookback 26 h, rss, rel A]
url https://security.paloaltonetworks.com/ · feed https://security.paloaltonetworks.com/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-24 PAN-SA-2026-0006 Informational Bulletin: Impact assessment of OSS CVEs in PAN-OS (Severity: INFORMATIONAL) <https://security.paloaltonetworks.com/PAN-SA-2026-0006>
notes …28 (S1): https://security.paloaltonetworks.com/json/CVE-<id> returns the advisory as CVE JSON with `exploits`, CVSS 4.0 metrics and a timestamped timeline; extract of the HTML page drops the Timeline.

## depthfirst — depthfirst.com (security research blog) [standard/active, new, lookback 26 h, rss, rel C]
url https://depthfirst.com · feed https://depthfirst.com/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-24 AdalFlow PyPI Compromise: Importing the Package Can Run a Credential Stealer <https://depthfirst.com/post/adalflow-pypi-compromise>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## esentire — eSentire (Threat Response Unit / TRU) [standard/active, new, lookback 26 h, rss, rel B]
url https://www.esentire.com/security-advisories · feed https://www.esentire.com/security-advisories/rss
probe: new, 1 unseen in-window item(s)
  - 2026-12-24 PaperCut NG/MF Zero-Day Vulnerabilities Exploited in AI-Assisted Attacks <https://www.esentire.com/security-advisories/papercut-ng-mf-zero-day-vulnerabilities-exploited-in-ai-assisted-attacks>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## mysites-guru — mySites.guru (Joomla/WordPress fleet security) [standard/active, new, lookback 26 h, rss, rel B]
url https://mysites.guru/blog/ · feed https://mysites.guru/rss.xml
probe: new, 5 unseen in-window item(s)
  - 2026-12-24 BreezingForms NG 6.1.5 fixes PHP and file access for form editors <https://mysites.guru/blog/breezingforms-ng-6-1-5-security-release/>
  - 2026-12-24 TZ Portfolio 5.1.0 Security Release: Update Your 5.0 Sites <https://mysites.guru/blog/tz-portfolio-5-1-0-security-release/>
  - 2026-12-24 Easy Frontend SEO 6.2.2.0 and 5.3.3.1 fix security flaws <https://mysites.guru/blog/easy-frontend-seo-6-2-2-0-security-release/>
  - 2026-12-24 BwPostman 4.4.0 Stops Visitors Changing or Deleting Subscribers <https://mysites.guru/blog/bwpostman-4-4-0-security-release/>
  - 2026-12-24 You Can Now Mute Files in the Suspect Content List <https://mysites.guru/blog/mute-files-in-suspect-content/>
notes …udits (2026-07-26, 08-02, 08-24) recovered a miss from this stream. `https://mysites.guru/rss.xml` returns HTTP 200 with dated items over direct transport (verified 2026-08-24). Do NOT re-pin to jina.

## pwn-ai — PWN.AI (Nigusu Kasahun) [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://pwn.ai/blog/ · recipe `sitemap https://pwn.ai/sitemap.xml --prefix https://pwn.ai/blog/`
probe: new, 6 unseen in-window item(s), 1 already cited, 2 triaged and dropped by an earlier fire (`--items pwn-ai` lists them) — an earlier fire's probe listed every unseen page: each lastmod moved on an old page, a revision or a re-save, so open one only where a revision would matter (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-25 pwnescape <https://pwn.ai/blog/pwnescape> [listed before: its lastmod moved, not a new post]
  - 2026-12-25 firecracker escape <https://pwn.ai/blog/firecracker-escape> [listed before: its lastmod moved, not a new post]
  - 2026-12-25 imagemagick from arbitrary file read to rce in every policy zeroday <https://pwn.ai/blog/imagemagick-from-arbitrary-file-read-to-rce-in-every-policy-zeroday> [listed before: its lastmod moved, not a new post]
  - 2026-12-25 click2shell <https://pwn.ai/blog/click2shell> [listed before: its lastmod moved, not a new post]
  - 2026-12-25 kvmescape <https://pwn.ai/blog/kvmescape> [listed before: its lastmod moved, not a new post]
  - 2026-12-24 chrome escape <https://pwn.ai/blog/chrome-escape> [listed before: its lastmod moved, not a new post]
notes …e health check reads it inside the container (extract+direct), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## cccs-alerts — Canadian Centre for Cyber Security, alerts and advisories feed [standard/active, new, lookback 26 h, rss, rel A]
url https://www.cyber.gc.ca/en/alerts-advisories · feed https://www.cyber.gc.ca/api/cccs/atom/v1/get?feed=alerts_advisories&lang=en
probe: new, 2 unseen in-window item(s)
  - 2026-12-24 Grafana security advisory (AV26-1303) <https://cyber.gc.ca/en/alerts-advisories/grafana-security-advisory-av26-1303>
  - 2026-12-24 Tanium security advisory (AV26-1302) <https://cyber.gc.ca/en/alerts-advisories/tanium-security-advisory-av26-1302>
notes …raw HTML with the text inside. | 2026-10-09 (2026-10-09T0255Z-intel): promoted candidate to active: cited by published entries from the promotion-due count in the state digest (sources.promotion_due).

## safedep — SafeDep (open-source supply-chain research) [standard/active, new, lookback 26 h, rss, rel B]
url https://safedep.io/blog · feed https://safedep.io/rss.xml
probe: new, 2 unseen in-window item(s)
  - 2026-12-24 Eclipse Temurin JDK Metadata Signing Key and Infrastructure Secrets Leaked <https://safedep.io/blog/adoptium-ci-secrets>
  - 2026-12-24 CI Secrets Exposed at Frappe and cBioPortal <https://safedep.io/blog/frappe-cbioportal-ci-secrets>
notes … `extract` reads each post. Candidate: promote to active after 3 contributing runs. | 2026-10-30 (2026-10-30T0255Z-intel): promoted to active, cited by published entries from at least 3 distinct runs.

## oss-security — oss-security mailing list (openwall.com) [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.openwall.com/lists/oss-security/ · feed https://seclists.org/rss/oss-sec.rss
probe: new, 15 unseen in-window item(s) · the feed reaches back only to 2026-12-24T19:50Z: read the listing for what the source published between the lookback start and then
  - 2026-12-25 Re: backdoor in upstream anacron since Dec 2025 <https://seclists.org/oss-sec/2026/q4/1327>
  - 2026-12-24 Re: backdoor in upstream anacron since Dec 2025 <https://seclists.org/oss-sec/2026/q4/1326>
  - 2026-12-24 Re: backdoor in upstream anacron since Dec 2025 <https://seclists.org/oss-sec/2026/q4/1325>
  - 2026-12-24 Re: backdoor in upstream anacron since Dec 2025 <https://seclists.org/oss-sec/2026/q4/1324>
  - 2026-12-24 Re: backdoor in upstream anacron since Dec 2025 <https://seclists.org/oss-sec/2026/q4/1323>
  - 2026-12-24 Re: backdoor in upstream anacron since Dec 2025 <https://seclists.org/oss-sec/2026/q4/1322>
  - 2026-12-24 Re: backdoor in upstream anacron since Dec 2025 <https://seclists.org/oss-sec/2026/q4/1321>
  - 2026-12-24 Re: backdoor in upstream anacron since Dec 2025 <https://seclists.org/oss-sec/2026/q4/1320>
  - 2026-12-24 Net-Netmask for Perl (13 CVEs) <https://seclists.org/oss-sec/2026/q4/1319>
  - 2026-12-24 CVE-2026-159126: Apache Commons Lang: ExceptionUtils.getRootCauseStackTrace injection <https://seclists.org/oss-sec/2026/q4/1318>
  - 2026-12-24 CVE-2026-159125: Apache Commons Lang: DurationFormatUtils.formatPeriod DoS <https://seclists.org/oss-sec/2026/q4/1317>
  - 2026-12-24 CVE-2026-159123: Apache Commons Lang: LocaleUtils DoS <https://seclists.org/oss-sec/2026/q4/1316>
  - … 3 more: `python3 tools/plan_sweep.py <run-id> --items oss-security`
notes …s about a day or less, so the probe marks it partial when it falls short: read the openwall day index for the rest. Cite the openwall or seclists message URL. | 2026-12-03 (platform review): the month index https://www.openwall.com/lists/oss-security/<YYYY>/<MM>/ reads cleanly with extract and lists every post of the month (from the demoted duplicate openwall-oss-security, 2026-12-02T2049Z-intel).

## cis-msisac-advisories — Center for Internet Security (MS-ISAC) Cybersecurity Advisories [standard/candidate, new, lookback 26 h, rss, rel B]
url https://www.cisecurity.org/advisory · feed https://www.cisecurity.org/feed/advisories
probe: new, 1 unseen in-window item(s)
  - 2026-12-24 A Vulnerability in Node.js Could Allow for Remote Code Execution <https://www.cisecurity.org/advisory/a-vulnerability-in-nodejs-could-allow-for-remote-code-execution_2026-165>
notes …l) and gives a dated cross-vendor release calendar that doubles as a scheduled-release check for S1. An aggregator of vendor advisories, so reliability B and each item traces to the vendor's own page.

## ubuntu-usn — Ubuntu Security Notices (Canonical) [standard/active, new, lookback 26 h, rss, rel A]
url https://ubuntu.com/security/notices · feed https://ubuntu.com/security/notices/rss.xml
probe: new, 3 unseen in-window item(s)
  - 2026-12-24 USN-9925-1: Expat vulnerability <https://ubuntu.com/security/notices/USN-9925-1>
  - 2026-12-24 USN-9924-1: PHP vulnerability <https://ubuntu.com/security/notices/USN-9924-1>
  - 2026-12-24 USN-9888-3: PHP regression <https://ubuntu.com/security/notices/USN-9888-3>
notes …y/CVE-<id> lists fixed builds per release and reads with `extract`. | 2026-11-24 intel fire (v4.25): promoted candidate to active: cited by 3 or more distinct runs (state digest sources.promotion_due)

## debian-security-tracker — Debian Security Tracker [standard/active, new, lookback 26 h, bridge, rel A]
url https://security-tracker.debian.org/tracker/ · feed https://www.debian.org/security/dsa · recipe `extract https://security-tracker.debian.org/tracker/CVE-2026-99362`
probe: new, 1 unseen in-window item(s)
  - 2026-12-24 DSA-6732-1 haproxy - security update <https://lists.debian.org/debian-security-announce/2026/msg00656.html>
notes …6-12-14 (S1): lists.debian.org and www.debian.org DSA pages answer extract with a proof-of-work challenge; extract security-tracker.debian.org/tracker/DSA-<n>-1 lists the DSA's CVEs and fixed version.

## field-effect — Field Effect (security intelligence blog) [standard/active, new, lookback 26 h, rss, rel B]
url https://fieldeffect.com/blog · feed https://fieldeffect.com/blog/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-24 Active exploitation of zero-day vulnerabilities in NG/MF servers <https://fieldeffect.com/blog/active-exploitation-of-zero-day-vulnerabilities-in-ngmf-servers>
notes …ies from 6 distinct runs (latest 2026-12-15T0355Z-intel; sources.promotion_due) | 2026-12-18 2026-12-18: declared feed /blog/feed 404s; working feed is /blog/rss.xml (items of 2026-12-17 read cleanly)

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

## lupovis-blog — Lupovis (blog) [standard/active, rotation, lookback 26 h, bridge, rel B]
url https://www.lupovis.io/blog · recipe `sitemap https://www.lupovis.io/blog --prefix https://www.lupovis.io/blog/`
probe: baseline — first read of a sitemap without dates: its 7 pages are recorded, and the next fire's probe lists the pages added since
notes …source.py extract <URL>`. | 2026-12-21 (2026-12-21T0355Z-intel): promoted candidate to active, cited by published entries from 3 distinct runs (latest 2026-12-12T0356Z-intel; sources.promotion_due) | 2026-12-24 platform review 2026-12-24 (R6 of 2026-12-24T0355Z-intel): health_cmd lists the blog index post links, so the planner compares the listing with the last read and a quiet listing is skipped.

## msrc-blog — Microsoft Security Response Center (MSRC) [standard/active, rotation, lookback 26 h, bridge, rel A]
url https://www.microsoft.com/en-us/msrc/blog
notes …d 0 bytes in a probe when the jina key pool answered HTTP 402; retry after the pool is refilled or read posts with `extract`. | 2026-12-03 (platform review, v4.64): fetch_method webfetch -> bridge: the health check reads it inside the container (extract+direct), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## samba-security — Samba Team security advisories (samba.org/samba/security) [standard/candidate, rotation, lookback 26 h, bridge, rel A]
url https://www.samba.org/samba/security/ · recipe `sitemap https://www.samba.org/samba/history/security.html --prefix https://www.samba.org/samba/security/CVE-`
probe: baseline — first read of a sitemap without dates: its 198 pages are recorded, and the next fire's probe lists the pages added since
notes …int no date (the advisory index table and BSI/Ubuntu carry 2026-12-17). The 2026-12-17 release (eight CVEs, one pre-auth) was first published as an entry on this fire. | 2026-12-24 platform review 2026-12-24 (R6 of 2026-12-24T0355Z-intel): health_cmd lists the per-CVE advisory links of the security history page, so the planner compares the listing with the last read and a quiet listing is skipped.

## vulncheck-advisories — VulnCheck advisories (CNA) [standard/active, rotation, lookback 26 h, bridge, rel B]
url https://www.vulncheck.com/advisories
notes …Added 2026-12-19T0355Z-intel: CNA records for open-source products that vendors publish only as GitHub commits (Nextcloud 2FA bypass CVE-2026-155682 in this fire). Reads with extract. | 2026-12-19 (2026-12-19T0355Z-intel): promoted candidate to active, cited by published entries from 22 distinct runs (latest 2026-12-10T0355Z-intel; sources.promotion_due)

## enisa-euvd window (read by the planner: do not fetch the listings again)
Triage these lines like probe items: drill a record only when its product and mechanics can clear PD-11(b) (exploited, or pre-auth RCE on an exposed edge class with a public PoC and verified scanning, or mechanics that force the timeline, on a product the constituency runs), through the vendor advisory its record references. A CVE already in cves_seen is covered ground: `coverage_lookup.py check` before treating it as new.
critical (9.0+) published 2026-12-24T00:55 to 2026-12-25T03:55 UTC: 16 record(s), 16 with no CVE in cves_seen
  - argoproj: 4 records, max 9.4, argoproj argo-cd · CVE-2026-159562, CVE-2026-159564, CVE-2026-159568, CVE-2026-159580 · ref https://github.com/argoproj/argo-cd/security/advisories/GHSA-32j2-vqvw-hj3m (a vendor batch: read the vendor's own bulletin, not each record)
  - EUVD-2026-166670 CVE-2026-159417 9.3 · convex-auth <0.0.99 · published 2026-12-24T14:11 · ref https://github.com/convex/convex-auth/security/advisories/GHSA-v5f6-vr9p-5pr6 · Convex Auth before 0.0.99 contains an improper authentication vulnerability in createVerificationCodeImpl() that lets un
  - EUVD-2026-166673 CVE-2026-159420 9.1 · convex-auth <0.0.100 · published 2026-12-24T14:11 · ref https://github.com/convex/convex-auth/security/advisories/GHSA-2rvq-qw9x-f762 · Convex Auth before 0.0.100 contains an improper restriction of excessive authentication attempts in verifyCodeAndSignInI
  - EUVD-2026-166674 CVE-2026-159421 9.1 · convex-auth 0.0.25 <0.0.98 · published 2026-12-24T14:11 · ref https://github.com/convex/convex-auth/security/advisories/GHSA-hmvv-g278-4x95 · Convex Auth 0.0.25 before 0.0.98 contains an improper restriction of excessive authentication attempts in verifyCodeAndS
  - EUVD-2026-166717 CVE-2026-128953 9.0 · Dell System Update <2.3.0.2 or later · published 2026-12-24T14:07 · ref https://www.dell.com/support/kbdoc/en-us/000543474/dsa-2026-553-security-update-for-dell-system-update-dsu-vulnerabilities · Dell System Update, versions prior to 2.3.0.2, contains an Improper Limitation of a Pathname to a Restricted Directory (
  - EUVD-2026-166718 CVE-2026-128955 9.8 · Dell System Update <2.3.0.2 or later · published 2026-12-24T14:03 · ref https://www.dell.com/support/kbdoc/en-us/000543474/dsa-2026-553-security-update-for-dell-system-update-dsu-vulnerabilities · Dell System Update, versions prior to 2.3.0.2, contains a Stack-based Buffer Overflow vulnerability. An unauthenticated 
  - EUVD-2026-166678 CVE-2026-159425 9.1 · certimate-go certimate <0.4.41 · published 2026-12-24T14:11 · ref https://github.com/certimate-go/certimate/commit/681ac86fea960071e542bb01da47d2c918a05227 · Certimate before 0.4.41 contains an improper certificate validation vulnerability in bizUploadNodeExecutor.Execute() tha
  - EUVD-2026-166679 CVE-2026-159426 9.1 · certimate-go certimate ≤0.4.42 · published 2026-12-24T14:11 · ref https://github.com/certimate-go/certimate/commit/bf28c44f4d9e5d76df793bb978595422d5fb1748 · Certimate through 0.4.42 contains a key exchange without entity authentication vulnerability that allows network attacke
  - EUVD-2026-166578 CVE-2026-159278 9.2 · Lookyloo PlaywrightCapture unspecified <1.43.12 · published 2026-12-24T08:17 · ref https://github.com/Lookyloo/PlaywrightCapture/commit/828c87b8367f84bb515d6c5615dca79be4313e10 · PlaywrightCapture, a browser-based capture library used by Lookyloo, contains an improper access control vulnerability i
  - EUVD-2026-166540 CVE-2026-159263 9.2 · ail-project LacusCore <1.28.10 · published 2026-12-24T07:47 · ref https://github.com/ail-project/LacusCore/commit/ef30ddfd18c3a5a16649a32752eac4326813bbc2 · LacusCore, the capture engine used by Lacus and Lookyloo, includes an 'only_global_lookups' setting (enabled by default)
  - EUVD-2026-166696 CVE-2026-159443 10.0 · facileManager <6.0.11 · published 2026-12-24T14:11 · ref https://github.com/facileManager/facileManager/security/advisories/GHSA-5qxh-hgqp-268p · facileManager before 6.0.11 contains an sql injection vulnerability that allows unauthenticated attackers to inject SQL 
  - EUVD-2020-31299 CVE-2020-37295 9.3 · joeyism node-git-lib ≤1.6.0 · published 2026-12-24T14:11 · ref https://github.com/joeyism/node-git-lib/issues/2 · node-git-lib through 1.6.0 contains an OS command injection vulnerability in the add() function in git.js that concatena
  - EUVD-2026-166601 CVE-2026-155576 9.2 · joomcoder.com JoomCCK extension for Joomla 1.0-6.4.8 · published 2026-12-24T13:06 · ref https://www.joomcoder.com/ · Joomla Extension - joomcoder.com - Unauthenticated remote code execution through file fields in JoomCCK extension 1.0-6.
exploited listing, updated in the window: 4 record(s)
  - EUVD-2026-162503 CVE-2026-156441 9.1 · Quantum · published 2026-12-21T01:45 · exploited since 2026-12-23 · ref https://www.quantum.com/en/service-support/security-bulletins/ · Quantum CatDV Server before 10.8.1 does not properly restrict creation of user accounts. A remote attacker can create an · in cves_seen since 2026-12-21
  - EUVD-2026-162494 CVE-2026-156442 7.7 · Quantum · published 2026-12-21T01:54 · exploited since 2026-12-23 · ref https://www.quantum.com/en/service-support/security-bulletins/ · Quantum CatDV Server before 10.8.1 allows authenticated users to degrade confidentiality and integrity via the network,  · in cves_seen since 2026-12-24
  - EUVD-2026-165387 CVE-2026-144980 8.7 · Six Apart Ltd. · published 2026-12-23T05:51 · exploited since 2026-12-23 · ref https://movabletype.org/news/2026/12/mt-933-released.html · Movable Type contains an observable discrepancy vulnerability, which may allow a remote unauthenticated attacker to obta · in cves_seen since 2026-12-24
  - EUVD-2026-139969 CVE-2026-125615 9.3 · Six Apart Ltd. · published 2026-12-01T07:37 · exploited since 2026-12-23 · ref https://movabletype.org/news/2026/12/mt-932-released.html · Movable Type and PowerCMS contain an OS command injection vulnerability. If a remote unauthenticated attacker sends a sp · in cves_seen since 2026-12-24

# Revised advisories behind covered entries — 9 changed of 324 watched (0 seeded, 6 unreadable, 303 unchanged)

Each page below is cited by the named entry and changed since the fire named read it. The fresh read is in this run's cache: `fetch_source.py --run <run-id> --grep '<term>' cached <URL>` prints its matching passages without a download (for a page shown `read as` a twin, pass the twin URL). Triage each on its added lines first: return an `update-of:<entry-id>` item only when the change moves what a defender does (exploitation status or attribution, a fixed version or its date added or replaced, a product or version moved into or out of the affected list, severity, a workaround withdrawn), after checking the entry does not already carry it, and name the revision as the page prints it. A line marked `!` is the publisher's own revision note, a dated note saying what the revision added or a row moving products or fixes: a clause resting on what it added names that revision and its date, and it is never churn until you have checked every product and version it names against the entry's wording. A page whose added lines name a product, a fixed build or an upgrade target is dropped only with its own reason (v4.148: the 2026-12-18 and 12-19 fires dropped Cisco ASA v1.1, Siemens SSA-810379 V1.2 and a Barracuda revision in a lumped list, and each had added a product, a configuration or a changed fix the entries lacked): name the line you checked and where the entry already says it. Navigation, styling and re-dated boilerplate are dropped. Removed lines are counted, never stored (a snapshot keeps line hashes only, so no file holds the old text): compare the added lines with the entry's own wording, and `--grep` the cached page for the rest (`fetch_source.py --run <run-id> --grep '<regex>' cached <URL>`). Record the outcome in one source_ledger row `{ id: revision-watch, attempted: true, in_horizon_items: <changed>, returned: <items>, note: "<host>: <one-word reason>; …" }`.

## https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-166430
entries 2026-12-24/cve-2026-159194-forgejo-actions-pull-request-target-runs · +1/−1 lines since 2026-12-24T0355Z-intel (2026-12-24)
  + # EUVD-2026-166430 (CVE-2026-159194, GHSA-vvr4-4jjm-86rw)

## https://hol.org/blog/cve-2026-126124-ivanti-itsm-rce
entries 2026-12-13/cve-2026-126124-ivanti-it-service-management-unauthenticated · +1/−1 lines since 2026-12-24T0355Z-intel (2026-12-24)
  + date_modified: "2026-12-25" # JSON-LD dateModified

## https://previdian.com/CVE-2026-145705
entries 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · +17/−15 lines since 2026-12-24T0355Z-intel (2026-12-24)
  + Updated 25 Dec 2026
  ! Multiple Microsoft IIS / ASP.NET (.NET Framework) Vulnerabilities CVE-2026-142748 (NemesIIS), CVE-2026-105519, CVE-2026-145705 (IIS2Bleed) Updated December 24, 2026 at 3:00 pm EST: This advisory now also covers two addit
  + CVE-2026-145705 exploitation attempts over the last 17 days
  + Yes. Previdian sensors have observed 82 exploitation attempts, 15 unique attacker IPs, and 11 countries targeting CVE-2026-145705. First observed Dec 10, 2026; last observed Dec 24, 2026. Listed in CISA KEV. Also reporte
  + 82
  + 15
  + 11
  + CH · CN · DE · FI · HK · IN · KN · KR · NL · SG · US
  + … 9 more added lines (read the cached page)

## https://trust.barracuda.com/security/cve-2026-151754
entries 2026-12-17/cve-2026-151754-barracuda-email-security-gateway · +1/−1 lines since 2026-12-19T0355Z-intel (2026-12-19)
  + date_modified: "2026-12-24" # meta article:modified_time

## https://ubuntu.com/security/CVE-2026-114938
entries 2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce · +6/−6 lines since 2026-12-18T0355Z-intel (2026-12-18)
  + | | 20.04 LTS focal | Fixed in 17.0.21.1+2-1\~20.04.1 (Fix available with Ubuntu Pro via ESM Apps. A community fix might become publicly available in the future) |
  + | | 18.04 LTS bionic | Fixed in 17.0.21.1+2-1\~18.04.1 (Fix available with Ubuntu Pro via ESM Apps. A community fix might become publicly available in the future) |
  + | | 20.04 LTS focal | Fixed in 21.0.13.1+2-1\~20.04.1 (Fix available with Ubuntu Pro via ESM Apps. A community fix might become publicly available in the future) |
  + | 20.04 LTS focal | Fixed in 17.0.21.1+2-1~20.04.1 (Fix available with Ubuntu Pro via ESM Apps. A community fix might become publicly available in the future) |
  + | 18.04 LTS bionic | Fixed in 17.0.21.1+2-1~18.04.1 (Fix available with Ubuntu Pro via ESM Apps. A community fix might become publicly available in the future) |
  + | 20.04 LTS focal | Fixed in 21.0.13.1+2-1~20.04.1 (Fix available with Ubuntu Pro via ESM Apps. A community fix might become publicly available in the future) |

## https://ubuntu.com/security/CVE-2026-137688
entries 2026-12-24/cve-2026-137688-qemu-vhost-net-use-after-free-lets-guest · +2/−2 lines since 2026-12-24T0355Z-intel (2026-12-24)
  + Last updated 24 December 2026
  + A flaw was found in QEMU's vhost-net implementation. A guest with a virtio-net device on the vhost-net data path can re-arm a virtqueue whose rings QEMU has already freed, causing the host kernel's vhost worker to write 

## https://ubuntu.com/security/CVE-2026-99362
entries 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root · +103/−99 lines since 2026-12-24T0355Z-intel (2026-12-24)
  + Last updated 25 December 2026
  + | | 20.04 LTS focal | Fixed in 5.4.0-259.279 (Fix available with Ubuntu Pro) |
  + | | 18.04 LTS bionic | Fixed in 4.15.0-275.287 (Fix available with Ubuntu Pro) |
  + | | 16.04 LTS xenial | Fixed in 4.4.0-300.334 (Fix available with Ubuntu Pro via Legacy Support add-on) |
  + | | 16.04 LTS xenial | Fixed in 4.15.0-275.287\~16.04.2 (Fix available with Ubuntu Pro via Legacy Support add-on) |
  + | | 18.04 LTS bionic | Fixed in 5.4.0-259.279\~18.04.1 (Fix available with Ubuntu Pro) |
  + | | 20.04 LTS focal | Fixed in 5.15.0-217.227\~20.04.1 (Fix available with Ubuntu Pro) |
  + | | 14.04 LTS trusty | Fixed in 4.4.0-300.334\~14.04.1 (Fix available with Ubuntu Pro via Legacy Support add-on) |
  + … 95 more added lines (read the cached page)

## https://security-tracker.debian.org/tracker/CVE-2026-137688
entries 2026-12-24/cve-2026-137688-qemu-vhost-net-use-after-free-lets-guest · +1/−1 lines since 2026-12-24T0355Z-intel (2026-12-24) · no signal words
  + | **Description** | A flaw was found in QEMU's vhost-net implementation. A guest with a virtio-net device on the vhost-net data path can re-arm a virtqueue whose rings QEMU has already freed, causing the host kernel's vh

## https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5387 (read as https://wid.cert-bund.de/.well-known/csaf/white/2026/wid-sec-w-2026-5387.json)
entries 2026-12-20/cve-2026-125632-samba-anonymous-svcctl-memory-disclosure · +19/−3 lines since 2026-12-24T0355Z-intel (2026-12-24) · no signal words
  + "summary": "Oracle Linux Security Advisory ELSA-2026-500766 vom 2026-12-24",
  + "url": "https://oss.oracle.com/pipermail/el-errata/2026-December/023865.html"
  + "summary": "Oracle Linux Security Advisory ELSA-2026-500767 vom 2026-12-24",
  + "url": "https://oss.oracle.com/pipermail/el-errata/2026-December/023852.html"
  + "summary": "Oracle Linux Security Advisory ELSA-2026-121381 vom 2026-12-23",
  + "url": "https://oss.oracle.com/pipermail/el-errata/2026-December/023818.html"
  + "summary": "Oracle Linux Security Advisory ELSA-2026-500768 vom 2026-12-24",
  + "url": "https://oss.oracle.com/pipermail/el-errata/2026-December/023840.html"
  + … 11 more added lines (read the cached page)

Unreadable this fire (the snapshot keeps the last good read; open one by hand only when its entry's exploitation or fix status rests on it): https://access.redhat.com/security/cve/cve-2026-99362 (AttributeError: 'str' object has no attribute 'get'); https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/ (fetch_source: all transports failed for https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/: direct); https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/dsa-2025-03-01/ (fetch_source: all transports failed for https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/dsa-2025); https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/dsa-2026-12-01/ (fetch_source: all transports failed for https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/dsa-2026); https://www.upwind.io/blog/java4shell-what-we-know-now-and-what-comes-next/ (fetch_source: all transports failed for https://www.upwind.io/blog/java4shell-what-we-know-now-and-what-comes-next/: direct=(direct HTTP 429, 25208 B); trafilat); https://www.w3.org/blog/2026/security-incident-of-19-20-december-2026/ (fetch_source: all transports failed for https://www.w3.org/blog/2026/security-incident-of-19-20-december-2026/: direct=(direct HTTP 403, 5995 B); trafilatura=(n)

Re-rendered (almost no line matches the last read: a new layout or reader, re-seeded, not compared; open one by hand only when its entry's fix or exploitation status rests on it): https://access.redhat.com/hydra/rest/securitydata/cve/CVE-2026-99362.json (2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root); https://labs.cloudsecurityalliance.org/research/csa-research-note-netscaler-svm-cve-2026-141110-agentic-expl/ (2026-12-12/netscaler-adc-and-gateway-bulletin-ctx697390-four-critical); https://news.typo3.com/security/advisory/typo3-core-sa-2026-035 (2026-12-16/typo3-december-2026-releases-unauthenticated-disclosure); https://news.typo3.com/security/advisory/typo3-core-sa-2026-036 (2026-12-16/typo3-december-2026-releases-unauthenticated-disclosure); https://news.typo3.com/security/advisory/typo3-core-sa-2026-040 (2026-12-16/typo3-december-2026-releases-unauthenticated-disclosure); https://news.typo3.com/security/advisory/typo3-ext-sa-2026-054 (2026-12-16/typo3-december-2026-releases-unauthenticated-disclosure)

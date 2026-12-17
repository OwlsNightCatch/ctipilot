# Your mission (S1)

Which vulnerabilities entered *confirmed* in-the-wild exploitation in-window? Which new flaws carry the imminent-exploitation profile (pre-auth RCE on an exposed edge class plus a public PoC plus verified scanning, or mechanics that force the timeline)? A flaw the regular patch cycle handles is a one-line drop. For every scheduled multi-product release in the window (Patch Tuesday, Oracle, SAP, Adobe, Fortinet, Ivanti, Cisco bundles, a CERT's multi-product bundle), which CVEs are exploited, publicly disclosed, or pre-auth network-reachable at CVSS ≥ 9.0? Each returns as an item or with a one-line drop reason, read from the vendor's own structured table (risk matrix, CSAF, update guide: for Microsoft one `msrc triage <YYYY-Mon>` prints every row at this bar, v4.115, and for Oracle one `oracle triage <YYYY-Mon>`, v4.117). Did a vendor or CERT revise an advisory a recent entry cites, or one behind an entry that still marks a CVE no-patch (replaced hotfix, new exploitation status, incomplete fix)? The revision watch at the end of your slice answers it mechanically: every cited advisory that changed since an earlier fire read it, with the lines the publisher added. Each one that moves what a defender does is an `update-of` item. Watchlisted products (the definition's § Organization watchlist duties). Shape: exploitation ground truth first (KEV, EUVD), then advisories and exploit research. Every candidate CVE pivots to the vendor advisory for component, prerequisites, affected and fixed versions, exploitation status with the named cluster, and passages.

# Slice S1 — 60 records (window 26 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row). An item marked `[covered? <term> → <entry>]` names a story that in-window entry carries (its parenthesis: whether the entry cites this publisher, and whether the item is dated after the entry's last update, v4.122): open it only when its title promises a development the entry lacks, which an uncited publisher or a later date makes likely (`coverage_lookup.py check` prints the entry), and when the term is a false match, triage it as new. A mark reading `<CVE> (older entry)` names an entry outside the coverage window that carries the CVE: news on it is most likely a development, an update record on that entry when it clears PD-11.

## advisories-ncsc-nl — NCSC-NL — Security Advisories [essential/active, essential, lookback 26 h, rss, rel A]
url https://advisories.ncsc.nl/rss/advisories
probe: new, 17 unseen in-window item(s)
  - 2026-12-16 NCSC-2026-0585 [1.00] [M/H] Kwetsbaarheid verholpen in Cisco Secure Firewall ASA en FTD VPN webservers <https://advisories.ncsc.nl/advisory?id=NCSC-2026-0585>
  - 2026-12-16 NCSC-2026-0569 [1.01] [M/H] Kwetsbaarheden verholpen in Apple MacOS <https://advisories.ncsc.nl/advisory?id=NCSC-2026-0569>
  - 2026-12-16 NCSC-2026-0584 [1.00] [M/H] Kwetsbaarheden verholpen in Apple iOS en iPadOS <https://advisories.ncsc.nl/advisory?id=NCSC-2026-0584>
  - 2026-12-16 NCSC-2026-0583 [1.00] [M/H] Kwetsbaarheden verholpen in Oracle Hospitality Applications <https://advisories.ncsc.nl/advisory?id=NCSC-2026-0583>
  - 2026-12-16 NCSC-2026-0582 [1.00] [M/H] Kwetsbaarheden verholpen in diverse Oracle producten <https://advisories.ncsc.nl/advisory?id=NCSC-2026-0582>
  - 2026-12-16 NCSC-2026-0581 [1.00] [M/H] Kwetsbaarheden verholpen in Oracle Virtualization <https://advisories.ncsc.nl/advisory?id=NCSC-2026-0581>
  - 2026-12-16 NCSC-2026-0580 [1.00] [M/H] Kwetsbaarheden verholpen in Oracle Siebel CRM <https://advisories.ncsc.nl/advisory?id=NCSC-2026-0580> [covered? siebel → 2026-12-16/oracle-december-2026-critical-security-patch-update-27-cves (publisher not cited, dated after its last update)]
  - 2026-12-16 NCSC-2026-0579 [1.00] [M/H] Kwetsbaarheden verholpen in Oracle PeopleSoft Enterprise <https://advisories.ncsc.nl/advisory?id=NCSC-2026-0579>
  - 2026-12-16 NCSC-2026-0578 [1.00] [M/H] Kwetsbaarheid verholpen in Oracle Financial Services <https://advisories.ncsc.nl/advisory?id=NCSC-2026-0578>
  - 2026-12-16 NCSC-2026-0577 [1.00] [M/H] Kwetsbaarheid verholpen in JD Edwards EnterpriseOne <https://advisories.ncsc.nl/advisory?id=NCSC-2026-0577>
  - 2026-12-16 NCSC-2026-0576 [1.00] [M/H] Kwetsbaarheden verholpen in Oracle Enterprise Manager <https://advisories.ncsc.nl/advisory?id=NCSC-2026-0576>
  - 2026-12-16 NCSC-2026-0575 [1.00] [M/H] Kwetsbaarheden verholpen in Oracle E-Business Suite <https://advisories.ncsc.nl/advisory?id=NCSC-2026-0575>
  - … 5 more: `python3 tools/plan_sweep.py <run-id> --items advisories-ncsc-nl`
notes …orking read. | 2026-12-05 v4.67: `extract https://advisories.ncsc.nl/advisory?id=<id>` reads the advisory through its CSAF and caches it under that URL; `ncsc-nl csaf <id>` caches the same text there.

## anssi-fr — ANSSI / CERT-FR [essential/active, essential, lookback 26 h, api, rel A]
url https://www.cert.ssi.gouv.fr/ · feed https://www.cert.ssi.gouv.fr/feed/
probe: new, 2 unseen in-window item(s)
  - 2026-12-16 Vulnérabilité dans Oracle Database Server (Oracle24Shell) (16 décembre 2026) <https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1739/>
  - 2026-12-16 Compromission de l'environnement de développement Redis (16 décembre 2026) <https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1740/>
notes …record every fire instead of waiting for rotation (40 dated items, newest 2026-12-01). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## bsi-de — BSI Germany — CERT-Bund WID [essential/active, essential, lookback 26 h, rss, rel A]
url https://wid.cert-bund.de/content/public/securityAdvisory/rss · recipe `bsi-rss --hours 48 --feed`, probed as `bsi-rss --hours 48 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 50 unseen in-window item(s)
  - 2026-12-16 [NEU] [hoch] Apache Wicket: Mehrere Schwachstellen (WID-SEC-2026-5347) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5347>
  - 2026-12-16 [NEU] [hoch] Argo CD: Mehrere Schwachstellen (WID-SEC-2026-5346) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5346>
  - 2026-12-16 [NEU] [mittel] Red Hat Enterprise Linux (fontforge): Schwachstelle ermöglicht Ausführen von beliebigem Programmcode mit Benutzerrechten (WID-SEC-2026-5310) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5310>
  - 2026-12-16 [UPDATE] [kritisch] Apache HTTP Server: Mehrere Schwachstellen (WID-SEC-2026-4517) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-4517>
  - 2026-12-16 [NEU] [mittel] MLflow: Mehrere Schwachstellen (WID-SEC-2026-5345) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5345>
  - 2026-12-16 [NEU] [hoch] Keycloak: Mehrere Schwachstellen (WID-SEC-2026-5311) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5311>
  - 2026-12-16 [NEU] [hoch] Froxlor: Mehrere Schwachstellen (WID-SEC-2026-5344) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5344>
  - 2026-12-16 [NEU] [mittel] Xen: Mehrere Schwachstellen (WID-SEC-2026-5309) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5309>
  - 2026-12-16 [UPDATE] [kritisch] SAP Patch Day November 2026: Mehrere Schwachstellen (WID-SEC-2026-4420) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-4420>
  - 2026-12-16 [NEU] [UNGEPATCHT] [mittel] QEMU: Mehrere Schwachstellen (WID-SEC-2026-5322) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5322>
  - 2026-12-16 [NEU] [hoch] Oracle Database Server: Mehrere Schwachstellen (WID-SEC-2026-5314) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5314>
  - 2026-12-16 [NEU] [mittel] rsyslog: Schwachstelle ermöglicht Privilegieneskalation und Manipulation von Dateien (WID-SEC-2026-5343) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5343>
  - … 38 more: `python3 tools/plan_sweep.py <run-id> --items bsi-de`
notes …ortal URL>` reads a WID-SEC advisory through its CSAF (notes, products, CVEs, references, revision history) and caches it under the portal URL entries cite; `bsi-csaf <id>` caches the same text there.

## cert-eu — CERT-EU [essential/active, essential, lookback 26 h, api, rel A]
url https://cert.europa.eu/publications/security-advisories · feed https://cert.europa.eu/publications/security-advisories-rss
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-10

## cert-pl — CERT Polska / NASK [essential/active, essential, lookback 26 h, rss, rel A]
url https://cert.pl/en/news/ · feed https://cert.pl/en/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-16 Finding vulnerabilities in CSIRT tools with kosa <https://cert.pl/en/posts/2026/12/csirt-bughunting/>
notes …cted setup review) | 2026-12-13 2026-12-13 audit: RSS current (items of 2026-12-08 and 2026-12-11, CVE disclosures in niche products); zero window items is the publisher's content, not a recipe fault.

## cisa-advisories — CISA Cybersecurity Advisories [essential/active, essential, lookback 26 h, bridge, rel A]
url https://www.cisa.gov/news-events/cybersecurity-advisories · feed https://www.cisa.gov/cybersecurity-advisories/all.xml · recipe `cisa csaf-recent 10`
probe: new, 1 unseen in-window item(s)
  - 2026-12-16 CISA Adds 22 Known Exploited Vulnerabilities to Catalog <https://www.cisa.gov/news-events/alerts/2026/12/16/cisa-adds-22-known-exploited-vulnerabilities-catalog>
notes …02 it carries the 2026-11-30 agentic-framework alert and the KEV-addition alerts, so no separate alerts feed is needed. The direct read works again, and the probe swept it as quiet in the 13:25Z fire.

## cisa-kev — CISA Known Exploited Vulnerabilities Catalog [essential/active, essential, lookback 26 h, api, rel A]
url https://www.cisa.gov/known-exploited-vulnerabilities-catalog
notes ….08.18 and the four 2026-08-18 additions; the feed path works when every cisa.gov HTML path 403s. | 2026-09-30 (v4.18): KEV stays on `cisa-kev`, which reads in-container with no reader. CLAUDE.md now allows WebFetch on cisa.gov pages that have no structured recipe (news, alerts, directives), so the older 'Do NOT call WebFetch on cisa.gov' line applies to the KEV feed only. (2026-09-30T0634Z-audit)

## enisa-euvd — ENISA EU Vulnerability Database (EUVD) [essential/active, essential, lookback 26 h, api, rel A]
url https://euvd.enisa.europa.eu/ · recipe `enisa-euvd window --hours 48`
notes …ads the window itself with `fetch_source.py enisa-euvd window --hours <window>` (the search API paged, every record at 9.0+ published in the window plus the exploited listing's updates, compact rows) and closes slice.S1.md with it, CVEs already in cves_seen folded. The `recent` listings return eight rows each and are a spot check only. Drill a row through the vendor advisory its record references.

## ncsc-ch-security-hub — NCSC Switzerland — Cyber Security Hub (CSH) / GovCERT.ch [essential/active, essential, lookback 26 h, api, rel A]
url https://security-hub.ncsc.admin.ch/#/dashboard · recipe `ncsc-csh recent 1 --json`, probed as `ncsc-csh recent 60 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 1 unseen in-window item(s)
  - 2026-12-16 [Advisory] Cisco ASA and FTD: Critical VPN Web Server RCE (CVE-2026-131524) <https://security-hub.ncsc.admin.ch/#/posts/13385>
notes …nd `--feed` the dashboard listing in feed shape, which the planner probes (a revised post counts from its revision). Cited posts are living pages: the revision watch reads each through its API record.

## ncsc-uk — NCSC UK [essential/active, essential, lookback 26 h, bridge, rel A]
url https://www.ncsc.gov.uk/section/keep-up-to-date/reports-advisories · feed https://www.ncsc.gov.uk/api/1/services/v1/all-rss-feed.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-16 Supporting the UK through the migration to post-quantum cryptography <https://www.ncsc.gov.uk/blogs/supporting-the-uk-through-the-migration-to-post-quantum-cryptography>
notes …log, none incident- or advisory-shaped. | 2026-10-09 (2026-10-09T0255Z-intel): `extract` returns the raw HTML page for news items; the article text is in the body markup and reads after tag stripping.

## watchtowr — watchTowr Labs [essential/active, essential, lookback 26 h, rss, rel B]
url https://labs.watchtowr.com/ · feed https://labs.watchtowr.com/rss/
probe: quiet, 0 unseen in-window item(s) — newest item 2026-11-05
notes …`extract` reads it); the labs RSS feed does not carry them, so the feed under-collects. | 2026-12-13 2026-12-13 audit: RSS reads; newest post 2026-11-05, so the publisher was quiet through the window.

## fortinet-psirt — Fortinet FortiGuard PSIRT advisories [essential/active, essential, lookback 26 h, rss, rel A]
url https://fortiguard.fortinet.com/psirt · feed https://filestore.fortinet.com/fortiguard/rss/ir.xml
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-14

## msrc-update-guide — Microsoft Security Response Center, Security Update Guide [essential/active, essential, lookback 26 h, api, rel A]
url https://msrc.microsoft.com/update-guide · recipe `msrc recent 10`, probed as `msrc recent 60 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 6 unseen in-window item(s)
  - 2026-12-16 CVE-2026-118740 Aspire Security Feature Bypass Vulnerability [pre-auth network] (CVSS 9.1) (revised: Information published.) <https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-118740>
  - 2026-12-16 CVE-2026-134143 Microsoft Dynamics 365 On-Premises Remote Code Execution Vulnerability (CVSS 8.8) (revised: Information published.) <https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-134143>
  - 2026-12-16 CVE-2026-130147 Microsoft Office SharePoint Remote Code Execution Vulnerability (CVSS 7.5) (revised: Information published.) <https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-130147>
  - 2026-12-16 CVE-2026-130292 Microsoft Office Excel Information Disclosure Vulnerability (CVSS 6.5) (revised: Information published.) <https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-130292>
  - 2026-12-16 CVE-2026-126512 Windows Overlay Filter Information Disclosure Vulnerability (CVSS 5.5) (revised: Information published.) <https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-126512>
  - 2026-12-16 CVE-2026-145705 Windows HTTP.sys Information Disclosure Vulnerability (CVSS 7.5) (revised: As of 12/16/2026, Microsoft has reliable evidence of exploitation of this vulnerability.) <https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-145705> [covered? CVE-2026-145705 → 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net (publisher cited, dated after its last update)]
notes … every row of its seven-day window and ranks those rows first, so the twelve the slice shows on a Patch Tuesday (about 1,100 rows) lead with the zero-day. Never `msrc cvrf` for a triage (about 40 MB).

## paloalto-psirt — Palo Alto Networks Security Advisories [essential/active, essential, lookback 26 h, rss, rel A]
url https://security.paloaltonetworks.com/ · feed https://security.paloaltonetworks.com/rss.xml
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-15

## aikido-security — Aikido Security (aikido.dev) [standard/active, new, lookback 26 h, rss, rel B]
url https://www.aikido.dev/blog · feed https://www.aikido.dev/blog/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-16 Compromised Redis CI/CD environment puts Redis Stack users at risk <https://www.aikido.dev/blog/redis-github-accounts-compromised>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## apple-security — Apple Security Advisories [standard/active, new, lookback 26 h, bridge, rel A]
url https://support.apple.com/en-us/100100 · recipe `enisa-euvd vendor Apple --days 7 --feed`, probed as `enisa-euvd vendor Apple --days 7 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 1 unseen in-window item(s)
  - 2026-12-16 Apple: Apple iPadOS; Apple macOS · 2 CVE(s) CVE-2026-132405, CVE-2026-145394 · max 0.0 <https://support.apple.com/en-us/150142>
notes …: the health check reads it inside the container (health_cmd), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## chrome-releases — Chrome Releases (Security Updates) [standard/active, new, lookback 26 h, rss, rel A]
url https://chromereleases.googleblog.com/ · feed https://feeds.feedburner.com/GoogleChromeReleases · recipe `extract https://chromereleases.googleblog.com/search/label/Stable%20updates`
probe: new, 5 unseen in-window item(s)
  - 2026-12-16 Chrome for Android Update <https://chromereleases.googleblog.com/2026/12/chrome-for-android-update_084193630.html>
  - 2026-12-16 Early Stable Update for Desktop <https://chromereleases.googleblog.com/2026/12/early-stable-update-for-desktop_0238121502.html>
  - 2026-12-16 Chrome Beta for Desktop Update <https://chromereleases.googleblog.com/2026/12/chrome-beta-for-desktop-update_01783658602.html>
  - 2026-12-16 Chrome Beta for iOS Update <https://chromereleases.googleblog.com/2026/12/chrome-beta-for-ios-update_01702610621.html>
  - 2026-12-16 Chrome Beta for Android Update <https://chromereleases.googleblog.com/2026/12/chrome-beta-for-android-update_01979352354.html>
notes …m/2026/11/stable-channel-update-for-desktop.html) reads the full release notes. | 2026-11-23 run (2026-11-23T0355Z-intel): the post feed 302s: use the feedburner feed plus a raw url fetch on the post.

## cisco-psirt — Cisco PSIRT [standard/active, new, lookback 26 h, rss, rel A]
url https://sec.cloudapps.cisco.com/security/center/psirtrss20/CiscoSecurityAdvisory.xml
probe: new, 4 unseen in-window item(s)
  - 2026-12-16 Vulnerability in Oracle OpenJDK (Java4Shell) Affecting Cisco Products: November 2026 <https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-nov2026-java-rce-eCa6ss9z?vs_f=Cisco%20Security%20Advisory%26vs_cat=Security%20Intelligence%26vs_type=RSS%26vs_p=Vulnerability%20in%20Oracle%20OpenJDK%20(Java4Shell)%20Affecting%20Cisco%20Products:%20November%202026%26vs_k=1> [covered? openjdk → 2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce (publisher cited, dated after its last update)]
  - 2026-12-16 Cisco Advance Notification for Publication of December 16, 2026, Security Advisories <https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-notice-j8koP0jH?vs_f=Cisco%20Security%20Advisory%26vs_cat=Security%20Intelligence%26vs_type=RSS%26vs_p=Cisco%20Advance%20Notification%20for%20Publication%20of%20December%2016,%202026,%20Security%20Advisories%26vs_k=1>
  - 2026-12-16 Cisco Secure Firewall Adaptive Security Appliance and Secure Firewall Threat Defense Software VPN Web Server Remote Code Execution Vulnerability <https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-asaftd-vpn-rce-r4rHZ4QV?vs_f=Cisco%20Security%20Advisory%26vs_cat=Security%20Intelligence%26vs_type=RSS%26vs_p=Cisco%20Secure%20Firewall%20Adaptive%20Security%20Appliance%20and%20Secure%20Firewall%20Threat%20Defense%20Software%20VPN%20Web%20Server%20Remote%20Code%20Execution%20Vulnerability%26vs_k=1>
  - 2026-12-16 Cisco Secure Firewall Adaptive Security Appliance and Secure Firewall Threat Defense Software SSL VPN Vulnerabilities <https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-asaftd-authbypass-h79qD82x?vs_f=Cisco%20Security%20Advisory%26vs_cat=Security%20Intelligence%26vs_type=RSS%26vs_p=Cisco%20Secure%20Firewall%20Adaptive%20Security%20Appliance%20and%20Secure%20Firewall%20Threat%20Defense%20Software%20SSL%20VPN%20Vulnerabilities%26vs_k=1>
notes …psirtrss20/CiscoSecurityAdvisory.xml 25` returns dated items including Interim revisions; the advisory page reads with extract (prose) and `url --direct` (vulnerable-products table, revision history).

## mysites-guru — mySites.guru (Joomla/WordPress fleet security) [standard/active, new, lookback 26 h, rss, rel B]
url https://mysites.guru/blog/ · feed https://mysites.guru/rss.xml
probe: new, 5 unseen in-window item(s)
  - 2026-12-16 Connect Hundreds of WordPress and Joomla Sites With One ZIP <https://mysites.guru/blog/connect-hundreds-of-sites-with-one-zip/>
  - 2026-12-16 What PHP's 17 December 2026 Security Release Means for Your Joomla and WordPress Sites <https://mysites.guru/blog/php-17-december-2026-security-releases-joomla-wordpress/>
  - 2026-12-16 Quantum Manager 3.3.1 Fixes a Path Traversal in the Joomla File Manager <https://mysites.guru/blog/quantum-manager-3-3-1-path-traversal/>
  - 2026-12-16 DOCman 6.2.3, FILEman 6.1.5 and LOGman 6.1.5 Fix More Than the Changelog Says <https://mysites.guru/blog/joomlatools-december-2026-security-releases/>
  - 2026-12-16 Vik Booking 1.18.24 closes a forgeable operator login <https://mysites.guru/blog/vik-booking-1-18-24-security-release/>
notes …udits (2026-07-26, 08-02, 08-24) recovered a miss from this stream. `https://mysites.guru/rss.xml` returns HTTP 200 with dated items over direct transport (verified 2026-08-24). Do NOT re-pin to jina.

## pwn-ai — PWN.AI (Nigusu Kasahun) [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://pwn.ai/blog/ · recipe `sitemap https://pwn.ai/sitemap.xml --prefix https://pwn.ai/blog/`
probe: new, 7 unseen in-window item(s), 1 already cited, 2 triaged and dropped by an earlier fire (`--items pwn-ai` lists them) — an earlier fire's probe listed every unseen page: each lastmod moved on an old page, a revision or a re-save, so open one only where a revision would matter (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-17 pwnescape <https://pwn.ai/blog/pwnescape> [listed before: its lastmod moved, not a new post]
  - 2026-12-17 click2shell <https://pwn.ai/blog/click2shell> [listed before: its lastmod moved, not a new post]
  - 2026-12-17 chrome escape <https://pwn.ai/blog/chrome-escape> [listed before: its lastmod moved, not a new post]
  - 2026-12-17 imagemagick from arbitrary file read to rce in every policy zeroday <https://pwn.ai/blog/imagemagick-from-arbitrary-file-read-to-rce-in-every-policy-zeroday> [listed before: its lastmod moved, not a new post]
  - 2026-12-16 firecracker escape <https://pwn.ai/blog/firecracker-escape> [listed before: its lastmod moved, not a new post]
  - 2026-12-16 kvmescape <https://pwn.ai/blog/kvmescape> [listed before: its lastmod moved, not a new post]
  - 2026-12-16 select your own origin spoofing chrome s address bar with native ui <https://pwn.ai/blog/select-your-own-origin-spoofing-chrome-s-address-bar-with-native-ui> [listed before: its lastmod moved, not a new post]
notes …e health check reads it inside the container (extract+direct), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## rapid7-research — Rapid7 Research [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.rapid7.com/blog/ · feed https://www.rapid7.com/rss.xml · recipe `url --direct https://www.rapid7.com/blog/rss/`
probe: new, 2 unseen in-window item(s)
  - 2026-12-16 CVE-2026-131524, Critical RCE Vulnerability in Cisco ASA and FTD <https://www.rapid7.com/blog/post/etr-cve-2026-131524-critical-rce-vulnerability-in-cisco-asa-and-ftd>
  - 2026-12-16 Test AI Systems from msfconsole: Metasploit Meets NVIDIA garak <https://www.rapid7.com/blog/post/ai-test-systems-from-metasploit-msfconsole-nvidia-garak>
notes … through it. | 2026-12-01: the CVE-2026-125958 disclosure (2026-11-30) reads with `extract` and is the source of an update record on 2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline.

## snyk-research — Snyk Security Research [standard/active, new, lookback 26 h, rss, rel B]
url https://snyk.io/blog/ · feed https://snyk.io/blog/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-16 What Building the Snyk Software Factory Taught Us <https://snyk.io/blog/building-snyk-software-factory-ai-agents/>
notes …2026-09-29: rss_url pinned to https://snyk.io/blog/feed/ (fetch_method is rss but the feed lived only in the notes, so it never reached the research slice). (2026-09-29 operator-directed setup review)

## socket-dev-blog — Socket Security (socket.dev blog) [standard/active, new, lookback 26 h, rss, rel B]
url https://socket.dev/blog · feed https://socket.dev/api/blog/feed.atom
probe: new, 1 unseen in-window item(s)
  - 2026-12-16 Rhys Arkins Joins Socket as Head of Product, Autonomous Remediation <https://socket.dev/blog/rhys-arkins-joins-socket?utm_medium=feed>
notes … (S4): `extract https://socket.dev/blog/litellm-attack-timeline` returns only the first paragraph (852 chars, article body is client-rendered); WebFetch read the full post. Recipe note for the record.

## tenable-research — Tenable Research [standard/active, new, lookback 26 h, rss, rel B]
url https://www.tenable.com/blog · feed https://feeds.feedburner.com/tenable/qaXL
probe: new, 2 unseen in-window item(s)
  - 2026-12-16 Tenable One achieves FedRAMP High “In Process” designation, with final authorization expected in 2027’s first half <https://www.tenable.com/blog/tenable-one-fedramp-high-in-process>
  - 2026-12-16 Oracle24Shell (CVE-2026-127507): Frequently asked questions about remote code execution vulnerability in Oracle Database <https://www.tenable.com/blog/oracle24shell-cve-2026-127507-frequently-asked-questions-about-remote-code-execution> [covered? CVE-2026-127507 → 2026-12-16/oracle-december-2026-critical-security-patch-update-27-cves (publisher cited, dated after its last update)]
notes …with zero static post links, but the shell itself advertises the real feed: rss_url set to https://feeds.feedburner.com/tenable/qaXL (verified: 10 full-body dated items). fetch_method switched to rss.

## vulncheck — VulnCheck [standard/active, new, lookback 26 h, rss, rel B]
url https://www.vulncheck.com/blog · feed https://www.vulncheck.com/feed/blog/atom.xml
probe: new, 2 unseen in-window item(s)
  - 2026-12-16 ICTBroadcast: A Callback With No Caller ID <https://www.vulncheck.com/blog/ictbroadcast-response-php-unauthenticated-sql-injection>
  - 2026-12-16 From one SBOM line to a patch plan: tracing PHP2Shell through VulnCheck Package Intelligence <https://www.vulncheck.com/blog/php2shell-package-intelligence> [covered? php2shell → 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november (publisher not cited, dated after its last update)]
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## zdi — Zero Day Initiative [standard/active, new, lookback 26 h, rss, rel B]
url https://www.zerodayinitiative.com/blog/ · feed https://www.thezdi.com/blog?format=rss
probe: new, 1 unseen in-window item(s)
  - 2026-12-16 The Apple Security Update Review for December 2026 <https://www.thezdi.com/blog/2026/12/15/the-apple-security-update-review-for-december-2026>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## wordfence — Wordfence Threat Intelligence [standard/active, new, lookback 26 h, rss, rel B]
url https://www.wordfence.com/blog/ · feed https://www.wordfence.com/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-16 Building Custom WordPress Plugins and Themes: What to Test and Why <https://www.wordfence.com/blog/2026/12/building-custom-wordpress-plugins-and-themes-what-to-test-and-why/>
notes …article-body recipe. | 2026-10-18 (S3): the feed https://www.wordfence.com/feed/ works directly and surfaced the Rank Math PSA within hours; `extract` of the blog is served through the metered reader.

## tp-link-omada-psirt — TP-Link / Omada Networks PSIRT [standard/candidate, new, lookback 26 h, bridge, rel A]
url https://support.omadanetworks.com/en/bulletin/?bulletinsResourceTypeIdList=1111 · recipe `enisa-euvd vendor TP-Link --days 7 --feed`, probed as `enisa-euvd vendor TP-Link --days 7 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 1 unseen in-window item(s)
  - 2026-12-16 TP-Link Systems Inc.: TP-Link Systems Inc. Archer AX21 v5.46; TP-Link Systems Inc. Archer AX23 v2 · 1 CVE(s) CVE-2026-126538 · max 8.5 <https://www.tp-link.com/us/support/download/archer-ax21/#Firmware>
notes …days, one item per advisory they cite (health_cmd). EUVD carries a CNA's records within hours of the advisory and at any score, where the S1 EUVD window stops at 9.0. Read the advisory the item links.

## siemens-productcert — Siemens ProductCERT security advisories [standard/active, new, lookback 26 h, rss, rel A]
url https://cert-portal.siemens.com/productcert/ · feed https://cert-portal.siemens.com/productcert/rss/advisories.atom
probe: new, 3 unseen in-window item(s)
  - 2026-12-16 SSA-750527 V1.0: DLL Sideloading Vulnerability in Siemens Software Center Installer <https://cert-portal.siemens.com/productcert/html/ssa-750527.html>
  - 2026-12-16 SSA-376555 V1.0: Hard-Coded Credentials Authentication Bypass in SICAM FSI Manager Before V1.5.0 <https://cert-portal.siemens.com/productcert/html/ssa-376555.html>
  - 2026-12-16 SSA-282898 V1.0: Insufficiently Protected Credential Vulnerability in Mendix Forgot Password Module <https://cert-portal.siemens.com/productcert/html/ssa-282898.html>
notes …26-11-29 intel run (S1): `extract` drops the first (product) column of the affected-products table; read the raw HTML with `url --direct` to get product names, the revision history survives `extract`.

## watchguard-psirt — WatchGuard PSIRT [standard/active, new, lookback 26 h, bridge, rel A]
url https://psirt.watchguard.com/ · recipe `enisa-euvd vendor WatchGuard --days 7 --feed`, probed as `enisa-euvd vendor WatchGuard --days 7 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 1 unseen in-window item(s)
  - 2026-12-16 WatchGuard: WatchGuard Agent · 5 CVE(s) CVE-2026-139946, CVE-2026-139959, CVE-2026-139960, CVE-2026-139961 and 1 more · max 8.5 <https://psirt.watchguard.com/CVE-2026-139946>
notes …days, one item per advisory they cite (health_cmd). EUVD carries a CNA's records within hours of the advisory and at any score, where the S1 EUVD window stops at 9.0. Read the advisory the item links.

## citrix-netscaler-security-bulletins — Citrix / Cloud Software Group, NetScaler security bulletins and Security Updates blog [standard/active, new, lookback 26 h, rss, rel A]
url https://community.citrix.com/techzone-blogs/110_security-updates/ · feed https://community.citrix.com/rss/3-citrix-tech-zone-blogs.xml/
probe: new, 1 unseen in-window item(s)
  - 2026-12-17 How Do I: Migrate to Post Quantum Cryptography on NetScaler? <https://community.citrix.com/techzone-blogs/netscaler/how-do-i-migrate-to-post-quantum-cryptography-on-netscaler-r1673/> [covered? netscaler → 2026-12-12/netscaler-adc-and-gateway-bulletin-ctx697390-four-critical (publisher not cited, dated after its last update); netscaler → 2026-12-11/plume-castle-flashhill-bootkit-on-netscaler-and-coldstart (publisher not cited, dated after its last update)]
notes …ll post text. | 2026-11-13 run: `url --direct https://support.citrix.com/external/article/CTX<id>` returns the server-rendered bulletin; the per-CVE table is only in the jina text of the kbsearch URL.

## cccs-alerts — Canadian Centre for Cyber Security, alerts and advisories feed [standard/active, new, lookback 26 h, rss, rel A]
url https://www.cyber.gc.ca/en/alerts-advisories · feed https://www.cyber.gc.ca/api/cccs/atom/v1/get?feed=alerts_advisories&lang=en
probe: new, 9 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items cccs-alerts` lists them)
  - 2026-12-16 Nokia security advisory (AV26-1274) <https://cyber.gc.ca/en/alerts-advisories/nokia-security-advisory-av26-1274>
  - 2026-12-16 Cisco security advisory (AV26-1273) – Update 1 <https://cyber.gc.ca/en/alerts-advisories/cisco-security-advisory-av26-1273>
  - 2026-12-16 SAP security advisory – November 2026 monthly rollup (AV26-1137) – Update 1 <https://cyber.gc.ca/en/alerts-advisories/sap-security-advisory-november-2026-monthly-rollup-av26-1137>
  - 2026-12-16 F5 security advisory (AV26-461) - Update 1 <https://cyber.gc.ca/en/alerts-advisories/f5-security-advisory-av26-461>
  - 2026-12-16 Fortinet security advisory (AV26-1256) – Update 2 <https://cyber.gc.ca/en/alerts-advisories/fortinet-security-advisory-av26-1256>
  - 2026-12-16 JetBrains security advisory (AV26-1272) <https://cyber.gc.ca/en/alerts-advisories/jetbrains-security-advisory-av26-1272> [covered? jetbrains → 2026-12-02/jetbrains-teamcity-on-premises-cve-2026-136858 (publisher not cited, dated after its last update)]
  - 2026-12-16 Google security advisory (AV26-1271) <https://cyber.gc.ca/en/alerts-advisories/google-security-advisory-av26-1271>
  - 2026-12-16 Oracle Corporation security advisory (AV26-1270) <https://cyber.gc.ca/en/alerts-advisories/oracle-corporation-security-advisory-av26-1270>
  - 2026-12-16 SolarWinds security advisory (AV26-1269) <https://cyber.gc.ca/en/alerts-advisories/solarwinds-security-advisory-av26-1269>
notes …raw HTML with the text inside. | 2026-10-09 (2026-10-09T0255Z-intel): promoted candidate to active: cited by published entries from the promotion-due count in the state digest (sources.promotion_due).

## sonicwall-psirt — SonicWall PSIRT [standard/active, new, lookback 26 h, rss, rel A]
url https://psirt.global.sonicwall.com/vuln-list · feed https://psirtapi.global.sonicwall.com/api/v1/feed/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-16 SonicWall Email Security Capture ATP Console affected by multiple vulnerabilities <https://psirt.global.sonicwall.com/vuln-detail/SNWLID-2026-0023>
notes …ID-YYYY-NNNN` returns JSON with the affected_products and fixed_software tables, credits and revision_history (extract drops the tables). fetch_method moves from jina (key pool dead, HTTP 402) to rss.

## drupal-security — Drupal Security Team [standard/active, new, lookback 26 h, rss, rel A]
url https://www.drupal.org/security · feed https://www.drupal.org/security/all/rss.xml
probe: new, 7 unseen in-window item(s)
  - 2026-12-16 JSON:API Search API - Moderately critical - Information disclosure - SA-CONTRIB-2026-0421 <https://www.drupal.org/sa-contrib-2026-0421>
  - 2026-12-16 REST Log - Moderately critical - Information disclosure - SA-CONTRIB-2026-0420 <https://www.drupal.org/sa-contrib-2026-0420>
  - 2026-12-16 Key auth - Moderately critical - Access bypass - SA-CONTRIB-2026-0419 <https://www.drupal.org/sa-contrib-2026-0419>
  - 2026-12-16 GraphQL Core Schema - Moderately critical - Information disclosure - SA-CONTRIB-2026-0418 <https://www.drupal.org/sa-contrib-2026-0418>
  - 2026-12-16 JSON:API Resources - Critical - Information disclosure - SA-CONTRIB-2026-0417 <https://www.drupal.org/sa-contrib-2026-0417>
  - 2026-12-16 GraphQL - Less critical - Access bypass - SA-CONTRIB-2026-0416 <https://www.drupal.org/sa-contrib-2026-0416>
  - 2026-12-16 Drupal core - Critical - Information disclosure - SA-CORE-2026-020 <https://www.drupal.org/sa-core-2026-020>
notes …e to every in-container transport; the RSS feed https://www.drupal.org/security/all/rss.xml carries the risk line (score, exploit rating, affected versions, CVE) for each SA and is the working recipe.

## php-net-news — PHP (php.net news archive, security announcements) [standard/active, new, lookback 26 h, bridge, rel A]
url https://www.php.net/archive/2026.php · feed https://www.php.net/feed.atom
probe: new, 1 unseen in-window item(s)
  - 2026-12-16 Upcoming Critical PHP Security Release <https://www.php.net/index.php#2026-12-16-1>
notes …record every fire instead of waiting for rotation (60 dated items, newest 2026-11-26). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## jfrog-security-research — JFrog Security Research [standard/active, new, lookback 26 h, rss, rel B]
url https://research.jfrog.com/ · feed https://research.jfrog.com/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-16 New evasion method spotted in PyPI: the malicious pickle in asyn-scan <https://research.jfrog.com/post/port-scanner-to-telegram-backdoor/>
notes …d article bodies read with `extract`. Candidate: promote to active after 3 contributing runs. | 2026-10-29: promoted to active (promotion_due: cited by published entries from 3 or more distinct runs).

## veeam-kb-security — Veeam Knowledge Base (security bulletins) [standard/active, new, lookback 26 h, rss, rel A]
url https://www.veeam.com/knowledge-base.html?type=security · feed https://www.veeam.com/services/open/kb/rss-feed
probe: new, 1 unseen in-window item(s), 3 already cited, 2 triaged and dropped by an earlier fire (`--items veeam-kb-security` lists them)
  - 2026-12-16 List of Security Fixes and Improvements in Veeam Kasten for Kubernetes <https://www.veeam.com/kb4825>
notes …f works (`feed https://www.veeam.com/services/open/kb/rss-feed 10` returns dated items) and carries the 'Vulnerabilities Resolved in ...' bulletins among them, so content_scope is set to general-news.

## safedep — SafeDep (open-source supply-chain research) [standard/active, new, lookback 26 h, rss, rel B]
url https://safedep.io/blog · feed https://safedep.io/rss.xml
probe: new, 2 unseen in-window item(s)
  - 2026-12-16 ARTEX in the Wild: AI Pentest Agents Are Now Running Supply Chain Attacks <https://safedep.io/blog/artex-in-the-wild>
  - 2026-12-16 Redis CI Attack, Commit by Commit: 27 Secret-Dumping Workflows in 15 Minutes <https://safedep.io/blog/redis-ci-attack>
notes … `extract` reads each post. Candidate: promote to active after 3 contributing runs. | 2026-10-30 (2026-10-30T0255Z-intel): promoted to active, cited by published entries from at least 3 distinct runs.

## aws-security-bulletins — AWS Security Bulletins [standard/active, new, lookback 26 h, rss, rel A]
url https://aws.amazon.com/security/security-bulletins/ · feed https://aws.amazon.com/security/security-bulletins/feed/
probe: new, 3 unseen in-window item(s)
  - 2026-12-16 CVE-2026-149930 - Command injection through alias arguments in AWS CLI on Windows <https://aws.amazon.com/security/security-bulletins/rss/2026-224-aws/>
  - 2026-12-16 CVE-2026-151802 - Field-Level Security Bypass via terms_lookup Document-Level Security in OpenSearch Security Plugin <https://aws.amazon.com/security/security-bulletins/rss/2026-222-aws/>
  - 2026-12-16 CVE-2026-152905 - Incomplete list of approval-required options for trusted commands in Kiro CLI <https://aws.amazon.com/security/security-bulletins/rss/2026-221-aws/>
notes …open items. Candidate: promote to active after 3 contributing runs. | 2026-11-24 intel fire (v4.25): promoted candidate to active: cited by 3 or more distinct runs (state digest sources.promotion_due)

## oss-security — oss-security mailing list (openwall.com) [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.openwall.com/lists/oss-security/ · feed https://seclists.org/rss/oss-sec.rss
probe: new, 15 unseen in-window item(s) · the feed reaches back only to 2026-12-16T17:51Z: read the listing for what the source published between the lookback start and then
  - 2026-12-16 RE: CVE-2026-145930 "Dirty Wrap": Linux privilege escalation on every kernel from v4.20 (2018) to v7.4-rc6 <https://seclists.org/oss-sec/2026/q4/1228>
  - 2026-12-16 Re: glib Vulnerability Report Question <https://seclists.org/oss-sec/2026/q4/1227>
  - 2026-12-16 Re: glib Vulnerability Report Question <https://seclists.org/oss-sec/2026/q4/1226>
  - 2026-12-16 CVE-2026-154630: Apache Grails GSP Core, Apache Grails Layout, Apache Grails SiteMesh 3, Apache Grails Views Core, Grails GSP, Grails Web SiteMesh, Grails Views Core: Path traversal and resource schem <https://seclists.org/oss-sec/2026/q4/1225>
  - 2026-12-16 Clone versions before 0.53 for Perl (7 CVEs) <https://seclists.org/oss-sec/2026/q4/1224>
  - 2026-12-16 HTTP-Message-Signature for Perl (3 CVEs) <https://seclists.org/oss-sec/2026/q4/1223>
  - 2026-12-16 [OSSA-2026-059] OpenStack Manila: Manila IPv6 access rule injection exposes NFS server root file system (CVE-2026-pending) <https://seclists.org/oss-sec/2026/q4/1222>
  - 2026-12-16 [kubernetes] CVE-2026-153332: @kubernetes/client-node legacy gcp and azure auth providers bypass ExecCredentialPluginPolicy <https://seclists.org/oss-sec/2026/q4/1221>
  - 2026-12-16 glib Vulnerability Report Question <https://seclists.org/oss-sec/2026/q4/1220>
  - 2026-12-16 [OSSA-2026-052] OpenStack keystonemiddleware: ReDoS in AppCred access_rules processing (CVE-2026-131922) Errata 2 <https://seclists.org/oss-sec/2026/q4/1219>
  - 2026-12-16 Re: CVE-2026-145930 "Dirty Wrap": Linux privilege escalation on every kernel from v4.20 (2018) to v7.4-rc6 <https://seclists.org/oss-sec/2026/q4/1218>
  - 2026-12-16 Re: [SECURITY ADVISORY] GNU SASL SECURID server-side out-of-bounds with malicious input from unauthenticated client <https://seclists.org/oss-sec/2026/q4/1217>
  - … 3 more: `python3 tools/plan_sweep.py <run-id> --items oss-security`
notes …s about a day or less, so the probe marks it partial when it falls short: read the openwall day index for the rest. Cite the openwall or seclists message URL. | 2026-12-03 (platform review): the month index https://www.openwall.com/lists/oss-security/<YYYY>/<MM>/ reads cleanly with extract and lists every post of the month (from the demoted duplicate openwall-oss-security, 2026-12-02T2049Z-intel).

## picus-security-blog — Picus Security Blog [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.picussecurity.com/resource/blog · recipe `sitemap https://www.picussecurity.com/sitemap.xml --prefix https://www.picussecurity.com/resource/blog/`
probe: new, 5 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items picus-security-blog` lists them) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-16 how to measure a ctem program kpis roi and security posture <https://www.picussecurity.com/resource/blog/how-to-measure-a-ctem-program-kpis-roi-and-security-posture>
  - 2026-12-16 ai red teaming vs penetration testing what each proves and when to use them <https://www.picussecurity.com/resource/blog/ai-red-teaming-vs-penetration-testing-what-each-proves-and-when-to-use-them>
  - 2026-12-16 n0n ransomware explained ai assisted extortion and credential led intrusions <https://www.picussecurity.com/resource/blog/n0n-ransomware-explained-ai-assisted-extortion-and-credential-led-intrusions>
  - 2026-12-16 cve 2026 142748 nemesiis asp net unauthenticated rce explained <https://www.picussecurity.com/resource/blog/cve-2026-142748-nemesiis-asp-net-unauthenticated-rce-explained> [covered? CVE-2026-142748 → 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net (publisher not cited, older than its last update)] [listed before: its lastmod moved, not a new post]
  - 2026-12-16 best ai red teaming tools in 2027 open source options compared <https://www.picussecurity.com/resource/blog/best-ai-red-teaming-tools-in-2027-open-source-options-compared> [listed before: its lastmod moved, not a new post]
notes …urce` lists the posts. | 2026-12-02 (platform review, v4.40): health_cmd is a sitemap scoped to the publication path, so plan_sweep probes this feedless source and source_health reads the same listing

## censys-advisories — Censys (rapid-response advisories) [standard/active, new, lookback 26 h, bridge, rel B]
url https://censys.com/advisory/n-able-n-central/ · recipe `sitemap https://censys.com/advisory-sitemap.xml --prefix https://censys.com/advisory/`
probe: new, 3 unseen in-window item(s) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-17 cve 2026 131524 <https://censys.com/advisory/cve-2026-131524/>
  - 2026-12-16 cve 2026 127507 <https://censys.com/advisory/cve-2026-127507/> [covered? CVE-2026-127507 → 2026-12-16/oracle-december-2026-critical-security-patch-update-27-cves (publisher not cited, dated after its last update)]
  - 2026-12-16 cve 2026 140097 <https://censys.com/advisory/cve-2026-140097/> [covered? CVE-2026-140097 → 2026-12-12/cve-2026-140097-vite-dev-server-request-injection-reads (publisher not cited, dated after its last update)]
notes …itemap. | 2026-12-06 health_cmd: the advisory sitemap (184 pages, dated by lastmod) makes the record probeable; the record URL stays one advisory page. Prompted by the 2026-12-06T0355Z-intel retro R5.

## redhat-product-security-cve — Red Hat Product Security (CVE pages and RHSA errata) [standard/active, new, lookback 26 h, bridge, rel A]
url https://access.redhat.com/security/cve/cve-2026-123710 · recipe `redhat-cve --days 14 --feed`, probed as `redhat-cve --days 14 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 2 unseen in-window item(s)
  - 2026-12-16 kernel: kernel: Out-of-bounds memory write in NVMe over TCP target via header digest enabling (CVE-2026-146213, Red Hat critical, CVSS 9.8) <https://access.redhat.com/security/cve/cve-2026-146213>
  - 2026-12-16 389-ds-base: 389-ds-base: dynamic-certificate backend allows unauthenticated modification of the NSS certificate trust store (CVE-2026-137554, Red Hat critical, CVSS 9.8) <https://access.redhat.com/security/cve/cve-2026-137554>
notes …quiet days (the recipe lists Red Hat critical and important CVEs only) and the health check read the empty list as a shell; a 14-day window returns the current items (newest 2026-12-09 on 2026-12-13).

## github-blog-git — GitHub Blog (Git security announcements) [standard/active, new, lookback 26 h, bridge, rel A]
url https://github.blog/open-source/git/ · recipe `feed https://github.blog/open-source/git/feed/`
probe: new, 1 unseen in-window item(s)
  - 2026-12-16 How to use evals to make GitHub Copilot more effective <https://blog.github.com/ai-and-ml/github-copilot/how-to-use-evals-to-make-github-copilot-more-effective/>
notes … distinct runs (state digest promotion_due). | 2026-12-06 health_cmd: the category's WordPress feed reads cleanly and is dated. Prompted by the platform review of 2026-12-06 (unprobed active records).

## cis-msisac-advisories — Center for Internet Security (MS-ISAC) Cybersecurity Advisories [standard/candidate, new, lookback 26 h, rss, rel B]
url https://www.cisecurity.org/advisory · feed https://www.cisecurity.org/feed/advisories
probe: new, 3 unseen in-window item(s)
  - 2026-12-16 Multiple Vulnerabilities in Cisco Products Could Allow for Arbitrary Code Execution <https://www.cisecurity.org/advisory/multiple-vulnerabilities-in-cisco-products-could-allow-for-arbitrary-code-execution_2026-160>
  - 2026-12-16 Multiple Vulnerabilities in Google Chrome Could Allow for Arbitrary Code Execution <https://www.cisecurity.org/advisory/multiple-vulnerabilities-in-google-chrome-could-allow-for-arbitrary-code-execution_2026-159>
  - 2026-12-16 Multiple Vulnerabilities in Oracle Products Could Allow for Arbitrary Code Execution <https://www.cisecurity.org/advisory/multiple-vulnerabilities-in-oracle-products-could-allow-for-arbitrary-code-execution_2026-158>
notes …l) and gives a dated cross-vendor release calendar that doubles as a scheduled-release check for S1. An aggregator of vendor advisories, so reliability B and each item traces to the vendor's own page.

## broadcom-vmware-security-advisories — Broadcom security advisories (VMware VMSA, Tanzu, Symantec, CA enterprise software) [standard/active, new, lookback 26 h, api, rel A]
url https://support.broadcom.com/web/ecx/security-advisory?segment=VC · recipe `broadcom 20 --feed`, probed as `broadcom 20 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 20 unseen in-window item(s), 3 whose every CVE an entry covers
  - 2026-12-16 Product Release Advisory - VMware Tanzu for Apache ZooKeeper on Tanzu Platform 11.0.3 (Critical, 0 CVEs) <https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/40158>
  - 2026-12-16 Product Release Advisory - VMware Tanzu for Postgres on Tanzu Platform 11.0.3 (High, 0 CVEs) <https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/40157>
  - 2026-12-16 Product Release Advisory - VMware Tanzu for Postgres on Tanzu Platform 10.4.5 (Critical, 0 CVEs) <https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/40156>
  - 2026-12-16 Product Release Advisory - VMware Kubernetes Service Provider on Tanzu Platform 11.0.3 (High, 0 CVEs) <https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/40155>
  - 2026-12-16 Product Release Advisory - VMware Tanzu for VictoriaMetrics on Tanzu Platform 11.0.3 (Critical, 0 CVEs) <https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/40154>
  - 2026-12-16 Product Release Advisory - VMware Tanzu for Versity S3 Gateway on Tanzu Platform 11.0.3 (Critical, 0 CVEs) <https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/40153>
  - 2026-12-16 Product Release Advisory - VMware Tanzu for Valkey Operator for VMware Tanzu Platform 11.0.3 (Critical, 0 CVEs) <https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/40152>
  - 2026-12-16 Product Release Advisory - Tanzu Kubernetes Grid Integrated Edition (TKGi) - Mgmt Console 1.27.0 (High, 0 CVEs) <https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/40151>
  - 2026-12-16 Product Release Advisory - Tanzu Kubernetes Grid Integrated Edition (TKGi) - Mgmt Console 1.26.5 (Critical, 0 CVEs) <https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/40150>
  - 2026-12-16 Product Release Advisory - VMware Tanzu for Telegraf™ on Tanzu Platform 11.0.3 (Critical, 0 CVEs) <https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/40149>
  - 2026-12-16 Product Release Advisory - Platform Services for VMware Tanzu Platform 11.0.4 (Critical, 0 CVEs) <https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/40148>
  - 2026-12-16 Product Release Advisory - Platform Services for VMware Tanzu Platform 10.4.10 (Critical, 0 CVEs) <https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/40147>
  - … 8 more: `python3 tools/plan_sweep.py <run-id> --items broadcom-vmware-security-advisories`
notes … `extract`. Symantec's and some IMS ones redirect to a Broadcom sign-in (2026-12-03: 39897, 39845, 39632): the listing line is the lead, the CVE's EUVD record or the product's KB article the citation.

## ubuntu-usn — Ubuntu Security Notices (Canonical) [standard/active, new, lookback 26 h, rss, rel A]
url https://ubuntu.com/security/notices · feed https://ubuntu.com/security/notices/rss.xml
probe: new, 10 unseen in-window item(s) · the feed reaches back only to 2026-12-16T23:34Z: read the listing for what the source published between the lookback start and then
  - 2026-12-17 USN-9877-1: kdcproxy vulnerabilities <https://ubuntu.com/security/notices/USN-9877-1>
  - 2026-12-17 USN-9876-1: Keystone Middleware vulnerabilities <https://ubuntu.com/security/notices/USN-9876-1>
  - 2026-12-17 USN-9875-1: GNU Chess vulnerabilities <https://ubuntu.com/security/notices/USN-9875-1>
  - 2026-12-17 USN-9874-1: Murano Client vulnerability <https://ubuntu.com/security/notices/USN-9874-1>
  - 2026-12-17 USN-9873-1: pylxd vulnerability <https://ubuntu.com/security/notices/USN-9873-1>
  - 2026-12-16 USN-9870-1: cookie-signature vulnerability <https://ubuntu.com/security/notices/USN-9870-1>
  - 2026-12-16 USN-9869-1: nvi vulnerability <https://ubuntu.com/security/notices/USN-9869-1>
  - 2026-12-16 USN-9865-1: game-music-emu vulnerabilities <https://ubuntu.com/security/notices/USN-9865-1>
  - 2026-12-16 USN-9867-1: shadow vulnerability <https://ubuntu.com/security/notices/USN-9867-1>
  - 2026-12-16 USN-9872-1: kafka-python vulnerabilities <https://ubuntu.com/security/notices/USN-9872-1>
notes … kernel rows the store covers (Java4Shell USNs of 2026-11-18, nginx USN-9159-1 of 2026-11-19). The RSS feed parses with dated items on the direct transport; the per-CVE page https://ubuntu.com/security/CVE-<id> lists fixed builds per release and reads with `extract`. | 2026-11-24 intel fire (v4.25): promoted candidate to active: cited by 3 or more distinct runs (state digest sources.promotion_due)

## nsm-no — Nasjonal sikkerhetsmyndighet (NSM, Norway) [standard/candidate, new, lookback 26 h, rss, rel A]
url https://nsm.no/aktuelt/ · feed https://nsm.no/rss/alle-oppdateringer-fra-nsm/
probe: new, 1 unseen in-window item(s)
  - 2026-12-16 Kritisk sårbarhet i Cisco VPN for ASA og FTD <https://nsm.no/fagomrader/digital-sikkerhet/digital-hendelseshandtering/varsler-fra-nsm/kritisk-sarbarhet-i-cisco-vpn-for-asa-og-ftd>
notes … Norwegian national security authority; its 2026-11-20 post on the Azure API Management exploitation is the primary of a published entry. Feed verified; pages read with extract (Norwegian, translate).

## watchtowr-intelligence — watchTowr Intel (Rapid Reaction bulletins and Vulnerability FAQ pages) [standard/active, new, lookback 26 h, bridge, rel B]
url https://watchtowr.com/intelligence/ · feed https://watchtowr.com/feed/
probe: new, 6 unseen in-window item(s)
  - 2026-12-17 Zero-Day Vulnerability Response: What “Fast” Should Mean Before a Patch Exists <https://watchtowr.com/resources/zero-day-vulnerability-response/>
  - 2026-12-17 What Is Exposure Management? EASM vs CTEM vs PEM Explained <https://watchtowr.com/resources/what-is-exposure-management/>
  - 2026-12-17 What Is Attack Surface Management (ASM)? <https://watchtowr.com/resources/what-is-attack-surface-management/>
  - 2026-12-16 Frequently Asked Questions About the SAP NetWeaver AS ABAP and ABAP Platform Improper Verification of Cryptographic Signature (CVE-2026-120017) <https://watchtowr.com/intelligence/sap-netweaver-as-abap-and-platform-cve-2026-120017-faq/> [covered? CVE-2026-120017 (older entry) → 2026-11-10/sap-november-2026-cna-records-four-unauth-cvss-10-rows (publisher not cited)]
  - 2026-12-16 Frequently Asked Questions About the Fortinet FortiWeb Path Traversal (CVE-2026-142383) <https://watchtowr.com/intelligence/fortinet-fortiweb-cve-2026-142383-faq/> [covered? CVE-2026-142383 → 2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path (publisher not cited, dated after its last update)]
  - 2026-12-16 Frequently Asked Questions About the Cisco Secure Firewall Adaptive Security Appliance (ASA) Software and Secure Firewall Threat Defense (FTD) Software Heap-based Buffer Overflow (CVE-2026-131524) <https://watchtowr.com/intelligence/cisco-secure-firewall-adaptive-security-appliance-asa-software-and-threat-defense-ftd-cve-2026-131524-faq/>
notes … record every fire instead of waiting for rotation (9 dated items, newest 2026-11-26). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## debian-security-tracker — Debian Security Tracker [standard/active, new, lookback 26 h, bridge, rel A]
url https://security-tracker.debian.org/tracker/ · feed https://www.debian.org/security/dsa · recipe `extract https://security-tracker.debian.org/tracker/CVE-2026-99362`
probe: new, 3 unseen in-window item(s)
  - 2026-12-16 DSA-6718-1 ark - security update <https://lists.debian.org/debian-security-announce/2026/msg00641.html>
  - 2026-12-16 DSA-6717-1 puppetserver - security update <https://lists.debian.org/debian-security-announce/2026/msg00640.html>
  - 2026-12-16 DSA-6716-1 linux - security update <https://lists.debian.org/debian-security-announce/2026/msg00639.html>
notes …6-12-14 (S1): lists.debian.org and www.debian.org DSA pages answer extract with a proof-of-work challenge; extract security-tracker.debian.org/tracker/DSA-<n>-1 lists the DSA's CVEs and fixed version.

## anthropic-research — Anthropic (anthropic.com/research), security research and disclosure writeups [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.anthropic.com/research · recipe `sitemap https://www.anthropic.com/sitemap.xml --prefix https://www.anthropic.com/research/`
probe: new, 2 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items anthropic-research` lists them) — an earlier fire's probe listed every unseen page: each lastmod moved on an old page, a revision or a re-save, so open one only where a revision would matter (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-16 measuring capabilities pacing frontier <https://www.anthropic.com/research/measuring-capabilities-pacing-frontier> [listed before: its lastmod moved, not a new post]
  - 2026-12-16 acceleration in ai capabilities <https://www.anthropic.com/research/acceleration-in-ai-capabilities> [listed before: its lastmod moved, not a new post]
notes …ns) | 2026-12-03 (platform review): the probe reads the site's sitemap under the blog path, slug titles and lastmod dates, so a re-saved old post can show as new (take each post's date from its page).

## rapid7-etr — Rapid7 Emergent Threat Response [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.rapid7.com/blog/tag/emergent-threat-response/ · feed https://www.rapid7.com/blog/tag/emergent-threat-response/rss/
probe: new, 1 unseen in-window item(s)
  - 2026-12-16 CVE-2026-131524, Critical RCE Vulnerability in Cisco ASA and FTD <https://www.rapid7.com/blog/post/etr-cve-2026-131524-critical-rce-vulnerability-in-cisco-asa-and-ftd>
notes …ndor advisories first (S1 proposal, 2026-12-02 run). | 2026-12-02 2026-12-02 run 2026-12-02T1507Z-intel: promoted candidate to active (promotion_due: cited by published entries from 32 distinct runs).

## jetbrains-teamcity-blog — JetBrains TeamCity blog (blog.jetbrains.com/teamcity) [standard/active, new, lookback 26 h, rss, rel A]
url https://blog.jetbrains.com/teamcity/ · feed https://blog.jetbrains.com/teamcity/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-16 8 Best Self-Hosted CI/CD Tools for 2027 <https://blog.jetbrains.com/teamcity/2026/12/best-self-hosted-ci-cd-tools/>
notes …ire), then `extract <link>`. | 2026-12-04 (2026-12-04T0355Z-intel): promoted candidate to active, cited by published entries from 4 distinct runs (latest 2026-12-02T2329Z-intel; sources.promotion_due)

## euvd-exploited-vendor-watch — ENISA EUVD vendor watch (exploited edge, file-transfer, remote-access, webmail, print, identity, collaboration and AI-serving products without a feed) [standard/active, new, lookback 26 h, api, rel A]
url https://euvd.enisa.europa.eu/search · recipe `enisa-euvd vendor Progress Software SolarWinds Roundcube Fortra Juniper Networks Barracuda Networks BeyondTrust Commvault Cleo CrushFTP Gladinet SimpleHelp RARLAB CyberArk Nextcloud Moodle Jenkins PaperCut Ubiquiti SmarterTools geoserver Ping Identity Omnissa ownCloud ONLYOFFICE TrueConf Sangoma FreePBX Hikvision Ahsay Kentico BerriAI langflow --days 7 --feed`, probed as `enisa-euvd vendor Progress Software SolarWinds Roundcube Fortra Juniper Networks Barracuda Networks BeyondTrust Commvault Cleo CrushFTP Gladinet SimpleHelp RARLAB CyberArk Nextcloud Moodle Jenkins PaperCut Ubiquiti SmarterTools geoserver Ping Identity Omnissa ownCloud ONLYOFFICE TrueConf Sangoma FreePBX Hikvision Ahsay Kentico BerriAI langflow --days 7 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 1 unseen in-window item(s)
  - 2026-12-16 Barracuda Networks: Barracuda Networks Email Security Gateway (ESG) · 1 CVE(s) CVE-2026-151754 · max 9.2 <https://trust.barracuda.com/security/cve-2026-151754>
notes …ne-security-advisories), so the earlier remark that Zoho is covered through manageengine-metal no longer holds. Thirty-three vendors read in 14 s and listed 15 advisories for the 7 days to 2026-12-07.

## ccb-belgium — Centre for Cybersecurity Belgium (CCB) [standard/active, rotation, lookback 49 h, bridge, rel A]
url https://ccb.belgium.be/advisories
notes …ct. | 2026-10-25 (S1): `extract https://ccb.belgium.be/advisories` returns only date lines without titles or hrefs; the raw `url` fetch exposes /advisories/<slug> hrefs and each warning page then reads with `extract`. | 2026-12-06 extract and url --direct 403 (Akamai), WebFetch 403; `fetch_source.py url <advisories URL>` without --direct (reader fallback) lists /advisories/<slug> hrefs with dates.

## calif-codex — Calif / Codex security research (blog.calif.io) [standard/active, rotation, lookback 26 h, bridge, rel B]
url https://calif.io/research · feed https://blog.calif.io/feed · recipe `extract https://calif.io/research`
probe: stale-feed — 2026-10-16
notes …ce.py extract https://calif.io/research` is a clean dated listing and a better recipe than the Substack feed (feed newest 2026-10-16, listing newest 2026-10-29). | 2026-12-16 2026-12-16 (2026-12-16T0355Z-intel): source_health read the Substack feed (newest 2026-10-16) while the research listing carries Java4Shell (2026-11-17) and OEMpocalypse Part 2 (2026-11-26); health_cmd now reads that listing.

## hivepro-threat-advisories — Hive Pro (threat advisories) [standard/candidate, rotation, lookback 29 h, bridge, rel C]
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
critical (9.0+) published 2026-12-16T00:55 to 2026-12-17T03:55 UTC: 59 record(s), 58 with no CVE in cves_seen
  - Google: 7 records, max 9.6, Google Chrome; Google gRPC Python (grpcio) · CVE-2026-141685, CVE-2026-141800, CVE-2026-141803, CVE-2026-141805, CVE-2026-141806, CVE-2026-148106, CVE-2026-149818 · ref https://chromereleases.googleblog.com/2026/12/stable-channel-update-for-desktop.html (a vendor batch: read the vendor's own bulletin, not each record)
  - n/a: 6 records, max 9.9, hestiacp; n/a PgBouncer · CVE-2026-145678, CVE-2026-145679, CVE-2026-145680, CVE-2026-145683, CVE-2026-154143, CVE-2026-154146 · ref https://vuldb.com/vuln/459398 (a vendor batch: read the vendor's own bulletin, not each record)
  - Tenda: 4 records, max 10.0, Tenda AC18; Tenda AC6 · CVE-2026-153349, CVE-2026-153405, CVE-2026-154139, CVE-2026-154140 · ref https://vuldb.com/vuln/459390 (a vendor batch: read the vendor's own bulletin, not each record)
  - EUVD-2026-158696 CVE-2026-88821 9.2 · Eclipse Foundation Eclipse GlassFish <1.4.1 · published 2026-12-16T16:36 · ref https://gitlab.eclipse.org/security/vulnerability-reports/-/work_items/847#note_8387548 · In Eclipse Grizzly Memcached versions before 1.4.1, the client deserializes cache values whose flags mark them as Java o
  - EUVD-2026-158617 CVE-2026-140986 9.2 · Eclipse Foundation Eclipse GlassFish <5.0.4 · published 2026-12-16T16:31 · ref https://gitlab.eclipse.org/security/vulnerability-reports/-/issues/872 · In Eclipse Grizzly versions before 5.0.4, the HTTP/2 implementation does not decode the rest of a request header block a
  - EUVD-2026-158378 CVE-2026-122002 9.3 · Kong Inc. Kong Mesh 2.14.0 <2.14.7; Kong Inc. Kong Mesh 2.13.0 <2.13.12; Kong Inc. Kong Mesh 2.11.0 <2.11.20 · published 2026-12-16T15:19 · ref https://developer.konghq.com/mesh/changelog/ · Missing authorization in the global control plane of Kong Mesh allows a client that can open a KDS connection to install
  - EUVD-2026-158321 CVE-2026-122034 9.0 · Kong Inc. Kong Mesh 2.11.0 <2.11.20; Kong Inc. Kong Mesh 3.0.0 <3.0.1; Kong Inc. Kong Mesh 2.13.0 <2.13.12 · published 2026-12-16T15:23 · ref https://developer.konghq.com/mesh/changelog/ · Server-side request forgery in the dataplane Envoy admin inspection of Kong Mesh allows a party that controls a connecte
  - EUVD-2026-158930 CVE-2026-153354 9.3 · Wikimedia Foundation Mediawiki - ExternalData Extension <85bb4a561936346d193b96fae26991fd3e7a58d1 · published 2026-12-16T21:01 · ref https://phabricator.wikimedia.org/T448878 · Improper Control of Generation of Code ('Code Injection') vulnerability in Wikimedia Foundation MediaWiki - ExternalData
  - EUVD-2026-158901 CVE-2026-151314 9.3 · Wikimedia Foundation Mediawiki - ExternalData Extension <f3cd4d513d0f5a0c61e2c5ae74635d98eada72f2 · published 2026-12-16T21:00 · ref https://phabricator.wikimedia.org/T435820 · Improper Access Control vulnerability in Wikimedia Foundation MediaWiki - ExternalData Extension. This vulnerability is 
  - EUVD-2026-157843 CVE-2026-125284 9.8 · E4J s.r.l. VikAppointments Services Booking Calendar ≤1.2.23 · published 2026-12-16T08:29 · ref https://www.wordfence.com/threat-intel/vulnerabilities/id/8bf66056-1aab-474f-9f82-8cc75ca29381?source=cve · The VikAppointments Services Booking Calendar plugin for WordPress is vulnerable to Arbitrary File Upload in all version
  - EUVD-2026-157595 CVE-2026-145201 9.8 · E4J s.r.l. VikAppointments Services Booking Calendar ≤1.2.24 · published 2026-12-16T03:29 · ref https://www.wordfence.com/threat-intel/vulnerabilities/id/cfa2b236-c0aa-4c6d-ab47-887262e28adb?source=cve · The VikAppointments Services Booking Calendar plugin for WordPress is vulnerable to Arbitrary File Upload in all version
  - EUVD-2026-159114 CVE-2026-146805 9.3 · tzportfolio.com TZ Portfolio+ extension for Joomla 2.2.5-2.7.3 · published 2026-12-16T22:30 · ref https://www.tzportfolio.com/ · Joomla Extension - tzportfolio.com - Unauthenticated SQL injection in portfolio view in TZ Portfolio+ extension 2.2.5-2.
  - EUVD-2026-159103 CVE-2026-146801 9.3 · tzportfolio.com TZ Portfolio extension for Joomla 4.0.0-4.1.2 · published 2026-12-16T21:47 · ref https://www.tzportfolio.com/ · Joomla Extension - tzportfolio.com - Unauthenticated SQL injection in portfolio and search views in TZ Portfolio extensi
  - EUVD-2026-159117 CVE-2026-154632 9.9 · ? · published 2026-12-16T22:07 · ref https://access.redhat.com/security/cve/CVE-2026-133354 · Source review identified potential credential disclosure in 3scale Operator. Tenant-controlled resource references can m
  - EUVD-2026-158052 CVE-2026-95505 9.3 · ABB WelcomeIP (China) 2.3+; ABB WelcomeIP (China) 1.0; ABB WelcomeIP (China) 2.14 · published 2026-12-16T10:55 · ref https://search.abb.com/library/Download.aspx?DocumentID=9AKK108473A3301&LanguageCode=en&DocumentPartId=&Action=Launch · Use of Hard-coded Credentials vulnerability in ABB WelcomeIP (China). This issue affects WelcomeIP (China): 1.0, 1.08, 2
  - EUVD-2026-159019 CVE-2026-149931 9.4 · Amazon KiroCrew <0.8.0 · published 2026-12-16T20:06 · ref https://github.com/kirodotdev/KiroCrew/releases/tag/v0.8.0 · Incomplete list of disallowed inputs in the workflow script sandbox in Kiro Crew before 0.8.0 might allow a remote unaut
  - EUVD-2026-159209 CVE-2026-154730 9.1 · AnalogJ scrutiny 0.9.0 <0.11.0 · published 2026-12-17T01:25 · ref https://github.com/AnalogJ/scrutiny/pull/1158 · Scrutiny 0.9.0 before 0.11.0 contains a Flux query injection vulnerability that allows unauthenticated attackers to inje
  - EUVD-2026-158841 CVE-2026-151754 9.2 · Barracuda Networks Email Security Gateway (ESG) <9.4.0.033 · published 2026-12-16T19:30 · ref https://trust.barracuda.com/security/cve-2026-151754 · Improper neutralization of special elements used in an OS command in a mail log-related web endpoint in Barracuda Email 
  - EUVD-2026-158613 CVE-2026-131524 10.0 · Cisco Secure Firewall Adaptive Security Appliance (ASA) Software 9.16.3.23; Cisco Secure Firewall Adaptive Security Appliance (ASA) Software 9.22.1.1; Cisco Secure Firewall Adaptive Security Appliance (ASA) Software 9.20.4.7 · published 2026-12-16T16:22 · exploited since 2026-12-16 · ref https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-asaftd-vpn-rce-r4rHZ4QV · A vulnerability in the VPN web server of Cisco Secure Firewall Adaptive Security Appliance (ASA) Software and Cisco Secu
  - EUVD-2026-159121 CVE-2026-154160 10.0 · D-Link DIR-615 5.11RU · published 2026-12-16T22:15 · ref https://vuldb.com/vuln/459408 · A vulnerability was identified in D-Link DIR-615 5.11RU. This vulnerability affects the function FUN_0042cf54 of the fil
  - EUVD-2026-159050 CVE-2026-28706 9.1 · Econolite 03.02.20 · published 2026-12-16T20:44 · ref https://talosintelligence.com/vulnerability_reports/TALOS-2026-2397 · An unsafe default password exists for the Linux root user of Econolite Cobalt 03.02.20. Successful recovery of `/etc/sha
  - EUVD-2026-157968 CVE-2026-121566 9.8 · Gravity Forms ≤3.2.2 · published 2026-12-16T09:33 · ref https://www.wordfence.com/threat-intel/vulnerabilities/id/1974dabf-d8e4-48e5-a52a-4c98cc77c53e?source=cve · The Gravity Forms plugin for WordPress is vulnerable to Remote Code Execution in all versions up to, and including, 3.2.
  - EUVD-2026-158211 CVE-2026-73689 9.3 · ICT Innovations ICTBroadcast <7.3.01 · published 2026-12-16T14:13 · ref https://www.vulncheck.com/blog/ictbroadcast-response-php-unauthenticated-sql-injection · ICTBroadcast before 7.3.01 contains an unauthenticated SQL injection vulnerability in the response.php delivery and inbo
  - EUVD-2026-158237 CVE-2026-142108 9.1 · M-Files Corporation M-Files Server <26.12.18044.8 · published 2026-12-16T14:57 · ref https://empower.m-files.com/security-advisories/CVE-2026-142108 · Improper certificate validation in the LDAP authentication of M-Files Server before versions 26.12.18044.8, 26.8 LTS SR2
  - EUVD-2026-158699 CVE-2026-86568 9.3 · Microchip VSC6815 IStaX <2026.09; Microchip VSC6813 SMBStaX <2026.09; Microchip VSC6810 CEServices <2026.09 · published 2026-12-16T16:41 · ref https://www.microchip.com/en-us/solutions/technologies/embedded-security/how-to-report-potential-product-security-vulnerabilities/ecos-sdk-unauthenticated-stack-based-buffer-overflow-in-session-cookie · A vulnerability in Microchip eCos, Microchip VSC6810 CEServices, Microchip VSC6812 WebStaX, Microchip VSC6813 SMBStaX, a
  - EUVD-2026-157940 CVE-2026-150559 9.9 · Liton Arefin Master Addons for Elementor <3.2.9 · published 2026-12-16T09:09 · ref https://patchstack.com/database/wordpress/plugin/master-addons/vulnerability/wordpress-master-addons-for-elementor-plugin-3-2-9-arbitrary-file-upload-vulnerability?_s_id=cve · Unrestricted Upload of File with Dangerous Type vulnerability in Pixar Labs Master Addons for Elementor master-addons al
  - EUVD-2026-158070 CVE-2026-137554 9.8 · Red Hat Enterprise Linux 10 patch: 0:3.3.0-7.el10_3; Red Hat Enterprise Linux 10.2 Extended Update Support patch: 0:3.2.0-15.el10_2 · published 2026-12-16T10:24 · ref https://access.redhat.com/errata/RHSA-2026:116551 · The dynamic-certificate backend does not perform authorization checks on LDAP operations that modify the server's NSS ce
  - EUVD-2026-158140 CVE-2026-121878 9.3 · Siemens SICAM FSI Manager <V1.5.0 · published 2026-12-16T12:38 · ref https://cert-portal.siemens.com/productcert/html/ssa-376555.html · A vulnerability has been identified in SICAM FSI Manager (All versions < V1.5.0). Hard-Coded Credentials Authentication 
  - EUVD-2026-158225 CVE-2026-153406 10.0 · Totolink EX200 5.2.3c.7200_B20190524 · published 2026-12-16T14:30 · ref https://vuldb.com/vuln/459174 · A vulnerability was identified in TOTOLINK EX200 5.2.3c.7200_B20190524. Affected by this vulnerability is the function s
  - EUVD-2026-158208 CVE-2026-154161 9.2 · Valve Source SDK 2013 <f7095e388c7206b2597e82cd33d2f73faa05d90d · published 2026-12-16T14:03 · ref https://github.com/ValveSoftware/source-sdk-2013/commit/f7095e388c7206b2597e82cd33d2f73faa05d90d · Valve Source SDK 2013 before commit f7095e3 contains an incorrect authorization vulnerability in the CC_Ent_Create handl
  - EUVD-2026-157656 CVE-2026-141463 9.8 · browsefyi LocalFonts ≤2.0.1 · published 2026-12-16T07:30 · ref https://www.wordfence.com/threat-intel/vulnerabilities/id/03a52ae2-6d1c-4dff-95e9-f3442cde3c64?source=cve · The LocalFonts plugin for WordPress is vulnerable to Arbitrary File Upload in all versions up to, and including, 2.0.1 v
  - EUVD-2026-158207 CVE-2026-154162 9.3 · hessu aprsc 2.0.20 <3.0.2 · published 2026-12-16T14:03 · ref https://github.com/hessu/aprsc/commit/d9512b0a1a7b957c762f6e603f5be6ff0955f938 · aprsc 2.0.20 before 3.0.2 contains a heap-based out-of-bounds write in filter_parse_one_callsignset() that allows unauth
  - EUVD-2026-159113 CVE-2026-149327 9.1 · hikashop.com Hikashop extension for Joomla 1.0.0-6.8.4 · published 2026-12-16T22:29 · ref https://www.hikashop.com/ · Joomla Extension - hikashop.com - Payment notification bypass through debug output in CardSave payment plugin in HikaSho
  - EUVD-2026-157842 CVE-2026-133427 9.8 · hwk-fr WP Steam Auth ≤0.6.4 · published 2026-12-16T08:29 · ref https://www.wordfence.com/threat-intel/vulnerabilities/id/547a13c8-ec62-4e92-8745-770b961a2290?source=cve · The WP Steam Auth plugin for WordPress is vulnerable to Authentication Bypass in all versions up to, and including, 0.6.
  - EUVD-2026-159155 CVE-2026-149334 9.2 · joomboost.com JoomCRM extension for Joomla 1.0.0-6.4.9 · published 2026-12-16T23:18 · ref https://www.joomboost.com/joomla-components/143-joomcrm.html · Joomla Extension - joomboost.com - SQL injection in lead notifier in JoomCRM extension 1.0.0-6.4.9 - The lead notifier u
  - EUVD-2026-159210 CVE-2026-154729 9.3 · nette php-generator <4.2.5 · published 2026-12-17T01:25 · ref https://github.com/nette/php-generator/security/advisories/GHSA-mp5c-9gfw-hcpj · Nette php-generator before 4.2.5 contains a code injection vulnerability in Dumper::dumpArguments() that allows attacker
  - EUVD-2026-158180 CVE-2026-152186 9.3 · oban-bg oban_web 5b59be6ce2ab1c2557cfd7e84da99cca1288de36 <bda8319e38fc76931595c5365049cefc391f8d83; oban-bg oban_web 2.11.8 <2.13.4 · published 2026-12-16T13:35 · ref https://github.com/oban-bg/oban_web/security/advisories/GHSA-w6r9-q7f6-fcc4 · Use of Hard-coded Cryptographic Key vulnerability in oban-bg oban_web (the standalone ghcr.io/oban-bg/oban-dash image) a
  - EUVD-2026-159220 CVE-2026-154719 9.3 · remix-run @remix-run/data-table <1.1.0 · published 2026-12-17T01:25 · ref https://github.com/remix-run/remix/security/advisories/GHSA-2q5r-7ggr-9fwf · @remix-run/data-table before 1.1.0 contains a sql injection vulnerability in the sql tagged-template helper that treats 
  - EUVD-2026-159201 CVE-2026-154738 9.3 · saifyxpro HeadlessX <2.2.0 · published 2026-12-17T01:25 · ref https://github.com/saifyxpro/HeadlessX/releases/tag/v2.2.0 · HeadlessX before 2.2.0 contains a missing authentication vulnerability in the dashboard catch-all API proxy route that i
  - EUVD-2026-159215 CVE-2026-154724 9.3 · shibing624 agentica <1.6.6 · published 2026-12-17T01:25 · ref https://github.com/shibing624/agentica/issues/47 · Agentica before 1.6.6 contains a sandbox escape vulnerability that allows attackers with sandboxed command execution to 
  - EUVD-2026-157701 CVE-2026-149647 9.2 · symfony/symfony 8.2.0 <8.2.2; symfony/psr-http-message-bridge 8.0.0 <8.1.15; symfony/symfony 8.0.0 <8.1.15 · published 2026-12-16T08:54 · ref https://symfony.com/cve-2026-149647 · PSR-7 doesn't keep the query params of a server request in sync with its URI. HttpFoundationFactory::createRequest() too
  - EUVD-2026-158093 CVE-2026-124849 9.3 · trustedfirmware.org TrustedFirmware-M 2.2.0 ≤2.3.1 · published 2026-12-16T11:42 · ref https://trustedfirmware-m.readthedocs.io/en/latest/security/security_advisories/0017_configure_cs320_ISP_as_non-secure.html · Trusted Firmware-M (TF-M) contains an incorrect Image Signal Processor (ISP) security configuration in the Arm Corstone-
  - EUVD-2026-159149 CVE-2026-149330 9.2 · vi-solutions Visforms extension for Joomla 1.0.0-5.6.6; vi-solutions Visforms extension for Joomla 6.3.0-6.3.0; vi-solutions Visforms extension for Joomla 6.0.0-6.2.3 · published 2026-12-16T23:07 · ref https://vi-solutions.de/en/joomla-form-extension-visforms · Joomla Extension - vi-solutions - Unauthenticated SQL injection in reload task through input placeholders in Visforms ex
  - EUVD-2026-157596 CVE-2026-135648 9.8 · wedevs User Frontend – Membership, User Registration, User Profile, User Directory & Content Restriction with Frontend Post Submission ≤4.3.15 · published 2026-12-16T03:29 · ref https://www.wordfence.com/threat-intel/vulnerabilities/id/e0fd46fc-db45-4f45-8651-6215a28b25d7?source=cve · The User Frontend – Membership, User Registration, User Profile, User Directory & Content Restriction with Frontend Post
exploited listing, updated in the window: 6 record(s)
  - EUVD-2026-120700 CVE-2026-120017 10.0 · SAP_SE · published 2026-11-10T00:43 · exploited since 2026-12-16 · ref https://me.sap.com/notes/3849308 · SAP NetWeaver AS ABAP and ABAP Platform does not perform sufficient verification of incoming authentication assertions u · in cves_seen since 2026-11-10
  - EUVD-2026-52761 CVE-2026-58072 9.0 · Veeam · published 2026-08-04T15:56 · exploited since 2026-11-23 · ref https://www.veeam.com/kb4893 · A vulnerability in Veeam Service Provider Console allowing arbitrary file write on the management server, which can lead · in cves_seen since 2026-08-06
  - EUVD-2026-52758 CVE-2026-58073 9.5 · Veeam · published 2026-08-04T15:56 · exploited since 2026-11-23 · ref https://www.veeam.com/kb4893 · A vulnerability in Veeam Service Provider Console allowing an unauthenticated attacker to impersonate a managed agent an · in cves_seen since 2026-08-06
  - EUVD-2026-152097 CVE-2026-142383 9.8 · Fortinet · published 2026-12-09T21:58 · exploited since 2026-12-16 · ref https://fortiguard.fortinet.com/psirt/#7607 · An improper limitation of a pathname to a restricted directory ('path traversal') vulnerability in Fortinet FortiWeb 8.0 · in cves_seen since 2026-12-11
  - EUVD-2026-85431 CVE-2026-86934 9.1 · Claris · published 2026-09-23T17:20 · exploited since 2026-11-23 · ref https://support.claris.com/s/answerview?anum=000049217&language=en_US · An authorization bypass vulnerability in the FileMaker Server Web Publishing Engine allowed requests containing an exten
  - EUVD-2026-148868 CVE-2026-145705 7.5 · Microsoft · published 2026-12-08T17:52 · exploited since 2026-12-16 · ref https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-145705 · Out-of-bounds read in Windows HTTP.sys allows an unauthorized attacker to disclose information over a network. · in cves_seen since 2026-12-10
already in cves_seen (1): CVE-2026-133968 (2026-11-22)

# Revised advisories behind covered entries — 69 changed of 268 watched (0 seeded, 1 unreadable, 1 gone, 192 unchanged)

Each page below is cited by the named entry and changed since the fire named read it. The fresh read is in this run's cache: `fetch_source.py --run <run-id> --grep '<term>' cached <URL>` prints its matching passages without a download (for a page shown `read as` a twin, pass the twin URL). Triage each on its added lines first: return an `update-of:<entry-id>` item only when the change moves what a defender does (exploitation status or attribution, a fixed version or its date added or replaced, a product or version moved into or out of the affected list, severity, a workaround withdrawn), after checking the entry does not already carry it, and name the revision as the page prints it. A line marked `!` is the publisher's own revision note, a dated note saying what the revision added or a row moving products or fixes: a clause resting on what it added names that revision and its date, and it is never churn until you have checked every product and version it names against the entry's wording. Navigation, styling and re-dated boilerplate are dropped. Removed lines are counted, never stored (a snapshot keeps line hashes only, so no file holds the old text): compare the added lines with the entry's own wording, and `--grep` the cached page for the rest (`fetch_source.py --run <run-id> --grep '<regex>' cached <URL>`). Record the outcome in one source_ledger row `{ id: revision-watch, attempted: true, in_horizon_items: <changed>, returned: <items>, note: "<host>: <one-word reason>; …" }`.

## https://advisory.splunk.com/advisories/SVD-2026-1102
entries 2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce · +7/−2 lines since 2026-12-11T0355Z-intel (2026-12-11)
  + **Last Updated:** 2026-12-16
  ! - 2026-12-16: Moved Splunk UBA from Affected Products to Unaffected Products.
  + | Splunk UBA |
  + | AppDynamics On-Premises Events Service* | Upgrade to 26.7.2 or higher |
  + | AppDynamics On-Premises EUM Server* | Upgrade to 26.7.3 or higher |
  + | AppDynamics Enterprise Console* | Upgrade to 26.7.4 or higher |
  + | AppDynamics On-Premises Controller* | Upgrade to 26.7.4 or higher |

## https://cert-portal.siemens.com/productcert/html/ssa-045512.html
entries 2026-11-07/cve-2026-111497-brotli-desigo-cc-mitel-openscape-cisco-duo · +25/−0 lines since 2026-12-02T1611Z-intel (2026-12-02)
  + | Desigo CC family V8 All versions affected by CVE-2026-111497 | Install the latest .NET security updates via Windows Update. |
  + | Desigo CC family V9 All versions affected by CVE-2026-111497 | Install the latest .NET security updates via Windows Update. |
  + | Gridscale X DSA All versions >= V5.3 < V5.4 affected by CVE-2026-111497 | Update to V5.4 or later version |
  + | Gridscale X PSS®E All versions < V36.8.0 affected by CVE-2026-111497 | Update to V36.8.0 or later version |
  + | Integrated PA Suite Tester All versions affected by CVE-2026-111497 | Install the latest .NET security updates via Windows Update. |
  + | SENTRON Powermanager V8 All versions affected by CVE-2026-111497 | Install the latest .NET security updates via Windows Update. |
  + | SENTRON Powermanager V9 All versions affected by CVE-2026-111497 | Install the latest .NET security updates via Windows Update. |
  + | SICAM PAS CC All versions >= V6.02 affected by CVE-2026-111497 | Currently no fix is planned Temporarily disable Brotli compression and decompression at the application or proxy layer if it is not strictly required. |
  + … 17 more added lines (read the cached page)

## https://cert-portal.siemens.com/productcert/html/ssa-242944.html
entries 2026-11-07/cve-2026-111497-brotli-desigo-cc-mitel-openscape-cisco-duo · +26/−0 lines since 2026-12-02T1611Z-intel (2026-12-02)
  + | COMOS Walkinside All versions affected by CVE-2026-111497 | Currently no fix is available Temporarily disable Brotli compression and decompression at the application or proxy layer if it is not strictly required |
  + | INTRALOG WMS Kronos All versions running in a virtual machine environment affected by CVE-2026-111497 | Update to latest V2 release and install the latest .NET security updates via Windows Update (>= 8.0.33 / >= 10.0.1
  + | INTRALOG WMS Kronos All versions running in a containerized environment affected by CVE-2026-111497 | Update to latest V2 release. Contact customer support for further guidance for your solution |
  + | Project Server Web Administration Tool All versions affected by CVE-2026-111497 | Currently no fix is available Temporarily disable Brotli compression and decompression at the application or proxy layer if it is not st
  + | SCALANCE LPE9403 (6GK5998-3GS00-2AC2) All versions with "curl --compressed" enabled affected by CVE-2026-111497 | Update libbrotli1 to 1.1.0-2+deb13u1 or later via package update |
  + | SCALANCE LPE9413 (6GK5998-3GS01-2AC2) All versions affected by CVE-2026-111497 | Currently no fix is available |
  + | SCALANCE LPE9423 All versions with "curl --compressed" enabled affected by CVE-2026-111497 | Update libbrotli1 to 1.1.0-2+deb13u1 or later via package update |
  + | SCALANCE LPE9433 (6GK5998-3GS11-2AC2) All versions affected by CVE-2026-111497 | Currently no fix is available |
  + … 18 more added lines (read the cached page)

## https://cert-portal.siemens.com/productcert/html/ssa-272816.html
entries 2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce · +5/−0 lines since 2026-12-02T1611Z-intel (2026-12-02)
  + | Industrial Edge Management Pro V1 All versions < V1.15.21 affected by CVE-2026-114938 | Update to V1.15.21 or later version https://iehub.eu1.edge.siemens.cloud/ See further recommendations from section Mitigations |
  + | Industrial Edge Management Pro V2 All versions < V2.3.3 affected by CVE-2026-114938 | Update to V2.3.3 or later version https://iehub.eu1.edge.siemens.cloud/ See further recommendations from section Mitigations |
  + | Industrial Edge Management Virtual All versions < V3.0.3 affected by CVE-2026-114938 | Update to V3.0.3 or later version https://iehub.eu1.edge.siemens.cloud/ See further recommendations from section Mitigations |
  + | Industrial Edge Device Kit All versions not affected by CVE-2026-114938 | Java not included in their delivery. (Component Not Present) |
  + | Industrial Edge Management Cloud All versions not affected by CVE-2026-114938 | Running on different platform (Component Not Present) |

## https://cert-portal.siemens.com/productcert/html/ssa-443410.html
entries 2026-11-07/cve-2026-111497-brotli-desigo-cc-mitel-openscape-cisco-duo · +12/−0 lines since 2026-12-02T1611Z-intel (2026-12-02)
  + | Common Configurator on Device (CC on Edge) All versions < V2.7.2 affected by CVE-2026-111497 | Update to V2.7.2 or later version https://iehub.eu1.edge.siemens.cloud/ |
  + | Data Flow Monitoring All versions < V3.0.18 affected by CVE-2026-111497 | Update to V3.0.18 or later version https://iehub.eu1.edge.siemens.cloud/ |
  + | Industrial Edge Hub All versions affected by CVE-2026-111497 | Vulnerability fixed on central cloud service starting 2026-10-29; no user actions necessary |
  + | Cloud Connector Configurator All versions < V1.24.3 affected by CVE-2026-111497 | Update to V1.24.3 or later version |
  + | Common Configurator (CC on IEM) All versions affected by CVE-2026-111497 | Currently no fix is available Uninstall all Management Applications and protect your IEM instance with a Firewall/WAF until a fix is available 
  + | Databus Configurator All versions < V4.0.1 affected by CVE-2026-111497 | Update to V4.0.1 or later version |
  + | DataXess Configurator All versions < V1.5.7 affected by CVE-2026-111497 | Update to V1.5.7 or later version |
  + | Edge OPC UA Server Configurator All versions < V2.3.10 affected by CVE-2026-111497 | Update to V2.3.10 or later version |
  + … 4 more added lines (read the cached page)

## https://cert-portal.siemens.com/productcert/html/ssa-678870.html
entries 2026-11-07/cve-2026-111497-brotli-desigo-cc-mitel-openscape-cisco-duo · +37/−0 lines since 2026-12-02T1611Z-intel (2026-12-02)
  + | HyperLynx All versions affected by CVE-2026-111497 | Currently no fix is available Disable brotli compression and block brotli compression at the network firewall. |
  + | Innexis Architecture Native Acceleration 2026 All versions affected by CVE-2026-111497 | Currently no fix is available |
  + | Insights Hub All versions affected by CVE-2026-111497 | Currently no fix is available |
  + | Opcenter Connect Electronics All versions affected by CVE-2026-111497 | Currently no fix is available The vulnerability can be mitigated on the IIS Reverse Proxy. Please see https://support.sw.siemens.com/en-US/knowled
  + | Opcenter Connect MOM All versions affected by CVE-2026-111497 | Currently no fix is available The vulnerability can be mitigated on the IIS Reverse Proxy. Please see https://support.sw.siemens.com/en-US/knowledge-base/
  + | Opcenter Execution Core All versions affected by CVE-2026-111497 | Currently no fix is available The vulnerability can be mitigated on the IIS Reverse Proxy. Please see https://support.sw.siemens.com/en-US/knowledge-ba
  + | Opcenter Execution Discrete All versions affected by CVE-2026-111497 | Currently no fix is available The vulnerability can be mitigated on the IIS Reverse Proxy. Please see https://support.sw.siemens.com/en-US/knowledg
  + | Opcenter Execution Foundation All versions affected by CVE-2026-111497 | Currently no fix is available The vulnerability can be mitigated on the IIS Reverse Proxy. Please see https://support.sw.siemens.com/en-US/knowle
  + … 29 more added lines (read the cached page)

## https://cert-portal.siemens.com/productcert/html/ssa-774070.html
entries 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · +11/−0 lines since 2026-12-15T0355Z-intel (2026-12-15)
  + | Desigo CC family V8 All versions affected by all CVEs CVE-2026-142748 CVE-2026-145705 | Install the latest Windows and .NET security updates via Windows Update. See further recommendations from section Mitigations |
  + | Desigo CC family V9 All versions affected by all CVEs CVE-2026-142748 CVE-2026-145705 | Install the latest Windows and .NET security updates via Windows Update. See further recommendations from section Mitigations |
  + | Desigo CC family V10 All versions affected by all CVEs CVE-2026-142748 CVE-2026-145705 | Install the latest Windows and .NET security updates via Windows Update. See further recommendations from section Mitigations |
  + | SENTRON Powermanager V8 All versions affected by all CVEs CVE-2026-142748 CVE-2026-145705 | Install the latest Windows and .NET security updates via Windows Update. See further recommendations from section Mitigations 
  + | SENTRON Powermanager V9 All versions affected by all CVEs CVE-2026-142748 CVE-2026-145705 | Install the latest Windows and .NET security updates via Windows Update. See further recommendations from section Mitigations 
  + | SENTRON Powermanager V10 All versions affected by all CVEs CVE-2026-142748 CVE-2026-145705 | Install the latest Windows and .NET security updates via Windows Update. See further recommendations from section Mitigations
  + | SiPass All versions affected by all CVEs CVE-2026-142748 CVE-2026-145705 | Install the latest Windows and .NET security updates via Windows Update. See further recommendations from section Mitigations |
  + | SIPORT All versions affected by CVE-2026-145705 | Install the latest Windows security updates via Windows Update. See further recommendations from section Mitigations |
  + … 3 more added lines (read the cached page)

## https://cert-portal.siemens.com/productcert/html/ssa-810379.html
entries 2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce · +5/−0 lines since 2026-12-02T1611Z-intel (2026-12-02)
  + | Desigo CC Advanced Reporting V8 All versions affected by CVE-2026-114938 | Currently no fix is available See further recommendations from section Mitigations |
  + | Desigo CC Advanced Reporting V9 All versions affected by CVE-2026-114938 | Currently no fix is available See further recommendations from section Mitigations |
  + | Siveillance Control All versions affected by CVE-2026-114938 | Currently no fix is available See further recommendations from section Mitigations |
  + | Siveillance Control Pro All versions affected by CVE-2026-114938 | Currently no fix is available See further recommendations from section Mitigations |
  + | Expand children Desigo CC family | Show more details |

## https://equixly.com/blog/2026/11/17/cve-2026-114938-pre-auth-heap-overflow-in-java-17-21-and-25/
entries 2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce · +19/−0 lines since 2026-12-13T1406Z-audit (2026-12-13)
  + | CVE | CVE-2026-114938 (record published by Oracle) |
  + | Severity | High: Oracle scores it 8.1 under CVSS 3.1 (high attack complexity, no privileges needed). Calif scores it 9.2 under CVSS 4.0 (Critical), Red Hat 9.8, and Amazon 8.8 |
  + | CISA KEV | Not listed as of November 18, 2026 (catalog) |
  + | Exploitation | No confirmed exploitation in the wild. A public trigger reproduces the overflow, and exploit-shaped requests have been seen. Calif reports RCE on six applications but is withholding its exploit chains |
  + | November 19, 2026 | Red Hat ships fixes for RHEL 8, 9, and 10. GreyNoise, watchTowr, and Cloudflare report probing and exploit attempts |
  + | November 18, 2026 | Ubuntu, Eclipse Temurin, BellSoft Liberica, and the Red Hat build of OpenJDK ship fixed builds |
  + | November 16, 2026 | Advisory attributed to South Korea’s NCSC flags the flaw, rated 9.2 under CVSS 4.0 |
  + | November 12, 2026 | Oracle publishes the November CSPU pre-release announcement: 11 Java SE patches |
  + … 11 more added lines (read the cached page)

## https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-139792
entries 2026-12-12/cve-2026-140097-vite-dev-server-request-injection-reads · +1/−1 lines since 2026-12-15T0355Z-intel (2026-12-15)
  + # EUVD-2026-139792 (CVE-2026-140097, GHSA-p4f5-76q4-ffq7)

## https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-152097
entries 2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path · +2/−2 lines since 2026-12-15T0355Z-intel (2026-12-15)
  + Assigner: fortinet. Published Dec 9, 2026, 9:58:39 PM, updated Dec 16, 2026, 8:58:29 PM.
  + EPSS: <n>. Exploited since Dec 16, 2026, 12:00:00 AM.

## https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-155651
entries 2026-12-16/trellix-hx-console-10-0-5-three-unauthenticated-critical · +1/−1 lines since 2026-12-16T0355Z-intel (2026-12-16)
  + EPSS: <n>. Exploited since Dec 16, 2026, 12:00:00 AM.

## https://fortiguard.fortinet.com/psirt/FG-IR-24-423
entries 2026-10-16/peerstitch-fortigate-implant-cve-2025-61624-fortimanager · +13/−0 lines since 2026-12-07T0356Z-intel (2026-12-07)
  + | Updated Date | Nov 27, 2024 |
  + | Severity | Critical |
  + | Attack Type | Unauthenticated |
  + | Known Exploited | Yes |
  + | CVSSv3 Score | 9.8 |
  + | CVSSv3 Temporal Score | 9.8 |
  + | CVE ID | CVE-2024-47575 |
  + | IR Number | FG-IR-24-423 |
  + … 5 more added lines (read the cached page)

## https://fortiguard.fortinet.com/psirt/FG-IR-26-122
entries 2026-10-16/peerstitch-fortigate-implant-cve-2025-61624-fortimanager · +12/−0 lines since 2026-12-07T0356Z-intel (2026-12-07)
  + | Severity | Medium |
  + | Attack Type | Authenticated |
  + | Known Exploited | Yes |
  + | CVSSv3 Score | 6.0 |
  + | CVSSv3 Temporal Score | 5.4 |
  + | CVE ID | CVE-2025-61624 |
  + | IR Number | FG-IR-26-122 |
  + | Published Date | Apr 14, 2026 |
  + … 4 more added lines (read the cached page)

## https://fortiguard.fortinet.com/psirt/FG-IR-26-278
entries 2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce · +13/−0 lines since 2026-12-10T0355Z-intel (2026-12-10)
  + | Updated Date | Dec 8, 2026 |
  + | Severity | High |
  + | Attack Type | Unauthenticated |
  + | Known Exploited | No |
  + | CVSSv3 Score | 8.1 |
  + | CVSSv3 Temporal Score | 8.1 |
  + | CVE ID | CVE-2026-114938 |
  + | IR Number | FG-IR-26-278 |
  + … 5 more added lines (read the cached page)

## https://fortiguard.fortinet.com/psirt/FG-IR-26-279
entries 2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws · +13/−0 lines since 2026-12-02T1611Z-intel (2026-12-02)
  + | Updated Date | Nov 26, 2026 |
  + | Severity | High |
  + | Attack Type | Unauthenticated |
  + | Known Exploited | No |
  + | CVSSv3 Score | 8.1 |
  + | CVSSv3 Temporal Score | 8.1 |
  + | CVE ID | CVE-2026-113425 CVE-2026-123633 CVE-2026-123634 |
  + | IR Number | FG-IR-26-279 |
  + … 5 more added lines (read the cached page)

## https://fortiguard.fortinet.com/psirt/FG-IR-26-280
entries 2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path · +12/−0 lines since 2026-12-15T0355Z-intel (2026-12-15)
  + | Updated Date | Dec 14, 2026 |
  + | Severity | Critical |
  + | Attack Type | Unauthenticated |
  + | Known Exploited | No |
  + | CVSSv3 Score | 9.8 |
  + | CVE ID | CVE-2026-142383 |
  + | IR Number | FG-IR-26-280 |
  + | Published Date | Dec 9, 2026 |
  + … 4 more added lines (read the cached page)

## https://fortiguard.fortinet.com/psirt/FG-IR-26-290
entries 2026-12-10/cve-2026-147577-fortinet-fortimanager-and-fortianalyzer · +11/−0 lines since 2026-12-16T0355Z-intel (2026-12-16)
  + | Severity | Critical |
  + | Attack Type | Unauthenticated |
  + | Known Exploited | Yes |
  + | CVSSv3 Score | 9.6 |
  + | CVE ID | CVE-2026-147577 |
  + | IR Number | FG-IR-26-290 |
  + | Published Date | Dec 9, 2026 |
  + | Component | GUI |
  + … 3 more added lines (read the cached page)

## https://fortiguard.fortinet.com/psirt/FG-IR-26-295
entries 2026-12-10/cve-2026-147577-fortinet-fortimanager-and-fortianalyzer · +11/−0 lines since 2026-12-10T0355Z-intel (2026-12-10)
  + | Severity | Critical |
  + | Attack Type | Unauthenticated |
  + | Known Exploited | No |
  + | CVSSv3 Score | 9.8 |
  + | CVE ID | CVE-2026-149137 |
  + | IR Number | FG-IR-26-295 |
  + | Published Date | Dec 9, 2026 |
  + | Component | API |
  + … 3 more added lines (read the cached page)

## https://github.com/alibaba/fastjson2/wiki/Security-Advisory:-Remote-Code-Execution-in-fastjson-1.2.68%E2%80%931.2.83
entries 2026-07-27/cve-2026-16723-fastjson-1x-spring-boot-fat-jar-rce-no-patch · +8/−0 lines since 2026-12-07T0356Z-intel (2026-12-07)
  + | SafeMode = true | Rejects all @type before the vulnerable path is reached |
  + | Configuration | AutoType OFF + SafeMode OFF (stock defaults) |
  + | Entry points | JSON.parse, JSON.parseObject(String), JSON.parseObject(String, Class) all reachable |
  + | Non-fat-jar deployments | plain java -jar, uber-jar, Tomcat/Jetty WAR do not meet the trigger condition |
  + | 配置 | AutoType OFF + SafeMode OFF（即默认配置） |
  + | 入口 | JSON.parse、JSON.parseObject(String)、JSON.parseObject(String, Class) 均可达 |
  + | SafeMode = true | 在漏洞触发路径之前即拒绝所有 @type |
  + | 非 fat-jar 部署 | plain java -jar、uber-jar、Tomcat/Jetty WAR 部署不满足触发条件 |

## https://github.com/jburgess-r7/zimbra-vulnerability-tracker/blob/main/vulnerabilities/CVE-2026-50054.md
entries 2026-12-02/zimbra-collaboration-suite-rapid7-pocs-for-nine-flaws · +6/−0 lines since 2026-12-07T0356Z-intel (2026-12-07)
  + | cvss_v3_1 | 8.1 CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:H/A:N |
  + | cna_cvss_v3_1 | 7.1 CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:L/A:N |
  + | confirmed_vulnerable | ZCS 10.1.16 on Ubuntu 22.04 |
  + | affected_versions | ZCS 10.1.16 through 10.1.19; introduced release unknown |
  + | fixed_versions | ZCS 10.1.20 |
  + | GetFolderRequest | Full folder tree with perm="rwidxa" |

## https://github.com/jburgess-r7/zimbra-vulnerability-tracker/blob/main/vulnerabilities/CVE-2026-93627.md
entries 2026-12-02/zimbra-collaboration-suite-rapid7-pocs-for-nine-flaws · +4/−0 lines since 2026-12-10T0355Z-intel (2026-12-10)
  + | cvss_v3_1 | 5.3 CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:L/A:N |
  + | confirmed_vulnerable | ZCS 10.1.16, 10.1.21 and 10.1.22 on Ubuntu 22.04 |
  + | affected_versions | ZCS 10.1.16 and 10.1.21 through 10.1.22; complete range and introduced release unknown |
  + | fixed_versions | No fixed release has been published |

## https://github.com/jburgess-r7/zimbra-vulnerability-tracker/blob/main/vulnerabilities/CVE-2026-93628.md
entries 2026-12-02/zimbra-collaboration-suite-rapid7-pocs-for-nine-flaws · +4/−0 lines since 2026-12-10T0355Z-intel (2026-12-10)
  + | cvss_v3_1 | 5.3 CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:L/A:N |
  + | confirmed_vulnerable | ZCS 10.1.16, 10.1.21 and 10.1.22 on Ubuntu 22.04 |
  + | affected_versions | ZCS 10.1.16 and 10.1.21 through 10.1.22; complete range and introduced release unknown |
  + | fixed_versions | No fixed release has been published |

## https://github.com/jburgess-r7/zimbra-vulnerability-tracker/blob/main/vulnerabilities/CVE-2026-93629.md
entries 2026-12-02/zimbra-collaboration-suite-rapid7-pocs-for-nine-flaws · +4/−0 lines since 2026-12-10T0355Z-intel (2026-12-10)
  + | cvss_v3_1 | 5.3 CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:L/A:N |
  + | confirmed_vulnerable | ZCS 10.1.16, 10.1.21 and 10.1.22 on Ubuntu 22.04 |
  + | affected_versions | ZCS 10.1.16 and 10.1.21 through 10.1.22; complete range and introduced release unknown |
  + | fixed_versions | No fixed release has been published |

## https://github.com/jburgess-r7/zimbra-vulnerability-tracker/blob/main/vulnerabilities/CVE-2026-93643.md
entries 2026-12-04/zimbra-onlyoffice-document-service-cve-2026-93643-and-cve · +5/−0 lines since 2026-12-10T0355Z-intel (2026-12-10)
  + | cna_cvss_v3_1 | 9.8 CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H |
  + | confirmed_vulnerable | ZCS 10.1.16 and 10.1.20 Network Edition; vendor-upgraded 10.1.22 with a zimbra-writable converter directory; OnlyOffice 7.2.1 build 0; x86-64 |
  + | affected_versions | ZCS 10.1.16 through 10.1.22; the demonstrated loader route on 10.1.21 and 10.1.22 requires writable converter files, which extended permission repair can restore |
  + | fixed_versions | No complete confirmed fix |
  + | additional_research_classification | CWE-863 |

## https://github.com/jburgess-r7/zimbra-vulnerability-tracker/blob/main/vulnerabilities/CVE-2026-93646.md
entries 2026-12-04/zimbra-onlyoffice-document-service-cve-2026-93643-and-cve · +4/−0 lines since 2026-12-11T0355Z-intel (2026-12-11)
  + | cvss_v3_1 | 9.8 CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H |
  + | confirmed_vulnerable | ZCS 10.1.16 and 10.1.20 Network Edition; OnlyOffice 7.2.1 build 0; x86-64 |
  + | affected_versions | ZCS 10.1.16 through 10.1.20 when OnlyOffice/Document Editing is enabled; exact introduced release unknown |
  + | fixed_versions | ZCS 10.1.21 for the public `/zdocument` route |

## https://hol.org/blog/cve-2026-126124-ivanti-itsm-rce
entries 2026-12-13/cve-2026-126124-ivanti-it-service-management-unauthenticated · +1/−1 lines since 2026-12-16T0355Z-intel (2026-12-16)
  + date_modified: "2026-12-17" # JSON-LD dateModified

## https://httpd.apache.org/security/vulnerabilities_24.html
entries 2026-12-12/cve-2026-137827-apache-httpd-mod-http2-host-name-lookup-race · +21/−0 lines since 2026-12-12T0356Z-intel (2026-12-12)
  + | fixed in 2.4.x by 2bdd1d8 (PR #1188) | 2026-12-09 |
  + | fixed in 2.4.x by 3223ae0 (PR #1187) | 2026-12-09 |
  + | fixed in 2.4.x by 8c19712 (PR #1187) | 2026-12-09 |
  + | fixed in 2.4.x by a79750d (PR #1188) | 2026-12-09 |
  + | fixed in 2.4.x by 745c92e (PR #1188) | 2026-12-09 |
  + | fixed in 2.4.x by ffbc463 (PR #1187) | 2026-12-09 |
  + | fixed in 2.4.x by 5d7a81c (PR #1190) | 2026-12-09 |
  + | fixed in 2.4.x by a36e4de (PR #1193) | 2026-12-09 |
  + … 13 more added lines (read the cached page)

## https://huntback.io/blog/zimbra-cve-2026-73570-botnet-kit-13231-mail-servers
entries 2026-08-20/cve-2026-73570-zimbra-snmp-command-injection-exploited · +25/−0 lines since 2026-12-13T1406Z-audit (2026-12-13)
  + | CVE | CVE-2026-73570, CVSS 8.9 |
  + | Affected | Zimbra Collaboration before 10.1.20, with zimbra-snmp installed and SNMP notifications enabled |
  + | Start it with the single argument app-zimbra73570 | The bot reports that label to its controller, so the operator knows which exploit earned each machine |
  + | Commands run as | zimbra, the account that owns the mail store |
  + | 17 Nov 04:25 | Our scanners collect the first files from 188.116.36.166:39081 |
  + | 18 Nov 22:29 | The miner land/ksoftirqd.musl and the shared landing library land_cmd.py collected |
  + | 19 Nov 16:26 | Newest target batch in fofa_batches/ (each file name carries the time it was cut) |
  + | 19 Nov 18:49 | hunter/zimbra_73570.py, the worker cell_fire.py, the relay binaries and the landing script land/A collected. Last file from this server at 18:56 |
  + … 17 more added lines (read the cached page)

## https://news.typo3.com/security/advisory/typo3-core-sa-2026-035
entries 2026-12-16/typo3-december-2026-releases-unauthenticated-disclosure · +2/−3 lines since 2026-12-16T0355Z-intel (2026-12-16)
  + Finisher options in the form framework resolve placeholders a second time, after the submitted form values have already been put in. An attacker can submit a placeholder such as `{request.serverParams}` in a form field t
  + Thanks to Sam Lazarus and Malte Vincent (aka Skywhi) for reporting this issue, and to TYPO3 Security Team member Torben Hansen for fixing it.

## https://previdian.com/CVE-2026-145705
entries 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · +25/−23 lines since 2026-12-16T0355Z-intel (2026-12-16)
  + Updated 17 Dec 2026
  + title: "CVE-2026-145705 (iis2bleed): Microsoft Windows Information Disclosure"
  + description: CVE-2026-145705 is a known exploited unauthenticated information disclosure vulnerability affecting Microsoft Windows. Previdian sensors observed exploitation attempts targeting CVE-2026-145705. Public proof
  + date_modified: "2026-12-17" # JSON-LD dateModified
  + CVE-2026-145705 is an unauthenticated Windows HTTP.sys Information Disclosure Vulnerability affecting Microsoft Windows 10 Version 1809 and 11 other products.
  + In CISA KEV
  + Previdian sensors recorded exploitation attempts 6 days before CISA listed it.
  + Recorded 10 Dec 2026, added to CISA KEV on 16 Dec 2026.
  + … 17 more added lines (read the cached page)

## https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-nov2026-java-rce-eCa6ss9z
entries 2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce · +2/−2 lines since 2026-12-02T2049Z-intel (2026-12-02)
  + [CSCwx91711](https://bst.cisco.com/bugsearch/bug/CSCwx91711)Patches are planned for releases 7.6.1, 7.6.0, and 7.5.3. Patch release date TBD. Secure Workload [CSCwx86788](https://bst.cisco.com/bugsearch/bug/CSCwx86788)4.
  + - Version Description Section Status Date 1.7 Updated header to indicate the availability of workarounds. Updated fix information for License (Smart Software Manager) On-Prem, Optical Networking Controller, Private 5G, a

## https://security-tracker.debian.org/tracker/CVE-2026-99362
entries 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root · +2/−2 lines since 2026-12-16T0355Z-intel (2026-12-16)
  + | | bookworm (security) | 6.1.195-1 | fixed |
  + | | trixie (security) | 6.12.122-1 | fixed |

## https://security.paloaltonetworks.com/CVE-2026-0342
entries 2026-12-10/cve-2026-0342-palo-alto-networks-pan-os-saml-signature-flaw · +17/−0 lines since 2026-12-15T0355Z-intel (2026-12-15)
  + | All olderunsupportedPAN-OS versions | Upgrade to a supported fixed version. |
  + | 12.1.8 through 12.1.10-h* | Upgrade to 12.1.10-h7 or 12.1.11-h1 or later. |
  + | 12.1.5 through 12.1.7-h* | Upgrade to 12.1.7-h16 or 12.1.11-h1 or later. |
  + | 12.1.2 through 12.1.4-h* | Upgrade to 12.1.4-h16 or 12.1.11-h1 or later. |
  + | 11.2.11 through 11.2.13-h* | Upgrade to 11.2.13-h7 or 11.2.16-h4 or later. |
  + | 11.2.8 through 11.2.10-h* | Upgrade to 11.2.10-h20 or 11.2.16-h4 or later. |
  + | 11.2.5 through 11.2.7-h* | Upgrade to 11.2.7-h26 or 11.2.16-h4 or later. |
  + | 11.2.0 through 11.2.4-h* | Upgrade to 11.2.4-h26 or 11.2.16-h4 or later. |
  + … 9 more added lines (read the cached page)

## https://security.paloaltonetworks.com/json/CVE-2026-0342
entries 2026-12-10/cve-2026-0342-palo-alto-networks-pan-os-saml-signature-flaw · +1/−0 lines since 2026-12-15T0355Z-intel (2026-12-15)
  + | All olderunsupportedPAN-OS versions | Upgrade to a supported fixed version. |

## https://socradar.io/blog/global-nemesiis-campaign-cve-2026-142748/
entries 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · +10/−1 lines since 2026-12-13T1406Z-audit (2026-12-13)
  ! **UPDATE (15 December 2026):** Following an information exchange with Palo Alto Networks Unit 42 as part of the Cyber Threat Alliance (CTA), we discovered details about a second server this actor operates in the same /24
  + date_modified: "2026-12-16" # JSON-LD dateModified
  + Our own analysis of the server’s contents supports the assessment, with moderate confidence, that it is the operator’s collection and staging node. It has the same unpublished custom scripts as the operator server, share
  + Files on this server show code execution or deeper access at 52 hosts across 26 organizations. These include US small and mid-size businesses, a county government, a healthcare practice, and a US university from which re
  + We thank Unit 42 for the collaboration.
  + | sync_status.exe (in-memory route loader, mass run) | f55da5a1644f748d0fe6b7ee101a81df3f6c061a6e45d887a31f0a33b3b2cb79 |
  + | s5b.dll, nso_s5b.dll (loader with TCP relay) | 0b197845e99680fea65f703410a63b44dfee66341ca3ee240127f6d6ce27c2dc |
  + | nso_s2.dll (loader variant) | 9bbe13477917de0d3dcc1df205f8b0e02dc718c352535782ab0eff4e4cad5364 |
  + … 2 more added lines (read the cached page)

## https://socradar.io/blog/us-government-exploitation-nemesiis-cve-2026-142748/
entries 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · +4/−2 lines since 2026-12-15T0355Z-intel (2026-12-15)
  + The files record access to the web servers themselves, with no sign of lateral movement, Active Directory compromise, ransomware or bulk data theft. Three details widen the risk: shells ran under domain accounts on at le
  + | poc_v3.py (operator exploit variant) | b6d9d835f6ea5310e6c4d6766cead7645f87d07ea65050ac0e2ba9f5817321e7 |
  + A second public NemesIIS tool, documented in Chinese, was cloned into its own folder and copied into the working directory. From there, the operator built **their own variants**: WAF-evasion versions, a dual-mode version
  + | i4610_pnp.dll, i4610_PNP360.dll (PNP360) | 162e733b7faacddeb01319ad7a35c05aca5954a2832e1b23aad39ec49f6138b2 |

## https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39639
entries 2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce · +1/−0 lines since 2026-12-16T0355Z-intel (2026-12-16)
  + | CVSSv3 Tanzu: | 8.1 CVSS:3.1/AV:N/AC:H/PR:N/UI:N/S:U/C:H/I:H/A:H (unchanged from the CVE record for now; Tanzu has not yet applied environmental adjustments, see Tanzu Details) |

## https://ubuntu.com/security/CVE-2026-114938
entries 2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce · +25/−0 lines since 2026-12-02T1823Z-intel (2026-12-02)
  + | 26.04 LTS resolute | Fixed in 17.0.21.1+2-1~26.04.1 |
  + | 24.04 LTS noble | Fixed in 17.0.21.1+2-1~24.04.1 |
  + | 22.04 LTS jammy | Fixed in 17.0.21.1+2-1~22.04.1 |
  + | 20.04 LTS focal | Fixed in 17.0.21.1+2-1~20.04.1 Ubuntu Pro Fix available with Ubuntu Pro via ESM Apps. A community fix might become publicly available in the future. |
  + | 18.04 LTS bionic | Fixed in 17.0.21.1+2-1~18.04.1 Ubuntu Pro Fix available with Ubuntu Pro via ESM Apps. A community fix might become publicly available in the future. |
  + | 26.04 LTS resolute | Fixed in 17.0.21.1+2-0ubuntu1~26.04.1 |
  + | 26.04 LTS resolute | Fixed in 21.0.13.1+2-1~26.04.1 |
  + | 24.04 LTS noble | Fixed in 21.0.13.1+2-1~24.04.1 |
  + … 17 more added lines (read the cached page)

## https://ubuntu.com/security/CVE-2026-99362
entries 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root · +40/−0 lines since 2026-12-16T0355Z-intel (2026-12-16)
  + | 16.04 LTS xenial | Vulnerable work in progress in 4.15.0-275.287~16.04.2 |
  + | 22.04 LTS jammy | Vulnerable work in progress in 6.8.0-163.163~22.04.1 |
  + | 24.04 LTS noble | Vulnerable work in progress in 7.0.0-56.56~24.04.1 |
  + | 14.04 LTS trusty | Vulnerable work in progress in 4.4.0-300.334~14.04.1 |
  + | 18.04 LTS bionic | Vulnerable work in progress in 5.4.0-1174.185~18.04.1 |
  + | 24.04 LTS noble | Fixed in 7.0.0-1021.22~24.04.1 |
  + | 16.04 LTS xenial | Vulnerable work in progress in 4.15.0-1203.216~16.04.1 |
  + | 16.04 LTS xenial | Vulnerable work in progress in 4.15.0-1216.231~16.04.1 |
  + … 32 more added lines (read the cached page)

## https://watchtowr.com/intelligence/active-exploitation-insights-from-nemesiis-cve-2026-142748/
entries 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · +5/−2 lines since 2026-12-16T0355Z-intel (2026-12-16)
  + date_modified: "2026-12-17" # JSON-LD dateModified
  + Everything else in this first bucket of probes is a variation on the same theme: making the server write “*something” attacker-controlled, and then leave.* We saw four distinct flavours, and each maps to a public PoC or 
  + | First exploitation attempts reach watchTowr sensors | December 9th, 2026, ~07:50 UTC |
  + | First confirmed code execution on a watchTowr honeypot | December 9th, 2026, ~11:20 UTC |
  + | A dedicated NemesIIS-Scan/1.0 scanner widens the target list | December 9th, 2026, 13:36 UTC |

## https://www.cert.ssi.gouv.fr/alerte/CERTFR-2026-ALE-012/
entries 2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack, 2026-11-13/dixell-copeland-xweb-evo-vulncheck-cves-end-of-service · +4/−0 lines since 2026-12-06T1406Z-audit (2026-12-06)
  + | 01 décembre 2026 | Clôture de l'alerte. Cela ne signifie pas la fin d'une menace. Seule l'application de la mise à jour permet de vous prémunir contre l'exploitation de la vulnérabilité correspondante. |
  + | Référence | CERTFR-2026-ALE-012 |
  + | Titre | Incident de sécurité ciblant les contrôleurs à distance des installations de réfrigération |
  + | Date | Description |

## https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/
entries 2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack · +4/−5 lines since 2026-12-16T0355Z-intel (2026-12-16)
  + **Your consent applies to the following domains:** preprod.danfoss.com, danfoss.com, danfoss.com.cn **The cookie policy was last updated on 17.12.2026**
  + - Provider: .preprod.danfoss.com
  + - Name: test_cookie
  + - [Apps](https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/ "Apps")

## https://www.microsoft.com/en-us/msrc/blog/2026/12/customer-guidance-for-the-out-of-band-iis-security-update-cve-2026-105519
entries 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net, 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw · +9/−0 lines since 2026-12-13T1406Z-audit (2026-12-13)
  + | Windows Server 2022 (including Hotpatch) | KB5143584 |
  + | Windows 11, versions 24H2, 25H2, 26H2 (Hotpatch) | KB5143587 |
  + | Windows Server 2025 (Hotpatch) | KB5143588 |
  + | Windows 11, version 26H1 | KB5143578 |
  + | Windows 11, versions 24H2, 25H2, 26H2 | KB5143579 |
  + | Windows Server 2025 | KB5143580 |
  + | Windows 10, version 1607 | KB5143581 |
  + | Windows 10, version 1809 | KB5143582 |
  + … 1 more added lines (read the cached page)

## https://www.oracle.com/security-alerts/cspudec2026.html
entries 2026-11-07/cve-2026-111497-brotli-desigo-cc-mitel-openscape-cisco-duo, 2026-12-16/oracle-december-2026-critical-security-patch-update-27-cves · +40/−0 lines since 2026-12-16T0355Z-intel (2026-12-16)
  + | Affected Products and Versions | Patch Availability Document |
  + | Helidon, versions 3.0.0-3.2.23, 4.0.0-4.5.7, 27.0.0-27.0.2 | Helidon |
  + | JD Edwards EnterpriseOne Tools, versions 9.2.0.0-9.2.26.6 | JD Edwards |
  + | Management Cloud Engine, version 26.1.0.0.3 | Management Cloud Engine |
  + | Oracle Access Manager, versions 12.2.1.4.0, 14.1.2.1.0 | Fusion Middleware |
  + | Oracle Agile Engineering Data Management, version 6.2.1 | Oracle Supply Chain Products |
  + | Oracle AI Database Private Agent Factory, version 26.10 | Database |
  + | Oracle Application Testing Suite, version 13.3.0.1 | Oracle Application Testing Suite |
  + … 32 more added lines (read the cached page)

## https://www.oracle.com/security-alerts/cspunov2026.html
entries 2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce · +40/−0 lines since 2026-12-06T1406Z-audit (2026-12-06)
  + | Affected Products and Versions | Patch Availability Document |
  + | Oracle Global Lifecycle Management OPatch, version 12.2.0.1.52 | Database |
  + | Helidon, versions 3.0.0-3.2.22, 4.0.0-4.5.6, 27.0.0-27.0.1 | Helidon |
  + | JD Edwards EnterpriseOne Localizations, version 9.2 | JD Edwards |
  + | MySQL Cluster, versions 8.0.0-8.0.50, 8.4.0-8.4.13, 9.7.0-9.7.4, 26.10, 8.0.0-8.0.50, 8.4.0-8.4.13, 9.7.0-9.7.4, 26.10 | MySQL |
  + | MySQL Server, versions 8.4.0-8.4.13, 9.7.0-9.7.4, 26.10 | MySQL |
  + | MySQL Shell, version 26.10.0 | MySQL |
  + | MySQL Workbench, version 26.10.0 | MySQL |
  + … 32 more added lines (read the cached page)

## https://www.teamviewer.com/en/resources/trust-center/security-bulletins/tv-2026-1017/
entries 2026-12-10/cve-2026-125690-teamviewer-clients-network-code-execution · +2/−0 lines since 2026-12-16T0355Z-intel (2026-12-16)
  + | CVE-ID | CVE-2026-125690 |
  + | CVSS3.1 Vector String | CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:C/C:H/I:H/A:H |

## https://www.tenable.com/blog/cve-2026-105519-frequently-asked-questions-about-microsoft-iis-zero-day-vulnerability-patched
entries 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw · +8/−2 lines since 2026-12-11T0355Z-intel (2026-12-11)
  ! **Update December 15:** The blog has been updated to include a statement on whether Tenable products are affected by CVE-2026-105519. It also updates the Current status table to show that Tenable has released plugins for
  + date_modified: "2026-12-15" # JSON-LD dateModified
  + | Has Tenable released product coverage? | Yes. Tenable has released Nessus and Web App Scanning plugins. See the [<u>CVE-2026-105519 plugins page</u>](https://www.tenable.com/cve/CVE-2026-105519/plugins) for the full li
  + **Are Tenable products affected by this vulnerability?**
  + At this time, no Tenable products or services are affected by CVE-2026-105519. We will update customers and this blog if more information comes to light. As always, please subscribe to [<u>tenable.com/security</u>](https
  + ### Change log
  + ## **Click here to review the change log history**
  + **December 10:** Original publication.

## https://censys.com/blog/nemesiis-cve-2026-142748-technical-analysis/
entries 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · +1/−0 lines since 2026-12-16T0355Z-intel (2026-12-16) · no signal words
  + | Azure Front Door / WAF | URL-encoded Unicode-quote and parenthesis regex (Microsoft guidance) |

## https://cert.pl/en/posts/2026/08/CVE-2026-64960/
entries 2026-08-21/atutor-13-cves-eol-no-fix-unauthenticated-admin-takeover · +9/−0 lines since 2026-12-14T0355Z-intel (2026-12-14) · no signal words
  + | Vulnerability type (CWE) | Unrestricted upload of file with dangerous type (CWE-434) |
  + | Vulnerability type (CWE) | Authorization bypass through User-Controlled key (CWE-639) |
  + | Vulnerability type (CWE) | Cross-Site request forgery (CSRF) (CWE-352) |
  + | Vulnerability type (CWE) | Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal') (CWE-22) |
  + | Vulnerability type (CWE) | Generation of Predictable Numbers or Identifiers (CWE-340) |
  + | Vulnerability type (CWE) | Missing Authorization (CWE-862) |
  + | Vulnerability type (CWE) | Server-Side request forgery (SSRF) (CWE-918) |
  + | Vulnerability type (CWE) | Improper neutralization of input during web page generation ('cross-site scripting') (CWE-79) |
  + … 1 more added lines (read the cached page)

## https://certvde.com/en/advisories/VDE-2026-116/
entries 2026-12-01/codesys-control-cve-2026-127148-unauth-rce-online-protocol · +16/−0 lines since 2026-12-02T1611Z-intel (2026-12-02) · no signal words
  + | CODESYS Control RTE (SL) | vers:generic/>=3.5.22.0|<3.5.22.50, vers:generic/>=3.5.0.0|<3.5.22.50 |
  + | CODESYS Control RTE (for Beckhoff CX) SL | vers:generic/>=3.5.22.0|<3.5.22.50, vers:generic/>=3.5.0.0|<3.5.22.50 |
  + | CODESYS Control Win (SL) | vers:generic/>=3.5.22.0|<3.5.22.50, vers:generic/>=3.5.0.0|<3.5.22.50 |
  + | CODESYS Control for BeagleBone SL | vers:generic/>=4.21.0.0|<4.24.0.0, vers:generic/>=3.5.0.0|<4.24.0.0 |
  + | CODESYS Control for IOT2000 SL | vers:generic/>=4.21.0.0|<4.24.0.0, vers:generic/>=3.5.0.0|<4.24.0.0 |
  + | CODESYS Control for Linux ARM SL | vers:generic/>=4.21.0.0|<4.24.0.0, vers:generic/>=3.5.0.0|<4.24.0.0 |
  + | CODESYS Control for Linux SL | vers:generic/>=4.21.0.0|<4.24.0.0, vers:generic/>=3.5.0.0|<4.24.0.0 |
  + | CODESYS Control for PFC100 SL | vers:generic/>=4.21.0.0|<4.24.0.0, vers:generic/>=3.5.0.0|<4.24.0.0 |
  + … 8 more added lines (read the cached page)

## https://confluence.atlassian.com/security/cve-2026-114938-memory-corruption-in-openjdk-leading-to-possible-remote-code-execution-in-multiple-products-1899528215.html
entries 2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce · +7/−0 lines since 2026-12-13T1406Z-audit (2026-12-13) · no signal words
  + | Related Jira Ticket(s) | BSERV-20746CONFSERVER-104638JSDSERVER-16952JRASERVER-79600BAM-26687 |
  + | Bamboo Data Center | 13.0.112.1.0 to 12.1.13 (LTS)10.2.0 to 10.2.26 (LTS) |
  + | Confluence Data Center | 9.2.0 to 9.2.28 (LTS)10.2.0 to 10.2.20 (LTS)11.0.0 to 11.0.1 |
  + | Jira Service Management Data Center | 11.3.0 to 11.3.13 (LTS)10.3.0 to 10.3.27 (LTS) |
  + | Jira Software Data Center | 11.3.0 to 11.3.13 (LTS)10.3.0 to 10.3.27 (LTS) |
  + | Bamboo Data Center | 13.0.212.1.14 (LTS)10.2.27 (LTS) |
  + | Confluence Data Center | 11.1.0 (coming December 1)10.2.22 (LTS)9.2.30 (LTS) |

## https://confluence.atlassian.com/security/cve-2026-90436-remote-code-execution-in-confluence-data-center-and-server-1874560038.html
entries 2026-11-11/confluence-dc-cve-2026-90436-apache-axis-remote-api-rce · +2/−0 lines since 2026-12-14T0355Z-intel (2026-12-14) · no signal words
  + | Related Jira Ticket(s) | CONFSERVER-104610 |
  + | Confluence Data Center | 1.x.x2.x.x3.x.x4.x.x5.x.x6.x.x7.x.x8.x.x9.x.x |

## https://github.com/ConnectWise-Advisories/Disclosures/tree/main/CVE-2026-127063
entries 2026-11-12/screenconnect-sckit-toolkit-pushed-to-hundreds-of-endpoints · +1/−0 lines since 2026-12-14T0355Z-intel (2026-12-14) · no signal words
  + | README.md | README.md |

## https://github.com/guiimoraes/CVE-2025-15467
entries 2026-07-29/cve-2025-15467-siemens-desigo-cc-cms-overflow-v7-unfixed · +1/−0 lines since 2026-12-14T0355Z-intel (2026-12-14) · no signal words
  + | .gitattributes | .gitattributes |

## https://github.com/sfewer-r7/CVE-2026-123007
entries 2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws · +3/−0 lines since 2026-12-13T1406Z-audit (2026-12-13) · no signal words
  + | NGINX_HTTP2_STANDALONE_REPRODUCTION.md | NGINX_HTTP2_STANDALONE_REPRODUCTION.md |
  + | README.md | README.md |
  + | nginx-http2-rce-720p-8x.gif | nginx-http2-rce-720p-8x.gif |

## https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-oct2026-node-js-Jj3SQ19u
entries 2026-11-07/cve-2026-111497-brotli-desigo-cc-mitel-openscape-cisco-duo · +1/−0 lines since 2026-12-11T0355Z-intel (2026-12-11) · no signal words
  + | Hypershield | v24.22.1-2026.10.22v1.30.0 (Nov 2026) |

## https://security.business.xerox.com/wp-content/uploads/2026/12/Xerox-Security-Bulletin-XRX26-023-for-NemesIIS-CVE-2026-142748.pdf
entries 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · +0/−11 lines since 2026-12-16T0355Z-intel (2026-12-16) · no signal words

## https://security.paloaltonetworks.com/CVE-2026-123633
entries 2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws · +5/−0 lines since 2026-12-16T0355Z-intel (2026-12-16) · no signal words
  + | 12.1.5 through 12.1.7-h* | Upgrade to 12.1.7-h15 or 12.1.10-h6 or later. |
  + | 12.1.2 through 12.1.4-h* | No action needed. |
  + | 11.2.11 through 11.2.13-h* | Upgrade to 11.2.13-h6 or 11.2.16-h3 or later. |
  + | 11.2.8 through 11.2.10-h* | Upgrade to 11.2.10-h19 or 11.2.16-h3 or later. |
  + | 11.2.0 through 11.2.7-h* | No action needed. |

## https://securitydocs.business.xerox.com/wp-content/uploads/2026/11/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v6.pdf
entries 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november · +0/−11 lines since 2026-12-16T0355Z-intel (2026-12-16) · no signal words

## https://securitydocs.business.xerox.com/wp-content/uploads/2026/11/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v7.pdf
entries 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november · +0/−11 lines since 2026-12-16T0355Z-intel (2026-12-16) · no signal words

## https://unit42.paloaltonetworks.com/cve-2026-123633-nginx-http2-vulnerability/
entries 2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws · +5/−0 lines since 2026-12-13T1406Z-audit (2026-12-13) · no signal words
  + | 12345 | ngx_reusable_connection(c, 1); if (h2c->state.incomplete) { return;} |
  + | 1234567 | h2c->processing++; if (h2c->connection->read->timer_set) { ngx_del_timer(h2c->connection->read);} return stream; |
  + | 12 | c->close = 1;c->read->handler(c->read); |
  + | 123 | if (ctx->event || ctx->timeout == 0) { return NGX_OK;} |
  + | Resolver socket | Split HEADERS frame header, worker_connections set to 16, 13 filler connections, a variable upstream hostname, a new resolver UDP socket and an abortive client close |

## https://www.cert.cyber.gouv.fr/alerte/CERTFR-2026-ALE-018/
entries 2026-11-18/mitel-micollab-misa-2026-0012-awv-unauth-command-injection · +5/−0 lines since 2026-12-11T0355Z-intel (2026-12-11) · no signal words
  + | Titre | Multiples vulnérabilités dans Mitel MiCollab et MiVoice Business Solution Virtual Instance |
  + | Source(s) | Bulletin de sécurité Mitel MISA-2026-0012 du 16 novembre 2026Bulletin de sécurité Mitel MISA-2026-0015 du 02 décembre 2026 |
  + | Date | Description |
  + | 02 décembre 2026 | Version initiale |
  + | 03 décembre 2026 | Ajout des informations de l'avis de sécurité MISA-2026-0015 |

## https://www.certvde.com/en/advisories/VDE-2026-169/
entries 2026-12-01/codesys-control-cve-2026-127148-unauth-rce-online-protocol · +26/−0 lines since 2026-12-02T1611Z-intel (2026-12-02) · no signal words
  + | CODESYS Control RTE (SL) | vers:generic/>=3.0.0.0|<3.5.22.50 |
  + | CODESYS Control RTE (for Beckhoff CX) SL | vers:generic/>=3.0.0.0|<3.5.22.50 |
  + | CODESYS Control Win (SL) | vers:generic/>=3.0.0.0|<3.5.22.50 |
  + | CODESYS Control for BeagleBone SL | vers:generic/>=3.5.0.0|<4.24.0.0 |
  + | CODESYS Control for IOT2000 SL | vers:generic/>=3.5.0.0|<4.24.0.0 |
  + | CODESYS Control for Linux ARM SL | vers:generic/>=3.5.0.0|<4.24.0.0 |
  + | CODESYS Control for Linux SL | vers:generic/>=3.5.0.0|<4.24.0.0 |
  + | CODESYS Control for PFC100 SL | vers:generic/>=3.5.0.0|<4.24.0.0 |
  + … 18 more added lines (read the cached page)

## https://www.certvde.com/en/advisories/VDE-2026-170/
entries 2026-12-01/codesys-control-cve-2026-127148-unauth-rce-online-protocol · +12/−0 lines since 2026-12-02T1611Z-intel (2026-12-02) · no signal words
  + | CODESYS Control for BeagleBone SL | vers:generic/>=4.21.0.0|<4.24.0.0, vers:generic/>=4.8.0.0|<4.24.0.0 |
  + | CODESYS Control for IOT2000 SL | vers:generic/>=4.21.0.0|<4.24.0.0, vers:generic/>=4.8.0.0|<4.24.0.0 |
  + | CODESYS Control for Linux ARM SL | vers:generic/>=4.21.0.0|<4.24.0.0, vers:generic/>=4.8.0.0|<4.24.0.0 |
  + | CODESYS Control for Linux SL | vers:generic/>=4.21.0.0|<4.24.0.0, vers:generic/>=4.8.0.0|<4.24.0.0 |
  + | CODESYS Control for PFC100 SL | vers:generic/>=4.21.0.0|<4.24.0.0, vers:generic/>=4.8.0.0|<4.24.0.0 |
  + | CODESYS Control for PFC200 SL | vers:generic/>=4.21.0.0|<4.24.0.0, vers:generic/>=4.8.0.0|<4.24.0.0 |
  + | CODESYS Control for PLCnext SL | vers:generic/>=4.21.0.0|<4.24.0.0, vers:generic/>=4.8.0.0|<4.24.0.0 |
  + | CODESYS Control for Raspberry Pi SL | vers:generic/>=4.21.0.0|<4.24.0.0, vers:generic/>=4.8.0.0|<4.24.0.0 |
  + … 4 more added lines (read the cached page)

## https://www.certvde.com/en/advisories/VDE-2026-171/
entries 2026-12-01/codesys-control-cve-2026-127148-unauth-rce-online-protocol · +2/−0 lines since 2026-12-02T1611Z-intel (2026-12-02) · no signal words
  + | CODESYS Control RTE (SL) | vers:generic/>=3.5.16.0|<3.5.22.50 |
  + | CODESYS Control RTE (for Beckhoff CX) SL | vers:generic/>=3.5.16.0|<3.5.22.50 |

## https://www.hivepro.com/threat-advisory/ai-driven-actor-hijacks-vcenter-sso-via-cve-2026-123903
entries 2026-11-25/vmsa-2026-0011-vcenter-bypass-esx-io-filter-rce · +1/−0 lines since 2026-12-16T0355Z-intel (2026-12-16) · no signal words
  + | IPv41 | 23[.]95[.]245[.]183 |

## https://www.microsoft.com/en-us/security/blog/2026/09/30/unauthenticated-command-injection-on-internet-facing-mail-servers-tracking-cve-2026-73570/
entries 2026-08-20/cve-2026-73570-zimbra-snmp-command-injection-exploited · +2/−0 lines since 2026-12-13T1406Z-audit (2026-12-13) · no signal words
  + | Shell startup | /etc/profile, /etc/bashrc, .bash_profile, .zprofile |
  + | SSH keys | .ssh/authorized_keys creation or modification |

## https://www.ncsc.gov.ie/pdfs/2612150283_CVE-2026-151937.pdf
entries 2026-12-16/cve-2026-151937-draytek-vigor2962-vigor3910-and-vigor3912 · +0/−11 lines since 2026-12-16T0355Z-intel (2026-12-16) · no signal words

Gone (HTTP 404 or 410: the publisher removed or moved the page, a dead citation the quality audit repoints, so open one only when its entry's fix or exploitation status rests on it alone): https://watchtowr.com/intelligence/php-cve-2026-115560-faq/ (2026-11-20/php-8-5-13-release-fpm-request-smuggling-session-flaws)

Unreadable this fire (the snapshot keeps the last good read; open one by hand only when its entry's exploitation or fix status rests on it): https://security-advisory.acronis.com/advisories/SEC-12645 (script shell)

Re-rendered (almost no line matches the last read: a new layout or reader, re-seeded, not compared; open one by hand only when its entry's fix or exploitation status rests on it): https://news.typo3.com/security/advisory/typo3-ext-sa-2026-054 (2026-12-16/typo3-december-2026-releases-unauthenticated-disclosure); https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/dsa-2023-08-01/ (2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack); https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/dsa-2025-03-01/ (2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack); https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/dsa-2026-12-01/ (2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack); https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/dsa-2026-12-02/ (2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack)

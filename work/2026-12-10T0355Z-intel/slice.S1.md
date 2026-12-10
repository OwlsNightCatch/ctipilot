# Your mission (S1)

Which vulnerabilities entered *confirmed* in-the-wild exploitation in-window? Which new flaws carry the imminent-exploitation profile (pre-auth RCE on an exposed edge class plus a public PoC plus verified scanning, or mechanics that force the timeline)? A flaw the regular patch cycle handles is a one-line drop. For every scheduled multi-product release in the window (Patch Tuesday, Oracle, SAP, Adobe, Fortinet, Ivanti, Cisco bundles, a CERT's multi-product bundle), which CVEs are exploited, publicly disclosed, or pre-auth network-reachable at CVSS ≥ 9.0? Each returns as an item or with a one-line drop reason, read from the vendor's own structured table (risk matrix, CSAF, update guide: for Microsoft one `msrc triage <YYYY-Mon>` prints every row at this bar, v4.115, and for Oracle one `oracle triage <YYYY-Mon>`, v4.117). Did a vendor or CERT revise an advisory a recent entry cites, or one behind an entry that still marks a CVE no-patch (replaced hotfix, new exploitation status, incomplete fix)? The revision watch at the end of your slice answers it mechanically: every cited advisory that changed since an earlier fire read it, with the lines the publisher added. Each one that moves what a defender does is an `update-of` item. Watchlisted products (the definition's § Organization watchlist duties). Shape: exploitation ground truth first (KEV, EUVD), then advisories and exploit research. Every candidate CVE pivots to the vendor advisory for component, prerequisites, affected and fixed versions, exploitation status with the named cluster, and passages.

# Slice S1 — 93 records (window 74 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row). An item marked `[covered? <term> → <entry>]` names a story that in-window entry carries: open it only when its title promises a development the entry lacks (`coverage_lookup.py check` prints the entry), and when the term is a false match, triage it as new. A mark reading `<CVE> (older entry)` names an entry outside the coverage window that carries the CVE: news on it is most likely a development, an update record on that entry when it clears PD-11.

## advisories-ncsc-nl — NCSC-NL — Security Advisories [essential/active, essential, lookback 74 h, rss, rel A]
url https://advisories.ncsc.nl/rss/advisories
probe: new, 21 unseen in-window item(s)
  - 2026-12-09 NCSC-2026-0552 [1.00] [H/H] Kwetsbaarheid verholpen in F5 Networks BIG-IP Access Policy Manager <https://advisories.ncsc.nl/advisory?id=NCSC-2026-0552>
  - 2026-12-09 NCSC-2026-0551 [1.00] [M/H] Kwetsbaarheden verholpen in WatchGuard Fireware OS <https://advisories.ncsc.nl/advisory?id=NCSC-2026-0551>
  - 2026-12-09 NCSC-2026-0550 [1.00] [H/H] Kwetsbaarheden verholpen in Microsoft .NET Framework en Windows HTTP.sys <https://advisories.ncsc.nl/advisory?id=NCSC-2026-0550>
  - 2026-12-09 NCSC-2026-0549 [1.00] [M/H] Kwetsbaarheden verholpen in Ivanti IT Service Management en Virtual Traffic Manager <https://advisories.ncsc.nl/advisory?id=NCSC-2026-0549>
  - 2026-12-09 NCSC-2026-0548 [1.00] [M/H] Kwetsbaarheden verholpen in Adobe ColdFusion <https://advisories.ncsc.nl/advisory?id=NCSC-2026-0548>
  - 2026-12-09 NCSC-2026-0547 [1.00] [M/H] Kwetsbaarheden verholpen in Google Android <https://advisories.ncsc.nl/advisory?id=NCSC-2026-0547>
  - 2026-12-09 NCSC-2026-0546 [1.00] [M/H] Kwetsbaarheden verholpen in Microsoft Dynamics <https://advisories.ncsc.nl/advisory?id=NCSC-2026-0546>
  - 2026-12-08 NCSC-2026-0545 [1.01] [M/H] Kwetsbaarheden verholpen in Microsoft System Center <https://advisories.ncsc.nl/advisory?id=NCSC-2026-0545>
  - 2026-12-08 NCSC-2026-0544 [1.00] [M/H] Kwetsbaarheden verholpen in Microsoft Developer Tools <https://advisories.ncsc.nl/advisory?id=NCSC-2026-0544>
  - 2026-12-08 NCSC-2026-0543 [1.00] [M/H] Kwetsbaarheden verholpen in Microsoft SQL Server <https://advisories.ncsc.nl/advisory?id=NCSC-2026-0543>
  - 2026-12-08 NCSC-2026-0542 [1.00] [M/H] Kwetsbaarheden verholpen in Microsoft Azure <https://advisories.ncsc.nl/advisory?id=NCSC-2026-0542>
  - 2026-12-08 NCSC-2026-0541 [1.00] [M/H] Kwetsbaarheden verholpen in Microsoft Office <https://advisories.ncsc.nl/advisory?id=NCSC-2026-0541>
  - … 9 more: `python3 tools/plan_sweep.py <run-id> --items advisories-ncsc-nl`
notes …orking read. | 2026-12-05 v4.67: `extract https://advisories.ncsc.nl/advisory?id=<id>` reads the advisory through its CSAF and caches it under that URL; `ncsc-nl csaf <id>` caches the same text there.

## anssi-fr — ANSSI / CERT-FR [essential/active, essential, lookback 74 h, api, rel A]
url https://www.cert.ssi.gouv.fr/ · feed https://www.cert.ssi.gouv.fr/feed/
probe: new, 35 unseen in-window item(s)
  - 2026-12-09 Multiples vulnérabilités dans Microsoft Azure (09 décembre 2026) <https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1701/>
  - 2026-12-09 Multiples vulnérabilités dans les produits Microsoft (09 décembre 2026) <https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1702/>
  - 2026-12-09 Multiples vulnérabilités dans Google Chrome (09 décembre 2026) <https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1696/>
  - 2026-12-09 Vulnérabilité dans les produits Belden (09 décembre 2026) <https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1706/>
  - 2026-12-09 Multiples vulnérabilités dans Node.js (09 décembre 2026) <https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1705/>
  - 2026-12-09 Multiples vulnérabilités dans Curl (09 décembre 2026) <https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1707/>
  - 2026-12-09 Multiples vulnérabilités dans Laravel (09 décembre 2026) <https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1708/>
  - 2026-12-09 Multiples vulnérabilités dans GitLab (09 décembre 2026) <https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1695/>
  - 2026-12-09 Multiples vulnérabilités dans les produits F5 (09 décembre 2026) <https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1712/>
  - 2026-12-09 Vulnérabilité dans Microsoft Office (09 décembre 2026) <https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1709/>
  - 2026-12-09 Multiples vulnérabilités dans Microsoft .Net (09 décembre 2026) <https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1699/>
  - 2026-12-09 Multiples vulnérabilités dans les produits Mozilla (09 décembre 2026) <https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1693/>
  - … 23 more: `python3 tools/plan_sweep.py <run-id> --items anssi-fr`
notes …record every fire instead of waiting for rotation (40 dated items, newest 2026-12-01). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## bsi-de — BSI Germany — CERT-Bund WID [essential/active, essential, lookback 74 h, rss, rel A]
url https://wid.cert-bund.de/content/public/securityAdvisory/rss · recipe `bsi-rss --hours 48 --feed`, probed as `bsi-rss --hours 75 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 109 unseen in-window item(s)
  - 2026-12-09 [NEU] [hoch] Red Hat Enterprise Linux (resource-agents): Schwachstelle ermöglicht Ausführen von beliebigem Programmcode mit Benutzerrechten (WID-SEC-2026-5159) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5159>
  - 2026-12-09 [NEU] [hoch] Node.js: Mehrere Schwachstellen (WID-SEC-2026-5153) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5153>
  - 2026-12-09 [NEU] [hoch] Unbound: Mehrere Schwachstellen (WID-SEC-2026-5154) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5154>
  - 2026-12-09 [NEU] [hoch] Red Hat Enterprise Linux (flatpak): Mehrere Schwachstellen (WID-SEC-2026-5125) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5125>
  - 2026-12-09 [NEU] [hoch] xwiki: Mehrere Schwachstellen (WID-SEC-2026-5120) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5120>
  - 2026-12-09 [NEU] [mittel] Laravel: Mehrere Schwachstellen (WID-SEC-2026-5158) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5158>
  - 2026-12-09 [NEU] [hoch] Erlang/OTP: Mehrere Schwachstellen ermöglichen Denial of Service (WID-SEC-2026-5157) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5157>
  - 2026-12-09 [NEU] [hoch] Red Hat OpenShift Console: Schwachstelle ermöglicht Umgehen von Sicherheitsvorkehrungen (WID-SEC-2026-5156) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5156>
  - 2026-12-09 [NEU] [hoch] Wazuh: Mehrere Schwachstellen (WID-SEC-2026-5155) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5155>
  - 2026-12-09 [NEU] [hoch] Lenovo Computer (MediaTek WLAN): Mehrere Schwachstellen (WID-SEC-2026-5152) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5152>
  - 2026-12-09 [NEU] [mittel] cURL: Mehrere Schwachstellen (WID-SEC-2026-5151) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5151>
  - 2026-12-09 [NEU] [hoch] Red Hat OpenStack: Schwachstelle ermöglicht Offenlegung von Informationen (WID-SEC-2026-5150) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5150>
  - … 97 more: `python3 tools/plan_sweep.py <run-id> --items bsi-de`
notes …ortal URL>` reads a WID-SEC advisory through its CSAF (notes, products, CVEs, references, revision history) and caches it under the portal URL entries cite; `bsi-csaf <id>` caches the same text there.

## cert-eu — CERT-EU [essential/active, essential, lookback 74 h, api, rel A]
url https://cert.europa.eu/publications/security-advisories · feed https://cert.europa.eu/publications/security-advisories-rss
probe: new, 2 unseen in-window item(s)
  - 2026-12-09 2026-024: Critical Vulnerabilities in Microsoft IIS, .NET Framework and HTTP.sys <https://cert.europa.eu/publications/security-advisories/2026-024/>
  - 2026-12-07 2026-023: Critical Zero-Day Vulnerability in Microsoft Exchange Server <https://cert.europa.eu/publications/security-advisories/2026-023/> [covered? microsoft exchange server → 2026-12-07/exchange-server-se-owa-cross-site-scripting-cve-2026-145693]
notes …3 (platform review, v4.64): the advisories RSS (the one `cert-eu recent` parses) is the probe feed, so a quiet day costs S1 no call. Its CET stamps read as UTC, an hour late, inside the window margin.

## cert-pl — CERT Polska / NASK [essential/active, essential, lookback 74 h, rss, rel A]
url https://cert.pl/en/news/ · feed https://cert.pl/en/rss.xml
probe: new, 3 unseen in-window item(s)
  - 2026-12-08 Vulnerability in Natec Octopus 2 software <https://cert.pl/en/posts/2026/12/CVE-2026-71412/>
  - 2026-12-08 Vulnerabilities in SDMC NME5410_MESH router software <https://cert.pl/en/posts/2026/12/CVE-2026-141248/>
  - 2026-12-08 Vulnerabilities in Quick.CMS software <https://cert.pl/en/posts/2026/12/CVE-2026-40554/>
notes … the feed for discovery. | 2026-09-29: fetch_method webfetch -> rss: rss_url is set and the 2026-08-05 note prefers the feed because /en/posts/ returns 403. (2026-09-29 operator-directed setup review)

## cisa-advisories — CISA Cybersecurity Advisories [essential/active, essential, lookback 74 h, bridge, rel A]
url https://www.cisa.gov/news-events/cybersecurity-advisories · feed https://www.cisa.gov/cybersecurity-advisories/all.xml · recipe `cisa csaf-recent 10`
probe: new, 11 unseen in-window item(s)
  - 2026-12-09 CISA Adds Six Known Exploited Vulnerabilities to Catalog <https://www.cisa.gov/news-events/alerts/2026/12/09/cisa-adds-six-known-exploited-vulnerabilities-catalog>
  - 2026-12-08 Siemens Industrial Edge Management Pro/Virtual <https://www.cisa.gov/news-events/ics-advisories/icsa-26-342-07>
  - 2026-12-08 Siemens Mendix OIDC Provider <https://www.cisa.gov/news-events/ics-advisories/icsa-26-342-08>
  - 2026-12-08 CEFALY Connected <https://www.cisa.gov/news-events/ics-advisories/icsa-26-342-01>
  - 2026-12-08 Siemens Mendix Runtime <https://www.cisa.gov/news-events/ics-advisories/icsa-26-342-09>
  - 2026-12-08 Siemens Industrial Edge <https://www.cisa.gov/news-events/ics-advisories/icsa-26-342-06>
  - 2026-12-08 Schneider Electric Oracle Java SE and OpenJDK <https://www.cisa.gov/news-events/ics-advisories/icsa-26-342-04> [covered? oracle java se → 2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce]
  - 2026-12-08 Siemens Desigo CC, Siveillance Control <https://www.cisa.gov/news-events/ics-advisories/icsa-26-342-05>
  - 2026-12-08 Hitachi Energy RTU500 series CMU <https://www.cisa.gov/news-events/ics-advisories/icsa-26-342-03>
  - 2026-12-08 CISA Malcolm <https://www.cisa.gov/news-events/ics-advisories/icsa-26-342-02>
  - 2026-12-07 CISA Adds One Known Exploited Vulnerability to Catalog <https://www.cisa.gov/news-events/alerts/2026/12/07/cisa-adds-one-known-exploited-vulnerability-catalog>
notes …02 it carries the 2026-11-30 agentic-framework alert and the KEV-addition alerts, so no separate alerts feed is needed. The direct read works again, and the probe swept it as quiet in the 13:25Z fire.

## cisa-kev — CISA Known Exploited Vulnerabilities Catalog [essential/active, essential, lookback 74 h, api, rel A]
url https://www.cisa.gov/known-exploited-vulnerabilities-catalog
notes ….08.18 and the four 2026-08-18 additions; the feed path works when every cisa.gov HTML path 403s. | 2026-09-30 (v4.18): KEV stays on `cisa-kev`, which reads in-container with no reader. CLAUDE.md now allows WebFetch on cisa.gov pages that have no structured recipe (news, alerts, directives), so the older 'Do NOT call WebFetch on cisa.gov' line applies to the KEV feed only. (2026-09-30T0634Z-audit)

## enisa-euvd — ENISA EU Vulnerability Database (EUVD) [essential/active, essential, lookback 74 h, api, rel A]
url https://euvd.enisa.europa.eu/ · recipe `enisa-euvd window --hours 48`
notes …ads the window itself with `fetch_source.py enisa-euvd window --hours <window>` (the search API paged, every record at 9.0+ published in the window plus the exploited listing's updates, compact rows) and closes slice.S1.md with it, CVEs already in cves_seen folded. The `recent` listings return eight rows each and are a spot check only. Drill a row through the vendor advisory its record references.

## ncsc-ch-security-hub — NCSC Switzerland — Cyber Security Hub (CSH) / GovCERT.ch [essential/active, essential, lookback 74 h, api, rel A]
url https://security-hub.ncsc.admin.ch/#/dashboard · recipe `ncsc-csh recent 1 --json`, probed as `ncsc-csh recent 60 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 6 unseen in-window item(s)
  - 2026-12-09 [Advisory] Microsoft IIS & .NET Framework: Unauthenticated RCE via Code Injection (CVE-2026-142748) (revised 2026-12-09) <https://security-hub.ncsc.admin.ch/#/posts/13320>
  - 2026-12-09 [Advisory] Ivanti ITSM: Critical Remote Code Execution (CVE-2026-126124) <https://security-hub.ncsc.admin.ch/#/posts/13328>
  - 2026-12-09 [Advisory] Microsoft Patch Tuesday December 2026 <https://security-hub.ncsc.admin.ch/#/posts/13322>
  - 2026-12-08 [Advisory] Veeam ONE and Service Provider Console: Multiple Critical Vulnerabilities (revised 2026-12-08) <https://security-hub.ncsc.admin.ch/#/posts/12829>
  - 2026-12-07 [Advisory] TeamViewer Clients: Critical Network Remote Code Execution (CVE-2026-125690) <https://security-hub.ncsc.admin.ch/#/posts/13304>
  - 2026-12-07 [Advisory] Microsoft Exchange Server: Critical XSS Zero-Day via OWA (CVE-2026-145693) <https://security-hub.ncsc.admin.ch/#/posts/13300> [covered? CVE-2026-145693 → 2026-12-07/exchange-server-se-owa-cross-site-scripting-cve-2026-145693]
notes …nd `--feed` the dashboard listing in feed shape, which the planner probes (a revised post counts from its revision). Cited posts are living pages: the revision watch reads each through its API record.

## ncsc-uk — NCSC UK [essential/active, essential, lookback 74 h, bridge, rel A]
url https://www.ncsc.gov.uk/section/keep-up-to-date/reports-advisories · feed https://www.ncsc.gov.uk/api/1/services/v1/all-rss-feed.xml
probe: new, 2 unseen in-window item(s)
  - 2026-12-09 Active exploitation of vulnerability affecting Microsoft .NET Framework ASP.NET <https://www.ncsc.gov.uk/news/active-exploitation-of-vulnerability-affecting-microsoft-net-framework-aspnet>
  - 2026-12-08 SIM swap fraud: how criminals use phone numbers to access your online accounts <https://www.ncsc.gov.uk/blogs/sim-swap-fraud-how-criminals-use-phone-numbers-to-access-your-online-accounts>
notes …log, none incident- or advisory-shaped. | 2026-10-09 (2026-10-09T0255Z-intel): `extract` returns the raw HTML page for news items; the article text is in the body markup and reads after tag stripping.

## watchtowr — watchTowr Labs [essential/active, essential, lookback 74 h, rss, rel B]
url https://labs.watchtowr.com/ · feed https://labs.watchtowr.com/rss/
probe: quiet, 0 unseen in-window item(s) — newest item 2026-11-05
notes …hTowr now publishes vulnerability FAQs under https://watchtowr.com/intelligence/ (the PHP2Shell FAQ is there and `extract` reads it); the labs RSS feed does not carry them, so the feed under-collects.

## fortinet-psirt — Fortinet FortiGuard PSIRT advisories [essential/active, essential, lookback 74 h, rss, rel A]
url https://www.fortiguard.com/psirt · feed https://filestore.fortinet.com/fortiguard/rss/ir.xml
probe: new, 16 unseen in-window item(s)
  - 2026-12-09 Authentication bypass in administrative interface <https://fortiguard.fortinet.com/psirt/FG-IR-26-290>
  - 2026-12-09 Concurrent execution using shared resource with improper synchronization in httpd <https://fortiguard.fortinet.com/psirt/FG-IR-26-292>
  - 2026-12-09 Denial of service in the SSLVPN <https://fortiguard.fortinet.com/psirt/FG-IR-26-288>
  - 2026-12-09 Improper authentication in OFTP <https://fortiguard.fortinet.com/psirt/FG-IR-26-294>
  - 2026-12-09 Improper input validation in Windows Agent Templates <https://fortiguard.fortinet.com/psirt/FG-IR-26-286>
  - 2026-12-09 Improper limitation of a pathname to a restricted directory in clusterd <https://fortiguard.fortinet.com/psirt/FG-IR-26-295>
  - 2026-12-09 Incorrect comparison in clusterd <https://fortiguard.fortinet.com/psirt/FG-IR-26-293>
  - 2026-12-09 Missing release of memory after effective lifetime in iked <https://fortiguard.fortinet.com/psirt/FG-IR-26-291>
  - 2026-12-09 Multiple Improper Access Control vulnerabilities inside API endpoints <https://fortiguard.fortinet.com/psirt/FG-IR-26-283>
  - 2026-12-09 OS command injection in SNMP Trap <https://fortiguard.fortinet.com/psirt/FG-IR-26-284>
  - 2026-12-09 Out of Bound Write in capwap <https://fortiguard.fortinet.com/psirt/FG-IR-26-289>
  - 2026-12-09 Path confusion vulnerability in GUI <https://fortiguard.fortinet.com/psirt/FG-IR-26-280>
  - … 4 more: `python3 tools/plan_sweep.py <run-id> --items fortinet-psirt`
notes …l run: the PSIRT RSS `https://filestore.fortinet.com/fortiguard/rss/ir.xml` reads (S1; newest FG-IR-26-188, 2026-11-02) while the HTML listing is stale and omits FG-IR-26-186 to -188; prefer the feed.

## msrc-update-guide — Microsoft Security Response Center, Security Update Guide [essential/active, essential, lookback 74 h, api, rel A]
url https://msrc.microsoft.com/update-guide · recipe `msrc recent 10`, probed as `msrc recent 60 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 197 unseen in-window item(s)
  - 2026-12-08 CVE-2026-20961 Microsoft Entra Connect Elevation of Privilege Vulnerability [publicly disclosed] (CVSS 7.2) <https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-20961>
  - 2026-12-08 CVE-2026-135312 Windows Narrator Elevation of Privilege Vulnerability [publicly disclosed] (CVSS 6.8) <https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-135312>
  - 2026-12-09 CVE-2026-142748 .NET Framework Remote Code Execution Vulnerability [pre-auth network] (CVSS 9.8) (revised: Information published.) <https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-142748>
  - 2026-12-08 CVE-2026-132573 Microsoft Exchange Server Spoofing Vulnerability [pre-auth network] (CVSS 9.3) <https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-132573> [covered? microsoft exchange server → 2026-12-07/exchange-server-se-owa-cross-site-scripting-cve-2026-145693]
  - 2026-12-08 CVE-2026-132575 Microsoft Exchange Server Remote Code Execution Vulnerability [pre-auth network] (CVSS 9.8) <https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-132575> [covered? microsoft exchange server → 2026-12-07/exchange-server-se-owa-cross-site-scripting-cve-2026-145693]
  - 2026-12-08 CVE-2026-135332 Microsoft Defender Remote Code Execution Vulnerability [pre-auth network] (CVSS 9.8) <https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-135332>
  - 2026-12-08 CVE-2026-122851 Windows DNS Elevation of Privilege Vulnerability [pre-auth network] (CVSS 9.8) <https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-122851>
  - 2026-12-08 CVE-2026-130196 Microsoft Office SharePoint Remote Code Execution Vulnerability [pre-auth network] (CVSS 9.8) <https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-130196>
  - 2026-12-08 CVE-2026-130134 Microsoft Office Visio Remote Code Execution Vulnerability [pre-auth network] (CVSS 9.8) <https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-130134>
  - 2026-12-08 CVE-2026-132566 Windows Kerberos Remote Code Execution Vulnerability [pre-auth network] (CVSS 9.8) <https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-132566>
  - 2026-12-08 CVE-2026-130095 Microsoft Office Visio Remote Code Execution Vulnerability [pre-auth network] (CVSS 9.8) <https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-130095>
  - 2026-12-08 CVE-2026-109470 Remote Desktop Client Remote Code Execution Vulnerability [pre-auth network] (CVSS 9.6) <https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-109470>
  - … 185 more in the probe, ranked below these: `python3 tools/fetch_source.py --run <run-id> msrc triage 2026-Dec` prints the release's every row at the bar in one call (never `--items` for a release day)
notes … every row of its seven-day window and ranks those rows first, so the twelve the slice shows on a Patch Tuesday (about 1,100 rows) lead with the zero-day. Never `msrc cvrf` for a triage (about 40 MB).

## paloalto-psirt — Palo Alto Networks Security Advisories [essential/active, essential, lookback 74 h, rss, rel A]
url https://security.paloaltonetworks.com/ · feed https://security.paloaltonetworks.com/rss.xml
probe: new, 13 unseen in-window item(s)
  - 2026-12-09 CVE-2026-0335 Idira PAM Self-Hosted- Digital Vault: Improper Authorization Vulnerability (Severity: MEDIUM) <https://security.paloaltonetworks.com/CVE-2026-0335>
  - 2026-12-09 CVE-2026-0336 Idira PAM Self-Hosted - Digital Vault: Sensitive Information Disclosure in Deployment Logs (Severity: MEDIUM) <https://security.paloaltonetworks.com/CVE-2026-0336>
  - 2026-12-09 CVE-2026-0334 Idira PAM Self-Hosted - Digital Vault: Improper Authorization Vulnerability in PKI Implementation (Severity: MEDIUM) <https://security.paloaltonetworks.com/CVE-2026-0334>
  - 2026-12-09 CVE-2026-0339 Idira PAM Self-Hosted - Digital Vault: Improper Authorization (Severity: MEDIUM) <https://security.paloaltonetworks.com/CVE-2026-0339>
  - 2026-12-09 PAN-SA-2026-0016 Chromium: Monthly Vulnerability Update (December 2026) (Severity: HIGH) <https://security.paloaltonetworks.com/PAN-SA-2026-0016>
  - 2026-12-09 CVE-2026-0337 Idira PAM Self-Hosted - PSM: Sensitive Information Disclosure in Deployment Logs (Severity: MEDIUM) <https://security.paloaltonetworks.com/CVE-2026-0337>
  - 2026-12-09 CVE-2026-0333 Idira Secrets Manager: Man-in-the-Middle Code Execution on Windows (Severity: MEDIUM) <https://security.paloaltonetworks.com/CVE-2026-0333>
  - 2026-12-09 CVE-2026-0340 Idira PAM Self-Hosted: Authenticated Remote Code Execution (Severity: MEDIUM) <https://security.paloaltonetworks.com/CVE-2026-0340>
  - 2026-12-09 CVE-2026-0342 PAN-OS: Improper Signature Validation Vulnerability (Severity: HIGH) <https://security.paloaltonetworks.com/CVE-2026-0342>
  - 2026-12-09 CVE-2026-0343 PAN-OS: Authenticated Remote Code Execution (RCE) (Severity: MEDIUM) <https://security.paloaltonetworks.com/CVE-2026-0343>
  - 2026-12-09 CVE-2026-0341 Idira Secrets Manager: Improper Check for Unusual or Exceptional Conditions Vulnerability (Severity: MEDIUM) <https://security.paloaltonetworks.com/CVE-2026-0341>
  - 2026-12-09 CVE-2026-0332 Idira PAM Self-Hosted: Session Fixation Vulnerability in SAML Login (Severity: MEDIUM) <https://security.paloaltonetworks.com/CVE-2026-0332>
  - … 1 more: `python3 tools/plan_sweep.py <run-id> --items paloalto-psirt`
notes …28 (S1): https://security.paloaltonetworks.com/json/CVE-<id> returns the advisory as CVE JSON with `exploits`, CVSS 4.0 metrics and a timestamped timeline; extract of the HTML page drops the Timeline.

## adobe-psirt — Adobe PSIRT — Security Bulletins [standard/active, new, lookback 74 h, bridge, rel A]
url https://www.adobe.com/chimera-api/collection?originSelection=hawks&contentTypeTags=caas:content-type/documentation&collectionTags=caas:trust-center/security-bulletin&language=en&country=us&size=250&draft=false · recipe `adobe 20`, probed as `adobe 60 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 11 unseen in-window item(s)
  - 2026-12-08 Security updates for eMudhra-related certificate trust issues in Adobe products security-advisory (Priority 3, 0 CVEs) <https://www.adobe.com/trust/security/products/security-advisory/emudhra>
  - 2026-12-08 APSB26-237 commerce (Priority 3, 3 CVEs) <https://www.adobe.com/trust/security/products/commerce/apsb26-237>
  - 2026-12-08 APSB26-236 experience-manager (Priority 2, 2 CVEs) <https://www.adobe.com/trust/security/products/experience-manager/apsb26-236>
  - 2026-12-08 APSB26-226 bridge (Priority 3, 4 CVEs) <https://www.adobe.com/trust/security/products/bridge/apsb26-226>
  - 2026-12-08 APSB26-224 dreamweaver (Priority 2, 12 CVEs) <https://www.adobe.com/trust/security/products/dreamweaver/apsb26-224>
  - 2026-12-08 APSB26-207 illustrator (Priority 3, 11 CVEs) <https://www.adobe.com/trust/security/products/illustrator/apsb26-207>
  - 2026-12-08 APSB26-204 acrobat (Priority 3, 36 CVEs) <https://www.adobe.com/trust/security/products/acrobat/apsb26-204>
  - 2026-12-08 APSB26-192 coldfusion (Priority 2, 19 CVEs) <https://www.adobe.com/trust/security/products/coldfusion/apsb26-192>
  - 2026-12-08 APSB26-186 indesign (Priority 3, 5 CVEs) <https://www.adobe.com/trust/security/products/indesign/apsb26-186>
  - 2026-12-08 APSB26-177 incopy (Priority 3, 3 CVEs) <https://www.adobe.com/trust/security/products/incopy/apsb26-177>
  - 2026-12-08 APSB26-106 aem-forms (Priority 2, 21 CVEs) <https://www.adobe.com/trust/security/products/aem-forms/apsb26-106>
notes … CVEs | bulletin), newest first by cardDate, and `--json` the feed shape the planner probes, so the record is probed like a feed. Per-bulletin CVE tables still read raw with `url <bulletin> --direct`.

## aikido-security — Aikido Security (aikido.dev) [standard/active, new, lookback 74 h, rss, rel B]
url https://www.aikido.dev/blog · feed https://www.aikido.dev/blog/rss.xml
probe: new, 9 unseen in-window item(s)
  - 2026-12-09 Top Cobalt alternatives for pentesting (PTaaS) in 2026 <https://www.aikido.dev/blog/top-cobalt-alternatives-penetration-testing>
  - 2026-12-09 Top Check Point alternatives for cloud and network security <https://www.aikido.dev/blog/check-point-alternatives>
  - 2026-12-09 HashiCorp suspends HCP Terraform after finding unauthorized access <https://www.aikido.dev/blog/hcp-terraform-unauthorized-access>
  - 2026-12-09 NemesIIS: Critical IIS and ASP.NET RCE, affected versions and how to fix it (CVE-2026-142748) <https://www.aikido.dev/blog/nemesiis>
  - 2026-12-08 Top software security tools for telecom companies <https://www.aikido.dev/blog/top-software-security-tools-for-telecom>
  - 2026-12-08 Top software security tools for SaaS companies <https://www.aikido.dev/blog/top-software-security-tools-for-saas>
  - 2026-12-07 Top 6 open source AI pentesting tools in 2026 <https://www.aikido.dev/blog/top-open-source-ai-pentesting-tools>
  - 2026-12-07 Top 6 AI pentesting tools for mobile applications <https://www.aikido.dev/blog/top-ai-pentesting-tools-for-mobile-applications>
  - 2026-12-07 Stolen HashiCorp release keys put Terraform and Vault users at risk <https://www.aikido.dev/blog/stolen-hashicorp-release-keys-users-at-risk>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## censys-blog — Censys Research [standard/active, new, lookback 74 h, rss, rel B]
url https://censys.com/resources/blog/ · feed https://censys.com/feed/
probe: new, 3 unseen in-window item(s)
  - 2026-12-09 The Ultimate Guide to Network Security and Preemptive Blocking with Censys <https://censys.com/blog/the-ultimate-guide-to-network-security-and-preemptive-blocking-with-censys/>
  - 2026-12-08 Supplier Risk Management Has One Job: Tell You Who Is Exposed <https://censys.com/blog/supplier-risk-management-who-is-exposed/>
  - 2026-12-07 Let’s not forget the good news in cybersecurity <https://censys.com/blog/lets-not-forget-the-good-news-in-cybersecurity/>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## chrome-releases — Chrome Releases (Security Updates) [standard/active, new, lookback 74 h, rss, rel A]
url https://chromereleases.googleblog.com/ · feed https://feeds.feedburner.com/GoogleChromeReleases · recipe `extract https://chromereleases.googleblog.com/search/label/Stable%20updates`
probe: new, 11 unseen in-window item(s)
  - 2026-12-09 Stable Channel Update for ChromeOS / ChromeOS Flex <https://chromereleases.googleblog.com/2026/12/stable-channel-update-for-chromeos_01698210247.html>
  - 2026-12-09 Early Stable Update for Desktop <https://chromereleases.googleblog.com/2026/12/early-stable-update-for-desktop_01645175185.html>
  - 2026-12-09 Chrome for Android Update <https://chromereleases.googleblog.com/2026/12/chrome-for-android-update_0928879914.html>
  - 2026-12-09 Chrome Beta for Desktop Update <https://chromereleases.googleblog.com/2026/12/chrome-beta-for-desktop-update_040269071.html>
  - 2026-12-09 Chrome Beta for iOS Update <https://chromereleases.googleblog.com/2026/12/chrome-beta-for-ios-update_01846784104.html>
  - 2026-12-09 Chrome Beta for Android Update <https://chromereleases.googleblog.com/2026/12/chrome-beta-for-android-update_0332227649.html>
  - 2026-12-08 Chrome for Android Update <https://chromereleases.googleblog.com/2026/12/chrome-for-android-update_01806572868.html>
  - 2026-12-08 Beta Channel Update for ChromeOS / ChromeOS Flex <https://chromereleases.googleblog.com/2026/12/beta-channel-update-for-chromeos_01000898261.html>
  - 2026-12-08 Stable Channel Update for Desktop <https://chromereleases.googleblog.com/2026/12/stable-channel-update-for-desktop_01009249016.html>
  - 2026-12-08 Extended Stable Update for Desktop <https://chromereleases.googleblog.com/2026/12/extended-stable-update-for-desktop_01679392821.html>
  - 2026-12-08 Chrome Dev for Android Update <https://chromereleases.googleblog.com/2026/12/chrome-dev-for-android-update_0703134679.html>
notes …m/2026/11/stable-channel-update-for-desktop.html) reads the full release notes. | 2026-11-23 run (2026-11-23T0355Z-intel): the post feed 302s: use the feedburner feed plus a raw url fetch on the post.

## cisco-psirt — Cisco PSIRT [standard/active, new, lookback 74 h, rss, rel A]
url https://sec.cloudapps.cisco.com/security/center/psirtrss20/CiscoSecurityAdvisory.xml
probe: new, 3 unseen in-window item(s)
  - 2026-12-09 Vulnerabilities in Node.js and Brotli Affecting Cisco Products: October 2026 <https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-oct2026-node-js-Jj3SQ19u?vs_f=Cisco%20Security%20Advisory%26vs_cat=Security%20Intelligence%26vs_type=RSS%26vs_p=Vulnerabilities%20in%20Node.js%20and%20Brotli%20Affecting%20Cisco%20Products:%20October%202026%26vs_k=1>
  - 2026-12-09 Cisco Secure Email Gateway Code Injection Vulnerability <https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-esa-code-inj-8zUTerfW?vs_f=Cisco%20Security%20Advisory%26vs_cat=Security%20Intelligence%26vs_type=RSS%26vs_p=Cisco%20Secure%20Email%20Gateway%20Code%20Injection%20Vulnerability%26vs_k=1>
  - 2026-12-08 Vulnerabilities in nginx Affecting Cisco Products: November 2026 <https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-nginx-nov-2026-e8jska2s?vs_f=Cisco%20Security%20Advisory%26vs_cat=Security%20Intelligence%26vs_type=RSS%26vs_p=Vulnerabilities%20in%20nginx%20Affecting%20Cisco%20Products:%20November%202026%26vs_k=1>
notes …psirtrss20/CiscoSecurityAdvisory.xml 25` returns dated items including Interim revisions; the advisory page reads with extract (prose) and `url --direct` (vulnerable-products table, revision history).

## flatt-security — GMO Flatt Security Research (RyotaK) [standard/active, new, lookback 74 h, rss, rel B]
url https://flatt.tech/research/ · feed https://flatt.tech/research/index.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-10 Software Supply Chain Attack on pyxcp: Overview and Response Guidance <https://flatt.tech/research/posts/pyxcp-pypi-supply-chain-attack/>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## github-advisory — GitHub Advisory Database [standard/active, new, lookback 74 h, bridge, rel B]
url https://github.com/advisories · recipe `ghsa 100 --feed`, probed as `ghsa 100 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 13 unseen in-window item(s), 1 whose every CVE an entry covers
  - 2026-12-09 Enclave: Sandbox escape through host-realm functions behind the membrane in @enclave-vm/core (npm:@enclave-vm/core) <https://github.com/advisories/GHSA-7h2h-f5h3-mjg5>
  - 2026-12-09 CircleCI MCP Server: Unauthenticated command injection in run_evaluation_tests leads to RCE in the CircleCI runner (npm:@circleci/mcp-server-circleci) <https://github.com/advisories/GHSA-m9x7-h9px-p447>
  - 2026-12-09 CircleCI MCP Server: DNS rebinding allows invocation of MCP tools using the server-held PAT (npm:@circleci/mcp-server-circleci) <https://github.com/advisories/GHSA-jwj7-74jh-p5c4>
  - 2026-12-09 ZITADEL: Unauthenticated account takeover via passkey enrollment on Login V1 and Login V2 (Go:github.com/zitadel/zitadel) <https://github.com/advisories/GHSA-45f2-5q3r-xgg6>
  - 2026-12-09 ZITADEL: Unauthenticated Account Pre-Hijacking via Forged External Identity Provider Callback in Login V1 (Go:github.com/zitadel/zitadel) <https://github.com/advisories/GHSA-738m-7888-jfv8>
  - 2026-12-09 Enclave: Protection Mechanism Failure in @enclave-vm/core (npm:@enclave-vm/core) <https://github.com/advisories/GHSA-r2vf-x7cg-3g52>
  - 2026-12-09 Enclave: Sandbox Escape - return-value sanitizer leaks host callback via Proxy .map() (npm:enclave-vm) <https://github.com/advisories/GHSA-6mpw-63xj-mghh>
  - 2026-12-09 Enclave: Sandbox Escape - callTool().then() leaks unwrapped host Promise (npm:enclave-vm) <https://github.com/advisories/GHSA-grmc-r8vw-226r>
  - 2026-12-09 GeoServer: ImageMosaic Remote Code Execution vulnerability via file upload (Maven:org.geoserver:gs-restconfig) <https://github.com/advisories/GHSA-hw87-7mx2-47cw> [covered? geoserver → 2026-11-25/geoserver-five-step-unauthenticated-rce-chain-public-poc]
  - 2026-12-08 MongoDB Node.js driver SRV validation can redirect database traffic outside the expected domain (npm:mongodb) <https://github.com/advisories/GHSA-qmhq-mh7j-xr7c>
  - 2026-12-08 Gogs: Arbitrary file write via git diff --output argument injection in DiffBinary (Go:gogs.io/gogs) <https://github.com/advisories/GHSA-2grc-qr7q-6m36>
  - 2026-12-07 Versity Gateway: Pre-auth LDAP filter injection via access-key-id allows blind extraction of user secret keys (Go:github.com/versity/versitygw) <https://github.com/advisories/GHSA-h9jm-vfr6-ppcp>
  - … 1 more: `python3 tools/plan_sweep.py <run-id> --items github-advisory`
notes …ge, summary). S1 read this record by hand in every fire of 2026-12-04 to 12-07, up to 100 records with their full descriptions. `ghsa 100 --days N` prints the lines, `--severity high` widens the read.

## greynoise — GreyNoise Labs [standard/active, new, lookback 74 h, bridge, rel B]
url https://www.greynoise.io/blog · feed https://www.greynoise.io/blog/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-09 ThreatWatch: NemesIIS (CVE-2026-142748) Tracker <https://www.greynoise.io/blog/threatwatch-nemesiis-cve-2026-142748-tracker>
notes …record every fire instead of waiting for rotation (60 dated items, newest 2026-11-23). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## hadrian-labs — Hadrian [standard/active, new, lookback 74 h, bridge, rel B]
url https://hadrian.io/blog · recipe `sitemap https://hadrian.io/sitemap.xml --prefix https://hadrian.io/blog/`
probe: new, 1 unseen in-window item(s) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-09 refrigeration attacks exposed controllers 2027 <https://hadrian.io/blog/refrigeration-attacks-exposed-controllers-2027>
notes …nt. | 2026-12-03 (platform review): the probe reads the site's sitemap under the blog path, slug titles and lastmod dates, so a re-saved old post can show as new (take each post's date from its page).

## jpcert — JPCERT/CC (Japan) [standard/active, new, lookback 74 h, rss, rel A]
url https://www.jpcert.or.jp/english/index.html · feed https://www.jpcert.or.jp/english/rss/jpcert-en.rdf
probe: new, 2 unseen in-window item(s)
  - 2026-12-09 Security Alert: Alert Regarding Vulnerabilities in Adobe Acrobat and Reader (APSB26-204) <https://www.jpcert.or.jp/english/at/2026/at260038.html>
  - 2026-12-09 Security Alert: Microsoft Releases December 2026 Security Updates <https://www.jpcert.or.jp/english/at/2026/at260037.html>
notes …lity audit: the HTML alert page returns an empty skeleton on extract and WebFetch; discovery via python3 tools/fetch_source.py feed https://www.jpcert.or.jp/english/rss/jpcert-en.rdf 20 (dated items).

## keycloak — Keycloak Project (security advisories / release notes) [standard/active, new, lookback 74 h, rss, rel A]
url https://www.keycloak.org/security · feed https://www.keycloak.org/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-08 Keycloak Node.js Adapter End-of-Life <https://www.keycloak.org/2026/12/node-js-connect-eol>
notes …9-29: rss_url pinned to https://www.keycloak.org/rss.xml (fetch_method is rss but the feed lived only in the notes, so it never reached the research slice). (2026-09-29 operator-directed setup review)

## mozilla-mfsa — Mozilla Foundation Security Advisories [standard/active, new, lookback 74 h, bridge, rel A]
url https://www.mozilla.org/en-US/security/advisories/ · feed https://github.com/mozilla/foundation-security-advisories/commits/main/announce.atom
probe: new, 6 unseen in-window item(s)
  - 2026-12-08 Update advisory YML files <https://github.com/mozilla/foundation-security-advisories/commit/350733a0a0e55ccf9dd63a4b81e24a5dcb6c249d>
  - 2026-12-08 Update advisory YML files <https://github.com/mozilla/foundation-security-advisories/commit/e0dfd0531a1430c4ad86b93617a6cbe69e1352c9>
  - 2026-12-08 Update advisory YML files <https://github.com/mozilla/foundation-security-advisories/commit/ef9d573ddc6f79182e36eee35493bc36a787a37e>
  - 2026-12-08 Update advisory YML files <https://github.com/mozilla/foundation-security-advisories/commit/51fbb616caefa28919c356ad4be0873e5d4c0f31>
  - 2026-12-08 Update advisory YML files <https://github.com/mozilla/foundation-security-advisories/commit/4c98d7e98b98b4270d3eb8acb386e0207334eba8>
  - 2026-12-08 Update advisory YML files <https://github.com/mozilla/foundation-security-advisories/commit/780c2628db693e2b6b2af2cbd6f9b4d4357cd5de>
notes …s_url is the advisory repository's commit feed, whose titles carry no security vocabulary, so the health check judges the advisory listing (extract reads it); the planner still probes the commit feed.

## mysites-guru — mySites.guru (Joomla/WordPress fleet security) [standard/active, new, lookback 74 h, rss, rel B]
url https://mysites.guru/blog/ · feed https://mysites.guru/rss.xml
probe: new, 11 unseen in-window item(s)
  - 2026-12-08 Kunena 7.1.2 Fixes a Post That Crashes the Topic Page, and 6.4.19 Does Not <https://mysites.guru/blog/kunena-7-1-2-security-release/>
  - 2026-12-08 YOOtheme ZOO 4.1.69 Fixes a SQL Injection and an Unauthenticated XSS <https://mysites.guru/blog/zoo-4-1-69-security-release/>
  - 2026-12-08 JComments 4.0.37 and 5.0.7 Fix Stored XSS and Guest Comment Tampering <https://mysites.guru/blog/jcomments-4-0-37-5-0-7-security-release/>
  - 2026-12-07 VirtueMart 4.8.11 Is a Backdoored Release, Already Exploited: Do Not Install It <https://mysites.guru/blog/virtuemart-4-8-11-backdoor/>
  - 2026-12-07 JoomGallery 4.4.3 Fixes an IDOR and a CSRF in Frontend Saving <https://mysites.guru/blog/joomgallery-4-4-3-idor-csrf/>
  - 2026-12-07 Uninstall One Extension From Hundreds of Joomla and WordPress Sites <https://mysites.guru/blog/mass-uninstall-joomla-extensions-wordpress-plugins/>
  - 2026-12-07 HikaShop 6.8.4 Closes an Open Redirect the 6.5.2 Fix Left Behind <https://mysites.guru/blog/hikashop-6-8-4-security-release/>
  - 2026-12-07 Phoca Gallery 6.1.8 fixes image deletion across gallery categories <https://mysites.guru/blog/phoca-gallery-6-1-8-image-deletion-idor/>
  - 2026-12-07 VikAppointments 1.7.12 stops booking form uploads running PHP <https://mysites.guru/blog/vikappointments-1-7-12-security-release/>
  - 2026-12-07 Dropfiles 6.5.18 Stops Joomla Uploaders Reading Any File <https://mysites.guru/blog/dropfiles-6-5-18-security-release/>
  - 2026-12-07 All Video Share 4.5.1 Fixes Two Frontend Security Issues <https://mysites.guru/blog/all-video-share-4-5-1-security-release/>
notes …udits (2026-07-26, 08-02, 08-24) recovered a miss from this stream. `https://mysites.guru/rss.xml` returns HTTP 200 with dated items over direct transport (verified 2026-08-24). Do NOT re-pin to jina.

## onapsis — Onapsis Research Labs [standard/active, new, lookback 74 h, rss, rel B]
url https://onapsis.com/blog · feed https://onapsis.com/feed/
probe: new, 2 unseen in-window item(s)
  - 2026-12-09 Securing the Autonomous Enterprise: Safeguarding Business-Critical SAP in the AI Era <https://onapsis.com/resources/webinars/securing-the-autonomous-enterprise-safeguarding-business-critical-sap-in-the-ai-era/>
  - 2026-12-09 Navigating November’s Historic SAP Security Patch Day <https://onapsis.com/resources/webinars/securing-the-autonomous-enterprise-safeguarding-business-critical-sap-in-the-ai-era-webinar/>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## pwn-ai — PWN.AI (Nigusu Kasahun) [standard/candidate, new, lookback 74 h, bridge, rel B]
url https://pwn.ai/blog/ · recipe `sitemap https://pwn.ai/sitemap.xml --prefix https://pwn.ai/blog/`
probe: new, 9 unseen in-window item(s), 1 already cited — an earlier fire's probe listed every unseen page: each lastmod moved on an old page, a revision or a re-save, so open one only where a revision would matter (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-10 imagemagick from arbitrary file read to rce in every policy zeroday <https://pwn.ai/blog/imagemagick-from-arbitrary-file-read-to-rce-in-every-policy-zeroday> [listed before: its lastmod moved, not a new post]
  - 2026-12-10 pwnescape <https://pwn.ai/blog/pwnescape> [listed before: its lastmod moved, not a new post]
  - 2026-12-10 kvmescape <https://pwn.ai/blog/kvmescape> [listed before: its lastmod moved, not a new post]
  - 2026-12-10 the search for agi through security and novelity <https://pwn.ai/blog/the-search-for-agi-through-security-and-novelity> [listed before: its lastmod moved, not a new post]
  - 2026-12-10 firecracker escape <https://pwn.ai/blog/firecracker-escape> [listed before: its lastmod moved, not a new post]
  - 2026-12-09 click2shell <https://pwn.ai/blog/click2shell> [listed before: its lastmod moved, not a new post]
  - 2026-12-09 chrome escape <https://pwn.ai/blog/chrome-escape> [listed before: its lastmod moved, not a new post]
  - 2026-12-09 select your own origin spoofing chrome s address bar with native ui <https://pwn.ai/blog/select-your-own-origin-spoofing-chrome-s-address-bar-with-native-ui> [listed before: its lastmod moved, not a new post]
  - 2026-12-07 cve 2025 54322 zeroday unauthenticated root rce affecting 70 000 hosts <https://pwn.ai/blog/cve-2025-54322-zeroday-unauthenticated-root-rce-affecting-70-000-hosts> [listed before: its lastmod moved, not a new post]
notes …e health check reads it inside the container (extract+direct), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## rapid7-research — Rapid7 Research [standard/active, new, lookback 74 h, bridge, rel B]
url https://www.rapid7.com/blog/ · feed https://www.rapid7.com/rss.xml · recipe `url --direct https://www.rapid7.com/blog/rss/`
probe: new, 2 unseen in-window item(s)
  - 2026-12-09 NemesIIS (CVE-2026-142748): Critical Unauthenticated Remote Code Execution In Microsoft .NET Framework <https://www.rapid7.com/blog/post/etr-nemesiis-cve-2026-142748-critical-unauthenticated-remote-code-execution-in-microsoft-net-framework>
  - 2026-12-08 Patch Tuesday - December 2026 <https://www.rapid7.com/blog/post/em-patch-tuesday-december-2026>
notes … through it. | 2026-12-01: the CVE-2026-125958 disclosure (2026-11-30) reads with `extract` and is the source of an update record on 2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline.

## searchlight-cyber — Searchlight Cyber [standard/active, new, lookback 74 h, bridge, rel B]
url https://slcyber.io/research-center/ · recipe `sitemap https://www.slcyber.io/sitemap.xml --prefix https://www.slcyber.io/research/`
probe: new, 2 unseen in-window item(s), 1 already cited — 115 pages carry the lastmod 2026-12-08, a site-wide re-save rather than 115 new posts (114 listed by an earlier fire's probe and left out): take each post's date from the listing page before triaging (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-09 nemesiis writeup <https://www.slcyber.io/research/nemesiis-writeup>
  - 2026-12-08 nemesiis <https://www.slcyber.io/research/nemesiis>
notes …: the health check reads it inside the container (health_cmd), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## snyk-research — Snyk Security Research [standard/active, new, lookback 74 h, rss, rel B]
url https://snyk.io/blog/ · feed https://snyk.io/blog/feed/
probe: new, 2 unseen in-window item(s)
  - 2026-12-09 Snyk builds a 180-run security benchmark with Cursor <https://snyk.io/blog/180-run-security-benchmark-cursor/>
  - 2026-12-07 Secret Validation Can Leak the Secret It's Checking <https://snyk.io/blog/secret-validation-credential-leak/>
notes …2026-09-29: rss_url pinned to https://snyk.io/blog/feed/ (fetch_method is rss but the feed lived only in the notes, so it never reached the research slice). (2026-09-29 operator-directed setup review)

## socket-dev-blog — Socket Security (socket.dev blog) [standard/active, new, lookback 74 h, rss, rel B]
url https://socket.dev/blog · feed https://socket.dev/api/blog/feed.atom
probe: new, 3 unseen in-window item(s)
  - 2026-12-09 npm Adds Batch Approval for Staged Packages, but Large Monorepos Hit Limits <https://socket.dev/blog/npm-batch-approval?utm_medium=feed>
  - 2026-12-07 Over 3,500 GitHub Repositories Distribute Mops Stealer Through Fake Software Downloads <https://socket.dev/blog/github-mops-stealer?utm_medium=feed>
  - 2026-12-07 NuGet Adds Staged Publishing After Years of Patch Tuesday Release Delays <https://socket.dev/blog/nuget-staged-publishing?utm_medium=feed>
notes … (S4): `extract https://socket.dev/blog/litellm-attack-timeline` returns only the first paragraph (852 chars, article body is client-rendered); WebFetch read the full post. Recipe note for the record.

## sonatype — Sonatype (Software Supply Chain Research) [standard/active, new, lookback 74 h, rss, rel B]
url https://www.sonatype.com/blog · feed https://www.sonatype.com/blog/rss.xml
probe: new, 2 unseen in-window item(s)
  - 2026-12-09 PQC Readiness Starts With Software Supply Chain Visibility <https://www.sonatype.com/blog/pqc-readiness-starts-with-software-supply-chain-visibility>
  - 2026-12-08 Five Years Later: Known Log4Shell Downloads Persist <https://www.sonatype.com/blog/five-years-later-known-log4shell-downloads-persist>
notes … rss_url pinned to https://www.sonatype.com/blog/rss.xml (fetch_method is rss but the feed lived only in the notes, so it never reached the research slice). (2026-09-29 operator-directed setup review)

## tenable-research — Tenable Research [standard/active, new, lookback 74 h, rss, rel B]
url https://www.tenable.com/blog · feed https://feeds.feedburner.com/tenable/qaXL
probe: new, 3 unseen in-window item(s)
  - 2026-12-09 CVE-2026-142748 (NemesIIS): Frequently Asked Questions About Remote Code Execution in Microsoft IIS and ASP.NET Framework <https://www.tenable.com/blog/cve-2026-142748-nemesiis-faq-remote-code-execution-in-microsoft-iis-asp-net-framework>
  - 2026-12-08 Microsoft’s December 2026 Patch Tuesday addresses 1323 CVEs (CVE-2026-145693) <https://www.tenable.com/blog/microsofts-december-2026-patch-tuesday-addresses-1323-cves-cve-2026-145693> [covered? CVE-2026-145693 → 2026-12-07/exchange-server-se-owa-cross-site-scripting-cve-2026-145693]
  - 2026-12-07 Don't wait for the patch: how to find your risk before vendor coverage arrives <https://www.tenable.com/blog/dont-wait-for-the-patch-to-find-your-risk>
notes …with zero static post links, but the shell itself advertises the real feed: rss_url set to https://feeds.feedburner.com/tenable/qaXL (verified: 10 full-body dated items). fetch_method switched to rss.

## trail-of-bits — Trail of Bits [standard/active, new, lookback 74 h, rss, rel B]
url https://blog.trailofbits.com/ · feed https://blog.trailofbits.com/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-08 A patching playbook built from 500+ merged fixes <https://blog.trailofbits.com/2026/12/08/a-patching-playbook-built-from-500-merged-fixes/>
notes …he blog.trailofbits.com host. | 2026-10-17 (2026-10-17T0256Z-intel): S1: `feed https://blog.trailofbits.com/feed/ 10` reads direct with dates; rss_url pinned and fetch_method switched webfetch -> rss.

## trendmicro-research — Trend Micro Research [standard/active, new, lookback 74 h, rss, rel B]
url https://www.trendaisecurity.com/en-us/resources-insights/trendai-security-blog · feed https://www.trendaisecurity.com/en-us/resources-insights/trendai-security-blog/rss.xml
probe: new, 6 unseen in-window item(s)
  - 2026-12-09 NemesIIS, IIS2Bleed and Exchange OWA: Shield First, Patch Fast, Rotate Keys <https://www.trendaisecurity.com/en-us/resources-insights/trendai-security-blog/nemesiis-iis2bleed-exchange-owa-zero-day>
  - 2026-12-09 TrendAI Vision One™ in the 2026 MITRE ATT&CK® Evaluations <https://www.trendaisecurity.com/en-us/resources-insights/trendai-security-blog/trendai-vision-one-2026-mitre-attack-evaluations>
  - 2026-12-08 Accelerate Post-Quantum Cryptography Migration Now: Why Frontier AI Raises the Stakes <https://www.trendaisecurity.com/en-us/resources-insights/trendai-security-blog/accelerate-post-quantum-migration-now>
  - 2026-12-08 One Detection, Protected Everywhere: Why Frost & Sullivan Named TrendAI™ a Visionary Leader in NDR <https://www.trendaisecurity.com/en-us/resources-insights/trendai-security-blog/frost-sullivan-visionary-leader-ndr-2026>
  - 2026-12-07 Bug Counts Don't Matter Anymore <https://www.trendaisecurity.com/en-us/resources-insights/trendai-security-blog/bug-counts-dont-matter-anymore>
  - 2026-12-07 QuartzLine’s Update Checker Routine Hides a Multi-Stage Persistence Campaign <https://www.trendaisecurity.com/en-us/resources-insights/trendai-security-blog/quartzline-campaign>
notes …the new listing carries 2026-10 posts (PHP2Shell, eMudhra); `extract` of the listing returns titles and links, and `extract` of each post returns its date (S3 2026-10-24, confirmed by the main agent).

## truesec — Truesec [standard/active, new, lookback 74 h, rss, rel B]
url https://www.truesec.com/hub/blog · feed https://www.truesec.com/hub/blog/feed/
probe: new, 4 unseen in-window item(s)
  - 2026-12-09 IIS2Bleed (CVE-2026-145705): Vulnerability in Windows HTTP.sys Could Lead to Remote Code Execution <https://www.truesec.com/hub/blog/iis2bleed-cve-2026-145705>
  - 2026-12-09 NemesIIS (CVE-2026-142748): Remote Code Execution Vulnerability in ASP.NET <https://www.truesec.com/hub/blog/nemesiis-cve-2026-142748-remote-code-execution-vulnerability-in-asp-net>
  - 2026-12-09 Microsoft Exchange Server Vulnerability Actively Exploited (CVE-2026-145693) <https://www.truesec.com/hub/blog/microsoft-exchange-server-vulnerability-actively-exploited-cve-2026-145693> [covered? CVE-2026-145693 → 2026-12-07/exchange-server-se-owa-cross-site-scripting-cve-2026-145693]
  - 2026-12-07 TeamViewer Affected by Critical Vulnerability Chain (CVE-2026-125690) <https://www.truesec.com/hub/blog/teamviewer-affected-by-critical-vulnerability-chain>
notes …ebfetch -> rss with that rss_url; drill into /hub/blog/{slug} per post for full bodies as before. The direct bridge also reaches the HTML listing with HTTP 200, so the 502 was transient at the origin.

## trustwave-spiderlabs — LevelBlue (formerly Trustwave) SpiderLabs [standard/active, new, lookback 74 h, rss, rel B]
url https://www.levelblue.com/blogs/spiderlabs-blog · feed https://www.levelblue.com/blogs/spiderlabs-blog/rss.xml
probe: new, 2 unseen in-window item(s)
  - 2026-12-09 NemesIIS (CVE-2026-142748): Active RCE Exploitation of Microsoft IIS <https://www.levelblue.com/blogs/spiderlabs-blog/nemesiis-cve-2026-142748-active-rce-exploitation-of-microsoft-iis>
  - 2026-12-08 Same Scams, New Wrapping as Holiday Fraud Returns for 2026 <https://www.levelblue.com/blogs/spiderlabs-blog/same-scams-new-wrapping-as-holiday-fraud-returns-for-2026>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## vulncheck — VulnCheck [standard/active, new, lookback 74 h, rss, rel B]
url https://www.vulncheck.com/blog · feed https://www.vulncheck.com/feed/blog/atom.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-08 CVE-2026-142748: Microsoft .NET Framework RCE Analysis <https://www.vulncheck.com/blog/cve-2026-142748-nemesiis>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## yeswehack — YesWeHack — Vulnerability Intelligence [standard/candidate, new, lookback 74 h, rss, rel B]
url https://www.yeswehack.com/blog · feed https://www.yeswehack.com/feed
probe: new, 2 unseen in-window item(s)
  - 2026-12-09 Dojo challenge #56 CTBB Story solution <https://www.yeswehack.com/en/blog/dojo-challenge-solution-56>
  - 2026-12-08 YesWeHack renews contract for Singapore Government Bug Bounty Programme <https://www.yeswehack.com/en/blog/yeswehack-renews-contract-singapore-government>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## zdi — Zero Day Initiative [standard/active, new, lookback 74 h, rss, rel B]
url https://www.zerodayinitiative.com/blog/ · feed https://www.thezdi.com/blog?format=rss
probe: new, 1 unseen in-window item(s)
  - 2026-12-08 The December 2026 Security Update Review <https://www.thezdi.com/blog/2026/12/8/the-december-2026-security-update-review>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## wordfence — Wordfence Threat Intelligence [standard/active, new, lookback 74 h, rss, rel B]
url https://www.wordfence.com/blog/ · feed https://www.wordfence.com/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-09 Wordfence Bug Bounty Program Monthly Report – August 2026 <https://www.wordfence.com/blog/2026/12/wordfence-bug-bounty-program-monthly-report-august-2026/>
notes …article-body recipe. | 2026-10-18 (S3): the feed https://www.wordfence.com/feed/ works directly and surfaced the Rank Math PSA within hours; `extract` of the blog is served through the metered reader.

## gitlab-security — GitLab security releases [standard/active, new, lookback 74 h, rss, rel A]
url https://about.gitlab.com/releases/categories/releases/ · feed https://about.gitlab.com/security-releases.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-09 GitLab Patch Release: 19.6.3, 19.5.10, 19.4.12 <https://docs.gitlab.com/releases/patches/patch-release-gitlab-19-6-3-released/>
notes …itlab.com/security-releases.xml 5` (direct; Critical Patch Release 19.4.1 dated 2026-09-23 at probe), then `extract` the release post for the per-CVE table. (2026-09-29 operator-directed setup review)

## ivanti-psirt — Ivanti Security Advisories [standard/active, new, lookback 74 h, rss, rel A]
url https://www.ivanti.com/blog/topics/security-advisory · feed https://www.ivanti.com/blog/topics/security-advisory/rss
probe: new, 1 unseen in-window item(s)
  - 2026-12-08 December 2026 Security Update <https://www.ivanti.com/blog/december-2026-security-update>
notes …p id ivanti-advisory-hub is not a record; the real record is this one. Monthly post reads via RSS + `extract` but lists no CVEs; hub.ivanti.com and forums.ivanti.com are unreadable on every transport.

## sap-security-notes — SAP Security Notes & News (Security Patch Day) [standard/active, new, lookback 74 h, bridge, rel A]
url https://support.sap.com/en/my-support/knowledge-base/security-notes-news.html · recipe `sitemap https://support.sap.com/sitemap.xml --prefix https://support.sap.com/en/my-support/knowledge-base/security-notes-news/`
probe: new, 3 unseen in-window item(s) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-08 december 2026 <https://support.sap.com/en/my-support/knowledge-base/security-notes-news/december-2026.html>
  - 2026-12-09 bulletin 2024 <https://support.sap.com/en/my-support/knowledge-base/security-notes-news/bulletin-2024.html> [listed before: its lastmod moved, not a new post]
  - 2026-12-09 credits for security researchers <https://support.sap.com/en/my-support/knowledge-base/security-notes-news/credits-for-security-researchers.html> [listed before: its lastmod moved, not a new post]
notes … returns no note list. | 2026-12-02 (platform review, v4.40): health_cmd is a sitemap scoped to the publication path, so plan_sweep probes this feedless source and source_health reads the same listing

## siemens-productcert — Siemens ProductCERT security advisories [standard/active, new, lookback 74 h, rss, rel A]
url https://cert-portal.siemens.com/productcert/ · feed https://cert-portal.siemens.com/productcert/rss/advisories.atom
probe: new, 29 unseen in-window item(s)
  - 2026-12-08 SSA-924499 V1.0: Directory Path Traversal in SICAM FCM Configurator <https://cert-portal.siemens.com/productcert/html/ssa-924499.html>
  - 2026-12-08 SSA-911336 V1.1 (Last Update: 2026-12-08): Multiple Vulnerabilities in Nozomi Guardian/CMC Before V26.4.0 on RUGGEDCOM APE1808 Devices <https://cert-portal.siemens.com/productcert/html/ssa-911336.html>
  - 2026-12-08 SSA-909171 V1.0: Multiple Vulnerabilities in WIBU CodeMeter Runtime Affecting Siemens Industrial Products <https://cert-portal.siemens.com/productcert/html/ssa-909171.html>
  - 2026-12-08 SSA-864900 V2.2 (Last Update: 2026-12-08): Multiple Vulnerabilities in Fortigate NGFW before V7.6.6 on RUGGEDCOM APE1808 Devices <https://cert-portal.siemens.com/productcert/html/ssa-864900.html>
  - 2026-12-08 SSA-828211 V1.1 (Last Update: 2026-12-08): Denial of Service Vulnerability in SIMATIC S7-PLCSIM Advanced <https://cert-portal.siemens.com/productcert/html/ssa-828211.html>
  - 2026-12-08 SSA-784472 V1.1 (Last Update: 2026-12-08): Vulnerabilities in the additional GNU/Linux subsystem of the SIMATIC S7-1500 TM MFP V1.1.1 <https://cert-portal.siemens.com/productcert/html/ssa-784472.html>
  - 2026-12-08 SSA-781903 V1.1 (Last Update: 2026-12-08): Denial of Service Vulnerability in Desigo DXR and PXC Controllers <https://cert-portal.siemens.com/productcert/html/ssa-781903.html>
  - 2026-12-08 SSA-778413 V1.0: Memory Corruption Vulnerabilities in SCALANCE LPE9403 and LPE9423 <https://cert-portal.siemens.com/productcert/html/ssa-778413.html>
  - 2026-12-08 SSA-706153 V1.0: Multiple vulnerabilities in Building X Access app before V2.3.2 <https://cert-portal.siemens.com/productcert/html/ssa-706153.html>
  - 2026-12-08 SSA-651988 V1.1 (Last Update: 2026-12-08): Double Free vulnerability in Fortigate NGFW before V7.6.9 on RUGGEDCOM APE1808 Devices <https://cert-portal.siemens.com/productcert/html/ssa-651988.html>
  - 2026-12-08 SSA-591731 V1.1 (Last Update: 2026-12-08): Multiple Vulnerabilities in SIMATIC S7 PLCs Web Server <https://cert-portal.siemens.com/productcert/html/ssa-591731.html>
  - 2026-12-08 SSA-566435 V1.8 (Last Update: 2026-12-08): PHP2Shell Vulnerabilities in Siemens Software Products <https://cert-portal.siemens.com/productcert/html/ssa-566435.html> [covered? php2shell → 2026-05-15/cve-2026-46300-linux-kernel-local-privilege-escalation-via-x; php2shell → 2026-10-22/pan-os-panorama-php2shell-mgmt-interface-no-fixed-release]
  - … 17 more: `python3 tools/plan_sweep.py <run-id> --items siemens-productcert`
notes …26-11-29 intel run (S1): `extract` drops the first (product) column of the affected-products table; read the raw HTML with `url --direct` to get product names, the revision history survives `extract`.

## watchguard-psirt — WatchGuard PSIRT [standard/active, new, lookback 74 h, bridge, rel A]
url https://psirt.watchguard.com/ · recipe `enisa-euvd vendor WatchGuard --days 7 --feed`, probed as `enisa-euvd vendor WatchGuard --days 7 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 2 unseen in-window item(s)
  - 2026-12-08 WatchGuard: WatchGuard Fireware OS · 43 CVE(s) CVE-2026-103595, CVE-2026-103596, CVE-2026-103597, CVE-2026-103599 and 39 more · max 9.5 <https://psirt.watchguard.com/CVE-2026-142606>
  - 2026-12-08 WatchGuard: WatchGuard System Manager · 3 CVE(s) CVE-2026-129093, CVE-2026-129112, CVE-2026-142511 · max 9.9 <https://psirt.watchguard.com/CVE-2026-129112>
notes …days, one item per advisory they cite (health_cmd). EUVD carries a CNA's records within hours of the advisory and at any score, where the S1 EUVD window stops at 9.0. Read the advisory the item links.

## citrix-netscaler-security-bulletins — Citrix / Cloud Software Group, NetScaler security bulletins and Security Updates blog [standard/active, new, lookback 74 h, rss, rel A]
url https://community.citrix.com/techzone-blogs/110_security-updates/ · feed https://community.citrix.com/rss/3-citrix-tech-zone-blogs.xml/
probe: new, 1 unseen in-window item(s)
  - 2026-12-07 Plan ahead: NetScaler security bulletin arrives December 10 <https://community.citrix.com/techzone-blogs/110_security-updates/plan-ahead-netscaler-security-bulletin-arrives-december-10-r1668/>
notes …ll post text. | 2026-11-13 run: `url --direct https://support.citrix.com/external/article/CTX<id>` returns the server-rendered bulletin; the per-CVE table is only in the jina text of the kbsearch URL.

## bishopfox-blog — Bishop Fox [standard/active, new, lookback 74 h, rss, rel B]
url https://bishopfox.com/blog · feed https://bishopfox.com/feeds/blog.rss
probe: new, 2 unseen in-window item(s)
  - 2026-12-08 Arista Next Generation Firewall | 17.5.0 <https://bishopfox.com/blog/arista-next-generation-firewall-17-5-0>
  - 2026-12-08 Another Look at Arista Next Generation Firewall <https://bishopfox.com/blog/another-look-at-arista-next-generation-firewall>
notes … `extract <link>`; /feed/rss returns 404. Promote to active after 3 contributing runs. | 2026-10-20 (2026-10-20T0256Z-intel): promoted candidate -> active, sources.promotion_due (3 contributing runs).

## atlassian-security-advisories — Atlassian Security Advisories & Bulletins (Data Center / Server products) [standard/active, new, lookback 74 h, bridge, rel A]
url https://confluence.atlassian.com/security/security-advisories-bulletins-1236937381.html · feed https://jira.atlassian.com/sr/jira.issueviews:searchrequest-rss/temp/SearchRequest.xml?jqlQuery=labels%3Dsecurity+order+by+created+desc&tempMax=50
probe: new, 50 unseen in-window item(s) · the feed reaches back only to 2026-12-09T10:02Z: read the listing for what the source published between the lookback start and then
  - 2026-12-09 [JSDSERVER-16997] DoS (Denial of Service) brace-expansion Dependency in Jira Service Management Data Center <https://jira.atlassian.com/browse/JSDSERVER-16997>
  - 2026-12-09 [JSDSERVER-16998] DoS (Denial of Service) brace-expansion Dependency in Jira Service Management Data Center <https://jira.atlassian.com/browse/JSDSERVER-16998>
  - 2026-12-09 [JSDSERVER-17000] IDOR (Insecure Direct Object Reference) in Jira Service Management Data Center <https://jira.atlassian.com/browse/JSDSERVER-17000>
  - 2026-12-09 [CWD-6735] BASM (Broken Authentication & Session Management) org.springframework.security:spring-security-web Dependency in Crowd Data Center <https://jira.atlassian.com/browse/CWD-6735>
  - 2026-12-09 [CRUC-8806] SQLi (SQL Injection) org.postgresql:postgresql Dependency in Crucible Data Center and Server <https://jira.atlassian.com/browse/CRUC-8806>
  - 2026-12-09 [CRUC-8805] PrivEsc (Privilege Escalation) org.postgresql:postgresql Dependency in Crucible Server <https://jira.atlassian.com/browse/CRUC-8805>
  - 2026-12-09 [JSWSERVER-27182] DoS (Denial of Service) com.fasterxml.jackson.core:jackson-databind, tools.jackson.core:jackson-databind Dependency in Jira Software Data Center <https://jira.atlassian.com/browse/JSWSERVER-27182>
  - 2026-12-09 [JSWSERVER-27181] DoS (Denial of Service) org.xerial.snappy:snappy-java Dependency in Jira Software Data Center <https://jira.atlassian.com/browse/JSWSERVER-27181>
  - 2026-12-09 [JSWSERVER-27179] DoS (Denial of Service) com.fasterxml.jackson.core:jackson-core, tools.jackson.core:jackson-core Dependency in Jira Software Data Center <https://jira.atlassian.com/browse/JSWSERVER-27179>
  - 2026-12-09 [JSWSERVER-27178] Business Logic Vulnerability uuid Dependency in Jira Software Data Center <https://jira.atlassian.com/browse/JSWSERVER-27178>
  - 2026-12-09 [CRUC-8804] SQLi (SQL Injection) org.postgresql:postgresql Dependency in Crucible Data Center and Server <https://jira.atlassian.com/browse/CRUC-8804>
  - 2026-12-09 [CRUC-8802] SQLi (SQL Injection) org.postgresql:postgresql Dependency in Crucible Data Center and Server <https://jira.atlassian.com/browse/CRUC-8802>
  - … 38 more: `python3 tools/plan_sweep.py <run-id> --items atlassian-security-advisories`
notes …2026-12-02 (intel run): promoted candidate to active, sources.promotion_due (cited by published entries from at least 3 distinct runs) | 2026-12-03 (platform review): the probe reads Atlassian's public Jira as RSS, the security-labelled issues newest first (one ticket per product and flaw, with its CVE and fixed versions, the tickets the monthly bulletin collects). Cite the bulletin or the ticket.

## patchstack — Patchstack (WordPress vulnerability research and exploitation telemetry) [standard/active, new, lookback 74 h, rss, rel B]
url https://patchstack.com/articles/ · feed https://patchstack.com/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-09 Node.js December 2026 Security Release: 17 Vulnerabilities Fixed <https://patchstack.com/articles/nodejs-december-2026-security-release/>
notes …leanly. | 2026-11-29 intel run: the article of 2026-11-27 on WP Rocket CVE-2026-125812 (exploitation observed by Patchstack telemetry) was the primary of a published entry; `extract` reads it cleanly.

## cccs-alerts — Canadian Centre for Cyber Security, alerts and advisories feed [standard/active, new, lookback 74 h, rss, rel A]
url https://www.cyber.gc.ca/en/alerts-advisories · feed https://www.cyber.gc.ca/api/cccs/atom/v1/get?feed=alerts_advisories&lang=en
probe: new, 22 unseen in-window item(s)
  - 2026-12-09 Grafana security advisory (AV26-1252) <https://cyber.gc.ca/en/alerts-advisories/grafana-security-advisory-av26-1252>
  - 2026-12-09 Fortra security advisory (AV26-1251) <https://cyber.gc.ca/en/alerts-advisories/fortra-security-advisory-av26-1251>
  - 2026-12-09 Cisco security advisory (AV26-1250) <https://cyber.gc.ca/en/alerts-advisories/cisco-security-advisory-av26-1250>
  - 2026-12-09 F5 security advisory (AV26-1249) <https://cyber.gc.ca/en/alerts-advisories/f5-security-advisory-av26-1249>
  - 2026-12-09 Adobe security advisory (AV26-1248) <https://cyber.gc.ca/en/alerts-advisories/adobe-security-advisory-av26-1248>
  - 2026-12-09 Erlang security advisory (AV26-1247) <https://cyber.gc.ca/en/alerts-advisories/erlang-security-advisory-av26-1247>
  - 2026-12-09 Google security advisory (AV26-1246) <https://cyber.gc.ca/en/alerts-advisories/google-security-advisory-av26-1246>
  - 2026-12-09 MongoDB security advisory (AV26-1245) <https://cyber.gc.ca/en/alerts-advisories/mongodb-security-advisory-av26-1245>
  - 2026-12-09 WatchGuard security advisory (AV26-1244) <https://cyber.gc.ca/en/alerts-advisories/watchguard-security-advisory-av26-1244>
  - 2026-12-09 Microsoft security advisory – December 2026 monthly rollup (AV26-1243) – Update 1 <https://cyber.gc.ca/en/alerts-advisories/microsoft-security-advisory-december-2026-monthly-rollup-av26-1243>
  - 2026-12-09 AL26-030 - Critical vulnerability impacting Microsoft .NET Framework and ASP.NET - CVE-2026-142748 <https://cyber.gc.ca/en/alerts-advisories/al26-030-critical-vulnerability-impacting-microsoft-net-framework-aspnet-cve-2026-142748>
  - 2026-12-08 Ivanti security advisory (AV26-1242) <https://cyber.gc.ca/en/alerts-advisories/ivanti-security-advisory-av26-1242>
  - … 10 more: `python3 tools/plan_sweep.py <run-id> --items cccs-alerts`
notes …raw HTML with the text inside. | 2026-10-09 (2026-10-09T0255Z-intel): promoted candidate to active: cited by published entries from the promotion-due count in the state digest (sources.promotion_due).

## hpe-networking-psirt — HPE Networking (Aruba) Product Security Advisories (CSAF text) [standard/active, new, lookback 74 h, bridge, rel A]
url https://csaf.arubanetworking.hpe.com/2026/hpe_networking_-_hpesbnw05158.txt · recipe `enisa-euvd vendor HPE --days 7 --feed`, probed as `enisa-euvd vendor HPE --days 7 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 1 unseen in-window item(s)
  - 2026-12-08 Hewlett Packard Enterprise (HPE): Hewlett Packard Enterprise (HPE) Atmos Security Client and Agent · 1 CVE(s) CVE-2026-95801 · max 6.5 <https://support.hpe.com/hpesc/public/docDisplay?docId=hpesbnw05195en_us&docLocale=en_US>
notes …days, one item per advisory they cite (health_cmd). EUVD carries a CNA's records within hours of the advisory and at any score, where the S1 EUVD window stops at 9.0. Read the advisory the item links.

## drupal-security — Drupal Security Team [standard/active, new, lookback 74 h, rss, rel A]
url https://www.drupal.org/security · feed https://www.drupal.org/security/all/rss.xml
probe: new, 32 unseen in-window item(s)
  - 2026-12-09 Webform - Moderately critical - Access bypass - SA-CONTRIB-2026-0415 <https://www.drupal.org/sa-contrib-2026-0415>
  - 2026-12-09 Webform - Less critical - Access bypass - SA-CONTRIB-2026-0414 <https://www.drupal.org/sa-contrib-2026-0414>
  - 2026-12-09 Webform - Moderately critical - Access bypass - SA-CONTRIB-2026-0413 <https://www.drupal.org/sa-contrib-2026-0413>
  - 2026-12-09 Webform - Moderately critical - Server-side request forgery - SA-CONTRIB-2026-0412 <https://www.drupal.org/sa-contrib-2026-0412>
  - 2026-12-09 Webform - Moderately critical - Cross-site scripting - SA-CONTRIB-2026-0411 <https://www.drupal.org/sa-contrib-2026-0411>
  - 2026-12-09 Webform - Moderately critical - Cross-site scripting - SA-CONTRIB-2026-0410 <https://www.drupal.org/sa-contrib-2026-0410>
  - 2026-12-09 Webform - Moderately critical - Cross-site scripting - SA-CONTRIB-2026-0409 <https://www.drupal.org/sa-contrib-2026-0409>
  - 2026-12-09 Webform - Moderately critical - Cross-site scripting - SA-CONTRIB-2026-0408 <https://www.drupal.org/sa-contrib-2026-0408>
  - 2026-12-09 Webform - Moderately critical - Cross-site scripting - SA-CONTRIB-2026-0407 <https://www.drupal.org/sa-contrib-2026-0407>
  - 2026-12-09 Webform - Moderately critical - Cross-site scripting - SA-CONTRIB-2026-0406 <https://www.drupal.org/sa-contrib-2026-0406>
  - 2026-12-09 Webform - Moderately critical - Cross site scripting - SA-CONTRIB-2026-0405 <https://www.drupal.org/sa-contrib-2026-0405>
  - 2026-12-09 Webform - Moderately critical - Cross-site scripting - SA-CONTRIB-2026-0404 <https://www.drupal.org/sa-contrib-2026-0404>
  - … 20 more: `python3 tools/plan_sweep.py <run-id> --items drupal-security`
notes …e to every in-container transport; the RSS feed https://www.drupal.org/security/all/rss.xml carries the risk line (score, exploit rating, affected versions, CVE) for each SA and is the working recipe.

## arista-security-advisories — Arista Networks Security Advisories (incl. VeloCloud Orchestrator) [standard/active, new, lookback 74 h, bridge, rel A]
url https://www.arista.com/en/support/advisories-notices/security-advisory · feed https://www.arista.com/en/support/advisories-notices/security-advisory-rss
probe: new, 8 unseen in-window item(s)
  - 2026-12-08 Security Advisory 0239 <https://www.arista.com/en/support/advisories-notices/security-advisory/25286-security-advisory-0239>
  - 2026-12-08 Security Advisory 0238 <https://www.arista.com/en/support/advisories-notices/security-advisory/25285-security-advisory-0238>
  - 2026-12-08 Security Advisory 0237 <https://www.arista.com/en/support/advisories-notices/security-advisory/25284-security-advisory-0237>
  - 2026-12-08 Security Advisory 0236 <https://www.arista.com/en/support/advisories-notices/security-advisory/25283-security-advisory-0236>
  - 2026-12-08 Security Advisory 0235 <https://www.arista.com/en/support/advisories-notices/security-advisory/25282-security-advisory-0235>
  - 2026-12-08 Security Advisory 0234 <https://www.arista.com/en/support/advisories-notices/security-advisory/25281-security-advisory-0234>
  - 2026-12-08 Security Advisory 0233 <https://www.arista.com/en/support/advisories-notices/security-advisory/25280-security-advisory-0233>
  - 2026-12-08 Security Advisory 0232 <https://www.arista.com/en/support/advisories-notices/security-advisory/25279-security-advisory-0232>
notes …/data/SecurityAdvisories/CSAF/arista_networks_security_advisory_<n>_CSAF.json. | 2026-12-03 (platform review): the advisories RSS lists every Security Advisory dated, newest first. The probe reads it.

## nodejs-security-releases — Node.js project security releases (nodejs.org vulnerability blog) [standard/candidate, new, lookback 74 h, rss, rel A]
url https://nodejs.org/en/blog/vulnerability/ · feed https://nodejs.org/en/feed/vulnerability.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-09 Wednesday, December 9, 2026 Security Releases <https://nodejs.org/en/blog/vulnerability/december-2026-security-releases>
notes …etch_source.py feed` (dated items back to 2026-03-24) and the 2026-10-21 release carried CVE-2026-111497 (Node2Shell), which no source in the pipeline surfaced until NCSC-NL relayed it two days later.

## ruby-lang-news — Ruby (ruby-lang.org news and security announcements) [standard/active, new, lookback 74 h, rss, rel A]
url https://www.ruby-lang.org/en/news/ · feed https://www.ruby-lang.org/en/feeds/news.rss
probe: new, 1 unseen in-window item(s)
  - 2026-12-08 Ruby 4.1.0-preview2 Released <https://www.ruby-lang.org/en/news/2026/12/08/ruby-4-1-0-preview2-released/>
notes …26-10-23 advisory on the Onigmo regexp fixes behind four GitLab critical CVEs). PHP2Shell, Node2Shell and the Ruby regexp fixes in one week make runtime advisories a recurring gap beside php-net-news.

## dotnet-blog — .NET Blog (Microsoft) [standard/candidate, new, lookback 74 h, rss, rel A]
url https://devblogs.microsoft.com/dotnet/ · feed https://devblogs.microsoft.com/dotnet/feed/
probe: new, 3 unseen in-window item(s)
  - 2026-12-09 Serve open models with vLLM, .NET, and Aspire <https://devblogs.microsoft.com/dotnet/vllm-dotnet-aspire/>
  - 2026-12-08 .NET and .NET Framework December 2026 servicing updates <https://devblogs.microsoft.com/dotnet/dotnet-and-dotnet-framework-december-2026-servicing-updates/>
  - 2026-12-07 Add semantic search to Jellyfin with the .NET AI stack <https://devblogs.microsoft.com/dotnet/jellyfin-semantic-search-dotnet-ai-stack/>
notes …date: promote to active after 3 contributing runs. | 2026-10-26: content_scope general-news, because the blog carries mostly non-security .NET posts and only the servicing posts are security relevant.

## veeam-kb-security — Veeam Knowledge Base (security bulletins) [standard/active, new, lookback 74 h, rss, rel A]
url https://www.veeam.com/knowledge-base.html?type=security · feed https://www.veeam.com/services/open/kb/rss-feed
probe: new, 3 unseen in-window item(s)
  - 2026-12-09 How to Add Exclusions to Veeam Threat Hunter Scan <https://www.veeam.com/kb4688>
  - 2026-12-08 Instant Recovery to Microsoft Azure of UEFI Workloads Fails with: Unable to start conversion: no conversion request received <https://www.veeam.com/kb4983>
  - 2026-12-08 Release Information for Everpure Fusion Plug-In for Veeam Backup & Replication <https://www.veeam.com/kb4129>
notes …f works (`feed https://www.veeam.com/services/open/kb/rss-feed 10` returns dated items) and carries the 'Vulnerabilities Resolved in ...' bulletins among them, so content_scope is set to general-news.

## safedep — SafeDep (open-source supply-chain research) [standard/active, new, lookback 74 h, rss, rel B]
url https://safedep.io/blog · feed https://safedep.io/rss.xml
probe: new, 3 unseen in-window item(s)
  - 2026-12-09 Fivetran's Release-Signing Key Exposed in CI Attack <https://safedep.io/blog/fivetran-ci-secret-theft>
  - 2026-12-09 Fake GitHub Game Cheats Use ClickFix to Drop an Infostealer <https://safedep.io/blog/github-clickfix-cheat-campaign>
  - 2026-12-07 Two HashiCorp Bots Pushed Secret-Stealing Code to 12 Repositories <https://safedep.io/blog/hashicorp-ci-bot-secret-theft>
notes … `extract` reads each post. Candidate: promote to active after 3 contributing runs. | 2026-10-30 (2026-10-30T0255Z-intel): promoted to active, cited by published entries from at least 3 distinct runs.

## ncsc-nl-php2shell-tracker — NCSC-NL php2shell operational tracker (GitHub) [standard/active, new, lookback 74 h, bridge, rel A]
url https://github.com/NCSC-NL/php2shell · feed https://github.com/NCSC-NL/php2shell/commits/main.atom
probe: new, 1 unseen in-window item(s)
  - 2026-12-07 Merge pull request #86 from NCSC-NL/updated-software-list-20261201 <https://github.com/NCSC-NL/php2shell/commit/e010b6fbb10de9e8cb8f2c944eb93feb2ec2e40c>
notes …, Delta Controls); worth rotating into S1 while PHP2Shell vendor notices keep landing. | 2026-12-03 (platform review): the repository's commit Atom feed dates every tracker update. The probe reads it.

## aws-security-bulletins — AWS Security Bulletins [standard/active, new, lookback 74 h, rss, rel A]
url https://aws.amazon.com/security/security-bulletins/ · feed https://aws.amazon.com/security/security-bulletins/feed/
probe: new, 2 unseen in-window item(s)
  - 2026-12-09 CVE-2026-146624 - Local Privilege Escalation in RES ssh_keygen PAM Module <https://aws.amazon.com/security/security-bulletins/rss/2026-211-aws/>
  - 2026-12-08 CVE-2026-146623 - Unverified ownership of the CDK bootstrap asset S3 bucket in the Aspire.Hosting.AWS .NET package <https://aws.amazon.com/security/security-bulletins/rss/2026-210-aws/>
notes …open items. Candidate: promote to active after 3 contributing runs. | 2026-11-24 intel fire (v4.25): promoted candidate to active: cited by 3 or more distinct runs (state digest sources.promotion_due)

## oss-security — oss-security mailing list (openwall.com) [standard/active, new, lookback 74 h, bridge, rel B]
url https://www.openwall.com/lists/oss-security/ · feed https://seclists.org/rss/oss-sec.rss
probe: new, 15 unseen in-window item(s) · the feed reaches back only to 2026-12-09T19:44Z: read the listing for what the source published between the lookback start and then
  - 2026-12-10 Re: @shelf/aws-lambda-libreoffice (npm) <= 8.0.5: OS command injection <https://seclists.org/oss-sec/2026/q4/1077>
  - 2026-12-09 CVE-2026-149052: Apache Airflow Google provider: BigQueryToMySqlOperator renders dataset_id and table_id twice, evaluating Jinja <https://seclists.org/oss-sec/2026/q4/1076>
  - 2026-12-09 CVE-2026-149051: Apache Airflow Amazon provider: AwsToAwsBaseOperator renders dest_aws_conn_id twice, evaluating Dag run conf as Jinja <https://seclists.org/oss-sec/2026/q4/1075>
  - 2026-12-09 CVE-2026-141125: Apache Airflow Huggingface provider: Hugging Face StreamDatasetOperator: push_to_hub publishes worker files named in an outside dataset <https://seclists.org/oss-sec/2026/q4/1074>
  - 2026-12-09 Apache HTTP Server 2.4.72: 14 security fixes (1 critical, 4 important, 4 moderate, 5 low) <https://seclists.org/oss-sec/2026/q4/1073>
  - 2026-12-09 CVE-2026-141403: Apache Airflow FAB provider: FAB auth manager: get_authorized_assets returns all assets to users without Assets read <https://seclists.org/oss-sec/2026/q4/1072>
  - 2026-12-09 CVE-2026-141357: Apache Airflow FAB provider: FAB auth manager: the /pluginsv2 app uses signed-cookie sessions that password reset cannot revoke <https://seclists.org/oss-sec/2026/q4/1071>
  - 2026-12-09 Xen Security Advisory 548 v1 (CVE-2026-142565) - x86: shared info page reference underflow on soft reset <https://seclists.org/oss-sec/2026/q4/1070>
  - 2026-12-09 CVE-2026-146866: Apache Airflow FAB provider: FAB auth manager: logout leaves the server-side session alive, so a copied cookie keeps minting JWTs <https://seclists.org/oss-sec/2026/q4/1069>
  - 2026-12-09 CVE-2026-120352: Apache Airflow FAB provider: FAB auth manager issues API tokens without a valid password for accounts that have no local password <https://seclists.org/oss-sec/2026/q4/1068>
  - 2026-12-09 CVE-2026-140280: Apache Airflow FAB provider: FAB auth manager: password change does not revoke outstanding API JWTs <https://seclists.org/oss-sec/2026/q4/1067>
  - 2026-12-09 Xen Security Advisory 547 v1 - Linux: guest can trigger DoS via xen-netback <https://seclists.org/oss-sec/2026/q4/1066>
  - … 3 more: `python3 tools/plan_sweep.py <run-id> --items oss-security`
notes …s about a day or less, so the probe marks it partial when it falls short: read the openwall day index for the rest. Cite the openwall or seclists message URL. | 2026-12-03 (platform review): the month index https://www.openwall.com/lists/oss-security/<YYYY>/<MM>/ reads cleanly with extract and lists every post of the month (from the demoted duplicate openwall-oss-security, 2026-12-02T2049Z-intel).

## picus-security-blog — Picus Security Blog [standard/candidate, new, lookback 74 h, bridge, rel B]
url https://www.picussecurity.com/resource/blog · recipe `sitemap https://www.picussecurity.com/sitemap.xml --prefix https://www.picussecurity.com/resource/blog/`
probe: new, 4 unseen in-window item(s) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-09 cve 2026 142748 nemesiis asp net unauthenticated rce explained <https://www.picussecurity.com/resource/blog/cve-2026-142748-nemesiis-asp-net-unauthenticated-rce-explained>
  - 2026-12-09 whats new in mitre attack v20 <https://www.picussecurity.com/resource/blog/whats-new-in-mitre-attack-v20>
  - 2026-12-08 what are llm data and model poisoning attacks owasp llm05 techniques examples and defenses <https://www.picussecurity.com/resource/blog/what-are-llm-data-and-model-poisoning-attacks-owasp-llm05-techniques-examples-and-defenses>
  - 2026-12-07 what is prompt injection owasp llm01 techniques examples and defenses <https://www.picussecurity.com/resource/blog/what-is-prompt-injection-owasp-llm01-techniques-examples-and-defenses> [listed before: its lastmod moved, not a new post]
notes …urce` lists the posts. | 2026-12-02 (platform review, v4.40): health_cmd is a sitemap scoped to the publication path, so plan_sweep probes this feedless source and source_health reads the same listing

## android-security-bulletin — Android Open Source Project, Android Security Bulletin [standard/active, new, lookback 74 h, bridge, rel A]
url https://source.android.com/docs/security/bulletin/asb-overview · recipe `enisa-euvd vendor Google --product Android --days 7 --feed`, probed as `enisa-euvd vendor Google --product Android --days 7 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 3 unseen in-window item(s)
  - 2026-12-07 Google: Google Android · 3 CVE(s) CVE-2026-95406, CVE-2026-95407, CVE-2026-95465 · max 7.8 <https://source.android.com/docs/security/bulletin/pixel/2026/2026-12-01>
  - 2026-12-07 Google: Google Android · 8 CVE(s) CVE-2026-28654, CVE-2026-49916, CVE-2026-58903, CVE-2026-58905 and 4 more · max 9.8 <https://source.android.com/docs/security/bulletin/aaos/2026/2026-12-01>
  - 2026-12-07 Google: Google Android · 17 CVE(s) CVE-2026-104156, CVE-2026-55260, CVE-2026-55268, CVE-2026-55281 and 13 more · max 8.8 <https://source.android.com/docs/security/bulletin/2026/2026-12-01>
notes …days, one item per advisory they cite (health_cmd). EUVD carries a CNA's records within hours of the advisory and at any score, where the S1 EUVD window stops at 9.0. Read the advisory the item links.

## censys-advisories — Censys (rapid-response advisories) [standard/active, new, lookback 74 h, bridge, rel B]
url https://censys.com/advisory/n-able-n-central/ · recipe `sitemap https://censys.com/advisory-sitemap.xml --prefix https://censys.com/advisory/`
probe: new, 3 unseen in-window item(s) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-09 cve 2026 142748 <https://censys.com/advisory/cve-2026-142748/>
  - 2026-12-08 cve 2026 126260 <https://censys.com/advisory/cve-2026-126260/> [covered? CVE-2026-126260 (older entry) → 2026-10-23/fortinet-hardening-release-fortios-fortimanager-fortimail]
  - 2026-12-07 cve 2026 145693 <https://censys.com/advisory/cve-2026-145693/> [covered? CVE-2026-145693 → 2026-12-07/exchange-server-se-owa-cross-site-scripting-cve-2026-145693]
notes …itemap. | 2026-12-06 health_cmd: the advisory sitemap (184 pages, dated by lastmod) makes the record probeable; the record URL stays one advisory page. Prompted by the 2026-12-06T0355Z-intel retro R5.

## apache-httpd-security — Apache HTTP Server Project security vulnerabilities page (2.4) [standard/candidate, new, lookback 74 h, bridge, rel A]
url https://httpd.apache.org/security/vulnerabilities_24.html · feed https://github.com/apache/httpd-site/commits/main/content/security/json.atom
probe: new, 2 unseen in-window item(s)
  - 2026-12-09 repeated <https://github.com/apache/httpd-site/commit/8880df765d0451cd58b06659eebe74af59e37ee2>
  - 2026-12-09 publishing release httpd-2.4.72 <https://github.com/apache/httpd-site/commit/261647ea162c9a4c08cf779b368b112ff0b5b97f>
notes …curity JSON directory, which changes when a release publishes its CVEs (for example 'publishing release httpd-2.4.71'). Finder credits also show as commits. Read the vulnerabilities page for the CVEs.

## plone-security-announcements — Plone community security announcements [standard/candidate, new, lookback 74 h, bridge, rel A]
url https://community.plone.org/t/plone-security-hotfix-20261110/23313 · recipe `enisa-euvd vendor plone --days 7 --feed`, probed as `enisa-euvd vendor plone --days 7 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 1 unseen in-window item(s)
  - 2026-12-08 Plone Foundation: Plone Foundation Products.CMFPlone · 1 CVE(s) CVE-2026-147445 · max 5.3 <https://github.com/plone/Products.CMFPlone/blob/6.2.3/src/Products/CMFPlone/browser/admin.py#L115-L139>
notes …days, one item per advisory they cite (health_cmd). EUVD carries a CNA's records within hours of the advisory and at any score, where the S1 EUVD window stops at 9.0. Read the advisory the item links.

## redhat-product-security-cve — Red Hat Product Security (CVE pages and RHSA errata) [standard/active, new, lookback 74 h, bridge, rel A]
url https://access.redhat.com/security/cve/cve-2026-123710 · recipe `redhat-cve --days 3 --feed`, probed as `redhat-cve --days 4 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 2 unseen in-window item(s) · the feed reaches back only to 2026-12-07T12:35Z: read the listing for what the source published between the lookback start and then
  - 2026-12-07 komodo-periphery: Komodo Periphery Unauthenticated HTTP RPC (CVE-2026-133539, Red Hat critical, CVSS 9.8) <https://access.redhat.com/security/cve/cve-2026-133539>
  - 2026-12-07 komodo: Komodo Default/Placeholder KOMODO_JWT_SECRET Token Forgery (CVE-2026-133538, Red Hat critical, CVSS 9.8) <https://access.redhat.com/security/cve/cve-2026-133538>
notes …otion_due). | 2026-12-07 (platform review, v4.103): probed through `fetch_source.py redhat-cve --days 3 --feed` (span widened to the lookback), the CVEs Red Hat rates critical from its security data API, one line each with a link to the Red Hat CVE page. S1 read that API by hand on three of the four fires of 2026-12-04 to 12-07. `redhat-cve --days N --severity critical,important` prints the lines.

## github-blog-git — GitHub Blog (Git security announcements) [standard/active, new, lookback 74 h, bridge, rel A]
url https://github.blog/open-source/git/ · recipe `feed https://github.blog/open-source/git/feed/`
probe: new, 5 unseen in-window item(s)
  - 2026-12-10 GitHub availability report: November 2026 <https://blog.github.com/news-insights/company-news/github-availability-report-november-2026/>
  - 2026-12-09 Creative coding from algoraves to quantum computing <https://blog.github.com/ai-and-ml/generative-ai/podcast-from-algoraves-to-quantum-computing/>
  - 2026-12-09 12 years of the GitHub Security Bug Bounty program <https://blog.github.com/security/2026-12-10-12-years-of-the-github-security-bug-bounty-program/>
  - 2026-12-08 Secure your repository in two minutes with gh secure <https://blog.github.com/security/secure-your-repository-in-two-minutes-gh-secure/>
  - 2026-12-07 Copilot Fusion: #1 among coding agents, at one-third the cost <https://blog.github.com/ai-and-ml/copilot-fusion-1-among-coding-agents-at-one-third-the-cost/>
notes … distinct runs (state digest promotion_due). | 2026-12-06 health_cmd: the category's WordPress feed reads cleanly and is dated. Prompted by the platform review of 2026-12-06 (unprobed active records).

## cis-msisac-advisories — Center for Internet Security (MS-ISAC) Cybersecurity Advisories [standard/candidate, new, lookback 74 h, rss, rel B]
url https://www.cisecurity.org/advisory · feed https://www.cisecurity.org/feed/advisories
probe: new, 7 unseen in-window item(s)
  - 2026-12-09 Multiple Vulnerabilities in Adobe Products Could Allow for Arbitrary Code Execution <https://www.cisecurity.org/advisory/multiple-vulnerabilities-in-adobe-products-could-allow-for-arbitrary-code-execution_2026-151>
  - 2026-12-09 Multiple Vulnerabilities in HP Advance Products Could Allow for Remote Code Execution <https://www.cisecurity.org/advisory/multiple-vulnerabilities-in-hp-advance-products-could-allow-for-remote-code-execution_2026-150>
  - 2026-12-08 Multiple Vulnerabilities in WatchGuard Products Could Allow for Arbitrary Code Execution <https://www.cisecurity.org/advisory/multiple-vulnerabilities-in-watchguard-products-could-allow-for-arbitrary-code-execution_2026-149>
  - 2026-12-08 Multiple Vulnerabilities in Ivanti Products Could Allow for Remote Code Execution <https://www.cisecurity.org/advisory/multiple-vulnerabilities-in-ivanti-products-could-allow-for-remote-code-execution_2026-148>
  - 2026-12-08 Critical Patches Issued for Microsoft Products, December 8, 2026 <https://www.cisecurity.org/advisory/critical-patches-issued-for-microsoft-products-december-8-2026_2026-147>
  - 2026-12-08 Multiple Vulnerabilities in Mozilla Products Could Allow for Arbitrary Code Execution <https://www.cisecurity.org/advisory/multiple-vulnerabilities-in-mozilla-products-could-allow-for-arbitrary-code-execution_2026-146>
  - 2026-12-07 A Vulnerability in Microsoft Exchange Server Could Allow for Arbitrary Code Execution <https://www.cisecurity.org/advisory/a-vulnerability-in-microsoft-exchange-server-could-allow-for-arbitrary-code-execution_2026-145> [covered? microsoft exchange server → 2026-12-07/exchange-server-se-owa-cross-site-scripting-cve-2026-145693]
notes …l) and gives a dated cross-vendor release calendar that doubles as a scheduled-release check for S1. An aggregator of vendor advisories, so reliability B and each item traces to the vendor's own page.

## nginx-security-advisories — nginx.org security advisories (F5 / nginx project) [standard/active, new, lookback 74 h, bridge, rel A]
url https://nginx.org/en/security_advisories.html · feed https://nginx.org/index.rss
probe: new, 1 unseen in-window item(s)
  - 2026-12-09 nginx-1.30.9 stable and nginx-1.31.11 mainline versions have been released, with vulnerability fixes for use-after-free when discarding request body (CVE-2026-137663), segmentation fault in TLS 1.3 ke <https://nginx.org/#2026-12-09>
notes …t least 3 distinct runs). | 2026-12-03 (platform review): nginx.org/index.rss announces each release, and security releases name their CVEs. The probe reads it, the advisories page stays the citation.

## broadcom-vmware-security-advisories — Broadcom security advisories (VMware VMSA, Tanzu, Symantec, CA enterprise software) [standard/active, new, lookback 74 h, api, rel A]
url https://support.broadcom.com/web/ecx/security-advisory?segment=VC · recipe `broadcom 20 --feed`, probed as `broadcom 20 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 6 unseen in-window item(s), 1 whose every CVE an entry covers, 1 triaged and dropped by an earlier fire (`--items broadcom-vmware-security-advisories` lists them)
  - 2026-12-09 Enterprise Security Group Security Advisory for NemesIIS and IIS2Bleed (Critical, 0 CVEs) <https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39932>
  - 2026-12-09 Carbon Black App Control Server Security Advisory for NemesIIS and IIS2Bleed (Critical, 0 CVEs) <https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39930>
  - 2026-12-08 Symantec Endpoint Protection Security Update for PHPAfterShell (Critical, 0 CVEs) <https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39925>
  - 2026-12-08 Symantec Endpoint Protection Security Update for Java4Shell (Critical, 0 CVEs) <https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39924>
  - 2026-12-08 Enterprise Security Group Advisory for PHPAfterShell (Critical, 0 CVEs, revised 2026-12-08, first published 2026-11-20) <https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39673>
  - 2026-12-08 Enterprise Security Group Advisory for CVE-2026-114938 "Java4Shell" (High, 0 CVEs, revised 2026-12-08, first published 2026-11-18) <https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39635> [covered? CVE-2026-114938 → 2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce]
notes … `extract`. Symantec's and some IMS ones redirect to a Broadcom sign-in (2026-12-03: 39897, 39845, 39632): the listing line is the lead, the CVE's EUVD record or the product's KB article the citation.

## danfoss-security-advisories — Danfoss security advisories (vendor PSIRT, coordinated vulnerability disclosure) [standard/candidate, new, lookback 74 h, bridge, rel A]
url https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/ · recipe `sitemap https://www.danfoss.com/sitemap.xml/en/ --prefix https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/`
probe: new, 1 unseen in-window item(s) — an earlier fire's probe listed every unseen page: each lastmod moved on an old page, a revision or a re-save, so open one only where a revision would matter (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-08 dsa 2026 12 03 <https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/dsa-2026-12-03/> [listed before: its lastmod moved, not a new post]
notes … under the advisories path (one page per DSA, lastmod dated). | 2026-12-06 slice probe says 403 but `extract` of the advisories page reads the whole 2026 table (id, CVE, title, products, last update).

## ubuntu-usn — Ubuntu Security Notices (Canonical) [standard/active, new, lookback 74 h, rss, rel A]
url https://ubuntu.com/security/notices · feed https://ubuntu.com/security/notices/rss.xml
probe: new, 10 unseen in-window item(s) · the feed reaches back only to 2026-12-08T22:14Z: read the listing for what the source published between the lookback start and then
  - 2026-12-10 USN-9757-1: DCMTK vulnerabilities <https://ubuntu.com/security/notices/USN-9757-1>
  - 2026-12-09 USN-9755-1: tar vulnerabilities <https://ubuntu.com/security/notices/USN-9755-1>
  - 2026-12-09 USN-9756-1: libXi vulnerabilities <https://ubuntu.com/security/notices/USN-9756-1>
  - 2026-12-09 USN-9754-1: Icinga 2 vulnerabilities <https://ubuntu.com/security/notices/USN-9754-1>
  - 2026-12-09 USN-9753-1: CUPS vulnerabilities <https://ubuntu.com/security/notices/USN-9753-1>
  - 2026-12-09 USN-9728-2: D-Bus vulnerabilities <https://ubuntu.com/security/notices/USN-9728-2>
  - 2026-12-09 USN-9752-1: libheif vulnerabilities <https://ubuntu.com/security/notices/USN-9752-1>
  - 2026-12-09 USN-9724-1: popt vulnerabilities <https://ubuntu.com/security/notices/USN-9724-1>
  - 2026-12-09 USN-9185-2: PHP regression <https://ubuntu.com/security/notices/USN-9185-2>
  - 2026-12-08 USN-9751-1: GDCM vulnerabilities <https://ubuntu.com/security/notices/USN-9751-1>
notes … kernel rows the store covers (Java4Shell USNs of 2026-11-18, nginx USN-9159-1 of 2026-11-19). The RSS feed parses with dated items on the direct transport; the per-CVE page https://ubuntu.com/security/CVE-<id> lists fixed builds per release and reads with `extract`. | 2026-11-24 intel fire (v4.25): promoted candidate to active: cited by 3 or more distinct runs (state digest sources.promotion_due)

## nsm-no — Nasjonal sikkerhetsmyndighet (NSM, Norway) [standard/candidate, new, lookback 74 h, rss, rel A]
url https://nsm.no/aktuelt/ · feed https://nsm.no/rss/alle-oppdateringer-fra-nsm/
probe: new, 1 unseen in-window item(s)
  - 2026-12-08 Microsoft patchetirsdag desember 2026 <https://nsm.no/fagomrader/digital-sikkerhet/digital-hendelseshandtering/varsler-fra-nsm/microsoft-patchetirsdag-desember-2026>
notes … Norwegian national security authority; its 2026-11-20 post on the Azure API Management exploitation is the primary of a published entry. Feed verified; pages read with extract (Norwegian, translate).

## watchtowr-intelligence — watchTowr Intel (Rapid Reaction bulletins and Vulnerability FAQ pages) [standard/active, new, lookback 74 h, bridge, rel B]
url https://watchtowr.com/intelligence/ · feed https://watchtowr.com/feed/
probe: new, 2 unseen in-window item(s)
  - 2026-12-08 Microsoft IIS ASP.NET Remote Code Execution (NemesIIS CVE-2026-142748) <https://watchtowr.com/intelligence/nemesiis-microsoft-iis-remote-code-execution-cve-2026-142748/>
  - 2026-12-08 Frequently Asked Questions About the Microsoft IIS ASP.NET Remote Code Execution (NemesIIS CVE-2026-142748) <https://watchtowr.com/intelligence/nemesiis-microsoft-iis-cve-2026-142748-faq/>
notes … record every fire instead of waiting for rotation (9 dated items, newest 2026-11-26). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## eye-research — Eye Security Research (blog) [standard/candidate, new, lookback 74 h, rss, rel B]
url https://labs.eye.security/ · feed https://labs.eye.security/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-07 How we used ARTEX for cyber resilience, at scale <https://labs.eye.security/operation-grand-theft-artex/> [covered? artex → 2026-12-02/sophos-ctu-an-exposed-artex-operator-server-shows-about-100; artex → 2026-12-02/accenture-apex-labs-an-intrusion-at-a-us-financial]
notes …rity Research published the 2026-11-24 GeoServer unauthenticated code-execution disclosure that the store cites; the feed is reachable and reads cleanly with `feed https://labs.eye.security/feed/ 10`.

## debian-security-tracker — Debian Security Tracker [standard/active, new, lookback 74 h, bridge, rel A]
url https://security-tracker.debian.org/tracker/ · feed https://www.debian.org/security/dsa · recipe `extract https://security-tracker.debian.org/tracker/CVE-2026-99362`
probe: new, 12 unseen in-window item(s)
  - 2026-12-10 DSA-6698-1 imagemagick - security update <https://lists.debian.org/debian-security-announce/2026/msg00621.html>
  - 2026-12-09 DSA-6697-1 exim4 - security update <https://lists.debian.org/debian-security-announce/2026/msg00620.html>
  - 2026-12-09 DSA-6696-1 thunderbird - security update <https://lists.debian.org/debian-security-announce/2026/msg00619.html>
  - 2026-12-09 DSA-6695-1 firefox-esr - security update <https://lists.debian.org/debian-security-announce/2026/msg00618.html>
  - 2026-12-09 DSA-6694-1 pgbouncer - security update <https://lists.debian.org/debian-security-announce/2026/msg00617.html>
  - 2026-12-08 DSA-6693-1 glibc - security update <https://lists.debian.org/debian-security-announce/2026/msg00616.html>
  - 2026-12-08 DSA-6692-1 dbus - security update <https://lists.debian.org/debian-security-announce/2026/msg00614.html>
  - 2026-12-08 DSA-6689-2 strongswan - incomplete fix <https://lists.debian.org/debian-security-announce/2026/msg00615.html>
  - 2026-12-07 DSA-6691-1 libcgi-pm-perl - security update <https://lists.debian.org/debian-security-announce/2026/msg00613.html>
  - 2026-12-07 DSA-6690-1 wpa - security update <https://lists.debian.org/debian-security-announce/2026/msg00612.html>
  - 2026-12-07 DSA-6689-1 strongswan - security update <https://lists.debian.org/debian-security-announce/2026/msg00611.html>
  - 2026-12-07 DSA-6688-1 linux - security update <https://lists.debian.org/debian-security-announce/2026/msg00610.html>
notes … per-CVE pages before the record existed. | 2026-12-03 (platform review): the DSA RDF feed lists every Debian security advisory dated, linking the debian-security-announce message. The probe reads it.

## anthropic-research — Anthropic (anthropic.com/research), security research and disclosure writeups [standard/active, new, lookback 74 h, bridge, rel B]
url https://www.anthropic.com/research · recipe `sitemap https://www.anthropic.com/sitemap.xml --prefix https://www.anthropic.com/research/`
probe: new, 6 unseen in-window item(s) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-09 2026 02 <https://www.anthropic.com/research/working-papers/2026-02>
  - 2026-12-09 2026 01 <https://www.anthropic.com/research/working-papers/2026-01>
  - 2026-12-09 multi agent governance <https://www.anthropic.com/research/multi-agent-governance>
  - 2026-12-09 new dwarf planet hidden in public data <https://www.anthropic.com/research/new-dwarf-planet-hidden-in-public-data>
  - 2026-12-07 social science rct <https://www.anthropic.com/research/social-science-rct>
  - 2026-12-07 2026 03 <https://www.anthropic.com/research/working-papers/2026-03>
notes …ns) | 2026-12-03 (platform review): the probe reads the site's sitemap under the blog path, slug titles and lastmod dates, so a re-saved old post can show as new (take each post's date from its page).

## rapid7-etr — Rapid7 Emergent Threat Response [standard/active, new, lookback 74 h, bridge, rel B]
url https://www.rapid7.com/blog/tag/emergent-threat-response/ · feed https://www.rapid7.com/blog/tag/emergent-threat-response/rss/
probe: new, 1 unseen in-window item(s)
  - 2026-12-09 NemesIIS (CVE-2026-142748): Critical Unauthenticated Remote Code Execution In Microsoft .NET Framework <https://www.rapid7.com/blog/post/etr-nemesiis-cve-2026-142748-critical-unauthenticated-remote-code-execution-in-microsoft-net-framework>
notes …ndor advisories first (S1 proposal, 2026-12-02 run). | 2026-12-02 2026-12-02 run 2026-12-02T1507Z-intel: promoted candidate to active (promotion_due: cited by published entries from 32 distinct runs).

## jetbrains-teamcity-blog — JetBrains TeamCity blog (blog.jetbrains.com/teamcity) [standard/active, new, lookback 74 h, rss, rel A]
url https://blog.jetbrains.com/teamcity/ · feed https://blog.jetbrains.com/teamcity/feed/
probe: new, 3 unseen in-window item(s)
  - 2026-12-09 Best Jenkins Alternatives in 2027: Self-Hosted, Cloud, and Free Options <https://blog.jetbrains.com/teamcity/2026/12/best-jenkins-alternatives/>
  - 2026-12-08 Our Commitment to TeamCity and What’s Next <https://blog.jetbrains.com/teamcity/2026/12/our-commitment-to-teamcity-and-whats-next/> [covered? teamcity → 2026-12-02/jetbrains-teamcity-on-premises-cve-2026-136858]
  - 2026-12-07 Test Automation Frameworks in 2026: What The Survey Data Shows <https://blog.jetbrains.com/teamcity/2026/12/test-automation-frameworks/>
notes …ire), then `extract <link>`. | 2026-12-04 (2026-12-04T0355Z-intel): promoted candidate to active, cited by published entries from 4 distinct runs (latest 2026-12-02T2329Z-intel; sources.promotion_due)

## euvd-exploited-vendor-watch — ENISA EUVD vendor watch (exploited edge, file-transfer, remote-access, webmail, print, identity, collaboration and AI-serving products without a feed) [standard/active, new, lookback 74 h, api, rel A]
url https://euvd.enisa.europa.eu/search · recipe `enisa-euvd vendor Progress Software SolarWinds Roundcube Fortra Juniper Networks Barracuda Networks BeyondTrust Commvault Cleo CrushFTP Gladinet SimpleHelp RARLAB CyberArk Nextcloud Moodle Jenkins PaperCut Ubiquiti SmarterTools geoserver Ping Identity Omnissa ownCloud ONLYOFFICE TrueConf Sangoma FreePBX Hikvision Ahsay Kentico BerriAI langflow --days 7 --feed`, probed as `enisa-euvd vendor Progress Software SolarWinds Roundcube Fortra Juniper Networks Barracuda Networks BeyondTrust Commvault Cleo CrushFTP Gladinet SimpleHelp RARLAB CyberArk Nextcloud Moodle Jenkins PaperCut Ubiquiti SmarterTools geoserver Ping Identity Omnissa ownCloud ONLYOFFICE TrueConf Sangoma FreePBX Hikvision Ahsay Kentico BerriAI langflow --days 7 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 56 unseen in-window item(s), 3 already cited, 1 whose every CVE an entry covers · the feed reaches back only to 2026-12-08T15:28Z: read the listing for what the source published between the lookback start and then
  - 2026-12-09 ONLYOFFICE: ONLYOFFICE Community Server · 1 CVE(s) CVE-2026-149070 · max 5.3 <https://github.com/ONLYOFFICE/CommunityServer/issues/560>
  - 2026-12-09 Jenkins Project: Jenkins Project Jenkins Git Client Plugin · 1 CVE(s) CVE-2026-148490 · max 8.8 <https://www.jenkins.io/security/advisory/2026-12-09/#SECURITY-4266>
  - 2026-12-09 Jenkins Project: Jenkins Project Jenkins Git Client Plugin · 1 CVE(s) CVE-2026-148491 · max 4.3 <https://www.jenkins.io/security/advisory/2026-12-09/#SECURITY-3807>
  - 2026-12-09 Jenkins Project: Jenkins Project Jenkins Git Plugin · 1 CVE(s) CVE-2026-148492 · max 3.1 <https://www.jenkins.io/security/advisory/2026-12-09/#SECURITY-3675>
  - 2026-12-09 Jenkins Project: Jenkins Project Jenkins Git Plugin · 1 CVE(s) CVE-2026-148493 · max 3.1 <https://www.jenkins.io/security/advisory/2026-12-09/#SECURITY-3680>
  - 2026-12-09 Jenkins Project: Jenkins Project Jenkins Pipeline: Input Step Plugin · 1 CVE(s) CVE-2026-148494 · max 3.1 <https://www.jenkins.io/security/advisory/2026-12-09/#SECURITY-3715>
  - 2026-12-09 Jenkins Project: Jenkins Project Jenkins Email Extension Plugin · 1 CVE(s) CVE-2026-148495 · max 5.4 <https://www.jenkins.io/security/advisory/2026-12-09/#SECURITY-3817>
  - 2026-12-09 Jenkins Project: Jenkins Project Jenkins Email Extension Plugin · 1 CVE(s) CVE-2026-148496 · max 4.3 <https://www.jenkins.io/security/advisory/2026-12-09/#SECURITY-3818>
  - 2026-12-09 Jenkins Project: Jenkins Project Jenkins Email Extension Plugin · 1 CVE(s) CVE-2026-148498 · max 4.3 <https://www.jenkins.io/security/advisory/2026-12-09/#SECURITY-4142>
  - 2026-12-09 Jenkins Project: Jenkins Project Jenkins Email Extension Plugin · 1 CVE(s) CVE-2026-148499 · max 4.3 <https://www.jenkins.io/security/advisory/2026-12-09/#SECURITY-3819>
  - 2026-12-09 Jenkins Project: Jenkins Project Jenkins GitHub Branch Source Plugin · 1 CVE(s) CVE-2026-148500 · max 6.3 <https://www.jenkins.io/security/advisory/2026-12-09/#SECURITY-3876>
  - 2026-12-09 Jenkins Project: Jenkins Project Jenkins Config File Provider Plugin · 1 CVE(s) CVE-2026-148501 · max 4.3 <https://www.jenkins.io/security/advisory/2026-12-09/#SECURITY-3809>
  - … 44 more: `python3 tools/plan_sweep.py <run-id> --items euvd-exploited-vendor-watch`
notes …es several EUVD records a week, most of them low-score third-party listings, and their exploited flaws reach S1 through KEV and the 9.0 window. ManageEngine now has its own advisory record (manageengine-security-advisories), so the earlier remark that Zoho is covered through manageengine-metal no longer holds. Thirty-three vendors read in 14 s and listed 15 advisories for the 7 days to 2026-12-07.

## acronis-advisory-db — Acronis Security Advisory Database (security-advisory.acronis.com) [standard/candidate, new, lookback 74 h, rss, rel A]
url https://security-advisory.acronis.com/ · feed https://security-advisory.acronis.com/feed
probe: new, 1 unseen in-window item(s)
  - 2026-12-09 [CRITICAL] No CVE - Critical vulnerabilities in Microsoft IIS, .NET Framework and HTTP.sys <https://security-advisory.acronis.com/advisories/SEC-12745>
notes …shell; only the jina reader renders the text), but the atom feed lists every advisory and update with title, CVE id and date, enough to triage; read the advisory text through jina when a CVE needs it.

## f5-security-advisories — F5 security advisories (my.f5.com) [standard/candidate, new, lookback 77 h, webfetch, rel A]
url https://my.f5.com/manage/s/article/K000163946 · recipe `enisa-euvd vendor F5 --days 7 --feed`, probed as `enisa-euvd vendor F5 --days 7 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 13 unseen in-window item(s)
  - 2026-12-09 F5: F5 AI Guardrails and Red Team · 1 CVE(s) CVE-2026-144435 · max 8.5 · exploited (EUVD) <https://my.f5.com/manage/s/article/K000163962>
  - 2026-12-09 F5: F5 BIG-IP · 1 CVE(s) CVE-2026-145717 · max 9.3 · exploited (EUVD) <https://my.f5.com/manage/s/article/K000163963>
  - 2026-12-09 F5: F5 NGINX Gateway Fabric · 1 CVE(s) CVE-2026-129557 · max 8.7 <https://my.f5.com/manage/s/article/K000163948>
  - 2026-12-09 F5: F5 NGINX Gateway Fabric · 1 CVE(s) CVE-2026-133570 · max 8.7 <https://my.f5.com/manage/s/article/K000163949>
  - 2026-12-09 F5: F5 NGINX Gateway Fabric · 1 CVE(s) CVE-2026-136269 · max 7.2 <https://my.f5.com/manage/s/article/K000163950>
  - 2026-12-09 F5: F5 NGINX Gateway Fabric · 1 CVE(s) CVE-2026-137447 · max 7.1 <https://my.f5.com/manage/s/article/K000163951>
  - 2026-12-09 F5: F5 NGINX Plus; F5 NGINX Open Source · 1 CVE(s) CVE-2026-137663 · max 6.9 <https://my.f5.com/manage/s/article/K000163952>
  - 2026-12-09 F5: F5 NGINX Plus; F5 NGINX Open Source · 1 CVE(s) CVE-2026-141128 · max 6.9 <https://my.f5.com/manage/s/article/K000163953>
  - 2026-12-09 F5: F5 NGINX Plus; F5 NGINX Open Source · 1 CVE(s) CVE-2026-141132 · max 6.9 <https://my.f5.com/manage/s/article/K000163955>
  - 2026-12-09 F5: F5 NGINX Open Source; F5 NGINX Plus · 1 CVE(s) CVE-2026-141133 · max 6.9 <https://my.f5.com/manage/s/article/K000163956>
  - 2026-12-09 F5: F5 NGINX Plus; F5 NGINX Open Source · 1 CVE(s) CVE-2026-141135 · max 6.9 <https://my.f5.com/manage/s/article/K000163957>
  - 2026-12-09 F5: F5 NGINX Open Source; F5 NGINX Plus · 1 CVE(s) CVE-2026-141138 · max 4.8 <https://my.f5.com/manage/s/article/K000163958>
  - … 1 more: `python3 tools/plan_sweep.py <run-id> --items f5-security-advisories`
notes …und-links template, ask for the affected and fixed version table verbatim), or take the versions from BSI WID (bsi-csaf) or CERT-EU. EUVD's record gives the CVE, score and K-article link for citation.

## balbooa-blog — Balbooa (Gridbox vendor blog) [standard/candidate, rotation, lookback 74 h, bridge, rel A]
url https://www.balbooa.com/blog · recipe `sitemap https://www.balbooa.com/blog --prefix https://www.balbooa.com/blog/`
probe: baseline — first read of a sitemap without dates: its 37 pages are recorded, and the next fire's probe lists the pages added since
notes …ed 2026-11-04, five security-titled posts) but carries only one distinct security term because most of the newsroom is product news, so `content_scope: general-news` is set (the documented fix for a legitimately mixed publisher). | 2026-12-07 (platform review, v4.96): health_cmd set so the planner probes this record mechanically, tested live: the blog's links read as an undated sitemap (37 items).

## ccb-belgium — Centre for Cybersecurity Belgium (CCB) [standard/active, rotation, lookback 74 h, bridge, rel A]
url https://ccb.belgium.be/advisories
notes …ct. | 2026-10-25 (S1): `extract https://ccb.belgium.be/advisories` returns only date lines without titles or hrefs; the raw `url` fetch exposes /advisories/<slug> hrefs and each warning page then reads with `extract`. | 2026-12-06 extract and url --direct 403 (Akamai), WebFetch 403; `fetch_source.py url <advisories URL>` without --direct (reader fallback) lists /advisories/<slug> hrefs with dates.

## horizon3-ai — Horizon3.ai (Attack Research / NodeZero) [standard/active, rotation, lookback 74 h, webfetch, rel B]
url https://horizon3.ai/attack-research/ · feed https://horizon3.ai/feed/
probe: failed — feed unreadable: direct=(upstream HTTP 403), the reader was not tried (--no-jina)
  the host refuses or stalls this container: read the listing with `WebFetch` (the record's fetch method, outbound-links template), and each post with `extract` first
notes …nd held none of the five disclosures the listing dated 2026-12-03 and -04 (H3-2026-0093 4HTTP2SHELL, CVE-2026-125812, CVE-2026-21606, CVE-2026-123890, CVE-2026-76268), so it would read quiet while posts go unseen. The listing's own dates move on re-saves (ten posts read 2026-12-03 that Google dates from late October on), so a post's date comes from its page. WebFetch of the listing stays the read.

## mitel-security-advisories — Mitel Product Security Advisories [standard/active, rotation, lookback 74 h, bridge, rel A]
url https://www.mitel.com/support/security-advisories · recipe `sitemap https://www.mitel.com/support/security-advisories 20 --prefix https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-`
probe: baseline — first read of a sitemap without dates: its 28 pages are recorded, and the next fire's probe lists the pages added since
notes …he advisory listing itself (`sitemap <listing> 20 --prefix <MISA page prefix>`, 28 advisories with titles, read directly): an advisory new to the listing reaches S1's slice whether or not it has a CVE. The listing prints no dates, so the first read is a baseline and a new MISA shows as a page new since the last fire's read. Updates to an advisory an entry cites reach S1 through the revision watch.

## msrc-blog — Microsoft Security Response Center (MSRC) [standard/active, rotation, lookback 74 h, bridge, rel A]
url https://www.microsoft.com/en-us/msrc/blog
notes …d 0 bytes in a probe when the jina key pool answered HTTP 402; retry after the pool is refilled or read posts with `extract`. | 2026-12-03 (platform review, v4.64): fetch_method webfetch -> bridge: the health check reads it inside the container (extract+direct), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## openjdk-vulnerability-advisories — OpenJDK Vulnerability Advisories [standard/candidate, rotation, lookback 74 h, bridge, rel A]
url https://openjdk.org/groups/vulnerability/advisories/ · recipe `sitemap https://openjdk.org/groups/vulnerability/advisories/ --prefix https://openjdk.org/groups/vulnerability/advisories/`
probe: baseline — first read of a sitemap without dates: its 36 pages are recorded, and the next fire's probe lists the pages added since
notes …fected builds before any news outlet covered the second Oracle alert. Pages read cleanly with `extract`; the index lists no hrefs in extracted form, so drill by date slug (advisories/YYYY-MM-DD). | 2026-12-07 (platform review, v4.96): health_cmd set so the planner probes this record mechanically, tested live: the index's dated advisory links read as an undated sitemap (36 items) from the raw HTML.

## teamviewer-security-bulletins — TeamViewer Security Bulletins (teamviewer.com) [standard/candidate, rotation, lookback 77 h, bridge, rel A]
url https://www.teamviewer.com/en/resources/trust-center/security-bulletins/ · recipe `sitemap https://www.teamviewer.com/en/resources/trust-center/security-bulletins/ 20 --prefix https://www.teamviewer.com/en/resources/trust-center/security-bulletins/tv-`
probe: baseline — first read of a sitemap without dates: its 38 pages are recorded, and the next fire's probe lists the pages added since
notes …o feed: the probe reads the listing (`sitemap <listing> 20 --prefix <bulletin prefix>`, 38 bulletins with titles, read directly), so the first read is a baseline and a new bulletin shows as a page new since the last fire's read. `extract <bulletin URL>` reads each bulletin, and the listing's table prints each bulletin's date, CVEs, CVSS and affected products. Promote after three contributing runs.

## enisa-euvd window (read by the planner: do not fetch the listings again)
Triage these lines like probe items: drill a record only when its product and mechanics can clear PD-11(b) (exploited, or pre-auth RCE on an exposed edge class with a public PoC and verified scanning, or mechanics that force the timeline, on a product the constituency runs), through the vendor advisory its record references. A CVE already in cves_seen is covered ground: `coverage_lookup.py check` before treating it as new.
critical (9.0+) published 2026-12-07T00:55 to 2026-12-10T03:55 UTC: 362 record(s), 359 with no CVE in cves_seen
  - Google: 102 records, max 9.8, Google Android; Google Chrome · CVE-2026-141685, CVE-2026-141691, CVE-2026-141692, CVE-2026-141700, CVE-2026-141701, CVE-2026-141702, CVE-2026-141707, CVE-2026-141710, CVE-2026-141711, CVE-2026-141714, CVE-2026-141719, CVE-2026-141722 … 90 more · ref https://chromereleases.googleblog.com/2026/12/stable-channel-update-for-desktop_01009249016.html (a vendor batch: read the vendor's own bulletin, not each record)
  - Hitachi: 35 records, max 10.0, Hitachi Advanced Data Binder; Hitachi Advanced Database; Hitachi JP1/Automatic Job Management System 3 - Agent; Hitachi JP1/Automatic Job Management System 3 - Agent Minimal Edition · CVE-2026-107438, CVE-2026-107439, CVE-2026-107440, CVE-2026-107473, CVE-2026-107475, CVE-2026-109865, CVE-2026-110386, CVE-2026-110387, CVE-2026-110388, CVE-2026-110389, CVE-2026-114747, CVE-2026-114748 … 23 more · ref https://www.hitachi.com/products/it/software/security/info/vuls/hitachi-sec-2026-191/index.html (a vendor batch: read the vendor's own bulletin, not each record)
  - Microsoft: 26 records, max 9.9, Microsoft .NET 10.0 installed on Windows; Microsoft .NET 11.0 installed on Windows; Microsoft .NET Framework 3.5; Microsoft .NET Framework 3.5 AND 4.6.2/4.7/4.7.1/4.7.2 · CVE-2026-109470, CVE-2026-118158, CVE-2026-122851, CVE-2026-125570, CVE-2026-128173, CVE-2026-130095, CVE-2026-130098, CVE-2026-130134, CVE-2026-130196, CVE-2026-131664, CVE-2026-132566, CVE-2026-132573 … 14 more · ref https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-142748 (a vendor batch: read the vendor's own bulletin, not each record)
  - D-Link: 14 records, max 10.0, D-Link DCS-6501LH; D-Link DCS-931L; D-Link DCS931L; D-Link DCS932L · CVE-2026-145890, CVE-2026-145892, CVE-2026-145893, CVE-2026-145894, CVE-2026-146728, CVE-2026-146729, CVE-2026-146730, CVE-2026-146731, CVE-2026-146732, CVE-2026-146733, CVE-2026-148952, CVE-2026-148954 … 2 more · ref https://vuldb.com/vuln/455134 (a vendor batch: read the vendor's own bulletin, not each record)
  - Adobe: 10 records, max 10.0, Adobe AEM Forms 6.5 LTS JEE; Adobe AEM Forms JEE 6.5; Adobe ColdFusion 2023; Adobe ColdFusion 2025 · CVE-2026-130526, CVE-2026-132874, CVE-2026-136785, CVE-2026-136790, CVE-2026-138008, CVE-2026-141165, CVE-2026-141168, CVE-2026-141475, CVE-2026-141500, CVE-2026-141501 · ref https://www.adobe.com/trust/security/products/coldfusion/apsb26-192.html (a vendor batch: read the vendor's own bulletin, not each record)
  - WatchGuard: 9 records, max 9.9, WatchGuard Fireware OS; WatchGuard System Manager · CVE-2026-103596, CVE-2026-129093, CVE-2026-129112, CVE-2026-129183, CVE-2026-129184, CVE-2026-129189, CVE-2026-133164, CVE-2026-142511, CVE-2026-93887 · ref https://psirt.watchguard.com/CVE-2026-142511 (a vendor batch: read the vendor's own bulletin, not each record)
  - Edimax: 8 records, max 10.0, Edimax BR-6208AC; Edimax BR-6288ACL; Edimax BR-6478AC · CVE-2026-145858, CVE-2026-145860, CVE-2026-145861, CVE-2026-147356, CVE-2026-147357, CVE-2026-147358, CVE-2026-147359, CVE-2026-147360 · ref https://vuldb.com/vuln/450883 (a vendor batch: read the vendor's own bulletin, not each record)
  - HP Inc.: 8 records, max 9.3, HP Inc. HP Advance AC Prints & Scan; HP Inc. HP Advance Gateway; HP Inc. HP Advance Output Central · CVE-2026-136463, CVE-2026-136464, CVE-2026-136465, CVE-2026-136466, CVE-2026-136467, CVE-2026-136468, CVE-2026-136469, CVE-2026-136470 · ref https://support.hp.com/us-en/document/ish_16130490-16130543-16/hpsbpi04175 (a vendor batch: read the vendor's own bulletin, not each record)
  - SAP_SE: 5 records, max 10.0, SAP_SE SAP Cloud SDK for JavaScript OpenAPI Generator; SAP_SE SAP Commerce Cloud (yForms); SAP_SE SAP HANA (network protocol handler); SAP_SE SAP Kyma API Gateway · CVE-2026-120161, CVE-2026-120164, CVE-2026-120166, CVE-2026-120171, CVE-2026-120172 · ref https://me.sap.com/notes/3847861 (a vendor batch: read the vendor's own bulletin, not each record)
  - ?: 4 records, max 9.8, products unnamed · CVE-2026-147030, CVE-2026-147065, CVE-2026-147068, CVE-2026-86329 · ref https://access.redhat.com/security/cve/CVE-2026-86329 (a vendor batch: read the vendor's own bulletin, not each record)
  - Fortinet: 4 records, max 9.8, Fortinet FortiAnalyzer; Fortinet FortiAnalyzer Cloud; Fortinet FortiAuthenticator; Fortinet FortiManager · CVE-2026-142383, CVE-2026-147577, CVE-2026-149137, CVE-2026-149138 · ref https://fortiguard.fortinet.com/psirt/#8637 (a vendor batch: read the vendor's own bulletin, not each record)
  - MISP: 4 records, max 10.0, MISP · CVE-2026-146996, CVE-2026-146998, CVE-2026-147017, CVE-2026-147170 · ref https://github.com/MISP/MISP/commit/8816aeeb81ef30ccb4dcb77edc0d1b29cf02a0dc (a vendor batch: read the vendor's own bulletin, not each record)
  - Unknown: 4 records, max 10.0, Unknown Black-Desk; Unknown Sirat Demo Importer; kamilkhan Coupon API; wpWax HelpGent · CVE-2026-118044, CVE-2026-126674, CVE-2026-127023, CVE-2026-128839 · ref https://wpscan.com/vulnerability/566360c0-665a-477f-a86e-3a5795e09fda/ (a vendor batch: read the vendor's own bulletin, not each record)
  - agentfront: 4 records, max 10.0, agentfront enclave · CVE-2026-103934, CVE-2026-129311, CVE-2026-85282, CVE-2026-85283 · ref https://github.com/agentfront/enclave/security/advisories/GHSA-6mpw-63xj-mghh (a vendor batch: read the vendor's own bulletin, not each record)
  - EUVD-2026-152114 CVE-2026-95858 9.0 · CircleCI-Public mcp-server-circleci 0.16.1, < 0.19.2 · published 2026-12-09T22:09 · ref https://github.com/CircleCI-Public/mcp-server-circleci/security/advisories/GHSA-xv5j-cwgj-22r4 · CircleCI MCP Server enables MCP-compatible clients to interact with CircleCI. From 0.16.1 until 0.19.2, the remote trans
  - EUVD-2026-152112 CVE-2026-95855 9.0 · CircleCI-Public mcp-server-circleci < 0.17.0 · published 2026-12-09T22:06 · ref https://github.com/CircleCI-Public/mcp-server-circleci/security/advisories/GHSA-jwj7-74jh-p5c4 · CircleCI MCP Server enables MCP-compatible clients to interact with CircleCI. Prior to 0.17.0, the local HTTP transport 
  - EUVD-2026-152110 CVE-2026-95856 9.5 · CircleCI-Public mcp-server-circleci < 0.16.1 · published 2026-12-09T22:04 · ref https://github.com/CircleCI-Public/mcp-server-circleci/security/advisories/GHSA-m9x7-h9px-p447 · CircleCI MCP Server enables MCP-compatible clients to interact with CircleCI. Prior to 0.16.1, the run_evaluation_tests 
  - EUVD-2026-148178 CVE-2026-146763 9.3 · Flock Safety Platform <2026-11-16 · published 2026-12-08T15:36 · ref https://www.flocksafety.com/legal/security-advisories · Incorrect authorization in user-account creation in the Flock Safety Platform, Flock's hosted platform, prior to 2026-11
  - EUVD-2026-148179 CVE-2026-146764 9.3 · Flock Safety Platform <2026-11-04 · published 2026-12-08T15:36 · ref https://www.flocksafety.com/legal/security-advisories · Incorrect authorization in user role updates in the Flock Safety Platform, Flock's hosted platform, prior to 2026-11-04,
  - EUVD-2026-148180 CVE-2026-146765 9.4 · Flock Safety Platform <2026-11-03 · published 2026-12-08T15:37 · ref https://www.flocksafety.com/legal/security-advisories · OS command injection in data-preservation requests in the Flock Safety Platform, Flock's hosted platform, prior to 2026-
  - EUVD-2026-146283 CVE-2026-143754 9.8 · Linux 12bb508bfe5a564c36864b12253db23cac83bfa1 <8d3e24a0dda4e3469eed7db4c31deae0276eedba; Linux 12bb508bfe5a564c36864b12253db23cac83bfa1 <0cc52e5ddb0ef728526fb474946cca65e37611f9; Linux patch: 6.6.164 · published 2026-12-07T01:39 · ref https://git.kernel.org/stable/c/a99f2a510387c5b761330eba33bab0d415d02d0b · In the Linux kernel, the following vulnerability has been resolved: net: bcm4908_enet: order the TX ring index accesses 
  - EUVD-2026-146018 CVE-2026-143551 9.4 · Linux patch: 7.4-rc4; Linux patch: 6.18.67; Linux b99f8e4d7bcd3bfbb3cd965918523299370d0cb2 <71dd4f0bc1732c9b58379b9b5827e10bc7c6859a · published 2026-12-07T01:28 · ref https://git.kernel.org/stable/c/543dcbf914a681abd984f5bf8aea9f087f8bcc4e · In the Linux kernel, the following vulnerability has been resolved: RDMA/srpt: widen the indirect RDMA context counters 
  - EUVD-2026-146250 CVE-2026-143522 9.8 · Linux patch: 6.12.121; Linux patch: 6.1.194; Linux patch: 7.4-rc4 · published 2026-12-07T01:27 · ref https://git.kernel.org/stable/c/de0c4883934faafed8f6e3bcf70dcc3b25d0b736 · In the Linux kernel, the following vulnerability has been resolved: net: prevent receive header offset overflow during d
  - EUVD-2026-147685 CVE-2026-113473 9.3 · METZ CONNECT EWIO2-M 0.0.0 <3.0.0; METZ CONNECT EWIO2-BM 0.0.0 <3.0.0; METZ CONNECT EWIO2-M-BM 0.0.0 <3.0.0 · published 2026-12-08T10:49 · ref https://www.certvde.com/en/advisories/VDE-2026-115/ · An SQL injection in the session-token validation of the websocket control back ends allows an unauthenticated remote att
  - EUVD-2026-147688 CVE-2026-113476 9.1 · METZ CONNECT EWIO2-BM 0.0.0 <3.0.0; METZ CONNECT EWIO2-M-BM 0.0.0 <3.0.0; METZ CONNECT EWIO2-M 0.0.0 <3.0.0 · published 2026-12-08T10:50 · ref https://www.certvde.com/en/advisories/VDE-2026-115/ · The API accepts unencrypted HTTP connections and does not enforce HTTPS by default. An unauthenticated remote attacker i
  - EUVD-2026-147691 CVE-2026-113479 9.2 · METZ CONNECT EWIO2-M 0.0.0 <3.0.0; METZ CONNECT EWIO2-M-BM 0.0.0 <3.0.0; METZ CONNECT EWIO2-BM 0.0.0 <3.0.0 · published 2026-12-08T10:51 · ref https://www.certvde.com/en/advisories/VDE-2026-115/ · The API compares an authentication hash using the loose equality operator instead of a strict, constant-time comparison.
  - EUVD-2026-149871 CVE-2026-48739 9.9 · coollabsio coolify 4.0.0, < 4.1.1 · published 2026-12-08T18:57 · ref https://github.com/coollabsio/coolify/security/advisories/GHSA-j395-3pqh-9r5g · Coolify is an open-source and self-hostable tool for managing servers, applications, and databases. From 4.0.0 until 4.1
  - EUVD-2026-149955 CVE-2026-59737 9.9 · coollabsio coolify 4.0.0-beta.436, < 4.2.0 · published 2026-12-08T18:50 · ref https://github.com/coollabsio/coolify/security/advisories/GHSA-8g8g-9pv7-8jmg · Coolify is an open-source and self-hostable tool for managing servers, applications, and databases. From 4.0.0-beta.436 
  - EUVD-2026-149954 CVE-2026-48742 9.9 · coollabsio coolify 4.0.0, < 4.1.1 · published 2026-12-08T18:48 · ref https://github.com/coollabsio/coolify/commit/00ce43a9d0aa13e4aa9e1de9600af7192d8d120b · Coolify is an open-source and self-hostable tool for managing servers, applications, and databases. From 4.0.0 until 4.1
  - EUVD-2026-147133 CVE-2026-96784 10.0 · dromara MaxKey < 4.2.0 · published 2026-12-07T21:20 · ref https://github.com/dromara/MaxKey/security/advisories/GHSA-q2xr-792r-2r22 · MaxKey is a single sign-on and identity and access management (IAM) product that supports standard protocols such as OAu
  - EUVD-2026-147132 CVE-2026-96781 9.4 · dromara MaxKey < 4.2.0 · published 2026-12-07T21:19 · ref https://github.com/dromara/MaxKey/security/advisories/GHSA-frgp-wv26-8g4m · MaxKey is a single sign-on and identity and access management (IAM) product that supports standard protocols such as OAu
  - EUVD-2026-147135 CVE-2026-96783 10.0 · dromara MaxKey ≤ 4.1.12 · published 2026-12-07T21:23 · ref https://github.com/dromara/MaxKey/security/advisories/GHSA-98j5-7h45-7gj9 · MaxKey is a single sign-on and identity and access management (IAM) product that supports standard protocols such as OAu
  - EUVD-2026-150309 CVE-2026-147650 9.4 · Froxlor 2.1.0 <2.3.17 · published 2026-12-08T23:23 · ref https://github.com/froxlor/froxlor/security/advisories/GHSA-jpg6-j246-v2jh · Froxlor 2.1.0 before 2.3.17 contains a link-following vulnerability in FileDir::makeCorrectDir(), which resolves only on
  - EUVD-2026-150306 CVE-2026-147653 9.4 · Froxlor 2.0.24 <2.3.17 · published 2026-12-08T23:23 · ref https://github.com/froxlor/froxlor/security/advisories/GHSA-phqc-rj3p-h366 · Froxlor from 2.0.24 before 2.3.17 contains an argument injection vulnerability that allows admins with change_serversett
  - EUVD-2026-150307 CVE-2026-147652 9.2 · Froxlor 2.2.0 <2.3.17 · published 2026-12-08T23:23 · ref https://github.com/froxlor/froxlor/security/advisories/GHSA-vgc5-jvp9-hxjm · Froxlor 2.2.0 before 2.3.17 contains a PHP code injection vulnerability in its installer, which writes the MySQL passwor
  - EUVD-2026-147090 CVE-2026-136379 9.3 · joomboost.com JoomMap extension for Joomla 1.0.0-6.0.1 · published 2026-12-07T19:46 · ref https://www.joomboost.com/joomla-components/136-joommap.html · Joomla Extension - joomboost.com - Unauthenticated SQL injection in JoomMap extension 1.0.0-6.0.1 - SEF URL segments and
  - EUVD-2026-147103 CVE-2026-137399 9.2 · joomboost.com Easy Services Booking extension for Joomla 1.0.0-6.2.3 · published 2026-12-07T19:50 · ref https://www.joomboost.com/joomla-components/187-easy-services-booking.html · Joomla Extension - joomboost.com - SQL injection via synchronized Google event titles in Easy Services Booking extension
  - EUVD-2026-147104 CVE-2026-136384 9.0 · joomboost.com JoomMap extension for Joomla 1.0.0-6.0.1 · published 2026-12-07T19:52 · ref https://www.joomboost.com/joomla-components/136-joommap.html · Joomla Extension - joomboost.com - Unrestricted file upload in site form in JoomMap extension 1.0.0-6.0.1 - Image upload
  - EUVD-2026-150013 CVE-2026-136774 9.3 · Arista Networks DANZ Monitoring Fabric 8.7.0 ≤8.7.2; Arista Networks DANZ Monitoring Fabric 8.9.0; Arista Networks DANZ Monitoring Fabric 8.10.0 · published 2026-12-08T20:29 · ref https://www.arista.com/en/support/advisories-notices/security-advisory/25280-security-advisory-0233 · On affected versions of DANZ Monitoring Fabric (DMF) Analytics Node, an unauthenticated remote attacker with network acc
  - EUVD-2026-150014 CVE-2026-136805 9.1 · Arista Networks DANZ Monitoring Fabric 8.6.0 ≤8.6.3; Arista Networks DANZ Monitoring Fabric 8.8.0; Arista Networks DANZ Monitoring Fabric 8.10.0 · published 2026-12-08T20:29 · ref https://www.arista.com/en/support/advisories-notices/security-advisory/25281-security-advisory-0234 · On affected versions of DANZ Monitoring Fabric (DMF) using any vendor integration (vCenter, CloudVision, NSX, or Nutanix
  - EUVD-2026-148330 CVE-2026-76638 9.2 · Diamond Key International Omega 5000 10.9.0 <10.11.0; Diamond Key International Omega 5000 <10.8.2 · published 2026-12-08T16:19 · ref https://signal11.io/advisories/dki-omega-5000-os-command-injection/ · Diamond Key International Omega 5000 versions prior to 10.8.2, and versions prior to 10.11.0 on later release lines, con
  - EUVD-2026-148328 CVE-2026-76636 9.3 · Diamond Key International Omega 5000 10.9.0 <10.11.0; Diamond Key International Omega 5000 <10.8.2 · published 2026-12-08T16:17 · ref https://signal11.io/advisories/dki-omega-5000-authentication-bypass/ · Diamond Key International Omega 5000 versions prior to 10.8.2, and versions prior to 10.11.0 on later release lines, con
  - EUVD-2026-146609 CVE-2026-146463 9.3 · Excellent Infotek Electronic Bulletin Board System ≤2026.04.24_v2 · published 2026-12-07T08:37 · ref https://www.twcert.org.tw/tw/cp-132-11515-6de3d-1.html · The Electronic Bulletin Board System developed by Excellent Infotek has an Arbitrary File Upload vulnerability. Unauthen
  - EUVD-2026-147215 CVE-2026-146462 9.3 · Excellent Infotek Electronic Bulletin Board System ≤2026.04.24_v2 · published 2026-12-08T01:37 · ref https://www.twcert.org.tw/tw/cp-132-11515-6de3d-1.html · The Electronic Bulletin Board System developed by Excellent Infotek has a SQL Injection vulnerability. Unauthenticated r
  - EUVD-2026-147711 CVE-2026-137830 9.3 · Harman International HEOS firmware (AIOS-6) <3.139.175 · published 2026-12-08T11:16 · ref https://www.certvde.com/en/advisories/VDE-2026-194/ · HEOS (AIOS-6) firmware before 3.139.175 exposes a firmware update interface that does not require authentication. An una
  - EUVD-2026-147712 CVE-2026-143944 9.3 · Harman International HEOS firmware (AIOS-6) <3.139.175 · published 2026-12-08T11:16 · ref https://www.certvde.com/en/advisories/VDE-2026-194/ · HEOS (AIOS-6) firmware before 3.139.175 does not verify the authenticity of the root filesystem contained in firmware up
  - EUVD-2026-148226 CVE-2026-126124 10.0 · Ivanti IT Service Management (On-Prem) patch: 2025.4 Nov 2026 Security Patch; Ivanti IT Service Management patch: 2026.3.1.3; Ivanti IT Service Management (On-Prem) patch: 2025.3 Nov 2026 Security Patch · published 2026-12-08T15:26 · ref https://hub.ivanti.com/s/article/Security-Advisory-Ivanti-ITSM-Multiple-CVEs · Deserialization of untrusted data in Ivanti IT Service Management before version 2026.3.1.3, and Ivanti IT Service Manag
  - EUVD-2026-148207 CVE-2026-141275 9.8 · Ivanti Virtual Traffic Manager patch: 22.9R7 · published 2026-12-08T15:19 · ref https://hub.ivanti.com/s/article/Security-Advisory-Ivanti-Virtual-Traffic-Manager-CVE-2026-141275-CVE-2026-142393 · Missing authentication in Ivanti Virtual Traffic Manager before version 22.9R7 allows a remote unauthenticated attacker 
  - EUVD-2026-152087 CVE-2026-133995 9.8 · Element Labs LM Studio 0.4.12 / llmster 0.0.12-1 · published 2026-12-09T21:54 · ref https://www.zerodayinitiative.com/advisories/ZDI-26-1121/ · LM Studio MCP Tool Schema Code Injection Remote Code Execution Vulnerability. This vulnerability allows remote attackers
  - EUVD-2026-152086 CVE-2026-133994 9.1 · Element Labs LM Studio 0.4.12 (0b2a176) · published 2026-12-09T21:54 · ref https://www.zerodayinitiative.com/advisories/ZDI-26-1120/ · LM Studio Plugin Sandbox Directory Traversal Arbitrary File Creation Vulnerability. This vulnerability allows remote att
  - EUVD-2026-146725 CVE-2026-133538 9.8 · moghtech komodo 1.13.0 ≤2.3.4 · published 2026-12-07T12:35 · ref https://takeonme.org/gcves/GCVE-1337-2026-00000000000000111111111111111111111000000000000000000011111101101111111110000000000000001111111111111111111111110000000000000010110 · Mogh Tech's Komodo, versions 1.13.0 through 2.3.4, ships with a published default value for the secret used to sign logi
  - EUVD-2026-146724 CVE-2026-133539 9.8 · Mogh Tech Komodo Periphery ≤1.19.5 · published 2026-12-07T12:35 · ref https://takeonme.org/gcves/GCVE-1337-2026-00000000000000011111111111111111110000000000000000000011111101111111111100000000000000001110111111111111111111101000000000000010111 · Mogh Tech’s Komodo Periphery v1.19.5 does not require authentication on its HTTP JSON-RPC endpoint when no passkeys are 
  - EUVD-2026-151350 CVE-2026-133569 9.3 · NLnet Labs Unbound 1.22.0 <1.26.3 · published 2026-12-09T11:13 · ref https://www.nlnetlabs.nl/downloads/unbound/CVE-2026-133569.txt · In NLnet Labs Unbound, 1.22.0 up to and including version 1.26.2, during mesh query jostling, cleanup of a request belon
  - EUVD-2026-151349 CVE-2026-133557 9.3 · NLnet Labs Unbound 1.22.0 <1.26.3 · published 2026-12-09T11:13 · ref https://www.nlnetlabs.nl/downloads/unbound/CVE-2026-133557.txt · In NLnet Labs Unbound, 1.22.0 up to and including version 1.26.2, the DNS-over-QUIC (DoQ) client answer buffer is freed 
  - EUVD-2026-146593 CVE-2026-142119 9.8 · OnlyOffice Workspace patch: 12.9.0; OnlyOffice Workspace 1.0 ≤12.8.0 · published 2026-12-07T08:32 · ref https://www.onlyoffice.com/blog/2026/11/onlyoffice-workspace-12-9 · ONLYOFFICE Workspace versions 12.8 and earlier running on Mono do not validate the integrity of ViewState data on the af
  - EUVD-2026-146608 CVE-2026-142118 9.8 · OnlyOffice Workspace patch: 12.9.0; OnlyOffice Workspace 1.0 ≤12.8.0 · published 2026-12-07T08:34 · ref https://www.onlyoffice.com/blog/2026/11/onlyoffice-workspace-12-9 · ONLYOFFICE Workspace versions 12.8.0 and earlier use a shared default key to sign authentication tokens. An unauthentica
  - EUVD-2026-151485 CVE-2026-147792 9.3 · OpenL Tablets OpenL Studio 5.26.0 <7.0.0 · published 2026-12-09T13:41 · ref https://github.com/openl-tablets/openl-tablets/commit/f91329bd25dd6e20768716e79b16060f449d8f6d · OpenL Studio from 5.26.0 before 7.0.0 contains a code injection vulnerability in the anonymous Excel comparison endpoint
  - EUVD-2026-151484 CVE-2026-147791 9.3 · OpenL Tablets OpenL Studio 5.25.0 <7.0.0 · published 2026-12-09T13:40 · ref https://github.com/openl-tablets/openl-tablets/commit/7ab8ab25706460189f1d740c62c0e1e8a0a8e344 · OpenL Studio before 7.0.0 contains an expression language injection vulnerability in TableEditorDispatcher that allows u
  - EUVD-2026-152060 CVE-2026-122257 9.2 · picpeak 3.134.0-beta.0, < 3.135.2-beta.0; picpeak < 3.133.3 · published 2026-12-09T20:45 · ref https://github.com/PicPeak/picpeak/security/advisories/GHSA-4phv-9qp2-wm5j · PicPeak is an open-source, self-hosted photo and video gallery platform for photographers and events. Prior to 3.133.3 a
  - EUVD-2026-151959 CVE-2026-84454 9.9 · picpeak 3.46.0-beta.0, < 3.89.0-beta.0; picpeak < 3.45.1 · published 2026-12-09T19:58 · ref https://github.com/PicPeak/picpeak/security/advisories/GHSA-qxfx-4493-4v8f · PicPeak is an open-source, self-hosted photo and video gallery platform for photographers and events. Prior to 3.45.1 an
  - EUVD-2026-147672 CVE-2026-133354 9.9 · Red Hat OpenShift Container Platform 5.0 patch: 1796320552 · published 2026-12-08T10:22 · ref https://access.redhat.com/errata/RHSA-2026:108005 · A privilege escalation flaw was found in OpenShift Operator Lifecycle Manager (OLMv0). When a ClusterServiceVersion list
  - EUVD-2026-148762 CVE-2026-141373 9.9 · Red Hat OpenShift Container Platform 4.16 patch: 1796652863; Red Hat OpenShift Container Platform 4.19 patch: 1796241942; Red Hat OpenShift Container Platform 5.0 patch: 1796320552 · published 2026-12-08T17:50 · ref https://access.redhat.com/errata/RHSA-2026:108005 · A flaw was found in Red Hat OpenShift's Operator Lifecycle Manager. The k8s.io/client-go metadata client used by the OLM
  - EUVD-2026-146640 CVE-2026-145883 9.4 · Tenda AC8 02.03.01.90_multi · published 2026-12-07T10:30 · ref https://vuldb.com/vuln/450906 · A security vulnerability has been detected in Tenda AC8 02.03.01.90_multi. This issue affects some unknown processing of
  - EUVD-2026-146638 CVE-2026-144940 9.4 · Tenda AC5 03.03.14.11_multi_TDE01 · published 2026-12-07T10:00 · ref https://vuldb.com/vuln/449759 · A vulnerability was determined in Tenda AC5 03.03.14.11_multi_TDE01. Affected by this issue is the function app_set_uclo
  - EUVD-2026-151411 CVE-2026-129343 9.1 · erlang otp 84adefa331c4159d432d22840663c38f155cd4c1 <*; erlang otp 17.0 <*; erlang otp 0.22 <* · published 2026-12-09T12:30 · ref https://github.com/erlang/otp/security/advisories/GHSA-c27v-55x7-wfvf · Improper Following of a Certificate's Chain of Trust vulnerability in Erlang OTP public_key (pubkey_cert module) allows 
  - EUVD-2026-151409 CVE-2026-128875 9.2 · erlang otp 28.0 <28.5.0.10; erlang otp 7cb3eb7b74738071a86b1ab7f96ad29a932c7344 <5f2dcae2841dd5d8baac8e5e2ace6f5d9f7ec83a; erlang otp 14.2.5.3 <15.0 · published 2026-12-09T12:26 · ref https://github.com/erlang/otp/security/advisories/GHSA-2vvw-vjfq-f59r · Heap-based Buffer Overflow vulnerability in Erlang OTP erts (inet_drv) allows an unauthenticated remote attacker to cras
  - EUVD-2026-150295 CVE-2026-147665 9.3 · hickory-dns 0.26.0-beta.1 <0.26.4; hickory-dns ≤0.26.0-alpha.1 · published 2026-12-08T23:22 · ref https://github.com/hickory-dns/hickory-dns/security/advisories/GHSA-w7cq-9r7j-xc7m · Hickory DNS hickory-net 0.26.0-beta.1 before 0.26.4 and hickory-proto through 0.26.0-alpha.1 contain a DNSSEC validation
  - EUVD-2026-150299 CVE-2026-147660 9.3 · hickory-dns 0.26.0-beta.1 <0.26.4 · published 2026-12-08T23:22 · ref https://github.com/hickory-dns/hickory-dns/security/advisories/GHSA-qgw4-m8xx-p695 · Hickory DNS from 0.26.0-beta.1 before 0.26.4 contains a DNSSEC validation bypass vulnerability because its validation ca
  - EUVD-2026-151659 CVE-2026-52847 9.2 · mantisbt < 2.28.4 · published 2026-12-09T16:24 · ref https://github.com/mantisbt/mantisbt/security/advisories/GHSA-77x8-3v3h-hrhv · MantisBT is an open source bug tracker. Prior to 2.28.4, six reflected cross-site scripting injection points in admin/in
  - EUVD-2026-151606 CVE-2026-52881 9.2 · mantisbt < 2.28.4 · published 2026-12-09T16:33 · ref https://github.com/mantisbt/mantisbt/security/advisories/GHSA-vcrw-4xvv-jh49 · MantisBT is an open source bug tracker. Prior to 2.28.4, six reflected cross-site scripting injection points in admin/in
  - EUVD-2026-149888 CVE-2026-110801 9.1 · zitadel 4.0.0, < 4.16.2; zitadel 3.0.0, < 3.4.14 · published 2026-12-08T19:15 · ref https://github.com/zitadel/zitadel/security/advisories/GHSA-738m-7888-jfv8 · ZITADEL is an open source identity management platform. From 3.0.0 until 3.4.14 and 4.16.2, ZITADEL Login V1 accepts for
  - EUVD-2026-149884 CVE-2026-110796 9.3 · zitadel 4.0.0, < 4.16.2; zitadel 3.0.0, < 3.4.14 · published 2026-12-08T19:09 · ref https://github.com/zitadel/zitadel/security/advisories/GHSA-45f2-5q3r-xgg6 · ZITADEL is an open source identity management platform. From 3.0.0 until 3.4.14 and 4.16.2, ZITADEL Login V1 and Login V
  - EUVD-2026-150599 CVE-2026-147482 10.0 · ABUS Secvest 3.01.30; ABUS Secvest 3.01.12; ABUS Secvest 3.01.25 · published 2026-12-08T23:45 · ref https://vuldb.com/vuln/452364 · A security vulnerability has been detected in ABUS Secvest up to 3.01.31. Affected is an unknown function of the compone
  - EUVD-2026-151105 CVE-2026-148486 9.3 · AREC CI-T10 Auto-Tracking PTZ Conferencing Camera ≤8.1.31-32M-lens0 · published 2026-12-09T07:40 · ref https://www.twcert.org.tw/tw/cp-132-11543-34842-1.html · The CI-T10 Auto-Tracking PTZ Conferencing Camera developed by AREC has an Initialization of a Resource with an Insecure 
  - EUVD-2026-152216 CVE-2026-149139 9.3 · AlchemyCMS alchemy_cms 8.4.0 <8.4.8 · published 2026-12-09T22:49 · ref https://github.com/AlchemyCMS/alchemy_cms/security/advisories/GHSA-7m4x-9j76-7pcp · AlchemyCMS 8.4.0 before 8.4.8 contains a stored cross-site scripting vulnerability that allows Editor or Author users to
  - EUVD-2026-151839 CVE-2026-148947 9.2 · C-COM Satellite Systems Inc. iNetVu 7715 Firmware <9.11.1.1 · published 2026-12-09T18:37 · ref https://github.com/Basil2077/inetvu-7715-advisory · C-COM Satellite Systems iNetVu 7715 Firmware before 9.11.1.1 contains an authentication bypass vulnerability that allows
  - EUVD-2026-151833 CVE-2026-149029 9.3 · Coffee Stain Studios Goat Simulator ≤1629888 · published 2026-12-09T18:37 · ref https://drbloop.dev/blog/one-click-remote-code-execution-in-goat-sim · Goat Simulator through build 1629888 on Windows contains an exposed dangerous method vulnerability that allows Steam Wor
  - EUVD-2026-148255 CVE-2026-76112 9.9 · Dell Container Storage Modules <1.18.0 or later · published 2026-12-08T15:34 · ref https://www.dell.com/support/kbdoc/en-us/000515771/dsa-2026-448-security-update-for-dell-container-storage-modules-multiple-vulnerabilities · Dell ObjectScale, versions prior to ObjectScale 4.4.0.2, contains an Improper Authentication vulnerability. An unauthent
  - EUVD-2026-151540 CVE-2026-145717 9.3 · F5 BIG-IP 21.1.0 <21.1.0.4.0.48.3-EHF; F5 BIG-IP 17.1.0 <*; F5 BIG-IP 17.5.0 <* · published 2026-12-09T15:39 · exploited since 2026-12-09 · ref https://my.f5.com/manage/s/article/K000163963 · When BIG-IP APM is provisioned and a Virtual Desktop Infrastructure (VDI) profile is configured, undisclosed requests ma
  - EUVD-2026-150629 CVE-2026-147484 9.4 · Finsys dockhand 1.0.25; Finsys dockhand 1.0.23; Finsys dockhand 1.0.40 · published 2026-12-09T00:00 · ref https://vuldb.com/vuln/452367 · A vulnerability has been found in Finsys Dockhand up to 1.0.54. This affects the function saveStackComposeFile of the fi
  - EUVD-2026-151690 CVE-2026-86402 9.1 · Forcepoint NGFW Security Engine 7.5.0 <7.5.1; Forcepoint NGFW Security Engine 7.4.0 <7.4.2; Forcepoint NGFW Security Engine 7.3.0 <7.3.5 · published 2026-12-09T16:46 · ref https://support.forcepoint.com/s/article/Memory-Corruption-in-Security-Engine-CVE-2026-86402 · An out-of-bounds write vulnerability in Forcepoint NGFW Security Engine allows an unauthenticated remote attacker to cau
  - EUVD-2026-146515 CVE-2026-103639 9.3 · Genians Genian ZTNA V6.0 Genian ZTNA 6.0.47 Release(Revision 150095) <Genian ZTNA 6.0.47 Release(Revision 151667); Genians Genian ZTNA V6.0 Genian ZTNA 6.0.49 Release(Revision 151188) <Genian ZTNA 6.0.49 Release(Revision 151664); Genians Genian ZTNA V6.0 Genian ZTNA 6.0.35 LTS Release(Revision 136993) <Genian ZTNA 6.0.35 LTS Release(Revision 151668) · published 2026-12-07T02:07 · ref https://github.com/genians/security-research/security/advisories/GHSA-28jg-9x3h-w28j · Improper input validation vulnerability in Genians Genian ZTNA V6.0 allows Authentication Bypass and Privilege Escalatio
  - EUVD-2026-146911 CVE-2026-146751 9.2 · GuppY Team GuppY <6.00.23 · published 2026-12-07T17:44 · ref https://mobeta.fr/blog/pre-auth-rce-sur-guppy-cms/ · GuppY before 6.00.23 contains an authentication bypass vulnerability in isAdmin() in inc/func_boxes.php that compares vi
  - EUVD-2026-150973 CVE-2026-140900 9.8 · craftcms Commerce 8.0 - 8.0.4.30 · published 2026-12-09T05:23 · ref https://support.hcl-software.com/csm?id=kb_article&sysparm_article=KB0135783 · A security vulnerability in HCL Commerce 8.0.0.0 through 8.0.4.30 could allow denial of service, disclosure of user pers
  - EUVD-2026-151689 CVE-2026-83824 9.9 · INEX IXP-Manager < 7.3.1 · published 2026-12-09T17:31 · ref https://github.com/inex/IXP-Manager/security/advisories/GHSA-qvrw-9585-275f · IXP Manager is a full-stack web application for managing Internet Exchange Points. From 4.7.1 until 7.3.1, authenticated
  - EUVD-2026-151506 CVE-2026-135499 9.3 · n/a jsonpath <11.0.1 · published 2026-12-09T14:43 · ref https://github.com/JSONPath-Plus/JSONPath/commit/78862510d400384f6310f03a30c7eb91149b7f78 · JSONPath Plus (jsonpath-plus) before 11.0.1 contains a sandbox escape vulnerability in the default safe evaluator that a
  - EUVD-2026-146560 CVE-2026-146430 9.2 · lookyloo 1.43.2 · published 2026-12-07T06:48 · ref https://github.com/Lookyloo/lookyloo/commit/635defddac44e96b312db744bc99361d9af79404 · The CapturePrivate resource in website/web/genericapi.py handles POST requests to make a capture private and return an a
  - EUVD-2026-151344 CVE-2026-77039 9.2 · MBS Single-X 1.0.0 <6.0.12; MBS Double-X DALI 1.0.0 <6.0.12; MBS Double-A Profibus 1.0.0 <6.0.12 · published 2026-12-09T11:11 · ref https://www.certvde.com/en/advisories/VDE-2026-095/ · Because the web management interface sets session cookies without the Secure attribute, an unauthenticated remote attack
  - EUVD-2026-151820 CVE-2026-83804 9.8 · MagnusSolution magnusbilling7 ≤ 7.3.0 · published 2026-12-09T18:11 · ref https://github.com/magnussolution/magnusbilling/security/advisories/GHSA-8r4r-hvhq-hh2g · MagnusBilling is an open-source VoIP billing, routing, and management platform. In MagnusBilling 7 through 7.3.0 and lat
  - EUVD-2026-148166 CVE-2026-24224 9.8 · NVIDIA CUDA-Quantum 0 to 0.14.2 · published 2026-12-08T13:55 · ref https://github.com/NVIDIA/product-security/tree/main/2026/5934 · NVIDIA CUDA-Quantum contains a vulnerability where an attacker could cause an OS command injection. A successful exploit
  - EUVD-2025-211404 CVE-2025-3274 9.1 · Opentext Advanced Authentication 6.4 <6.6 · published 2026-12-08T20:42 · ref https://docs.microfocus.com/doc/42/26.2/advancedauthentication66releasenote · An improper session invalidation vulnerability in OpenText Advanced Authentication allows a previously authenticated ses
  - EUVD-2026-151495 CVE-2026-144061 9.8 · Paul Ryan Authorizer ≤3.17.3 · published 2026-12-09T14:00 · ref https://patchstack.com/database/wordpress/plugin/authorizer/vulnerability/wordpress-authorizer-plugin-3-17-3-privilege-escalation-vulnerability?_s_id=cve · Incorrect Privilege Assignment vulnerability in Paul Ryan Authorizer authorizer allows Privilege Escalation.This issue a
  - EUVD-2026-151517 CVE-2026-144060 9.9 · Pdfcrowd Dev Team Save as PDF <5.0.1 · published 2026-12-09T15:08 · ref https://patchstack.com/database/wordpress/plugin/save-as-pdf-by-pdfcrowd/vulnerability/wordpress-save-as-pdf-plugin-5-0-1-arbitrary-file-upload-vulnerability?_s_id=cve · Unrestricted Upload of File with Dangerous Type vulnerability in Pdfcrowd Dev Team Save as PDF save-as-pdf-by-pdfcrowd a
  - EUVD-2026-146859 CVE-2026-124048 9.8 · Progress Software Corporation WhatsUp Gold <26.1.0 · published 2026-12-07T16:49 · ref https://www.progress.com/network-monitoring · In Progress WhatsUp Gold versions prior to 26.1.0, an insecure deserialization vulnerability exists in a network service
  - EUVD-2026-151507 CVE-2026-104071 9.3 · SPIP Contrib ACS (Agence Composants SPIP) <4.3.7; SPIP Contrib ACS (Agence Composants SPIP) 5.1.0 · published 2026-12-09T14:47 · ref https://plugins.spip.net/acs.html · ACS (Agence Composants SPIP) plugin for SPIP before 4.3.7, and the 5.1.0 development release, contains a PHP file inclus
  - EUVD-2025-211405 CVE-2025-71481 9.2 · Shinobi Systems Shinobi <faf94ed6612aab070a95e2837e812c83b0de57a0 · published 2026-12-09T01:52 · ref https://gitlab.com/Shinobi-Systems/Shinobi/-/commit/faf94ed6612aab070a95e2837e812c83b0de57a0 · Shinobi before commit faf94ed6 contains an authentication bypass vulnerability in s.superAuth and superUserAuth that acc
  - EUVD-2026-147839 CVE-2026-121879 9.3 · Siemens SICAM FCM Configurator <* · published 2026-12-08T12:31 · ref https://cert-portal.siemens.com/productcert/html/ssa-924499.html · A vulnerability has been identified in SICAM FCM Configurator (All versions). Directory Path Traversal that allows an at
  - EUVD-2026-147291 CVE-2026-145737 9.9 · Solace PubSub+ 10.9 <10.25.0.435; Solace PubSub+ 10.26 <10.26.0.9280; Solace PubSub+ 10.26.11 <10.26.11.15216 · published 2026-12-08T03:56 · ref https://solace.com/support/cve-2026-145737-smf-xa-transaction-buffer-overflow/ · In Solace Event Brokers before 10.26.11.15216, a stack-based buffer overflow in the SMF XA transaction control request p
  - EUVD-2026-146914 CVE-2026-97388 10.0 · Sylius PayPalPlugin 2.0.0, < 2.0.11; Sylius PayPalPlugin < 1.7.9 · published 2026-12-07T17:49 · ref https://github.com/Sylius/PayPalPlugin/security/advisories/GHSA-68x5-h4fj-7x4j · The Syliud PayPal Plugin is the Sylius Core Team’s plugin for the PayPal Commerce Platform. Prior to 1.7.9 and 2.0.11, t
  - EUVD-2026-151700 CVE-2026-77509 9.6 · Taskosaur < 0.1.1 · published 2026-12-09T17:06 · ref https://github.com/Taskosaur/Taskosaur/security/advisories/GHSA-48c6-42cv-7fqx · Taskosaur is an open source project management platform with conversational AI for task execution in-app. In 0.1.0 and e
  - EUVD-2026-146637 CVE-2026-125690 10.0 · TeamViewer Full Client v13.2 13.2.0 <13.2.154024; TeamViewer Quick Support v15.64 (Windows 7 & 8) 15.64.0 <15.64.12; TeamViewer Full Client v13.2 13.2.0 <13.2.36233 · published 2026-12-07T09:57 · ref https://www.teamviewer.com/en/resources/trust-center/security-bulletins/tv-2026-1017/ · A chain of vulnerabilities in TeamViewer Remote, Tensor and ONE clients could allow an unauthenticated attacker to achie
  - EUVD-2026-150006 CVE-2026-79765 9.9 · Termix-SSH Termix 1.7.0, < 2.5.1 · published 2026-12-08T19:53 · ref https://github.com/Termix-SSH/Termix/security/advisories/GHSA-vx7c-4gxw-vr2h · Termix is a web-based server management platform with SSH, RDP, and VNC connectivity. From 1.7.0 until 2.5.1, ssh/tunnel
  - EUVD-2026-146586 CVE-2026-145875 9.4 · Totolink LR350 9.3.5u · published 2026-12-07T08:15 · ref https://vuldb.com/vuln/450898 · A vulnerability was detected in TOTOLINK LR350 9.3.5u. The impacted element is the function setModemImei of the file /ww
  - EUVD-2026-150189 CVE-2026-138263 9.0 · Plesk ≤18.0.82.5 · published 2026-12-08T22:30 · ref https://support.plesk.com/hc/en-us/articles/45460954430999-Vulnerability-CVE-2026-138263-Privilege-escalation-in-Plesk-for-Windows · Plesk for Windows up to 18.0.82.5 allows an authenticated hosting user to gain elevated privileges on the server.
  - EUVD-2026-152281 CVE-2026-149213 9.2 · Webmin <2.680; Usermin <2.580 · published 2026-12-10T01:49 · ref https://github.com/webmin/webmin/commit/13399d39b0947f8dcccf3cdd53ef5d79ceb6fe99 · Webmin before 2.680 and Usermin before 2.580 contain a CRLF injection vulnerability in validate_external_user in miniser
  - EUVD-2026-147673 CVE-2026-86558 9.0 · ZTE SCP 1.0 ZTELIFE-SCP-V4.25.11.01 · published 2026-12-08T10:30 · ref https://support.zte.com.cn/zte-iccp-isupport-webui/bulletin/detail/2703007535716487573 · ZTE SCP1.0 contains an improper interface access control vulnerability, which may result in device token leakage and lea
  - EUVD-2026-151239 CVE-2026-144942 9.1 · addonsorg PDF for Ninja Forms + Drag and Drop Template Builder ≤7.2.0 · published 2026-12-09T11:27 · ref https://www.wordfence.com/threat-intel/vulnerabilities/id/f8e46ee0-3822-4f6f-a0f2-27fa1f0dd68d?source=cve · The PDF for Ninja Forms + Drag and Drop Template Builder plugin for WordPress is vulnerable to PHP Object Injection in a
  - EUVD-2026-151823 CVE-2026-77624 9.3 · akuity kargo 0.1.0, < 1.9.10; akuity kargo 1.10.0, < 1.10.9; akuity kargo 1.11.0, < 1.11.12 · published 2026-12-09T18:17 · ref https://github.com/akuity/kargo/security/advisories/GHSA-xx8h-gw9m-m95p · Kargo manages and automates the promotion of software artifacts. From 0.1.0 until 1.9.10, 1.10.9, 1.11.12, and 1.12.0, t
  - EUVD-2026-147038 CVE-2026-119327 9.1 · astral-sh uv < 0.13.4 · published 2026-12-07T20:26 · ref https://github.com/astral-sh/uv/security/advisories/GHSA-hq85-5cpj-mr62 · uv is a Python package and project manager written in Rust. Prior to 0.13.4, the default bundled certificate store trust
  - EUVD-2026-152268 CVE-2026-142369 9.2 · bitcrowd chromic_pdf 1.15.0 <1.18.0; bitcrowd chromic_pdf 72b4b98e447e8d4e54e73caee401627dcb192483 <dd73dfd747be837366343f6839db234f8044529a · published 2026-12-10T00:57 · ref https://github.com/bitcrowd/chromic_pdf/security/advisories/GHSA-h7pp-632v-pgqg · Deserialization of Untrusted Data vulnerability in ChromicPDF.Plug in bitcrowd chromic_pdf allows an unauthenticated rem
  - EUVD-2026-148371 CVE-2026-147579 9.3 · bytedance AIO Sandbox ≤1.11.0 · published 2026-12-08T17:31 · ref https://github.com/agent-infra/sandbox/issues/261 · AIO Sandbox through 1.11.0 contains an authentication bypass vulnerability that allows unauthenticated remote attackers 
  - EUVD-2026-152081 CVE-2026-149132 9.3 · diegosouzapw OmniRoute ≤3.8.52 · published 2026-12-09T21:51 · ref https://github.com/cheaper-inference/OmniRoute/releases#release-v3.8.52 · OmniRoute before v3.8.52 contains an OS command injection vulnerability in the ACP registry's tokenizeVersionCommand fun
  - EUVD-2026-146933 CVE-2026-146756 9.2 · cminyard ser2net 4.2.1 <4.6.10 · published 2026-12-07T18:21 · ref https://github.com/cminyard/ser2net/security/advisories/GHSA-mc87-h323-gqh5 · ser2net from 4.2.1 before 4.6.10 contains a format string vulnerability that allows admin port clients to control contro
  - EUVD-2026-146655 CVE-2026-141995 9.3 · eSSL Security eSSL eTimeTrackLite version 12.3 · published 2026-12-07T11:00 · ref https://www.cert-in.org.in/s2cMainServlet?pageid=PUBVLNOTES01&VLCODE=CIVN-2026-0593 · This vulnerability exists in the eSSL eTimeTrackLite due to insufficient validation and sanitization of user supplied in
  - EUVD-2026-150969 CVE-2026-144747 9.1 · elixir-mongo mongodb_ecto 0.1.0 <*; elixir-mongo mongodb_ecto 920ea41cf4b7d3c7f32a6619a3407ff208e005ac <* · published 2026-12-09T04:01 · ref https://github.com/advisories/GHSA-2xxx-fhc8-9qvq · Incorrect Comparison vulnerability in elixir-mongo mongodb_ecto allows an unauthenticated remote attacker to reach recor
  - EUVD-2026-148114 CVE-2026-147374 9.3 · fujita tgt ≤1.0.99 · published 2026-12-08T14:27 · ref https://github.com/fujita/tgt/commit/0aaf045cfabdfaa056b924bf3b459ec76095f3e3 · tgt through 1.0.99 contains a heap buffer overflow in iscsi_rx_handler()/do_recv() in usr/iscsi/iscsid.c that allows log
  - EUVD-2024-55863 CVE-2024-35233 9.1 · geoserver < 2.27.6; geoserver 2.28.0, < 2.28.5 · published 2026-12-08T20:56 · ref https://github.com/geoserver/geoserver/security/advisories/GHSA-hw87-7mx2-47cw · GeoServer is an open source server that allows users to share and edit geospatial data. Prior to versions 2.27.6 and 2.2
  - EUVD-2026-147037 CVE-2026-82401 9.6 · gogs < 0.14.4-rc.1 · published 2026-12-07T20:24 · ref https://github.com/gogs/gogs/security/advisories/GHSA-2grc-qr7q-6m36 · Gogs is an open source self-hosted Git service. Prior to 0.14.4-rc.1, an authenticated user with repository write access
  - EUVD-2026-146750 CVE-2026-146607 9.1 · iflytek skillhub 0.2.4 ≤0.2.30 · published 2026-12-07T14:12 · ref https://vul.yulun.ac.cn/20261119/skillhub/ · iFlytek SkillHub 0.2.4 through 0.2.30 lacks brute-force protection on 6-digit password reset codes, allowing unauthentic
  - EUVD-2026-150237 CVE-2026-77631 9.3 · isaacgounton sqlite-mcp-server < 1.1.0 · published 2026-12-08T22:01 · ref https://github.com/isaacgounton/sqlite-mcp-server/security/advisories/GHSA-459m-cfmm-c26v · SQLite MCP Server is a Model Context Protocol server that provides SQLite database operations over stdio or Streamable H
  - EUVD-2026-150287 CVE-2026-147672 9.1 · Veeam agent <3.14.4 · published 2026-12-08T23:22 · ref https://github.com/kerberos-io/agent/security/advisories/GHSA-5p2c-2c9f-6wfr · Kerberos.io Agent before 3.14.4 contains an improper certificate validation vulnerability that allows network attackers 
  - EUVD-2026-146747 CVE-2026-146610 9.2 · kuaifan DooTask 0.25.39 ≤1.11.0 · published 2026-12-07T14:12 · ref https://github.com/kuaifan/dootask/issues/316 · DooTask 0.25.39 through 1.11.0 contains a session token forgery vulnerability that allows attackers to impersonate users
  - EUVD-2026-150396 CVE-2026-147847 9.1 · kyantech Palmr ≤3.3.2-beta · published 2026-12-08T23:22 · ref https://github.com/kyantech/Palmr/blob/v3.3.2-beta/apps/server/src/modules/app/routes.ts#L11-L31 · Palmr through 3.3.2-beta contains a missing authentication vulnerability in the adminPreValidation hook that skips JWT v
  - EUVD-2026-150971 CVE-2026-144496 9.4 · livebook-dev livebook 0.10.0 <0.18.8; livebook-dev livebook 081d30d37b43dabb451c833b8ae27100c4072a83 <*; livebook-dev livebook 0.19.0 <0.19.12 · published 2026-12-09T04:44 · ref https://github.com/livebook-dev/livebook/security/advisories/GHSA-gwvv-j7xr-w6f7 · Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in livebook-dev liveb
  - EUVD-2026-148380 CVE-2026-147524 9.3 · marcopiovanello yt-dlp-web-ui ≤4.0.0 · published 2026-12-08T16:50 · ref https://github.com/marcopiovanello/yt-dlp-web-ui/blob/v4.0.0/server/playlist/playlist.go#L20-L26 · yt-dlp-web-ui through 4.0.0 contains an argument injection vulnerability in PlaylistDetect that allows unauthenticated a
  - EUVD-2026-151933 CVE-2026-149073 9.2 · mikebrady shairport-sync <5.8 · published 2026-12-09T19:54 · ref https://github.com/mikebrady/shairport-sync/security/advisories/GHSA-fmv5-wwh8-9jhj · Shairport Sync before 5.8 with AirPlay 2 support contains a use-after-free vulnerability in handle_setup_2() in rtsp.c t
  - EUVD-2026-146926 CVE-2026-130001 9.8 · mustache < 1.1.3 · published 2026-12-07T18:13 · ref https://github.com/mustache/mustache/security/advisories/GHSA-5hrj-7fc3-cmx9 · Mustache for Ruby is a logic-less template library for Ruby. Prior to 1.1.3, an attacker who controls a template string 
  - EUVD-2026-148389 CVE-2026-147502 9.3 · NFS-Ganesha V4.0 ≤V15.14 · published 2026-12-08T16:50 · ref https://review.gerrithub.io/c/ffilz/nfs-ganesha/+/1264793 · NFS-Ganesha V4.0 through V15.14 contains a heap buffer overflow vulnerability in xdr_setaclargs that allows unauthentica
  - EUVD-2026-146929 CVE-2026-104088 9.2 · openbao < 2.6.2 · published 2026-12-07T18:21 · ref https://github.com/openbao/openbao/security/advisories/GHSA-rh46-vc3j-w2w3 · OpenBao is an open source identity-based secrets management system. Prior to 2.6.2, non-HTTP requests created through in
  - EUVD-2026-151222 CVE-2026-146629 9.8 · Robert Noakes Nav Menu Manager ≤3.2.7.1 · published 2026-12-09T11:27 · ref https://www.wordfence.com/threat-intel/vulnerabilities/id/a14eaff6-d139-4a3e-9e9b-d6042678e839?source=cve · The Nav Menu Manager plugin for WordPress is vulnerable to Privilege Escalation in all versions up to, and including, 3.
  - EUVD-2026-148099 CVE-2026-147279 9.1 · ATOM tech Inc. ATOM ≤7.0 · published 2026-12-08T14:13 · ref https://github.com/rush86999/atom/issues/1250 · Atom through 7.0 contains an authorization bypass vulnerability in the Custom Components API that allows attackers to ac
  - EUVD-2026-152047 CVE-2026-77402 9.8 · flarum framework < 3.13.1; flarum framework 3.14.0, < 3.17.1 · published 2026-12-09T20:58 · ref https://github.com/spiral/framework/security/advisories/GHSA-c84m-p8px-4wpx · Spiral Framework is a PHP framework. Prior to 3.13.1 and 3.17.1, the HTTP session component accepts an attacker-controll
  - EUVD-2026-147238 CVE-2026-142372 9.1 · team-alembic ash_authentication 5.0.0-rc.10 <5.0.0-rc.20; team-alembic ash_authentication 42edcd8ebb13fafbb168f12591d7518ce0611fec <45cc8b28eddfdf83d497f9687594db7bf48df7e5; team-alembic ash_authentication 64530644f9b37ebb76ca14aeb83a77597a0034b7 <4ba76de9875517d406e323e18b2038c98593ec5f · published 2026-12-08T02:24 · ref https://github.com/team-alembic/ash_authentication/security/advisories/GHSA-w35m-cw7f-6fpm · Authentication Bypass by Primary Weakness vulnerability in team-alembic ash_authentication allows an attacker who contro
  - EUVD-2026-146931 CVE-2026-146758 9.1 · theonedev onedev <17.2.5 · published 2026-12-07T18:21 · ref https://github.com/theonedev/onedev/commit/8ace0d6fee81bce9fc3eeb69b90e08e07ba68fd6 · OneDev before 17.2.5 contains an authentication bypass vulnerability that lets attackers holding a user's password skip 
  - EUVD-2026-147093 CVE-2026-64854 9.8 · versitygw < 1.7.0 · published 2026-12-07T19:48 · ref https://github.com/versity/versitygw/security/advisories/GHSA-h9jm-vfr6-ppcp · Versity Gateway is an S3 object storage server for filesystems. Prior to 1.7.0, when LDAP IAM is configured through --ia
  - EUVD-2026-151438 CVE-2026-148717 9.2 · xwiki-platform 17.0.0-rc-1 <17.10.10; xwiki-platform 18.0.0-rc-1 <18.4.1; xwiki-platform 4.2-milestone-1 <16.10.18 · published 2026-12-09T13:38 · ref https://github.com/xwiki/xwiki-platform/security/advisories/GHSA-r68m-9j4f-xcvp · XWiki Platform is a generic wiki platform. The Extension Repository Application is not bundled with XWiki Standard by de
exploited listing, updated in the window: 7 record(s)
  - EUVD-2026-151552 CVE-2026-144435 8.5 · F5 · published 2026-12-09T15:39 · exploited since 2026-12-09 · ref https://my.f5.com/manage/s/article/K000163962 · Description: When the CAI_MODERATOR_ALLOW_WORKFLOW_PRIVATE_URL configuration is set to the non-default value of True, an
  - EUVD-2026-131648 CVE-2026-23871 3.5 · Facebook · published 2026-11-20T16:03 · exploited since 2026-12-09 · ref https://www.facebook.com/security/advisories/cve-2026-23871 · Incomplete validation of external ad-reply URLs in WhatsApp for Android and WhatsApp Business for Android before 2.26.17
  - EUVD-2026-151540 CVE-2026-145717 9.3 · F5 · published 2026-12-09T15:39 · exploited since 2026-12-09 · ref https://my.f5.com/manage/s/article/K000163963 · When BIG-IP APM is provisioned and a Virtual Desktop Infrastructure (VDI) profile is configured, undisclosed requests ma
  - EUVD-2026-149816 CVE-2026-142748 9.8 · Microsoft · published 2026-12-08T17:59 · exploited since 2026-12-09 · ref https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-142748 · Improper control of generation of code ('code injection') in .NET Framework allows an unauthorized attacker to execute c
  - EUVD-2026-38034 CVE-2026-52910 7.8 · Linux · published 2026-06-19T14:43 · exploited since 2026-12-09 · ref https://git.kernel.org/stable/c/08264d5bba0bdd3a79bc2984fee09286aba0c4eb · In the Linux kernel, the following vulnerability has been resolved: bpf: Free reuseport cBPF prog after RCU grace period
  - EUVD-2026-151655 CVE-2026-131530 6.5 · Cisco · published 2026-12-09T16:22 · exploited since 2026-12-09 · ref https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-esa-code-inj-8zUTerfW · A vulnerability in the Anti-Spam engine of Cisco AsyncOS Software for Cisco Secure Email Gateway could allow an unauthen
  - EUVD-2026-146968 CVE-2026-145693 9.3 · Microsoft · published 2026-12-07T18:51 · exploited since 2026-12-07 · ref https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-145693 · Improper neutralization of input during web page generation ('cross-site scripting') in Microsoft Exchange Server allows · in cves_seen since 2026-12-07
already in cves_seen (3): CVE-2026-126260 (2026-11-12), CVE-2026-145693 (2026-12-07), CVE-2026-129245 (2026-11-25)

# Revised advisories behind covered entries — 23 changed of 189 watched (1 seeded, 2 unreadable, 3 partial, 158 unchanged)

Each page below is cited by the named entry and changed since the fire named read it. The fresh read is in this run's cache: `fetch_source.py --run <run-id> --grep '<term>' cached <URL>` prints its matching passages without a download (for a page shown `read as` a twin, pass the twin URL). Triage each on its added lines first: return an `update-of:<entry-id>` item only when the change moves what a defender does (exploitation status or attribution, a fixed version or its date added or replaced, a product or version moved into or out of the affected list, severity, a workaround withdrawn), after checking the entry does not already carry it, and name the revision as the page prints it. A line marked `!` is the publisher's own revision note about affected products or fixes: it is never churn until you have checked every product and version it names against the entry's wording. Navigation, styling and re-dated boilerplate are dropped. Removed lines are counted, never stored (a snapshot keeps line hashes only, so no file holds the old text): compare the added lines with the entry's own wording, and `--grep` the cached page for the rest (`fetch_source.py --run <run-id> --grep '<regex>' cached <URL>`). Record the outcome in one source_ledger row `{ id: revision-watch, attempted: true, in_horizon_items: <changed>, returned: <items>, note: "<host>: <one-word reason>; …" }`.

## https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-141864
entries 2026-12-05/cve-2026-80325-and-cve-2026-80326-ping-identity-pingidm · +1/−1 lines since 2026-12-06T1406Z-audit (2026-12-06)
  + EPSS: 32.44. Exploited since Dec 4, 2026, 12:00:00 AM.

## https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-141867
entries 2026-12-05/cve-2026-80325-and-cve-2026-80326-ping-identity-pingidm · +1/−1 lines since 2026-12-06T1406Z-audit (2026-12-06)
  + EPSS: 2.53. Exploited since Dec 4, 2026, 12:00:00 AM.

## https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-143284
entries 2026-12-02/zimbra-collaboration-suite-rapid7-pocs-for-nine-flaws · +2/−2 lines since 2026-12-06T1406Z-audit (2026-12-06)
  + Assigner: rapid7. Published Dec 3, 2026, 12:07:02 PM, updated Dec 8, 2026, 8:07:05 PM.
  + EPSS: 0.5.

## https://fortiguard.fortinet.com/psirt/FG-IR-26-278
entries 2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce · +3/−1 lines since 2026-12-04T0355Z-intel (2026-12-04)
  + 2026-12-08: Products not impacted list updated
  + FortiEndpoint
  + FortiAnalyzer models: 3500G, 800F, 3000F, 3510G, 800G, 3700G, 3000G, 1000F, 300G, 3700F, 810G, 3100G, 150G, 1000G

## https://github.com/jburgess-r7/zimbra-vulnerability-tracker/blob/main/vulnerabilities/CVE-2026-93627.md
entries 2026-12-02/zimbra-collaboration-suite-rapid7-pocs-for-nine-flaws · +1/−1 lines since 2026-12-07T0356Z-intel (2026-12-07)
  + | confirmed\_vulnerable | ZCS 10.1.16, 10.1.21 and 10.1.22 on Ubuntu 22.04 |

## https://github.com/jburgess-r7/zimbra-vulnerability-tracker/blob/main/vulnerabilities/CVE-2026-93628.md
entries 2026-12-02/zimbra-collaboration-suite-rapid7-pocs-for-nine-flaws · +1/−1 lines since 2026-12-07T0356Z-intel (2026-12-07)
  + | confirmed\_vulnerable | ZCS 10.1.16, 10.1.21 and 10.1.22 on Ubuntu 22.04 |

## https://github.com/jburgess-r7/zimbra-vulnerability-tracker/blob/main/vulnerabilities/CVE-2026-93629.md
entries 2026-12-02/zimbra-collaboration-suite-rapid7-pocs-for-nine-flaws · +1/−1 lines since 2026-12-07T0356Z-intel (2026-12-07)
  + | confirmed\_vulnerable | ZCS 10.1.16, 10.1.21 and 10.1.22 on Ubuntu 22.04 |

## https://github.com/jburgess-r7/zimbra-vulnerability-tracker/blob/main/vulnerabilities/CVE-2026-93643.md
entries 2026-12-04/zimbra-onlyoffice-document-service-cve-2026-93643-and-cve · +1/−1 lines since 2026-12-07T0356Z-intel (2026-12-07)
  + | confirmed\_vulnerable | ZCS 10.1.16 and 10.1.20 Network Edition; vendor-upgraded 10.1.22 with a zimbra-writable converter directory; OnlyOffice 7.2.1 build 0; x86-64 |

## https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-139934 (read as https://api.msrc.microsoft.com/sug/v2.0/en-US/vulnerability/CVE-2026-139934)
entries 2026-11-24/azure-api-management-classic-secrets-exposed-nsm-advisory · +2/−2 lines since 2026-12-05T0355Z-intel (2026-12-05)
  + "latestSoftwareRelease": "Exploitation Less Likely",
  + "latestSoftwareReleaseId": 2,

## https://nginx.org/en/security_advisories.html
entries 2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws · +24/−0 lines since 2026-12-06T1406Z-audit (2026-12-06)
  + [CVE-2026-137663](https://www.cve.org/CVERecord?id=CVE-2026-137663)
  + Not vulnerable: 1.31.11+, 1.30.9+
  + Vulnerable: 0.8.21-1.31.10
  + [CVE-2026-141128](https://www.cve.org/CVERecord?id=CVE-2026-141128)
  + Vulnerable: 1.13.0-1.31.10
  + [CVE-2026-141132](https://www.cve.org/CVERecord?id=CVE-2026-141132)
  + Vulnerable: 1.23.0-1.31.10
  + [CVE-2026-141133](https://www.cve.org/CVERecord?id=CVE-2026-141133)
  + … 16 more added lines (read the cached page)

## https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-nginx-nov-2026-e8jska2s
entries 2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws · +6/−9 lines since 2026-12-04T0355Z-intel (2026-12-04)
  + Cisco Product Status or Bug ID Fixed Release Information Collaboration and Social Media AI PODs for Collaboration Affected 1.0.3 (Dec 2026) Cable Devices Smart PHY Affected 27.1.0 (Mar 2027) Network and Content Security 
  + [CSCwx93241](https://bst.cloudapps.cisco.com/bugsearch/bug/CSCwx93241)7.5.3 ROLLUP202701xx (Jan 2027) Network Management and Provisioning Business Process Automation Afffected 5.0.000.012 (Dec 2027) Crosswork Hierarchica
  + 12.0.1 (Nov 2026)Crosswork Network Controller [CSCwx99620](https://bst.cloudapps.cisco.com/bugsearch/bug/CSCwx99620)8.0.0 (Jan 2027) License (Smart Software Manager) On-Prem [CSCwx92359](https://bst.cloudapps.cisco.com/b
  + 26.2.2 (Dec 2026)Private 5G [CSCwx92327](https://bst.cloudapps.cisco.com/bugsearch/bug/CSCwx92327)11.83 (TBD) Unified Computing Intersight Virtual Appliance [CSCwx92113](https://bst.cloudapps.cisco.com/bugsearch/bug/CSCw
  + 26.08-01 (Dec 2026)Vulnerability Management (formerly Kenna.VM) Affected 1.30.7 (Nov 2026) Webex Assistant for Meetings Affected 1.15.16 (Nov 2026) Webex Calling Affected Release no. TBD (Dec 2026) Webex Engage Administr
  ! - Version Description Section Status Date 1.10 Updated fixed release information for Secure Network Analytics, Optical Network Controller, ThousandEyes, UCS Fabric Interconnect, Webex Calling, Webex Engage Administrator 

## https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-oct2026-node-js-Jj3SQ19u
entries 2026-11-07/cve-2026-111497-brotli-desigo-cc-mitel-openscape-cisco-duo · +2/−2 lines since 2026-12-04T0355Z-intel (2026-12-04)
  ! - Version Description Section Status Date 1.17 Updated fixed release number and added bug ID for Secure Workload. Affected Products Final 2026-NOV-09 1.16 Updated NX-OS Software fixed release dates. Affected Products Fin
  + v1.30.0 (Nov 2026)Secure Workload [CSCwx48975](https://bst.cloudapps.cisco.com/bugsearch/bug/CSCwx48975)4.1.x (Feb 2027) Network Management and Provisioning Business Process Automation (BPA) [CSCwx48997](https://bst.clou

## https://security-tracker.debian.org/tracker/CVE-2026-99362
entries 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root · +2/−2 lines since 2026-12-07T0356Z-intel (2026-12-07)
  + | | bookworm (security) | 6.1.194-1 | fixed |
  + | | trixie (security) | 6.12.121-1 | fixed |

## https://shibboleth.net/community/advisories/secadv_20261130.txt
entries 2026-12-02/shibboleth-sp-opensaml-c-critical-forged-session-flaw-in-the · +28/−14 lines since 2026-12-02T1611Z-intel (2026-12-02)
  + Scanning for older or active attacks to exploit this vulnerability
  + that endpoint would not include any query string. Attacks will
  + but all three would likely be present in a successful exploit.
  + This vulnerability was assigned CVE-2026-145755.
  + can be done based on the access logs of the web server running the
  + SP (*not* the SP's own logs).
  + Attempts will be against the ECP endpoint path (usually
  + /Shibboleth.sso/SAML2/ECP). Normally legitimate access to
  + … 20 more added lines (read the cached page)

## https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39639
entries 2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce · +7/−2 lines since 2026-12-02T2329Z-intel (2026-12-02)
  + | **Updated on:** | 2026-12-09 |
  + 2026-12-09: Fixed versions released for Elastic Application Runtime for VMware Tanzu Platform (10.2.20, 10.4.10, 11.0.4).
  + 09 December 2026
  + | Elastic Application Runtime for VMware Tanzu Platform | Before 10.2.20, 10.4.10 and 11.0.4 (UAA and CredHub with Java 25.0.4.1 or 25.0.5.0.3) | 10.2.20, 10.4.10, 11.0.4 | UAA and CredHub with OpenJDK 25.0.5.1 |
  + | – UAA | Java 25.0.4.1 or 25.0.5.0.3 | OpenJDK 25.0.5.1 in 10.2.20, 10.4.10, 11.0.4 | UAA with OpenJDK 25.0.5.1 |
  + | – CredHub | Java 25.0.4.1 or 25.0.5.0.3 | OpenJDK 25.0.5.1 in 10.2.20, 10.4.10, 11.0.4 | CredHub with OpenJDK 25.0.5.1 |
  + - Elastic Application Runtime for VMware Tanzu Platform 10.2.20, 10.4.10, 11.0.4

## https://support.citrix.com/external/article/CTX697367/citrix-security-advisory-for-cve20261149.html
entries 2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce · +4/−2 lines since 2026-12-06T1406Z-audit (2026-12-06)
  + | 2026-12-07 | Updated status for Citrix Secure Access |
  + | 2026-12-09 | Updated status for UniconOS Management (Scout) |
  + | Citrix Secure Access | Not Impacted |
  + | UniconOS Management (Scout) | Not Impacted |

## https://ubuntu.com/security/CVE-2026-99362
entries 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root · +32/−10 lines since 2026-12-02T1823Z-intel (2026-12-02)
  + Last updated 9 December 2026
  + ## CVSS 3 severity score
  + | | 24.04 LTS noble | Vulnerable work in progress in 6.8.0-158.158 |
  + | | 22.04 LTS jammy | Vulnerable work in progress in 5.15.0-211.221 |
  + | | 20.04 LTS focal | Vulnerable work in progress in 5.4.0-254.274 |
  + | | 18.04 LTS bionic | Vulnerable work in progress in 4.15.0-270.282 |
  + | | 16.04 LTS xenial | Vulnerable work in progress in 4.4.0-300.334 |
  + | | 24.04 LTS noble | Vulnerable work in progress in 7.0.0-45.45\~24.04.2 |
  + … 24 more added lines (read the cached page)

## https://watchtowr.com/intelligence/geoserver-cve-2026-129245-faq/
entries 2026-11-25/geoserver-five-step-unauthenticated-rce-chain-public-poc · +2/−2 lines since 2026-12-07T0356Z-intel (2026-12-07)
  + date_modified: "2026-12-08" # JSON-LD dateModified
  + | [CVE-2026-129245](https://nvd.nist.gov/vuln/detail/CVE-2026-129245) | Multiple Vulnerabilities in GeoServer | 9.2 Critical (CVSS 4.0) | Yes |

## https://www.arista.com/en/support/advisories-notices/security-advisory/25219-security-advisory-0228
entries 2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce · +4/−3 lines since 2026-12-02T2049Z-intel (2026-12-02)
  + date_modified: "2026-12-08" # JSON-LD dateModified
  + date_published: "2026-12-08" # JSON-LD datePublished
  + ## Security Advisory 0228 [*.*CSAF](https://www.arista.com/assets/data/SecurityAdvisories/CSAF/arista_networks_security_advisory_228_CSAF.json)
  + | 1.2 | December 8, 2026 | Added CSAF file |

## https://www.synology.com/en-global/support/security/Synology_SA_26_20
entries 2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws · +2/−0 lines since 2026-12-02T1611Z-intel (2026-12-02)
  + | 6 | 2026-12-09 | Update fix status for DSM 6.2. |
  + | DSM 6.2 | Critical | Upgrade to 6.2.4-25556-9 or above. |

## https://www.synology.com/en-global/support/security/Synology_SA_26_21
entries 2026-11-22/synology-dsm-oauth-api-cve-2026-120382-unauth-file-write · +5/−1 lines since 2026-12-02T1611Z-intel (2026-12-02)
  + | APM 1.1 | Not affected | N/A |
  + | APM 1.0 | Not affected | N/A |
  + - An improper neutralization of argument delimiters in a command vulnerability in the OAuth API in Synology DiskStation Manager (DSM) before 6.2.4-25556-9, 7.1.1-42962-10, 7.2.1-69057-14, 7.2.2-72806-11, 7.3.2-86009-6, a
  + | 5 | 2026-12-09 | Update fix status for DSM 6.2. |
  + | DSM 6.2 | Critical | Upgrade to 6.2.4-25556-9 or above. |

## https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-138145
entries 2026-12-01/codesys-control-cve-2026-127148-unauth-rce-online-protocol · +1/−1 lines since 2026-12-06T1406Z-audit (2026-12-06) · no signal words
  + EPSS: 2.5.

## https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-145859
entries 2026-12-02/shibboleth-sp-opensaml-c-critical-forged-session-flaw-in-the · +1/−1 lines since 2026-12-06T1406Z-audit (2026-12-06) · no signal words
  + EPSS: 0.47.

Gone (HTTP 404 or 410: the publisher removed or moved the page, a dead citation the quality audit repoints, so open one only when its entry's fix or exploitation status rests on it alone): https://watchtowr.com/intelligence/php-cve-2026-115560-faq/ (2026-11-20/php-8-5-13-release-fpm-request-smuggling-session-flaws)

Unreadable this fire (the snapshot keeps the last good read; open one by hand only when its entry's exploitation or fix status rests on it): https://security-advisory.acronis.com/advisories/SEC-12645 (script shell)

Re-rendered (almost no line matches the last read: a new layout or reader, re-seeded, not compared; open one by hand only when its entry's fix or exploitation status rests on it): https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/dsa-2026-12-01/ (2026-08-28/claroty-danfoss-ak-sm-800a-code-of-the-day-rce, 2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack); https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/dsa-2026-12-02/ (2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack)

3 GitHub advisories came back without the API record their snapshot carries: not compared this fire, their last full snapshots stand. Nothing to open.

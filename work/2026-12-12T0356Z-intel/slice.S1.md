# Your mission (S1)

Which vulnerabilities entered *confirmed* in-the-wild exploitation in-window? Which new flaws carry the imminent-exploitation profile (pre-auth RCE on an exposed edge class plus a public PoC plus verified scanning, or mechanics that force the timeline)? A flaw the regular patch cycle handles is a one-line drop. For every scheduled multi-product release in the window (Patch Tuesday, Oracle, SAP, Adobe, Fortinet, Ivanti, Cisco bundles, a CERT's multi-product bundle), which CVEs are exploited, publicly disclosed, or pre-auth network-reachable at CVSS ≥ 9.0? Each returns as an item or with a one-line drop reason, read from the vendor's own structured table (risk matrix, CSAF, update guide: for Microsoft one `msrc triage <YYYY-Mon>` prints every row at this bar, v4.115, and for Oracle one `oracle triage <YYYY-Mon>`, v4.117). Did a vendor or CERT revise an advisory a recent entry cites, or one behind an entry that still marks a CVE no-patch (replaced hotfix, new exploitation status, incomplete fix)? The revision watch at the end of your slice answers it mechanically: every cited advisory that changed since an earlier fire read it, with the lines the publisher added. Each one that moves what a defender does is an `update-of` item. Watchlisted products (the definition's § Organization watchlist duties). Shape: exploitation ground truth first (KEV, EUVD), then advisories and exploit research. Every candidate CVE pivots to the vendor advisory for component, prerequisites, affected and fixed versions, exploitation status with the named cluster, and passages.

# Slice S1 — 43 records (window 26 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row). An item marked `[covered? <term> → <entry>]` names a story that in-window entry carries: open it only when its title promises a development the entry lacks (`coverage_lookup.py check` prints the entry), and when the term is a false match, triage it as new. A mark reading `<CVE> (older entry)` names an entry outside the coverage window that carries the CVE: news on it is most likely a development, an update record on that entry when it clears PD-11.

## advisories-ncsc-nl — NCSC-NL — Security Advisories [essential/active, essential, lookback 26 h, rss, rel A]
url https://advisories.ncsc.nl/rss/advisories
probe: new, 4 unseen in-window item(s)
  - 2026-12-11 NCSC-2026-0565 [1.00] [M/H] Kwetsbaarheden verholpen in GitLab Enterprise Edition door GitLab <https://advisories.ncsc.nl/advisory?id=NCSC-2026-0565>
  - 2026-12-11 NCSC-2026-0564 [1.00] [M/H] Kwetsbaarheden verholpen in N-able N-central <https://advisories.ncsc.nl/advisory?id=NCSC-2026-0564>
  - 2026-12-11 NCSC-2026-0563 [1.00] [M/H] Kwetsbaarheden verholpen in SolarWinds Web Help Desk <https://advisories.ncsc.nl/advisory?id=NCSC-2026-0563>
  - 2026-12-11 NCSC-2026-0562 [1.00] [M/H] Kwetsbaarheden verholpen in Microsoft Windows componenten <https://advisories.ncsc.nl/advisory?id=NCSC-2026-0562>
notes …orking read. | 2026-12-05 v4.67: `extract https://advisories.ncsc.nl/advisory?id=<id>` reads the advisory through its CSAF and caches it under that URL; `ncsc-nl csaf <id>` caches the same text there.

## anssi-fr — ANSSI / CERT-FR [essential/active, essential, lookback 26 h, api, rel A]
url https://www.cert.ssi.gouv.fr/ · feed https://www.cert.ssi.gouv.fr/feed/
probe: new, 15 unseen in-window item(s)
  - 2026-12-11 Multiples vulnérabilités dans le noyau Linux de Debian (11 décembre 2026) <https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1725/>
  - 2026-12-11 Multiples vulnérabilités dans le noyau Linux d'Ubuntu (11 décembre 2026) <https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1733/> [covered? ubuntu → 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root]
  - 2026-12-11 Multiples vulnérabilités dans Microsoft Windows (11 décembre 2026) <https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1731/>
  - 2026-12-11 Multiples vulnérabilités dans Siemens Desigo CC (11 décembre 2026) <https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1723/>
  - 2026-12-11 Multiples vulnérabilités dans les produits Microsoft (11 décembre 2026) <https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1732/>
  - 2026-12-11 Multiples vulnérabilités dans Samba (11 décembre 2026) <https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1727/>
  - 2026-12-11 Multiples vulnérabilités dans les produits IBM (11 décembre 2026) <https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1736/>
  - 2026-12-11 Vulnérabilité dans Microsoft Windows (11 décembre 2026) <https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1722/>
  - 2026-12-11 Multiples vulnérabilités dans PostgreSQL (11 décembre 2026) <https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1728/>
  - 2026-12-11 Multiples vulnérabilités dans le noyau Linux de Red Hat (11 décembre 2026) <https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1735/>
  - 2026-12-11 Multiples vulnérabilités dans le noyau Linux de Debian LTS (11 décembre 2026) <https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1726/>
  - 2026-12-11 Multiples vulnérabilités dans le noyau Linux de SUSE (11 décembre 2026) <https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1734/>
  - … 3 more: `python3 tools/plan_sweep.py <run-id> --items anssi-fr`
notes …record every fire instead of waiting for rotation (40 dated items, newest 2026-12-01). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## bsi-de — BSI Germany — CERT-Bund WID [essential/active, essential, lookback 26 h, rss, rel A]
url https://wid.cert-bund.de/content/public/securityAdvisory/rss · recipe `bsi-rss --hours 48 --feed`, probed as `bsi-rss --hours 48 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 39 unseen in-window item(s)
  - 2026-12-11 [UPDATE] [kritisch] Microsoft Windows und Windows Server: Mehrere Schwachstellen (WID-SEC-2026-3892) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-3892>
  - 2026-12-11 [NEU] [hoch] Apache Tika: Mehrere Schwachstellen (WID-SEC-2026-5237) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5237>
  - 2026-12-11 [UPDATE] [kritisch] Microsoft Developer Tools: Mehrere Schwachstellen (WID-SEC-2026-5090) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5090>
  - 2026-12-11 [NEU] [mittel] Red Hat Enterprise Linux (gdm): Schwachstelle ermöglicht Erlangen von Administratorrechten (WID-SEC-2026-5196) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5196>
  - 2026-12-11 [NEU] [mittel] vllm: Mehrere Schwachstellen (WID-SEC-2026-5236) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5236>
  - 2026-12-11 [NEU] [mittel] Linux Kernel: Schwachstelle ermöglicht nicht spezifizierten Angriff (WID-SEC-2026-5235) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5235>
  - 2026-12-11 [NEU] [hoch] Bruno: Schwachstelle ermöglicht Offenlegung von Informationen (WID-SEC-2026-5234) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5234>
  - 2026-12-11 [NEU] [mittel] MLflow: Mehrere Schwachstellen ermöglichen Codeausführung (WID-SEC-2026-5233) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5233>
  - 2026-12-11 [NEU] [UNGEPATCHT] [hoch] Wazuh: Schwachstelle ermöglicht Manipulation von Dateien (WID-SEC-2026-5232) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5232>
  - 2026-12-11 [NEU] [hoch] Gradle: Mehrere Schwachstellen ermöglichen Ausführen von beliebigem Programmcode mit Benutzerrechten (WID-SEC-2026-5231) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5231>
  - 2026-12-11 [NEU] [hoch] F5 F5OS: Schwachstelle ermöglicht Denial of Service (WID-SEC-2026-5230) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5230>
  - 2026-12-11 [NEU] [mittel] PJSIP: Mehrere Schwachstellen ermöglichen Denial of Service (WID-SEC-2026-5229) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5229>
  - … 27 more: `python3 tools/plan_sweep.py <run-id> --items bsi-de`
notes …ortal URL>` reads a WID-SEC advisory through its CSAF (notes, products, CVEs, references, revision history) and caches it under the portal URL entries cite; `bsi-csaf <id>` caches the same text there.

## cert-eu — CERT-EU [essential/active, essential, lookback 26 h, api, rel A]
url https://cert.europa.eu/publications/security-advisories · feed https://cert.europa.eu/publications/security-advisories-rss
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-10

## cert-pl — CERT Polska / NASK [essential/active, essential, lookback 26 h, rss, rel A]
url https://cert.pl/en/news/ · feed https://cert.pl/en/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-11 Vulnerabilities in CAPEv2 software <https://cert.pl/en/posts/2026/12/CVE-2026-132225/>
notes … the feed for discovery. | 2026-09-29: fetch_method webfetch -> rss: rss_url is set and the 2026-08-05 note prefers the feed because /en/posts/ returns 403. (2026-09-29 operator-directed setup review)

## cisa-advisories — CISA Cybersecurity Advisories [essential/active, essential, lookback 26 h, bridge, rel A]
url https://www.cisa.gov/news-events/cybersecurity-advisories · feed https://www.cisa.gov/cybersecurity-advisories/all.xml · recipe `cisa csaf-recent 10`
probe: new, 1 unseen in-window item(s)
  - 2026-12-11 CISA Adds One Known Exploited Vulnerability to Catalog <https://www.cisa.gov/news-events/alerts/2026/12/11/cisa-adds-one-known-exploited-vulnerability-catalog>
notes …02 it carries the 2026-11-30 agentic-framework alert and the KEV-addition alerts, so no separate alerts feed is needed. The direct read works again, and the probe swept it as quiet in the 13:25Z fire.

## cisa-kev — CISA Known Exploited Vulnerabilities Catalog [essential/active, essential, lookback 26 h, api, rel A]
url https://www.cisa.gov/known-exploited-vulnerabilities-catalog
notes ….08.18 and the four 2026-08-18 additions; the feed path works when every cisa.gov HTML path 403s. | 2026-09-30 (v4.18): KEV stays on `cisa-kev`, which reads in-container with no reader. CLAUDE.md now allows WebFetch on cisa.gov pages that have no structured recipe (news, alerts, directives), so the older 'Do NOT call WebFetch on cisa.gov' line applies to the KEV feed only. (2026-09-30T0634Z-audit)

## enisa-euvd — ENISA EU Vulnerability Database (EUVD) [essential/active, essential, lookback 26 h, api, rel A]
url https://euvd.enisa.europa.eu/ · recipe `enisa-euvd window --hours 48`
notes …ads the window itself with `fetch_source.py enisa-euvd window --hours <window>` (the search API paged, every record at 9.0+ published in the window plus the exploited listing's updates, compact rows) and closes slice.S1.md with it, CVEs already in cves_seen folded. The `recent` listings return eight rows each and are a spot check only. Drill a row through the vendor advisory its record references.

## ncsc-ch-security-hub — NCSC Switzerland — Cyber Security Hub (CSH) / GovCERT.ch [essential/active, essential, lookback 26 h, api, rel A]
url https://security-hub.ncsc.admin.ch/#/dashboard · recipe `ncsc-csh recent 1 --json`, probed as `ncsc-csh recent 60 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 4 unseen in-window item(s)
  - 2026-12-11 [Advisory] Cirrus Link Solutions MQTT Modules: Critical Vulnerabilities <https://security-hub.ncsc.admin.ch/#/posts/13360>
  - 2026-12-11 [Advisory] Apache HTTP Server: Unauthenticated RCE via HTTP/2 (CVE-2026-137827, CVE-2026-130807) <https://security-hub.ncsc.admin.ch/#/posts/13359>
  - 2026-12-11 [Advisory] Apache HTTP Server: Multiple Vulnerabilities Including Critical RCE <https://security-hub.ncsc.admin.ch/#/posts/13358>
  - 2026-12-11 [Advisory] Craft CMS: Unauthenticated SQL Injection via GraphQL (CVE-2026-149920) <https://security-hub.ncsc.admin.ch/#/posts/13357>
notes …nd `--feed` the dashboard listing in feed shape, which the planner probes (a revised post counts from its revision). Cited posts are living pages: the revision watch reads each through its API record.

## ncsc-uk — NCSC UK [essential/active, essential, lookback 26 h, bridge, rel A]
url https://www.ncsc.gov.uk/section/keep-up-to-date/reports-advisories · feed https://www.ncsc.gov.uk/api/1/services/v1/all-rss-feed.xml
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-09

## watchtowr — watchTowr Labs [essential/active, essential, lookback 26 h, rss, rel B]
url https://labs.watchtowr.com/ · feed https://labs.watchtowr.com/rss/
probe: quiet, 0 unseen in-window item(s) — newest item 2026-11-05
notes …hTowr now publishes vulnerability FAQs under https://watchtowr.com/intelligence/ (the PHP2Shell FAQ is there and `extract` reads it); the labs RSS feed does not carry them, so the feed under-collects.

## fortinet-psirt — Fortinet FortiGuard PSIRT advisories [essential/active, essential, lookback 26 h, rss, rel A]
url https://www.fortiguard.com/psirt · feed https://filestore.fortinet.com/fortiguard/rss/ir.xml
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-10

## msrc-update-guide — Microsoft Security Response Center, Security Update Guide [essential/active, essential, lookback 26 h, api, rel A]
url https://msrc.microsoft.com/update-guide · recipe `msrc recent 10`, probed as `msrc recent 60 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 3 unseen in-window item(s), 1 already cited
  - 2026-12-11 CVE-2026-126522 Azure CLI Remote Code Execution Vulnerability (CVSS 7.8) (revised: Information published.) <https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-126522>
  - 2026-12-11 CVE-2026-125590 Azure CLI Remote Code Execution Vulnerability (CVSS 7.8) (revised: Information published.) <https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-125590>
  - 2026-12-11 CVE-2026-122187 Microsoft QUIC Spoofing Vulnerability (CVSS 7.4) (revised: Information published.) <https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-122187>
notes … every row of its seven-day window and ranks those rows first, so the twelve the slice shows on a Patch Tuesday (about 1,100 rows) lead with the zero-day. Never `msrc cvrf` for a triage (about 40 MB).

## paloalto-psirt — Palo Alto Networks Security Advisories [essential/active, essential, lookback 26 h, rss, rel A]
url https://security.paloaltonetworks.com/ · feed https://security.paloaltonetworks.com/rss.xml
probe: new, 1 unseen in-window item(s), 1 already cited
  - 2026-12-11 CVE-2026-0343 PAN-OS: Authenticated Remote Code Execution (RCE) (Severity: MEDIUM) <https://security.paloaltonetworks.com/CVE-2026-0343>
notes …28 (S1): https://security.paloaltonetworks.com/json/CVE-<id> returns the advisory as CVE JSON with `exploits`, CVSS 4.0 metrics and a timestamped timeline; extract of the HTML page drops the Timeline.

## censys-blog — Censys Research [standard/active, new, lookback 26 h, rss, rel B]
url https://censys.com/resources/blog/ · feed https://censys.com/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-11 TURNTAG by the Numbers: Internet Scan Data Versus Attacker Logs <https://censys.com/blog/turntag-by-the-numbers-internet-scan-data-versus-attacker-logs/> [covered? turntag → 2026-12-10/dragos-turntag-struvite-altered-values-on-about-300-internet]
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## chrome-releases — Chrome Releases (Security Updates) [standard/active, new, lookback 26 h, rss, rel A]
url https://chromereleases.googleblog.com/ · feed https://feeds.feedburner.com/GoogleChromeReleases · recipe `extract https://chromereleases.googleblog.com/search/label/Stable%20updates`
probe: new, 2 unseen in-window item(s)
  - 2026-12-11 Chrome Dev for Desktop Update <https://chromereleases.googleblog.com/2026/12/chrome-dev-for-desktop-update_01721421230.html>
  - 2026-12-11 Chrome Dev for Android Update <https://chromereleases.googleblog.com/2026/12/chrome-dev-for-android-update_01544846799.html>
notes …m/2026/11/stable-channel-update-for-desktop.html) reads the full release notes. | 2026-11-23 run (2026-11-23T0355Z-intel): the post feed 302s: use the feedburner feed plus a raw url fetch on the post.

## github-advisory — GitHub Advisory Database [standard/active, new, lookback 26 h, bridge, rel B]
url https://github.com/advisories · recipe `ghsa 100 --feed`, probed as `ghsa 100 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 4 unseen in-window item(s)
  - 2026-12-12 Convex-dev/auth: Account takeover via verification-code brute force (npm:@convex-dev/auth) <https://github.com/advisories/GHSA-hmvv-g278-4x95>
  - 2026-12-11 Microsoft Security Advisory CVE-2026-135352 - Microsoft QUIC Remote Code Execution Vulnerability (NuGet:Microsoft.NETCore.App.Runtime.win-arm64) <https://github.com/advisories/GHSA-xgmw-vgg5-rr4v>
  - 2026-12-11 MsQuic use-after-free in NEWCONNECTIONID processing allows remote code execution (NuGet:microsoft.native.quic.msquic.openssl) <https://github.com/advisories/GHSA-4jrm-58g5-fxfv>
  - 2026-12-11 CircleCI MCP Server: Remote transport serves to unauthenticated non-browser clients when request auth is disabled (Host/Origin bypass) (npm:@circleci/mcp-server-circleci) <https://github.com/advisories/GHSA-xv5j-cwgj-22r4>
notes …ge, summary). S1 read this record by hand in every fire of 2026-12-04 to 12-07, up to 100 records with their full descriptions. `ghsa 100 --days N` prints the lines, `--severity high` widens the read.

## morphisec — Morphisec Labs [standard/active, new, lookback 26 h, rss, rel C]
url https://www.morphisec.com/blog/ · feed https://www.morphisec.com/blog/?feed=rss2
probe: new, 1 unseen in-window item(s)
  - 2026-12-11 Your AI Infrastructure Could Be Compromised. Would Your Monitoring Even Know? <https://www.morphisec.com/blog/your-ai-infrastructure-could-be-compromised-would-your-monitoring-even-know/>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## onapsis — Onapsis Research Labs [standard/active, new, lookback 26 h, rss, rel B]
url https://onapsis.com/blog · feed https://onapsis.com/feed/
probe: new, 7 unseen in-window item(s)
  - 2026-12-11 Navigating November’s Historic SAP Security Patch Day <https://onapsis.com/resources/podcasts/navigating-novembers-historic-sap-security-patch-day-2/>
  - 2026-12-11 Days to Zero: How Ransomware and Accelerated Exploitation are Reshaping SAP Security <https://onapsis.com/resources/podcasts/days-to-zero-how-ransomware-and-accelerated-exploitation-are-reshaping-sap-security-2/>
  - 2026-12-11 Architecting What’s Next: Cloud Transformation, Agentic AI Security, and Cyber Resilience <https://onapsis.com/resources/podcasts/architecting-whats-next-cloud-transformation-agentic-ai-security-and-cyber-resilience/>
  - 2026-12-11 Onapsis Research Labs Threat Advisory: Unpacking the SAPMAP Exploitation Toolkit with Latest Threat Insights and Protection Guidance <https://onapsis.com/resources/podcasts/onapsis-research-labs-threat-advisory-unpacking-the-sapmap-exploitation-toolkit-with-latest-threat-insights-and-protection-guidance/>
  - 2026-12-11 Understanding September Patch Day and the Critical Vulnerabilities Patched <https://onapsis.com/resources/podcasts/understanding-september-patch-day-and-the-critical-vulnerabilities-patched/>
  - 2026-12-11 Hacking & Defending SAP Live – Beyond the Perimeter: Managing the Expanded Attack Surface of SAP Cloud Migrations <https://onapsis.com/resources/podcasts/hacking-defending-sap-live-beyond-the-perimeter-managing-the-expanded-attack-surface-of-sap-cloud-migrations/>
  - 2026-12-11 The Hidden Risks of AI-Generated SAP Custom Code <https://onapsis.com/resources/podcasts/the-hidden-risks-of-ai-generated-sap-custom-code/>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## pwn-ai — PWN.AI (Nigusu Kasahun) [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://pwn.ai/blog/ · recipe `sitemap https://pwn.ai/sitemap.xml --prefix https://pwn.ai/blog/`
probe: new, 9 unseen in-window item(s), 1 already cited — an earlier fire's probe listed every unseen page: each lastmod moved on an old page, a revision or a re-save, so open one only where a revision would matter (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-12 imagemagick from arbitrary file read to rce in every policy zeroday <https://pwn.ai/blog/imagemagick-from-arbitrary-file-read-to-rce-in-every-policy-zeroday> [listed before: its lastmod moved, not a new post]
  - 2026-12-12 pwnescape <https://pwn.ai/blog/pwnescape> [listed before: its lastmod moved, not a new post]
  - 2026-12-12 kvmescape <https://pwn.ai/blog/kvmescape> [listed before: its lastmod moved, not a new post]
  - 2026-12-12 firecracker escape <https://pwn.ai/blog/firecracker-escape> [listed before: its lastmod moved, not a new post]
  - 2026-12-11 chrome escape <https://pwn.ai/blog/chrome-escape> [listed before: its lastmod moved, not a new post]
  - 2026-12-11 select your own origin spoofing chrome s address bar with native ui <https://pwn.ai/blog/select-your-own-origin-spoofing-chrome-s-address-bar-with-native-ui> [listed before: its lastmod moved, not a new post]
  - 2026-12-11 click2shell <https://pwn.ai/blog/click2shell> [listed before: its lastmod moved, not a new post]
  - 2026-12-11 cve 2025 54322 zeroday unauthenticated root rce affecting 70 000 hosts <https://pwn.ai/blog/cve-2025-54322-zeroday-unauthenticated-root-rce-affecting-70-000-hosts> [listed before: its lastmod moved, not a new post]
  - 2026-12-11 the search for agi through security and novelity <https://pwn.ai/blog/the-search-for-agi-through-security-and-novelity> [listed before: its lastmod moved, not a new post]
notes …e health check reads it inside the container (extract+direct), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## rapid7-research — Rapid7 Research [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.rapid7.com/blog/ · feed https://www.rapid7.com/rss.xml · recipe `url --direct https://www.rapid7.com/blog/rss/`
probe: new, 3 unseen in-window item(s)
  - 2026-12-11 Exploit-Agnostic WebShell Detections: How Rapid7 Caught NemesIIS (CVE-2026-142748) on Day Zero <https://www.rapid7.com/blog/post/ra-exploit-agnostic-webshell-detections-how-rapid7-caught-nemesiis-cve-2026-142748-on-day-zero> [covered? CVE-2026-142748 → 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net]
  - 2026-12-11 2027 Cybersecurity Predictions: AI, Attackers, and Exposure <https://www.rapid7.com/blog/post/it-2027-cybersecurity-predictions-ai-attackers-exposure>
  - 2026-12-11 Post-quantum Readiness Starts With Visibility: What Rapid7 Vulnerability Management Can Already Show You <https://www.rapid7.com/blog/post/post-quantum-readiness-starts-with-visibility-what-rapid7-vulnerability-management-can-already-show-you>
notes … through it. | 2026-12-01: the CVE-2026-125958 disclosure (2026-11-30) reads with `extract` and is the source of an update record on 2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline.

## socket-dev-blog — Socket Security (socket.dev blog) [standard/active, new, lookback 26 h, rss, rel B]
url https://socket.dev/blog · feed https://socket.dev/api/blog/feed.atom
probe: new, 1 unseen in-window item(s)
  - 2026-12-11 Zotero MCP Server Compromise Delivers Malfunctioning Windows and macOS Malware <https://socket.dev/blog/zotero-mcp-compromise?utm_medium=feed>
notes … (S4): `extract https://socket.dev/blog/litellm-attack-timeline` returns only the first paragraph (852 chars, article body is client-rendered); WebFetch read the full post. Recipe note for the record.

## tenable-research — Tenable Research [standard/active, new, lookback 26 h, rss, rel B]
url https://www.tenable.com/blog · feed https://feeds.feedburner.com/tenable/qaXL
probe: new, 1 unseen in-window item(s)
  - 2026-12-11 How critical infrastructure organizations can withstand, contain, and recover from AI-based threats <https://www.tenable.com/blog/securing-critical-infrastructure-agentic-ai-otcc-nist-cisa>
notes …with zero static post links, but the shell itself advertises the real feed: rss_url set to https://feeds.feedburner.com/tenable/qaXL (verified: 10 full-body dated items). fetch_method switched to rss.

## yeswehack — YesWeHack — Vulnerability Intelligence [standard/candidate, new, lookback 26 h, rss, rel B]
url https://www.yeswehack.com/blog · feed https://www.yeswehack.com/feed
probe: new, 1 unseen in-window item(s)
  - 2026-12-11 Pwn for Fun: Path traversal bypass in the path-sanitizer npm package <https://www.yeswehack.com/en/blog/pwn-for-fun-npm-path-sanitizer>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## tp-link-omada-psirt — TP-Link / Omada Networks PSIRT [standard/candidate, new, lookback 26 h, bridge, rel A]
url https://support.omadanetworks.com/en/bulletin/?bulletinsResourceTypeIdList=1111 · recipe `enisa-euvd vendor TP-Link --days 7 --feed`, probed as `enisa-euvd vendor TP-Link --days 7 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 1 unseen in-window item(s)
  - 2026-12-11 TP-Link Systems Inc.: TP-Link Systems Inc. Archer AX73 v1 · 1 CVE(s) CVE-2026-115945 · max 8.5 <https://www.tp-link.com/us/support/download/archer-ax73/v1/#Firmware>
notes …days, one item per advisory they cite (health_cmd). EUVD carries a CNA's records within hours of the advisory and at any score, where the S1 EUVD window stops at 9.0. Read the advisory the item links.

## citrix-netscaler-security-bulletins — Citrix / Cloud Software Group, NetScaler security bulletins and Security Updates blog [standard/active, new, lookback 26 h, rss, rel A]
url https://community.citrix.com/techzone-blogs/110_security-updates/ · feed https://community.citrix.com/rss/3-citrix-tech-zone-blogs.xml/
probe: new, 1 unseen in-window item(s)
  - 2026-12-11 NetScaler WAF Signatures Update v191 <https://community.citrix.com/techzone-blogs/110_security-updates/netscaler-waf-signatures-update-v191-r1671/> [covered? netscaler → 2026-12-11/plume-castle-flashhill-bootkit-on-netscaler-and-coldstart]
notes …ll post text. | 2026-11-13 run: `url --direct https://support.citrix.com/external/article/CTX<id>` returns the server-rendered bulletin; the per-CVE table is only in the jina text of the kbsearch URL.

## atlassian-security-advisories — Atlassian Security Advisories & Bulletins (Data Center / Server products) [standard/active, new, lookback 26 h, bridge, rel A]
url https://confluence.atlassian.com/security/security-advisories-bulletins-1236937381.html · feed https://jira.atlassian.com/sr/jira.issueviews:searchrequest-rss/temp/SearchRequest.xml?jqlQuery=labels%3Dsecurity+order+by+created+desc&tempMax=50
probe: new, 1 unseen in-window item(s)
  - 2026-12-12 [BAM-26717] Improper Authorization org.apache.struts:struts2-core Dependency in Bamboo Data Center <https://jira.atlassian.com/browse/BAM-26717>
notes …c Jira as RSS, the security-labelled issues newest first (one ticket per product and flaw, with its CVE and fixed versions, the tickets the monthly bulletin collects). Cite the bulletin or the ticket.

## cccs-alerts — Canadian Centre for Cyber Security, alerts and advisories feed [standard/active, new, lookback 26 h, rss, rel A]
url https://www.cyber.gc.ca/en/alerts-advisories · feed https://www.cyber.gc.ca/api/cccs/atom/v1/get?feed=alerts_advisories&lang=en
probe: new, 2 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items cccs-alerts` lists them)
  - 2026-12-11 PostgreSQL security advisory (AV26-1262) <https://cyber.gc.ca/en/alerts-advisories/postgresql-security-advisory-av26-1262>
  - 2026-12-11 MongoDB security advisory (AV26-1261) <https://cyber.gc.ca/en/alerts-advisories/mongodb-security-advisory-av26-1261>
notes …raw HTML with the text inside. | 2026-10-09 (2026-10-09T0255Z-intel): promoted candidate to active: cited by published entries from the promotion-due count in the state digest (sources.promotion_due).

## drupal-security — Drupal Security Team [standard/active, new, lookback 26 h, rss, rel A]
url https://www.drupal.org/security · feed https://www.drupal.org/security/all/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-11 Drupal 10 is end-of-life - PSA-2026-12-11 <https://www.drupal.org/psa-2026-12-11>
notes …e to every in-container transport; the RSS feed https://www.drupal.org/security/all/rss.xml carries the risk line (score, exploit rating, affected versions, CVE) for each SA and is the working recipe.

## xerox-security-bulletins — Xerox Security Bulletins (Xerox Security Content) [standard/candidate, new, lookback 26 h, bridge, rel A]
url https://security.business.xerox.com/en-us/documents/bulletins/ · feed https://security.business.xerox.com/en-us/documents/bulletins/feed
probe: new, 2 unseen in-window item(s)
  - 2026-12-11 Xerox Security Bulletin XRX26-023 for Microsoft IIS and ASP.NET Vulnerabilities – NemesIIS <https://security.business.xerox.com/wp-content/uploads/2026/12/Xerox-Security-Bulletin-XRX26-023-for-Microsoft-IIS-and-ASP.NET-Vulnerabilities-NemesIIS.pdf> [covered? microsoft iis → 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw; xerox → 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november]
  - 2026-12-11 Xerox Security Bulletin XRX26-024 for FreeFlow Print Server v2 – Windows® 10 LTSC – October 2026 Security Patch <https://security.business.xerox.com/wp-content/uploads/2026/12/Xerox-Security-Bulletin-XRX26-024-for-FreeFlow-Print-Server-v2-Windows®-10-LTSC-October-2026-Security-Patch.pdf> [covered? xerox → 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november]
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-12-01). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## aws-security-bulletins — AWS Security Bulletins [standard/active, new, lookback 26 h, rss, rel A]
url https://aws.amazon.com/security/security-bulletins/ · feed https://aws.amazon.com/security/security-bulletins/feed/
probe: new, 3 unseen in-window item(s)
  - 2026-12-11 CVE-2026-150127 - Resource exhaustion via crafted QUIC frames in s2n-quic <https://aws.amazon.com/security/security-bulletins/rss/2026-214-aws/>
  - 2026-12-11 CVE-2026-149916 - Potential denial of service after a key update or retry in s2n-quic FIPS builds <https://aws.amazon.com/security/security-bulletins/rss/2026-213-aws/>
  - 2026-12-11 Microsoft Issues: CVE-2026-142748, CVE-2026-145705, and CVE-2026-105519 <https://aws.amazon.com/security/security-bulletins/rss/2026-212-aws/> [covered? CVE-2026-105519 → 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw; CVE-2026-142748 → 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net]
notes …open items. Candidate: promote to active after 3 contributing runs. | 2026-11-24 intel fire (v4.25): promoted candidate to active: cited by 3 or more distinct runs (state digest sources.promotion_due)

## oss-security — oss-security mailing list (openwall.com) [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.openwall.com/lists/oss-security/ · feed https://seclists.org/rss/oss-sec.rss
probe: new, 15 unseen in-window item(s) · the feed reaches back only to 2026-12-11T18:43Z: read the listing for what the source published between the lookback start and then
  - 2026-12-11 Xen Security Advisory 551 v1 (CVE-2026-142568) - x86/pv: NULL cpu_policy pointer dereference during emulation <https://seclists.org/oss-sec/2026/q4/1127>
  - 2026-12-11 Xen Security Advisory 550 v1 (CVE-2026-142567) - x86: Compat XENMEM_increase_reservation can hit BUG() <https://seclists.org/oss-sec/2026/q4/1126>
  - 2026-12-11 Xen Security Advisory 549 v1 (CVE-2026-142566) - x86: HVM guest emulated MMIO access may crash Xen <https://seclists.org/oss-sec/2026/q4/1125>
  - 2026-12-11 MapServer 8.6.7 security release <https://seclists.org/oss-sec/2026/q4/1124>
  - 2026-12-11 CPython: [CVE-2026-147483] http.client accepts responses with conflicting Content-Lengths, enabling response splitting <https://seclists.org/oss-sec/2026/q4/1123>
  - 2026-12-11 CVE-2026-105940: Apache StreamPipes: Deserialization of untrusted data in the OAuth login cookie <https://seclists.org/oss-sec/2026/q4/1122>
  - 2026-12-11 CVE-2026-104987: Apache StreamPipes: Improper neutralization of column and filter identifiers in data explorer queries <https://seclists.org/oss-sec/2026/q4/1121>
  - 2026-12-11 CVE-2026-103874: Apache StreamPipes: Missing Authorization vulnerability in the pipeline element REST API <https://seclists.org/oss-sec/2026/q4/1120>
  - 2026-12-11 CVE-2026-103240: Apache StreamPipes: Missing pipeline privilege check in compact adapter creation <https://seclists.org/oss-sec/2026/q4/1119>
  - 2026-12-11 CVE-2026-102482: Apache StreamPipes: OAuth login does not check for conflicts with existing accounts <https://seclists.org/oss-sec/2026/q4/1118>
  - 2026-12-11 CVE-2026-101297: Apache StreamPipes: Privilege escalation via role and privilege management endpoints <https://seclists.org/oss-sec/2026/q4/1117>
  - 2026-12-11 CVE-2026-63049: Apache StreamPipes: Missing object-level authorization for Data Lake measurement writes <https://seclists.org/oss-sec/2026/q4/1116>
  - … 3 more: `python3 tools/plan_sweep.py <run-id> --items oss-security`
notes …s about a day or less, so the probe marks it partial when it falls short: read the openwall day index for the rest. Cite the openwall or seclists message URL. | 2026-12-03 (platform review): the month index https://www.openwall.com/lists/oss-security/<YYYY>/<MM>/ reads cleanly with extract and lists every post of the month (from the demoted duplicate openwall-oss-security, 2026-12-02T2049Z-intel).

## picus-security-blog — Picus Security Blog [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.picussecurity.com/resource/blog · recipe `sitemap https://www.picussecurity.com/sitemap.xml --prefix https://www.picussecurity.com/resource/blog/`
probe: new, 1 unseen in-window item(s) — an earlier fire's probe listed every unseen page: each lastmod moved on an old page, a revision or a re-save, so open one only where a revision would matter (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-11 cve 2026 142748 nemesiis asp net unauthenticated rce explained <https://www.picussecurity.com/resource/blog/cve-2026-142748-nemesiis-asp-net-unauthenticated-rce-explained> [covered? CVE-2026-142748 → 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net] [listed before: its lastmod moved, not a new post]
notes …urce` lists the posts. | 2026-12-02 (platform review, v4.40): health_cmd is a sitemap scoped to the publication path, so plan_sweep probes this feedless source and source_health reads the same listing

## cis-msisac-advisories — Center for Internet Security (MS-ISAC) Cybersecurity Advisories [standard/candidate, new, lookback 26 h, rss, rel B]
url https://www.cisecurity.org/advisory · feed https://www.cisecurity.org/feed/advisories
probe: new, 1 unseen in-window item(s)
  - 2026-12-11 A Vulnerability in Palo Alto Networks PAN-OS Could Allow for Denial of Service <https://www.cisecurity.org/advisory/a-vulnerability-in-palo-alto-networks-pan-os-could-allow-for-denial-of-service_2026-156> [covered? palo alto networks pan os → 2026-12-10/cve-2026-0342-palo-alto-networks-pan-os-saml-signature-flaw]
notes …l) and gives a dated cross-vendor release calendar that doubles as a scheduled-release check for S1. An aggregator of vendor advisories, so reliability B and each item traces to the vendor's own page.

## broadcom-vmware-security-advisories — Broadcom security advisories (VMware VMSA, Tanzu, Symantec, CA enterprise software) [standard/active, new, lookback 29 h, api, rel A]
url https://support.broadcom.com/web/ecx/security-advisory?segment=VC · recipe `broadcom 20 --feed`, probed as `broadcom 20 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 1 unseen in-window item(s), 1 already cited, 1 whose every CVE an entry covers, 1 triaged and dropped by an earlier fire (`--items broadcom-vmware-security-advisories` lists them)
  - 2026-12-10 Enterprise Security Group Security Advisory for NemesIIS and IIS2Bleed (Critical, 0 CVEs, revised 2026-12-10, first published 2026-12-09) <https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39932>
notes … `extract`. Symantec's and some IMS ones redirect to a Broadcom sign-in (2026-12-03: 39897, 39845, 39632): the listing line is the lead, the CVE's EUVD record or the product's KB article the citation.

## ubuntu-usn — Ubuntu Security Notices (Canonical) [standard/active, new, lookback 26 h, rss, rel A]
url https://ubuntu.com/security/notices · feed https://ubuntu.com/security/notices/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-11 USN-9787-1: GCC vulnerability <https://ubuntu.com/security/notices/USN-9787-1>
notes …y/CVE-<id> lists fixed builds per release and reads with `extract`. | 2026-11-24 intel fire (v4.25): promoted candidate to active: cited by 3 or more distinct runs (state digest sources.promotion_due)

## nsm-no — Nasjonal sikkerhetsmyndighet (NSM, Norway) [standard/candidate, new, lookback 26 h, rss, rel A]
url https://nsm.no/aktuelt/ · feed https://nsm.no/rss/alle-oppdateringer-fra-nsm/
probe: new, 1 unseen in-window item(s)
  - 2026-12-11 Kritiske sårbarheter i tre systemer <https://nsm.no/fagomrader/digital-sikkerhet/digital-hendelseshandtering/varsler-fra-nsm/kritiske-sarbarheter-i-tre-systemer>
notes … Norwegian national security authority; its 2026-11-20 post on the Azure API Management exploitation is the primary of a published entry. Feed verified; pages read with extract (Norwegian, translate).

## debian-security-tracker — Debian Security Tracker [standard/active, new, lookback 26 h, bridge, rel A]
url https://security-tracker.debian.org/tracker/ · feed https://www.debian.org/security/dsa · recipe `extract https://security-tracker.debian.org/tracker/CVE-2026-99362`
probe: new, 1 unseen in-window item(s)
  - 2026-12-11 DSA-6706-1 libheif - security update <https://lists.debian.org/debian-security-announce/2026/msg00629.html>
notes … per-CVE pages before the record existed. | 2026-12-03 (platform review): the DSA RDF feed lists every Debian security advisory dated, linking the debian-security-announce message. The probe reads it.

## jetbrains-teamcity-blog — JetBrains TeamCity blog (blog.jetbrains.com/teamcity) [standard/active, new, lookback 26 h, rss, rel A]
url https://blog.jetbrains.com/teamcity/ · feed https://blog.jetbrains.com/teamcity/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-11 TeamCity vs. GitHub Actions: Which CI/CD Tool Fits Your Team? <https://blog.jetbrains.com/teamcity/2026/12/teamcity-vs-github-actions/> [covered? teamcity → 2026-12-02/jetbrains-teamcity-on-premises-cve-2026-136858]
notes …ire), then `extract <link>`. | 2026-12-04 (2026-12-04T0355Z-intel): promoted candidate to active, cited by published entries from 4 distinct runs (latest 2026-12-02T2329Z-intel; sources.promotion_due)

## euvd-exploited-vendor-watch — ENISA EUVD vendor watch (exploited edge, file-transfer, remote-access, webmail, print, identity, collaboration and AI-serving products without a feed) [standard/active, new, lookback 26 h, api, rel A]
url https://euvd.enisa.europa.eu/search · recipe `enisa-euvd vendor Progress Software SolarWinds Roundcube Fortra Juniper Networks Barracuda Networks BeyondTrust Commvault Cleo CrushFTP Gladinet SimpleHelp RARLAB CyberArk Nextcloud Moodle Jenkins PaperCut Ubiquiti SmarterTools geoserver Ping Identity Omnissa ownCloud ONLYOFFICE TrueConf Sangoma FreePBX Hikvision Ahsay Kentico BerriAI langflow --days 7 --feed`, probed as `enisa-euvd vendor Progress Software SolarWinds Roundcube Fortra Juniper Networks Barracuda Networks BeyondTrust Commvault Cleo CrushFTP Gladinet SimpleHelp RARLAB CyberArk Nextcloud Moodle Jenkins PaperCut Ubiquiti SmarterTools geoserver Ping Identity Omnissa ownCloud ONLYOFFICE TrueConf Sangoma FreePBX Hikvision Ahsay Kentico BerriAI langflow --days 7 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 1 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items euvd-exploited-vendor-watch` lists them)
  - 2026-12-11 berriai: berriai LiteLLM · 1 CVE(s) CVE-2026-147681 · max 5.3 <https://github.com/BerriAI/litellm/security/advisories/GHSA-wpm4-hgr2-xjwr>
notes …ne-security-advisories), so the earlier remark that Zoho is covered through manageengine-metal no longer holds. Thirty-three vendors read in 14 s and listed 15 advisories for the 7 days to 2026-12-07.

## ccb-belgium — Centre for Cybersecurity Belgium (CCB) [standard/active, rotation, lookback 26 h, bridge, rel A]
url https://ccb.belgium.be/advisories
notes …ct. | 2026-10-25 (S1): `extract https://ccb.belgium.be/advisories` returns only date lines without titles or hrefs; the raw `url` fetch exposes /advisories/<slug> hrefs and each warning page then reads with `extract`. | 2026-12-06 extract and url --direct 403 (Akamai), WebFetch 403; `fetch_source.py url <advisories URL>` without --direct (reader fallback) lists /advisories/<slug> hrefs with dates.

## horizon3-ai — Horizon3.ai (Attack Research / NodeZero) [standard/active, rotation, lookback 26 h, webfetch, rel B]
url https://horizon3.ai/attack-research/ · feed https://horizon3.ai/feed/
probe: failed — feed unreadable: direct=(upstream HTTP 403), the reader was not tried (--no-jina)
  the host refuses or stalls this container: read the listing with `WebFetch` (the record's fetch method, outbound-links template), and each post with `extract` first
notes …nd held none of the five disclosures the listing dated 2026-12-03 and -04 (H3-2026-0093 4HTTP2SHELL, CVE-2026-125812, CVE-2026-21606, CVE-2026-123890, CVE-2026-76268), so it would read quiet while posts go unseen. The listing's own dates move on re-saves (ten posts read 2026-12-03 that Google dates from late October on), so a post's date comes from its page. WebFetch of the listing stays the read.

## msrc-blog — Microsoft Security Response Center (MSRC) [standard/active, rotation, lookback 26 h, bridge, rel A]
url https://www.microsoft.com/en-us/msrc/blog
notes …d 0 bytes in a probe when the jina key pool answered HTTP 402; retry after the pool is refilled or read posts with `extract`. | 2026-12-03 (platform review, v4.64): fetch_method webfetch -> bridge: the health check reads it inside the container (extract+direct), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## enisa-euvd window (read by the planner: do not fetch the listings again)
Triage these lines like probe items: drill a record only when its product and mechanics can clear PD-11(b) (exploited, or pre-auth RCE on an exposed edge class with a public PoC and verified scanning, or mechanics that force the timeline, on a product the constituency runs), through the vendor advisory its record references. A CVE already in cves_seen is covered ground: `coverage_lookup.py check` before treating it as new.
critical (9.0+) published 2026-12-11T00:56 to 2026-12-12T03:56 UTC: 57 record(s), 57 with no CVE in cves_seen, 4 of them already triaged by an earlier fire
  - lxc: 16 records, max 9.4, lxc incus · CVE-2026-150314, CVE-2026-150315, CVE-2026-150319, CVE-2026-150320, CVE-2026-150331, CVE-2026-150333, CVE-2026-150334, CVE-2026-150336, CVE-2026-150337, CVE-2026-150338, CVE-2026-150339, CVE-2026-150340 … 4 more · ref https://github.com/lxc/incus/security/advisories/GHSA-58vc-fxv9-grp7 (a vendor batch: read the vendor's own bulletin, not each record)
  - hestiacp: 5 records, max 9.9, hestiacp · CVE-2026-137009, CVE-2026-84976, CVE-2026-84979, CVE-2026-84981, CVE-2026-84984 · ref https://github.com/hestiacp/hestiacp/security/advisories/GHSA-2xw3-7h62-v4gf (a vendor batch: read the vendor's own bulletin, not each record)
  - EUVD-2026-153821 CVE-2026-127925 9.9 · ? · published 2026-12-11T09:05 · ref https://access.redhat.com/security/cve/CVE-2026-127925 · A flaw was found in the RHACS operator's handling of SecuredCluster resources. A user able to create a SecuredCluster in
  - EUVD-2026-154018 CVE-2026-121844 9.1 · ? · published 2026-12-11T16:37 · ref https://access.redhat.com/errata/RHSA-2026:112792 · A flaw was found in the Quarkus HTTP security component, which is used to protect web applications and services. The iss
  - EUVD-2026-154017 CVE-2026-121840 9.1 · ? · published 2026-12-11T16:37 · ref https://access.redhat.com/errata/RHSA-2026:112792 · A flaw was found in the Quarkus HTTP security component, which is used to manage access controls for web applications. T
  - EUVD-2026-150444 CVE-2026-141783 9.6 · Google Chrome 158.0.8127.107 <158.0.8127.107 · published 2026-12-11T21:31 · ref https://chromereleases.googleblog.com/2026/12/stable-channel-update-for-desktop.html · Use after free in Extensions in Google Chrome prior to 158.0.8127.107 allowed a remote attacker leveraging social engine
  - EUVD-2026-150431 CVE-2026-141782 9.6 · Google Chrome 158.0.8127.107 <158.0.8127.107 · published 2026-12-11T21:31 · ref https://chromereleases.googleblog.com/2026/12/stable-channel-update-for-desktop.html · Use after free in Bluetooth in Google Chrome prior to 158.0.8127.107 allowed a remote attacker to execute arbitrary code
  - EUVD-2026-150449 CVE-2026-141766 9.6 · Google Chrome 158.0.8127.107 <158.0.8127.107 · published 2026-12-11T21:31 · ref https://chromereleases.googleblog.com/2026/12/stable-channel-update-for-desktop.html · Use after free in Network in Google Chrome prior to 158.0.8127.107 allowed a remote attacker to execute arbitrary code o
  - EUVD-2026-154041 CVE-2026-125938 9.9 · SunGrow Logger1000A <LOGGER-SV300.001.00.P065B002 · published 2026-12-11T17:09 · ref https://www.cisa.gov/news-events/ics-advisories/icsa-26-344-04 · In Sungrow Logger1000A, the password recovery mechanism relies on hardcoded cryptographic material and predictable input
  - EUVD-2026-154034 CVE-2026-125937 9.3 · SunGrow Logger1000A <LOGGER-SV300.001.00.P065B002 · published 2026-12-11T17:07 · ref https://www.cisa.gov/news-events/ics-advisories/icsa-26-344-04 · In Sungrow Logger1000A, an authenticated attacker may be able to upload and install a malicious firmware package, result
  - EUVD-2026-154030 CVE-2026-125936 9.5 · SunGrow Logger1000A <LOGGER-SV300.001.00.P065B002 · published 2026-12-11T17:03 · ref https://www.cisa.gov/news-events/ics-advisories/icsa-26-344-04 · In Sungrow Logger1000A, a privileged service account uses a predictable password-generation mechanism. If the account is
  - EUVD-2026-154040 CVE-2026-136498 9.9 · DALIBO PostgreSQL Anonymizer 1 <3.4.0 · published 2026-12-11T17:09 · ref https://gitlab.com/dalibo/postgresql_anonymizer/-/issues/764 · PostgreSQL Anonymizer provides SECURITY DEFINER functions, owned by the role that installed the extension and executable
  - EUVD-2026-154037 CVE-2026-136494 9.9 · DALIBO PostgreSQL Anonymizer 0.10.0 <3.4.0 · published 2026-12-11T17:09 · ref https://gitlab.com/dalibo/postgresql_anonymizer/-/blob/latest/NEWS.md · PostgreSQL Anonymizer contains a vulnerability that allows any login role to execute arbitrary code with the privileges 
  - EUVD-2026-154227 CVE-2026-77279 9.4 · OpenIdentityPlatform OpenDJ < 5.1.2 · published 2026-12-11T21:05 · ref https://github.com/OpenIdentityPlatform/OpenDJ/security/advisories/GHSA-68r5-9hpg-7qw9 · OpenDJ is an LDAPv3 compliant directory service. Prior to 5.1.2, the DSMLv2 SOAP gateway, opendj-dsml-servlet, dereferen
  - EUVD-2026-154289 CVE-2026-62261 9.9 · OpenIdentityPlatform OpenAM < 16.1.2 · published 2026-12-11T22:17 · ref https://github.com/OpenIdentityPlatform/OpenAM/security/advisories/GHSA-5hgj-6j53-p729 · Open Access Management (OpenAM) is an access management solution. Prior to 16.1.2, server-side Groovy script compilation
  - EUVD-2026-153864 CVE-2026-132226 9.2 · kevoreilly CAPEv2 899e96c7; kevoreilly CAPEv2 5eead011d · published 2026-12-11T10:49 · ref https://cert.pl/en/posts/2026/12/CVE-2026-132225 · CAPEv2 contains a path traversal vulnerability in the third-party download services submission path. The service does no
  - EUVD-2026-153786 CVE-2026-144346 9.8 · Crocoblock. Jetimpex Inc. JetAppointment ≤2.5.3 · published 2026-12-11T08:29 · ref https://www.wordfence.com/threat-intel/vulnerabilities/id/4380dda2-95c2-46df-b2cb-7d8ea93873f2?source=cve · The JetAppointment (jet-appointments-booking) plugin for WordPress is vulnerable to PHP Object Injection in all versions
  - EUVD-2026-153826 CVE-2026-144012 9.8 · Icegram Collect <1.3.23 · published 2026-12-11T09:09 · ref https://patchstack.com/database/wordpress/plugin/icegram-rainmaker/vulnerability/wordpress-icegram-collect-plugin-1-3-23-php-object-injection-vulnerability?_s_id=cve · Deserialization of Untrusted Data vulnerability in Icegram Icegram Collect icegram-rainmaker allows Object Injection.Thi
  - EUVD-2026-153904 CVE-2026-56105 9.2 · Iocharger firmware <20261027 · published 2026-12-11T14:11 · ref https://signal11.io/advisories/iocharger-ocpp-remote-code-execution · Iocharger firmware before 20261027 contains an OS command injection vulnerability that allows a malicious OCPP backend t
  - EUVD-2026-153896 CVE-2026-143989 9.8 · daggerhart OpenID Connect Generic Client <3.11.7 · published 2026-12-11T14:00 · ref https://patchstack.com/database/wordpress/plugin/daggerhart-openid-connect-generic/vulnerability/wordpress-openid-connect-generic-client-plugin-3-11-7-privilege-escalation-vulnerability?_s_id=cve · Incorrect Privilege Assignment vulnerability in Jonathan Daggerhart OpenID Connect Generic Client daggerhart-openid-conn
  - EUVD-2026-153848 CVE-2026-141170 9.8 · Magnolia International Ltd. Magnolia DX Core and Magnolia CMS Community Edition 6.2.0 <6.2.78-sp1; Magnolia International Ltd. Magnolia DX Core and Magnolia CMS Community Edition 6.4.0 <6.4.11-sp1; Magnolia International Ltd. Magnolia DX Core and Magnolia CMS Community Edition 6.3.0 <6.3.28-sp1 · published 2026-12-11T10:28 · exploited since 2026-12-11 · ref https://docs.magnolia-cms.com/product-docs/releases/release-notes-for-magnolia-dx-core-6.4.11/ · Server-side template injection in the FreeMarker-based e-mail rendering of Magnolia DX Core and Magnolia CMS Community E
  - EUVD-2026-154243 CVE-2026-97386 9.2 · Micro-Novelty IntegratedPipeline-Framework-for-Continual-learning-Machine-Learning-Models 0.1.0, < 0.8.2 · published 2026-12-11T21:35 · ref https://github.com/Micro-Novelty/IntegratedPipeline-Framework-for-Continual-learning-Machine-Learning-Models/security/advisories/GHSA-cj6c-8r52-wgg4 · AbstractIntegratedModule is a framework for building stateful continual-learning machine learning models optimized for e
  - EUVD-2026-153869 CVE-2026-144041 9.8 · ChatBot for WordPress - WPBot Conversational Forms for ChatBot <1.5.4 · published 2026-12-11T11:00 · ref https://patchstack.com/database/wordpress/plugin/conversational-forms/vulnerability/wordpress-conversational-forms-for-chatbot-plugin-1-5-4-php-object-injection-vulnerability?_s_id=cve · Deserialization of Untrusted Data vulnerability in QuantumCloud Conversational Forms for ChatBot conversational-forms al
  - EUVD-2026-154232 CVE-2026-86037 9.8 · receipt-wrangler < 7.1.0 · published 2026-12-11T21:17 · ref https://github.com/Receipt-Wrangler/receipt-wrangler/security/advisories/GHSA-h3pr-mhcr-8phg · Receipt Wrangler is an application for managing receipts. Prior to 7.1.0, IMAP attachment handling in api/imap-client/im
  - EUVD-2026-153880 CVE-2026-141082 9.8 · Ruben Garcia AutomatorWP <6.1.6 · published 2026-12-11T12:09 · ref https://patchstack.com/database/wordpress/plugin/automatorwp/vulnerability/wordpress-automatorwp-plugin-6-1-6-php-object-injection-vulnerability?_s_id=cve · Deserialization of Untrusted Data vulnerability in Ruben Garcia AutomatorWP automatorwp allows Object Injection.This iss
  - EUVD-2026-153828 CVE-2026-144010 9.8 · Streamline.lv CartBounty – Save and recover abandoned carts for WooCommerce <8.12 · published 2026-12-11T09:09 · ref https://patchstack.com/database/wordpress/plugin/woo-save-abandoned-carts/vulnerability/wordpress-cartbounty-save-and-recover-abandoned-carts-for-woocommerce-plugin-8-12-php-object-injection-vulnerability?_s_id=cve · Deserialization of Untrusted Data vulnerability in Streamline CartBounty – Save and recover abandoned carts for WooComme
  - EUVD-2026-154019 CVE-2026-91031 9.3 · Sunhillo Corporation SureLine <9.1.5 · published 2026-12-11T16:41 · ref https://www.sunhillo.com/support/ · The affected product is vulnerable to command injection as root through a vulnerable Common Gateway Interface script. Th
  - EUVD-2026-153868 CVE-2026-143984 9.8 · add-ons.org PDF for WPForms <7.2.1 · published 2026-12-11T11:00 · ref https://patchstack.com/database/wordpress/plugin/pdf-for-wpforms/vulnerability/wordpress-pdf-for-wpforms-plugin-7-2-1-php-object-injection-vulnerability?_s_id=cve · Deserialization of Untrusted Data vulnerability in add-ons.org PDF for WPForms pdf-for-wpforms allows Object Injection.T
  - EUVD-2026-150287 CVE-2026-147672 9.1 · Veeam agent <3.14.4 · published 2026-12-11T21:31 · ref https://github.com/kerberos-io/agent/security/advisories/GHSA-5p2c-2c9f-6wfr · Kerberos.io Agent before 3.14.4 contains an improper certificate validation vulnerability that allows network attackers 
  - EUVD-2026-150396 CVE-2026-147847 9.1 · kyantech Palmr ≤3.3.2-beta · published 2026-12-11T21:31 · ref https://github.com/kyantech/Palmr/blob/v3.3.2-beta/apps/server/src/modules/app/routes.ts#L11-L31 · Palmr through 3.3.2-beta contains a missing authentication vulnerability in the adminPreValidation hook that skips JWT v
  - EUVD-2026-154302 CVE-2026-102348 9.1 · pdovhomilja nextcrm-app < 0.18.0 · published 2026-12-11T22:34 · ref https://github.com/pdovhomilja/nextcrm-app/security/advisories/GHSA-f5r5-f2v5-74ww · NextCRM is open-source customer relationship management (CRM) software. Prior to 0.18.0, the /api/invoice/rossum/get-ros
  - EUVD-2026-154187 CVE-2026-150443 9.3 · tediousjs tedious 1.3.0 <20.4.2 · published 2026-12-11T20:31 · ref https://github.com/tediousjs/tedious/commit/5eac2cb12cb63bea4cbca5d9ec9c6cfc6cccf8d9 · tedious from 1.3.0 before 20.4.2 contains an SQL injection vulnerability that allows attackers to inject T-SQL by supply
  - EUVD-2026-154346 CVE-2026-150504 9.2 · wizarrrr wizarr 2025.7.5 <2026.12.0 · published 2026-12-12T00:19 · ref https://github.com/wizarrrr/wizarr/security/advisories/GHSA-3wc3-pjc7-wg3m · Wizarr 2025.7.5 before 2026.12.0 contains an authentication bypass vulnerability that allows attackers knowing an admin 
  - EUVD-2026-154357 CVE-2026-150514 9.4 · wollomatic socket-proxy 1.8.0 <1.13.0 · published 2026-12-12T00:19 · ref https://github.com/wollomatic/socket-proxy/security/advisories/GHSA-c7vj-4cqh-8cv9 · Wollomatic socket-proxy 1.8.0 before 1.13.0 contains an incorrect authorization vulnerability that allows permitted clie
  - triaged and dropped by 2026-12-11T0355Z-intel (4, not covered since): CVE-2026-57593 (Hikvision HikCentral Professional), CVE-2026-57592 (Hikvision HikCentral Professional), CVE-2026-57591 (Hikvision HikCentral Professional), CVE-2026-123004 (CyberPower PowerPanel Business). Re-open one only on a new fact (exploitation, a vendor advisory, a PoC).
exploited listing, updated in the window: 7 record(s)
  - EUVD-2026-139792 CVE-2026-140097 9.1 · vitejs · published 2026-11-30T22:25 · exploited since 2026-12-11 · ref https://github.com/vitejs/vite/security/advisories/GHSA-p4f5-76q4-ffq7 · Vite is a frontend tooling framework for JavaScript. From 4.0.0 until 6.4.6, 7.3.8, 8.1.7, 8.2.5, and 8.3.7 in Vite, and
  - EUVD-2026-153848 CVE-2026-141170 9.8 · Magnolia International Ltd. · published 2026-12-11T10:28 · exploited since 2026-12-11 · ref https://docs.magnolia-cms.com/product-docs/releases/release-notes-for-magnolia-dx-core-6.4.11/ · Server-side template injection in the FreeMarker-based e-mail rendering of Magnolia DX Core and Magnolia CMS Community E
  - EUVD-2026-152089 CVE-2026-147577 9.6 · Fortinet · published 2026-12-09T21:57 · exploited since 2026-12-09 · ref https://fortiguard.fortinet.com/psirt/#9222 · An improper authentication vulnerability in Fortinet FortiAnalyzer 8.0.1 through 8.0.2, FortiAnalyzer 7.6.8, FortiAnalyz · in cves_seen since 2026-12-10
  - EUVD-2026-153468 CVE-2026-105519 8.1 · Microsoft · published 2026-12-10T19:17 · exploited since 2026-12-10 · ref https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-105519 · Improper resolution of path equivalence in Microsoft Internet Information Services allows an unauthorized attacker to ex · in cves_seen since 2026-12-11
  - EUVD-2026-141890 CVE-2026-136858 9.1 · JetBrains · published 2026-12-02T21:18 · exploited since 2026-12-10 · ref https://www.jetbrains.com/privacy-security/issues-fixed/ · In JetBrains TeamCity before 2026.3, 2026.2.3, 2026.1.7 authentication bypass during agent registration allowed takeover · in cves_seen since 2026-12-02
  - EUVD-2026-152142 CVE-2026-0342 8.3 · Palo Alto Networks · published 2026-12-09T22:39 · exploited since 2026-12-10 · ref https://security.paloaltonetworks.com/CVE-2026-0342 · An improper validation vulnerability in the SAML authentication feature of Palo Alto Networks PAN-OS® software allows an · in cves_seen since 2026-12-10
  - EUVD-2026-149816 CVE-2026-142748 9.8 · Microsoft · published 2026-12-08T17:59 · exploited since 2026-12-09 · ref https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-142748 · Improper control of generation of code ('code injection') in .NET Framework allows an unauthorized attacker to execute c · in cves_seen since 2026-12-10

# Revised advisories behind covered entries — 19 changed of 206 watched (2 seeded, 3 unreadable, 10 partial, 168 unchanged)

Each page below is cited by the named entry and changed since the fire named read it. The fresh read is in this run's cache: `fetch_source.py --run <run-id> --grep '<term>' cached <URL>` prints its matching passages without a download (for a page shown `read as` a twin, pass the twin URL). Triage each on its added lines first: return an `update-of:<entry-id>` item only when the change moves what a defender does (exploitation status or attribution, a fixed version or its date added or replaced, a product or version moved into or out of the affected list, severity, a workaround withdrawn), after checking the entry does not already carry it, and name the revision as the page prints it. A line marked `!` is the publisher's own revision note about affected products or fixes: it is never churn until you have checked every product and version it names against the entry's wording. Navigation, styling and re-dated boilerplate are dropped. Removed lines are counted, never stored (a snapshot keeps line hashes only, so no file holds the old text): compare the added lines with the entry's own wording, and `--grep` the cached page for the rest (`fetch_source.py --run <run-id> --grep '<regex>' cached <URL>`). Record the outcome in one source_ledger row `{ id: revision-watch, attempted: true, in_horizon_items: <changed>, returned: <items>, note: "<host>: <one-word reason>; …" }`.

## https://euvd.enisa.europa.eu/vulnerability/CVE-2026-73570
entries 2026-08-20/cve-2026-73570-zimbra-snmp-command-injection-exploited · +1/−1 lines since 2026-12-07T0356Z-intel (2026-12-07)
  + | EU KEV | Added **2026-08-18** | Reported by: * CNW CERT.PL EU Known Exploited Vulnerabilities |

## https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-141890
entries 2026-12-02/jetbrains-teamcity-on-premises-cve-2026-136858 · +1/−1 lines since 2026-12-11T0355Z-intel (2026-12-11)
  + Assigner: JetBrains. Published Dec 2, 2026, 9:18:46 PM, updated Dec 11, 2026, 4:55:55 AM.

## https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-151540
entries 2026-12-10/cve-2026-145717-f5-big-ip-apm-unauthenticated-code-execution · +1/−1 lines since 2026-12-11T0355Z-intel (2026-12-11)
  + EPSS: 4.36. Exploited since Dec 5, 2024, 12:00:00 AM.

## https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-151655
entries 2026-12-10/cve-2026-131530-cisco-secure-email-gateway-unauthenticated · +1/−1 lines since 2026-12-11T0355Z-intel (2026-12-11)
  + EPSS: 2.38. Exploited since Dec 9, 2026, 12:00:00 AM.

## https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-152089
entries 2026-12-10/cve-2026-147577-fortinet-fortimanager-and-fortianalyzer · +2/−2 lines since 2026-12-11T0355Z-intel (2026-12-11)
  + Assigner: fortinet. Published Dec 9, 2026, 9:57:49 PM, updated Dec 11, 2026, 4:15:28 PM.
  + EPSS: 0.99. Exploited since Dec 9, 2026, 12:00:00 AM.

## https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-152097
entries 2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path · +1/−1 lines since 2026-12-11T0355Z-intel (2026-12-11)
  + Assigner: fortinet. Published Dec 9, 2026, 9:58:39 PM, updated Dec 11, 2026, 4:56:11 AM.

## https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-152105
entries 2026-12-10/cve-2026-147577-fortinet-fortimanager-and-fortianalyzer · +2/−2 lines since 2026-12-11T0355Z-intel (2026-12-11)
  + Assigner: fortinet. Published Dec 9, 2026, 9:59:03 PM, updated Dec 11, 2026, 4:56:05 AM.
  + EPSS: 1.03.

## https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-38034
entries 2026-12-10/cve-2026-52910-linux-kernel-bpf-socket-reuseport-use-after · +1/−1 lines since 2026-12-11T0355Z-intel (2026-12-11)
  + EPSS: 0.41. Exploited since Dec 9, 2026, 12:00:00 AM.

## https://faq.whatsapp.com/239772381906374/?cms_platform=iphone&helpref=platform_switcher
entries 2026-10-28/deadtag-expired-tag-domains-coruna-darksword-iphone-kits · +3/−2 lines since 2026-12-02T1611Z-intel (2026-12-02)
  + **Updated December 2026**
  + If you can’t update iOS because your iPhone doesn’t have enough storage, learn how to [free up storage on WhatsApp](https://faq.whatsapp.com/5503646096388294/?cms_platform=iphone&helpref=faq_content).
  + From January, if you are running a vulnerable iOS version, WhatsApp will stop working until you update. Accounts at immediate risk may be logged out sooner. New account registrations will also require an updated and secu

## https://fortiguard.fortinet.com/psirt/FG-IR-26-290
entries 2026-12-10/cve-2026-147577-fortinet-fortimanager-and-fortianalyzer · +57/−7 lines since 2026-12-10T0355Z-intel (2026-12-10)
  + ## Workaround:
  + config fmupdate publicnetwork
  + ## Recovery
  + A configuration backup file would not contain any OS or system-level file
  + changes, as these files are not included in the archive. Therefore, taking a backup from a
  + compromised system and then restoring it on a fresh or re-initialized one, would not carry
  + over and re-introduce such low-level changes. When taking this approach, be aware that the
  + data may have been tampered with. Careful review should be done to confirm configuration
  + … 49 more added lines (read the cached page)

## https://security-tracker.debian.org/tracker/CVE-2026-99362
entries 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root · +1/−2 lines since 2026-12-10T0355Z-intel (2026-12-10)
  + | | forky, sid | 7.3.8-1 | fixed |

## https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-151498
entries 2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline · +1/−1 lines since 2026-12-11T0355Z-intel (2026-12-11) · no signal words
  + EPSS: 0.74.

## https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-151499
entries 2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline · +1/−1 lines since 2026-12-11T0355Z-intel (2026-12-11) · no signal words
  + EPSS: 0.8.

## https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-151500
entries 2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline · +1/−1 lines since 2026-12-11T0355Z-intel (2026-12-11) · no signal words
  + EPSS: 0.92.

## https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-151501
entries 2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline · +1/−1 lines since 2026-12-11T0355Z-intel (2026-12-11) · no signal words
  + EPSS: 0.96.

## https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-151502
entries 2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline · +1/−1 lines since 2026-12-11T0355Z-intel (2026-12-11) · no signal words
  + EPSS: 0.99.

## https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-151503
entries 2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline · +1/−1 lines since 2026-12-11T0355Z-intel (2026-12-11) · no signal words
  + EPSS: 0.77.

## https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-151504
entries 2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline · +1/−1 lines since 2026-12-11T0355Z-intel (2026-12-11) · no signal words
  + EPSS: 0.84.

## https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-151505
entries 2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline · +1/−1 lines since 2026-12-11T0355Z-intel (2026-12-11) · no signal words
  + EPSS: 0.62.

Gone (HTTP 404 or 410: the publisher removed or moved the page, a dead citation the quality audit repoints, so open one only when its entry's fix or exploitation status rests on it alone): https://watchtowr.com/intelligence/php-cve-2026-115560-faq/ (2026-11-20/php-8-5-13-release-fpm-request-smuggling-session-flaws)

Unreadable this fire (the snapshot keeps the last good read; open one by hand only when its entry's exploitation or fix status rests on it): https://psirt.global.sonicwall.com/vuln-detail/SNWLID-2026-0011 (fetch_source: all transports failed for https://psirt.global.sonicwall.com/vuln-detail/SNWLID-2026-0011: direct=(); trafilatura=(no readable body); jina=(reader); https://security-advisory.acronis.com/advisories/SEC-12645 (script shell)

Re-rendered (almost no line matches the last read: a new layout or reader, re-seeded, not compared; open one by hand only when its entry's fix or exploitation status rests on it): https://ccb.belgium.be/advisories/warning-six-new-danfoss-vulnerabilities-refrigeration-controllers-risk-immediate-action (2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack); https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/ (2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack); https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/dsa-2023-08-01/ (2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack); https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/dsa-2026-12-01/ (2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack)

10 GitHub advisories came back without the API record their snapshot carries: not compared this fire, their last full snapshots stand. Nothing to open.

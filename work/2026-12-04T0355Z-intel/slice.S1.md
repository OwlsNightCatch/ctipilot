# Your mission (S1)

Which vulnerabilities entered *confirmed* in-the-wild exploitation in-window? Which new flaws carry the imminent-exploitation profile (pre-auth, internet-exposed class, public PoC, scanning)? For every scheduled multi-product release in the window (Patch Tuesday, Oracle, SAP, Adobe, Fortinet, Ivanti, Cisco bundles, a CERT's multi-product bundle), which CVEs are exploited, publicly disclosed, or pre-auth network-reachable at CVSS ≥ 9.0? Each returns as an item or with a one-line drop reason, read from the vendor's own structured table (risk matrix, CSAF, update guide). Did a vendor or CERT revise an advisory a recent entry cites (replaced hotfix, new exploitation status, incomplete fix)? The revision watch at the end of your slice answers it mechanically: every cited advisory that changed since an earlier fire read it, with the lines the publisher added. Each one that moves what a defender does is an `update-of` item. Watchlisted products (the definition's § Organization watchlist duties). Shape: exploitation ground truth first (KEV, EUVD), then advisories and exploit research. Every candidate CVE pivots to the vendor advisory for component, prerequisites, affected and fixed versions, exploitation status with the named cluster, and passages.

# Slice S1 — 57 records (window 26 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row).

## advisories-ncsc-nl — NCSC-NL — Security Advisories [essential/active, essential, lookback 26 h, rss, rel A]
url https://advisories.ncsc.nl/rss/advisories
probe: new, 1 unseen in-window item(s)
  - 2026-12-03 NCSC-2026-0530 [1.00] [M/H] Kwetsbaarheden verholpen in Google Android <https://advisories.ncsc.nl/advisory?id=NCSC-2026-0530>
notes … reader credit. | 2026-10-22 (S1): advisories.ncsc.nl/advisory?id=<id> renders only a redirect to the SPA home through `extract`; `ncsc-nl csaf <id>` returns the full advisory and is the working read.

## anssi-fr — ANSSI / CERT-FR [essential/active, essential, lookback 26 h, api, rel A]
url https://www.cert.ssi.gouv.fr/ · feed https://www.cert.ssi.gouv.fr/feed/
probe: new, 9 unseen in-window item(s)
  - 2026-12-03 Vulnérabilité dans FreeBSD (03 décembre 2026) <https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1665/>
  - 2026-12-03 Multiples vulnérabilités dans les produits Shibboleth (03 décembre 2026) <https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1664/>
  - 2026-12-03 Multiples vulnérabilités dans Redmine (03 décembre 2026) <https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1667/>
  - 2026-12-03 Multiples vulnérabilités dans Synology Secure SignIn Service pour DSM (03 décembre 2026) <https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1660/>
  - 2026-12-03 Multiples vulnérabilités dans les produits Mitel (03 décembre 2026) <https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1668/>
  - 2026-12-03 Vulnérabilité dans les produits HPE Aruba Networking (03 décembre 2026) <https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1666/>
  - 2026-12-03 Vulnérabilité dans Splunk Observability Synthetic Monitoring (03 décembre 2026) <https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1662/>
  - 2026-12-03 Vulnérabilité dans Mattermost Desktop App (03 décembre 2026) <https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1661/>
  - 2026-12-03 Multiples vulnérabilités dans Tenable Enclave Security (03 décembre 2026) <https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1663/>
notes …record every fire instead of waiting for rotation (40 dated items, newest 2026-12-01). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## bsi-de — BSI Germany — CERT-Bund WID [essential/active, essential, lookback 26 h, rss, rel A]
url https://wid.cert-bund.de/content/public/securityAdvisory/rss · recipe `bsi-rss --hours 48 --feed`
probe: new, 30 unseen in-window item(s)
  - 2026-12-03 [NEU] [hoch] Shibboleth Identity Provider: Mehrere Schwachstellen (WID-SEC-2026-4984) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-4984>
  - 2026-12-03 [NEU] [hoch] Coolify: Mehrere Schwachstellen (WID-SEC-2026-4983) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-4983>
  - 2026-12-03 [NEU] [hoch] TeamViewer: Mehrere Schwachstellen (WID-SEC-2026-4982) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-4982>
  - 2026-12-03 [NEU] [mittel] Linux Kernel: Mehrere Schwachstellen ermöglichen nicht spezifizierten Angriff (WID-SEC-2026-4956) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-4956>
  - 2026-12-03 [NEU] [mittel] OpenProject: Mehrere Schwachstellen (WID-SEC-2026-4981) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-4981>
  - 2026-12-03 [UPDATE] [kritisch] Ruby: Mehrere Schwachstellen ermöglichen Codeausführung (WID-SEC-2026-4416) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-4416>
  - 2026-12-03 [UPDATE] [kritisch] Node.js: Mehrere Schwachstellen (WID-SEC-2026-4117) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-4117>
  - 2026-12-03 [NEU] [hoch] Apache Camel: Mehrere Schwachstellen (WID-SEC-2026-4966) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-4966>
  - 2026-12-03 [NEU] [mittel] Laravel: Schwachstelle ermöglicht Umgehen von Sicherheitsvorkehrungen (WID-SEC-2026-4965) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-4965>
  - 2026-12-03 [NEU] [hoch] JetBrains TeamCity: Schwachstelle ermöglicht Umgehen von Sicherheitsvorkehrungen (WID-SEC-2026-4964) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-4964>
  - 2026-12-03 [NEU] [UNGEPATCHT] [niedrig] MLflow: Schwachstelle ermöglicht Manipulation von Dateien (WID-SEC-2026-4963) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-4963>
  - 2026-12-03 [NEU] [mittel] Graylog: Schwachstelle ermöglicht Umgehen von Sicherheitsvorkehrungen (WID-SEC-2026-4962) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-4962>
  - … 18 more: `python3 tools/plan_sweep.py <run-id> --items bsi-de`
notes …ours 48 --feed`, which backfills from the portal API (wid.cert-bund.de/content/public/securityAdvisory?sort=published,desc), and the planner probes it. `bsi-rss --hours N` lines backfill the same way.

## cert-eu — CERT-EU [essential/active, essential, lookback 26 h, api, rel A]
url https://cert.europa.eu/publications/security-advisories · feed https://cert.europa.eu/publications/security-advisories-rss
probe: quiet, 0 unseen in-window item(s) — newest item 2026-11-18

## cert-pl — CERT Polska / NASK [essential/active, essential, lookback 26 h, rss, rel A]
url https://cert.pl/en/news/ · feed https://cert.pl/en/rss.xml
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-01

## cisa-advisories — CISA Cybersecurity Advisories [essential/active, essential, lookback 26 h, bridge, rel A]
url https://www.cisa.gov/news-events/cybersecurity-advisories · feed https://www.cisa.gov/cybersecurity-advisories/all.xml · recipe `cisa csaf-recent 10`
probe: new, 1 unseen in-window item(s)
  - 2026-12-03 CISA Adds One Known Exploited Vulnerability to Catalog <https://www.cisa.gov/news-events/alerts/2026/12/03/cisa-adds-one-known-exploited-vulnerability-catalog>
notes …02 it carries the 2026-11-30 agentic-framework alert and the KEV-addition alerts, so no separate alerts feed is needed. The direct read works again, and the probe swept it as quiet in the 13:25Z fire.

## cisa-kev — CISA Known Exploited Vulnerabilities Catalog [essential/active, essential, lookback 26 h, api, rel A]
url https://www.cisa.gov/known-exploited-vulnerabilities-catalog
notes ….08.18 and the four 2026-08-18 additions; the feed path works when every cisa.gov HTML path 403s. | 2026-09-30 (v4.18): KEV stays on `cisa-kev`, which reads in-container with no reader. CLAUDE.md now allows WebFetch on cisa.gov pages that have no structured recipe (news, alerts, directives), so the older 'Do NOT call WebFetch on cisa.gov' line applies to the KEV feed only. (2026-09-30T0634Z-audit)

## enisa-euvd — ENISA EU Vulnerability Database (EUVD) [essential/active, essential, lookback 26 h, api, rel A]
url https://euvd.enisa.europa.eu/ · recipe `enisa-euvd window --hours 48`
notes …ads the window itself with `fetch_source.py enisa-euvd window --hours <window>` (the search API paged, every record at 9.0+ published in the window plus the exploited listing's updates, compact rows) and closes slice.S1.md with it, CVEs already in cves_seen folded. The `recent` listings return eight rows each and are a spot check only. Drill a row through the vendor advisory its record references.

## ncsc-ch-security-hub — NCSC Switzerland — Cyber Security Hub (CSH) / GovCERT.ch [essential/active, essential, lookback 26 h, api, rel A]
url https://security-hub.ncsc.admin.ch/#/dashboard · recipe `ncsc-csh recent 1 --json`
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-01

## ncsc-uk — NCSC UK [essential/active, essential, lookback 26 h, bridge, rel A]
url https://www.ncsc.gov.uk/section/keep-up-to-date/reports-advisories · feed https://www.ncsc.gov.uk/api/1/services/v1/all-rss-feed.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-03 Cryptographic agility: part of your PQC migration <https://www.ncsc.gov.uk/blogs/cryptographic-agility-part-of-your-pqc-migration>
notes …log, none incident- or advisory-shaped. | 2026-10-09 (2026-10-09T0255Z-intel): `extract` returns the raw HTML page for news items; the article text is in the body markup and reads after tag stripping.

## watchtowr — watchTowr Labs [essential/active, essential, lookback 26 h, rss, rel B]
url https://labs.watchtowr.com/ · feed https://labs.watchtowr.com/rss/
probe: quiet, 0 unseen in-window item(s) — newest item 2026-11-05

## fortinet-psirt — Fortinet FortiGuard PSIRT advisories [essential/active, essential, lookback 26 h, rss, rel A]
url https://www.fortiguard.com/psirt · feed https://filestore.fortinet.com/fortiguard/rss/ir.xml
probe: quiet, 0 unseen in-window item(s) — newest item 2026-11-20

## msrc-update-guide — Microsoft Security Response Center, Security Update Guide [essential/active, essential, lookback 26 h, api, rel A]
url https://msrc.microsoft.com/update-guide · recipe `msrc recent 10`
probe: new, 4 unseen in-window item(s) · the feed reaches back only to 2026-12-03T08:00Z: read the listing for what the source published between the lookback start and then
  - 2026-12-03 CVE-2026-69515 Azure Portal Elevation of Privilege Vulnerability (CVSS 6.8) <https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-69515>
  - 2026-12-03 CVE-2026-118743 Microsoft Copilot Elevation of Privilege Vulnerability (CVSS 9.6) <https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-118743>
  - 2026-12-03 CVE-2026-133300 Azure Center for SAP Solutions Remote Code Execution Vulnerability (CVSS 10.0) <https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-133300>
  - 2026-12-03 CVE-2026-139934 Azure API Management Elevation of Privilege Vulnerability [exploited] (CVSS 9.8) <https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-139934>
notes …026-12-03 (platform review, v4.64): the probe reads `msrc recent 60 --feed`: Microsoft's own CVEs (isMariner false, titled '<product> <impact> Vulnerability' or flagged exploited) released or revised in the last seven days, newest revision first, each revision with its text and the 'informational change only' ones left out. So a revised CVE (a product added, the exploited flag set) reaches S1 too.

## paloalto-psirt — Palo Alto Networks Security Advisories [essential/active, essential, lookback 26 h, rss, rel A]
url https://security.paloaltonetworks.com/ · feed https://security.paloaltonetworks.com/rss.xml
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-01

## aikido-security — Aikido Security (aikido.dev) [standard/active, new, lookback 50 h, rss, rel B]
url https://www.aikido.dev/blog · feed https://www.aikido.dev/blog/rss.xml
probe: new, 2 unseen in-window item(s)
  - 2026-12-03 We just raised our $370M Series C <https://www.aikido.dev/blog/funding-series-c>
  - 2026-12-03 NSA and Cloudflare's CEO urge post-quantum migration, and what we know <https://www.aikido.dev/blog/nsa-post-quantum-cryptography-advisory>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## censys-blog — Censys Research [standard/active, new, lookback 50 h, rss, rel B]
url https://censys.com/resources/blog/ · feed https://censys.com/feed/
probe: new, 2 unseen in-window item(s)
  - 2026-12-03 How ready is the Internet for the post-quantum transition? <https://censys.com/blog/how-ready-is-the-internet-for-the-post-quantum-transition/>
  - 2026-12-03 The Geography of Threat Infrastructure <https://censys.com/blog/the-geography-of-threat-infrastructure/>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## chrome-releases — Chrome Releases (Security Updates) [standard/active, new, lookback 26 h, rss, rel A]
url https://chromereleases.googleblog.com/ · feed https://feeds.feedburner.com/GoogleChromeReleases · recipe `extract https://chromereleases.googleblog.com/search/label/Stable%20updates`
probe: new, 1 unseen in-window item(s)
  - 2026-12-03 Dev Channel Update for ChromeOS / ChromeOS Flex <https://chromereleases.googleblog.com/2026/12/dev-channel-update-for-chromeos.html>
notes …m/2026/11/stable-channel-update-for-desktop.html) reads the full release notes. | 2026-11-23 run (2026-11-23T0355Z-intel): the post feed 302s: use the feedburner feed plus a raw url fetch on the post.

## cisco-psirt — Cisco PSIRT [standard/active, new, lookback 33 h, rss, rel A]
url https://sec.cloudapps.cisco.com/security/center/psirtrss20/CiscoSecurityAdvisory.xml
probe: new, 2 unseen in-window item(s), 2 triaged and dropped by an earlier fire (`--items cisco-psirt` lists them)
  - 2026-12-03 Vulnerabilities in Node.js and Brotli Affecting Cisco Products: October 2026 <https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-oct2026-node-js-Jj3SQ19u?vs_f=Cisco%20Security%20Advisory%26vs_cat=Security%20Intelligence%26vs_type=RSS%26vs_p=Vulnerabilities%20in%20Node.js%20and%20Brotli%20Affecting%20Cisco%20Products:%20October%202026%26vs_k=1>
  - 2026-12-03 Cisco Finesse Server-Side Request Forgery Vulnerability <https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-finesse-ssrf-mmSuyugS?vs_f=Cisco%20Security%20Advisory%26vs_cat=Security%20Intelligence%26vs_type=RSS%26vs_p=Cisco%20Finesse%20Server-Side%20Request%20Forgery%20Vulnerability%26vs_k=1>
notes …psirtrss20/CiscoSecurityAdvisory.xml 25` returns dated items including Interim revisions; the advisory page reads with extract (prose) and `url --direct` (vulnerable-products table, revision history).

## depthfirst — depthfirst.com (security research blog) [standard/active, new, lookback 50 h, rss, rel C]
url https://depthfirst.com · feed https://depthfirst.com/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-03 NSA's post-quantum advisory: what changed and where to start <https://depthfirst.com/post/nsa-post-quantum-advisory-what-changed-and-where-to-start>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## hadrian-labs — Hadrian [standard/active, new, lookback 37 h, bridge, rel B]
url https://hadrian.io/blog · recipe `sitemap https://hadrian.io/sitemap.xml --prefix https://hadrian.io/blog/`
probe: new, 162 unseen in-window item(s) — 133 pages carry the lastmod 2026-12-02, a site-wide re-save rather than 133 new posts: take each post's date from the listing page before triaging (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-03 hackers cybersecurity predictions for 2024 <https://hadrian.io/blog/hackers-cybersecurity-predictions-for-2024>
  - 2026-12-03 hadrians hacking team on what they expect from 2026 based on cybersecurity trends <https://hadrian.io/blog/hadrians-hacking-team-on-what-they-expect-from-2026-based-on-cybersecurity-trends>
  - 2026-12-03 how infostealers infect devices and fuel the dark web economy <https://hadrian.io/blog/how-infostealers-infect-devices-and-fuel-the-dark-web-economy>
  - … 159 more: `python3 tools/plan_sweep.py <run-id> --items hadrian-labs`
notes …nt. | 2026-12-03 (platform review): the probe reads the site's sitemap under the blog path, slug titles and lastmod dates, so a re-saved old post can show as new (take each post's date from its page).

## horizon3-ai — Horizon3.ai (Attack Research / NodeZero) [standard/active, new, lookback 42 h, rss, rel B]
url https://horizon3.ai/attack-research/ · feed https://horizon3.ai/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-03 CVE-2026-21606 <https://horizon3.ai/attack-research/vulnerabilities/cve-2026-21606/>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## mysites-guru — mySites.guru (Joomla/WordPress fleet security) [standard/active, new, lookback 37 h, rss, rel B]
url https://mysites.guru/blog/ · feed https://mysites.guru/rss.xml
probe: new, 3 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items mysites-guru` lists them)
  - 2026-12-03 VirtueMart 4.8.10 and Hotfix Downloads While virtuemart.net Is Down <https://mysites.guru/blog/virtuemart-4-8-10-download-mirror/>
  - 2026-12-03 ochSubscriptions 6.2.0 Fixes an Unauthenticated SQL Injection in the Joomla Shop Extension <https://mysites.guru/blog/ochsubscriptions-6-2-0-security-release/>
  - 2026-12-03 JoomBoost fixes SQL injection in JoomMedia, JoomInvoice and JoomRecipe <https://mysites.guru/blog/joomboost-joomrecipe-joommedia-joominvoice-security-release/>
notes …udits (2026-07-26, 08-02, 08-24) recovered a miss from this stream. `https://mysites.guru/rss.xml` returns HTTP 200 with dated items over direct transport (verified 2026-08-24). Do NOT re-pin to jina.

## rapid7-research — Rapid7 Research [standard/active, new, lookback 35 h, bridge, rel B]
url https://www.rapid7.com/blog/ · feed https://www.rapid7.com/rss.xml · recipe `url --direct https://www.rapid7.com/blog/rss/`
probe: new, 1 unseen in-window item(s)
  - 2026-12-03 AI, Attacker Behavior, And Cyber Risk: A Look Ahead To Our 2027 Predictions Webinar <https://www.rapid7.com/blog/post/ai-attacker-behavior-cyber-risk-look-ahead-2027-predictions-webinar>
notes … through it. | 2026-12-01: the CVE-2026-125958 disclosure (2026-11-30) reads with `extract` and is the source of an update record on 2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline.

## socket-dev-blog — Socket Security (socket.dev blog) [standard/active, new, lookback 33 h, rss, rel B]
url https://socket.dev/blog · feed https://socket.dev/api/blog/feed.atom
probe: new, 1 unseen in-window item(s)
  - 2026-12-03 Introducing Socket Zero: Automated Vulnerability Remediation at Scale <https://socket.dev/blog/zero?utm_medium=feed>
notes … (S4): `extract https://socket.dev/blog/litellm-attack-timeline` returns only the first paragraph (852 chars, article body is client-rendered); WebFetch read the full post. Recipe note for the record.

## tenable-research — Tenable Research [standard/active, new, lookback 38 h, rss, rel B]
url https://www.tenable.com/blog · feed https://feeds.feedburner.com/tenable/qaXL
probe: new, 2 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items tenable-research` lists them)
  - 2026-12-03 Assess your post-quantum readiness with Tenable One <https://www.tenable.com/blog/assess-your-post-quantum-readiness-with-tenable-one>
  - 2026-12-03 A costly disconnect between marketed vulnerability disclosures and practical reality <https://www.tenable.com/blog/marketed-vulnerability-disclosure-vs-reality>
notes …with zero static post links, but the shell itself advertises the real feed: rss_url set to https://feeds.feedburner.com/tenable/qaXL (verified: 10 full-body dated items). fetch_method switched to rss.

## trustwave-spiderlabs — LevelBlue (formerly Trustwave) SpiderLabs [standard/active, new, lookback 37 h, rss, rel B]
url https://www.levelblue.com/blogs/spiderlabs-blog · feed https://www.levelblue.com/blogs/spiderlabs-blog/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-03 PhantomScan: A Multi-Stage Malware Loader Abusing Canon's Signed Scan Utility <https://www.levelblue.com/blogs/spiderlabs-blog/phantomscan-a-multi-stage-malware-loader-abusing-canons-signed-scan-utility>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## yeswehack — YesWeHack — Vulnerability Intelligence [standard/candidate, new, lookback 37 h, rss, rel B]
url https://www.yeswehack.com/blog · feed https://www.yeswehack.com/feed
probe: new, 1 unseen in-window item(s)
  - 2026-12-03 96% of CISOs are adopting AI for OffSec. But why? <https://www.yeswehack.com/en/blog/why-adopt-AI-offsec>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## wordfence — Wordfence Threat Intelligence [standard/active, new, lookback 53 h, rss, rel B]
url https://www.wordfence.com/blog/ · feed https://www.wordfence.com/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-03 Wordfence Intelligence Weekly WordPress Vulnerability Report (November 23, 2026 to November 29, 2026) <https://www.wordfence.com/blog/2026/12/wordfence-intelligence-weekly-wordpress-vulnerability-report-november-23-2026-to-november-29-2026/>
notes …article-body recipe. | 2026-10-18 (S3): the feed https://www.wordfence.com/feed/ works directly and surfaced the Rank Math PSA within hours; `extract` of the blog is served through the metered reader.

## tp-link-omada-psirt — TP-Link / Omada Networks PSIRT [standard/candidate, new, lookback 35 h, bridge, rel A]
url https://support.omadanetworks.com/en/bulletin/?bulletinsResourceTypeIdList=1111 · recipe `enisa-euvd vendor TP-Link --days 7 --feed`
probe: new, 1 unseen in-window item(s)
  - 2026-12-03 TP-Link Systems Inc.: TP-Link Systems Inc. Deco BE68 v1 · 1 CVE(s) CVE-2026-85785 · max 8.5 <https://www.tp-link.com/jp/support/download/deco-be68/#Firmware>
notes …days, one item per advisory they cite (health_cmd). EUVD carries a CNA's records within hours of the advisory and at any score, where the S1 EUVD window stops at 9.0. Read the advisory the item links.

## citrix-netscaler-security-bulletins — Citrix / Cloud Software Group, NetScaler security bulletins and Security Updates blog [standard/active, new, lookback 42 h, rss, rel A]
url https://community.citrix.com/techzone-blogs/110_security-updates/ · feed https://community.citrix.com/rss/3-citrix-tech-zone-blogs.xml/
probe: new, 1 unseen in-window item(s)
  - 2026-12-03 November 2026 Tech Wire <https://community.citrix.com/techzone-blogs/newsletter/november_2026/>
notes …ll post text. | 2026-11-13 run: `url --direct https://support.citrix.com/external/article/CTX<id>` returns the server-rendered bulletin; the per-CVE table is only in the jina text of the kbsearch URL.

## bishopfox-blog — Bishop Fox [standard/active, new, lookback 42 h, rss, rel B]
url https://bishopfox.com/blog · feed https://bishopfox.com/feeds/blog.rss
probe: new, 1 unseen in-window item(s)
  - 2026-12-02 After the Scan: Making ICS Findings Useful to Defenders <https://bishopfox.com/blog/making-ics-findings-useful-to-defenders>
notes … `extract <link>`; /feed/rss returns 404. Promote to active after 3 contributing runs. | 2026-10-20 (2026-10-20T0256Z-intel): promoted candidate -> active, sources.promotion_due (3 contributing runs).

## cccs-alerts — Canadian Centre for Cyber Security, alerts and advisories feed [standard/active, new, lookback 33 h, rss, rel A]
url https://www.cyber.gc.ca/en/alerts-advisories · feed https://www.cyber.gc.ca/api/cccs/atom/v1/get?feed=alerts_advisories&lang=en
probe: new, 6 unseen in-window item(s), 3 triaged and dropped by an earlier fire (`--items cccs-alerts` lists them)
  - 2026-12-03 TeamViewer security advisory (AV26-1229) <https://cyber.gc.ca/en/alerts-advisories/teamviewer-security-advisory-av26-1229>
  - 2026-12-03 Fortra security advisory (AV26-1228) <https://cyber.gc.ca/en/alerts-advisories/fortra-security-advisory-av26-1228>
  - 2026-12-03 Mitel security advisory (AV26-1227) <https://cyber.gc.ca/en/alerts-advisories/mitel-security-advisory-av26-1227>
  - 2026-12-03 vBulletin security advisory (AV26-1226) <https://cyber.gc.ca/en/alerts-advisories/vbulletin-security-advisory-av26-1226>
  - 2026-12-03 OpenText security advisory (AV26-1225) <https://cyber.gc.ca/en/alerts-advisories/opentext-security-advisory-av26-1225>
  - 2026-12-03 JetBrains security advisory (AV26-1224) <https://cyber.gc.ca/en/alerts-advisories/jetbrains-security-advisory-av26-1224>
notes …raw HTML with the text inside. | 2026-10-09 (2026-10-09T0255Z-intel): promoted candidate to active: cited by published entries from the promotion-due count in the state digest (sources.promotion_due).

## hpe-networking-psirt — HPE Networking (Aruba) Product Security Advisories (CSAF text) [standard/active, new, lookback 53 h, bridge, rel A]
url https://csaf.arubanetworking.hpe.com/2026/hpe_networking_-_hpesbnw05158.txt · recipe `enisa-euvd vendor HPE --days 7 --feed`
probe: new, 1 unseen in-window item(s)
  - 2026-12-02 Hewlett Packard Enterprise (HPE): Hewlett Packard Enterprise (HPE) Atmos Security Client and Agent · 1 CVE(s) CVE-2026-95800 · max 8.1 <https://support.hpe.com/hpesc/public/docDisplay?docId=hpesbnw05195en_us&docLocale=en_US>
notes …days, one item per advisory they cite (health_cmd). EUVD carries a CNA's records within hours of the advisory and at any score, where the S1 EUVD window stops at 9.0. Read the advisory the item links.

## arista-security-advisories — Arista Networks Security Advisories (incl. VeloCloud Orchestrator) [standard/active, new, lookback 26 h, bridge, rel A]
url https://www.arista.com/en/support/advisories-notices/security-advisory · feed https://www.arista.com/en/support/advisories-notices/security-advisory-rss
probe: new, 1 unseen in-window item(s)
  - 2026-12-04 Security Advisory 0231 <https://www.arista.com/en/support/advisories-notices/security-advisory/25277-security-advisory-0231>
notes …/data/SecurityAdvisories/CSAF/arista_networks_security_advisory_<n>_CSAF.json. | 2026-12-03 (platform review): the advisories RSS lists every Security Advisory dated, newest first. The probe reads it.

## synology-security-advisories — Synology PSIRT (product security advisories) [standard/active, new, lookback 38 h, bridge, rel A]
url https://www.synology.com/security/advisory · feed https://www.synology.com/api/rssfeed/security/en-global
probe: new, 1 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items synology-security-advisories` lists them)
  - 2026-12-03 Synology-SA-26:24 Central Management System <https://www.synology.com/en-global/support/security/Synology_SA_26_24>
notes …ree distinct runs (state digest promotion_due). | 2026-11-22: rss_url set; the feed returned dated SA items (SA-26:21 published 2026-11-19) on the direct transport. Advisory pages read with `extract`.

## veeam-kb-security — Veeam Knowledge Base (security bulletins) [standard/active, new, lookback 33 h, rss, rel A]
url https://www.veeam.com/knowledge-base.html?type=security · feed https://www.veeam.com/services/open/kb/rss-feed
probe: new, 1 unseen in-window item(s), 3 triaged and dropped by an earlier fire (`--items veeam-kb-security` lists them)
  - 2026-12-03 Account May Become Locked When Connecting Enterprise Manager to Veeam ONE <https://www.veeam.com/kb4973>
notes …f works (`feed https://www.veeam.com/services/open/kb/rss-feed 10` returns dated items) and carries the 'Vulnerabilities Resolved in ...' bulletins among them, so content_scope is set to general-news.

## aws-security-bulletins — AWS Security Bulletins [standard/active, new, lookback 30 h, rss, rel A]
url https://aws.amazon.com/security/security-bulletins/ · feed https://aws.amazon.com/security/security-bulletins/feed/
probe: new, 1 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items aws-security-bulletins` lists them)
  - 2026-12-03 CVE-2026-144226 - Incorrect default permissions on local data stores in Kiro Crew <https://aws.amazon.com/security/security-bulletins/rss/2026-209-aws/>
notes …open items. Candidate: promote to active after 3 contributing runs. | 2026-11-24 intel fire (v4.25): promoted candidate to active: cited by 3 or more distinct runs (state digest sources.promotion_due)

## oss-security — oss-security mailing list (openwall.com) [standard/active, new, lookback 38 h, bridge, rel B]
url https://www.openwall.com/lists/oss-security/ · feed https://seclists.org/rss/oss-sec.rss
probe: new, 15 unseen in-window item(s) · the feed reaches back only to 2026-12-03T13:57Z: read the listing for what the source published between the lookback start and then
  - 2026-12-03 GRUB: 3 heap OOB issues in nilfs2/f2fs/erofs filesystem parsers <https://seclists.org/oss-sec/2026/q4/1006>
  - 2026-12-03 Xen Security Advisory 543 v1 (CVE-2026-142564) - x86: insufficient grant unmapping checks for HVM domains <https://seclists.org/oss-sec/2026/q4/1005>
  - 2026-12-03 Xen Security Advisory 542 v1 (CVE-2026-142563) - x86: VCVTPS2PH used by a guest to crash Xen <https://seclists.org/oss-sec/2026/q4/1004>
  - 2026-12-03 CVE-2026-144427: Apache ActiveMQ Client, Apache ActiveMQ Broker, Apache ActiveMQ All, Apache ActiveMQ: CVE-2026-39304: Correction to affected versions <https://seclists.org/oss-sec/2026/q4/1003>
  - 2026-12-03 Apache OFBiz: CVE Announcements <https://seclists.org/oss-sec/2026/q4/1002>
  - 2026-12-03 Re: VAST Data Cosmos Labs: external security assessment (626 findings, 38 critical) <https://seclists.org/oss-sec/2026/q4/1001>
  - 2026-12-03 VAST Data Cosmos Labs: external security assessment (626 findings, 38 critical) <https://seclists.org/oss-sec/2026/q4/1000>
  - 2026-12-03 Mercurial 7.2.6 critical security release <https://seclists.org/oss-sec/2026/q4/999>
  - 2026-12-03 [OSSA-2026-055] Nova: Unauthorized volume access after failed rebuild of volume backed instance (CVE-2026-132810) <https://seclists.org/oss-sec/2026/q4/998>
  - 2026-12-03 Re: Sun RPC cross-request information disclosure due to stale buffer read <https://seclists.org/oss-sec/2026/q4/997>
  - 2026-12-03 CVE-2026-134625: Apache Knox: Path traversal in Admin API allows arbitrary file write <https://seclists.org/oss-sec/2026/q4/996>
  - 2026-12-03 CVE-2026-97633: Apache Knox: LDAP injection in KnoxLdapRealm user search filter <https://seclists.org/oss-sec/2026/q4/995>
  - … 3 more: `python3 tools/plan_sweep.py <run-id> --items oss-security`
notes …s about a day or less, so the probe marks it partial when it falls short: read the openwall day index for the rest. Cite the openwall or seclists message URL. | 2026-12-03 (platform review): the month index https://www.openwall.com/lists/oss-security/<YYYY>/<MM>/ reads cleanly with extract and lists every post of the month (from the demoted duplicate openwall-oss-security, 2026-12-02T2049Z-intel).

## broadcom-vmware-security-advisories — Broadcom security advisories (VMware VMSA, Tanzu, Symantec, CA enterprise software) [standard/active, new, lookback 26 h, api, rel A]
url https://support.broadcom.com/web/ecx/security-advisory?segment=VC · recipe `broadcom 20 --feed`
probe: new, 2 unseen in-window item(s)
  - 2026-12-03 Enterprise Security Group Advisory for PHPAfterShell (Critical, 0 CVEs, revised 2026-12-03, first published 2026-11-20) <https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39673>
  - 2026-12-03 Enterprise Security Group Advisory for CVE-2026-114938 "Java4Shell" (High, 0 CVEs, revised 2026-12-03, first published 2026-11-18) <https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39635>
notes … `extract`. Symantec's and some IMS ones redirect to a Broadcom sign-in (2026-12-03: 39897, 39845, 39632): the listing line is the lead, the CVE's EUVD record or the product's KB article the citation.

## danfoss-security-advisories — Danfoss security advisories (vendor PSIRT, coordinated vulnerability disclosure) [standard/candidate, new, lookback 37 h, bridge, rel A]
url https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/ · recipe `sitemap https://www.danfoss.com/sitemap.xml/en/ --prefix https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/`
probe: new, 2 unseen in-window item(s), 1 already cited (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-03 dsa 2026 08 01 <https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/dsa-2026-08-01/>
  - 2026-12-03 dsa 2026 12 03 <https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/dsa-2026-12-03/>
notes …8xxA and legacy controllers. Reads cleanly with `extract` per advisory. | 2026-12-03 (platform review): the probe reads the English sitemap under the advisories path (one page per DSA, lastmod dated).

## ubuntu-usn — Ubuntu Security Notices (Canonical) [standard/active, new, lookback 26 h, rss, rel A]
url https://ubuntu.com/security/notices · feed https://ubuntu.com/security/notices/rss.xml
probe: new, 10 unseen in-window item(s) · the feed reaches back only to 2026-12-03T22:45Z: read the listing for what the source published between the lookback start and then
  - 2026-12-03 USN-9526-1: libwebp vulnerability <https://ubuntu.com/security/notices/USN-9526-1>
  - 2026-12-03 USN-9519-1: Scilab vulnerabilities <https://ubuntu.com/security/notices/USN-9519-1>
  - 2026-12-03 USN-9520-1: Smb4K vulnerabilities <https://ubuntu.com/security/notices/USN-9520-1>
  - 2026-12-03 USN-9525-1: YubiKey Validation Server vulnerabilities <https://ubuntu.com/security/notices/USN-9525-1>
  - 2026-12-03 USN-9524-1: w3m vulnerability <https://ubuntu.com/security/notices/USN-9524-1>
  - 2026-12-03 USN-9523-1: Bootstrap vulnerabilities <https://ubuntu.com/security/notices/USN-9523-1>
  - 2026-12-03 USN-9522-1: TCPDF vulnerabilities <https://ubuntu.com/security/notices/USN-9522-1>
  - 2026-12-03 USN-9521-1: Swauth vulnerability <https://ubuntu.com/security/notices/USN-9521-1>
  - 2026-12-03 USN-9518-1: Oj vulnerabilities <https://ubuntu.com/security/notices/USN-9518-1>
  - 2026-12-03 USN-9517-1: Orthanc vulnerabilities <https://ubuntu.com/security/notices/USN-9517-1>
notes … kernel rows the store covers (Java4Shell USNs of 2026-11-18, nginx USN-9159-1 of 2026-11-19). The RSS feed parses with dated items on the direct transport; the per-CVE page https://ubuntu.com/security/CVE-<id> lists fixed builds per release and reads with `extract`. | 2026-11-24 intel fire (v4.25): promoted candidate to active: cited by 3 or more distinct runs (state digest sources.promotion_due)

## nsm-no — Nasjonal sikkerhetsmyndighet (NSM, Norway) [standard/candidate, new, lookback 73 h, rss, rel A]
url https://nsm.no/aktuelt/ · feed https://nsm.no/rss/alle-oppdateringer-fra-nsm/
probe: new, 1 unseen in-window item(s)
  - 2026-12-03 NSM anbefaler en rask overgang til kvantesikker kryptografi <https://nsm.no/aktuelt/nsm-anbefaler-en-rask-overgang-til-kvantesikker-kryptografi>
notes … Norwegian national security authority; its 2026-11-20 post on the Azure API Management exploitation is the primary of a published entry. Feed verified; pages read with extract (Norwegian, translate).

## watchtowr-intelligence — watchTowr Intel (Rapid Reaction bulletins and Vulnerability FAQ pages) [standard/active, new, lookback 40 h, bridge, rel B]
url https://watchtowr.com/intelligence/ · feed https://watchtowr.com/feed/
probe: new, 3 unseen in-window item(s)
  - 2026-12-04 JetBrains TeamCity Authentication Bypass (CVE-2026-136858) <https://watchtowr.com/intelligence/jetbrains-teamcity-authentication-bypass-cve-2026-136858/>
  - 2026-12-04 Frequently Asked Questions About the JetBrains TeamCity Authentication Bypass (CVE-2026-136858) <https://watchtowr.com/intelligence/jetbrains-teamcity-cve-2026-136858-faq/>
  - 2026-12-03 Frequently Asked Questions About the vBulletin Remote Code Execution (vBulletin2Shell CVE-2026-137330) <https://watchtowr.com/intelligence/vbulletin2shell-vbulletin-cve-2026-137330-faq/>
notes … record every fire instead of waiting for rotation (9 dated items, newest 2026-11-26). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## debian-security-tracker — Debian Security Tracker [standard/active, new, lookback 37 h, bridge, rel A]
url https://security-tracker.debian.org/tracker/ · feed https://www.debian.org/security/dsa · recipe `extract https://security-tracker.debian.org/tracker/CVE-2026-99362`
probe: new, 5 unseen in-window item(s)
  - 2026-12-03 DSA-6681-1 chromium - security update <https://lists.debian.org/debian-security-announce/2026/msg00603.html>
  - 2026-12-03 DSA-6680-1 freeradius - security update <https://lists.debian.org/debian-security-announce/2026/msg00602.html>
  - 2026-12-03 DSA-6679-1 mercurial - security update <https://lists.debian.org/debian-security-announce/2026/msg00601.html>
  - 2026-12-02 DSA-6678-1 prosody - security update <https://lists.debian.org/debian-security-announce/2026/msg00600.html>
  - 2026-12-02 DSA-6677-1 nginx - security update <https://lists.debian.org/debian-security-announce/2026/msg00599.html>
notes … per-CVE pages before the record existed. | 2026-12-03 (platform review): the DSA RDF feed lists every Debian security advisory dated, linking the debian-security-announce message. The probe reads it.

## anthropic-research — Anthropic (anthropic.com/research), security research and disclosure writeups [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.anthropic.com/research · recipe `sitemap https://www.anthropic.com/sitemap.xml --prefix https://www.anthropic.com/research/`
probe: new, 2 unseen in-window item(s) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-03 2026 midterms <https://www.anthropic.com/research/2026-midterms>
  - 2026-12-03 honeytokens <https://www.anthropic.com/research/honeytokens>
notes …ns) | 2026-12-03 (platform review): the probe reads the site's sitemap under the blog path, slug titles and lastmod dates, so a re-saved old post can show as new (take each post's date from its page).

## shibboleth-sp-advisories — Shibboleth Consortium security advisories [standard/candidate, new, lookback 53 h, bridge, rel A]
url https://shibboleth.net/community/advisories/ · recipe `dirindex https://shibboleth.net/community/advisories/ 12 --peek 6 --feed`
probe: new, 6 unseen in-window item(s)
  - 2026-12-03 Shibboleth Identity Provider Plugin Security Advisory [3 December 2026] (secadv_20261203a.txt) <https://shibboleth.net/community/advisories/secadv_20261203a.txt>
  - 2026-12-03 Shibboleth Identity Provider Plugin Security Advisory [3 December 2026] (secadv_20261203.txt) <https://shibboleth.net/community/advisories/secadv_20261203.txt>
  - 2026-12-03 Shibboleth Identity Provider Security Advisory [02 December 2026] (secadv_20261202.txt) <https://shibboleth.net/community/advisories/secadv_20261202.txt>
  - 2026-12-02 Shibboleth Identity Provider Security Advisory [02 December 2026] (secadv_20261202c.txt) <https://shibboleth.net/community/advisories/secadv_20261202c.txt>
  - 2026-12-02 OpenSAML Security Advisory [02 December 2026] (secadv_20261202b.txt) <https://shibboleth.net/community/advisories/secadv_20261202b.txt>
  - 2026-12-02 Shibboleth Identity Provider Security Advisory [02 December 2026] (secadv_20261202a.txt) <https://shibboleth.net/community/advisories/secadv_20261202a.txt>
notes …he advisory directory through `dirindex <url> 12 --peek 6 --feed`, one dated item per file titled with its heading line (SP, IdP or OpenSAML), so a new advisory reaches S1's slice without a hand read.

## euvd-exploited-vendor-watch — ENISA EUVD vendor watch (exploited edge, file-transfer, remote-access and webmail products without a feed) [standard/active, new, lookback 168 h, api, rel A]
url https://euvd.enisa.europa.eu/search · recipe `enisa-euvd vendor Progress Software SolarWinds Roundcube Fortra Juniper Networks Barracuda Networks BeyondTrust Commvault Cleo CrushFTP Gladinet SimpleHelp RARLAB CyberArk Nextcloud Moodle Jenkins --days 7 --feed`
probe: new, 6 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items euvd-exploited-vendor-watch` lists them)
  - 2026-12-04 nextcloud: Nextcloud Android app · 1 CVE(s) CVE-2026-144660 · max 6.0 <https://github.com/nextcloud/android/pull/16898>
  - 2026-12-03 Progress Software: Progress Software Telerik UI for Blazor · 2 CVE(s) CVE-2026-138701, CVE-2026-138702 · max 7.5 <https://www.telerik.com/blazor-ui/documentation/knowledge-base/kb-security-datasource-memory-leak-vulnerability-cve-2026-138702>
  - 2026-12-03 Progress Software: Progress Software Telerik.DataSource · 1 CVE(s) CVE-2026-138703 · max 7.5 <https://www.telerik.com/blazor-ui/documentation/knowledge-base/common-security-datasource-uncontrolled-recursion-vulnerability>
  - 2026-12-02 Fortra: Fortra GoAnywhere MFT · 1 CVE(s) CVE-2026-19564 · max 5.4 <https://www.fortra.com/security/advisories/product-security/fi-2026-022>
  - 2026-11-30 Fortra: Fortra Globalscape EFT · 1 CVE(s) CVE-2026-126783 · max 6.8 <https://www.fortra.com/security/advisories/product-security/fi-2026-020>
  - 2026-11-27 Roundcube: Roundcube Webmail · 2 CVE(s) CVE-2026-137942, CVE-2026-137943 · max 5.3 <https://roundcube.net/news/2026/09/06/security-updates-1.6.19-and-1.7.4>
notes …he EUVD page. Vendors with their own record (Ivanti, Citrix, SonicWall, Zyxel, GitLab, Fortinet, Zoho through manageengine-metal) stay off this list. Seventeen vendors read in about 11 s (2026-12-03).

## censys-advisories — Censys (rapid-response advisories) [standard/active, rotation, lookback 42 h, bridge, rel B]
url https://censys.com/advisory/n-able-n-central/
notes … one advisory, the N-able N-central one of 2026-11-09). Candidate: promote to active after 3 contributing runs. | 2026-11-11 promoted to active: cited by published entries from 3 distinct runs (state digest sources.promotion_due). | 2026-11-25 intel fire (v4.25): the record URL is a single N-central advisory page dated 2026-11-09, not a listing, so it cannot surface new items; needs a listing URL.

## cisa-directives — CISA Directives [standard/active, rotation, lookback 37 h, webfetch, rel A]
url https://www.cisa.gov/news-events/directives · recipe `sitemap https://www.cisa.gov/default/sitemap.xml --prefix https://www.cisa.gov/news-events/directives/`
probe: failed — upstream HTTP 403 (Akamai refuses this container's egress, as on cisa.gov: read the page or feed with WebFetch, the reader outside the container)
  the host refuses or stalls this container: read the listing with `fetch_source.py extract <url>` once, and where that fails too, with `WebFetch` (the reader outside the container, outbound-links template)
notes …s it relevant (12:31Z sweep); it reports webfetch-only only while the pool is empty. (2026-09-30T0634Z-audit) | 2026-11-17 intel run: the WebFetch listing carries no dates; each directive page must be drilled for its date. | 2026-12-02 (platform review, v4.40): health_cmd is a sitemap scoped to the publication path, so plan_sweep probes this feedless source and source_health reads the same listing

## exodus-intelligence — Exodus Intelligence (blog.exodusintel.com) [standard/active, rotation, lookback 50 h, rss, rel B]
url https://blog.exodusintel.com · feed https://blog.exodusintel.com/feed/
probe: stale-feed — 2026-07-27
notes …-29: recipe confirmed (feed https://blog.exodusintel.com/feed/ 20 returns 10 dated items; homepage, WP REST and sitemap agree). Publisher is quiet since 2026-07-27 (weekly Monday posts Jun 1-Jul 27 2026, before that 2025-10-20, 2025-08-04, 2024-12-02): bursty cadence, so max_staleness_days 260 (longest observed gap 245 d). Add rss_url so the probe and agents read the feed. (2026-09-29T2134Z-audit)

## github-advisory — GitHub Advisory Database [standard/active, rotation, lookback 53 h, bridge, rel B]
url https://github.com/advisories
notes …ies?severity=critical&per_page=30&sort=published&direction=desc'` works unauthenticated and was the only weekend-capable sweep. | 2026-11-25 intel fire (v4.25): recipe: `python3 tools/fetch_source.py url --direct "https://api.github.com/repos/<org>/<repo>/security-advisories?per_page=100&state=published"` returns GHSA records with no key and no reader credit (per_page=30 truncates a batch of 18+).

## github-blog-git — GitHub Blog (Git security announcements) [standard/active, rotation, lookback 37 h, bridge, rel A]
url https://github.blog/open-source/git/
notes …b Enterprise Server builds; the 2026-11-10 release was dropped by one fire and missed by the rest because no source in the store follows Git itself. | Fetch: `extract <URL>` of the announcement post. | Added 2026-11-14 as a candidate (promote to active after 3 contributing runs). | 2026-11-15: promoted to active, cited by published entries from 3 or more distinct runs (state digest promotion_due).

## ibm-support-security-bulletins — IBM Support security bulletins [standard/active, rotation, lookback 38 h, bridge, rel A]
url https://www.ibm.com/support/pages/security-bulletin-ibm-mq-vulnerable-unauthenticated-remote-code-execution-cve-2026-10747 · recipe `extract https://www.ibm.com/support/pages/security-bulletin-ibm-mq-vulnerable-unauthenticated-remote-code-execution-cve-2026-10747`
notes …26-11-08T1309Z-audit): The record pins one bulletin and has no listing transport, so IBM's two API Connect bulletins of 2026-11-05 reached no fire. Working route: the ENISA EUVD score search (`url --direct 'https://euvdservices.enisa.europa.eu/api/search?fromScore=9&toScore=10&fromDate=<from>&toDate=<to>&size=100&page=<n>'`) for IBM rows, then `extract https://www.ibm.com/support/pages/node/<id>`.

## msrc-blog — Microsoft Security Response Center (MSRC) [standard/active, rotation, lookback 37 h, bridge, rel A]
url https://www.microsoft.com/en-us/msrc/blog
notes …d 0 bytes in a probe when the jina key pool answered HTTP 402; retry after the pool is refilled or read posts with `extract`. | 2026-12-03 (platform review, v4.64): fetch_method webfetch -> bridge: the health check reads it inside the container (extract+direct), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## openjdk-vulnerability-advisories — OpenJDK Vulnerability Advisories [standard/candidate, rotation, lookback 35 h, bridge, rel A]
url https://openjdk.org/groups/vulnerability/advisories/
notes …-25 (2026-10-25T0256Z-intel): S1 candidate: first-party advisory of record for OpenJDK, quarterly on the third Tuesday plus off-cycle pages; the 2026-10-24 advisory for CVE-2026-114820 carried the exact affected builds before any news outlet covered the second Oracle alert. Pages read cleanly with `extract`; the index lists no hrefs in extracted form, so drill by date slug (advisories/YYYY-MM-DD).

## redhat-product-security-cve — Red Hat Product Security (CVE pages and RHSA errata) [standard/active, rotation, lookback 37 h, bridge, rel A]
url https://access.redhat.com/security/cve/cve-2026-123710
notes …ccess.redhat.com/hydra/rest/securitydata/cve/<CVE>.json and security.access.redhat.com/data/csaf/v2/vex/<year>/<cve>.json; `extract` drops CVE and fix lists on errata pages, use `url --direct` there. | Added 2026-11-14 as a candidate (promote to active after 3 contributing runs). | 2026-11-15: promoted to active, cited by published entries from 3 or more distinct runs (state digest promotion_due).

## synacktiv — Synacktiv Publications [standard/active, rotation, lookback 40 h, bridge, rel B]
url https://www.synacktiv.com/publications.html · recipe `sitemap https://www.synacktiv.com/sitemap.xml --prefix https://www.synacktiv.com/publications/`
probe: baseline — first read of a sitemap without dates: its 241 pages are recorded, and the next fire's probe lists the pages added since
notes …s read and lists the pages added since (slug titles, take each page's date from the page). The first read only records the pages. | 2026-12-03 (platform review, v4.64): fetch_method webfetch -> bridge: the health check reads it inside the container (health_cmd), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## enisa-euvd window (read by the planner: do not fetch the listings again)
Triage these lines like probe items: drill a record only when its product and mechanics can clear PD-11 (pre-auth, internet-facing class, exploited, a constituency product), through the vendor advisory its record references. A CVE already in cves_seen is covered ground: `coverage_lookup.py check` before treating it as new.
critical (9.0+) published 2026-12-03T00:55 to 2026-12-04T03:55 UTC: 59 record(s), 58 with no CVE in cves_seen, 5 of them already triaged by an earlier fire
  - IBM: 9 records, max 9.9, IBM Aspera HTTP Gateway; IBM Concert; IBM Financial Transaction Manager (FTM); IBM Langflow OSS · CVE-2026-108183, CVE-2026-115550, CVE-2026-115555, CVE-2026-119356, CVE-2026-125618, CVE-2026-18155, CVE-2026-18158, CVE-2026-18160, CVE-2026-18168 · ref https://www.ibm.com/support/pages/node/7298070 (a vendor batch: read the vendor's own bulletin, not each record)
  - Veeam: 8 records, max 9.5, Samsung Open Source One; Veeam Backup and Replication · CVE-2026-105479, CVE-2026-107668, CVE-2026-107670, CVE-2026-108144, CVE-2026-108145, CVE-2026-87904, CVE-2026-93025, CVE-2026-93027 · ref https://www.veeam.com/kb4948 (a vendor batch: read the vendor's own bulletin, not each record)
  - Synology: 5 records, max 9.9, Synology Central Management System · CVE-2026-13660, CVE-2026-18919, CVE-2026-19214, CVE-2026-19215, CVE-2026-19216 · ref https://www.synology.com/en-global/security/advisory/Synology_SA_26_24 (a vendor batch: read the vendor's own bulletin, not each record)
  - Zimbra: 5 records, max 9.8, Synacor Zimbra Collaboration Suite (ZCS) · CVE-2026-137834, CVE-2026-137835, CVE-2026-137836, CVE-2026-137837, CVE-2026-93646 · ref https://github.com/jburgess-r7/zimbra-vulnerability-tracker (a vendor batch: read the vendor's own bulletin, not each record)
  - EUVD-2026-143799 CVE-2026-139934 9.8 · Microsoft Azure API Management (APIM) - · published 2026-12-03T23:20 · ref https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-139934 · Incorrect authorization in Azure API Management allows an unauthorized attacker to elevate privileges over a network.
  - EUVD-2026-143798 CVE-2026-118743 9.6 · Microsoft Copilot 1.0.0 <1.0.03567.57216 · published 2026-12-03T23:20 · ref https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-118743 · Server-side request forgery in Microsoft Copilot allows an authorized attacker to elevate privileges over a network.
  - EUVD-2026-143797 CVE-2026-133300 10.0 · Microsoft Azure Center for SAP Solutions - · published 2026-12-03T23:20 · ref https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-133300 · Incorrect authorization in Azure Center for SAP Solutions allows an unauthorized attacker to execute code over a network
  - EUVD-2026-143674 CVE-2026-143935 9.4 · Edimax BR-6208AC 1.03 · published 2026-12-03T20:15 · ref https://vuldb.com/vuln/448875 · A vulnerability has been found in Edimax BR-6208AC 1.03. This affects the function formWlbasic of the file /goform/formW
  - EUVD-2026-143671 CVE-2026-143883 9.4 · Edimax BR-6208AC 1.03 · published 2026-12-03T20:00 · ref https://vuldb.com/vuln/448874 · A flaw has been found in Edimax BR-6208AC 1.03. The impacted element is the function formAccept of the file /goform/form
  - EUVD-2026-143998 CVE-2026-105103 9.8 · Elinktek UZ801 4G LTE USB Dongle ≤UFI003S_V03_ZX_DD_250226 · published 2026-12-04T02:10 · ref https://github.com/BlackHatExploitation/uz801-backdoor-research · A backdoor in Elinktek UZ801 4G LTE USB Dongle firmware UFI003S_V03_ZX_DD_250226 and earlier allows the manufacturer to 
  - EUVD-2026-143999 CVE-2026-105104 9.8 · Elinktek UZ801 4G LTE USB Dongle ≤UFI003S_V03_ZX_DD_250226 · published 2026-12-04T02:13 · ref https://github.com/BlackHatExploitation/uz801-backdoor-research · Use of hard-coded credentials in Elinktek UZ801 4G LTE USB Dongle firmware UFI003S_V03_ZX_DD_250226 and earlier allows u
  - EUVD-2026-142453 CVE-2026-142708 9.4 · TRENDnet TEW-821DAP 1.12B01 · published 2026-12-03T07:30 · ref https://vuldb.com/vuln/448235 · A flaw has been found in TRENDnet TEW-821DAP 1.12B01. The affected element is the function icp_upload_img of the file /i
  - EUVD-2026-142539 CVE-2026-142709 9.4 · TRENDnet TEW-821DAP 1.12B01 · published 2026-12-03T07:45 · ref https://vuldb.com/vuln/448236 · A vulnerability has been found in TRENDnet TEW-821DAP 1.12B01. The impacted element is an unknown function of the file /
  - EUVD-2026-143840 CVE-2026-144500 9.2 · esa asn1scc <4.7.0.1 · published 2026-12-03T23:33 · ref https://github.com/esa/asn1scc/issues/367 · ASN1SCC before 4.7.0.1 contains a buffer overflow vulnerability in Xer_DecodePrimitiveElement() in asn1crt/asn1crt_encod
  - EUVD-2026-143801 CVE-2026-144499 9.2 · esa asn1scc <4.7.0.1 · published 2026-12-03T23:28 · ref https://github.com/esa/asn1scc/issues/367 · ASN1SCC before 4.7.0.1 contains an out-of-bounds write vulnerability in the SequenceOf_decode template in StgC/xer_c.stg
  - EUVD-2026-143095 CVE-2026-115689 9.1 · Apache Software Foundation Apache Camel 4.19.0 <4.22.3; Apache Software Foundation Apache Camel 4.0.0 <4.18.6; Apache Software Foundation Apache Camel 4.23.0 <4.24.0 · published 2026-12-03T12:10 · ref https://camel.apache.org/security/CVE-2026-115689.html · Improper Authentication vulnerability in Apache Camel Netty HTTP component. This issue affects Apache Camel: from 4.0.0 
  - EUVD-2026-143955 CVE-2026-141488 9.2 · EnterpriseDB EDB Postgres AI Agent Factory for AWS Marketplace 1.0 <1.4; EnterpriseDB AIDB 7.7.0 <7.9.0 · published 2026-12-04T00:53 · ref https://www.enterprisedb.com/docs/security/advisories/cve2026141488/ · The AIDB MCP endpoint (edb-endpoints) in AIDB 7.7.0 through 7.8.0 authenticates HTTP Basic credentials by opening a Post
  - EUVD-2026-142449 CVE-2026-60051 9.3 · Helmholz REX200/REX250 6.0.0 <9.0.0; MB connect line mbNET/mbNET.rokey 6.0.0 <9.0.0; MB connect line mbNET.mini 3.0.0 <3.0.4 · published 2026-12-03T07:28 · ref https://www.certvde.com/en/advisories/VDE-2026-080/ · An unauthenticated remote attacker can use static login data for the devices MQTT service allowing changing arbitrary de
  - EUVD-2026-143419 CVE-2026-77291 9.3 · JanssenProject jans < 2.2.0 · published 2026-12-03T15:34 · ref https://github.com/JanssenProject/jans/security/advisories/GHSA-vxgw-mxhf-2m6f · The Janssen Project is an open-source identity and access management (IAM) platform. Prior to version 2.2.0, there is a 
  - EUVD-2026-143415 CVE-2026-143825 9.3 · NetEase AcFilter64 2.0.1.7 · published 2026-12-03T15:30 · ref https://vuldb.com/vuln/448599 · A vulnerability was identified in NetEase AcFilter64 2.0.1.7. The impacted element is an unknown function in the library
  - EUVD-2026-143363 CVE-2026-143966 9.3 · Nik Neural AI Inc. Nik Voice Ticketing AI <1.2.5 · published 2026-12-03T14:06 · ref https://plugins.trac.wordpress.org/changeset/3740426/nik-voice-ticketing-ai · Nik Voice Ticketing AI before 1.2.5 contains an unrestricted file upload vulnerability that allows unauthenticated attac
  - EUVD-2026-142550 CVE-2026-88253 9.8 · Google Android T7255; Google Android T618; Google Android T7280 · published 2026-12-03T08:02 · ref https://www.unisoc.com/en/support/product-security-bulletin/2128398695324090369 · Memory Corruption when processing a malformed JPEG image due to a missing bounds check.
  - EUVD-2026-143537 CVE-2026-144304 9.1 · certifi python-certifi 2019.03.09, < 2026.10.18 · published 2026-12-03T17:53 · ref https://github.com/certifi/python-certifi/security/advisories/GHSA-6q48-6c7w-9gw2 · Certifi is a curated collection of Root Certificates for validating the trustworthiness of SSL certificates while verify
  - EUVD-2026-123702 CVE-2026-65840 9.6 · getfider fider < 0.36.0 · published 2026-12-03T17:24 · ref https://github.com/getfider/fider/security/advisories/GHSA-vxjw-gv4f-vq58 · Fider: Multi-tenant verification-key bypass enables cross-tenant account takeover
  - EUVD-2026-143769 CVE-2026-77308 9.3 · in-toto witness < 0.11.0 · published 2026-12-03T22:42 · ref https://github.com/in-toto/witness/security/advisories/GHSA-ggg4-v8vp-jxqh · Witness is a pluggable framework for software supply chain risk management. Prior to version 0.11.0, the witness CLI aut
  - EUVD-2026-143868 CVE-2026-144579 9.2 · lexiforest curl_cffi 0.15.0 ≤0.17.0 · published 2026-12-04T01:09 · ref https://github.com/lexiforest/curl_cffi/blob/v0.17.0/curl_cffi/requests/utils.py#L838-L841 · curl_cffi 0.15.0 through 0.17.0 contains a server-side request forgery protection bypass in allow_redirects='safe' mode 
  - EUVD-2026-143345 CVE-2026-133343 9.3 · onlinecommunityhub.nl ochSubscriptions extension for Joomla 1.0.0-6.1.0 · published 2026-12-03T13:38 · ref https://onlinecommunityhub.nl/joomla-extensions/ochsubscriptions-pkg · Joomla Extension - onlinecommunityhub.nl - Unauthenticated SQL injection in products and categories views in ochSubscrip
  - EUVD-2026-143443 CVE-2026-144233 9.1 · rabbitmq-server 4.3.3 <4.3.8; rabbitmq-server 4.4.0 <4.4.1; rabbitmq-server 4.2.9 <4.2.13 · published 2026-12-03T15:58 · ref https://github.com/rabbitmq/rabbitmq-server/security/advisories/GHSA-cfvg-5q96-8mhm · RabbitMQ rabbitmq-server 4.2.9 before 4.2.13, 4.3.3 before 4.3.8, and 4.4.0 before 4.4.1 lacks caller authentication on 
  - EUVD-2026-143849 CVE-2026-144598 9.2 · sysadminsmedia homebox 0.22.0-rc.2 ≤0.27.1 · published 2026-12-04T01:08 · ref https://github.com/sysadminsmedia/homebox/blob/v0.27.1/backend/internal/core/services/service_user.go#L480-L510 · Homebox 0.22.0-rc.2 through 0.27.1 contains an authentication bypass vulnerability in UserService.LoginOIDC that allows 
  - EUVD-2026-142420 CVE-2026-141455 9.8 · xylus WP Event Aggregator: Import Eventbrite events, Meetup events, social events and any iCal Events into Event Calendar ≤1.9.5 · published 2026-12-03T06:49 · ref https://www.wordfence.com/threat-intel/vulnerabilities/id/bbb8c91c-769f-49a0-9f71-8a0183b195a6?source=cve · The WP Event Aggregator: Import Eventbrite events, Meetup events, social events and any iCal Events into Event Calendar 
  - triaged and dropped by 2026-12-03T0356Z-intel (5, not covered since): CVE-2026-121835 (IBM VIOS), CVE-2026-75119 (IBM iDb2 Mirror for i), CVE-2026-119106 (IBM AIX), CVE-2026-13136 (Synology MailPlus Server), CVE-2025-15660 (Synology MailPlus Server). Re-open one only on a new fact (exploitation, a vendor advisory, a PoC).
exploited listing, updated in the window: 3 record(s)
  - EUVD-2026-143373 CVE-2026-87887 7.5 · Acronis · published 2026-12-03T14:18 · exploited since 2026-12-03 · ref https://security-advisory.acronis.com/advisories/SEC-12645 · Sensitive information disclosure due to improper authorization. The following products are affected: Acronis Backup plug
  - EUVD-2026-139619 CVE-2026-129243 8.8 · geoserver · published 2026-11-30T17:39 · exploited since 2026-11-27 · ref https://github.com/geoserver/geoserver/security/advisories/GHSA-rv5g-g2r9-58rj · GeoServer is an open source server that allows users to share and edit geospatial data. Prior to "org.geoserver:gs-ows"  · in cves_seen since 2026-11-25
  - EUVD-2026-139618 CVE-2026-120705 8.6 · geoserver · published 2026-11-30T17:39 · exploited since 2026-11-27 · ref https://github.com/geoserver/geoserver/security/advisories/GHSA-39mw-5chv-jh47 · GeoServer is an open source server that allows users to share and edit geospatial data. Prior to "org.geoserver:gs-wfs-c · in cves_seen since 2026-11-25
already in cves_seen (1): CVE-2026-93648 (2026-12-02)

# Revised advisories behind covered entries — 6 changed of 106 watched (0 seeded, 1 unreadable, 1 partial, 98 unchanged)

Each page below is cited by the named entry and changed since the fire named read it. The fresh read is in this run's cache (`fetch_source.py --run <run-id> extract <URL>` serves it without a download). Triage each on its added lines first: return an `update-of:<entry-id>` item only when the change moves what a defender does (exploitation status or attribution, a fixed version added or replaced, newly affected products or versions, severity, a workaround withdrawn), after checking the entry does not already carry it, and name the revision as the page prints it. Navigation, styling and re-dated boilerplate are dropped. Removed lines are counted, never stored (a snapshot keeps line hashes only, so no file holds the old text): compare the added lines with the entry's own wording, and `--grep` the cached page for the rest (`fetch_source.py --run <run-id> --grep '<regex>' cached <URL>`). Record the outcome in one source_ledger row `{ id: revision-watch, attempted: true, in_horizon_items: <changed>, returned: <items>, note: "<host>: <one-word reason>; …" }`.

## https://access.redhat.com/hydra/rest/securitydata/cve/CVE-2026-99362.json
entries 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root · +1/−0 lines since 2026-12-03T0356Z-intel (2026-12-03)
  + "fix_state": "Not affected",

## https://fortiguard.fortinet.com/psirt/FG-IR-26-278
entries 2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce · +1/−1 lines since 2026-12-02T1611Z-intel (2026-12-02)
  + 2026-12-02: Products under investigation list updated

## https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-nginx-nov-2026-e8jska2s
entries 2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws · +5/−4 lines since 2026-12-02T1611Z-intel (2026-12-02)
  + 10.7.1 (Dec 2026)Nexus 7000 Series Switches Not affected - Nexus 9000 Series Fabric Switches in ACI mode Not affected - Secure Firewall Adaptive Security Appliance (ASA) Software Not affected - Secure Firewall Management
  + 12.0.1 (Nov 2026)Crosswork Network Controller [CSCwx99620](https://bst.cloudapps.cisco.com/bugsearch/bug/CSCwx99620)8.0.0 (Jan 2027) License (Smart Software Manager) On-Prem [CSCwx92359](https://bst.cloudapps.cisco.com/b
  + 26.2.2 (Dec 2026)Private 5G [CSCwx92327](https://bst.cloudapps.cisco.com/bugsearch/bug/CSCwx92327)11.83 (TBD) Unified Computing Intersight Virtual Appliance [CSCwx92113](https://bst.cloudapps.cisco.com/bugsearch/bug/CSCw
  + 26.08-01 (Dec 2026)Vulnerability Management (formerly Kenna.VM) Affected 1.30.7 (Nov 2026) Webex Assistant for Meetings Affected 1.15.16 (Nov 2026) Webex Calling Affected Release no. TBD Webex Engage Administrator Consol
  + - Version Description Section Status Date 1.9 Changed UCS Director from affected to not affected. Added Intersight. Updated fixed release information. Affected Products Interim 2026-DEC-03 1.8 Added affected products and

## https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-oct2026-node-js-Jj3SQ19u
entries 2026-11-07/cve-2026-111497-brotli-desigo-cc-mitel-openscape-cisco-duo · +5/−6 lines since 2026-12-02T1611Z-intel (2026-12-02)
  + 10.7.1 (Dec 2026)Nexus 9000 Series Switches in standalone NX-OS (Guest Shell) [CSCwx56979](https://bst.cloudapps.cisco.com/bugsearch/bug/CSCwx56979)[Guestshell 4.9](https://www.cisco.com/c/en/us/td/docs/dcn/nx-os/nexus90
  + - Version Description Section Status Date 1.16 Updated NX-OS Software fixed release dates. Affected Products Final 2026-NOV-03 1.15 Updated product lists and statuses. Changed the advisory status to final. Header and Aff
  + 10.5.7 (Dec 2026)
  + 10.6.5 (Jan 2027)
  + 10.7.1 (Dec 2026)Private 5G [CSCwx48976](https://bst.cloudapps.cisco.com/bugsearch/bug/CSCwx48976)22.23.4 (TBD) Ultra Cloud Core - Redundancy Configuration Manager 26.04 Unified Computing Intersight Virtual Appliance 1.1

## https://security-tracker.debian.org/tracker/CVE-2026-99362
entries 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root · +2/−1 lines since 2026-12-02T1823Z-intel (2026-12-02)
  + | | forky | 7.3.6-1 | fixed |
  + | | sid | 7.3.7-1 | fixed |

## https://www.vulncheck.com/advisories/vbulletin-before-6.2.2-patch-level-1-6.2.3-patch-level-1-and-6.2.4-patch-level-1-unauthenticated-rce-via-php-object-injection-vbulletin2shell
entries 2026-12-02/vbulletin2shell-cve-2026-137330-unauthenticated-one-request · +2/−0 lines since 2026-12-02T1823Z-intel (2026-12-02)
  + - VulnCheck KEV
  + [This advisory is in the VulnCheck KEV database](https://api.vulncheck.com/v3/index/vulncheck-kev?cve=CVE-2026-137330)

Unreadable this fire (the snapshot keeps the last good read; open one by hand only when its entry's exploitation or fix status rests on it): https://www.baselland.ch/politik-und-behorden/direktionen/sicherheitsdirektion/amt_fuer_migration/bewilligungen/faq-data/ (fetch_source: all transports failed for https://www.baselland.ch/politik-und-behorden/direktionen/sicherheitsdirektion/amt_fuer_migration/bewilligungen/faq-data)

1 GitHub advisories came back without the API record their snapshot carries: not compared this fire, their last full snapshots stand. Nothing to open.

# Your mission (S1)

Which vulnerabilities entered *confirmed* in-the-wild exploitation in-window? Which new flaws carry the imminent-exploitation profile (pre-auth RCE on an exposed edge class plus a public PoC plus verified scanning, or mechanics that force the timeline)? A flaw the regular patch cycle handles is a one-line drop. For every scheduled multi-product release in the window (Patch Tuesday, Oracle, SAP, Adobe, Fortinet, Ivanti, Cisco bundles, a CERT's multi-product bundle), which CVEs are exploited, publicly disclosed, or pre-auth network-reachable at CVSS ≥ 9.0? Each returns as an item or with a one-line drop reason, read from the vendor's own structured table (risk matrix, CSAF, update guide: for Microsoft one `msrc triage <YYYY-Mon>` prints every row at this bar, v4.115, and for Oracle one `oracle triage <YYYY-Mon>`, v4.117). Did a vendor or CERT revise an advisory a recent entry cites, or one behind an entry that still marks a CVE no-patch (replaced hotfix, new exploitation status, incomplete fix)? The revision watch at the end of your slice answers it mechanically: every cited advisory that changed since an earlier fire read it, with the lines the publisher added. Each one that moves what a defender does is an `update-of` item. Watchlisted products (the definition's § Organization watchlist duties). Shape: exploitation ground truth first (KEV, EUVD), then advisories and exploit research. Every candidate CVE pivots to the vendor advisory for component, prerequisites, affected and fixed versions, exploitation status with the named cluster, and passages.

# Slice S1 — 37 records (window 168 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row). An item marked `[covered? <term> → <entry>]` names a story that in-window entry carries (its parenthesis: whether the entry cites this publisher, and whether the item is dated after the entry's last update, v4.122): open it only when its title promises a development the entry lacks, which an uncited publisher or a later date makes likely (`coverage_lookup.py check` prints the entry), and when the term is a false match, triage it as new. A mark reading `<CVE> (older entry)` names an entry outside the coverage window that carries the CVE: news on it is most likely a development, an update record on that entry when it clears PD-11.

## advisories-ncsc-nl — NCSC-NL — Security Advisories [essential/active, essential, lookback 168 h, rss, rel A]
url https://advisories.ncsc.nl/rss/advisories
probe: new, 3 unseen in-window item(s), 1 already cited, 21 triaged and dropped by an earlier fire (`--items advisories-ncsc-nl` lists them) · the feed reaches back only to 2026-12-16T13:55Z: read the listing for what the source published between the lookback start and then
  - 2026-12-16 NCSC-2026-0574 [1.00] [M/H] Kwetsbaarheden verholpen in Oracle Communications <https://advisories.ncsc.nl/advisory?id=NCSC-2026-0574>
  - 2026-12-16 NCSC-2026-0573 [1.00] [M/H] Kwetsbaarheden verholpen in Oracle Hyperion <https://advisories.ncsc.nl/advisory?id=NCSC-2026-0573>
  - 2026-12-16 NCSC-2026-0572 [1.00] [M/H] Kwetsbaarheden verholpen in Oracle Commerce <https://advisories.ncsc.nl/advisory?id=NCSC-2026-0572>
notes … which burns reader credit. | 2026-10-22 (S1): advisories.ncsc.nl/advisory?id=<id> renders only a redirect to the SPA home through `extract`; `ncsc-nl csaf <id>` returns the full advisory and is the working read. | 2026-12-05 v4.67: `extract https://advisories.ncsc.nl/advisory?id=<id>` reads the advisory through its CSAF and caches it under that URL; `ncsc-nl csaf <id>` caches the same text there.

## anssi-fr — ANSSI / CERT-FR [essential/active, essential, lookback 168 h, api, rel A]
url https://www.cert.ssi.gouv.fr/ · feed https://www.cert.ssi.gouv.fr/feed/
probe: new, 3 unseen in-window item(s), 1 already cited, 10 triaged and dropped by an earlier fire (`--items anssi-fr` lists them)
  - 2026-12-17 Vulnérabilité dans Keycloak (17 décembre 2026) <https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1744/> [covered? keycloak → 2026-12-19/cve-2026-127227-red-hat-keycloak-external-identity-brokering (publisher not cited, older than its last update)]
  - 2026-12-17 Multiples vulnérabilités dans PHP (17 décembre 2026) <https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1743/>
  - 2026-12-15 Vulnérabilité dans GitLab (15 décembre 2026) <https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1738/>
notes …record every fire instead of waiting for rotation (40 dated items, newest 2026-12-01). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## bsi-de — BSI Germany — CERT-Bund WID [essential/active, essential, lookback 168 h, rss, rel A]
url https://wid.cert-bund.de/content/public/securityAdvisory/rss · recipe `bsi-rss --hours 48 --feed`, probed as `bsi-rss --hours 169 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 121 unseen in-window item(s), 1 already cited, 47 triaged and dropped by an earlier fire (`--items bsi-de` lists them)
  - 2026-12-18 [NEU] [kritisch] ServiceNow AI Platform: Mehrere Schwachstellen (WID-SEC-2026-5413) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5413>
  - 2026-12-18 [NEU] [mittel] VMware Tanzu Spring Cloud, Boot, Framework, Security: Mehrere Schwachstellen (WID-SEC-2026-5412) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5412>
  - 2026-12-18 [NEU] [kritisch] PingIdentity PingAM: Schwachstelle ermöglicht Privilegieneskalation (WID-SEC-2026-5411) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5411> [covered? pingam → 2026-12-18/cve-2026-133146-ping-identity-pingam-a-registered-username (publisher not cited, dated after its last update)]
  - 2026-12-18 [NEU] [kritisch] SonicWall SMA: Schwachstelle ermöglicht Umgehen von Sicherheitsvorkehrungen (WID-SEC-2026-5410) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5410>
  - 2026-12-18 [NEU] [mittel] HAProxy: Mehrere Schwachstellen ermöglichen Denial of Service (WID-SEC-2026-5409) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5409>
  - 2026-12-18 [NEU] [hoch] Fleet: Mehrere Schwachstellen (WID-SEC-2026-5408) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5408>
  - 2026-12-18 [NEU] [mittel] Mattermost: Mehrere Schwachstellen ermöglichen nicht spezifizierten Angriff (WID-SEC-2026-5407) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5407>
  - 2026-12-18 [NEU] [mittel] Wazuh: Schwachstelle ermöglicht Manipulation von Daten (WID-SEC-2026-5406) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5406>
  - 2026-12-18 [NEU] [kritisch] xwiki: Mehrere Schwachstellen ermöglichen Codeausführung (WID-SEC-2026-5405) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5405>
  - 2026-12-18 [NEU] [mittel] Sonatype Nexus Repository Manager: Schwachstelle ermöglicht Offenlegung von Informationen (WID-SEC-2026-5404) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5404>
  - 2026-12-18 [NEU] [hoch] LiteLLM: Mehrere Schwachstellen (WID-SEC-2026-5403) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5403>
  - 2026-12-18 [NEU] [mittel] OpenBao: Mehrere Schwachstellen (WID-SEC-2026-5402) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5402>
  - … 109 more: `python3 tools/plan_sweep.py <run-id> --items bsi-de`
notes …ortal URL>` reads a WID-SEC advisory through its CSAF (notes, products, CVEs, references, revision history) and caches it under the portal URL entries cite; `bsi-csaf <id>` caches the same text there.

## cert-eu — CERT-EU [essential/active, essential, lookback 168 h, api, rel A]
url https://cert.europa.eu/publications/security-advisories · feed https://cert.europa.eu/publications/security-advisories-rss
probe: quiet, 0 unseen in-window item(s), 2 triaged and dropped by an earlier fire (`--items cert-eu` lists them) — 2 in-window item(s), all already cited or triaged by an earlier fire

## cert-pl — CERT Polska / NASK [essential/active, essential, lookback 168 h, rss, rel A]
url https://cert.pl/en/news/ · feed https://cert.pl/en/rss.xml
probe: quiet, 0 unseen in-window item(s), 7 triaged and dropped by an earlier fire (`--items cert-pl` lists them) — 7 in-window item(s), all already cited or triaged by an earlier fire

## cisa-advisories — CISA Cybersecurity Advisories [essential/active, essential, lookback 168 h, bridge, rel A]
url https://www.cisa.gov/news-events/cybersecurity-advisories · feed https://www.cisa.gov/cybersecurity-advisories/all.xml · recipe `cisa csaf-recent 10`
probe: new, 6 unseen in-window item(s), 2 already cited, 22 triaged and dropped by an earlier fire (`--items cisa-advisories` lists them) · the feed reaches back only to 2026-12-15T12:00Z: read the listing for what the source published between the lookback start and then
  - 2026-12-15 Siemens SICAM FCM Configurator <https://www.cisa.gov/news-events/ics-advisories/icsa-26-349-12>
  - 2026-12-15 Siemens SIMATIC S7-1500 <https://www.cisa.gov/news-events/ics-advisories/icsa-26-349-15>
  - 2026-12-15 Siemens Private Mendix Platform <https://www.cisa.gov/news-events/ics-advisories/icsa-26-349-09>
  - 2026-12-15 Siemens SIMATIC S7 PLCs Web Server <https://www.cisa.gov/news-events/ics-advisories/icsa-26-349-14>
  - 2026-12-15 Advance Care IP Nurse Call System <https://www.cisa.gov/news-events/ics-medical-advisories/icsma-26-349-01>
  - 2026-12-15 Siemens Building X Access for Android/iOS <https://www.cisa.gov/news-events/ics-advisories/icsa-26-349-06>
notes …d hrefs. Ten rows cover about two weeks, so an intel window needs page 0 only and an audit sweep pages 0 and 1. | 2026-12-02 (platform review) all.xml lists alerts as well as advisories: read 2026-12-02 it carries the 2026-11-30 agentic-framework alert and the KEV-addition alerts, so no separate alerts feed is needed. The direct read works again, and the probe swept it as quiet in the 13:25Z fire.

## cisa-kev — CISA Known Exploited Vulnerabilities Catalog [essential/active, essential, lookback 168 h, api, rel A]
url https://www.cisa.gov/known-exploited-vulnerabilities-catalog
notes ….08.18 and the four 2026-08-18 additions; the feed path works when every cisa.gov HTML path 403s. | 2026-09-30 (v4.18): KEV stays on `cisa-kev`, which reads in-container with no reader. CLAUDE.md now allows WebFetch on cisa.gov pages that have no structured recipe (news, alerts, directives), so the older 'Do NOT call WebFetch on cisa.gov' line applies to the KEV feed only. (2026-09-30T0634Z-audit)

## enisa-euvd — ENISA EU Vulnerability Database (EUVD) [essential/active, essential, lookback 168 h, api, rel A]
url https://euvd.enisa.europa.eu/ · recipe `enisa-euvd window --hours 48`
notes …ads the window itself with `fetch_source.py enisa-euvd window --hours <window>` (the search API paged, every record at 9.0+ published in the window plus the exploited listing's updates, compact rows) and closes slice.S1.md with it, CVEs already in cves_seen folded. The `recent` listings return eight rows each and are a spot check only. Drill a row through the vendor advisory its record references.

## ncsc-ch-security-hub — NCSC Switzerland — Cyber Security Hub (CSH) / GovCERT.ch [essential/active, essential, lookback 168 h, api, rel A]
url https://security-hub.ncsc.admin.ch/#/dashboard · recipe `ncsc-csh recent 1 --json`, probed as `ncsc-csh recent 60 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: quiet, 0 unseen in-window item(s), 2 already cited, 5 triaged and dropped by an earlier fire (`--items ncsc-ch-security-hub` lists them) — 7 in-window item(s), all already cited or triaged by an earlier fire

## ncsc-uk — NCSC UK [essential/active, essential, lookback 168 h, bridge, rel A]
url https://www.ncsc.gov.uk/section/keep-up-to-date/reports-advisories · feed https://www.ncsc.gov.uk/api/1/services/v1/all-rss-feed.xml
probe: quiet, 0 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items ncsc-uk` lists them) — 1 in-window item(s), all already cited or triaged by an earlier fire

## watchtowr — watchTowr Labs [essential/active, essential, lookback 168 h, rss, rel B]
url https://labs.watchtowr.com/ · feed https://labs.watchtowr.com/rss/
probe: quiet, 0 unseen in-window item(s) — newest item 2026-11-05
notes …`extract` reads it); the labs RSS feed does not carry them, so the feed under-collects. | 2026-12-13 2026-12-13 audit: RSS reads; newest post 2026-11-05, so the publisher was quiet through the window.

## fortinet-psirt — Fortinet FortiGuard PSIRT advisories [essential/active, essential, lookback 168 h, rss, rel A]
url https://fortiguard.fortinet.com/psirt · feed https://filestore.fortinet.com/fortiguard/rss/ir.xml
probe: quiet, 0 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items fortinet-psirt` lists them) — 1 in-window item(s), all already cited or triaged by an earlier fire

## msrc-update-guide — Microsoft Security Response Center, Security Update Guide [essential/active, essential, lookback 168 h, api, rel A]
url https://msrc.microsoft.com/update-guide · recipe `msrc recent 10`, probed as `msrc recent 60 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 2 unseen in-window item(s), 1 already cited, 26 triaged and dropped by an earlier fire (`--items msrc-update-guide` lists them)
  - 2026-12-17 CVE-2026-109500 Microsoft Office Word Remote Code Execution Vulnerability (CVSS 7.5) (revised: Information published.) <https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-109500>
  - 2026-12-17 CVE-2026-110054 Microsoft Office Word Remote Code Execution Vulnerability (CVSS 8.8) (revised: Information published.) <https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-110054>
notes … every row of its seven-day window and ranks those rows first, so the twelve the slice shows on a Patch Tuesday (about 1,100 rows) lead with the zero-day. Never `msrc cvrf` for a triage (about 40 MB).

## paloalto-psirt — Palo Alto Networks Security Advisories [essential/active, essential, lookback 168 h, rss, rel A]
url https://security.paloaltonetworks.com/ · feed https://security.paloaltonetworks.com/rss.xml
probe: quiet, 0 unseen in-window item(s), 1 already cited, 6 triaged and dropped by an earlier fire (`--items paloalto-psirt` lists them) — 7 in-window item(s), all already cited or triaged by an earlier fire

## apple-security — Apple Security Advisories [standard/active, new, lookback 168 h, bridge, rel A]
url https://support.apple.com/en-us/100100 · recipe `enisa-euvd vendor Apple --days 7 --feed`, probed as `enisa-euvd vendor Apple --days 7 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: partial, 0 unseen in-window item(s), 6 triaged and dropped by an earlier fire (`--items apple-security` lists them) — every item the feed holds is cited or triaged, but it reaches back only to 2026-12-14T21:22Z · the feed reaches back only to 2026-12-14T21:22Z: read the listing for what the source published between the lookback start and then
notes …s records within hours of the advisory and at any score, where the S1 EUVD window stops at 9.0. Read the advisory the item links. | 2026-12-03 (platform review, v4.64): fetch_method webfetch -> bridge: the health check reads it inside the container (health_cmd), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## chrome-releases — Chrome Releases (Security Updates) [standard/active, new, lookback 168 h, rss, rel A]
url https://chromereleases.googleblog.com/ · feed https://feeds.feedburner.com/GoogleChromeReleases · recipe `extract https://chromereleases.googleblog.com/search/label/Stable%20updates`
probe: new, 1 unseen in-window item(s), 16 triaged and dropped by an earlier fire (`--items chrome-releases` lists them)
  - 2026-12-17 Chrome for Android Update <https://chromereleases.googleblog.com/2026/12/chrome-for-android-update_01616861603.html>
notes …m/2026/11/stable-channel-update-for-desktop.html) reads the full release notes. | 2026-11-23 run (2026-11-23T0355Z-intel): the post feed 302s: use the feedburner feed plus a raw url fetch on the post.

## mysites-guru — mySites.guru (Joomla/WordPress fleet security) [standard/active, new, lookback 168 h, rss, rel B]
url https://mysites.guru/blog/ · feed https://mysites.guru/rss.xml
probe: new, 1 unseen in-window item(s), 1 already cited, 19 triaged and dropped by an earlier fire (`--items mysites-guru` lists them)
  - 2026-12-20 sigplus 1.5.0.310 quietly fixes a gallery path traversal in the Joomla extension <https://mysites.guru/blog/sigplus-1-5-0-310-security-release/>
notes …udits (2026-07-26, 08-02, 08-24) recovered a miss from this stream. `https://mysites.guru/rss.xml` returns HTTP 200 with dated items over direct transport (verified 2026-08-24). Do NOT re-pin to jina.

## snyk-research — Snyk Security Research [standard/active, new, lookback 168 h, rss, rel B]
url https://snyk.io/blog/ · feed https://snyk.io/blog/feed/
probe: new, 1 unseen in-window item(s), 3 triaged and dropped by an earlier fire (`--items snyk-research` lists them)
  - 2026-12-17 How to Evaluate Agentic Development Security Tools: Takeaways From Snyk Webinar Featuring Forrester <https://snyk.io/blog/evaluate-agentic-development-security-tools-forrester/>
notes …2026-09-29: rss_url pinned to https://snyk.io/blog/feed/ (fetch_method is rss but the feed lived only in the notes, so it never reached the research slice). (2026-09-29 operator-directed setup review)

## ibm-support-security-bulletins — IBM Support security bulletins [standard/active, new, lookback 168 h, bridge, rel A]
url https://www.ibm.com/support/pages/security-bulletin-ibm-mq-vulnerable-unauthenticated-remote-code-execution-cve-2026-10747 · recipe `enisa-euvd vendor IBM --days 7 --feed`, probed as `enisa-euvd vendor IBM --days 7 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 7 unseen in-window item(s), 24 triaged and dropped by an earlier fire (`--items ibm-support-security-bulletins` lists them)
  - 2026-12-17 IBM: IBM WebSphere Application Server - Liberty · 1 CVE(s) CVE-2026-136658 · max 7.7 <https://www.ibm.com/support/pages/node/7300691>
  - 2026-12-17 IBM: IBM WebSphere Application Server; IBM WebSphere Application Server - Liberty · 1 CVE(s) CVE-2026-148670 · max 8.7 <https://www.ibm.com/support/pages/node/7300800>
  - 2026-12-17 IBM: IBM Langflow OSS · 21 CVE(s) CVE-2026-127059, CVE-2026-127062, CVE-2026-128863, CVE-2026-128873 and 17 more · max 8.8 <https://www.ibm.com/support/pages/node/7299648>
  - 2026-12-17 IBM: IBM Langflow OSS · 15 CVE(s) CVE-2026-135900, CVE-2026-136176, CVE-2026-136203, CVE-2026-136205 and 11 more · max 8.8 <https://www.ibm.com/support/pages/node/7300040>
  - 2026-12-17 IBM: IBM Langflow OSS · 4 CVE(s) CVE-2026-141272, CVE-2026-141278, CVE-2026-141284, CVE-2026-141292 · max 7.5 <https://www.ibm.com/support/pages/node/7300041>
  - 2026-12-17 IBM: IBM Langflow OSS · 3 CVE(s) CVE-2026-133425, CVE-2026-134532, CVE-2026-136659 · max 8.8 <https://www.ibm.com/support/pages/node/7299741>
  - 2026-12-17 IBM: IBM SDK, Java Technology Edition · 7 CVE(s) CVE-2026-120510, CVE-2026-122089, CVE-2026-122092, CVE-2026-123825 and 3 more · max 8.8 <https://www.ibm.com/support/pages/node/7300500>
notes …| 2026-12-07 (platform review, v4.96): health_cmd set so the planner probes this record mechanically, tested live: IBM's EUVD records (28 in the 14 days to 2026-12-07), like the other feedless PSIRTs.

## bishopfox-blog — Bishop Fox [standard/active, new, lookback 168 h, rss, rel B]
url https://bishopfox.com/blog · feed https://bishopfox.com/feeds/blog.rss
probe: new, 2 unseen in-window item(s)
  - 2026-12-15 Pruebas de Seguridad en Snowflake: Metodología, Detecciones y Controles <https://bishopfox.com/blog/pruebas-de-seguridad-en-snowflake-metodología-detecciones-controles>
  - 2026-12-15 Snowflake Security Assessment: Methodology, Detections, and Controls <https://bishopfox.com/blog/snowflake-security-assessment-methodology-detections-controls>
notes … `extract <link>`; /feed/rss returns 404. Promote to active after 3 contributing runs. | 2026-10-20 (2026-10-20T0256Z-intel): promoted candidate -> active, sources.promotion_due (3 contributing runs).

## drupal-security — Drupal Security Team [standard/active, new, lookback 168 h, rss, rel A]
url https://www.drupal.org/security · feed https://www.drupal.org/security/all/rss.xml
probe: new, 7 unseen in-window item(s)
  - 2026-12-16 JSON:API Search API - Moderately critical - Information disclosure - SA-CONTRIB-2026-0421 <https://classic.drupal.org/sa-contrib-2026-0421>
  - 2026-12-16 REST Log - Moderately critical - Information disclosure - SA-CONTRIB-2026-0420 <https://classic.drupal.org/sa-contrib-2026-0420>
  - 2026-12-16 Key auth - Moderately critical - Access bypass - SA-CONTRIB-2026-0419 <https://classic.drupal.org/sa-contrib-2026-0419>
  - 2026-12-16 GraphQL Core Schema - Moderately critical - Information disclosure - SA-CONTRIB-2026-0418 <https://classic.drupal.org/sa-contrib-2026-0418>
  - 2026-12-16 JSON:API Resources - Critical - Information disclosure - SA-CONTRIB-2026-0417 <https://classic.drupal.org/sa-contrib-2026-0417>
  - 2026-12-16 GraphQL - Less critical - Access bypass - SA-CONTRIB-2026-0416 <https://classic.drupal.org/sa-contrib-2026-0416>
  - 2026-12-16 Drupal core - Critical - Information disclosure - SA-CORE-2026-020 <https://classic.drupal.org/sa-core-2026-020> [covered? drupal → 2026-12-17/drupal-core-sa-core-2026-020-cve-2026-154269-json-api-access (publisher not cited, older than its last update)]
notes …e to every in-container transport; the RSS feed https://www.drupal.org/security/all/rss.xml carries the risk line (score, exploit rating, affected versions, CVE) for each SA and is the working recipe.

## nextjs-blog — Next.js (Vercel) blog and security updates [standard/candidate, new, lookback 168 h, rss, rel A]
url https://nextjs.org/blog · feed https://nextjs.org/feed.xml
probe: new, 1 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items nextjs-blog` lists them)
  - 2026-12-16 Deprecating webpack support as Next.js moves to Turbopack <https://nextjs.org/blog/deprecating-webpack-support-as-nextjs-moves-to-turbopack>
notes …-10-19 intel run (main): product blog whose feed is legitimately mostly non-security (the health check saw two security terms); only the security-update posts matter, so `content_scope: general-news`.

## oss-security — oss-security mailing list (openwall.com) [standard/active, new, lookback 168 h, bridge, rel B]
url https://www.openwall.com/lists/oss-security/ · feed https://seclists.org/rss/oss-sec.rss
probe: new, 2 unseen in-window item(s), 13 triaged and dropped by an earlier fire (`--items oss-security` lists them) · the feed reaches back only to 2026-12-17T21:39Z: read the listing for what the source published between the lookback start and then
  - 2026-12-20 Samba 4.25.4, 4.24.11 and 4.23.15 Security Releases <https://seclists.org/oss-sec/2026/q4/1255> [covered? samba → 2026-12-20/cve-2026-125632-samba-anonymous-svcctl-memory-disclosure (publisher not cited, dated after its last update)]
  - 2026-12-20 Apache Traffic Server: Multiple vulnerabilities fixed in 9.2.17 and 10.2.2 <https://seclists.org/oss-sec/2026/q4/1254>
notes …s about a day or less, so the probe marks it partial when it falls short: read the openwall day index for the rest. Cite the openwall or seclists message URL. | 2026-12-03 (platform review): the month index https://www.openwall.com/lists/oss-security/<YYYY>/<MM>/ reads cleanly with extract and lists every post of the month (from the demoted duplicate openwall-oss-security, 2026-12-02T2049Z-intel).

## redhat-product-security-cve — Red Hat Product Security (CVE pages and RHSA errata) [standard/active, new, lookback 168 h, bridge, rel A]
url https://access.redhat.com/security/cve/cve-2026-123710 · recipe `redhat-cve --days 14 --feed`, probed as `redhat-cve --days 14 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 30 unseen in-window item(s), 1 already cited, 3 triaged and dropped by an earlier fire (`--items redhat-product-security-cve` lists them)
  - 2026-12-17 com.thoughtworks.xstream/xstream: XStream: Arbitrary code execution via deserialization whitelist bypass (CVE-2026-154293, Red Hat critical, CVSS 9.8) <https://access.redhat.com/security/cve/cve-2026-154293>
  - 2026-12-15 chromium-browser: chromium-browser: Use after free in Downloads (CVE-2026-153120, Red Hat critical, CVSS 9.6) <https://access.redhat.com/security/cve/cve-2026-153120>
  - 2026-12-15 chromium-browser: chromium-browser: Use after free in Input (CVE-2026-153274, Red Hat critical, CVSS 9.6) <https://access.redhat.com/security/cve/cve-2026-153274>
  - 2026-12-15 chromium-browser: chromium-browser: Out of bounds write in ANGLE (CVE-2026-153146, Red Hat critical, CVSS 9.6) <https://access.redhat.com/security/cve/cve-2026-153146>
  - 2026-12-15 chromium-browser: chromium-browser: Use after free in AppManifest (CVE-2026-153300, Red Hat critical, CVSS 9.6) <https://access.redhat.com/security/cve/cve-2026-153300>
  - 2026-12-15 chromium-browser: chromium-browser: Use after free in Bluetooth (CVE-2026-153322, Red Hat critical, CVSS 9.6) <https://access.redhat.com/security/cve/cve-2026-153322>
  - 2026-12-15 chromium-browser: chromium-browser: Use after free in Workers (CVE-2026-153321, Red Hat critical, CVSS 9.6) <https://access.redhat.com/security/cve/cve-2026-153321>
  - 2026-12-15 chromium-browser: chromium-browser: Use after free in Web Authentication (Passkeys & Security Keys) (CVE-2026-153216, Red Hat critical, CVSS 9.6) <https://access.redhat.com/security/cve/cve-2026-153216>
  - 2026-12-15 chromium-browser: chromium-browser: Use after free in SidePanel (CVE-2026-153128, Red Hat critical, CVSS 9.6) <https://access.redhat.com/security/cve/cve-2026-153128>
  - 2026-12-15 chromium-browser: chromium-browser: Use after free in Skia (CVE-2026-153199, Red Hat critical, CVSS 9.6) <https://access.redhat.com/security/cve/cve-2026-153199>
  - 2026-12-15 chromium-browser: chromium-browser: Use after free in TabStrip (CVE-2026-153256, Red Hat critical, CVSS 9.6) <https://access.redhat.com/security/cve/cve-2026-153256>
  - 2026-12-15 chromium-browser: chromium-browser: Use after free in Input (CVE-2026-153279, Red Hat critical, CVSS 9.6) <https://access.redhat.com/security/cve/cve-2026-153279>
  - … 18 more: `python3 tools/plan_sweep.py <run-id> --items redhat-product-security-cve`
notes …quiet days (the recipe lists Red Hat critical and important CVEs only) and the health check read the empty list as a shell; a 14-day window returns the current items (newest 2026-12-09 on 2026-12-13).

## typo3-security-advisories — TYPO3 Security Team (news.typo3.com/security) [standard/candidate, new, lookback 168 h, rss, rel A]
url https://news.typo3.com/security · feed https://typo3.org/rss-security · recipe `feed https://typo3.org/rss-security 20`
probe: new, 9 unseen in-window item(s), 4 already cited, 11 triaged and dropped by an earlier fire (`--items typo3-security-advisories` lists them)
  - 2026-12-15 TYPO3-EXT-SA-2026-050: Broken Access Control in "T3Planet Shop" (ns_license) <https://news.typo3.com/security/advisory/typo3-ext-sa-2026-050> [covered? typo3 → 2026-12-16/typo3-december-2026-releases-unauthenticated-disclosure (publisher cited, older than its last update)]
  - 2026-12-15 TYPO3-EXT-SA-2026-049: Multiple vulnerabilities in "News system" (news) <https://news.typo3.com/security/advisory/typo3-ext-sa-2026-049> [covered? typo3 → 2026-12-16/typo3-december-2026-releases-unauthenticated-disclosure (publisher cited, older than its last update)]
  - 2026-12-15 TYPO3-CORE-SA-2026-044: Broken Access Control in Import/Export Module <https://news.typo3.com/security/advisory/typo3-core-sa-2026-044> [covered? typo3 → 2026-12-16/typo3-december-2026-releases-unauthenticated-disclosure (publisher cited, older than its last update)]
  - 2026-12-15 TYPO3-CORE-SA-2026-043: Broken Access Control in Indexed Search Module <https://news.typo3.com/security/advisory/typo3-core-sa-2026-043> [covered? typo3 → 2026-12-16/typo3-december-2026-releases-unauthenticated-disclosure (publisher cited, older than its last update)]
  - 2026-12-15 TYPO3-CORE-SA-2026-042: Information Disclosure in Site Management <https://news.typo3.com/security/advisory/typo3-core-sa-2026-042> [covered? typo3 → 2026-12-16/typo3-december-2026-releases-unauthenticated-disclosure (publisher cited, older than its last update)]
  - 2026-12-15 TYPO3-CORE-SA-2026-041: Information Disclosure in XML Sitemap <https://news.typo3.com/security/advisory/typo3-core-sa-2026-041> [covered? typo3 → 2026-12-16/typo3-december-2026-releases-unauthenticated-disclosure (publisher cited, older than its last update)]
  - 2026-12-15 TYPO3-CORE-SA-2026-039: Broken Access Control in Redirects <https://news.typo3.com/security/advisory/typo3-core-sa-2026-039> [covered? typo3 → 2026-12-16/typo3-december-2026-releases-unauthenticated-disclosure (publisher cited, older than its last update)]
  - 2026-12-15 TYPO3-CORE-SA-2026-038: Broken Access Control in Workspaces <https://news.typo3.com/security/advisory/typo3-core-sa-2026-038> [covered? typo3 → 2026-12-16/typo3-december-2026-releases-unauthenticated-disclosure (publisher cited, older than its last update)]
  - 2026-12-15 TYPO3-CORE-SA-2026-037: Broken Access Control in Extbase Plugin Configuration <https://news.typo3.com/security/advisory/typo3-core-sa-2026-037> [covered? typo3 → 2026-12-16/typo3-december-2026-releases-unauthenticated-disclosure (publisher cited, older than its last update)]
notes …untriaged until the audit re-sweep; when the feed fails, `extract https://typo3.org/help/security-advisories` lists core and extension advisories with dates, and each advisory page reads with extract.

## broadcom-vmware-security-advisories — Broadcom security advisories (VMware VMSA, Tanzu, Symantec, CA enterprise software) [standard/active, new, lookback 168 h, api, rel A]
url https://support.broadcom.com/web/ecx/security-advisory?segment=VC · recipe `broadcom 20 --feed`, probed as `broadcom 20 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 7 unseen in-window item(s), 3 whose every CVE an entry covers, 20 triaged and dropped by an earlier fire (`--items broadcom-vmware-security-advisories` lists them)
  - 2026-12-16 Product Release Advisory - Tanzu Hub 11.0.4 (Critical, 0 CVEs) <https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/40146>
  - 2026-12-16 Product Release Advisory - Tanzu Hub 10.4.10 (Critical, 0 CVEs) <https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/40145>
  - 2026-12-16 Product Release Advisory - Tanzu Hub 11.0.4 (Critical, 0 CVEs) <https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/40144>
  - 2026-12-16 Product Release Advisory - Tanzu Hub 11.0.4 (Critical, 0 CVEs) <https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/40143>
  - 2026-12-16 Product Release Advisory - Tanzu Platform Developer Tools 1.2.1 - tpsm-vscode-extension (High, 0 CVEs) <https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/40142>
  - 2026-12-16 Product Release Advisory - Tanzu Platform Developer Tools 1.2.1 (Critical, 0 CVEs) <https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/40141>
  - 2026-12-16 Product Release Advisory - Stemcells (Ubuntu Resolute) 1.97.x - resolute-stemcell-vsphere (High, 0 CVEs) <https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/40140> [covered? ubuntu → 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root (publisher not cited, dated after its last update)]
notes … `extract`. Symantec's and some IMS ones redirect to a Broadcom sign-in (2026-12-03: 39897, 39845, 39632): the listing line is the lead, the CVE's EUVD record or the product's KB article the citation.

## ubuntu-usn — Ubuntu Security Notices (Canonical) [standard/active, new, lookback 168 h, rss, rel A]
url https://ubuntu.com/security/notices · feed https://ubuntu.com/security/notices/rss.xml
probe: new, 1 unseen in-window item(s), 9 triaged and dropped by an earlier fire (`--items ubuntu-usn` lists them) · the feed reaches back only to 2026-12-17T01:46Z: read the listing for what the source published between the lookback start and then
  - 2026-12-17 USN-9883-1: OpenEXR vulnerability <https://ubuntu.com/security/notices/USN-9883-1>
notes … kernel rows the store covers (Java4Shell USNs of 2026-11-18, nginx USN-9159-1 of 2026-11-19). The RSS feed parses with dated items on the direct transport; the per-CVE page https://ubuntu.com/security/CVE-<id> lists fixed builds per release and reads with `extract`. | 2026-11-24 intel fire (v4.25): promoted candidate to active: cited by 3 or more distinct runs (state digest sources.promotion_due)

## debian-security-tracker — Debian Security Tracker [standard/active, new, lookback 168 h, bridge, rel A]
url https://security-tracker.debian.org/tracker/ · feed https://www.debian.org/security/dsa · recipe `extract https://security-tracker.debian.org/tracker/CVE-2026-99362`
probe: new, 1 unseen in-window item(s), 15 triaged and dropped by an earlier fire (`--items debian-security-tracker` lists them)
  - 2026-12-20 DSA-6723-1 chromium - security update <https://lists.debian.org/debian-security-announce/2026/msg00646.html>
notes …6-12-14 (S1): lists.debian.org and www.debian.org DSA pages answer extract with a proof-of-work challenge; extract security-tracker.debian.org/tracker/DSA-<n>-1 lists the DSA's CVEs and fixed version.

## field-effect — Field Effect (security intelligence blog) [standard/active, new, lookback 168 h, rss, rel B]
url https://fieldeffect.com/blog · feed https://fieldeffect.com/blog/rss.xml
probe: new, 5 unseen in-window item(s), 1 already cited, 2 triaged and dropped by an earlier fire (`--items field-effect` lists them)
  - 2026-12-17 PHP patches five critical flaws, including Apache RCE <https://fieldeffect.com/blog/php-patches-critical-flaws-including-apache-rce>
  - 2026-12-17 ARTEX and AI-powered hacking: Hype vs. Reality <https://fieldeffect.com/blog/artex-and-ai-powered-hacking>
  - 2026-12-17 Exploited FortiWeb vulnerability enables persistent administrator access <https://fieldeffect.com/blog/fortinet-vulnerability-enables-admin-access> [covered? fortiweb → 2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path (publisher not cited, older than its last update)]
  - 2026-12-17 Cohort-High Scores and a 344-Millisecond Ransomware Block: Our Results in ATT&CK® Evaluations Enterprise 2026 <https://fieldeffect.com/blog/mitre-2026>
  - 2026-12-16 Active exploitation of Cisco ASA and FTD VPN vulnerability <https://fieldeffect.com/blog/active-exploit-of-cisco-asa-and-ftd-vpn-vulnerability>
notes …ies from 6 distinct runs (latest 2026-12-15T0355Z-intel; sources.promotion_due) | 2026-12-18 2026-12-18: declared feed /blog/feed 404s; working feed is /blog/rss.xml (items of 2026-12-17 read cleanly)

## calif-codex — Calif / Codex security research (blog.calif.io) [standard/active, rotation, lookback 168 h, bridge, rel B]
url https://calif.io/research · feed https://blog.calif.io/feed · recipe `extract https://calif.io/research`
probe: stale-feed — 2026-10-16
notes …ce.py extract https://calif.io/research` is a clean dated listing and a better recipe than the Substack feed (feed newest 2026-10-16, listing newest 2026-10-29). | 2026-12-16 2026-12-16 (2026-12-16T0355Z-intel): source_health read the Substack feed (newest 2026-10-16) while the research listing carries Java4Shell (2026-11-17) and OEMpocalypse Part 2 (2026-11-26); health_cmd now reads that listing.

## ccb-belgium — Centre for Cybersecurity Belgium (CCB) [standard/active, rotation, lookback 168 h, bridge, rel A]
url https://ccb.belgium.be/advisories
notes …ch exposes /advisories/<slug> hrefs and each warning page then reads with `extract`. | 2026-12-06 extract and url --direct 403 (Akamai), WebFetch 403; `fetch_source.py url <advisories URL>` without --direct (reader fallback) lists /advisories/<slug> hrefs with dates. | 2026-12-18 2026-12-18: working recipe is url https://ccb.belgium.be/advisories without --direct; the --direct transport is blocked

## hivepro-threat-advisories — Hive Pro (threat advisories) [standard/candidate, rotation, lookback 168 h, bridge, rel C]
url https://www.hivepro.com/threat-advisory/
notes …Added 2026-12-16T0355Z-intel: origin of the 2026-12-10 first-hand account of AI-assisted exploitation of vCenter CVE-2026-123903 (SSO directory dump, STS key theft) that the CISA KEV addition of 2026-12-15 corroborated, found only through the S1 ledger. The listing and article pages read cleanly with `extract`; no feed probed.

## horizon3-ai — Horizon3.ai (Attack Research / NodeZero) [standard/active, rotation, lookback 168 h, webfetch, rel B, health webfetch-only: read it with `WebFetch`]
url https://horizon3.ai/attack-research/ · feed https://horizon3.ai/feed/
probe: failed — feed unreadable: direct=(upstream HTTP 403), the reader was not tried (--no-jina)
  the host refuses or stalls this container: read the listing with `WebFetch` (the record's fetch method, outbound-links template), and each post with `extract` first
notes … WebFetch read the attack-research listing: posts of 2026-12-09 and 2026-12-11 (NemesIIS, Cacti H3-2026-0093, Jira CVE-2026-21606, vCenter, Oracle EBS, Drupal), current and on topic; every CVE among them is covered. | 2026-12-14 2026-12-14 (S1): feed still 403; WebFetch of the attack-research listing returns each post's date and href with a truncated excerpt, enough to date posts and spot CVE ids.

## lupovis-blog — Lupovis (blog) [standard/candidate, rotation, lookback 168 h, bridge, rel B]
url https://www.lupovis.io/blog
notes …Added 2026-12-15T0355Z-intel: sensor-based vendor whose post of 2026-12-13 gave the first observed second-implant detail on the Vite dev-server flaw (CVE-2026-140097) ahead of the trade press. No feed found (rss.xml, feed, feed.xml all 404); read the blog index and posts with `fetch_source.py extract <URL>`.

## msrc-blog — Microsoft Security Response Center (MSRC) [standard/active, rotation, lookback 168 h, bridge, rel A]
url https://www.microsoft.com/en-us/msrc/blog
notes …d 0 bytes in a probe when the jina key pool answered HTTP 402; retry after the pool is refilled or read posts with `extract`. | 2026-12-03 (platform review, v4.64): fetch_method webfetch -> bridge: the health check reads it inside the container (extract+direct), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## samba-security — Samba Team security advisories (samba.org/samba/security) [standard/candidate, rotation, lookback 168 h, bridge, rel A]
url https://www.samba.org/samba/security/
notes …s with extract. | 2026-12-20 2026-12-20 (2026-12-20T0355Z-intel): /samba/security/ is a meta-refresh stub that extract follows to /samba/history/security.html; per-CVE pages /samba/security/<CVE>.html read cleanly with extract and print no date (the advisory index table and BSI/Ubuntu carry 2026-12-17). The 2026-12-17 release (eight CVEs, one pre-auth) was first published as an entry on this fire.

## vulncheck-advisories — VulnCheck advisories (CNA) [standard/active, rotation, lookback 168 h, bridge, rel B]
url https://www.vulncheck.com/advisories
notes …Added 2026-12-19T0355Z-intel: CNA records for open-source products that vendors publish only as GitHub commits (Nextcloud 2FA bypass CVE-2026-155682 in this fire). Reads with extract. | 2026-12-19 (2026-12-19T0355Z-intel): promoted candidate to active, cited by published entries from 22 distinct runs (latest 2026-12-10T0355Z-intel; sources.promotion_due)

## enisa-euvd window (read by the planner: do not fetch the listings again)
Triage these lines like probe items: drill a record only when its product and mechanics can clear PD-11(b) (exploited, or pre-auth RCE on an exposed edge class with a public PoC and verified scanning, or mechanics that force the timeline, on a product the constituency runs), through the vendor advisory its record references. A CVE already in cves_seen is covered ground: `coverage_lookup.py check` before treating it as new.
critical (9.0+) published 2026-12-13T13:06 to 2026-12-20T14:06 UTC: 495 record(s), 469 with no CVE in cves_seen, 76 of them already triaged by an earlier fire
  - Google: 61 records, max 9.6, Google Chrome; Google MCP Toolbox; Google gRPC Python (grpcio) · CVE-2026-115487, CVE-2026-149818, CVE-2026-153100, CVE-2026-153102, CVE-2026-153105, CVE-2026-153107, CVE-2026-153115, CVE-2026-153117, CVE-2026-153119, CVE-2026-153120, CVE-2026-153126, CVE-2026-153128 … 49 more · ref https://chromereleases.googleblog.com/2026/12/stable-channel-update-for-desktop_01147941507.html (a vendor batch: read the vendor's own bulletin, not each record)
  - Apache Software Foundation: 44 records, max 10.0, Apache Software Foundation Apache CXF; Apache Software Foundation Apache Grails Data Hibernate 5 Core; Apache Software Foundation Apache Grails Data Hibernate 7 Core; Apache Software Foundation Apache Grails Data Mapping Core · CVE-2026-102482, CVE-2026-104987, CVE-2026-105940, CVE-2026-111983, CVE-2026-113634, CVE-2026-113636, CVE-2026-116373, CVE-2026-118031, CVE-2026-118580, CVE-2026-123794, CVE-2026-123795, CVE-2026-129701 … 32 more · ref https://github.com/apache/pinot/pull/20424 (a vendor batch: read the vendor's own bulletin, not each record)
  - Apple: 38 records, max 9.8, Apple HomeView Software; Apple iOS and iPadOS; Apple iPadOS; Apple macOS · CVE-2026-112411, CVE-2026-112422, CVE-2026-112564, CVE-2026-112574, CVE-2026-112597, CVE-2026-113891, CVE-2026-113920, CVE-2026-113925, CVE-2026-113926, CVE-2026-113988, CVE-2026-114013, CVE-2026-132292 … 26 more · ref https://support.apple.com/en-us/150141 (a vendor batch: read the vendor's own bulletin, not each record)
  - ?: 23 records, max 9.9, products unnamed · CVE-2026-119786, CVE-2026-119787, CVE-2026-142562, CVE-2026-142565, CVE-2026-147383, CVE-2026-147386, CVE-2026-149261, CVE-2026-149853, CVE-2026-149857, CVE-2026-149858, CVE-2026-149865, CVE-2026-151077 … 11 more · ref https://github.com/cpan-authors/Clone/commit/6c161f28dc6042f53ca70f51c9322e19d2c94bf9.patch (a vendor batch: read the vendor's own bulletin, not each record)
  - D-Link: 13 records, max 10.0, D-Link AQUILA PRO AI M32; D-Link AQUILA PRO AI M60; D-Link DCS-6501LH; D-Link DIR-505L · CVE-2026-150724, CVE-2026-151073, CVE-2026-151308, CVE-2026-151342, CVE-2026-151568, CVE-2026-151571, CVE-2026-151616, CVE-2026-151619, CVE-2026-151994, CVE-2026-152163, CVE-2026-152164, CVE-2026-152603 … 1 more · ref https://vuldb.com/vuln/458167 (a vendor batch: read the vendor's own bulletin, not each record)
  - Oracle Corporation: 9 records, max 9.9, Oracle Corporation Oracle Autonomous Database Serverless; Oracle Corporation Oracle Business Intelligence Enterprise Edition; Oracle Corporation Oracle Business Process Management Suite; Oracle Corporation Oracle Forms · CVE-2026-127430, CVE-2026-127434, CVE-2026-127436, CVE-2026-127457, CVE-2026-127470, CVE-2026-127505, CVE-2026-127566, CVE-2026-127581, CVE-2026-127583 · ref https://www.oracle.com/security-alerts/cspudec2026.html (a vendor batch: read the vendor's own bulletin, not each record)
  - TRENDnet: 9 records, max 10.0, TRENDnet TEW-635BRM; TRENDnet TEW-921DAP · CVE-2026-151115, CVE-2026-151116, CVE-2026-151117, CVE-2026-151118, CVE-2026-152162, CVE-2026-155980, CVE-2026-155981, CVE-2026-155983, CVE-2026-155984 · ref https://vuldb.com/vuln/461652 (a vendor batch: read the vendor's own bulletin, not each record)
  - DrayTek: 7 records, max 9.4, DrayTek Vigor2960 · CVE-2026-155178, CVE-2026-155181, CVE-2026-155182, CVE-2026-155966, CVE-2026-155967, CVE-2026-155968, CVE-2026-155969 · ref https://vuldb.com/vuln/461637 (a vendor batch: read the vendor's own bulletin, not each record)
  - n/a: 7 records, max 9.9, hestiacp; n/a PgBouncer; n/a UserPro - Community and User Profile WordPress Plugin · CVE-2026-120523, CVE-2026-145678, CVE-2026-145679, CVE-2026-145680, CVE-2026-145683, CVE-2026-154143, CVE-2026-154146 · ref https://vuldb.com/vuln/459396 (a vendor batch: read the vendor's own bulletin, not each record)
  - BaaRai: 6 records, max 9.4, BaaRai ARTEX · CVE-2026-151883, CVE-2026-151906, CVE-2026-151911, CVE-2026-151915, CVE-2026-151921, CVE-2026-151925 · ref https://github.com/BaaRai/ARTEX/security/advisories/GHSA-hcmg-76vw-8c4v (a vendor batch: read the vendor's own bulletin, not each record)
  - Linksys: 6 records, max 10.0, Linksys E2500; Linksys MR6350; Linksys WRT54GL · CVE-2026-151622, CVE-2026-151623, CVE-2026-155988, CVE-2026-155989, CVE-2026-155990, CVE-2026-155991 · ref https://vuldb.com/vuln/461660 (a vendor batch: read the vendor's own bulletin, not each record)
  - Red Hat: 6 records, max 9.9, Red Hat Ansible Automation Platform 2.2; Red Hat Ansible Automation Platform 2.3; Red Hat Ansible Automation Platform 2.4; Red Hat Ansible Automation Platform 2.5 · CVE-2026-119789, CVE-2026-137554, CVE-2026-151681, CVE-2026-152749, CVE-2026-154329, CVE-2026-155066 · ref https://access.redhat.com/errata/RHSA-2026:118845 (a vendor batch: read the vendor's own bulletin, not each record)
  - Tenda: 6 records, max 10.0, Tenda AC18; Tenda AC6; Tenda AC8; Tenda W18E · CVE-2026-150737, CVE-2026-151302, CVE-2026-153349, CVE-2026-153405, CVE-2026-154139, CVE-2026-154140 · ref https://vuldb.com/vuln/459391 (a vendor batch: read the vendor's own bulletin, not each record)
  - Eclipse Foundation: 5 records, max 9.2, Eclipse Foundation Eclipse GlassFish; Eclipse Foundation Eclipse Vert.x · CVE-2026-140986, CVE-2026-147453, CVE-2026-153824, CVE-2026-153857, CVE-2026-88821 · ref https://github.com/eclipse-vertx/vertx-auth/security/advisories/GHSA-p4cv-gmpp-wv5h (a vendor batch: read the vendor's own bulletin, not each record)
  - Linux: 5 records, max 9.8, Linux · CVE-2026-145952, CVE-2026-145989, CVE-2026-146029, CVE-2026-146045, CVE-2026-146174 · ref https://git.kernel.org/stable/c/18e4ec75c36d386a8a1291accd0ad168f795079f (a vendor batch: read the vendor's own bulletin, not each record)
  - PHP Group: 5 records, max 9.3, PHP Group PHP · CVE-2026-128988, CVE-2026-150630, CVE-2026-150691, CVE-2026-151070, CVE-2026-151113 · ref https://github.com/php/php-src/security/advisories/GHSA-2pc2-jj6q-5rph (a vendor batch: read the vendor's own bulletin, not each record)
  - Tenable, Inc.: 5 records, max 9.9, Tenable Nessus; Tenable Security Center; Tenable, Inc. Identity Exposure · CVE-2026-103947, CVE-2026-119314, CVE-2026-131888, CVE-2026-131889, CVE-2026-131897 · ref https://www.tenable.com/security/tns-2026-39 (a vendor batch: read the vendor's own bulletin, not each record)
  - xwiki: 5 records, max 9.3, XWiki Pro Macros; xwiki-platform · CVE-2026-151563, CVE-2026-151668, CVE-2026-152679, CVE-2026-152762, CVE-2026-154961 · ref https://github.com/xwiki/xwiki-platform/security/advisories/GHSA-5h3w-2vfr-q9vr (a vendor batch: read the vendor's own bulletin, not each record)
  - IBM: 4 records, max 9.9, HP Inc CCX; IBM WebSphere Application Server; IBM WebSphere eXtreme Scale · CVE-2026-119540, CVE-2026-119541, CVE-2026-137380, CVE-2026-137661 · ref https://www.ibm.com/support/pages/node/7299469 (a vendor batch: read the vendor's own bulletin, not each record)
  - Netis: 4 records, max 10.0, Netis Systems NC63 · CVE-2026-152158, CVE-2026-152159, CVE-2026-152160, CVE-2026-152161 · ref https://vuldb.com/vuln/458163 (a vendor batch: read the vendor's own bulletin, not each record)
  - Pandora FMS: 4 records, max 9.3, Pandora FMS Pandora ITSM · CVE-2026-107109, CVE-2026-107111, CVE-2026-75788, CVE-2026-75789 · ref https://pandorafms.com/en/security/common-vulnerabilities-and-exposures/ (a vendor batch: read the vendor's own bulletin, not each record)
  - Totolink: 4 records, max 10.0, Totolink A720R; Totolink A950RG; Totolink EX200; Totolink N600R · CVE-2026-150795, CVE-2026-153406, CVE-2026-156196, CVE-2026-156197 · ref https://vuldb.com/vuln/461788 (a vendor batch: read the vendor's own bulletin, not each record)
  - EUVD-2026-159450 CVE-2026-149288 9.8 · Nokia SR Linux Earlier than 25.10.6; Nokia SR Linux Earlier than 24.10.9; Nokia SR Linux Earlier than 26.7.3 · published 2026-12-17T08:43 · ref https://www.nokia.com/we-are-nokia/security/product-security-advisory/cve-2026-149288/ · A CLI command authorization RBAC vulnerability was discovered in Nokia SR Linux in versions earlier than 26.7.3, 25.10.6
  - EUVD-2025-211422 CVE-2025-33021 10.0 · Nokia ZTS 25.3 and earlier releases · published 2026-12-15T14:03 · ref https://www.nokia.com/we-are-nokia/security/product-security-advisory/cve-2025-33021/ · An input validation vulnerability was discovered in ZTS' CLI and SFTP Log Services. The vulnerability could potentially 
  - EUVD-2026-156618 CVE-2026-5421 9.6 · Nokia Policy Controller NPC VNF 23.8 (inclusive) · published 2026-12-15T14:06 · ref https://www.nokia.com/we-are-nokia/security/product-security-advisory/cve-2026-5421/ · A SSRF vulnerability was identified in Nokia NPC SBI Service. The exploitation of the vulnerability could lead to remote
  - EUVD-2026-162270 CVE-2026-156192 10.0 · Symetrix Edge Audio DSP 1.26 · published 2026-12-20T12:00 · ref https://vuldb.com/vuln/461785 · A security flaw has been discovered in Symetrix Edge Audio DSP 1.26. This issue affects the function IsUserAuthenticated
  - EUVD-2026-162266 CVE-2026-156191 10.0 · Symetrix Edge Audio DSP 1.26 · published 2026-12-20T11:45 · ref https://vuldb.com/vuln/461784 · A vulnerability was identified in Symetrix Edge Audio DSP 1.26. This vulnerability affects the function IsUserAuthentica
  - EUVD-2026-162265 CVE-2026-156190 10.0 · Symetrix Edge Audio DSP 1.26 · published 2026-12-20T11:30 · ref https://vuldb.com/vuln/461783 · A vulnerability was determined in Symetrix Edge Audio DSP 1.26. This affects an unknown part of the component arc_mix_cg
  - EUVD-2026-159976 CVE-2026-149556 9.3 · n/a VMware Fusion 26H1 <26H2; VMware Cloud Foundation (ESX) 5.x <5.2.5; VMware ESX 8.0 <ESXi80U3m-25926933 · published 2026-12-17T16:54 · ref https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39937 · VMware ESX, Workstation, and Fusion contain a heap out-of-bounds memory access vulnerability in the SVGA device. A malic
  - EUVD-2026-159977 CVE-2026-149557 9.3 · n/a VMware Fusion 26H1 <26H2; n/a VMware Workstation 26H1 <26H2 · published 2026-12-17T16:54 · ref https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39937 · VMware Workstation and Fusion contain a heap-overflow vulnerability in the 9PFS shared folders feature. A malicious acto
  - EUVD-2026-159978 CVE-2026-149558 9.3 · n/a VMware Workstation 26H1 <26H2; n/a VMware Fusion 26H1 <26H2 · published 2026-12-17T16:54 · ref https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39937 · VMware Workstation and Fusion contain an out-of-bounds write vulnerability in the VMXNET3 virtual network adapter. A mal
  - EUVD-2026-156932 CVE-2026-152803 9.3 · aws media-resource-manager <1.0.4 · published 2026-12-15T19:13 · ref https://github.com/awslabs/media-resource-manager/releases/tag/v1.0.4 · Improper verification of cryptographic signature in the API authorizer in Media Resource Manager before 1.0.4 might allo
  - EUVD-2026-155672 CVE-2026-150126 9.3 · aws DefectDetectionApplication <d02a182b · published 2026-12-14T20:13 · ref https://github.com/awslabs/DefectDetectionApplication/commit/d02a182b · Authorization bypass through a user-controlled bucket name in the Edge CV Portal in AWS Defect Detection Application bef
  - EUVD-2026-155676 CVE-2026-150291 9.3 · aws DefectDetectionApplication <d02a182b · published 2026-12-14T20:17 · ref https://github.com/awslabs/DefectDetectionApplication/commit/d02a182b · Reliance on a user-modifiable identity attribute in a security decision in the Edge CV Portal in AWS Defect Detection Ap
  - EUVD-2026-155163 CVE-2026-142142 9.0 · fabrikar.com Fabrik extension for Joomla 5.0.0-5.5.0; fabrikar.com Fabrik extension for Joomla 1.0.0-4.7.9 · published 2026-12-14T12:26 · ref https://www.fabrikar.com/ · Joomla Extension - fabrikar.com - Remote code execution via user placeholders in evaluated templates in Fabrik 1.0.0-4.7
  - EUVD-2026-155169 CVE-2026-145514 9.2 · fabrikar.com Fabrik extension for Joomla 5.0.0-5.5.0; fabrikar.com Fabrik extension for Joomla 1.0.0-4.7.9 · published 2026-12-14T12:30 · ref https://www.fabrikar.com/ · Joomla Extension - fabrikar.com - Unauthenticated SQL injection in form and list processing in Fabrik 1.0.0-4.7.9, 5.0.0
  - EUVD-2026-155195 CVE-2026-145515 9.2 · fabrikar.com Fabrik extension for Joomla 1.0.0-4.7.9 · published 2026-12-14T12:36 · ref https://www.fabrikar.com/ · Joomla Extension - fabrikar.com - Privilege escalation via Juser plugin in Fabrik 1.0.0-4.7.9 - The Juser form plugin di
  - EUVD-2026-155105 CVE-2026-151104 10.0 · Fanvil i16S 2.12.19; Fanvil i16S 2.12.12; Fanvil i16S 2.12.2 · published 2026-12-14T10:45 · ref https://vuldb.com/vuln/457251 · A security vulnerability has been detected in Fanvil i16S up to 2.12.19. This affects an unknown part of the file /custo
  - EUVD-2026-155112 CVE-2026-151105 10.0 · Fanvil V64 2.12.17.4; Fanvil V64 2.12.17.3; Fanvil V64 2.12.17.1 · published 2026-12-14T11:00 · ref https://vuldb.com/vuln/457252 · A vulnerability was detected in Fanvil V64 up to 2.12.17.7/2.12.26.1. This vulnerability affects unknown code of the com
  - EUVD-2026-160024 CVE-2026-127225 9.3 · Govee Home cloud API (app2.govee.com) <2026-11-05; Govee Home ≤7.6.21 · published 2026-12-17T16:12 · ref https://play.google.com/store/apps/details?id=com.govee.home · The Govee Home Android application (com.govee.home) through 7.6.21 embeds the HS256 secret used to sign session tokens a
  - EUVD-2026-160025 CVE-2026-127226 9.3 · Govee Home cloud API (app2.govee.com) <2026-11-16 · published 2026-12-17T16:13 · ref https://play.google.com/store/apps/details?id=com.govee.home · The Govee Home cloud API (app2.govee.com) before November 16, 2026 contains an improper restriction of excessive authent
  - EUVD-2026-158378 CVE-2026-122002 9.3 · Kong Inc. Kong Mesh 2.14.0 <2.14.7; Kong Inc. Kong Mesh 2.13.0 <2.13.12; Kong Inc. Kong Mesh 2.11.0 <2.11.20 · published 2026-12-16T15:19 · ref https://developer.konghq.com/mesh/changelog/ · Missing authorization in the global control plane of Kong Mesh allows a client that can open a KDS connection to install
  - EUVD-2026-158321 CVE-2026-122034 9.0 · Kong Inc. Kong Mesh 2.11.0 <2.11.20; Kong Inc. Kong Mesh 3.0.0 <3.0.1; Kong Inc. Kong Mesh 2.13.0 <2.13.12 · published 2026-12-16T15:23 · ref https://developer.konghq.com/mesh/changelog/ · Server-side request forgery in the dataplane Envoy admin inspection of Kong Mesh allows a party that controls a connecte
  - EUVD-2026-160384 CVE-2026-122186 9.3 · Microsoft Dataverse - · published 2026-12-17T22:32 · ref https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-122186 · Improper neutralization of special elements used in an sql command ('sql injection') in Microsoft Dataverse allows an un
  - EUVD-2026-160389 CVE-2026-125148 9.8 · Microsoft Purview - · published 2026-12-17T22:32 · ref https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-125148 · Authentication bypass by spoofing in Microsoft Purview allows an unauthorized attacker to elevate privileges over a netw
  - EUVD-2026-158930 CVE-2026-153354 9.3 · Wikimedia Foundation Mediawiki - ExternalData Extension <85bb4a561936346d193b96fae26991fd3e7a58d1 · published 2026-12-16T21:01 · ref https://phabricator.wikimedia.org/T448878 · Improper Control of Generation of Code ('Code Injection') vulnerability in Wikimedia Foundation MediaWiki - ExternalData
  - EUVD-2026-158901 CVE-2026-151314 9.3 · Wikimedia Foundation Mediawiki - ExternalData Extension <f3cd4d513d0f5a0c61e2c5ae74635d98eada72f2 · published 2026-12-16T21:00 · ref https://phabricator.wikimedia.org/T435820 · Improper Access Control vulnerability in Wikimedia Foundation MediaWiki - ExternalData Extension. This vulnerability is 
  - EUVD-2026-155011 CVE-2026-151184 9.1 · Yurunsoft YurunHttp <5.1.1 · published 2026-12-14T02:22 · ref https://github.com/Yurunsoft/YurunHttp/commit/43cde7bd9ef345330e90eec95a83005b17c9c1f4 · YurunHttp before 5.1.1 contains an improper certificate validation vulnerability in the Swoole handler that skips TLS ve
  - EUVD-2026-155014 CVE-2026-151181 9.1 · Yurunsoft YurunHttp <5.2.0 · published 2026-12-14T02:22 · ref https://github.com/Yurunsoft/YurunHttp/commit/6eecc3b52401bd40ad19de78fd05ca3497fb8d65 · YurunHttp before 5.2.0 contains an improper certificate validation vulnerability because HttpRequest::$isVerifyCA defaul
  - EUVD-2026-156552 CVE-2026-138658 9.3 · Zenitel VSFT <9.6.3.2 · published 2026-12-15T12:06 · ref https://www.zenitel.com/sites/default/files/2026-12/A100K12418-Zenitel-Security-Advisory_0.pdf · The access-limit lookup in the web interface (ipstweb) in Zenitel VSFT before 9.6.3.2 removes the trailing delimiter and
  - EUVD-2026-156553 CVE-2026-138659 9.3 · Zenitel VSFT <9.6.3.2 · published 2026-12-15T12:07 · ref https://www.zenitel.com/sites/default/files/2026-12/A100K12418-Zenitel-Security-Advisory_0.pdf · The web interface (ipstweb) in Zenitel VSFT before 9.6.3.2 does not require authentication for the user-management forms
  - EUVD-2026-157568 CVE-2026-152981 9.1 · n/a libetpan ≤2.0.1 · published 2026-12-16T00:07 · ref https://github.com/dinhvh/libetpan/pull/474 · libEtPan through 2.0.1 contains an improper certificate validation vulnerability in mailstream_openssl.c that fails to v
  - EUVD-2026-157569 CVE-2026-152982 9.1 · n/a libetpan ≤2.0.1 · published 2026-12-16T00:07 · ref https://github.com/dinhvh/libetpan/pull/474 · libEtPan through 2.0.1 contains an improper certificate validation vulnerability in the GnuTLS backend that accepts any 
  - EUVD-2026-157843 CVE-2026-125284 9.8 · E4J s.r.l. VikAppointments Services Booking Calendar ≤1.2.23 · published 2026-12-16T08:29 · ref https://www.wordfence.com/threat-intel/vulnerabilities/id/8bf66056-1aab-474f-9f82-8cc75ca29381?source=cve · The VikAppointments Services Booking Calendar plugin for WordPress is vulnerable to Arbitrary File Upload in all version
  - EUVD-2026-157595 CVE-2026-145201 9.8 · E4J s.r.l. VikAppointments Services Booking Calendar ≤1.2.24 · published 2026-12-16T03:29 · ref https://www.wordfence.com/threat-intel/vulnerabilities/id/cfa2b236-c0aa-4c6d-ab47-887262e28adb?source=cve · The VikAppointments Services Booking Calendar plugin for WordPress is vulnerable to Arbitrary File Upload in all version
  - EUVD-2026-156392 CVE-2026-149352 9.9 · secunet Security Networks AG secunet konnektor PTV6 <6.1.4 · published 2026-12-15T09:44 · ref https://turingpoint.de/advisories/tp-2026-178/ · An enrolled client system passes an XPath filter that the connector evaluates with document access enabled. Through it t
  - EUVD-2026-156398 CVE-2026-149353 10.0 · secunet Security Networks AG secunet konnektor PTV6 <6.1.4 · published 2026-12-15T09:49 · ref https://turingpoint.de/en/advisories/tp-2026-179/ · The alternative login for the factory reset accepts a fixed response outside the reset window. An unauthenticated attack
  - EUVD-2026-157226 CVE-2026-152952 9.3 · sooperset mcp-atlassian <0.24.1 · published 2026-12-15T21:44 · ref https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-cf68-pxw7-c8fr · mcp-atlassian before 0.24.1 contains a path injection and SSRF vulnerability that allows tool callers to make authentica
  - EUVD-2026-157211 CVE-2026-152979 10.0 · sooperset mcp-atlassian 0.22.0 <0.23.1 · published 2026-12-15T21:44 · ref https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-5j8j-256g-vvp5 · mcp-atlassian from 0.22.0 before 0.23.1 contains an authentication bypass vulnerability that allows unauthenticated atta
  - EUVD-2026-159114 CVE-2026-146805 9.3 · tzportfolio.com TZ Portfolio+ extension for Joomla 1.0.6-2.7.3 · published 2026-12-16T22:30 · ref https://www.tzportfolio.com/ · Joomla Extension - tzportfolio.com - Unauthenticated SQL injection in portfolio and search views in TZ Portfolio+ extens
  - EUVD-2026-159103 CVE-2026-146801 9.3 · tzportfolio.com TZ Portfolio extension for Joomla 4.0.0-4.1.2 · published 2026-12-16T21:47 · ref https://www.tzportfolio.com/ · Joomla Extension - tzportfolio.com - Unauthenticated SQL injection in portfolio and search views in TZ Portfolio extensi
  - EUVD-2026-158052 CVE-2026-95505 9.3 · ABB WelcomeIP (China) 2.3+; ABB WelcomeIP (China) 1.0; ABB WelcomeIP (China) 2.14 · published 2026-12-16T10:55 · ref https://search.abb.com/library/Download.aspx?DocumentID=9AKK108473A3301&LanguageCode=en&DocumentPartId=&Action=Launch · Use of Hard-coded Credentials vulnerability in ABB WelcomeIP (China). This issue affects WelcomeIP (China): 1.0, 1.08, 2
  - EUVD-2026-159019 CVE-2026-149931 9.4 · Amazon KiroCrew <0.8.0 · published 2026-12-16T20:06 · ref https://github.com/kirodotdev/KiroCrew/releases/tag/v0.8.0 · Incomplete list of disallowed inputs in the workflow script sandbox in Kiro Crew before 0.8.0 might allow a remote unaut
  - EUVD-2026-159209 CVE-2026-154730 9.1 · AnalogJ scrutiny 0.9.0 <0.11.0 · published 2026-12-17T01:25 · ref https://github.com/AnalogJ/scrutiny/pull/1158 · Scrutiny 0.9.0 before 0.11.0 contains a Flux query injection vulnerability that allows unauthenticated attackers to inje
  - EUVD-2026-159907 CVE-2026-155113 9.3 · AnthonyGress lab-dash 1.0.9 <2.0.0 · published 2026-12-17T15:24 · ref https://github.com/AnthonyGress/lab-dash/releases#release-v2.0.0 · AnthonyGress lab-dash before version 2.0.0 contains a hard-coded JWT signing secret embedded across multiple backend sou
  - EUVD-2026-156483 CVE-2026-151621 10.0 · Belkin F7D4301 1.00.30 · published 2026-12-15T10:00 · ref https://vuldb.com/vuln/457484 · A weakness has been identified in Belkin F7D4301 1.00.30. This issue affects some unknown processing of the component HT
  - EUVD-2026-159748 CVE-2026-154860 10.0 · BiJetSoft BIOS Report 6.1 B20240815; BiJetSoft BIOS Report 7.0 B20260212 · published 2026-12-17T13:00 · ref https://vuldb.com/vuln/460279 · A vulnerability was found in BiJetSoft BIOS Report 6.1 B20240815/7.0 B20260212. Impacted is an unknown function of the f
  - EUVD-2026-155117 CVE-2026-151106 10.0 · BlackVue K970X Plus 1.003 · published 2026-12-14T11:15 · ref https://vuldb.com/vuln/457253 · A flaw has been found in BlackVue K970X Plus 1.003. This issue affects the function main of the file /res/System/www/bla
  - EUVD-2026-156383 CVE-2026-102440 9.9 · Bosch Smart Home SHC2 (BSHC2) 10.21 ≤10.37.6259-6144 · published 2026-12-15T09:25 · ref https://psirt.bosch.com/security-advisories/BOSCH-SA-829312.html · An out-of-bounds write vulnerability (CWE-787) in the Matter bridge service of the Bosch Smart Home Controller II (BSHC2
  - EUVD-2026-157187 CVE-2026-140311 9.2 · cisagov Malcolm ≤26.09.0 · published 2026-12-15T20:18 · ref https://www.cisa.gov/news-events/ics-advisories/icsa-26-349-01 · An authenticated user with upload access submits an HTML file containing an inline script through FilePond’s process ste
  - EUVD-2026-160374 CVE-2026-147536 9.3 · Aureus ERP All versions · published 2026-12-17T21:43 · ref https://www.cisa.gov/news-events/ics-advisories/icsa-26-351-01 · In all versions of Crebri ERP, an unauthenticated attacker can access the password reset token for any user allowing the
  - EUVD-2026-156981 CVE-2026-143980 9.3 · DDVTECH mistserver <3.13.1 · published 2026-12-15T19:50 · ref https://mistserver.org/download · MistServer before 3.13.1 contains a server-side request forgery vulnerability in the RTMP output handler that allows una
  - EUVD-2026-160464 CVE-2026-134911 9.3 · DPS Telecom NetGuardian832-G5 v5.0B ≤v5.6I.0093 · published 2026-12-18T00:26 · ref https://www.cisa.gov/news-events/ics-advisories/icsa-26-351-02 · DPS Telecom NetGuardian 832A G5 associates web administrative authorization with the apparent source network address rat
  - EUVD-2026-159050 CVE-2026-28706 9.1 · Econolite 03.02.20 · published 2026-12-16T20:44 · ref https://talosintelligence.com/vulnerability_reports/TALOS-2026-2397 · An unsafe default password exists for the Linux root user of Econolite Cobalt 03.02.20. Successful recovery of `/etc/sha
  - EUVD-2026-154999 CVE-2026-151154 9.3 · FusionPBX ≤5.6.5 · published 2026-12-14T02:02 · ref https://github.com/fusionpbx/fusionpbx/commit/c6aa5c89e6e6fb394051b61fce4ee69adcd658b1 · FusionPBX through 5.6.5 contains an OS command injection vulnerability in the inbound fax hangup hook hangup_rx.lua that
  - EUVD-2026-157968 CVE-2026-121566 9.8 · Gravity Forms ≤3.2.2 · published 2026-12-16T09:33 · ref https://www.wordfence.com/threat-intel/vulnerabilities/id/1974dabf-d8e4-48e5-a52a-4c98cc77c53e?source=cve · The Gravity Forms plugin for WordPress is vulnerable to Remote Code Execution in all versions up to, and including, 3.2.
  - EUVD-2026-159691 CVE-2026-154142 9.9 · HAVELSAN Liman MYS 2.3.5-1136 <2.3.7 · published 2026-12-17T12:25 · ref https://siberguvenlik.gov.tr/guvenlik-bildirimleri/detay/tr-26-1776 · Incorrect Authorization vulnerability in HAVELSAN A.Ş. Liman MYS allows Accessing Functionality Not Properly Constrained
  - EUVD-2026-158211 CVE-2026-73689 9.3 · ICT Innovations ICTBroadcast <7.3.01 · published 2026-12-16T14:13 · ref https://www.vulncheck.com/blog/ictbroadcast-response-php-unauthenticated-sql-injection · ICTBroadcast before 7.3.01 contains an unauthenticated SQL injection vulnerability in the response.php delivery and inbo
  - EUVD-2026-156805 CVE-2026-112349 9.3 · Imperial College London WACC Reference Compiler <2026-12-02 · published 2026-12-15T16:30 · ref https://teaching.doc.ic.ac.uk/wacc_compiler/ · Imperial College London WACC Reference Compiler, as deployed prior to the December 2026 sandboxing of emulated programs,
  - EUVD-2026-159494 CVE-2026-115432 9.3 · Intercede MyID CMS 12.0.0 ≤12.18.0 · published 2026-12-17T09:05 · ref https://github.com/NCSC-Assess/Advisories/blob/main/advisories/2026/CVE-2026-115432/advisory.md · SQL injection in the webpiv database selection feature of Intercede MyID CMS versions 12.0.0 through 12.18.0 allows unau
  - EUVD-2026-160376 CVE-2026-123793 9.3 · LPD-MAX LPD-503 All versions · published 2026-12-17T21:45 · ref https://www.cisa.gov/news-events/ics-advisories/icsa-26-351-04 · An unauthenticated attacker can fully view and modify the device's network and Modbus configuration through unprotected 
  - EUVD-2026-158237 CVE-2026-142108 9.1 · M-Files Corporation M-Files Server <26.12.18044.8 · published 2026-12-16T14:57 · ref https://empower.m-files.com/security-advisories/CVE-2026-142108 · Improper certificate validation in the LDAP authentication of M-Files Server before versions 26.12.18044.8, 26.8 LTS SR2
  - EUVD-2026-155133 CVE-2026-151108 9.3 · MSI Gaming App 6.2.0.98 · published 2026-12-14T11:45 · ref https://vuldb.com/vuln/457255 · A vulnerability was found in MSI Gaming App 6.2.0.98. The affected element is an unknown function in the library WinRing
  - EUVD-2026-158699 CVE-2026-86568 9.3 · Microchip VSC6815 IStaX <2026.09; Microchip VSC6813 SMBStaX <2026.09; Microchip VSC6810 CEServices <2026.09 · published 2026-12-16T16:41 · ref https://www.microchip.com/en-us/solutions/technologies/embedded-security/how-to-report-potential-product-security-vulnerabilities/ecos-sdk-unauthenticated-stack-based-buffer-overflow-in-session-cookie · A vulnerability in Microchip eCos, Microchip VSC6810 CEServices, Microchip VSC6812 WebStaX, Microchip VSC6813 SMBStaX, a
  - EUVD-2026-162074 CVE-2026-155970 9.4 · MitraStar GPT-2741GNAC ES_g8.10_110WVI0b47 · published 2026-12-20T03:15 · ref https://vuldb.com/vuln/461638 · A vulnerability was found in MitraStar GPT-2741GNAC ES_g8.10_110WVI0b47. Affected by this vulnerability is an unknown fu
  - EUVD-2026-156299 CVE-2026-128787 9.3 · Mitsubishi Electric GX Works3 All versions · published 2026-12-15T06:14 · ref https://www.mitsubishielectric.com/psirt/vulnerability/pdf/2026-008_en.pdf · Authentication Bypass Using an Alternate Path or Channel vulnerability in Mitsubishi Electric GX Works3 allows a local a
  - EUVD-2026-155280 CVE-2026-144899 9.2 · NACEX module for PrestaShop versions prior to the latest one · published 2026-12-14T12:14 · ref https://www.incibe.es/en/incibe-cert/notices/aviso/multiple-vulnerabilities-nacex-module-prestashop · Exposure of sensitive information in the log files of the NACEX module for PrestaShop. The module stores NACEX service l
  - EUVD-2026-154998 CVE-2026-151155 9.2 · NASA SBN-Client ≤v1.0_cfe_6.7 · published 2026-12-14T02:02 · ref https://github.com/nasa/SBN-Client/issues/11 · NASA SBN-Client through v1.0_cfe_6.7 contains a stack-based buffer overflow vulnerability in recv_msg() and ingest_app_m
  - EUVD-2026-156029 CVE-2026-129920 9.2 · NI InstrumentStudio <27.0.0; NI grpc-device ≤2.20.0 · published 2026-12-14T21:33 · ref https://www.ni.com/en/support/security/available-critical-and-security-updates-for-ni-software/2026/heap-based-buffer-overflow-vulnerability-in-ni-grpc-sideband.html · There is a heap-based buffer overflow vulnerability in NI grpc-sideband due to a missing length validation when moniker 
  - EUVD-2026-156579 CVE-2026-133315 9.8 · NVIDIA Cosmos Framework All versions that do not include commit 418 · published 2026-12-15T13:46 · ref https://github.com/NVIDIA/product-security/tree/main/2026/5949 · NVIDIA Cosmos for Linux contains a vulnerability where an attacker could cause a deserialization of untrusted data. A su
  - EUVD-2026-160424 CVE-2026-144285 9.3 · Netis Systems MW5360 Router ≤1.0.1.7563 · published 2026-12-17T23:43 · ref https://www.netis-systems.com/about/contact.html · Netis Systems MW5360 Router contains a hidden, undocumented function in its web management interface, which could allow 
  - EUVD-2026-159369 CVE-2026-154844 9.0 · OpenStack Manila 23.0.0 <23.0.2; OpenStack Manila 22.0.0 <22.0.3; OpenStack Manila 21.0.0 <21.0.4 · published 2026-12-17T05:23 · ref https://bugs.launchpad.net/bugs/2175658 · OpenStack Manila before 23.0.2 mishandles validation of IP access rules. By adding an access rule with a crafted IPv6 sc
  - EUVD-2026-157940 CVE-2026-150559 9.9 · Liton Arefin Master Addons for Elementor <3.2.9 · published 2026-12-16T09:09 · ref https://patchstack.com/database/wordpress/plugin/master-addons/vulnerability/wordpress-master-addons-for-elementor-plugin-3-2-9-arbitrary-file-upload-vulnerability?_s_id=cve · Unrestricted Upload of File with Dangerous Type vulnerability in Pixar Labs Master Addons for Elementor master-addons al
  - EUVD-2026-155499 CVE-2026-133833 9.1 · Progress ShareFile Storage Zones Controller 6.0.0 ≤6.0.3 · published 2026-12-14T16:03 · ref https://support.sharefile.com/s/article/Security-vulnerability-fix-for-ShareFile-Storage-Zones-Controller-5-x-and-6-x-November-2026 · In Progress ShareFile Storage Zones Controller v6.0.0 through v6.0.3, insufficient verification of the authenticity of W
  - EUVD-2026-156785 CVE-2026-77126 10.0 · RTI Connext Professional 6.1.2.16 <6.1.*; RTI Connext Professional 7.3.0 <7.3.1.8; RTI Connext Professional 7.4.0 <7.7.0.2 · published 2026-12-15T16:11 · ref https://www.rti.com/vulnerabilities/#cve-2026-77126 · Use of Externally-Controlled Format String vulnerability in RTI Connext Professional (Web Integration Service) allows Fo
  - EUVD-2026-160055 CVE-2026-74910 9.9 · n/a RackTables 0.14.12 ≤0.22.0 · published 2026-12-17T17:39 · ref https://github.com/RackTables/racktables/commit/a3aa825f0689b1ac61b363024d46b217b132b83d · An unauthenticated remote code execution is possible in RackTables due to a combination of two weaknesses in the install
  - EUVD-2026-156954 CVE-2026-152871 9.1 · SAML-Toolkits python3-saml ≤1.16.0 · published 2026-12-15T19:37 · ref https://github.com/SAML-Toolkits/python3-saml/blob/v1.16.0/src/onelogin/saml2/utils.py#L889-L906 · python3-saml through 1.16.0 contains a metadata signature wrapping vulnerability in OneLogin_Saml2_Utils.validate_metada
  - EUVD-2026-160281 CVE-2026-138442 9.3 · ServiceNow AI Platform <Australia Patch 6; ServiceNow AI Platform <Zurich Patch 10 Hot Fix 4b; ServiceNow AI Platform <Yokohama Patch 13 Hot Fix 5a · published 2026-12-17T19:46 · ref https://support.servicenow.com/kb?id=kb_article_view&sysparm_article=KB3241765 · ServiceNow has remediated a sandbox escape security issue that was identified in the ServiceNow AI Platform. This issue 
  - EUVD-2022-56096 CVE-2022-51036 9.3 · Shenzhen Landray Software Co., Ltd. Landray Office Automation (OA) · published 2026-12-17T19:05 · ref https://github.com/tangxiaofeng7/Landray-OA-Treexml-Rce · Landray OA contains an unauthenticated remote code execution vulnerability in the /data/sys-common/treexml.tmpl endpoint
  - EUVD-2026-155071 CVE-2026-121015 9.3 · Shiptimize for WooCommerce ≤3.1.86 · published 2026-12-14T09:08 · ref https://patchstack.com/database/wordpress/plugin/shiptimize-for-woocommerce/vulnerability/wordpress-shiptimize-for-woocommerce-plugin-3-1-86-sql-injection-vulnerability?_s_id=cve · Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') vulnerability in Shiptimize Shiptim
  - EUVD-2026-158140 CVE-2026-121878 9.3 · Siemens SICAM FSI Manager <V1.5.0 · published 2026-12-16T12:38 · ref https://cert-portal.siemens.com/productcert/html/ssa-376555.html · A vulnerability has been identified in SICAM FSI Manager (All versions < V1.5.0). Hard-Coded Credentials Authentication 
  - EUVD-2026-160423 CVE-2026-134905 9.3 · Tenda Technology Co. Tenda HG15 AX1500 Wi-Fi VoIP XPON ONT ≤4.0.0-260302 · published 2026-12-17T23:38 · ref https://www.tendacn.com/support/office · Tenda HG15 AX1500 Wi-Fi VoIP XPON ONT ships with hard-coded credentials for the administrative interface, including the 
  - EUVD-2026-155460 CVE-2026-151641 9.4 · ToolJet <4.0.11-lts · published 2026-12-14T14:54 · ref https://github.com/ToolJet/ToolJet/commit/da88215992127126b3b6523df7ea236fbf09ac63 · ToolJet before 4.0.11-lts contains an sql injection vulnerability that allows builder accounts to execute SQL as the Too
  - EUVD-2026-160360 CVE-2026-147761 9.4 · Tozed Kangwei ZLT X300 / X300A 5G CPE Router ≤V7.0.0.0 · published 2026-12-17T21:57 · ref https://www.cisa.gov/news-events/ics-advisories/icsa-26-351-08 · The Tozed ZLT X300 5G CPE router contains an OS command injection vulnerability in the TR-069/CWMP client daemon. A spec
  - EUVD-2026-158208 CVE-2026-154161 9.2 · Valve Source SDK 2013 <f7095e388c7206b2597e82cd33d2f73faa05d90d · published 2026-12-16T14:03 · ref https://github.com/ValveSoftware/source-sdk-2013/commit/f7095e388c7206b2597e82cd33d2f73faa05d90d · Valve Source SDK 2013 before commit f7095e3 contains an incorrect authorization vulnerability in the CC_Ent_Create handl
  - EUVD-2026-159431 CVE-2026-152656 9.8 · Wren Security Wren:IDM <7.3.4 · published 2026-12-17T07:51 · ref https://github.com/WrenSecurity/wrenidm/security/advisories/GHSA-8hm7-fj8j-95m8 · Wren:IDM before 7.3.4 allows an unauthenticated attacker to obtain administrator access when self-service user registrat
  - EUVD-2026-157656 CVE-2026-141463 9.8 · browsefyi LocalFonts ≤2.0.1 · published 2026-12-16T07:30 · ref https://www.wordfence.com/threat-intel/vulnerabilities/id/03a52ae2-6d1c-4dff-95e9-f3442cde3c64?source=cve · The LocalFonts plugin for WordPress is vulnerable to Arbitrary File Upload in all versions up to, and including, 2.0.1 v
  - EUVD-2026-160062 CVE-2026-155172 9.1 · coaidev CoAI ≤4.0.0 · published 2026-12-17T17:59 · ref https://github.com/coaidev/coai/issues/418 · CoAI through 4.0.0 contains a rate limit bypass vulnerability that allows unauthenticated attackers to evade per-IP limi
  - EUVD-2026-159339 CVE-2026-110683 9.8 · davidfcarr RSVPMaker ≤12.3.7 · published 2026-12-17T02:03 · ref https://www.wordfence.com/threat-intel/vulnerabilities/id/5f681f7d-2ec1-4ac1-9ecb-ee8193553899?source=cve · The RSVPMaker plugin for WordPress is vulnerable to unauthorized modification of data that can lead to privilege escalat
  - EUVD-2026-160458 CVE-2026-97392 9.4 · dcostenco prism-coder < 19.2.5 · published 2026-12-18T00:08 · ref https://github.com/dcostenco/prism-coder/security/advisories/GHSA-g3wf-5xg2-c4vh · Prism Coder provides persistent session memory for AI coding agents. Prior to version 19.2.5, the HTTP bridge forwards n
  - EUVD-2026-159733 CVE-2026-155018 9.3 · edrys-org edrys ≤9aae4c801f1b1912961d842ff5f6165bacd449c0 · published 2026-12-17T12:32 · ref https://github.com/edrys-org/edrys/issues/26 · Edrys through commit 9aae4c8 contains an authentication bypass vulnerability that allows unauthenticated remote attacker
  - EUVD-2026-156640 CVE-2026-133468 9.2 · glpi-project glpi = 12.0.0; glpi-project glpi 0.71, < 11.0.12 · published 2026-12-15T15:25 · ref https://github.com/glpi-project/glpi/security/advisories/GHSA-x3fr-83qm-c3w5 · GLPI is a free asset and IT management software package. From 0.71 until 11.0.12 and 12.0.1, when GLPI is configured to 
  - EUVD-2026-158207 CVE-2026-154162 9.3 · hessu aprsc 2.0.20 <3.0.2 · published 2026-12-16T14:03 · ref https://github.com/hessu/aprsc/commit/d9512b0a1a7b957c762f6e603f5be6ff0955f938 · aprsc 2.0.20 before 3.0.2 contains a heap-based out-of-bounds write in filter_parse_one_callsignset() that allows unauth
  - EUVD-2026-159113 CVE-2026-149327 9.1 · hikashop.com Hikashop extension for Joomla 1.0.0-6.8.4 · published 2026-12-16T22:29 · ref https://www.hikashop.com/ · Joomla Extension - hikashop.com - Payment notification bypass through debug output in CardSave payment plugin in HikaSho
  - EUVD-2026-157842 CVE-2026-133427 9.8 · hwk-fr WP Steam Auth ≤0.6.4 · published 2026-12-16T08:29 · ref https://www.wordfence.com/threat-intel/vulnerabilities/id/547a13c8-ec62-4e92-8745-770b961a2290?source=cve · The WP Steam Auth plugin for WordPress is vulnerable to Authentication Bypass in all versions up to, and including, 0.6.
  - EUVD-2026-160254 CVE-2026-150239 9.2 · jedrichards rsyncwrapper <4.0.0 · published 2026-12-17T19:13 · ref https://github.com/jedrichards/rsyncwrapper/releases/tag/v4.0.0 · rsyncwrapper versions prior to 4.0.0 contain an OS command injection vulnerability in lib/rsyncwrapper.js. The library a
  - EUVD-2026-159155 CVE-2026-149334 9.2 · joomboost.com JoomCRM extension for Joomla 1.0.0-6.4.9 · published 2026-12-16T23:18 · ref https://www.joomboost.com/joomla-components/143-joomcrm.html · Joomla Extension - joomboost.com - SQL injection in lead notifier in JoomCRM extension 1.0.0-6.4.9 - The lead notifier u
  - EUVD-2026-160380 CVE-2026-93417 9.0 · kata-containers 3.0.0, < 4.0.0 · published 2026-12-17T22:08 · ref https://github.com/kata-containers/kata-containers/security/advisories/GHSA-fgm4-mv68-h344 · Kata Containers is an open source implementation of lightweight Virtual Machines (VMs) that perform like containers. In 
  - EUVD-2026-159297 CVE-2026-154822 9.3 · minthcm <4.3.6 · published 2026-12-17T02:53 · ref https://github.com/minthcm/minthcm/security/advisories/GHSA-mw3g-j2v4-5qr8 · MintHCM before 4.3.6 contains a weak password recovery vulnerability in AuthController::resetForgetPassword() that allow
  - EUVD-2026-159292 CVE-2026-154827 9.3 · monoscope-tech monoscope <0.6.32 · published 2026-12-17T02:53 · ref https://github.com/monoscope-tech/monoscope/security/advisories/GHSA-cfm9-8f3r-vfmj · Monoscope before 0.6.32 contains an SQL injection vulnerability in the unauthenticated GET /chart_data_shot endpoint tha
  - EUVD-2026-156087 CVE-2026-151973 9.3 · net-snmp 5.10.pre2 <5.10.rc2 · published 2026-12-14T22:23 · ref https://github.com/net-snmp/net-snmp/security/advisories/GHSA-6wr7-vrc6-9j96 · Net-SNMP snmpd 5.10.pre2 before 5.10.rc2 contains a missing authorization vulnerability where Linux builds lacking netli
  - EUVD-2026-159210 CVE-2026-154729 9.3 · nette php-generator <4.2.5 · published 2026-12-17T01:25 · ref https://github.com/nette/php-generator/security/advisories/GHSA-mp5c-9gfw-hcpj · Nette php-generator before 4.2.5 contains a code injection vulnerability in Dumper::dumpArguments() that allows attacker
  - EUVD-2026-160174 CVE-2026-143945 9.8 · nodejs Node 26.0.0 <26.15.1 · published 2026-12-17T18:44 · ref https://nodejs.org/en/blog/vulnerability/december-2026-json-parse-vulnerability · A use-after-free in the JSON parser of V8, the JavaScript engine bundled with Node.js, lets malformed input corrupt proc
  - EUVD-2026-158180 CVE-2026-152186 9.3 · oban-bg oban_web 5b59be6ce2ab1c2557cfd7e84da99cca1288de36 <bda8319e38fc76931595c5365049cefc391f8d83; oban-bg oban_web 2.11.8 <2.13.4 · published 2026-12-16T13:35 · ref https://github.com/oban-bg/oban_web/security/advisories/GHSA-w6r9-q7f6-fcc4 · Use of Hard-coded Cryptographic Key vulnerability in oban-bg oban_web (the standalone ghcr.io/oban-bg/oban-dash image) a
  - EUVD-2026-155031 CVE-2026-150804 9.4 · open-gsd gsd-core 1.3; open-gsd gsd-core 1.16; open-gsd gsd-core 1.14 · published 2026-12-14T06:00 · ref https://vuldb.com/vuln/457159 · A security flaw has been discovered in open-gsd gsd-core up to 1.24.0. This impacts the function createStateIO of the fi
  - EUVD-2026-154850 CVE-2026-151064 9.1 · q2a question2answer ≤1.8.8 · published 2026-12-13T15:12 · ref https://github.com/q2a/question2answer/issues/1019 · Question2Answer through 1.8.8 contains a weak password recovery vulnerability that allows unauthenticated attackers to t
  - EUVD-2026-159220 CVE-2026-154719 9.3 · remix-run @remix-run/data-table <1.1.0 · published 2026-12-17T01:25 · ref https://github.com/remix-run/remix/security/advisories/GHSA-2q5r-7ggr-9fwf · @remix-run/data-table before 1.1.0 contains a sql injection vulnerability in the sql tagged-template helper that treats 
  - EUVD-2026-156255 CVE-2026-83529 9.8 · rustaurius Front End Users ≤3.2.35 · published 2026-12-15T05:33 · ref https://www.wordfence.com/threat-intel/vulnerabilities/id/69d2f69d-945b-4ae5-afd7-7e0ea9098ba7?source=cve · The Front End Users plugin for WordPress is vulnerable to privilege escalation via account takeover in all versions up t
  - EUVD-2026-159201 CVE-2026-154738 9.3 · saifyxpro HeadlessX <2.2.0 · published 2026-12-17T01:25 · ref https://github.com/saifyxpro/HeadlessX/releases/tag/v2.2.0 · HeadlessX before 2.2.0 contains a missing authentication vulnerability in the dashboard catch-all API proxy route that i
  - EUVD-2026-156666 CVE-2026-152634 9.3 · schmitech orbit <2.23.1 · published 2026-12-15T15:47 · ref https://github.com/schmitech/orbit/security/advisories/GHSA-4jqg-h6hg-7wgv · Schmitech ORBIT before 2.23.1 contains an authentication bypass vulnerability that allows remote unauthenticated attacke
  - EUVD-2026-159215 CVE-2026-154724 9.3 · shibing624 agentica <1.6.6 · published 2026-12-17T01:25 · ref https://github.com/shibing624/agentica/issues/47 · Agentica before 1.6.6 contains a sandbox escape vulnerability that allows attackers with sandboxed command execution to 
  - EUVD-2023-60740 CVE-2023-54427 9.3 · songquanpeng one-api ≤0.6.11-preview.7 · published 2026-12-15T20:25 · ref https://github.com/songquanpeng/one-api/issues/516 · One-api through 0.6.11-preview.7 contains a use of default credentials vulnerability that allows unauthenticated remote 
  - EUVD-2026-157701 CVE-2026-149647 9.2 · symfony/symfony 8.2.0 <8.2.2; symfony/psr-http-message-bridge 8.0.0 <8.1.15; symfony/symfony 8.0.0 <8.1.15 · published 2026-12-16T08:54 · ref https://symfony.com/cve-2026-149647 · PSR-7 doesn't keep the query params of a server request in sync with its URI. HttpFoundationFactory::createRequest() too
  - EUVD-2026-158093 CVE-2026-124849 9.3 · trustedfirmware.org TrustedFirmware-M 2.2.0 ≤2.3.1 · published 2026-12-16T11:42 · ref https://trustedfirmware-m.readthedocs.io/en/latest/security/security_advisories/0017_configure_cs320_ISP_as_non-secure.html · Trusted Firmware-M (TF-M) contains an incorrect Image Signal Processor (ISP) security configuration in the Arm Corstone-
  - EUVD-2026-156247 CVE-2026-135702 9.1 · ueberauth_apple ea05722f48cb755bd1103aaf980169ed81b4f399 <d228fae317d4fb433ff7185c3d284cdcbae55207; ueberauth_apple 0.4.0 <0.6.0; ueberauth_apple 0.6.1 <0.8.0 · published 2026-12-15T05:19 · ref https://cna.erlef.org/cves/CVE-2026-135702.html · Use of Less Trusted Source vulnerability in Ueberauth.Strategy.Apple in ueberauth ueberauth_apple allows an attacker wit
  - EUVD-2026-159741 CVE-2026-155010 9.1 · useSend <1.11.0 · published 2026-12-17T12:32 · ref https://github.com/usesend/useSend/security/advisories/GHSA-3xfc-489w-pv9m · useSend before 1.11.0 contains an improper restriction of excessive authentication attempts vulnerability in its email s
  - EUVD-2026-159149 CVE-2026-149330 9.2 · vi-solutions Visforms extension for Joomla 1.0.0-5.6.6; vi-solutions Visforms extension for Joomla 6.3.0-6.3.0; vi-solutions Visforms extension for Joomla 6.0.0-6.2.3 · published 2026-12-16T23:07 · ref https://vi-solutions.de/en/joomla-form-extension-visforms · Joomla Extension - vi-solutions - Unauthenticated SQL injection in reload task through input placeholders in Visforms ex
  - EUVD-2026-157596 CVE-2026-135648 9.8 · wedevs User Frontend – Membership, User Registration, User Profile, User Directory & Content Restriction with Frontend Post Submission ≤4.3.15 · published 2026-12-16T03:29 · ref https://www.wordfence.com/threat-intel/vulnerabilities/id/e0fd46fc-db45-4f45-8651-6215a28b25d7?source=cve · The User Frontend – Membership, User Registration, User Profile, User Directory & Content Restriction with Frontend Post
  - EUVD-2026-160378 CVE-2026-154293 9.2 · x-stream xstream 1.4.19 ≤1.4.21 · published 2026-12-17T21:53 · ref https://github.com/tomasilluminati/security-research/blob/main/CVE-2026-154293/README.md · XStream's RecordConverter incorrectly bypasses the configured type-permission whitelist when deserializing XML into Java
  - triaged and dropped by 2026-12-19T0355Z-intel, 2026-12-20T0355Z-intel (76, not covered since): CVE-2026-152597 (Woostify Pro), CVE-2026-152461 (HustleWP Ultra Addons for Contact Form 7 Pro), CVE-2026-150940 (msaari Relevanssi Live Ajax Search), CVE-2026-148728 (Catch Themes Create), CVE-2026-152407 (8theme XStore), CVE-2026-155441 (MIT krb5), CVE-2026-91974 (vatesfr xen-orchestra), CVE-2026-91976 (vatesfr xen-orchestra), CVE-2026-156043 (WWBN AVideo), CVE-2026-156044 (WWBN AVideo), CVE-2026-156054 (WWBN AVideo), CVE-2026-156080 (siyuan-note SiYuan), CVE-2026-156109 (open source OpenTofu), CVE-2026-156111 (http4k), CVE-2026-156125 (Grokability, Inc. snipe-it), CVE-2026-156144 (Grokability, Inc. snipe-it), CVE-2026-156161 (coder), CVE-2026-156015 (ellite Wallos), CVE-2026-149350 (digital-peak.com DPMedia extension for Joomla), CVE-2026-155756 (ConnectWise R1Soft Server Backup Manager; Continuity Backup), CVE-2026-127465 (Oracle Corporation OpenGrok), CVE-2026-153060 (Kubernetes cluster-api-provider-azure), CVE-2026-153059 (Kubernetes cluster-api-provider-azure), CVE-2026-150035 (Kubernetes cluster-api-provider-azure) … 52 more. Re-open one only on a new fact (exploitation, a vendor advisory, a PoC).
exploited listing, updated in the window: 8 record(s)
  - EUVD-2026-159863 CVE-2026-152070 8.8 · Acronis · published 2026-12-17T14:59 · exploited since 2026-12-18 · ref https://security-advisory.acronis.com/advisories/SEC-12765 · Local privilege escalation due to improper authorization in system log collection. The following products are affected:  · in cves_seen since 2026-12-19
  - EUVD-2026-161143 CVE-2026-155117 7.8 · Mitel · published 2026-12-18T15:11 · exploited since 2026-12-02 · ref https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015 · A vulnerability in the NuPoint Unified Messaging (NPM) component of Mitel MiCollab through 10.3 (10.3.0.18) could allow  · in cves_seen since 2026-12-18
  - EUVD-2026-161176 CVE-2026-155112 8.8 · Mitel · published 2026-12-18T15:21 · exploited since 2026-12-02 · ref https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015 · A command injection vulnerability in the Audio, Web and Video Conferencing (AWV) component of Mitel MiCollab through 10. · in cves_seen since 2026-12-18
  - EUVD-2026-161178 CVE-2026-155111 8.1 · Mitel · published 2026-12-18T15:23 · exploited since 2026-12-02 · ref https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015 · A vulnerability in the Audio, Web and Video Conferencing (AWV) component of Mitel MiCollab through 10.3 (10.3.0.18) coul · in cves_seen since 2026-12-18
  - EUVD-2026-159858 CVE-2026-152079 8.8 · Acronis · published 2026-12-17T14:56 · exploited since 2026-12-18 · ref https://security-advisory.acronis.com/advisories/SEC-12778 · Local privilege escalation due to OS command injection vulnerability. The following products are affected: Acronis Backu · in cves_seen since 2026-12-19
  - EUVD-2026-161131 CVE-2026-146868 9.9 · Mitel · published 2026-12-18T15:00 · exploited since 2026-12-02 · ref https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015 · An arbitrary file upload vulnerability in the MiCollab Client Service component of Mitel MiCollab and MiVoice Business S · in cves_seen since 2026-12-18
  - EUVD-2026-161184 CVE-2026-146879 6.5 · Mitel · published 2026-12-18T15:34 · exploited since 2026-12-02 · ref https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015 · A use of hard-coded credentials vulnerability in the Audio, Web and Video Conferencing (AWV) component of Mitel MiCollab · in cves_seen since 2026-12-18
  - EUVD-2026-161181 CVE-2026-146859 7.2 · Mitel · published 2026-12-18T15:29 · exploited since 2026-12-02 · ref https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015 · A command injection vulnerability in the Audio, Web, and Video Conferencing (AWV) component of Mitel MiCollab through 10 · in cves_seen since 2026-12-18
already in cves_seen (26): CVE-2026-152654 (2026-12-18), CVE-2026-146868 (2026-12-18), CVE-2026-146888 (2026-12-18), CVE-2026-133146 (2026-12-18), CVE-2026-127227 (2026-12-19), CVE-2026-155121 (2026-12-18), CVE-2026-155114 (2026-12-18), CVE-2026-155119 (2026-12-18), CVE-2026-155120 (2026-12-18), CVE-2026-149344 (2026-12-18), CVE-2026-151754 (2026-12-17), CVE-2026-131524 (2026-12-17), CVE-2026-138254 (2026-12-16), CVE-2026-127468 (2026-12-16), CVE-2026-127463 (2026-12-16), CVE-2026-127454 (2026-12-16), CVE-2026-127507 (2026-12-16), CVE-2026-127451 (2026-12-16), CVE-2026-127448 (2026-12-16), CVE-2026-127438 (2026-12-16) … 6 more

# Revised advisories behind covered entries — 18 changed of 313 watched (0 seeded, 0 unreadable, 1 gone, 290 unchanged)

Each page below is cited by the named entry and changed since the fire named read it. The fresh read is in this run's cache: `fetch_source.py --run <run-id> --grep '<term>' cached <URL>` prints its matching passages without a download (for a page shown `read as` a twin, pass the twin URL). Triage each on its added lines first: return an `update-of:<entry-id>` item only when the change moves what a defender does (exploitation status or attribution, a fixed version or its date added or replaced, a product or version moved into or out of the affected list, severity, a workaround withdrawn), after checking the entry does not already carry it, and name the revision as the page prints it. A line marked `!` is the publisher's own revision note, a dated note saying what the revision added or a row moving products or fixes: a clause resting on what it added names that revision and its date, and it is never churn until you have checked every product and version it names against the entry's wording. Navigation, styling and re-dated boilerplate are dropped. Removed lines are counted, never stored (a snapshot keeps line hashes only, so no file holds the old text): compare the added lines with the entry's own wording, and `--grep` the cached page for the rest (`fetch_source.py --run <run-id> --grep '<regex>' cached <URL>`). Record the outcome in one source_ledger row `{ id: revision-watch, attempted: true, in_horizon_items: <changed>, returned: <items>, note: "<host>: <one-word reason>; …" }`.

## https://cert-portal.siemens.com/productcert/html/ssa-045512.html
entries 2026-11-07/cve-2026-111497-brotli-desigo-cc-mitel-openscape-cisco-duo · +1/−0 lines since 2026-12-19T0355Z-intel (2026-12-19)
  + - product status: known_affected 9, known_not_affected 13

## https://cert-portal.siemens.com/productcert/html/ssa-135195.html
entries 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · +7/−5 lines since 2026-12-19T0355Z-intel (2026-12-19)
  + - product status: known_affected 38
  + - mitigation: If sensitive application configuration data may have been exposed before the security update was installed, assess the system for potential compromise and rotate potentially disclosed secrets, such as ASP.N
  + - mitigation: Restrict network access to the IIS web server to trusted networks and hosts only, for example with firewall rules. Do not expose the affected systems directly to the internet. Operate them within a protecte
  + - product status: known_affected 63
  + - mitigation: If sensitive application configuration data may have been exposed before the security update was installed, assess the system for potential compromise and rotate potentially disclosed secrets, such as ASP.N
  + - mitigation: Restrict network access to the IIS web server to trusted networks and hosts only, for example with firewall rules. Do not expose the affected systems directly to the internet. Operate them within a protecte
  + - mitigation: If sensitive application configuration data may have been exposed before the security update was installed, assess the system for potential compromise and rotate potentially disclosed secrets, such as ASP.N

## https://cert-portal.siemens.com/productcert/html/ssa-242944.html
entries 2026-11-07/cve-2026-111497-brotli-desigo-cc-mitel-openscape-cisco-duo · +7/−6 lines since 2026-12-19T0355Z-intel (2026-12-19)
  + - product status: known_affected 26, known_not_affected 1
  + - mitigation: Temporarily disable Brotli compression and decompression at the application or proxy layer if it is not strictly required. In IIS Manager, select the PCS neo Web Site, open "Request Filtering" > "Rules", cl
  + - vendor_fix: Update to V2.15.4.1 or later version <https://support.industry.siemens.com/cs/ww/en/view/110004280/> (1 product(s): User Management Component (UMC) < V2.15.4.1)
  + - vendor_fix: Update to V3.20.17.1 or later version <https://support.industry.siemens.com/cs/ww/en/view/110007354/> (1 product(s): SIMATIC WinCC OA V3.20 < V3.20.17.1)
  + - vendor_fix: Update to V3.21.7 or later version <https://support.industry.siemens.com/cs/ww/en/view/110008412/> (1 product(s): SIMATIC WinCC OA V3.21 < V3.21.7)
  + - vendor_fix: Update to V3.3.1 or later version <https://support.industry.siemens.com/cs/ww/en/view/109825038/> (1 product(s): TIA Administrator < V3.3.1)
  + - vendor_fix: Update to V8.2 Update 5 or later version <https://support.industry.siemens.com/cs/ww/en/view/109976926/> (2 product(s): SIMATIC BRAUMAT >= V8.2 Update 1 < V8.2 Update 5, SIMATIC SISTAR >= V8.2 Update 1 < V8

## https://cert-portal.siemens.com/productcert/html/ssa-272816.html
entries 2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce · +4/−3 lines since 2026-12-19T0355Z-intel (2026-12-19)
  + - product status: known_affected 3, known_not_affected 2
  + - vendor_fix: Update to V1.15.21 or later version <https://iehub.eu1.edge.siemens.cloud/> (1 product(s): Industrial Edge Management Pro V1 < V1.15.21)
  + - vendor_fix: Update to V2.3.3 or later version <https://iehub.eu1.edge.siemens.cloud/> (1 product(s): Industrial Edge Management Pro V2 < V2.3.3)
  + - vendor_fix: Update to V3.0.3 or later version <https://iehub.eu1.edge.siemens.cloud/> (1 product(s): Industrial Edge Management Virtual < V3.0.3)

## https://cert-portal.siemens.com/productcert/html/ssa-443410.html
entries 2026-11-07/cve-2026-111497-brotli-desigo-cc-mitel-openscape-cisco-duo · +3/−2 lines since 2026-12-19T0355Z-intel (2026-12-19)
  + - product status: known_affected 10
  + - vendor_fix: Update to V2.7.2 or later version <https://iehub.eu1.edge.siemens.cloud/> (1 product(s): Common Configurator on Device (CC on Edge) < V2.7.2)
  + - vendor_fix: Update to V3.0.18 or later version <https://iehub.eu1.edge.siemens.cloud/> (1 product(s): Data Flow Monitoring < V3.0.18)

## https://cert-portal.siemens.com/productcert/html/ssa-678870.html
entries 2026-11-07/cve-2026-111497-brotli-desigo-cc-mitel-openscape-cisco-duo · +1/−0 lines since 2026-12-19T0355Z-intel (2026-12-19)
  + - product status: known_affected 28, known_not_affected 8

## https://cert-portal.siemens.com/productcert/html/ssa-774070.html
entries 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · +5/−3 lines since 2026-12-19T0355Z-intel (2026-12-19)
  + - product status: known_affected 8
  + - mitigation: Restrict network access to the IIS web server to trusted networks and hosts only, for example with firewall rules. Do not expose the affected systems directly to the internet. Operate them within a protecte
  + - product status: known_affected 9
  + - mitigation: If sensitive application configuration data may have been exposed before the security update was installed, assess the system for potential compromise and rotate potentially disclosed secrets, such as ASP.N
  + - mitigation: Restrict network access to the IIS web server to trusted networks and hosts only, for example with firewall rules. Do not expose the affected systems directly to the internet. Operate them within a protecte

## https://cert-portal.siemens.com/productcert/html/ssa-810379.html
entries 2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce · +1/−0 lines since 2026-12-19T0355Z-intel (2026-12-19)
  + - product status: known_affected 9

## https://cert-portal.siemens.com/productcert/html/ssa-935812.html
entries 2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws · +1/−0 lines since 2026-12-19T0355Z-intel (2026-12-19)
  + - product status: known_affected 5, known_not_affected 5

## https://security-tracker.debian.org/tracker/CVE-2026-114938
entries 2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce · +2/−2 lines since 2026-12-19T0355Z-intel (2026-12-19)
  + | | sid | 17.0.22\~5ea-3 | fixed |
  + | sid | 17.0.22~5ea-3 | fixed |

## https://security-tracker.debian.org/tracker/CVE-2026-99362
entries 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root · +2/−2 lines since 2026-12-20T0355Z-intel (2026-12-20)
  + | [linux-6.12](https://security-tracker.debian.org/tracker/source-package/linux-6.12) ([PTS](https://tracker.debian.org/pkg/linux-6.12)) | bookworm (security) | 6.12.122-1\~deb12u1 | fixed |
  + | linux-6.12 (PTS) | bookworm (security) | 6.12.122-1~deb12u1 | fixed |

## https://www.lupovis.io/blog/vcenter-cve-2026-123903-exploitation-before-kev
entries 2026-11-25/vmsa-2026-0011-vcenter-bypass-esx-io-filter-rce · +2/−2 lines since 2026-12-19T0355Z-intel (2026-12-19)
  + See how Lupovis ranks products at risk and tracks the tactics attackers use.
  + [Preview Insights](https://insights.lupovis.io/threat-led-def)

## https://www.synology.com/en-global/support/security/Synology_SA_26_20
entries 2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws · +3/−2 lines since 2026-12-18T0355Z-intel (2026-12-18)
  + | 7 | 2026-12-11 | Update fix status for DSM Enterprise 1.0. |
  + Resolved
  + | DSM Enterprise 1.0 | Critical | Upgrade to 1.0.1-101205-1 or 1.0.1-101795-1 or above. |

## https://previdian.com/CVE-2026-145705
entries 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · +0/−2 lines since 2026-12-20T0355Z-intel (2026-12-20) · no signal words

## https://security.business.xerox.com/wp-content/uploads/2026/12/Xerox-Security-Bulletin-XRX26-023-for-NemesIIS-CVE-2026-142748.pdf
entries 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · +0/−11 lines since 2026-12-20T0355Z-intel (2026-12-20) · no signal words

## https://securitydocs.business.xerox.com/wp-content/uploads/2026/11/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v6.pdf
entries 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november · +0/−11 lines since 2026-12-20T0355Z-intel (2026-12-20) · no signal words

## https://securitydocs.business.xerox.com/wp-content/uploads/2026/11/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v7.pdf
entries 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november · +0/−11 lines since 2026-12-20T0355Z-intel (2026-12-20) · no signal words

## https://www.ncsc.gov.ie/pdfs/2612150283_CVE-2026-151937.pdf
entries 2026-12-16/cve-2026-151937-draytek-vigor2962-vigor3910-and-vigor3912 · +0/−11 lines since 2026-12-20T0355Z-intel (2026-12-20) · no signal words

Gone (HTTP 404 or 410: the publisher removed or moved the page, a dead citation the quality audit repoints, so open one only when its entry's fix or exploitation status rests on it alone): https://watchtowr.com/intelligence/php-cve-2026-115560-faq/ (2026-11-20/php-8-5-13-release-fpm-request-smuggling-session-flaws)

Re-rendered (almost no line matches the last read: a new layout or reader, re-seeded, not compared; open one by hand only when its entry's fix or exploitation status rests on it): https://cert-portal.siemens.com/productcert/csaf/ssa-734552.json (2026-07-29/cve-2025-15467-siemens-desigo-cc-cms-overflow-v7-unfixed); https://cert-portal.siemens.com/productcert/csaf/ssa-814963.json (2026-07-29/cve-2025-15467-siemens-desigo-cc-cms-overflow-v7-unfixed); https://security.access.redhat.com/data/csaf/v2/vex/2026/cve-2026-123710.json (2026-11-14/red-hat-quay-signing-key-takeover-cve-2026-123710); https://www.upwind.io/blog/java4shell-what-we-know-now-and-what-comes-next/ (2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce)

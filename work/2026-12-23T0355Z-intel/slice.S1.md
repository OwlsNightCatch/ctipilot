# Your mission (S1)

Which vulnerabilities entered *confirmed* in-the-wild exploitation in-window? Which new flaws carry the imminent-exploitation profile (pre-auth RCE on an exposed edge class plus a public PoC plus verified scanning, or mechanics that force the timeline)? A flaw the regular patch cycle handles is a one-line drop. For every scheduled multi-product release in the window (Patch Tuesday, Oracle, SAP, Adobe, Fortinet, Ivanti, Cisco bundles, a CERT's multi-product bundle), which CVEs are exploited, publicly disclosed, or pre-auth network-reachable at CVSS ≥ 9.0? Each returns as an item or with a one-line drop reason, read from the vendor's own structured table (risk matrix, CSAF, update guide: for Microsoft one `msrc triage <YYYY-Mon>` prints every row at this bar, v4.115, and for Oracle one `oracle triage <YYYY-Mon>`, v4.117). Did a vendor or CERT revise an advisory a recent entry cites, or one behind an entry that still marks a CVE no-patch (replaced hotfix, new exploitation status, incomplete fix)? The revision watch at the end of your slice answers it mechanically: every cited advisory that changed since an earlier fire read it, with the lines the publisher added. Each one that moves what a defender does is an `update-of` item. Watchlisted products (the definition's § Organization watchlist duties). Shape: exploitation ground truth first (KEV, EUVD), then advisories and exploit research. Every candidate CVE pivots to the vendor advisory for component, prerequisites, affected and fixed versions, exploitation status with the named cluster, and passages.

# Slice S1 — 59 records (window 26 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row). An item marked `[covered? <term> → <entry>]` names a story that in-window entry carries (its parenthesis: whether the entry cites this publisher, and whether the item is dated after the entry's last update, v4.122): open it only when its title promises a development the entry lacks, which an uncited publisher or a later date makes likely (`coverage_lookup.py check` prints the entry), and when the term is a false match, triage it as new. A mark reading `<CVE> (older entry)` names an entry outside the coverage window that carries the CVE: news on it is most likely a development, an update record on that entry when it clears PD-11.

## advisories-ncsc-nl — NCSC-NL — Security Advisories [essential/active, essential, lookback 26 h, rss, rel A]
url https://advisories.ncsc.nl/rss/advisories
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-19

## anssi-fr — ANSSI / CERT-FR [essential/active, essential, lookback 26 h, api, rel A]
url https://www.cert.ssi.gouv.fr/ · feed https://www.cert.ssi.gouv.fr/feed/
probe: new, 4 unseen in-window item(s)
  - 2026-12-22 Multiples vulnérabilités dans les produits Apple (22 décembre 2026) <https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1748/>
  - 2026-12-22 Vulnérabilité dans les produits Carel (22 décembre 2026) <https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1750/>
  - 2026-12-22 Vulnérabilité dans PingIdentity PingAM (22 décembre 2026) <https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1747/> [covered? pingam → 2026-12-18/cve-2026-133146-ping-identity-pingam-a-registered-username (publisher not cited, dated after its last update)]
  - 2026-12-22 Vulnérabilité dans les produits Vitejs (22 décembre 2026) <https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1749/>
notes …record every fire instead of waiting for rotation (40 dated items, newest 2026-12-01). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## bsi-de — BSI Germany — CERT-Bund WID [essential/active, essential, lookback 26 h, rss, rel A]
url https://wid.cert-bund.de/content/public/securityAdvisory/rss · recipe `bsi-rss --hours 48 --feed`, probed as `bsi-rss --hours 48 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 24 unseen in-window item(s)
  - 2026-12-22 [NEU] [mittel] HCL Commerce: Schwachstelle ermöglicht Offenlegung von Informationen (WID-SEC-2026-5491) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5491>
  - 2026-12-22 [NEU] [mittel] Linux Kernel: Mehrere Schwachstellen ermöglichen Denial of Service (WID-SEC-2026-5490) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5490>
  - 2026-12-22 [NEU] [hoch] Red Hat OpenShift Container Plattform: Schwachstelle ermöglicht Umgehen von Sicherheitsvorkehrungen (WID-SEC-2026-5489) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5489>
  - 2026-12-22 [NEU] [mittel] Hallo Welt! BlueSpice: Mehrere Schwachstellen (WID-SEC-2026-5488) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5488>
  - 2026-12-22 [UPDATE] [kritisch] Redis: Mehrere Schwachstellen (WID-SEC-2025-2196) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2025-2196>
  - 2026-12-22 [NEU] [hoch] Webmin: Schwachstelle ermöglicht Umgehen von Sicherheitsvorkehrungen und potenziell Privilegieneskalation (WID-SEC-2026-5487) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5487>
  - 2026-12-22 [NEU] [mittel] WP Royal Royal Elementor Addons: Mehrere Schwachstellen (WID-SEC-2026-5484) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5484>
  - 2026-12-22 [NEU] [mittel] Ubiquiti UniFi Mobile Routers: Mehrere Schwachstellen ermöglichen Privilegieneskalation (WID-SEC-2026-5483) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5483>
  - 2026-12-22 [NEU] [hoch] Sonatype Nexus Repository Manager: Mehrere Schwachstellen (WID-SEC-2026-5482) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5482>
  - 2026-12-22 [NEU] [mittel] Red Hat Enterprise Linux (NetworkManager): Mehrere Schwachstellen ermöglichen Denial of Service (WID-SEC-2026-5481) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5481>
  - 2026-12-22 [NEU] [niedrig] Devolutions Server: Mehrere Schwachstellen (WID-SEC-2026-5480) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5480>
  - 2026-12-22 [NEU] [hoch] nginx-ui: Mehrere Schwachstellen ermöglichen Umgehen von Sicherheitsvorkehrungen (WID-SEC-2026-5479) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5479>
  - … 12 more: `python3 tools/plan_sweep.py <run-id> --items bsi-de`
notes …ortal URL>` reads a WID-SEC advisory through its CSAF (notes, products, CVEs, references, revision history) and caches it under the portal URL entries cite; `bsi-csaf <id>` caches the same text there.

## cert-eu — CERT-EU [essential/active, essential, lookback 26 h, api, rel A]
url https://cert.europa.eu/publications/security-advisories · feed https://cert.europa.eu/publications/security-advisories-rss
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-21

## cert-pl — CERT Polska / NASK [essential/active, essential, lookback 26 h, rss, rel A]
url https://cert.pl/en/news/ · feed https://cert.pl/en/rss.xml
probe: new, 2 unseen in-window item(s)
  - 2026-12-22 Vulnerabilities in Sylius software <https://cert.pl/en/posts/2026/12/CVE-2026-144751/>
  - 2026-12-22 Vulnerabilities in yii2-grid software <https://cert.pl/en/posts/2026/12/CVE-2026-150101/>
notes … publisher's content, not a recipe fault. | 2026-12-20 2026-12-20 audit: RSS current (newest item 2026-12-18); no window entry cites it because its window items were CVE disclosures in niche products.

## cisa-advisories — CISA Cybersecurity Advisories [essential/active, essential, lookback 26 h, bridge, rel A]
url https://www.cisa.gov/news-events/cybersecurity-advisories · feed https://www.cisa.gov/cybersecurity-advisories/all.xml · recipe `cisa csaf-recent 10`
probe: new, 1 unseen in-window item(s)
  - 2026-12-22 CISA Adds Two Known Exploited Vulnerabilities to Catalog <https://www.cisa.gov/news-events/alerts/2026/12/22/cisa-adds-two-known-exploited-vulnerabilities-catalog>
notes …02 it carries the 2026-11-30 agentic-framework alert and the KEV-addition alerts, so no separate alerts feed is needed. The direct read works again, and the probe swept it as quiet in the 13:25Z fire.

## cisa-kev — CISA Known Exploited Vulnerabilities Catalog [essential/active, essential, lookback 26 h, api, rel A]
url https://www.cisa.gov/known-exploited-vulnerabilities-catalog
notes ….08.18 and the four 2026-08-18 additions; the feed path works when every cisa.gov HTML path 403s. | 2026-09-30 (v4.18): KEV stays on `cisa-kev`, which reads in-container with no reader. CLAUDE.md now allows WebFetch on cisa.gov pages that have no structured recipe (news, alerts, directives), so the older 'Do NOT call WebFetch on cisa.gov' line applies to the KEV feed only. (2026-09-30T0634Z-audit)

## enisa-euvd — ENISA EU Vulnerability Database (EUVD) [essential/active, essential, lookback 26 h, api, rel A]
url https://euvd.enisa.europa.eu/ · recipe `enisa-euvd window --hours 48`
notes …ads the window itself with `fetch_source.py enisa-euvd window --hours <window>` (the search API paged, every record at 9.0+ published in the window plus the exploited listing's updates, compact rows) and closes slice.S1.md with it, CVEs already in cves_seen folded. The `recent` listings return eight rows each and are a spot check only. Drill a row through the vendor advisory its record references.

## ncsc-ch-security-hub — NCSC Switzerland — Cyber Security Hub (CSH) / GovCERT.ch [essential/active, essential, lookback 26 h, api, rel A]
url https://security-hub.ncsc.admin.ch/#/dashboard · recipe `ncsc-csh recent 1 --json`, probed as `ncsc-csh recent 60 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-21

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
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-17

## paloalto-psirt — Palo Alto Networks Security Advisories [essential/active, essential, lookback 26 h, rss, rel A]
url https://security.paloaltonetworks.com/ · feed https://security.paloaltonetworks.com/rss.xml
probe: quiet, 0 unseen in-window item(s), 2 already cited — 2 in-window item(s), all already cited or triaged by an earlier fire

## adobe-psirt — Adobe PSIRT — Security Bulletins [standard/active, new, lookback 26 h, bridge, rel A]
url https://www.adobe.com/chimera-api/collection?originSelection=hawks&contentTypeTags=caas:content-type/documentation&collectionTags=caas:trust-center/security-bulletin&language=en&country=us&size=250&draft=false · recipe `adobe 20`, probed as `adobe 60 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 4 unseen in-window item(s)
  - 2026-12-22 APSB26-240 aem-forms (Priority 2, 43 CVEs) <https://www.adobe.com/trust/security/products/aem-forms/apsb26-240>
  - 2026-12-22 APSB26-200 photoshop (Priority 3, 2 CVEs) <https://www.adobe.com/trust/security/products/photoshop/apsb26-200>
  - 2026-12-22 APSB26-199 experience-manager (Priority 2, 1 CVEs) <https://www.adobe.com/trust/security/products/experience-manager/apsb26-199>
  - 2026-12-22 APSB26-193 dng-sdk (Priority 3, 7 CVEs) <https://www.adobe.com/trust/security/products/dng-sdk/apsb26-193>
notes … CVEs | bulletin), newest first by cardDate, and `--json` the feed shape the planner probes, so the record is probed like a feed. Per-bulletin CVE tables still read raw with `url <bulletin> --direct`.

## aikido-security — Aikido Security (aikido.dev) [standard/active, new, lookback 26 h, rss, rel B]
url https://www.aikido.dev/blog · feed https://www.aikido.dev/blog/rss.xml
probe: new, 2 unseen in-window item(s)
  - 2026-12-22 Unauthenticated remote code execution in self-hosted eve, Vercel’s AI agent framework <https://www.aikido.dev/blog/vercel-eve-rce-vulnerability>
  - 2026-12-22 Swing and miss, twice: the official Milvus SDK ships a broken stealer <https://www.aikido.dev/blog/pymilvus-compromised>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## depthfirst — depthfirst.com (security research blog) [standard/active, new, lookback 26 h, rss, rel C]
url https://depthfirst.com · feed https://depthfirst.com/rss.xml
probe: new, 3 unseen in-window item(s)
  - 2026-12-22 Changing the economics of cyber defense: Introducing dfs-flash1 <https://depthfirst.com/post/introducing-dfs-flash1>
  - 2026-12-22 Introducing dfs-flash1 <https://depthfirst.com/research/dfs-flash1>
  - 2026-12-22 Break the chain: A CISO’s survival guide for ARTEX <https://depthfirst.com/post/break-the-chain-a-cisos-survival-guide-for-artex>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## github-advisory — GitHub Advisory Database [standard/active, new, lookback 26 h, bridge, rel B]
url https://github.com/advisories · recipe `ghsa 100 --feed`, probed as `ghsa 100 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 6 unseen in-window item(s)
  - 2026-12-22 AbstractIntegratedModule: Pickle loads Security Vulnerability in the P2P Layer (pip:AbstractIntegratedModule, CVSS 9.2) <https://github.com/advisories/GHSA-cj6c-8r52-wgg4>
  - 2026-12-22 OpenAM has remote code execution via XACML policy import (maven:org.openidentityplatform.openam:openam-entitlements, CVSS 9.1) <https://github.com/advisories/GHSA-f4gj-9m66-8rcx>
  - 2026-12-22 OpenAM: Groovy script sandbox escape leads to authenticated RCE (maven:org.openidentityplatform.openam:openam-scripting, CVSS 9.9) <https://github.com/advisories/GHSA-5hgj-6j53-p729>
  - 2026-12-22 pnpm v12 global-virtual-store escape: dependency manifest version path traversal writes files outside the store (npm:pnpm, CVSS 10.0) <https://github.com/advisories/GHSA-jg5c-8mvg-5wph>
  - 2026-12-22 vm2 host Promise species handling allows sandbox escape (npm:vm2, CVSS 10.0) <https://github.com/advisories/GHSA-6454-5x88-m6jw>
  - 2026-12-22 vm2: Sandbox escape to host RCE via nullish this-receiver on non-strict host function (npm:vm2, CVSS 10.0) <https://github.com/advisories/GHSA-j89j-5m6r-cr2q>
notes …ge, summary). S1 read this record by hand in every fire of 2026-12-04 to 12-07, up to 100 records with their full descriptions. `ghsa 100 --days N` prints the lines, `--severity high` widens the read.

## jpcert — JPCERT/CC (Japan) [standard/active, new, lookback 26 h, rss, rel A]
url https://www.jpcert.or.jp/english/index.html · feed https://www.jpcert.or.jp/english/rss/jpcert-en.rdf
probe: new, 1 unseen in-window item(s)
  - 2026-12-22 Security Alert: Alert Regarding Multiple Vulnerabilities (CVE-2026-139968, CVE-2026-144980, CVE-2026-150519, and CVE-2026-154040) in Movable Type <https://www.jpcert.or.jp/english/at/2026/at260042.html>
notes …lity audit: the HTML alert page returns an empty skeleton on extract and WebFetch; discovery via python3 tools/fetch_source.py feed https://www.jpcert.or.jp/english/rss/jpcert-en.rdf 20 (dated items).

## keycloak — Keycloak Project (security advisories / release notes) [standard/active, new, lookback 26 h, rss, rel A]
url https://www.keycloak.org/security · feed https://www.keycloak.org/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-22 Multi-hop Delegation for AI Agents with Keycloak <https://www.keycloak.org/2026/12/keycloak-as-authorization-server-for-multi-hop-delegation> [covered? keycloak → 2026-12-19/cve-2026-127227-red-hat-keycloak-external-identity-brokering (publisher cited, dated after its last update)]
notes …9-29: rss_url pinned to https://www.keycloak.org/rss.xml (fetch_method is rss but the feed lived only in the notes, so it never reached the research slice). (2026-09-29 operator-directed setup review)

## mysites-guru — mySites.guru (Joomla/WordPress fleet security) [standard/active, new, lookback 26 h, rss, rel B]
url https://mysites.guru/blog/ · feed https://mysites.guru/rss.xml
probe: new, 4 unseen in-window item(s)
  - 2026-12-22 GDPR 2.31.2 for Joomla: Update, Then Switch Off Two Options <https://mysites.guru/blog/gdpr-joomla-extension-2-31-2-session-id/>
  - 2026-12-22 JRealtime Analytics 3.17 Fixes an SQL Injection Any Visitor Could Reach <https://mysites.guru/blog/jrealtime-analytics-3-17-security-release/>
  - 2026-12-22 iCagenda 4.0.19: A Stolen Password Hash Was Enough to Log In <https://mysites.guru/blog/icagenda-4-0-19-security-release/>
  - 2026-12-22 AcyMailing 11.3.0 Fixes Stored XSS and Closes the Rest of the Subscriber Takeover <https://mysites.guru/blog/acymailing-11-3-0-security-release/>
notes …udits (2026-07-26, 08-02, 08-24) recovered a miss from this stream. `https://mysites.guru/rss.xml` returns HTTP 200 with dated items over direct transport (verified 2026-08-24). Do NOT re-pin to jina.

## onapsis — Onapsis Research Labs [standard/active, new, lookback 26 h, rss, rel B]
url https://onapsis.com/blog · feed https://onapsis.com/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-22 RISE with SAP Cyber-Resilience: A New Shared Responsibility Model <https://onapsis.com/resources/solution-briefs/rise-with-sap-cyber-resilience-a-new-shared-responsibility-model/>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## pwn-ai — PWN.AI (Nigusu Kasahun) [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://pwn.ai/blog/ · recipe `sitemap https://pwn.ai/sitemap.xml --prefix https://pwn.ai/blog/`
probe: new, 6 unseen in-window item(s), 1 already cited, 1 triaged and dropped by an earlier fire (`--items pwn-ai` lists them) — an earlier fire's probe listed every unseen page: each lastmod moved on an old page, a revision or a re-save, so open one only where a revision would matter (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-23 kvmescape <https://pwn.ai/blog/kvmescape> [listed before: its lastmod moved, not a new post]
  - 2026-12-23 chrome escape <https://pwn.ai/blog/chrome-escape> [listed before: its lastmod moved, not a new post]
  - 2026-12-23 pwnescape <https://pwn.ai/blog/pwnescape> [listed before: its lastmod moved, not a new post]
  - 2026-12-23 firecracker escape <https://pwn.ai/blog/firecracker-escape> [listed before: its lastmod moved, not a new post]
  - 2026-12-23 click2shell <https://pwn.ai/blog/click2shell> [listed before: its lastmod moved, not a new post]
  - 2026-12-22 imagemagick from arbitrary file read to rce in every policy zeroday <https://pwn.ai/blog/imagemagick-from-arbitrary-file-read-to-rce-in-every-policy-zeroday> [listed before: its lastmod moved, not a new post]
notes …e health check reads it inside the container (extract+direct), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## rapid7-research — Rapid7 Research [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.rapid7.com/blog/ · feed https://www.rapid7.com/rss.xml · recipe `url --direct https://www.rapid7.com/blog/rss/`
probe: new, 1 unseen in-window item(s)
  - 2026-12-22 CVE-2026-113805, CVE-2026-113806, CVE-2026-113807: Cloud Inventory / ScanWorkX / Multiple CVEs <https://www.rapid7.com/blog/post/ve-cve-2026-113805-cve-2026-113806-cve-2026-113807-cloud-inventory-scanworkx>
notes … through it. | 2026-12-01: the CVE-2026-125958 disclosure (2026-11-30) reads with `extract` and is the source of an update record on 2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline.

## sansec-research — Sansec [standard/active, new, lookback 26 h, rss, rel B]
url https://sansec.io/research · feed https://sansec.io/atom.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-22 QuickFetch supply chain attacks hit DigiCert and Barnes & Noble <https://sansec.io/research/quickfetch-supply-chain-attacks>
notes …PSB ids). Use rss fetch_method, keep url as the human page. (2026-09-29T2134Z-audit) | 2026-10-16 BlockStrap analysis (2026-10-15) read with `extract` and used as an update to the Adobe October entry.

## snyk-research — Snyk Security Research [standard/active, new, lookback 26 h, rss, rel B]
url https://snyk.io/blog/ · feed https://snyk.io/blog/feed/
probe: new, 3 unseen in-window item(s)
  - 2026-12-22 NemesIIS Changed the Patch-to-Worm Clock - Snyk API & Web Detects It Today <https://snyk.io/blog/nemesiis-changed-patch-to-worm-clock-snyk-api-web/> [covered? nemesiis → 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net (publisher not cited, older than its last update)]
  - 2026-12-22 pymilvus 3.0.6: How a Hijacked sre-ci-robot Account Shipped a Credential Stealer Through Trusted Publishing <https://snyk.io/blog/pymilvus-pypi-compromise-credential-stealer/>
  - 2026-12-22 LeaderboardCoup on skills.sh: what Snyk's scans of the malicious skills show <https://snyk.io/blog/leaderboardcoup-skills-sh-malicious-agent-skills/> [covered? leaderboardcoup → 2026-12-22/leaderboardcoup-about-9-100-malicious-ai-agent-skills (publisher not cited, older than its last update)]
notes …2026-09-29: rss_url pinned to https://snyk.io/blog/feed/ (fetch_method is rss but the feed lived only in the notes, so it never reached the research slice). (2026-09-29 operator-directed setup review)

## socket-dev-blog — Socket Security (socket.dev blog) [standard/active, new, lookback 26 h, rss, rel B]
url https://socket.dev/blog · feed https://socket.dev/api/blog/feed.atom
probe: new, 1 unseen in-window item(s)
  - 2026-12-22 PyMilvus Supply Chain Attack Targets Cloud and AI Developer Credentials <https://socket.dev/blog/pymilvus-compromise?utm_medium=feed>
notes … (S4): `extract https://socket.dev/blog/litellm-attack-timeline` returns only the first paragraph (852 chars, article body is client-rendered); WebFetch read the full post. Recipe note for the record.

## sonatype — Sonatype (Software Supply Chain Research) [standard/active, new, lookback 26 h, rss, rel B]
url https://www.sonatype.com/blog · feed https://www.sonatype.com/blog/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-22 2026: A Year of Progress, and a Lot of Waste Still to Find <https://www.sonatype.com/blog/2026-a-year-of-progress-and-a-lot-of-waste-still-to-find>
notes … rss_url pinned to https://www.sonatype.com/blog/rss.xml (fetch_method is rss but the feed lived only in the notes, so it never reached the research slice). (2026-09-29 operator-directed setup review)

## trail-of-bits — Trail of Bits [standard/active, new, lookback 26 h, rss, rel B]
url https://blog.trailofbits.com/ · feed https://blog.trailofbits.com/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-22 Escaping the Lean web editor's sandbox <https://blog.trailofbits.com/2026/12/22/escaping-the-lean-web-editors-sandbox/>
notes …he blog.trailofbits.com host. | 2026-10-17 (2026-10-17T0256Z-intel): S1: `feed https://blog.trailofbits.com/feed/ 10` reads direct with dates; rss_url pinned and fetch_method switched webfetch -> rss.

## trustwave-spiderlabs — LevelBlue (formerly Trustwave) SpiderLabs [standard/active, new, lookback 26 h, rss, rel B]
url https://www.levelblue.com/blogs/spiderlabs-blog · feed https://www.levelblue.com/blogs/spiderlabs-blog/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-22 An Analysis of Recent ValleyRAT Campaigns <https://www.levelblue.com/blogs/spiderlabs-blog/an-analysis-of-recent-valleyrat-campaigns>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## vulncheck — VulnCheck [standard/active, new, lookback 26 h, rss, rel B]
url https://www.vulncheck.com/blog · feed https://www.vulncheck.com/feed/blog/atom.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-22 Seeing What Attackers Do Before They Strike: New Canary Features Reveal Targeted Exploitation <https://www.vulncheck.com/blog/canary-pre-exploitation-activity>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## wordfence — Wordfence Threat Intelligence [standard/active, new, lookback 26 h, rss, rel B]
url https://www.wordfence.com/blog/ · feed https://www.wordfence.com/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-22 Quarterly WordPress Threat Intelligence Report – Q3 2026 <https://www.wordfence.com/blog/2026/12/quarterly-wordpress-threat-intelligence-report-q3-2026/>
notes …article-body recipe. | 2026-10-18 (S3): the feed https://www.wordfence.com/feed/ works directly and surfaced the Rank Math PSA within hours; `extract` of the blog is served through the metered reader.

## cccs-alerts — Canadian Centre for Cyber Security, alerts and advisories feed [standard/active, new, lookback 26 h, rss, rel A]
url https://www.cyber.gc.ca/en/alerts-advisories · feed https://www.cyber.gc.ca/api/cccs/atom/v1/get?feed=alerts_advisories&lang=en
probe: new, 5 unseen in-window item(s)
  - 2026-12-22 Webmin security advisory (AV26-1296) <https://cyber.gc.ca/en/alerts-advisories/webmin-security-advisory-av26-1296>
  - 2026-12-22 ServiceNow security advisory (AV26-1285) – Update 1 <https://cyber.gc.ca/en/alerts-advisories/servicenow-security-advisory-av26-1285> [covered? servicenow → 2026-12-20/servicenow-ai-platform-cve-2026-138442-unauthenticated (publisher not cited, dated after its last update)]
  - 2026-12-22 Apple security advisory (AV26-1294) - Update 1 <https://cyber.gc.ca/en/alerts-advisories/apple-security-advisory-av26-1294>
  - 2026-12-22 Samba security advisory (AV26-1295) <https://cyber.gc.ca/en/alerts-advisories/samba-security-advisory-av26-1295> [covered? samba → 2026-12-20/cve-2026-125632-samba-anonymous-svcctl-memory-disclosure (publisher not cited, dated after its last update)]
  - 2026-12-22 Trellix security advisory (AV26-1293) <https://cyber.gc.ca/en/alerts-advisories/trellix-security-advisory-av26-1293> [covered? trellix → 2026-12-16/trellix-hx-console-10-0-5-three-unauthenticated-critical (publisher not cited, dated after its last update)]
notes …raw HTML with the text inside. | 2026-10-09 (2026-10-09T0255Z-intel): promoted candidate to active: cited by published entries from the promotion-due count in the state digest (sources.promotion_due).

## jfrog-security-research — JFrog Security Research [standard/active, new, lookback 26 h, rss, rel B]
url https://research.jfrog.com/ · feed https://research.jfrog.com/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-22 That's Awkward - Official Milvus SDK on PyPI Hijacked, delivers a Credential Stealer that doesn't actually work <https://research.jfrog.com/post/pymilvus-pypi-compromise/>
notes …d article bodies read with `extract`. Candidate: promote to active after 3 contributing runs. | 2026-10-29: promoted to active (promotion_due: cited by published entries from 3 or more distinct runs).

## veeam-kb-security — Veeam Knowledge Base (security bulletins) [standard/active, new, lookback 26 h, rss, rel A]
url https://www.veeam.com/knowledge-base.html?type=security · feed https://www.veeam.com/services/open/kb/rss-feed
probe: new, 2 unseen in-window item(s)
  - 2026-12-22 How to Remove a Proxmox VE Host From a Cluster That Is Added to Veeam Backup & Replication in Cluster Manager <https://www.veeam.com/kb4990>
  - 2026-12-22 Release Information for NetApp ONTAP Plug-In for Veeam Backup & Replication <https://www.veeam.com/kb4904>
notes …f works (`feed https://www.veeam.com/services/open/kb/rss-feed 10` returns dated items) and carries the 'Vulnerabilities Resolved in ...' bulletins among them, so content_scope is set to general-news.

## safedep — SafeDep (open-source supply-chain research) [standard/active, new, lookback 26 h, rss, rel B]
url https://safedep.io/blog · feed https://safedep.io/rss.xml
probe: new, 2 unseen in-window item(s)
  - 2026-12-22 Open Interpreter CI Attack Targets 22 Secrets in Three Repositories <https://safedep.io/blog/open-interpreter-ci-secret-theft>
  - 2026-12-22 pymilvus 3.0.6 Compromised on PyPI: 3.3M Monthly Downloads <https://safedep.io/blog/pymilvus-pypi-compromise>
notes … `extract` reads each post. Candidate: promote to active after 3 contributing runs. | 2026-10-30 (2026-10-30T0255Z-intel): promoted to active, cited by published entries from at least 3 distinct runs.

## xerox-security-bulletins — Xerox Security Bulletins (Xerox Security Content) [standard/candidate, new, lookback 26 h, bridge, rel A]
url https://security.business.xerox.com/en-us/documents/bulletins/ · feed https://security.business.xerox.com/en-us/documents/bulletins/feed
probe: new, 2 unseen in-window item(s)
  - 2026-12-22 Xerox Security Bulletin XRX26-026 for Xerox FreeFlow Print Server v9/Solaris 11.4 — October 2026 Security Patch Cluster <https://security.business.xerox.com/wp-content/uploads/2026/12/Xerox-Security-Bulletin-XRX26-026-for-Xerox-FreeFlow-Print-Server-v9_Solaris-11.4-—-October-2026-Security-Patch-Cluster.pdf> [covered? xerox → 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november (publisher cited, dated after its last update)]
  - 2026-12-22 Xerox Security Bulletin XRX26-016 for PHP2Shell Vulnerabilities CVE-2026-109618 and CVE-2026-109619 v8 <https://security.business.xerox.com/wp-content/uploads/2026/11/Xerox_Security_Bulletin_XRX26-016_PHP2Shell_CVE-2026-109618_CVE-2026-109619_v8.pdf> [covered? CVE-2026-109618 → 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november (publisher cited, dated after its last update)]
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-12-01). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## aws-security-bulletins — AWS Security Bulletins [standard/active, new, lookback 26 h, rss, rel A]
url https://aws.amazon.com/security/security-bulletins/ · feed https://aws.amazon.com/security/security-bulletins/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-22 CVE-2026-158040 - Code execution via loading of bundled precompiled classes in Amazon Deep Java Library <https://aws.amazon.com/security/security-bulletins/rss/2026-238-aws/>
notes …open items. Candidate: promote to active after 3 contributing runs. | 2026-11-24 intel fire (v4.25): promoted candidate to active: cited by 3 or more distinct runs (state digest sources.promotion_due)

## oss-security — oss-security mailing list (openwall.com) [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.openwall.com/lists/oss-security/ · feed https://seclists.org/rss/oss-sec.rss
probe: new, 15 unseen in-window item(s) · the feed reaches back only to 2026-12-22T17:12Z: read the listing for what the source published between the lookback start and then
  - 2026-12-23 Mail-Make versions before 0.24.0 for Perl (7 CVEs) <https://seclists.org/oss-sec/2026/q4/1292>
  - 2026-12-23 CHI for Perl (5 CVEs) <https://seclists.org/oss-sec/2026/q4/1291>
  - 2026-12-23 CryptX versions before 0.092_001 for Perl (2 CVEs) <https://seclists.org/oss-sec/2026/q4/1290>
  - 2026-12-22 CVE-2026-147205: Apache CouchDB: Gzip request bodies inflate to the 4 GB default limit <https://seclists.org/oss-sec/2026/q4/1289>
  - 2026-12-22 CVE-2026-147198: Apache CouchDB: Authenticated configuration denylist bypass via the log file leads to OS command execution <https://seclists.org/oss-sec/2026/q4/1288>
  - 2026-12-22 CVE-2026-147197: Apache CouchDB: Authenticated blind SSRF via POST /_replicate <https://seclists.org/oss-sec/2026/q4/1287>
  - 2026-12-22 CVE-2026-147196: Apache CouchDB: JavaScript _rewrite functions can escape the database <https://seclists.org/oss-sec/2026/q4/1286>
  - 2026-12-22 CVE-2026-147195: Apache CouchDB: Low-privilege atom-table exhaustion via replication socket_options/ibrowse_options <https://seclists.org/oss-sec/2026/q4/1285>
  - 2026-12-22 CVE-2026-147194: Apache CouchDB: Replicator member become owner of other member’s replication job document <https://seclists.org/oss-sec/2026/q4/1284>
  - 2026-12-22 CVE-2026-147182: Apache CouchDB: Potential Credential and Document Disclosure <https://seclists.org/oss-sec/2026/q4/1283>
  - 2026-12-22 CVE-2026-141361: Apache CouchDB: Proxy-Authorization Header Exposed to Design Document Request Objects <https://seclists.org/oss-sec/2026/q4/1282>
  - 2026-12-22 CVE-2026-121605: Apache CouchDB: CRLF Header Injection <https://seclists.org/oss-sec/2026/q4/1281>
  - … 3 more: `python3 tools/plan_sweep.py <run-id> --items oss-security`
notes …s about a day or less, so the probe marks it partial when it falls short: read the openwall day index for the rest. Cite the openwall or seclists message URL. | 2026-12-03 (platform review): the month index https://www.openwall.com/lists/oss-security/<YYYY>/<MM>/ reads cleanly with extract and lists every post of the month (from the demoted duplicate openwall-oss-security, 2026-12-02T2049Z-intel).

## picus-security-blog — Picus Security Blog [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.picussecurity.com/resource/blog · recipe `sitemap https://www.picussecurity.com/sitemap.xml --prefix https://www.picussecurity.com/resource/blog/`
probe: new, 3 unseen in-window item(s) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-22 simulating and preventing cyber attacks critical infrastructure <https://www.picussecurity.com/resource/blog/simulating-and-preventing-cyber-attacks-critical-infrastructure>
  - 2026-12-22 nspm 19 guide key requirements deadlines and how to prepare <https://www.picussecurity.com/resource/blog/nspm-19-guide-key-requirements-deadlines-and-how-to-prepare>
  - 2026-12-22 owasp top 10 for agentic applications 2026 what every security team should know <https://www.picussecurity.com/resource/blog/owasp-top-10-for-agentic-applications-2026-what-every-security-team-should-know> [listed before: its lastmod moved, not a new post]
notes …urce` lists the posts. | 2026-12-02 (platform review, v4.40): health_cmd is a sitemap scoped to the publication path, so plan_sweep probes this feedless source and source_health reads the same listing

## balbooa-blog — Balbooa (Gridbox vendor blog) [standard/candidate, new, lookback 26 h, bridge, rel A]
url https://www.balbooa.com/blog · recipe `sitemap https://www.balbooa.com/blog --prefix https://www.balbooa.com/blog/`
probe: new, 1 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  gridbox 3 0 1 shipping integrations api and more <https://www.balbooa.com/blog/gridbox/gridbox-3-0-1-shipping-integrations-api-and-more>
notes …egitimately mixed publisher). | 2026-12-07 (platform review, v4.96): health_cmd set so the planner probes this record mechanically, tested live: the blog's links read as an undated sitemap (37 items).

## github-blog-git — GitHub Blog (Git security announcements) [standard/active, new, lookback 26 h, bridge, rel A]
url https://github.blog/open-source/git/ · recipe `feed https://github.blog/open-source/git/feed/`
probe: new, 1 unseen in-window item(s)
  - 2026-12-22 What if your data analytics agent can learn in between requests? <https://blog.github.com/ai-and-ml/github-copilot/qubot-season-two-how-githubs-in-house-analytics-agent-learned-to-dream/>
notes … distinct runs (state digest promotion_due). | 2026-12-06 health_cmd: the category's WordPress feed reads cleanly and is dated. Prompted by the platform review of 2026-12-06 (unprobed active records).

## cis-msisac-advisories — Center for Internet Security (MS-ISAC) Cybersecurity Advisories [standard/candidate, new, lookback 26 h, rss, rel B]
url https://www.cisecurity.org/advisory · feed https://www.cisecurity.org/feed/advisories
probe: new, 2 unseen in-window item(s)
  - 2026-12-22 Multiple Vulnerabilities in ServiceNow AI Platform Could Allow for Arbitrary Code Execution <https://www.cisecurity.org/advisory/multiple-vulnerabilities-in-servicenow-ai-platform-could-allow-for-arbitrary-code-execution_2026-164> [covered? servicenow ai platform → 2026-12-20/servicenow-ai-platform-cve-2026-138442-unauthenticated (publisher not cited, dated after its last update)]
  - 2026-12-22 A Vulnerability in Samba Could Allow for Information Disclosure <https://www.cisecurity.org/advisory/a-vulnerability-in-samba-could-allow-for-information-disclosure_2026-163> [covered? samba → 2026-12-20/cve-2026-125632-samba-anonymous-svcctl-memory-disclosure (publisher not cited, dated after its last update)]
notes …l) and gives a dated cross-vendor release calendar that doubles as a scheduled-release check for S1. An aggregator of vendor advisories, so reliability B and each item traces to the vendor's own page.

## broadcom-vmware-security-advisories — Broadcom security advisories (VMware VMSA, Tanzu, Symantec, CA enterprise software) [standard/active, new, lookback 26 h, api, rel A]
url https://support.broadcom.com/web/ecx/security-advisory?segment=VC · recipe `broadcom 20 --feed`, probed as `broadcom 20 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 1 unseen in-window item(s), 1 whose every CVE an entry covers, 1 triaged and dropped by an earlier fire (`--items broadcom-vmware-security-advisories` lists them)
  - 2026-12-22 VMSA-2026-0013 : Kubernetes' server side request forgery (SSRF) vulnerability (CVE-2026-126533) (Critical, 1 CVEs, revised 2026-12-22, first published 2026-12-17) <https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/40167>
notes … `extract`. Symantec's and some IMS ones redirect to a Broadcom sign-in (2026-12-03: 39897, 39845, 39632): the listing line is the lead, the CVE's EUVD record or the product's KB article the citation.

## ubuntu-usn — Ubuntu Security Notices (Canonical) [standard/active, new, lookback 26 h, rss, rel A]
url https://ubuntu.com/security/notices · feed https://ubuntu.com/security/notices/rss.xml
probe: new, 4 unseen in-window item(s)
  - 2026-12-22 USN-9892-1: Linux kernel (NVIDIA BaseOS) vulnerabilities <https://ubuntu.com/security/notices/USN-9892-1>
  - 2026-12-22 USN-9890-1: libcaca vulnerabilities <https://ubuntu.com/security/notices/USN-9890-1>
  - 2026-12-22 USN-9888-2: PHP vulnerabilities <https://ubuntu.com/security/notices/USN-9888-2>
  - 2026-12-22 USN-9889-1: Error.pm vulnerability <https://ubuntu.com/security/notices/USN-9889-1>
notes …y/CVE-<id> lists fixed builds per release and reads with `extract`. | 2026-11-24 intel fire (v4.25): promoted candidate to active: cited by 3 or more distinct runs (state digest sources.promotion_due)

## debian-security-tracker — Debian Security Tracker [standard/active, new, lookback 26 h, bridge, rel A]
url https://security-tracker.debian.org/tracker/ · feed https://www.debian.org/security/dsa · recipe `extract https://security-tracker.debian.org/tracker/CVE-2026-99362`
probe: new, 2 unseen in-window item(s)
  - 2026-12-22 DSA-6730-1 lemonldap-ng - security update <https://lists.debian.org/debian-security-announce/2026/msg00653.html>
  - 2026-12-22 DSA-6729-1 mediawiki - security update <https://lists.debian.org/debian-security-announce/2026/msg00652.html>
notes …6-12-14 (S1): lists.debian.org and www.debian.org DSA pages answer extract with a proof-of-work challenge; extract security-tracker.debian.org/tracker/DSA-<n>-1 lists the DSA's CVEs and fixed version.

## anthropic-research — Anthropic (anthropic.com/research), security research and disclosure writeups [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.anthropic.com/research · recipe `sitemap https://www.anthropic.com/sitemap.xml --prefix https://www.anthropic.com/research/`
probe: new, 5 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items anthropic-research` lists them) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-23 will claude discover dark matter <https://www.anthropic.com/research/will-claude-discover-dark-matter>
  - 2026-12-22 oss scanner dec 2026 <https://www.anthropic.com/research/oss-scanner-dec-2026>
  - 2026-12-22 progress on flashprove <https://www.anthropic.com/research/progress-on-flashprove> [listed before: its lastmod moved, not a new post]
  - 2026-12-22 contextual retrieval <https://www.anthropic.com/research/contextual-retrieval> [listed before: its lastmod moved, not a new post]
  - 2026-12-22 multi agent research system <https://www.anthropic.com/research/multi-agent-research-system> [listed before: its lastmod moved, not a new post]
notes …ns) | 2026-12-03 (platform review): the probe reads the site's sitemap under the blog path, slug titles and lastmod dates, so a re-saved old post can show as new (take each post's date from its page).

## euvd-exploited-vendor-watch — ENISA EUVD vendor watch (exploited edge, file-transfer, remote-access, webmail, print, identity, collaboration and AI-serving products without a feed) [standard/active, new, lookback 26 h, api, rel A]
url https://euvd.enisa.europa.eu/search · recipe `enisa-euvd vendor Progress Software SolarWinds Roundcube Fortra Juniper Networks Barracuda Networks BeyondTrust Commvault Cleo CrushFTP Gladinet SimpleHelp RARLAB CyberArk Nextcloud Moodle Jenkins PaperCut Ubiquiti SmarterTools geoserver Ping Identity Omnissa ownCloud ONLYOFFICE TrueConf Sangoma FreePBX Hikvision Ahsay Kentico BerriAI langflow --days 7 --feed`, probed as `enisa-euvd vendor Progress Software SolarWinds Roundcube Fortra Juniper Networks Barracuda Networks BeyondTrust Commvault Cleo CrushFTP Gladinet SimpleHelp RARLAB CyberArk Nextcloud Moodle Jenkins PaperCut Ubiquiti SmarterTools geoserver Ping Identity Omnissa ownCloud ONLYOFFICE TrueConf Sangoma FreePBX Hikvision Ahsay Kentico BerriAI langflow --days 7 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 1 unseen in-window item(s)
  - 2026-12-22 Progress Software: Progress Software Corporation Sitefinity · 2 CVE(s) CVE-2026-144297, CVE-2026-144298 · max 8.8 <https://community.progress.com/s/article/Sitefinity-Critical-Security-Advisory-for-Addressing-Security-Vulnerabilities-December-2026>
notes …ne-security-advisories), so the earlier remark that Zoho is covered through manageengine-metal no longer holds. Thirty-three vendors read in 14 s and listed 15 advisories for the 7 days to 2026-12-07.

## teamviewer-security-bulletins — TeamViewer Security Bulletins (teamviewer.com) [standard/candidate, new, lookback 26 h, bridge, rel A]
url https://www.teamviewer.com/en/resources/trust-center/security-bulletins/ · recipe `sitemap https://www.teamviewer.com/en/resources/trust-center/security-bulletins/ 20 --prefix https://www.teamviewer.com/en/resources/trust-center/security-bulletins/tv-`
probe: new, 1 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  TV-2026-1020 — Security Update for Vulnerabilities in TeamViewer Clients <https://www.teamviewer.com/en/resources/trust-center/security-bulletins/tv-2026-1020/> [covered? teamviewer → 2026-12-10/cve-2026-125690-teamviewer-clients-network-code-execution (publisher cited)]
notes … since the last fire's read. `extract <bulletin URL>` reads each bulletin, and the listing's table prints each bulletin's date, CVEs, CVSS and affected products. Promote after three contributing runs.

## field-effect — Field Effect (security intelligence blog) [standard/active, new, lookback 26 h, rss, rel B]
url https://fieldeffect.com/blog · feed https://fieldeffect.com/blog/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-22 Critical Mirth Connect vulnerability exploited <https://fieldeffect.com/blog/critical-mirth-connect-vulnerability-exploited>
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
url https://www.lupovis.io/blog
notes …he first observed second-implant detail on the Vite dev-server flaw (CVE-2026-140097) ahead of the trade press. No feed found (rss.xml, feed, feed.xml all 404); read the blog index and posts with `fetch_source.py extract <URL>`. | 2026-12-21 (2026-12-21T0355Z-intel): promoted candidate to active, cited by published entries from 3 distinct runs (latest 2026-12-12T0356Z-intel; sources.promotion_due)

## msrc-blog — Microsoft Security Response Center (MSRC) [standard/active, rotation, lookback 26 h, bridge, rel A]
url https://www.microsoft.com/en-us/msrc/blog
notes …d 0 bytes in a probe when the jina key pool answered HTTP 402; retry after the pool is refilled or read posts with `extract`. | 2026-12-03 (platform review, v4.64): fetch_method webfetch -> bridge: the health check reads it inside the container (extract+direct), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## samba-security — Samba Team security advisories (samba.org/samba/security) [standard/candidate, rotation, lookback 26 h, bridge, rel A]
url https://www.samba.org/samba/security/
notes …s with extract. | 2026-12-20 2026-12-20 (2026-12-20T0355Z-intel): /samba/security/ is a meta-refresh stub that extract follows to /samba/history/security.html; per-CVE pages /samba/security/<CVE>.html read cleanly with extract and print no date (the advisory index table and BSI/Ubuntu carry 2026-12-17). The 2026-12-17 release (eight CVEs, one pre-auth) was first published as an entry on this fire.

## vulncheck-advisories — VulnCheck advisories (CNA) [standard/active, rotation, lookback 26 h, bridge, rel B]
url https://www.vulncheck.com/advisories
notes …Added 2026-12-19T0355Z-intel: CNA records for open-source products that vendors publish only as GitHub commits (Nextcloud 2FA bypass CVE-2026-155682 in this fire). Reads with extract. | 2026-12-19 (2026-12-19T0355Z-intel): promoted candidate to active, cited by published entries from 22 distinct runs (latest 2026-12-10T0355Z-intel; sources.promotion_due)

## wiz-blog — Wiz Research Blog [standard/active, rotation, lookback 26 h, rss, rel B]
url https://www.wiz.io/blog · feed https://www.wiz.io/api/feed/cloud-threat-landscape/rss.xml
probe: stale-feed — 2026-10-21
notes …iz CIRT posts on 2026-10-19 and 2026-10-20; it was in no slice this fire, so include it in the next rotation. | 2026-12-03 (platform review, v4.64): fetch_method webfetch -> rss: its feed reads directly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## enisa-euvd window (read by the planner: do not fetch the listings again)
Triage these lines like probe items: drill a record only when its product and mechanics can clear PD-11(b) (exploited, or pre-auth RCE on an exposed edge class with a public PoC and verified scanning, or mechanics that force the timeline, on a product the constituency runs), through the vendor advisory its record references. A CVE already in cves_seen is covered ground: `coverage_lookup.py check` before treating it as new.
critical (9.0+) published 2026-12-22T00:55 to 2026-12-23T03:55 UTC: 96 record(s), 96 with no CVE in cves_seen, 3 of them already triaged by an earlier fire
  - Hitachi: 8 records, max 9.8, Hitachi Replication Manager · CVE-2026-140450, CVE-2026-140451, CVE-2026-140452, CVE-2026-140453, CVE-2026-140454, CVE-2026-140455, CVE-2026-140456, CVE-2026-140457 · ref https://www.hitachi.com/products/it/software/security/info/vuls/hitachi-sec-2026-1151/index.html (a vendor batch: read the vendor's own bulletin, not each record)
  - doobidoo: 8 records, max 9.3, doobidoo mcp-memory-service; doobidoo mcp-memory-service-lite · CVE-2026-157275, CVE-2026-157276, CVE-2026-157277, CVE-2026-157278, CVE-2026-157279, CVE-2026-157280, CVE-2026-157281, CVE-2026-157283 · ref https://github.com/doobidoo/mcp-memory-service/security/advisories/GHSA-89fp-vjff-8j6v (a vendor batch: read the vendor's own bulletin, not each record)
  - Apache Software Foundation: 7 records, max 9.8, Apache Software Foundation Apache Mynewt; Apache Software Foundation Apache NimBLE · CVE-2026-107233, CVE-2026-107235, CVE-2026-107760, CVE-2026-125417, CVE-2026-125422, CVE-2026-125427, CVE-2026-125428 · ref https://github.com/apache/mynewt-nimble/commit/c01acb720986ebc71b7336e40d6b96768d742fad (a vendor batch: read the vendor's own bulletin, not each record)
  - EUVD-2026-164935 CVE-2026-158192 9.9 · ? · published 2026-12-22T20:24 · ref https://access.redhat.com/kb/7151687 · Source review identified potential unauthenticated cross-namespace access through Agent Sandbox's router. In the reviewe
  - EUVD-2026-164900 CVE-2026-158189 9.9 · ? · published 2026-12-22T19:47 · ref https://access.redhat.com/kb/7151620 · Source review identified potential privilege escalation during Multicluster Global Hub initialization. A tenant-created 
  - EUVD-2026-164704 CVE-2026-156546 9.9 · ? · published 2026-12-22T15:58 · ref https://access.redhat.com/security/cve/CVE-2026-133354 · A flaw was found in the OpenStack meta-operator. The operator reconciles its namespaced OpenStack custom resource from a
  - EUVD-2026-164819 CVE-2026-121278 9.9 · Adobe Experience Manager 6.5 LTS ≤SP3; Adobe Experience Manager 6.5 ≤6.5.26 · published 2026-12-22T17:45 · ref https://www.adobe.com/trust/security/products/experience-manager/apsb26-199.html · Adobe Experience Manager is affected by an Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal'
  - EUVD-2026-164792 CVE-2026-119015 9.9 · Adobe Experience Manager Forms Cloud Service ≤2026.7.0; Adobe Experience Manager Forms 6.5 (OSGi) ≤6.5.25.0; Adobe Experience Manager Forms 6.5 LTS (OSGi) ≤Service Pack 3 · published 2026-12-22T18:01 · ref https://www.adobe.com/trust/security/products/aem-forms/apsb26-240.html · Adobe Experience Manager Forms is affected by an Improper Control of Generation of Code ('Code Injection') vulnerability
  - EUVD-2026-164798 CVE-2026-119016 9.9 · Adobe Experience Manager Forms 6.5 (OSGi) ≤6.5.25.0; Adobe Experience Manager Forms Cloud Service ≤2026.7.0; Adobe Experience Manager Forms 6.5 LTS (OSGi) ≤Service Pack 3 · published 2026-12-22T18:01 · ref https://www.adobe.com/trust/security/products/aem-forms/apsb26-240.html · Adobe Experience Manager Forms is affected by a Deserialization of Untrusted Data vulnerability that could result in arb
  - EUVD-2026-164726 CVE-2026-156910 9.4 · Edimax IC-7113W 3.3; Edimax IC-7113W 3.7; Edimax IC-5160GC 3.5 · published 2026-12-22T15:15 · ref https://vuldb.com/vuln/462834 · A vulnerability has been found in Edimax IC-5150W, IC-5160GC, IC-7113W and IC-3140W up to 3.10. This affects an unknown 
  - EUVD-2026-164705 CVE-2026-156912 10.0 · Edimax BR-6428NS 1.16 · published 2026-12-22T16:00 · ref https://vuldb.com/vuln/462836 · A vulnerability was determined in Edimax BR-6428NS 1.16. Affected is the function formUploadConfig of the file /bin/webs
  - EUVD-2026-164728 CVE-2026-156911 10.0 · Edimax BR-6428NS 1.16 · published 2026-12-22T15:30 · ref https://vuldb.com/vuln/462835 · A vulnerability was found in Edimax BR-6428nS 1.16. This impacts the function formUpload of the file /bin/webs of the co
  - EUVD-2026-163867 CVE-2026-157253 9.3 · Hamlib <4.7.0 · published 2026-12-22T11:55 · ref https://github.com/Hamlib/Hamlib/pull/1984 · Hamlib before 4.7.0 contains a stack-based buffer overflow vulnerability in ampctl_parse() that allows remote unauthenti
  - EUVD-2026-163869 CVE-2026-157251 9.3 · Hamlib <4.7.0 · published 2026-12-22T11:56 · ref https://github.com/Hamlib/Hamlib/pull/1984 · Hamlib before 4.7.0 contains a stack-based buffer overflow in rigctl_parse() that allows remote unauthenticated attacker
  - EUVD-2026-163868 CVE-2026-157252 9.3 · Hamlib <4.7.0 · published 2026-12-22T11:56 · ref https://github.com/Hamlib/Hamlib/pull/1984 · Hamlib before 4.7.0 contains a stack-based buffer overflow vulnerability in rotctl_parse() that allows remote unauthenti
  - EUVD-2026-164904 CVE-2026-157089 10.0 · Four-Faith F-NR100 2.0 · published 2026-12-22T20:00 · ref https://vuldb.com/vuln/463017 · A vulnerability was identified in Four-Faith F-NR100 2.0. This issue affects some unknown processing. Such manipulation 
  - EUVD-2026-164899 CVE-2026-157088 9.3 · Four-Faith F2A16 V4 · published 2026-12-22T19:45 · ref https://vuldb.com/vuln/463016 · A vulnerability was determined in Four-Faith F2A16 V4. This vulnerability affects unknown code of the component Serial A
  - EUVD-2026-164171 CVE-2026-156898 9.0 · GL.iNet GL-MT300N-V2 n/a; GL.iNet RM1 n/a; GL.iNet GL-BE6500 n/a · published 2026-12-22T13:30 · ref https://vuldb.com/vuln/462828 · A vulnerability was identified in GL.iNet GL-MT3000, GL-MT6000, GL-MG1300, GL-E5800, GL-BE3600, GL-BE9300, GL-BE14000, G
  - EUVD-2026-164618 CVE-2026-156901 10.0 · GL.iNet GL-BE3600 n/a; GL.iNet RM10 n/a; GL.iNet GL-MG1300 n/a · published 2026-12-22T14:15 · ref https://vuldb.com/vuln/462830 · A weakness has been identified in GL.iNet GL-MT3000, GL-MT6000, GL-MG1300, GL-E5800, GL-BE3600, GL-BE9300, GL-BE14000, G
  - EUVD-2026-164572 CVE-2026-67467 9.8 · NVIDIA Dynamo 0 to 1.5.9 · published 2026-12-22T14:07 · ref https://github.com/NVIDIA/product-security/tree/main/2026/5916 · NVIDIA Dynamo for Linux contains a vulnerability where an unauthenticated network attacker could cause deserialization o
  - EUVD-2026-164613 CVE-2026-47607 9.0 · NVIDIA UFM Enterprise - LTS 2025 0 to 6.23.29; NVIDIA UFM Enterprise - GA 0 to 2.5.0; NVIDIA UFM Enterprise - GA 0 to 1.16.0 · published 2026-12-22T14:09 · ref https://github.com/NVIDIA/product-security/tree/main/2026/5864 · NVIDIA UFM Enterprise for InfiniBand platforms contains a vulnerability in the SHARP_AM component, where a user on the c
  - EUVD-2026-165072 CVE-2026-158251 9.4 · Proxmox Server Solutions GmbH libpve-network-api-perl <1.6.16 · published 2026-12-22T22:16 · ref https://forum.proxmox.com/threads/proxmox-virtual-environment-security-advisories.149331/post-878811 · Proxmox VE libpve-network-api-perl before 1.6.16 contains an OS command injection vulnerability that allows SDN administ
  - EUVD-2026-164548 CVE-2026-157312 9.4 · Proxmox Server Solutions GmbH spiceterm <3.4.3 · published 2026-12-22T14:07 · ref https://git.proxmox.com/?p=spiceterm.git;a=commit;h=1a4035ceb72160e2fe305219873e62e66bad511f · Proxmox VE spiceterm before 3.4.3 contains an integer overflow in init_spiceterm() that allows users with VM.Console per
  - EUVD-2026-163858 CVE-2026-11599 9.9 · Red Hat OpenShift AI 2.25 patch: 1797362968 · published 2026-12-22T11:44 · ref https://access.redhat.com/errata/RHSA-2026:121471 · A flaw was found in the Red Hat OpenShift AI (RHOAI) odh-model-controller. This controller processes a URL annotation fr
  - EUVD-2026-163815 CVE-2026-134857 9.9 · Red Hat OpenShift AI 3.5 patch: 1797362969; Red Hat OpenShift AI 2.25 patch: 1797413207; Red Hat OpenShift AI 3.5 patch: 1797362955 · published 2026-12-22T11:01 · ref https://access.redhat.com/errata/RHSA-2026:121471 · A flaw was found in trustyai-service-operator. Overly permissive role-based access control (RBAC) permissions and missin
  - EUVD-2026-163659 CVE-2026-156605 10.0 · Totolink A3700R 9.1.2u.6322_20220609 · published 2026-12-22T03:45 · ref https://vuldb.com/vuln/462563 · A flaw has been found in TOTOLINK A3700R 9.1.2u.6322_20220609. Affected by this issue is some unknown functionality of t
  - EUVD-2026-163656 CVE-2026-156603 10.0 · Totolink X6000R 9.4.0cu.1360_B20241207 · published 2026-12-22T03:15 · ref https://vuldb.com/vuln/462561 · A security vulnerability has been detected in TOTOLINK X6000R 9.4.0cu.1360_B20241207. Affected is an unknown function of
  - EUVD-2026-163623 CVE-2026-157039 9.3 · Zone Wallet App ≤5.19.0 · published 2026-12-22T02:27 · ref https://www.twcert.org.tw/tw/cp-132-11609-8cdb1-1.html · The Zone Wallet App developed by ZONE Wallet has a Use of Weak Credentials vulnerability. Unauthenticated remote attacke
  - EUVD-2026-163621 CVE-2026-157037 9.3 · Zone Wallet App ≤5.19.0 · published 2026-12-22T02:26 · ref https://www.twcert.org.tw/tw/cp-132-11609-8cdb1-1.html · The Zone Wallet App developed by ZONE Wallet has a Missing Authorization vulnerability. Unauthenticated remote attackers
  - EUVD-2026-82901 CVE-2026-93606 10.0 · patriksimek vm2 <3.12.1 · published 2026-12-22T18:36 · ref https://github.com/patriksimek/vm2/security/advisories/GHSA-6454-5x88-m6jw · vm2 host Promise species handling allows sandbox escape
  - EUVD-2026-82898 CVE-2026-93603 10.0 · patriksimek vm2 <3.12.1 · published 2026-12-22T18:36 · ref https://github.com/patriksimek/vm2/security/advisories/GHSA-j89j-5m6r-cr2q · vm2: Sandbox escape to host RCE via nullish this-receiver on non-strict host function
  - EUVD-2026-165007 CVE-2026-158270 9.1 · rConfig Core 8.0.0 <8.3.9 · published 2026-12-22T22:15 · ref https://www.rconfig.com/security-advisories · rConfig Core 8.0.0 before 8.3.9 contains an improper certificate validation vulnerability in SocialiteController::redire
  - EUVD-2026-165006 CVE-2026-158271 9.3 · rConfig Pro 8.0.0 <8.5.1; rConfig Core 8.0.0 <8.3.10 · published 2026-12-22T22:15 · ref https://github.com/rconfig/rconfig/security/advisories/GHSA-57fp-gf7r-fv4m · rConfig Core 8.0.0 before 8.3.10 and rConfig Pro 8.0.0 before 8.5.1 contain a cross-site scripting vulnerability via cli
  - EUVD-2026-164905 CVE-2026-158040 9.3 · deepjavalibrary djl 0.7.0 <0.39.0 · published 2026-12-22T20:02 · ref https://github.com/deepjavalibrary/djl/releases/tag/v0.39.0 · Inclusion of functionality from an untrusted control sphere in the model loading component in Amazon Deep Java Library b
  - EUVD-2026-164562 CVE-2026-157298 9.1 · Axigen Mail Server 10.4.0 <10.6.43; Axigen Mail Server 10.7.0 <10.7.6 · published 2026-12-22T14:07 · ref https://www.axigen.com/kb/show/422 · Axigen Mail Server before 10.6.43 and 10.7.6 contains a weak pseudo-random number generator vulnerability that exposes g
  - EUVD-2026-163819 CVE-2026-149109 9.1 · BookStackApp BookStack 0.28.0 <26.12.1 · published 2026-12-22T11:11 · ref https://www.bookstackapp.com/blog/bookstack-release-v26-12-1/ · BookStack 0.28.0 before 26.12.1 contains an improper certificate validation vulnerability that allows man-in-the-middle 
  - EUVD-2026-163664 CVE-2026-147724 9.8 · Bricksforge ≤4.1.0 · published 2026-12-22T04:39 · ref https://www.wordfence.com/threat-intel/vulnerabilities/id/5bd39b84-0798-4b15-93fa-701bcaa99dac?source=cve · The Bricksforge plugin for WordPress is vulnerable to Unauthenticated Arbitrary File Upload leading to Remote Code Execu
  - EUVD-2026-164896 CVE-2026-77229 9.2 · Camunda 8 8.9.0 <8.9.18; Camunda 8 8.10.0-alpha4 ≤8.10.0-alpha5 · published 2026-12-22T19:39 · ref https://github.com/camunda/camunda/commit/ddff64a6a5c52ebffe2333ab359363fac6034f57 · Camunda 8.9.0 before 8.9.18 and 8.10.0-alpha4 through 8.10.0-alpha5 contain an insecure deserialization vulnerability in
  - EUVD-2026-165039 CVE-2026-113805 9.3 · Cloud Inventory Nextworld ScanWorkX ≤7.13.0.1 · published 2026-12-22T21:30 · ref https://www.rapid7.com/blog/post/ve-cve-2026-113805-cve-2026-113806-cve-2026-113807-cloud-inventory-scanworkx/ · Deserialization of untrusted data in the LabelArchive handler (AXInterface.LabelArchive.StringToObject) in Nextworld Sca
  - EUVD-2026-163798 CVE-2026-156833 10.0 · D-Link DIR-882 4.0.1 · published 2026-12-22T09:30 · ref https://vuldb.com/vuln/462785 · A weakness has been identified in D-Link DIR-882 4.0.1. This vulnerability affects the function stun_udp_conn_req_handle
  - EUVD-2026-165033 CVE-2026-146670 9.3 · Evidian Web Access Manager 9.0.7.5 ≤9.0.9.10; Evidian Web Access Manager (SaaS) ≤2026-12-14 · published 2026-12-22T21:20 · ref https://customercare.evidian.com/page/q009697 · Missing authentication in the WebAuthn/FIDO2 REST API of Evidian Web Access Manager (WAM) in both on-premise and SaaS de
  - EUVD-2026-164945 CVE-2026-142621 9.2 · Grafana Enterprise 12.4.2; Grafana OSS 13.0.0; Grafana OSS 12.3.6 · published 2026-12-22T20:33 · ref https://grafana.com/security/security-advisories/cve-2026-142621 · A race condition in Grafana's SQL expressions feature could corrupt memory in the Grafana server. A user with the Viewer
  - EUVD-2026-164616 CVE-2026-157866 9.3 · LibVNCServer ≤0.9.15 · published 2026-12-22T14:14 · ref https://github.com/LibVNC/libvncserver/security/advisories/GHSA-h6cx-vwvv-2xf4 · LibVNCServer through 0.9.15 contains a heap-based buffer overflow in the Tight encoder that allows connected VNC clients
  - EUVD-2026-164823 CVE-2026-155101 9.3 · MongoDB, Inc. Ops Manager 9.0.0 ≤9.0.3; MongoDB, Inc. Ops Manager 8.0.0 ≤8.0.29 · published 2026-12-22T17:50 · ref https://jira.mongodb.org/browse/CLOUDP-483114 · A Unicode case-handling mismatch in the password reset feature of MongoDB Ops Manager lets an unauthenticated party, on 
  - EUVD-2026-154243 CVE-2026-97386 9.2 · Micro-Novelty IntegratedPipeline-Framework-for-Continual-learning-Machine-Learning-Models 0.1.0, < 0.8.2 · published 2026-12-22T19:44 · ref https://github.com/Micro-Novelty/IntegratedPipeline-Framework-for-Continual-learning-Machine-Learning-Models/security/advisories/GHSA-cj6c-8r52-wgg4 · AbstractIntegratedModule: Pickle loads Security Vulnerability in the P2P Layer
  - EUVD-2026-154289 CVE-2026-62261 9.9 · OpenIdentityPlatform OpenAM < 16.1.2 · published 2026-12-22T19:35 · ref https://github.com/OpenIdentityPlatform/OpenAM/security/advisories/GHSA-5hgj-6j53-p729 · OpenAM: Groovy script sandbox escape leads to authenticated RCE
  - EUVD-2026-163628 CVE-2026-157032 9.3 · OpenSignLabs OpenSign <3.3.1 · published 2026-12-22T02:56 · ref https://github.com/OpenSignLabs/OpenSign/issues/2271 · OpenSign before 3.3.1 contains an improper restriction of excessive authentication attempts vulnerability in the AuthLog
  - EUVD-2026-165055 CVE-2026-158298 9.3 · OpenVoiceOS ovos-tts-plugin-cotovia <0.5.1a1 · published 2026-12-22T22:15 · ref https://github.com/OpenVoiceOS/ovos-tts-plugin-cotovia/issues/39 · ovos-tts-plugin-cotovia before 0.5.1a1 contains an OS command injection vulnerability in CotoviaTTSPlugin.get_tts() that
  - EUVD-2026-164903 CVE-2026-149110 9.3 · Perforce Helix Authentication Service 2021.2 ≤2026.1 · published 2026-12-22T19:59 · ref https://portal.perforce.com/s/cve/a91Qi000003N8mLIAS/has-saml-assertion-forgery-through-default-certificate · Perforce Helix Authentication Service (HAS) 2021.2 through 2026.1 uses a sample private key that ships with the product 
  - EUVD-2026-164626 CVE-2026-156903 9.3 · Qihoo 360 S5 Robot Vacuum 1.8.2.2363; Qihoo 360 S5 Robot Vacuum 1.8.5.2570; Qihoo 360 S5 Robot Vacuum 1.8.9.2976 · published 2026-12-22T14:45 · ref https://vuldb.com/vuln/462832 · A vulnerability was detected in Qihoo 360 S5 Robot Vacuum up to 1.8.9.2976. The affected element is an unknown function 
  - EUVD-2019-20221 CVE-2019-25788 9.3 · WardCunningham wiki-plugin-datalog 0.1.0 <0.1.6 · published 2026-12-22T10:48 · ref https://github.com/advisories/GHSA-pm52-wwrw-c282 · wiki-plugin-datalog 0.1.0 before 0.1.6 contains an unauthenticated OS command injection vulnerability in the GET /plugin
  - EUVD-2026-164952 CVE-2026-102738 10.0 · ZoeyVid NPMplus 2025-12-29-b1, < 2026-07-23-r1 · published 2026-12-22T20:58 · ref https://github.com/ZoeyVid/NPMplus/security/advisories/GHSA-wj85-328x-ww6r · NPMplus is a fork of Nginx Proxy Manager with expanded features. In versions 2025-12-29-b1 up to but not including 2026-
  - EUVD-2026-164999 CVE-2026-158278 9.3 · avitorio outstatic 1.5.0-canary.0 <2.2.6 · published 2026-12-22T22:15 · ref https://github.com/avitorio/outstatic/security/advisories/GHSA-m5mx-r6vf-843p · Outstatic 1.5.0-canary.0 before 2.2.6 contains a cross-site scripting vulnerability in the /api/outstatic/media/* route 
  - EUVD-2026-164748 CVE-2026-157907 9.2 · bpatrik pigallery2 3.5.2 <4.0.0 · published 2026-12-22T15:33 · ref https://github.com/bpatrik/pigallery2/security/advisories/GHSA-9h9r-9997-89pw · PiGallery2 3.5.2 before 4.0.0 contains an improper authentication vulnerability in OIDCAuthService that maps OIDC logins
  - EUVD-2026-164601 CVE-2026-157272 9.3 · cms-sw cmssw ≤CMSSW_20_0_0_patch2 · published 2026-12-22T14:07 · ref https://github.com/cms-sw/cmssw/issues/52093 · CMSSW through CMSSW_20_0_0_patch2 contains an OS command injection vulnerability in the ECAL CondDB web application's pl
  - EUVD-2026-164691 CVE-2026-157894 9.1 · cypht-org cypht <2.15.0 · published 2026-12-22T15:33 · ref https://github.com/cypht-org/cypht/pull/2163 · Cypht before 2.15.0 contains an improper certificate validation vulnerability because Hm_SMTP, Hm_IMAP and Hm_Discover_S
  - EUVD-2017-19031 CVE-2017-20293 9.3 · espadrine localeval <15.3.0 · published 2026-12-22T10:48 · ref https://github.com/espadrine/localeval/issues/9 · localeval before 15.3.0 contains a sandbox escape vulnerability in localeval() and the child.js message handler that all
  - EUVD-2026-164767 CVE-2026-157999 9.4 · fabric-testbed AMHandlers 1.5.0, < 2.1.0 · published 2026-12-22T16:48 · ref https://github.com/fabric-testbed/AMHandlers/security/advisories/GHSA-29qx-3cjq-jm47 · AMHandlers provides resource handlers for the FABRIC testbed. From version 1.5.0 through 2.0.2, its CPU pinning and NUMA
  - EUVD-2019-20220 CVE-2019-25789 9.3 · friedrith node-wifi <2.0.12 · published 2026-12-22T10:48 · ref https://github.com/advisories/GHSA-4x6x-782q-jfc4 · node-wifi before 2.0.12 contains an OS command injection vulnerability that allows attackers to execute operating system
  - EUVD-2026-164694 CVE-2026-154499 9.2 · icagenda.com iCagenda extension for Joomla 3.2.0-4.0.18 · published 2026-12-22T15:36 · ref https://www.icagenda.com/ · Joomla Extension - icagenda.com - Authentication bypass via password hash used as login token in the Autologin plugin in
  - EUVD-2026-163629 CVE-2026-157031 9.3 · joeferner redis-commander 0.7.0 <1.0.2 · published 2026-12-22T02:56 · ref https://github.com/joeferner/redis-commander/security/advisories/GHSA-ffqj-cp2f-gx9w · Redis-commander 0.7.0 before 1.0.2 contains a missing authentication vulnerability in createApp() that disables authenti
  - EUVD-2026-165080 CVE-2026-158243 9.3 · kalcaddle kodbox <1.71.04 · published 2026-12-22T22:16 · ref https://github.com/kalcaddle/kodbox/issues/445 · Kodbox before 1.71.04 contains an authentication bypass vulnerability in KodSSO::checkToken() that allows unauthenticate
  - EUVD-2020-31291 CVE-2020-37293 9.3 · keymetrics vizion <2.1.0 · published 2026-12-22T10:48 · ref https://github.com/keymetrics/vizion/issues/26 · Keymetrics vizion before 2.1.0 contains an OS command injection vulnerability in git.revert() that concatenates the reve
  - EUVD-2026-164741 CVE-2026-157914 9.3 · Lucee <5.4.4.22; Lucee 6.0.0.0 <6.0.1.1 · published 2026-12-22T15:33 · ref https://github.com/lucee/Lucee/commit/57dac7c08f9db024f5dd4be28be388b9db517a90 · Lucee before 5.4.4.22 and 6.0 before 6.0.1.1 contains a missing authentication vulnerability in the Admin.cfc invoke() m
  - EUVD-2019-20222 CVE-2019-25787 9.3 · luoshaohua require-node 2.0.0 <2.0.4; luoshaohua require-node 1.1.5 <1.3.4 · published 2026-12-22T10:48 · ref https://github.com/advisories/GHSA-8j6j-4h2c-c65p · require-node 1.1.5 before 1.3.4 and 2.0.0 before 2.0.4 contains a path traversal vulnerability in getModuleInstance() in
  - EUVD-2026-164827 CVE-2026-102659 10.0 · pheditor < 2.0.8 · published 2026-12-22T17:59 · ref https://github.com/pheditor/pheditor/security/advisories/GHSA-f25v-x6vr-962g · Pheditor is a single-file editor and file manager written in PHP. In versions 2.0.1 and earlier, Pheditor's forced passw
  - EUVD-2026-145811 CVE-2026-145650 10.0 · pnpm 12.0.0 <12.10.0 · published 2026-12-22T18:44 · ref https://github.com/pnpm/pnpm/security/advisories/GHSA-jg5c-8mvg-5wph · pnpm v12 global-virtual-store escape: dependency manifest version path traversal writes files outside the store
  - EUVD-2020-31292 CVE-2020-37292 9.3 · sh0ji git-tags-remote <1.0.4 · published 2026-12-22T10:48 · ref https://github.com/advisories/GHSA-gm9x-q798-hmr4 · git-tags-remote before 1.0.4 contains an OS command injection vulnerability in the lsRemoteTags() helper that allows att
  - EUVD-2026-164730 CVE-2026-157933 9.3 · teamhanko hanko <3.1.0 · published 2026-12-22T15:33 · ref https://github.com/teamhanko/hanko/commit/0dfee492696c49e80e37b708c82cf705208dd9a5 · Hanko before 3.1.0 contains an improper authentication vulnerability in LinkAccount() that skips the email verification 
  - EUVD-2026-165167 CVE-2026-158336 9.1 · twentyhq twenty <2.74.0 · published 2026-12-22T23:59 · ref https://github.com/twentyhq/twenty/commit/6963cc1629e6e66703b8940eda18935d990c6f48 · Twenty before 2.74.0 contains an improper authentication vulnerability in workspace invitation handling that allows unau
  - EUVD-2026-165096 CVE-2026-157164 9.4 · CyberPanel 1.9.0; CyberPanel 1.9.1 · published 2026-12-22T22:45 · ref https://vuldb.com/vuln/463069 · A vulnerability was found in usmannasir cyberpanel up to 1.9.1. Affected by this issue is the function leaveSwarm of the
  - EUVD-2021-34915 CVE-2021-48010 9.3 · yibn2008 find-process 1.0.1 <1.4.5 · published 2026-12-22T10:48 · ref https://github.com/yibn2008/find-process/issues/42 · find-process 1.0.1 before 1.4.5 contains an OS command injection vulnerability in lib/find_process.js that allows attack
  - EUVD-2026-163818 CVE-2026-151466 9.3 · yii2-grid 3.1.8; yii2-grid 3.3.5; yii2-grid 3.5.3 · published 2026-12-22T11:11 · ref https://cert.pl/posts/2026/12/CVE-2026-150101 · yii2-grid is vulnerable to an unrestricted file upload in its export download endpoint. The endpoint has no access contr
  - triaged and dropped by 2026-12-22T0355Z-intel (3, not covered since): CVE-2026-156590 (D-Link DIR-868L), CVE-2026-156591 (D-Link DCS-1130L), CVE-2026-156589 (TRENDnet TV-IP751WIC). Re-open one only on a new fact (exploitation, a vendor advisory, a PoC).
exploited listing, updated in the window: 2 record(s)
  - EUVD-2026-160281 CVE-2026-138442 9.3 · Servicenow · published 2026-12-17T19:46 · exploited since 2026-12-22 · ref https://support.servicenow.com/kb?id=kb_article_view&sysparm_article=KB3241765 · ServiceNow has remediated a sandbox escape security issue that was identified in the ServiceNow AI Platform. This issue  · in cves_seen since 2026-12-20
  - EUVD-2026-163445 CVE-2026-145459 7.0 · Apple · published 2026-12-21T20:46 · exploited since 2026-12-22 · ref https://support.apple.com/en-us/150281 · The issue was addressed by restricting folders where SQLite databases are processed during backup. This issue is fixed i · in cves_seen since 2026-12-22

# Revised advisories behind covered entries — 11 changed of 298 watched (0 seeded, 0 unreadable, 286 unchanged)

Each page below is cited by the named entry and changed since the fire named read it. The fresh read is in this run's cache: `fetch_source.py --run <run-id> --grep '<term>' cached <URL>` prints its matching passages without a download (for a page shown `read as` a twin, pass the twin URL). Triage each on its added lines first: return an `update-of:<entry-id>` item only when the change moves what a defender does (exploitation status or attribution, a fixed version or its date added or replaced, a product or version moved into or out of the affected list, severity, a workaround withdrawn), after checking the entry does not already carry it, and name the revision as the page prints it. A line marked `!` is the publisher's own revision note, a dated note saying what the revision added or a row moving products or fixes: a clause resting on what it added names that revision and its date, and it is never churn until you have checked every product and version it names against the entry's wording. A page whose added lines name a product, a fixed build or an upgrade target is dropped only with its own reason (v4.148: the 2026-12-18 and 12-19 fires dropped Cisco ASA v1.1, Siemens SSA-810379 V1.2 and a Barracuda revision in a lumped list, and each had added a product, a configuration or a changed fix the entries lacked): name the line you checked and where the entry already says it. Navigation, styling and re-dated boilerplate are dropped. Removed lines are counted, never stored (a snapshot keeps line hashes only, so no file holds the old text): compare the added lines with the entry's own wording, and `--grep` the cached page for the rest (`fetch_source.py --run <run-id> --grep '<regex>' cached <URL>`). Record the outcome in one source_ledger row `{ id: revision-watch, attempted: true, in_horizon_items: <changed>, returned: <items>, note: "<host>: <one-word reason>; …" }`.

## https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-160281
entries 2026-12-20/servicenow-ai-platform-cve-2026-138442-unauthenticated · +1/−1 lines since 2026-12-20T1406Z-audit (2026-12-20)
  + EPSS: <n>. Exploited since Dec 22, 2026, 12:00:00 AM.

## https://hol.org/blog/cve-2026-126124-ivanti-itsm-rce
entries 2026-12-13/cve-2026-126124-ivanti-it-service-management-unauthenticated · +1/−1 lines since 2026-12-22T0355Z-intel (2026-12-22)
  + date_modified: "2026-12-23" # JSON-LD dateModified

## https://mysites.guru/blog/regular-labs-library-joomla-3-file-include-cve-2026-149344/
entries 2026-12-18/cve-2026-149344-regular-labs-library-for-joomla-3 · +6/−4 lines since 2026-12-18T0355Z-intel (2026-12-18)
  + Check for a newer version before you update
  + That is the pattern with an end-of-life CMS. Each stopgap answers the attack someone has already seen, and the code underneath stays as it was in 2023. It is the same position as [another vendor’s abandoned Joomla 3 exte
  + Remove the shells, check for administrator accounts you did not create, and change the passwords. If you would rather someone else did that, [fix.mysites.guru](https://fix.mysites.guru/now) cleans a hacked site for a sin
  + Any version numbers in this post were correct when we published it on 17 December 2026. A newer release may be out now, so always install the latest version from the developer. [See every Joomla extension vulnerability w
  + With SEF URLs switched on it also answers at `/component/ajax/?plugin=regularlabs`, which matters for the stopgaps further down. Joomla core is not at fault here: `com_ajax` only passes the request to the plugin, and the
  + ## Stopgaps while you plan the move off Joomla 3

## https://previdian.com/CVE-2026-145705
entries 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · +14/−14 lines since 2026-12-22T0355Z-intel (2026-12-22)
  + Updated 23 Dec 2026
  + date_modified: "2026-12-22" # JSON-LD dateModified
  + CVE-2026-145705 exploitation attempts over the last 15 days
  + Yes. Previdian sensors have observed 80 exploitation attempts, 13 unique attacker IPs, and 10 countries targeting CVE-2026-145705. First observed Dec 10, 2026; last observed Dec 22, 2026. Listed in CISA KEV. Also reporte
  + 80
  + 13
  + 10
  + CH · CN · DE · FI · IN · KN · KR · NL · SG · US
  + … 6 more added lines (read the cached page)

## https://redis.io/blog/security-incident-redis-development-systems-122026/
entries 2026-12-17/redis-development-systems-compromised-secret-dumping-github · +7/−2 lines since 2026-12-18T0355Z-intel (2026-12-18)
  + *Last updated: December 22, 2026, 20:33 UTC*
  + date_modified: "2026-12-22" # JSON-LD dateModified
  + **December 22, 2026, 20:33 UTC: No additional affected customers identified**
  + No additional affected customers have been identified at this time. Our guidance for using and updating Redis Open Source, Redis Software, and Redis Cloud hasn't changed, including the package-signing instructions below.
  + We continue to see attempts to use credentials exposed in the incident, and we're monitoring that activity closely. Since our last update, we identified and restricted access obtained using some of those credentials. We'
  + Our investigation continues. If we confirm any additional customer impact, we'll contact affected customers directly and update this advisory.
  + On December 21, we detected and blocked automated password-guessing attempts against Redis Cloud sign-in, strengthened our sign-in protections, and are continuing to monitor. Our investigation so far **has found no evide

## https://security-tracker.debian.org/tracker/CVE-2026-125632
entries 2026-12-20/cve-2026-125632-samba-anonymous-svcctl-memory-disclosure · +7/−15 lines since 2026-12-20T0355Z-intel (2026-12-20)
  + | **Description** | A \*\*heap-based buffer over-read\*\* vulnerability has been found in the \_svcctl\_QueryServiceStatusEx function in srv\_svcctl\_nt.c of the svcctl service in the \*\*Samba\*\* package. The server st
  + | samba (PTS) | bookworm, bookworm (security) | 2:4.17.12+dfsg-0+deb12u4 | vulnerable |
  + | trixie | 2:4.22.11+dfsg-0+deb13u1 | vulnerable |
  + | trixie (security) | 2:4.22.11+dfsg-0+deb13u3 | fixed |
  + | forky, sid | 2:4.25.4+dfsg-1 | fixed |
  + | samba | source | trixie | 2:4.22.11+dfsg-0+deb13u3 | DSA-6719-1 |
  + | samba | source | (unstable) | 2:4.25.4+dfsg-1 |

## https://ubuntu.com/security/CVE-2026-99362
entries 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root · +5/−2 lines since 2026-12-21T0355Z-intel (2026-12-21)
  + | | 20.04 LTS focal | Vulnerable work in progress in 5.4.0-1177.187 |
  + | | 26.04 LTS resolute | Vulnerable work in progress in 7.0.0-1029.30 |
  + | | 24.04 LTS noble | Vulnerable work in progress in 7.0.0-1029.30\~24.04.1 |
  + | | 26.04 LTS resolute | Vulnerable work in progress in 7.0.0-2028.29 |
  + | 24.04 LTS noble | Vulnerable work in progress in 7.0.0-1029.30~24.04.1 |

## https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/dsa-2026-12-01/
entries 2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack · +2/−1 lines since 2026-12-19T0355Z-intel (2026-12-19)
  + - This vulnerability bas been fixed in Danfoss AK-SM 8xxA Series software version 5.5.2.
  + - 22 December,2026: Update

## https://www.esentire.com/security-advisories/clickdimensions-application-secrets-abused-to-access-microsoft-cloud-environments
entries 2026-12-22/clickdimensions-click-takes-its-dynamics-365-add-on-offline · +7/−27 lines since 2026-12-22T0355Z-intel (2026-12-22)
  + eSentire is a leader in AI SecOps, protecting thousands of organizations across 35+ industries around the world. Founded in 2001, the company pairs agentic AI operatives with engineered human-judgment controls, deliverin
  + How We Do It
  + - Jan**12**January TRU Intelligence Briefing
  + - Feb**09**February TRU Intelligence Briefing
  + - Mar**09**March TRU Intelligence Briefing
  + - Apr**13**April TRU Intelligence Briefing
  + - May**11**May TRU Intelligence Briefing

## https://www.quantum.com/en/service-support/security-bulletins/
entries 2026-12-21/quantum-catdv-server-cve-2026-156441-zero-day-exploited · +12/−12 lines since 2026-12-22T0355Z-intel (2026-12-22)
  + ##### (“Copy Fail”) Mitigation and Remediation Guidance for StorNext Appliances and Clients
  + ##### A medium severity vulnerability has been identified with the Unified User Interface (UUI) shipped with StorNext versions 7.0 and 7.1.
  + ##### Several critical and high severity vulnerabilities have been identified in version 1.2 of Log4J.
  + ##### Quantum has determined that a SQL injection attack may be possible prior to authentication.
  + ##### CatDV Using DMZ: Update Apache Now: Mandatory Security Update
  + ##### Apache Releases Log4j Version 2.15.0 to Address Critical RCE Vulnerability Under Exploitation
  + ##### CatDV Server: Update Now: Mandatory Security Update
  + ##### December 2026 Zero-day CatDV Vulnerability Allowing Unauthorized Administrator Account Creation
  + … 4 more added lines (read the cached page)

## https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5387 (read as https://wid.cert-bund.de/.well-known/csaf/white/2026/wid-sec-w-2026-5387.json)
entries 2026-12-20/cve-2026-125632-samba-anonymous-svcctl-memory-disclosure · +6/−3 lines since 2026-12-20T0355Z-intel (2026-12-20) · no signal words
  + "current_release_date": "2026-12-21T23:00:00.000+00:00",
  + "date": "2026-12-22T11:17:10.684+00:00",
  + "date": "2026-12-21T23:00:00.000+00:00",
  + "number": "2",
  + "summary": "Referenz(en) aufgenommen: EUVD-2026-163690"
  + "version": "2"

Re-rendered (almost no line matches the last read: a new layout or reader, re-seeded, not compared; open one by hand only when its entry's fix or exploitation status rests on it): https://www.sonicwall.com/support/product-notification/gms-eol-announcement/250502113335697 (2026-11-05/sonicwall-gms-eol-unauthenticated-file-read-no-fix)

# Your mission (S1)

Which vulnerabilities entered *confirmed* in-the-wild exploitation in-window? Which new flaws carry the imminent-exploitation profile (pre-auth RCE on an exposed edge class plus a public PoC plus verified scanning, or mechanics that force the timeline)? A flaw the regular patch cycle handles is a one-line drop, except one that gives an unauthenticated network attacker control of an edge, mail, identity or management product, which your definition returns as an item. For every scheduled multi-product release in the window (Patch Tuesday, Oracle, SAP, Adobe, Fortinet, Ivanti, Cisco bundles, a CERT's multi-product bundle), which CVEs are exploited, publicly disclosed, or pre-auth network-reachable at CVSS ≥ 9.0? Each returns as an item or with a one-line drop reason, read from the vendor's own structured table (risk matrix, CSAF, update guide: for Microsoft one `msrc triage <YYYY-Mon>` prints every row at this bar, and for Oracle one `oracle triage <YYYY-Mon>`). Did a vendor or CERT revise an advisory a recent entry cites, or one behind an entry that still marks a CVE no-patch (replaced hotfix, new exploitation status, incomplete fix)? The revision watch at the end of your slice, when it ran, answers it mechanically: every cited advisory that changed since an earlier fire read it, with the lines the publisher added. Each one that moves what a defender does is an `update-of` item. Products of the attack surface (the definition's § Attack surface duties). When `work/<run-id>/slice.S8.md` exists, a CVE in it is S8's: name it only when your source says more than its row. EUVD and the GitHub Advisory Database are read by the vulnerability stream and stand in no slice. Shape: exploitation ground truth first (KEV, the vendor's own word), then advisories and exploit research. Every candidate CVE pivots to the vendor advisory for component, prerequisites, affected and fixed versions, exploitation status with the named cluster, and passages.

# Slice S1 — 40 records (window 26 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row). An item marked `[covered? <term> → <entry>]` names a story that in-window entry carries (its parenthesis: whether the entry cites this publisher, and whether the item is dated after the entry's last update): open it only when its title promises a development the entry lacks, which an uncited publisher or a later date makes likely (`coverage_lookup.py check` prints the entry), and when the term is a false match, triage it as new. A mark reading `<CVE> (older entry)` names an entry outside the coverage window that carries the CVE: news on it is most likely a development, an update record on that entry when it clears PD-11.

## advisories-ncsc-nl — NCSC-NL — Security Advisories [essential/active, essential, lookback 26 h, rss, rel A]
url https://advisories.ncsc.nl/rss/advisories
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-24

## anssi-fr — ANSSI / CERT-FR [essential/active, essential, lookback 26 h, api, rel A]
url https://www.cert.ssi.gouv.fr/ · feed https://www.cert.ssi.gouv.fr/feed/
probe: new, 3 unseen in-window item(s)
  - 2026-12-28 Vulnérabilité dans Forgejo (28 décembre 2026) <https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1754/> [covered? forgejo → 2026-12-24/cve-2026-159194-forgejo-actions-pull-request-target-runs (publisher not cited, dated after its last update)]
  - 2026-12-28 Vulnérabilité dans HestiaCP (28 décembre 2026) <https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1755/>
  - 2026-12-28 Multiples vulnérabilités dans easypanel (28 décembre 2026) <https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1756/>
notes …record every fire instead of waiting for rotation (40 dated items, newest 2026-12-01). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## bsi-de — BSI Germany — CERT-Bund WID [essential/active, essential, lookback 26 h, rss, rel A]
url https://wid.cert-bund.de/content/public/securityAdvisory/rss · recipe `bsi-rss --hours 48 --feed`, probed as `bsi-rss --hours 48 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 27 unseen in-window item(s)
  - 2026-12-28 [NEU] [niedrig] QT: Schwachstelle ermöglicht Offenlegung von Informationen (WID-SEC-2026-5566) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5566>
  - 2026-12-28 [NEU] [niedrig] Sonatype Nexus Repository Manager: Schwachstelle ermöglicht Umgehen von Sicherheitsvorkehrungen (WID-SEC-2026-5565) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5565>
  - 2026-12-28 [NEU] [mittel] wpa_supplicant und hostapd: Schwachstelle ermöglicht Offenlegung von Informationen (WID-SEC-2026-5564) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5564>
  - 2026-12-28 [NEU] [hoch] vim: Mehrere Schwachstellen ermöglichen Codeausführung (WID-SEC-2026-5550) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5550>
  - 2026-12-28 [NEU] [hoch] PostgreSQL ODBC Driver: Mehrere Schwachstellen (WID-SEC-2026-5563) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5563>
  - 2026-12-28 [NEU] [mittel] Debian und Ubuntu Linux Anacron-Paket: Schwachstelle ermöglicht Ausführen von beliebigem Programmcode mit Administratorrechten (WID-SEC-2026-5543) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5543> [covered? debian → 2026-12-25/cve-2026-159651-backdoor-in-debian-anacron-since-december (publisher not cited, dated after its last update); ubuntu → 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root (publisher not cited, dated after its last update)]
  - 2026-12-28 [NEU] [niedrig] Gitea: Schwachstelle ermöglicht Umgehen von Sicherheitsvorkehrungen (WID-SEC-2026-5562) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5562>
  - 2026-12-28 [NEU] [mittel] QT: Schwachstelle ermöglicht Denial of Service (WID-SEC-2026-5545) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5545>
  - 2026-12-28 [NEU] [mittel] OpenBSD: Mehrere Schwachstellen ermöglichen nicht spezifizierten Angriff (WID-SEC-2026-5561) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5561>
  - 2026-12-28 [NEU] [mittel] vllm: Mehrere Schwachstellen (WID-SEC-2026-5560) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5560>
  - 2026-12-28 [NEU] [mittel] Dropbear SSH: Mehrere Schwachstellen (WID-SEC-2026-5559) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5559>
  - 2026-12-28 [NEU] [UNGEPATCHT] [kritisch] Cacti: Schwachstelle ermöglicht Privilegieneskalation und Umgehen von Sicherheitsvorkehrungen (WID-SEC-2026-5558) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5558>
  - … 15 more: `python3 tools/plan_sweep.py <run-id> --items bsi-de`
notes …ortal URL>` reads a WID-SEC advisory through its CSAF (notes, products, CVEs, references, revision history) and caches it under the portal URL entries cite; `bsi-csaf <id>` caches the same text there.

## cert-eu — CERT-EU [essential/active, essential, lookback 26 h, api, rel A]
url https://cert.europa.eu/publications/security-advisories · feed https://cert.europa.eu/publications/security-advisories-rss
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-21

## cisa-advisories — CISA Cybersecurity Advisories [essential/active, essential, lookback 26 h, bridge, rel A]
url https://www.cisa.gov/news-events/cybersecurity-advisories · feed https://www.cisa.gov/cybersecurity-advisories/all.xml · recipe `cisa csaf-recent 10`
probe: new, 1 unseen in-window item(s)
  - 2026-12-28 CISA Adds Three Known Exploited Vulnerabilities to Catalog <https://www.cisa.gov/news-events/alerts/2026/12/28/cisa-adds-three-known-exploited-vulnerabilities-catalog>
notes …02 it carries the 2026-11-30 agentic-framework alert and the KEV-addition alerts, so no separate alerts feed is needed. The direct read works again, and the probe swept it as quiet in the 13:25Z fire.

## cisa-kev — CISA Known Exploited Vulnerabilities Catalog [essential/active, essential, lookback 26 h, api, rel A]
url https://www.cisa.gov/known-exploited-vulnerabilities-catalog
notes ….08.18 and the four 2026-08-18 additions; the feed path works when every cisa.gov HTML path 403s. | 2026-09-30 (v4.18): KEV stays on `cisa-kev`, which reads in-container with no reader. CLAUDE.md now allows WebFetch on cisa.gov pages that have no structured recipe (news, alerts, directives), so the older 'Do NOT call WebFetch on cisa.gov' line applies to the KEV feed only. (2026-09-30T0634Z-audit)

## ncsc-ch-security-hub — NCSC Switzerland — Cyber Security Hub (CSH) / GovCERT.ch [essential/active, essential, lookback 26 h, api, rel A]
url https://security-hub.ncsc.admin.ch/#/dashboard · recipe `ncsc-csh recent 1 --json`, probed as `ncsc-csh recent 60 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 1 unseen in-window item(s)
  - 2026-12-28 [Advisory] PaperCut NG/MF: Actively Exploited Multi-Step Exploit Chain <https://security-hub.ncsc.admin.ch/#/posts/13424> [covered? papercut ng → 2026-12-27/cve-2026-94182-papercut-ng-mf-weak-authentication (publisher not cited, dated after its last update); papercut ng → 2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing (publisher not cited, dated after its last update)]
notes …nd `--feed` the dashboard listing in feed shape, which the planner probes (a revised post counts from its revision). Cited posts are living pages: the revision watch reads each through its API record.

## ncsc-uk — NCSC UK [essential/active, essential, lookback 26 h, bridge, rel A]
url https://www.ncsc.gov.uk/section/keep-up-to-date/reports-advisories · feed https://www.ncsc.gov.uk/api/1/services/v1/all-rss-feed.xml
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-16

## fortinet-psirt — Fortinet FortiGuard PSIRT advisories [essential/active, essential, lookback 26 h, rss, rel A]
url https://fortiguard.fortinet.com/psirt · feed https://filestore.fortinet.com/fortiguard/rss/ir.xml
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-14

## msrc-update-guide — Microsoft Security Response Center, Security Update Guide [essential/active, essential, lookback 26 h, api, rel A]
url https://msrc.microsoft.com/update-guide · recipe `msrc recent 10`, probed as `msrc recent 60 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-23

## paloalto-psirt — Palo Alto Networks Security Advisories [essential/active, essential, lookback 26 h, rss, rel A]
url https://security.paloaltonetworks.com/ · feed https://security.paloaltonetworks.com/rss.xml
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-24

## watchtowr-intelligence — watchTowr Intel (Rapid Reaction bulletins and Vulnerability FAQ pages) [essential/active, essential, lookback 26 h, bridge, rel B]
url https://watchtowr.com/intelligence/ · feed https://watchtowr.com/feed/
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-17

## cert-pl — CERT Polska / NASK [standard/active, new, lookback 26 h, rss, rel A]
url https://cert.pl/en/news/ · feed https://cert.pl/en/rss.xml
probe: new, 2 unseen in-window item(s)
  - 2026-12-28 Vulnerabilities in Invoice Ninja software <https://cert.pl/en/posts/2026/12/CVE-2026-153756/>
  - 2026-12-28 Vulnerability in Wing FTP Server software <https://cert.pl/en/posts/2026/12/CVE-2026-149663/>
notes … its window items were CVE disclosures in niche products. | 2026-12-25 2026-12-25 platform review: feed reads, but carries mostly CVE notices for Polish products. No entry since October 2026 cites it.

## mysites-guru — mySites.guru (Joomla/WordPress fleet security) [standard/active, new, lookback 26 h, rss, rel B]
url https://mysites.guru/blog/ · feed https://mysites.guru/rss.xml
probe: new, 8 unseen in-window item(s)
  - 2026-12-28 JoomVideos 6.1.9 Adds Upload and Access Checks: Update Your Joomla Site <https://mysites.guru/blog/joomvideos-6-1-9-security-release/>
  - 2026-12-28 Phoca Cart 6.2.3 closes a redirect that could send your shoppers to a fake site <https://mysites.guru/blog/phoca-cart-6-2-3-open-redirect/>
  - 2026-12-28 PHP 8.2 Ends This Week, but Twice as Many Joomla Sites Still Run PHP 7.4 <https://mysites.guru/blog/php-8-2-end-of-life-joomla/>
  - 2026-12-28 2026: The Year Everything Changed for Joomla Security <https://mysites.guru/blog/joomla-security-2026-year-in-review/>
  - 2026-12-28 SW JProjects 2.8.0 Fixes a Leak of Unpublished Joomla Downloads <https://mysites.guru/blog/sw-jprojects-2-8-0-security-release/>
  - 2026-12-28 StackIdeas Ends Joomla 3 Support on 1 January 2027 <https://mysites.guru/blog/stackideas-ends-joomla-3-support/>
  - 2026-12-28 Astroid 4.0.2 Stops Showing Articles in Restricted Categories to Logged-Out Visitors <https://mysites.guru/blog/astroid-framework-4-0-2-security-release/>
  - 2026-12-28 Hello, Hallo, Bonjour: mySites.guru in German, Dutch and French <https://mysites.guru/blog/mysites-guru-in-german-dutch-and-french/>
notes …udits (2026-07-26, 08-02, 08-24) recovered a miss from this stream. `https://mysites.guru/rss.xml` returns HTTP 200 with dated items over direct transport (verified 2026-08-24). Do NOT re-pin to jina.

## pwn-ai — PWN.AI (Nigusu Kasahun) [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://pwn.ai/blog/ · recipe `sitemap https://pwn.ai/sitemap.xml --prefix https://pwn.ai/blog/`
probe: new, 6 unseen in-window item(s), 1 already cited, 3 triaged and dropped by an earlier fire (`--items pwn-ai` lists them) — an earlier fire's probe listed every unseen page: each lastmod moved on an old page, a revision or a re-save, so open one only where a revision would matter (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-29 pwnescape <https://pwn.ai/blog/pwnescape> [listed before: its lastmod moved, not a new post]
  - 2026-12-29 firecracker escape <https://pwn.ai/blog/firecracker-escape> [listed before: its lastmod moved, not a new post]
  - 2026-12-29 imagemagick from arbitrary file read to rce in every policy zeroday <https://pwn.ai/blog/imagemagick-from-arbitrary-file-read-to-rce-in-every-policy-zeroday> [listed before: its lastmod moved, not a new post]
  - 2026-12-29 kvmescape <https://pwn.ai/blog/kvmescape> [listed before: its lastmod moved, not a new post]
  - 2026-12-28 click2shell <https://pwn.ai/blog/click2shell> [listed before: its lastmod moved, not a new post]
  - 2026-12-28 chrome escape <https://pwn.ai/blog/chrome-escape> [listed before: its lastmod moved, not a new post]
notes …e health check reads it inside the container (extract+direct), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## vulncheck — VulnCheck [standard/active, new, lookback 26 h, rss, rel B]
url https://www.vulncheck.com/blog · feed https://www.vulncheck.com/feed/blog/atom.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-28 How to Export VulnCheck Canary Data to VictoriaLogs <https://www.vulncheck.com/blog/vlogs_tutorial>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## tp-link-omada-psirt — TP-Link / Omada Networks PSIRT [standard/candidate, new, lookback 26 h, bridge, rel A]
url https://support.omadanetworks.com/en/bulletin/?bulletinsResourceTypeIdList=1111 · recipe `enisa-euvd vendor TP-Link --days 7 --feed`, probed as `enisa-euvd vendor TP-Link --days 7 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 2 unseen in-window item(s)
  - 2026-12-28 TP-Link Systems Inc.: TP-Link Systems Inc. Deco W8100 v1.6 · 1 CVE(s) CVE-2026-158422 · max 8.5 <https://www.tp-link.com/us/support/download/deco-w8100/#Firmware>
  - 2026-12-28 TP-Link Systems Inc.: TP-Link Systems Inc. Deco X50-5G v1 · 1 CVE(s) CVE-2026-158185 · max 8.5 <https://www.tp-link.com/en/support/download/deco-x50-5g/v1/#Firmware>
notes …days, one item per advisory they cite (health_cmd). EUVD carries a CNA's records within hours of the advisory and at any score, where the S1 EUVD window stops at 9.0. Read the advisory the item links.

## citrix-netscaler-security-bulletins — Citrix / Cloud Software Group, NetScaler security bulletins and Security Updates blog [standard/active, new, lookback 26 h, rss, rel A]
url https://community.citrix.com/techzone-blogs/110_security-updates/ · feed https://community.citrix.com/rss/3-citrix-tech-zone-blogs.xml/
probe: new, 2 unseen in-window item(s)
  - 2026-12-28 NetScaler WAF Signatures Update v192 <https://community.citrix.com/techzone-blogs/110_security-updates/netscaler-waf-signatures-update-v192-r1676/> [covered? netscaler → 2026-12-12/netscaler-adc-and-gateway-bulletin-ctx697390-four-critical (publisher not cited, dated after its last update)]
  - 2026-12-28 Notice of Security Incident: Citrix Endpoint Management Cloud Service <https://community.citrix.com/techzone-blogs/110_security-updates/notice-of-security-incident-citrix-endpoint-management-cloud-service-r1675/>
notes …ll post text. | 2026-11-13 run: `url --direct https://support.citrix.com/external/article/CTX<id>` returns the server-rendered bulletin; the per-CVE table is only in the jina text of the kbsearch URL.

## arista-security-advisories — Arista Networks Security Advisories (incl. VeloCloud Orchestrator) [standard/active, new, lookback 26 h, bridge, rel A]
url https://www.arista.com/en/support/advisories-notices/security-advisory · feed https://www.arista.com/en/support/advisories-notices/security-advisory-rss
probe: new, 1 unseen in-window item(s)
  - 2026-12-28 Security Advisory 0242 <https://www.arista.com/en/support/advisories-notices/security-advisory/25462-security-advisory-0242>
notes …/data/SecurityAdvisories/CSAF/arista_networks_security_advisory_<n>_CSAF.json. | 2026-12-03 (platform review): the advisories RSS lists every Security Advisory dated, newest first. The probe reads it.

## veeam-kb-security — Veeam Knowledge Base (security bulletins) [standard/active, new, lookback 26 h, rss, rel A]
url https://www.veeam.com/knowledge-base.html?type=security · feed https://www.veeam.com/services/open/kb/rss-feed
probe: new, 1 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items veeam-kb-security` lists them)
  - 2026-12-28 Release Information for Veeam Backup for Salesforce 3 and Updates <https://www.veeam.com/kb4697>
notes …f works (`feed https://www.veeam.com/services/open/kb/rss-feed 10` returns dated items) and carries the 'Vulnerabilities Resolved in ...' bulletins among them, so content_scope is set to general-news.

## safedep — SafeDep (open-source supply-chain research) [standard/active, new, lookback 26 h, rss, rel B]
url https://safedep.io/blog · feed https://safedep.io/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-28 How Pull Requests Took Over oh-my-pi's AI Review Bot in an Authorized Test <https://safedep.io/blog/oh-my-pi-roboomp-memory>
notes … `extract` reads each post. Candidate: promote to active after 3 contributing runs. | 2026-10-30 (2026-10-30T0255Z-intel): promoted to active, cited by published entries from at least 3 distinct runs.

## oss-security — oss-security mailing list (openwall.com) [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.openwall.com/lists/oss-security/ · feed https://seclists.org/rss/oss-sec.rss
probe: new, 15 unseen in-window item(s) · the feed reaches back only to 2026-12-28T15:21Z: read the listing for what the source published between the lookback start and then
  - 2026-12-29 Template-Toolkit versions before 3.107 for Perl (43 CVEs) <https://seclists.org/oss-sec/2026/q4/1380>
  - 2026-12-29 CVE-2026-160917: Net::SAML2 versions from 0.86 before 0.91 for Perl allow SAML authentication bypass via an IdP-signed element nested in a forged Assertion when part of the Response is encrypted <https://seclists.org/oss-sec/2026/q4/1379>
  - 2026-12-29 Mojolicious for Perl (12 CVEs) <https://seclists.org/oss-sec/2026/q4/1378>
  - 2026-12-28 Fwd: [rsync-announce] rsync 3.5.3 and 3.2.9 released <https://seclists.org/oss-sec/2026/q4/1377>
  - 2026-12-28 Xen Security Advisory 553 v1 (CVE-2026-161219) - x86: PV emulation may invoke NULL put-FPU hook <https://seclists.org/oss-sec/2026/q4/1376>
  - 2026-12-28 Apache Answer: 16 CVEs <https://seclists.org/oss-sec/2026/q4/1375>
  - 2026-12-28 Apache ActiveMQ: 17 CVEs <https://seclists.org/oss-sec/2026/q4/1374>
  - 2026-12-28 Fwd: [exim-announce] Exim Security Release - 4.100.4 <https://seclists.org/oss-sec/2026/q4/1373>
  - 2026-12-28 CVE-2026-149701: Apache Karaf: A viewer-only console user installs and starts arbitrary bundles with feature repo-add feature refresh (feature refresh has no command ACL) <https://seclists.org/oss-sec/2026/q4/1372>
  - 2026-12-28 CVE-2026-146961: Apache Karaf: Viewer can write feature bundles into the Karaf installation <https://seclists.org/oss-sec/2026/q4/1371>
  - 2026-12-28 CVE-2026-146959: Apache Karaf: Viewer can persist shell aliases that run with other users' roles <https://seclists.org/oss-sec/2026/q4/1370>
  - 2026-12-28 CVE-2026-139910: Apache Karaf: console file-access built-ins are not restricted by RBAC <https://seclists.org/oss-sec/2026/q4/1369>
  - … 3 more: `python3 tools/plan_sweep.py <run-id> --items oss-security`
notes …s about a day or less, so the probe marks it partial when it falls short: read the openwall day index for the rest. Cite the openwall or seclists message URL. | 2026-12-03 (platform review): the month index https://www.openwall.com/lists/oss-security/<YYYY>/<MM>/ reads cleanly with extract and lists every post of the month (from the demoted duplicate openwall-oss-security, 2026-12-02T2049Z-intel).

## picus-security-blog — Picus Security Blog [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.picussecurity.com/resource/blog · recipe `sitemap https://www.picussecurity.com/sitemap.xml --prefix https://www.picussecurity.com/resource/blog/`
probe: new, 112 unseen in-window item(s) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-28 blue report 2024 reveals 40 percent of environments exposed to full take over <https://www.picussecurity.com/resource/blog/blue-report-2024-reveals-40-percent-of-environments-exposed-to-full-take-over>
  - 2026-12-28 emerging cyber threats of september 2022 <https://www.picussecurity.com/resource/blog/emerging-cyber-threats-of-september-2022>
  - 2026-12-28 how to build an effective vulnerability management program with bas <https://www.picussecurity.com/resource/blog/how-to-build-an-effective-vulnerability-management-program-with-bas>
  - 2026-12-28 snatch ransomware explained cisa alert aa23 263a <https://www.picussecurity.com/resource/blog/snatch-ransomware-explained-cisa-alert-aa23-263a>
  - 2026-12-28 simulating microsoft mshtml cve 2021 40444 zero day exploit <https://www.picussecurity.com/resource/blog/simulating-microsoft-mshtml-cve-2021-40444-zero-day-exploit>
  - 2026-12-28 march 15 top threat actors malware vulnerabilities and exploits <https://www.picussecurity.com/resource/blog/march-15-top-threat-actors-malware-vulnerabilities-and-exploits>
  - 2026-12-28 may 17 top threat actors malware vulnerabilities and exploits <https://www.picussecurity.com/resource/blog/may-17-top-threat-actors-malware-vulnerabilities-and-exploits>
  - 2026-12-28 cisa alert aa22 321a hive ransomware analysis simulation ttps iocs <https://www.picussecurity.com/resource/blog/cisa-alert-aa22-321a-hive-ransomware-analysis-simulation-ttps-iocs>
  - 2026-12-28 daixin team targets healthcare organizations with ransomware attacks <https://www.picussecurity.com/resource/blog/daixin-team-targets-healthcare-organizations-with-ransomware-attacks>
  - 2026-12-28 defending against credential access attacks <https://www.picussecurity.com/resource/blog/defending-against-credential-access-attacks>
  - 2026-12-28 avoslocker ransomware continues to target us cisa alert aa23 284a <https://www.picussecurity.com/resource/blog/avoslocker-ransomware-continues-to-target-us-cisa-alert-aa23-284a>
  - 2026-12-28 march 8 top threat actors malware vulnerabilities and exploits <https://www.picussecurity.com/resource/blog/march-8-top-threat-actors-malware-vulnerabilities-and-exploits>
  - … 100 more: `python3 tools/plan_sweep.py <run-id> --items picus-security-blog`
notes …urce` lists the posts. | 2026-12-02 (platform review, v4.40): health_cmd is a sitemap scoped to the publication path, so plan_sweep probes this feedless source and source_health reads the same listing

## github-blog-git — GitHub Blog (Git security announcements) [standard/active, new, lookback 26 h, bridge, rel A]
url https://github.blog/open-source/git/ · recipe `feed https://github.blog/open-source/git/feed/`
probe: new, 1 unseen in-window item(s)
  - 2026-12-28 Re-architecting GitHub’s DNS: Building a simpler, more resilient stack <https://blog.github.com/engineering/architecture-optimization/re-architecting-githubs-dns-building-a-simpler-more-resilient-stack/>
notes … distinct runs (state digest promotion_due). | 2026-12-06 health_cmd: the category's WordPress feed reads cleanly and is dated. Prompted by the platform review of 2026-12-06 (unprobed active records).

## ubuntu-usn — Ubuntu Security Notices (Canonical) [standard/active, new, lookback 26 h, rss, rel A]
url https://ubuntu.com/security/notices · feed https://ubuntu.com/security/notices/rss.xml
probe: new, 5 unseen in-window item(s)
  - 2026-12-28 USN-9929-1: curl regression <https://ubuntu.com/security/notices/USN-9929-1>
  - 2026-12-28 USN-8171-2: Vim regression <https://ubuntu.com/security/notices/USN-8171-2>
  - 2026-12-28 USN-9064-3: Pillow regression <https://ubuntu.com/security/notices/USN-9064-3>
  - 2026-12-28 USN-9888-4: PHP regression <https://ubuntu.com/security/notices/USN-9888-4>
  - 2026-12-28 USN-9928-1: Sudo vulnerabilities <https://ubuntu.com/security/notices/USN-9928-1>
notes …y/CVE-<id> lists fixed builds per release and reads with `extract`. | 2026-11-24 intel fire (v4.25): promoted candidate to active: cited by 3 or more distinct runs (state digest sources.promotion_due)

## debian-security-tracker — Debian Security Tracker [standard/active, new, lookback 26 h, bridge, rel A]
url https://security-tracker.debian.org/tracker/ · feed https://www.debian.org/security/dsa · recipe `extract https://security-tracker.debian.org/tracker/CVE-2026-99362`
probe: new, 2 unseen in-window item(s)
  - 2026-12-28 DSA-6735-1 mariadb - security update <https://lists.debian.org/debian-security-announce/2026/msg00659.html>
  - 2026-12-28 DSA-6734-1 condor - security update <https://lists.debian.org/debian-security-announce/2026/msg00658.html>
notes …6-12-14 (S1): lists.debian.org and www.debian.org DSA pages answer extract with a proof-of-work challenge; extract security-tracker.debian.org/tracker/DSA-<n>-1 lists the DSA's CVEs and fixed version.

## euvd-exploited-vendor-watch — ENISA EUVD vendor watch (exploited edge, file-transfer, remote-access, webmail, print, identity, collaboration and AI-serving products without a feed) [standard/active, new, lookback 26 h, api, rel A]
url https://euvd.enisa.europa.eu/search · recipe `enisa-euvd vendor Progress Software SolarWinds Roundcube Fortra Juniper Networks Barracuda Networks BeyondTrust Commvault Cleo CrushFTP Gladinet SimpleHelp RARLAB CyberArk Nextcloud Moodle Jenkins PaperCut Ubiquiti SmarterTools geoserver Ping Identity Omnissa ownCloud ONLYOFFICE TrueConf Sangoma FreePBX Hikvision Ahsay Kentico BerriAI langflow --days 7 --feed`, probed as `enisa-euvd vendor Progress Software SolarWinds Roundcube Fortra Juniper Networks Barracuda Networks BeyondTrust Commvault Cleo CrushFTP Gladinet SimpleHelp RARLAB CyberArk Nextcloud Moodle Jenkins PaperCut Ubiquiti SmarterTools geoserver Ping Identity Omnissa ownCloud ONLYOFFICE TrueConf Sangoma FreePBX Hikvision Ahsay Kentico BerriAI langflow --days 7 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 1 unseen in-window item(s)
  - 2026-12-28 PaperCut: PaperCut NG, MF; PaperCut NG, PaperCut MF · 7 CVE(s) CVE-2026-150054, CVE-2026-160616, CVE-2026-160617, CVE-2026-160618 and 3 more · max 9.2 <https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/> [covered? papercut ng → 2026-12-27/cve-2026-94182-papercut-ng-mf-weak-authentication (publisher cited, dated after its last update); papercut ng → 2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing (publisher cited, dated after its last update)]
notes …ne-security-advisories), so the earlier remark that Zoho is covered through manageengine-metal no longer holds. Thirty-three vendors read in 14 s and listed 15 advisories for the 7 days to 2026-12-07.

## lupovis-blog — Lupovis (blog) [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.lupovis.io/blog · recipe `sitemap https://www.lupovis.io/blog --prefix https://www.lupovis.io/blog/`
probe: new, 3 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  Halo2Shell: an AI pentest crew was opening anonymous tickets on Halo 24 days before the exploit Three weeks before the Halo2Shell exploit went public, the Numa AI agent crew swept a hosted Halo tenant <https://www.lupovis.io/blog/halo2shell-numa-anonymous-tickets-24-days-before>
  -  A skeleton key for the cloud: inside a Nacos and XXL-Job crew with 174 live shells We obtained the full working directory of a crew that treats exposed config centres as a skeleton key: fingerprint mi <https://www.lupovis.io/blog/nacos-xxljob-config-skeleton-key-174-shells>
  -  F5 BIG-IP APM CVE-2026-145717: the crews that patch the hole behind them A single request to one of our F5 APM sensors created an admin account and opened a reverse shell with no login. Around it: a s <https://www.lupovis.io/blog/f5-bigip-cve-2026-145717-self-patching-intruders> [covered? CVE-2026-145717 (older entry) → 2026-12-10/cve-2026-145717-f5-big-ip-apm-unauthenticated-code-execution (publisher not cited)]
notes …2026-12-24 platform review 2026-12-24 (R6 of 2026-12-24T0355Z-intel): health_cmd lists the blog index post links, so the planner compares the listing with the last read and a quiet listing is skipped.

## field-effect — Field Effect (security intelligence blog) [standard/active, new, lookback 26 h, rss, rel B]
url https://fieldeffect.com/blog · feed https://fieldeffect.com/blog/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-28 Cacti flaws require immediate mitigation <https://fieldeffect.com/blog/two-unpatched-cacti-vulnerabilities-require-mitigation>
notes …ies from 6 distinct runs (latest 2026-12-15T0355Z-intel; sources.promotion_due) | 2026-12-18 2026-12-18: declared feed /blog/feed 404s; working feed is /blog/rss.xml (items of 2026-12-17 read cleanly)

## redteam-pentesting — RedTeam Pentesting (advisories) [standard/candidate, new, lookback 26 h, rss, rel B]
url https://www.redteam-pentesting.de/advisories/ · feed https://www.redteam-pentesting.de/en/feeds/advisories.xml
probe: undated, 8 item(s) with no date in the feed, so not known to be in the window: take each one's date from its page before triaging
  -  Remote Code Execution in Docusnap Snapshot Upload <https://www.redteam-pentesting.de/en/advisories/rt-sa-2026-002/> [covered? docusnap → 2026-12-26/cve-2026-108172-docusnap-server-unauthenticated-command (publisher cited)]
  -  Insecure Storage and Weak Encryption of Credentials in Rocket Remote Desktop <https://www.redteam-pentesting.de/en/advisories/rt-sa-2026-001/> [covered? rocket → 2026-12-26/cve-2026-155261-rocket-terminal-emulator-web-edition (publisher not cited)]
  -  Cross-Site Scripting in Nextcloud: Development files shipped in files_pdfviewer app <https://www.redteam-pentesting.de/en/advisories/rt-sa-2025-003/>
  -  Reflective Kerberos Relay Attack Against Domain-Joined Windows Clients and Servers <https://www.redteam-pentesting.de/en/advisories/rt-sa-2025-002/>
  -  Shopware Unfixed SQL Injection in Security Plugin 6 <https://www.redteam-pentesting.de/en/advisories/rt-sa-2025-001/>
  -  Docusnap Inventory Files Encrypted with Static Key <https://www.redteam-pentesting.de/en/advisories/rt-sa-2024-012/> [covered? docusnap → 2026-12-26/cve-2026-108172-docusnap-server-unauthenticated-command (publisher cited)]
  -  Moodle: Remote Code Execution via Calculated Questions <https://www.redteam-pentesting.de/en/advisories/rt-sa-2024-009/>
  -  WatchGuard SSO Client Denial-of-Service <https://www.redteam-pentesting.de/en/advisories/rt-sa-2024-008/>
notes …55Z-intel: German penetration-testing firm whose advisories are the primary for flaws in software used in the DACH region (Docusnap, CVE-2026-108172). Listing reads with extract and links an RSS feed.

## halo-status — Halo Service Solutions (status.haloservicesolutions.com) [standard/candidate, rotation, lookback 29 h, bridge, rel A]
url https://status.haloservicesolutions.com/
notes …Added 2026-12-28T0355Z-intel: the vendor's primary incident notices for HaloPSA (used by MSPs); reads with fetch_source.py extract on the incident URL.

## broadcom-vmware-security-advisories — Broadcom security advisories (VMware VMSA, Tanzu, Symantec, CA enterprise software) [standard/active, rotation, lookback 26 h, api, rel A]
url https://support.broadcom.com/web/ecx/security-advisory?segment=VC · recipe `broadcom 20 --feed`, probed as `broadcom 20 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: failed — timeout after 45s
notes …n its EUVD records follow, and Symantec, Carbon Black, Tanzu and SiteMinder advisories are probed for the first time. `broadcom 20 --days 2` prints the lines. VMware and Tanzu advisory pages read with `extract`. Symantec's and some IMS ones redirect to a Broadcom sign-in (2026-12-03: 39897, 39845, 39632): the listing line is the lead, the CVE's EUVD record or the product's KB article the citation.

## calif-codex — Calif / Codex security research (blog.calif.io) [standard/active, rotation, lookback 26 h, bridge, rel B]
url https://calif.io/research · feed https://blog.calif.io/feed · recipe `extract https://calif.io/research`
probe: stale-feed — 2026-10-16
notes …ce.py extract https://calif.io/research` is a clean dated listing and a better recipe than the Substack feed (feed newest 2026-10-16, listing newest 2026-10-29). | 2026-12-16 2026-12-16 (2026-12-16T0355Z-intel): source_health read the Substack feed (newest 2026-10-16) while the research listing carries Java4Shell (2026-11-17) and OEMpocalypse Part 2 (2026-11-26); health_cmd now reads that listing.

## ccb-belgium — Centre for Cybersecurity Belgium (CCB) [standard/active, rotation, lookback 26 h, bridge, rel A]
url https://ccb.belgium.be/advisories
notes …ch exposes /advisories/<slug> hrefs and each warning page then reads with `extract`. | 2026-12-06 extract and url --direct 403 (Akamai), WebFetch 403; `fetch_source.py url <advisories URL>` without --direct (reader fallback) lists /advisories/<slug> hrefs with dates. | 2026-12-18 2026-12-18: working recipe is url https://ccb.belgium.be/advisories without --direct; the --direct transport is blocked

## ellio-threat-research — ELLIO Threat Research Lab [standard/candidate, rotation, lookback 26 h, bridge, rel B]
url https://ellio.tech/en/blog/ · feed https://ellio.tech/en/blog/feed.xml · recipe `extract https://ellio.tech/en/blog/node2shell-cve-2026-111497-rce-on-stock-nodejs-builds/`
probe: stale-feed — 2026-10-25
notes …xtract <post URL>` reads a post. Candidate: promote to active after 3 contributing runs. | 2026-12-02 2026-12-02 (platform review, v4.40): rss_url set from feed autodiscovery, so the probe reads this record every fire instead of waiting for rotation (29 dated items, newest 2026-10-25). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## hivepro-threat-advisories — Hive Pro (threat advisories) [standard/candidate, rotation, lookback 26 h, bridge, rel C]
url https://www.hivepro.com/threat-advisory/
notes …Added 2026-12-16T0355Z-intel: origin of the 2026-12-10 first-hand account of AI-assisted exploitation of vCenter CVE-2026-123903 (SSO directory dump, STS key theft) that the CISA KEV addition of 2026-12-15 corroborated, found only through the S1 ledger. The listing and article pages read cleanly with `extract`; no feed probed.

## horizon3-ai — Horizon3.ai (Attack Research / NodeZero) [standard/active, rotation, lookback 26 h, webfetch, rel B, health webfetch-only: read it with `WebFetch`]
url https://horizon3.ai/attack-research/ · feed https://horizon3.ai/feed/
probe: failed — feed unreadable: direct=(upstream HTTP 403), the reader was not tried (--no-jina)
  the host refuses or stalls this container: read the listing with `WebFetch` (the record's fetch method, outbound-links template), and each post with `extract` first
notes …rch listing returns each post's date and href with a truncated excerpt, enough to date posts and spot CVE ids. | 2026-12-20 2026-12-20 audit: WebFetch with the outbound-links template read the attack-research listing: items dated 2026-12-09 to 2026-12-14 (IIS CVE-2026-105519, NemesIIS, Cacti H3-2026-0093, WP Rocket, Jira, vCenter, Oracle EBS), current and on topic; every CVE among them is covered.

## karimi-honeypot-data — Adel Karimi (Perplexity), honeypot-data reports [standard/active, rotation, lookback 26 h, bridge, rel B]
url https://github.com/0x4D31/honeypot-data/tree/main/reports/php2shell · feed https://github.com/0x4D31/honeypot-data/commits/main.atom · recipe `url --direct https://api.github.com/repos/0x4D31/honeypot-data/commits?path=reports&per_page=3`
probe: stale-feed — 2026-10-26
notes …t` of the GitHub blob page (which falls through to the empty jina reader pool and reports needs-content-fix) to the dated commits API `url --direct 'https://api.github.com/repos/0x4D31/honeypot-data/commits?path=reports&per_page=3'`, which reads with no credit (newest commit 2026-10-26). | 2026-12-03 (platform review): the repository's commit Atom feed dates every report added. The probe reads it.

## msrc-blog — Microsoft Security Response Center (MSRC) [standard/active, rotation, lookback 26 h, bridge, rel A]
url https://www.microsoft.com/en-us/msrc/blog
notes …d 0 bytes in a probe when the jina key pool answered HTTP 402; retry after the pool is refilled or read posts with `extract`. | 2026-12-03 (platform review, v4.64): fetch_method webfetch -> bridge: the health check reads it inside the container (extract+direct), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## seppmail-status — SEPPmail status page (seppmail.statuspal.eu) [standard/candidate, rotation, lookback 26 h, bridge, rel A]
url https://seppmail.statuspal.eu/
notes …Added 2026-12-25T0355Z-intel: first-hand incident notices from the Swiss mail-gateway vendor (GINA attacks of 2026-12-23 published here before any advisory); reads with extract.

# Revised advisories behind covered entries — 14 changed of 382 watched (0 seeded, 13 unreadable, 355 unchanged)

Each page below is cited by every entry named under it and changed since the fire named read it. An entry that cites a page is named whatever its age, so check each named entry on its own: one may already carry the change while an older one still states the opposite. The dedup lookup prints an older one as a single STORE line, so read its file `entries/<entry-id>.md`. The fresh read is in this run's cache: `fetch_source.py --run <run-id> --grep '<term>' cached <URL>` prints its matching passages without a download (for a page shown `read as` a twin, pass the twin URL). Triage each on its added lines first: return an `update-of:<entry-id>` item only when the change moves what a defender does (exploitation status or attribution, a fixed version or its date added or replaced, a product or version moved into or out of the affected list, severity, a workaround withdrawn), after checking the entry does not already carry it, and name the revision as the page prints it. A line marked `!` is the publisher's own revision note, a dated note saying what the revision added or a row moving products or fixes: a clause resting on what it added names that revision and its date, and it is never churn until you have checked every product and version it names against the entry's wording. A page whose added lines name a product, a fixed build or an upgrade target is dropped only with its own reason (the 2026-12-18 and 12-19 fires dropped Cisco ASA v1.1, Siemens SSA-810379 V1.2 and a Barracuda revision in a lumped list, and each had added a product, a configuration or a changed fix the entries lacked): name the line you checked and where the entry already says it. A fix counts as already in the entry only when the entry carries its condition too (a paid subscription, an edition, a branch, a configuration), not only the fixed version. Navigation, styling and re-dated boilerplate are dropped. Removed lines are counted, never stored (a snapshot keeps line hashes only, so no file holds the old text): compare the added lines with the entry's own wording, and `--grep` the cached page for the rest (`fetch_source.py --run <run-id> --grep '<regex>' cached <URL>`). Record the outcome in one source_ledger row `{ id: revision-watch, attempted: true, in_horizon_items: <changed>, returned: <items>, note: "<host>: <one-word reason>; …" }`.

## https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-161232
entries 2026-12-26/cve-2026-155261-rocket-terminal-emulator-web-edition · +1/−1 lines since 2026-12-26T0355Z-intel (2026-12-26)
  + EPSS: <n>. Exploited since Dec 28, 2026, 12:00:00 AM.

## https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-165033
entries 2026-12-23/cve-2026-146670-evidian-web-access-manager-unauthenticated · +3/−2 lines since 2026-12-23T0355Z-intel (2026-12-23)
  + CVSS 4.0 base score 9.3, vector CVSS:4.0/AV:N/AC:L/AT:N/PR:N/UI:N/VC:H/VI:H/VA:H/SC:N/SI:N/SA:N/E:A.
  + Missing authentication in the WebAuthn/FIDO2 REST API of Evidian Web Access Manager (WAM) in both on-premise and SaaS deployments. A remote attacker could register an attacker-controlled FIDO2 authenticator on an arbitra
  + https://advisories.orangecyberdefense.com/advisories/170

## https://github.com/validator/validator/security/advisories/GHSA-h42g-x9f9-rgvr
entries 2026-12-23/w3c-breach-through-the-nu-html-checker-unauthenticated-code · +3/−2 lines since 2026-12-23T0355Z-intel (2026-12-23)
  + date_modified: "2026-12-28" # the advisory's updated time
  + - Published: 2026-12-22T10:54:52Z · updated 2026-12-28T21:05:08Z
  + - CVE ID: CVE-2026-161211

## https://mysites.guru/blog/regular-labs-library-joomla-3-file-include-cve-2026-149344/
entries 2026-12-18/cve-2026-149344-regular-labs-library-for-joomla-3 · +15/−12 lines since 2026-12-28T0355Z-intel (2026-12-28)
  + date_modified: "2026-12-28" # JSON-LD dateModified
  + By [Phil E. Taylor](https://mysites.guru/authors/phil-taylor/). Published , updated .
  + Joomla 3 itself reached end of life on 17 August 2023. What closes this is moving the site to Joomla 5 or 6 with a current Regular Labs Library (26.x). Everything in this post that looks like a fix is a stopgap. If you a
  + We have not tested this one ourselves. Hosts and anyone with root can close the route the attackers are using for every site at once. Turn `register_argc_argv` off for web PHP. That shuts the pearcmd route entirely, thou
  + The attackers’ file names will change, so treat these as examples and search wider than the list:
  + ## Which builds of the library are affected?
  + Only the Joomla 3 builds. We confirmed the vulnerable code in 20.11.23860 and 23.9.3039, and the reporter found it on 19.10, 20.1, 21.11, 22.11 and 23.9.3039. Version 23.9.3039, from September 2023, is the last Joomla 3 
  + The rest is background: how the attacks ran and how the file include works.
  + … 7 more added lines (read the cached page)

## https://previdian.com/CVE-2026-110355
entries 2026-12-28/cve-2026-110355-imperia-cms-unauthenticated-server-side · +7/−4 lines since 2026-12-28T0355Z-intel (2026-12-28)
  + Updated 29 Dec 2026
  + date_modified: "2026-12-28" # JSON-LD dateModified
  + CVE-2026-110355 is an improper neutralization of special elements used in a template engine vulnerability in Pirobase-imperia imperia CMS that permits server-side template injection and may lead to command execution when
  + Prioritize patching and hunt for exploitation attempts against internet-facing systems.
  + CVE-2026-110355 exploitation attempts over the last 32 days
  + AI-generated. Assessed 28 Dec 2026.
  + 29 Dec

## https://previdian.com/CVE-2026-145705
entries 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · +22/−19 lines since 2026-12-28T0355Z-intel (2026-12-28)
  + Updated 29 Dec 2026
  + date_modified: "2026-12-29" # JSON-LD dateModified
  + CVE-2026-145705 exploitation attempts over the last 21 days
  + Yes. Previdian sensors have observed 87 exploitation attempts, 20 unique attacker IPs, and 11 countries targeting CVE-2026-145705. First observed Dec 10, 2026; last observed Dec 28, 2026. Listed in CISA KEV. Also reporte
  + Previdian recorded 61 observations targeting iis2bleed from seven source IPs. Learn which Windows systems are affected and how to patch and investigate.
  + `CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:N/A:N/E:U/RL:O/RC:C`
  + NetScaler has released a new version of its integrated Web App Firewall signatures to help customers mitigate several CVEs with varying CVSS scores. CTX697472: Citrix Endpoint Management (XenMobile Server) is an enterpri
  + NetScaler has released a new version of its integrated Web App Firewall signatures to help customers mitigate several CVEs with varying CVSS scores. CTX697472: Citrix Endpoint Management (XenMobile Server) is an enterpri
  + … 14 more added lines (read the cached page)

## https://previdian.com/CVE-2026-155121
entries 2026-12-04/mitel-misa-2026-0015-micollab-and-mivb-svi-vulnerabilities · +12/−13 lines since 2026-12-28T0355Z-intel (2026-12-28)
  + Updated 29 Dec 2026
  + date_modified: "2026-12-28" # JSON-LD dateModified
  + CVE-2026-155121 is an OS command injection vulnerability in Mitel MiCollab’s NuPoint Unified Messaging component, caused by insufficient parameter sanitization in user and mailbox management functions and potentially all
  + Yes. Previdian sensors have observed 189 exploitation attempts, 72 unique attacker IPs, and 19 countries targeting CVE-2026-155121. First observed Dec 24, 2026; last observed Dec 29, 2026. Also reported by third-party so
  + AI-generated. Assessed 28 Dec 2026.
  + 189
  + 72
  + 29 Dec
  + … 4 more added lines (read the cached page)

## https://previdian.com/CVE-2026-94182
entries 2026-12-27/cve-2026-94182-papercut-ng-mf-weak-authentication · +18/−18 lines since 2026-12-28T0355Z-intel (2026-12-28)
  + Updated 29 Dec 2026
  + date_modified: "2026-12-28" # JSON-LD dateModified
  + CVE-2026-94182 is a weak authentication vulnerability in PaperCut PaperCut NG/MF’s XML-RPC system that can allow an attacker to obtain a valid token and abuse restricted functionality. It is network-reachable, requires n
  + CVE-2026-94182 exploitation attempts over the last 13 days
  + Yes. Previdian sensors have observed 414 exploitation attempts, 18 unique attacker IPs, and 14 countries targeting CVE-2026-94182. First observed Dec 18, 2026; last observed Dec 29, 2026. Confidence is confirmed.
  + AI-generated. Assessed 28 Dec 2026.
  + 414
  + 18
  + … 10 more added lines (read the cached page)

## https://security-tracker.debian.org/tracker/CVE-2026-99362
entries 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root · +1/−2 lines since 2026-12-24T0355Z-intel (2026-12-24)
  + | | forky, sid | 7.3.11-1 | fixed |

## https://status.haloservicesolutions.com/pages/incident/63ef45da7ee94905308a1a4a/6b318584f2a4d403d2308306
entries 2026-12-28/halopsa-halo2shell-public-exploit-chain-for-unauthenticated · +5/−0 lines since 2026-12-28T0355Z-intel (2026-12-28)
  + Following further investigation, we have compiled a set of Indicators of Compromise (IOCs), along with detailed instructions for self-hosted customers to assess whether their instances may have been compromised. These ar
  + Exploitation of the zero-day vulnerability published yesterday has now been observed in some unpatched self-hosted instances. Hosted instances are all patched and show no evidence of compromise. We strongly recommend all
  + Following further investigation, we have resolved an issue where some ticket creations were still failing following service restoration earlier today. Additionally, we would like to clarify that we are not currently awar
  + Update: We have now patched all hosted instances, including trials and non-production ones, and brought them back online. We have also uploaded files for self-hosted customers, with the new version containing the fixes. 
  + All instances remain online, and we are continuing to monitor the situation. Any further updates will be posted on this status page. A RCA is expected within the next 7 days and will be linked here once available.

## https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5387 (read as https://wid.cert-bund.de/.well-known/csaf/white/2026/wid-sec-w-2026-5387.json)
entries 2026-12-20/cve-2026-125632-samba-anonymous-svcctl-memory-disclosure · +21/−3 lines since 2026-12-25T0355Z-intel (2026-12-25)
  + "summary": "SUSE Security Update SUSE-SU-2026:6273-1 vom 2026-12-28",
  + "summary": "SUSE Security Update SUSE-SU-2026:6269-1 vom 2026-12-28",
  + "summary": "SUSE Security Update SUSE-SU-2026:6267-1 vom 2026-12-28",
  + "summary": "SUSE Security Update SUSE-SU-2026:6256-1 vom 2026-12-24",
  + "summary": "SUSE Security Update SUSE-SU-2026:6274-1 vom 2026-12-28",
  + "url": "https://lists.suse.com/pipermail/sle-security-updates/2026-December/032587.html"
  + "url": "https://lists.suse.com/pipermail/sle-security-updates/2026-December/032592.html"
  + "url": "https://lists.suse.com/pipermail/sle-security-updates/2026-December/032594.html"
  + … 13 more added lines (read the cached page)

## https://www.papercut.com/kb/Main/advance-notice-papercut-ng-mf-security-update-scheduled-for-tuesday-29-december-2026/
entries 2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing, 2026-12-27/cve-2026-94182-papercut-ng-mf-weak-authentication · +2/−1 lines since 2026-12-26T0355Z-intel (2026-12-26)
  + Last updated December 28, 2026
  + | 29 December 2026, 10:00 AM (AEDT) | PaperCut NG/MF 26.0.8 and 25.0.15 released. Added a link to the [29 December security bulletin](https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/) and up

## https://customercare.evidian.com/page/q009697
entries 2026-12-23/cve-2026-146670-evidian-web-access-manager-unauthenticated · +2/−2 lines since 2026-12-28T0355Z-intel (2026-12-28) · no signal words
  + <meta name="csrf-token" content="JApBnwvt-NmBXxbQ4DAtR9ATqWoKfDS2t3aM">
  + <script type="application/vnd.refined.config+json">{"siteConfig":{"jivJsFile":"/gen/js/jiv-bundle.af74711ff219507093e9.js","shikiFile":"/gen/js/shiki-highlighter-bundle.CkOBBJMT.js","embeddedConfluenceFile":"/gen/js/embe

## https://nginx.org/en/security_advisories.html
entries 2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws, 2026-05-15/cve-2026-42945-nginx-open-source-plus-f5-waf-products-18-yea, 2026-06-19/cve-2026-42530-cve-2026-42055-nginx-http-3-quic-use-after-fr, 2026-10-20/nginx-three-unauth-heap-corruption-flaws-fixed-1-30-6 · +2/−0 lines since 2026-12-10T0355Z-intel (2026-12-10) · no signal words
  + Reported issues are evaluated against the
  + [nginx threat model](https://nginx.org/en/security_threat_model.html).

Unreadable this fire (the snapshot keeps the last good read; open one by hand only when its entry's exploitation or fix status rests on it): https://docs.pexip.com/admin/network_deployments.htm (fetch_source: all transports failed for https://docs.pexip.com/admin/network_deployments.htm: direct=(<urlopen error [Errno 104] Connection reset by peer>); tra); https://status.n-able.com/2026/11/10/n-central-2026-4-hf2-release-notes/ (fetch_source: all transports failed for https://status.n-able.com/2026/11/10/n-central-2026-4-hf2-release-notes/: direct=(direct HTTP 403, 1863 B); trafilatura=); https://status.n-able.com/2026/11/16/n-central-2026-4-hf3-release-notes/ (fetch_source: all transports failed for https://status.n-able.com/2026/11/16/n-central-2026-4-hf3-release-notes/: direct=(direct HTTP 403, 1863 B); trafilatura=); https://status.n-able.com/2026/12/14/n-central-2026-4-2-release-notes/ (fetch_source: all transports failed for https://status.n-able.com/2026/12/14/n-central-2026-4-2-release-notes/: direct=(direct HTTP 403, 1863 B); trafilatura=(n); https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39635 (fetch_source: all transports failed for https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39635: direct=); https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39639 (fetch_source: all transports failed for https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39639: direct=); https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39937 (fetch_source: all transports failed for https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39937: direct=); https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/dsa-2025-03-01/ (fetch_source: all transports failed for https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/dsa-2025); https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/dsa-2025-08-01/ (fetch_source: all transports failed for https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/dsa-2025); https://www.drupal.org/psa-2026-12-21 (fetch_source: all transports failed for https://www.drupal.org/psa-2026-12-21: direct=(direct hit returned an anti-bot/challenge body); trafilatura=(no readable); … 3 more

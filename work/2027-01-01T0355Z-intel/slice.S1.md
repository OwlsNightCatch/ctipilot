# Your mission (S1)

Which vulnerabilities entered *confirmed* in-the-wild exploitation in-window? Which new flaws carry the imminent-exploitation profile (pre-auth RCE on an exposed edge class plus a public PoC plus verified scanning, or mechanics that force the timeline)? A flaw the regular patch cycle handles is a one-line drop, except one that gives an unauthenticated network attacker control of an edge, mail, identity or management product, which your definition returns as an item. For every scheduled multi-product release in the window (Patch Tuesday, Oracle, SAP, Adobe, Fortinet, Ivanti, Cisco bundles, a CERT's multi-product bundle), which CVEs are exploited, publicly disclosed, or pre-auth network-reachable at CVSS ≥ 9.0? Each returns as an item or with a one-line drop reason, read from the vendor's own structured table (risk matrix, CSAF, update guide: for Microsoft one `msrc triage <YYYY-Mon>` prints every row at this bar, and for Oracle one `oracle triage <YYYY-Mon>`). Did a vendor or CERT revise an advisory a recent entry cites, or one behind an entry that still marks a CVE no-patch (replaced hotfix, new exploitation status, incomplete fix)? The revision watch at the end of your slice, when it ran, answers it mechanically: every cited advisory that changed since an earlier fire read it, with the lines the publisher added. Each one that moves what a defender does is an `update-of` item. Products of the attack surface (the definition's § Attack surface duties). When `work/<run-id>/slice.S8.md` exists, a CVE in it is S8's: name it only when your source says more than its row. EUVD and the GitHub Advisory Database are read by the vulnerability stream and stand in no slice. Shape: exploitation ground truth first (KEV, the vendor's own word), then advisories and exploit research. Every candidate CVE pivots to the vendor advisory for component, prerequisites, affected and fixed versions, exploitation status with the named cluster, and passages.

# Slice S1 — 38 records (window 26 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row). An item marked `[covered? <term> → <entry>]` names a story that in-window entry carries (its parenthesis: whether the entry cites this publisher, and whether the item is dated after the entry's last update): open it only when its title promises a development the entry lacks, which an uncited publisher or a later date makes likely (`coverage_lookup.py check` prints the entry), and when the term is a false match, triage it as new. A mark reading `<CVE> (older entry)` names an entry outside the coverage window that carries the CVE: news on it is most likely a development, an update record on that entry when it clears PD-11.

## advisories-ncsc-nl — NCSC-NL — Security Advisories [essential/active, essential, lookback 26 h, rss, rel A]
url https://advisories.ncsc.nl/rss/advisories
probe: quiet, 0 unseen in-window item(s), 1 already cited, 2 triaged and dropped by an earlier fire (`--items advisories-ncsc-nl` lists them) — 3 in-window item(s), all already cited or triaged by an earlier fire

## anssi-fr — ANSSI / CERT-FR [essential/active, essential, lookback 26 h, api, rel A]
url https://www.cert.ssi.gouv.fr/ · feed https://www.cert.ssi.gouv.fr/feed/
probe: new, 3 unseen in-window item(s), 3 triaged and dropped by an earlier fire (`--items anssi-fr` lists them)
  - 2026-12-28 Vulnérabilité dans Forgejo (28 décembre 2026) <https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1754/> [covered? forgejo → 2026-12-24/cve-2026-159194-forgejo-actions-pull-request-target-runs (publisher not cited, dated after its last update)] [listed late: the feed did not hold it at the last fire, so it lies in your lookback, whatever its date]
  - 2026-12-28 Vulnérabilité dans HestiaCP (28 décembre 2026) <https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1755/> [listed late: the feed did not hold it at the last fire, so it lies in your lookback, whatever its date]
  - 2026-12-28 Multiples vulnérabilités dans easypanel (28 décembre 2026) <https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1756/> [listed late: the feed did not hold it at the last fire, so it lies in your lookback, whatever its date]
notes …record every fire instead of waiting for rotation (40 dated items, newest 2026-12-01). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## bsi-de — BSI Germany — CERT-Bund WID [essential/active, essential, lookback 26 h, rss, rel A]
url https://wid.cert-bund.de/content/public/securityAdvisory/rss · recipe `bsi-rss --hours 48 --feed`, probed as `bsi-rss --hours 48 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 26 unseen in-window item(s), 1 already cited, 9 triaged and dropped by an earlier fire (`--items bsi-de` lists them)
  - 2026-12-31 [NEU] [mittel] QT: Schwachstelle ermöglicht Manipulation von Dateien und Offenlegung von Informationen (WID-SEC-2026-5622) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5622>
  - 2026-12-31 [NEU] [mittel] Siemens Ruggedcom ROS: Mehrere Schwachstellen (WID-SEC-2026-5627) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5627>
  - 2026-12-31 [NEU] [mittel] PJSIP: Mehrere Schwachstellen (WID-SEC-2026-5626) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5626>
  - 2026-12-31 [NEU] [niedrig] Linux Kernel: Schwachstelle ermöglicht Denial of Service (WID-SEC-2026-5625) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5625>
  - 2026-12-31 [NEU] [hoch] DrayTek Vigor AP (805, 905, und 962C): Mehrere Schwachstellen (WID-SEC-2026-5624) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5624>
  - 2026-12-31 [NEU] [hoch] Webmin: Mehrere Schwachstellen (WID-SEC-2026-5623) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5623>
  - 2026-12-31 [NEU] [kritisch] HCL BigFix Server Automation: Mehrere Schwachstellen (WID-SEC-2026-5621) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5621>
  - 2026-12-31 [NEU] [hoch] IBM FlashSystem und SAN Volume Controller: Mehrere Schwachstellen (WID-SEC-2026-5620) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5620>
  - 2026-12-31 [NEU] [UNGEPATCHT] [niedrig] Keycloak: Mehrere Schwachstellen (WID-SEC-2026-5619) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5619> [covered? keycloak → 2026-12-19/cve-2026-127227-red-hat-keycloak-external-identity-brokering (publisher not cited, dated after its last update)]
  - 2026-12-31 [NEU] [hoch] homebrew: Schwachstelle ermöglicht Manipulation von Dateien und Offenlegung von Informationen (WID-SEC-2026-5618) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5618>
  - 2026-12-31 [NEU] [mittel] SQLite: Mehrere Schwachstellen (WID-SEC-2026-5617) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5617>
  - 2026-12-31 [NEU] [mittel] DENX U-Boot: Schwachstelle ermöglicht Umgehen von Sicherheitsvorkehrungen (WID-SEC-2026-5616) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5616>
  - … 14 more: `python3 tools/plan_sweep.py <run-id> --items bsi-de`
notes …ortal URL>` reads a WID-SEC advisory through its CSAF (notes, products, CVEs, references, revision history) and caches it under the portal URL entries cite; `bsi-csaf <id>` caches the same text there.

## cert-eu — CERT-EU [essential/active, essential, lookback 26 h, api, rel A]
url https://cert.europa.eu/publications/security-advisories · feed https://cert.europa.eu/publications/security-advisories-rss
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-21

## cisa-advisories — CISA Cybersecurity Advisories [essential/active, essential, lookback 26 h, bridge, rel A]
url https://www.cisa.gov/news-events/cybersecurity-advisories · feed https://www.cisa.gov/cybersecurity-advisories/all.xml · recipe `cisa csaf-recent 10`
probe: new, 1 unseen in-window item(s), 2 already cited, 1 triaged and dropped by an earlier fire (`--items cisa-advisories` lists them)
  - 2026-12-31 CISA Adds One Known Exploited Vulnerability to Catalog <https://www.cisa.gov/news-events/alerts/2026/12/31/cisa-adds-one-known-exploited-vulnerability-catalog>
notes …02 it carries the 2026-11-30 agentic-framework alert and the KEV-addition alerts, so no separate alerts feed is needed. The direct read works again, and the probe swept it as quiet in the 13:25Z fire.

## cisa-kev — CISA Known Exploited Vulnerabilities Catalog [essential/active, essential, lookback 26 h, api, rel A]
url https://www.cisa.gov/known-exploited-vulnerabilities-catalog
notes ….08.18 and the four 2026-08-18 additions; the feed path works when every cisa.gov HTML path 403s. | 2026-09-30 (v4.18): KEV stays on `cisa-kev`, which reads in-container with no reader. CLAUDE.md now allows WebFetch on cisa.gov pages that have no structured recipe (news, alerts, directives), so the older 'Do NOT call WebFetch on cisa.gov' line applies to the KEV feed only. (2026-09-30T0634Z-audit)

## ncsc-ch-security-hub — NCSC Switzerland — Cyber Security Hub (CSH) / GovCERT.ch [essential/active, essential, lookback 26 h, api, rel A]
url https://security-hub.ncsc.admin.ch/#/dashboard · recipe `ncsc-csh recent 1 --json`, probed as `ncsc-csh recent 60 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 1 unseen in-window item(s), 2 already cited, 3 triaged and dropped by an earlier fire (`--items ncsc-ch-security-hub` lists them)
  - 2026-12-31 Important information for organisations running VIS WorkOne <https://security-hub.ncsc.admin.ch/#/posts/13450>
notes …nd `--feed` the dashboard listing in feed shape, which the planner probes (a revised post counts from its revision). Cited posts are living pages: the revision watch reads each through its API record.

## ncsc-uk — NCSC UK [essential/active, essential, lookback 26 h, bridge, rel A]
url https://www.ncsc.gov.uk/section/keep-up-to-date/reports-advisories · feed https://www.ncsc.gov.uk/api/1/services/v1/all-rss-feed.xml
probe: quiet, 0 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items ncsc-uk` lists them) — 1 in-window item(s), all already cited or triaged by an earlier fire

## fortinet-psirt — Fortinet FortiGuard PSIRT advisories [essential/active, essential, lookback 26 h, rss, rel A]
url https://fortiguard.fortinet.com/psirt · feed https://filestore.fortinet.com/fortiguard/rss/ir.xml
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-14

## msrc-update-guide — Microsoft Security Response Center, Security Update Guide [essential/active, essential, lookback 26 h, api, rel A]
url https://msrc.microsoft.com/update-guide · recipe `msrc recent 10`, probed as `msrc recent 60 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: quiet, 0 unseen in-window item(s), 5 triaged and dropped by an earlier fire (`--items msrc-update-guide` lists them) — 5 in-window item(s), all already cited or triaged by an earlier fire

## paloalto-psirt — Palo Alto Networks Security Advisories [essential/active, essential, lookback 26 h, rss, rel A]
url https://security.paloaltonetworks.com/ · feed https://security.paloaltonetworks.com/rss.xml
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-24

## watchtowr-intelligence — watchTowr Intel (Rapid Reaction bulletins and Vulnerability FAQ pages) [essential/active, essential, lookback 26 h, bridge, rel B]
url https://watchtowr.com/intelligence/ · feed https://watchtowr.com/feed/
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-17

## cert-pl — CERT Polska / NASK [standard/active, new, lookback 26 h, rss, rel A]
url https://cert.pl/en/news/ · feed https://cert.pl/en/rss.xml
probe: new, 3 unseen in-window item(s), 1 already cited, 3 triaged and dropped by an earlier fire (`--items cert-pl` lists them)
  - 2026-12-31 Working on CTI across borders <https://cert.pl/en/posts/2026/12/working-on-cti-accross-borders/>
  - 2026-12-28 Vulnerabilities in Invoice Ninja software <https://cert.pl/en/posts/2026/12/CVE-2026-153756/> [listed late: the feed did not hold it at the last fire, so it lies in your lookback, whatever its date]
  - 2026-12-28 Vulnerability in Wing FTP Server software <https://cert.pl/en/posts/2026/12/CVE-2026-149663/> [listed late: the feed did not hold it at the last fire, so it lies in your lookback, whatever its date]
notes … its window items were CVE disclosures in niche products. | 2026-12-25 2026-12-25 platform review: feed reads, but carries mostly CVE notices for Polish products. No entry since October 2026 cites it.

## esentire — eSentire (Threat Response Unit / TRU) [standard/active, new, lookback 26 h, rss, rel B]
url https://www.esentire.com/security-advisories · feed https://www.esentire.com/security-advisories/rss
probe: new, 1 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items esentire` lists them)
  - 2026-12-31 Foxit Application Secrets Used to Access Microsoft Cloud Environments <https://www.esentire.com/security-advisories/foxit-application-secrets-used-to-access-microsoft-cloud-environments>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## mysites-guru — mySites.guru (Joomla/WordPress fleet security) [standard/active, new, lookback 26 h, rss, rel B]
url https://mysites.guru/blog/ · feed https://mysites.guru/rss.xml
probe: new, 46 unseen in-window item(s), 3 already cited, 11 triaged and dropped by an earlier fire (`--items mysites-guru` lists them)
  - 2026-12-31 CRE8 Blog 7.2.0: Security Release for the EasyBlog Fork, Not StackIdeas EasyBlog <https://mysites.guru/blog/cre8-blog-7-2-0-easyblog-fork-security-release/>
  - 2026-12-31 Kunena 6.4.22 Stops the RSS Feed Showing Private Topics, and 7.1.4 Fixes Read-Only Mode <https://mysites.guru/blog/kunena-7-1-4-security-release/>
  - 2026-12-31 EasyBlog 6.0.22: Update Again, 6.0.21 May Still Miss the Security Fixes <https://mysites.guru/blog/easyblog-6-0-22-one-click-update-security-fix/>
  - 2026-12-28 Seven CVEs in JoomVideos for Joomla, Two Critical: Update It Now <https://mysites.guru/blog/joomvideos-6-1-9-security-release/> [listed late: the feed did not hold it at the last fire, so it lies in your lookback, whatever its date]
  - 2026-12-28 Phoca Cart 6.2.3 closes a redirect that could send your shoppers to a fake site <https://mysites.guru/blog/phoca-cart-6-2-3-open-redirect/> [listed late: the feed did not hold it at the last fire, so it lies in your lookback, whatever its date]
  - 2026-12-28 PHP 8.2 Ends This Week, but Twice as Many Joomla Sites Still Run PHP 7.4 <https://mysites.guru/blog/php-8-2-end-of-life-joomla/> [listed late: the feed did not hold it at the last fire, so it lies in your lookback, whatever its date]
  - 2026-12-28 2026: The Year Everything Changed for Joomla Security <https://mysites.guru/blog/joomla-security-2026-year-in-review/> [listed late: the feed did not hold it at the last fire, so it lies in your lookback, whatever its date]
  - 2026-12-28 SW JProjects 2.8.0 Fixes a Leak of Unpublished Joomla Downloads <https://mysites.guru/blog/sw-jprojects-2-8-0-security-release/> [listed late: the feed did not hold it at the last fire, so it lies in your lookback, whatever its date]
  - 2026-12-28 StackIdeas Ends Joomla 3 Support on 1 January 2027 <https://mysites.guru/blog/stackideas-ends-joomla-3-support/> [listed late: the feed did not hold it at the last fire, so it lies in your lookback, whatever its date]
  - 2026-12-28 Astroid 4.0.2 Stops Showing Articles in Restricted Categories to Logged-Out Visitors <https://mysites.guru/blog/astroid-framework-4-0-2-security-release/> [listed late: the feed did not hold it at the last fire, so it lies in your lookback, whatever its date]
  - 2026-12-28 Hello, Hallo, Bonjour: mySites.guru in German, Dutch and French <https://mysites.guru/blog/mysites-guru-in-german-dutch-and-french/> [listed late: the feed did not hold it at the last fire, so it lies in your lookback, whatever its date]
  - 2026-12-28 TZ Portfolio+ 2.7.7 and TZ Portfolio 5.1.2: Install, Then Finish the Setup Wizard <https://mysites.guru/blog/tz-portfolio-2-7-7-5-1-2-security-release/> [listed late: the feed did not hold it at the last fire, so it lies in your lookback, whatever its date]
  - … 34 more: `python3 tools/plan_sweep.py <run-id> --items mysites-guru`
notes …ed 2026-08-24). Do NOT re-pin to jina. | 2026-12-29 2026-12-29T0355Z-intel: the feed reads and is current; flagged irrelevant only because this week's titles carry one security term. No recipe change.

## pwn-ai — PWN.AI (Nigusu Kasahun) [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://pwn.ai/blog/ · recipe `sitemap https://pwn.ai/sitemap.xml --prefix https://pwn.ai/blog/`
probe: new, 6 unseen in-window item(s), 1 already cited, 2 triaged and dropped by an earlier fire (`--items pwn-ai` lists them) — an earlier fire's probe listed every unseen page: each lastmod moved on an old page, a revision or a re-save, so open one only where a revision would matter (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2027-01-01 pwnescape <https://pwn.ai/blog/pwnescape> [listed before: its lastmod moved, not a new post]
  - 2026-12-31 firecracker escape <https://pwn.ai/blog/firecracker-escape> [listed before: its lastmod moved, not a new post]
  - 2026-12-31 click2shell <https://pwn.ai/blog/click2shell> [listed before: its lastmod moved, not a new post]
  - 2026-12-31 chrome escape <https://pwn.ai/blog/chrome-escape> [listed before: its lastmod moved, not a new post]
  - 2026-12-31 kvmescape <https://pwn.ai/blog/kvmescape> [listed before: its lastmod moved, not a new post]
  - 2026-12-31 imagemagick from arbitrary file read to rce in every policy zeroday <https://pwn.ai/blog/imagemagick-from-arbitrary-file-read-to-rce-in-every-policy-zeroday> [listed before: its lastmod moved, not a new post]
notes …e health check reads it inside the container (extract+direct), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## sonatype — Sonatype (Software Supply Chain Research) [standard/active, new, lookback 26 h, rss, rel B]
url https://www.sonatype.com/blog · feed https://www.sonatype.com/blog/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-31 Software Composition Across Drone Dominance Production <https://www.sonatype.com/blog/software-composition-across-drone-dominance-production>
notes … rss_url pinned to https://www.sonatype.com/blog/rss.xml (fetch_method is rss but the feed lived only in the notes, so it never reached the research slice). (2026-09-29 operator-directed setup review)

## tenable-research — Tenable Research [standard/active, new, lookback 26 h, rss, rel B]
url https://www.tenable.com/blog · feed https://feeds.feedburner.com/tenable/qaXL
probe: new, 1 unseen in-window item(s)
  - 2026-12-30 glib*hit, ConfusedTCP, BunkerBuster and RootRelic: Frequently asked questions about four Linux vulnerabilities <https://www.tenable.com/blog/glibhit-confusedtcp-bunkerbuster-and-rootrelic-frequently-asked-questions-about-four-linux>
notes …with zero static post links, but the shell itself advertises the real feed: rss_url set to https://feeds.feedburner.com/tenable/qaXL (verified: 10 full-body dated items). fetch_method switched to rss.

## tp-link-omada-psirt — TP-Link / Omada Networks PSIRT [standard/candidate, new, lookback 26 h, bridge, rel A]
url https://support.omadanetworks.com/en/bulletin/?bulletinsResourceTypeIdList=1111 · recipe `enisa-euvd vendor TP-Link --days 7 --feed`, probed as `enisa-euvd vendor TP-Link --days 7 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 2 unseen in-window item(s), 2 triaged and dropped by an earlier fire (`--items tp-link-omada-psirt` lists them)
  - 2026-12-28 TP-Link Systems Inc.: TP-Link Systems Inc. Deco W8100 v1.6 · 1 CVE(s) CVE-2026-158422 · max 8.5 <https://www.tp-link.com/us/support/download/deco-w8100/#Firmware> [listed late: the feed did not hold it at the last fire, so it lies in your lookback, whatever its date]
  - 2026-12-28 TP-Link Systems Inc.: TP-Link Systems Inc. Deco X50-5G v1 · 1 CVE(s) CVE-2026-158185 · max 8.5 <https://www.tp-link.com/en/support/download/deco-x50-5g/v1/#Firmware> [listed late: the feed did not hold it at the last fire, so it lies in your lookback, whatever its date]
notes …days, one item per advisory they cite (health_cmd). EUVD carries a CNA's records within hours of the advisory and at any score, where the S1 EUVD window stops at 9.0. Read the advisory the item links.

## arista-security-advisories — Arista Networks Security Advisories (incl. VeloCloud Orchestrator) [standard/active, new, lookback 26 h, bridge, rel A]
url https://www.arista.com/en/support/advisories-notices/security-advisory · feed https://www.arista.com/en/support/advisories-notices/security-advisory-rss
probe: new, 3 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items arista-security-advisories` lists them)
  - 2026-12-31 Security Advisory 0245 <https://www.arista.com/en/support/advisories-notices/security-advisory/25465-security-advisory-0245>
  - 2026-12-29 Security Advisory 0243 <https://www.arista.com/en/support/advisories-notices/security-advisory/25463-security-advisory-0243> [listed late: the feed did not hold it at the last fire, so it lies in your lookback, whatever its date]
  - 2026-12-28 Security Advisory 0242 <https://www.arista.com/en/support/advisories-notices/security-advisory/25462-security-advisory-0242> [listed late: the feed did not hold it at the last fire, so it lies in your lookback, whatever its date]
notes …/data/SecurityAdvisories/CSAF/arista_networks_security_advisory_<n>_CSAF.json. | 2026-12-03 (platform review): the advisories RSS lists every Security Advisory dated, newest first. The probe reads it.

## safedep — SafeDep (open-source supply-chain research) [standard/active, new, lookback 26 h, rss, rel B]
url https://safedep.io/blog · feed https://safedep.io/rss.xml
probe: new, 2 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items safedep` lists them)
  - 2026-12-31 Four Waves in Eight Hours: A PyPI Wallet Stealer That Rewrote Itself After Each Takedown <https://safedep.io/blog/pypi-wallet-mcp-stealer-four-waves>
  - 2026-12-28 How Pull Requests Took Over oh-my-pi's AI Review Bot in an Authorized Test <https://safedep.io/blog/oh-my-pi-roboomp-memory> [listed late: the feed did not hold it at the last fire, so it lies in your lookback, whatever its date]
notes … `extract` reads each post. Candidate: promote to active after 3 contributing runs. | 2026-10-30 (2026-10-30T0255Z-intel): promoted to active, cited by published entries from at least 3 distinct runs.

## oss-security — oss-security mailing list (openwall.com) [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.openwall.com/lists/oss-security/ · feed https://seclists.org/rss/oss-sec.rss
probe: new, 15 unseen in-window item(s) · the feed reaches back only to 2026-12-31T04:35Z: read the listing for what the source published between the lookback start and then
  - 2026-12-31 Qt 5.9 to 6.12.1: TLS certificate check can be bypassed for IPv6 addresses <https://seclists.org/oss-sec/2026/q4/1425>
  - 2026-12-31 gst123 0.1.3 through 0.5.0: stack-based buffer overflow in HTTP playlist handling <https://seclists.org/oss-sec/2026/q4/1424>
  - 2026-12-31 Fwd: Security vulnerabilities fixed in WeeChat 4.10.7 <https://seclists.org/oss-sec/2026/q4/1423>
  - 2026-12-31 Cpanel-JSON-XS for Perl (23 CVEs) <https://seclists.org/oss-sec/2026/q4/1422> [covered? cpanel → 2026-12-04/acronis-backup-plugin-for-cpanel-whm-and-plesk-extension-cve (publisher not cited, dated after its last update)]
  - 2026-12-31 libnet for Perl (6 CVEs) <https://seclists.org/oss-sec/2026/q4/1421>
  - 2026-12-31 CVE-2026-162426: Data::Dig versions before 1.001 for Perl allow a step that names a package to call any loaded function or CORE builtin in dig and dig_m <https://seclists.org/oss-sec/2026/q4/1420>
  - 2026-12-31 Re: CVE-2026-162488: Time::Local versions before 1.37 for Perl return a wrong epoch for a valid date after a call with an out-of-range or fractional year poisons the day count cache <https://seclists.org/oss-sec/2026/q4/1419>
  - 2026-12-31 CVE-2026-162488: Time::Local versions before 1.37 for Perl return a wrong epoch for a valid date after a call with an out-of-range or fractional year poisons the day count cache <https://seclists.org/oss-sec/2026/q4/1418>
  - 2026-12-31 JSON::PP versions before 4.19 for Perl (7 CVEs) <https://seclists.org/oss-sec/2026/q4/1417>
  - 2026-12-31 [NotCVE-2026-0022] oFono 1.22 through 2.19 MBIM command_read_handler Heap-based Buffer Overflow Allows Code Execution via Malicious MBIM Device <https://seclists.org/oss-sec/2026/q4/1416>
  - 2026-12-31 Re: US Government advisory on cryptographic algorithms <https://seclists.org/oss-sec/2026/q4/1415>
  - 2026-12-31 US Government advisory on cryptographic algorithms <https://seclists.org/oss-sec/2026/q4/1414>
  - … 3 more: `python3 tools/plan_sweep.py <run-id> --items oss-security`
notes …s about a day or less, so the probe marks it partial when it falls short: read the openwall day index for the rest. Cite the openwall or seclists message URL. | 2026-12-03 (platform review): the month index https://www.openwall.com/lists/oss-security/<YYYY>/<MM>/ reads cleanly with extract and lists every post of the month (from the demoted duplicate openwall-oss-security, 2026-12-02T2049Z-intel).

## picus-security-blog — Picus Security Blog [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.picussecurity.com/resource/blog · recipe `sitemap https://www.picussecurity.com/sitemap.xml --prefix https://www.picussecurity.com/resource/blog/`
probe: new, 1 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items picus-security-blog` lists them) — 110 pages carry the lastmod 2026-12-28, a site-wide re-save rather than 110 new posts (170 listed by an earlier fire's probe and left out): take each post's date from the listing page before triaging (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-31 eu ai act what every security team should know <https://www.picussecurity.com/resource/blog/eu-ai-act-what-every-security-team-should-know> [listed late: the feed did not hold it at the last fire, so it lies in your lookback, whatever its date]
notes …urce` lists the posts. | 2026-12-02 (platform review, v4.40): health_cmd is a sitemap scoped to the publication path, so plan_sweep probes this feedless source and source_health reads the same listing

## github-blog-git — GitHub Blog (Git security announcements) [standard/active, new, lookback 26 h, bridge, rel A]
url https://github.blog/open-source/git/ · recipe `feed https://github.blog/open-source/git/feed/`
probe: new, 1 unseen in-window item(s), 2 triaged and dropped by an earlier fire (`--items github-blog-git` lists them)
  - 2026-12-28 Re-architecting GitHub’s DNS: Building a simpler, more resilient stack <https://blog.github.com/engineering/architecture-optimization/re-architecting-githubs-dns-building-a-simpler-more-resilient-stack/> [listed late: the feed did not hold it at the last fire, so it lies in your lookback, whatever its date]
notes … distinct runs (state digest promotion_due). | 2026-12-06 health_cmd: the category's WordPress feed reads cleanly and is dated. Prompted by the platform review of 2026-12-06 (unprobed active records).

## ubuntu-usn — Ubuntu Security Notices (Canonical) [standard/active, new, lookback 26 h, rss, rel A]
url https://ubuntu.com/security/notices · feed https://ubuntu.com/security/notices/rss.xml
probe: new, 5 unseen in-window item(s), 5 triaged and dropped by an earlier fire (`--items ubuntu-usn` lists them)
  - 2026-12-31 USN-9944-1: Linux kernel (Raspberry Pi) vulnerabilities <https://ubuntu.com/security/notices/USN-9944-1>
  - 2026-12-31 USN-9940-2: Linux kernel (Raspberry Pi) vulnerabilities <https://ubuntu.com/security/notices/USN-9940-2>
  - 2026-12-31 USN-9943-1: libbluray vulnerability <https://ubuntu.com/security/notices/USN-9943-1>
  - 2026-12-31 USN-9942-1: SoX vulnerabilities <https://ubuntu.com/security/notices/USN-9942-1>
  - 2026-12-31 USN-9941-1: libtirpc vulnerabilities <https://ubuntu.com/security/notices/USN-9941-1>
notes …y/CVE-<id> lists fixed builds per release and reads with `extract`. | 2026-11-24 intel fire (v4.25): promoted candidate to active: cited by 3 or more distinct runs (state digest sources.promotion_due)

## debian-security-tracker — Debian Security Tracker [standard/active, new, lookback 26 h, bridge, rel A]
url https://security-tracker.debian.org/tracker/ · feed https://www.debian.org/security/dsa · recipe `extract https://security-tracker.debian.org/tracker/CVE-2026-99362`
probe: new, 3 unseen in-window item(s), 7 triaged and dropped by an earlier fire (`--items debian-security-tracker` lists them)
  - 2026-12-28 DSA-6735-1 mariadb - security update <https://lists.debian.org/debian-security-announce/2026/msg00659.html> [listed late: the feed did not hold it at the last fire, so it lies in your lookback, whatever its date]
  - 2026-12-28 DSA-6734-1 condor - security update <https://lists.debian.org/debian-security-announce/2026/msg00658.html> [listed late: the feed did not hold it at the last fire, so it lies in your lookback, whatever its date]
  - 2026-12-27 DSA-6733-1 emacs - security update <https://lists.debian.org/debian-security-announce/2026/msg00657.html> [listed late: the feed did not hold it at the last fire, so it lies in your lookback, whatever its date]
notes …6-12-14 (S1): lists.debian.org and www.debian.org DSA pages answer extract with a proof-of-work challenge; extract security-tracker.debian.org/tracker/DSA-<n>-1 lists the DSA's CVEs and fixed version.

## field-effect — Field Effect (security intelligence blog) [standard/active, new, lookback 26 h, rss, rel B]
url https://fieldeffect.com/blog · feed https://fieldeffect.com/blog/rss.xml
probe: new, 3 unseen in-window item(s), 1 already cited, 2 triaged and dropped by an earlier fire (`--items field-effect` lists them)
  - 2026-12-31 Attacks on MSP vendors: Limiting the reach of a breach <https://fieldeffect.com/blog/attacks-on-msp-vendors-limiting-the-reach-of-a-breach>
  - 2026-12-27 Halo2Shell could compromise Windows servers <https://fieldeffect.com/blog/halo2shell-could-compromise-windows-servers> [listed late: the feed did not hold it at the last fire, so it lies in your lookback, whatever its date]
  - 2026-12-27 Rewst Classic US security incident <https://fieldeffect.com/blog/rewst-classic-us-security-incident> [listed late: the feed did not hold it at the last fire, so it lies in your lookback, whatever its date]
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

## msrc-blog — Microsoft Security Response Center (MSRC) [standard/active, rotation, lookback 74 h, bridge, rel A]
url https://www.microsoft.com/en-us/msrc/blog
notes …d 0 bytes in a probe when the jina key pool answered HTTP 402; retry after the pool is refilled or read posts with `extract`. | 2026-12-03 (platform review, v4.64): fetch_method webfetch -> bridge: the health check reads it inside the container (extract+direct), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## seppmail-status — SEPPmail status page (seppmail.statuspal.eu) [standard/candidate, rotation, lookback 74 h, bridge, rel A]
url https://seppmail.statuspal.eu/
notes …Added 2026-12-25T0355Z-intel: first-hand incident notices from the Swiss mail-gateway vendor (GINA attacks of 2026-12-23 published here before any advisory); reads with extract.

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

## halo-status — Halo Service Solutions (status.haloservicesolutions.com) [standard/candidate, rotation, lookback 26 h, bridge, rel A]
url https://status.haloservicesolutions.com/
notes …Added 2026-12-28T0355Z-intel: the vendor's primary incident notices for HaloPSA (used by MSPs); reads with fetch_source.py extract on the incident URL.

## hivepro-threat-advisories — Hive Pro (threat advisories) [standard/candidate, rotation, lookback 26 h, bridge, rel C]
url https://www.hivepro.com/threat-advisory/
notes …Added 2026-12-16T0355Z-intel: origin of the 2026-12-10 first-hand account of AI-assisted exploitation of vCenter CVE-2026-123903 (SSO directory dump, STS key theft) that the CISA KEV addition of 2026-12-15 corroborated, found only through the S1 ledger. The listing and article pages read cleanly with `extract`; no feed probed.

## horizon3-ai — Horizon3.ai (Attack Research / NodeZero) [standard/active, rotation, lookback 26 h, webfetch, rel B, health webfetch-only: read it with `WebFetch`]
url https://horizon3.ai/attack-research/ · feed https://horizon3.ai/feed/
probe: failed — feed unreadable: direct=(upstream HTTP 403), the reader was not tried (--no-jina)
  the host refuses or stalls this container: read the listing with `WebFetch` (the record's fetch method, outbound-links template), and each post with `extract` first
notes …s and spot CVE ids. | 2026-12-20 2026-12-20 audit: WebFetch with the outbound-links template read the attack-research listing: items dated 2026-12-09 to 2026-12-14 (IIS CVE-2026-105519, NemesIIS, Cacti H3-2026-0093, WP Rocket, Jira, vCenter, Oracle EBS), current and on topic; every CVE among them is covered. | 2026-12-27 audit: read once with WebFetch, listing current, newest 2026-12-21, on topic.

## karimi-honeypot-data — Adel Karimi (Perplexity), honeypot-data reports [standard/active, rotation, lookback 26 h, bridge, rel B]
url https://github.com/0x4D31/honeypot-data/tree/main/reports/php2shell · feed https://github.com/0x4D31/honeypot-data/commits/main.atom · recipe `url --direct https://api.github.com/repos/0x4D31/honeypot-data/commits?path=reports&per_page=3`
probe: stale-feed — 2026-10-26
notes …t` of the GitHub blob page (which falls through to the empty jina reader pool and reports needs-content-fix) to the dated commits API `url --direct 'https://api.github.com/repos/0x4D31/honeypot-data/commits?path=reports&per_page=3'`, which reads with no credit (newest commit 2026-10-26). | 2026-12-03 (platform review): the repository's commit Atom feed dates every report added. The probe reads it.

# Revised advisories behind covered entries — 26 changed of 431 watched (6 seeded, 13 unreadable, 386 unchanged)

Each page below is cited by every entry named under it and changed since the fire named read it. An entry that cites a page is named whatever its age, so check each named entry on its own: one may already carry the change while an older one still states the opposite. The dedup lookup prints an older one as a single STORE line, so read its file `entries/<entry-id>.md`. The fresh read is in this run's cache: `fetch_source.py --run <run-id> --grep '<term>' cached <URL>` prints its matching passages without a download (for a page shown `read as` a twin, pass the twin URL). Triage each on its added lines first: return an `update-of:<entry-id>` item only when the change moves what a defender does (exploitation status or attribution, a fixed version or its date added or replaced, a product or version moved into or out of the affected list, severity, a workaround withdrawn), after checking the entry does not already carry it, and name the revision as the page prints it. A line marked `!` is the publisher's own revision note, a dated note saying what the revision added or a row moving products or fixes: a clause resting on what it added names that revision and its date, and it is never churn until you have checked every product and version it names against the entry's wording. A page whose added lines name a product, a fixed build or an upgrade target is dropped only with its own reason (the 2026-12-18 and 12-19 fires dropped Cisco ASA v1.1, Siemens SSA-810379 V1.2 and a Barracuda revision in a lumped list, and each had added a product, a configuration or a changed fix the entries lacked): name the line you checked and where the entry already says it. A fix counts as already in the entry only when the entry carries its condition too (a paid subscription, an edition, a branch, a configuration), not only the fixed version. Navigation, styling and re-dated boilerplate are dropped. Removed lines are counted, never stored (a snapshot keeps line hashes only, so no file holds the old text): compare the added lines with the entry's own wording, and `--grep` the cached page for the rest (`fetch_source.py --run <run-id> --grep '<regex>' cached <URL>`). Record the outcome in one source_ledger row `{ id: revision-watch, attempted: true, in_horizon_items: <changed>, returned: <items>, note: "<host>: <one-word reason>; …" }`.

## https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/blob/main/2026-12-22-CVE-2026-128050-in-the-wild-exploitation.txt
entries 2026-12-23/cve-2026-128050-mirth-connect-bridgelink-default-admin · +26/−108 lines since 2026-12-23T0355Z-intel (2026-12-23)
  + - https://www.cve.org/CVERecord?id=CVE-2026-128050
  + - We observed in-the-wild exploitation of CVE-2026-128050 (CVSS 9.8, CISA ICSMA-26-335-01) on 2026-12-02 at 08:54 UTC, less than 13 hours after public disclosure on 2026-12-01.
  + - CVE-2026-128050 stems from default credentials enabling remote script execution in NextGen Healthcare Mirth Connect (<4.7.0), Innovar BridgeLink (<26.3.1), and Open Integration Engine (<=4.6.0).
  + - Post-exploitation activity spawned shell commands directly from the Mirth Connect service (mcservice.exe) to read mirth[.]properties and harvest SSH keys, cloud credentials (AKIA), PowerShell history, and LLM API keys.
  + - The compromised service subsequently attempted outbound connections to a Monero cryptomining pool (auto.c3pool[.]org) and an active opportunistic exploitation server (177.4.12[.]11:8943).
  + - At the time of observation, CVE-2026-128050 had no public proof-of-concept exploit or KEV listing, demonstrating rapid weaponization of newly disclosed integration-engine flaws.
  + - 2026-12-02 08:54:20 UTC: mcservice.exe spawned cmd.exe running the exploit-verification command: echo CVE-2026-128050-OK; whoami; hostname (repeated at 08:59:00 UTC).
  + - 2026-12-03 09:46–09:50 UTC: Attacker searched the host for .ssh, .aws, PowerShell history, AWS keys (AKIA), and AI service API keys.
  + … 18 more added lines (read the cached page)

## https://github.com/jburgess-r7/zimbra-vulnerability-tracker/blob/main/vulnerabilities/CVE-2026-50054.md
entries 2026-12-02/zimbra-collaboration-suite-rapid7-pocs-for-nine-flaws · +37/−30 lines since 2026-12-18T0355Z-intel (2026-12-18)
  + cve: CVE-2026-50054
  + severity: "High (Rapid7)"
  + cvss_v3_1: "8.1 CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:H/A:N"
  + cna_cvss_v3_1: "7.1 CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:L/A:N"
  + confirmed_vulnerable: ZCS 10.1.16 on Ubuntu 22.04
  + affected_versions: ZCS 10.1.16 through 10.1.19; introduced release unknown
  + fixed_versions: ZCS 10.1.20
  + # CVE-2026-50054: Unrestricted loginAs Delegation via GrantRightsRequest
  + … 29 more added lines (read the cached page)

## https://github.com/jburgess-r7/zimbra-vulnerability-tracker/blob/main/vulnerabilities/CVE-2026-93627.md
entries 2026-12-02/zimbra-collaboration-suite-rapid7-pocs-for-nine-flaws · +32/−24 lines since 2026-12-17T0355Z-intel (2026-12-17)
  + cve: CVE-2026-93627
  + severity: "Medium (Rapid7)"
  + cvss_v3_1: "5.3 CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:L/A:N"
  + confirmed_vulnerable: ZCS 10.1.16, 10.1.21 and 10.1.22 on Ubuntu 22.04
  + affected_versions: ZCS 10.1.16 and 10.1.21 through 10.1.22; complete range and introduced release unknown
  + fixed_versions: No fixed release has been published
  + # CVE-2026-93627: Email-Triggered Meeting Cancellation and Modification via iCalendar Forgery
  + ## Exploitation
  + … 24 more added lines (read the cached page)

## https://github.com/jburgess-r7/zimbra-vulnerability-tracker/blob/main/vulnerabilities/CVE-2026-93628.md
entries 2026-12-02/zimbra-collaboration-suite-rapid7-pocs-for-nine-flaws · +30/−23 lines since 2026-12-17T0355Z-intel (2026-12-17)
  + cve: CVE-2026-93628
  + severity: "Medium (Rapid7)"
  + cvss_v3_1: "5.3 CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:L/A:N"
  + confirmed_vulnerable: ZCS 10.1.16, 10.1.21 and 10.1.22 on Ubuntu 22.04
  + affected_versions: ZCS 10.1.16 and 10.1.21 through 10.1.22; complete range and introduced release unknown
  + fixed_versions: No fixed release has been published
  + # CVE-2026-93628: RSVP Status Forgery via iCalendar REPLY Null Sender
  + ## Exploitation
  + … 22 more added lines (read the cached page)

## https://github.com/jburgess-r7/zimbra-vulnerability-tracker/blob/main/vulnerabilities/CVE-2026-93629.md
entries 2026-12-02/zimbra-collaboration-suite-rapid7-pocs-for-nine-flaws · +28/−24 lines since 2026-12-17T0355Z-intel (2026-12-17)
  + cve: CVE-2026-93629
  + severity: "Medium (Rapid7)"
  + cvss_v3_1: "5.3 CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:L/A:N"
  + confirmed_vulnerable: ZCS 10.1.16, 10.1.21 and 10.1.22 on Ubuntu 22.04
  + affected_versions: ZCS 10.1.16 and 10.1.21 through 10.1.22; complete range and introduced release unknown
  + fixed_versions: No fixed release has been published
  + # CVE-2026-93629: Phantom Meeting Injection via iCalendar Organizer Spoofing
  + ## Exploitation
  + … 20 more added lines (read the cached page)

## https://github.com/jburgess-r7/zimbra-vulnerability-tracker/blob/main/vulnerabilities/CVE-2026-93643.md
entries 2026-12-04/zimbra-onlyoffice-document-service-cve-2026-93643-and-cve · +36/−27 lines since 2026-12-18T0355Z-intel (2026-12-18)
  + cve: CVE-2026-93643
  + severity: "Critical (Rapid7)"
  + cna_cvss_v3_1: "9.8 CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H"
  + confirmed_vulnerable: ZCS 10.1.16 and 10.1.20 Network Edition; vendor-upgraded 10.1.22 and 10.1.23 with a zimbra-writable converter directory; OnlyOffice 7.2.1 build 0; x86-64
  + affected_versions: ZCS 10.1.16 through 10.1.23; the demonstrated loader route on 10.1.21 through 10.1.23 requires writable converter files, which extended permission repair can restore
  + fixed_versions: No complete confirmed fix
  + # CVE-2026-93643: OnlyOffice Guest `/downloadas` Unsigned Save Fields Enable Arbitrary-Write RCE
  + ## Exploitation
  + … 28 more added lines (read the cached page)

## https://github.com/jburgess-r7/zimbra-vulnerability-tracker/blob/main/vulnerabilities/CVE-2026-93646.md
entries 2026-12-04/zimbra-onlyoffice-document-service-cve-2026-93643-and-cve · +36/−27 lines since 2026-12-18T0355Z-intel (2026-12-18)
  + cve: CVE-2026-93646
  + severity: "Critical (Rapid7)"
  + cvss_v3_1: "9.8 CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H"
  + confirmed_vulnerable: ZCS 10.1.16 and 10.1.20 Network Edition; OnlyOffice 7.2.1 build 0; x86-64
  + affected_versions: ZCS 10.1.16 through 10.1.20 when OnlyOffice/Document Editing is enabled; exact introduced release unknown
  + fixed_versions: ZCS 10.1.21 for the public `/zdocument` route
  + # CVE-2026-93646: Editor JWT Accepted by OnlyOffice DocBuilder Enables NativeZip RCE
  + ### The public DocBuilder handler accepts the attacker's script
  + … 28 more added lines (read the cached page)

## https://github.com/mandiant/Vulnerability-Disclosures/blob/master/2026/MNDT-2026-0048.md
entries 2026-11-19/idunno-anticsrf-cve-2026-131914-exploited-no-patch-w3wp-rce · +20/−13 lines since 2026-12-18T0355Z-intel (2026-12-18)
  + ## Exploitability
  + ## CVSS Metrics
  + - [cve.org CVE-2026-131914](https://www.cve.org/CVERecord?id=CVE-2026-131914)
  + # MNDT-2026-0048
  + ## Description
  + ## Impact
  + ## CVE ID
  + ## Common Weakness Enumeration
  + … 12 more added lines (read the cached page)

## https://github.com/mandiant/Vulnerability-Disclosures/blob/master/2026/MNDT-2026-0059.md
entries 2026-12-17/cve-2026-151754-barracuda-email-security-gateway · +6/−8 lines since 2026-12-22T0355Z-intel (2026-12-22)
  + - [Barracuda Security Advisory](https://trust.barracuda.com/security/cve-2026-151754)
  + - [CVE.org CVE-2026-151754](https://www.cve.org/CVERecord?id=CVE-2026-151754)
  + # MNDT-2026-0059
  + ## Description
  + - 2026-12-16: Mandiant advisory published
  + ## References

## https://github.com/vmware/vcf-security-and-compliance-guidelines/blob/main/security-advisories/vmsa-2026-0011/README.md
entries 2026-11-25/vmsa-2026-0011-vcenter-bypass-esx-io-filter-rce, 2026-11-20/vmware-vcenter-cve-2026-123890-auth-bypass-exploited-gtig · +59/−10 lines since 2026-12-18T0355Z-intel (2026-12-18)
  + ## Current Update
  + ## Next Expected Update
  + ### 5. What is the severity of the vulnerabilities?
  + ### 7. Is CVE-2026-123903 related to CVE-2026-123890 from VMSA-2026-0009?
  + ### 12. Do I have to update VMware vCenter?
  + ### 13. Do I have to update VMware ESX?
  + ### 14. Do I have to update the vSAN Witness Appliance?
  + ### 15. Do I have to update VMware Workstation or VMware Fusion?
  + … 51 more added lines (read the cached page)

## https://grafana.com/security/security-advisories/cve-2026-142621
entries 2026-12-23/cve-2026-142621-grafana-sql-expressions-memory-corruption · +2/−5 lines since 2026-12-28T0355Z-intel (2026-12-28)
  + url: https://grafana.com/security/security-advisories/cve-2026-142621
  + title: RCE in SQL Expressions via Memory Corruption

## https://previdian.com/CVE-2026-110355
entries 2026-12-28/cve-2026-110355-imperia-cms-unauthenticated-server-side · +7/−7 lines since 2026-12-31T0355Z-intel (2026-12-31)
  + Updated 01 Jan 2027
  + CVE-2026-110355 exploitation attempts over the last 35 days
  + Yes. Previdian sensors have observed 19 exploitation attempts, 9 unique attacker IPs, and 6 countries targeting CVE-2026-110355. First observed Nov 29, 2026; last observed Dec 31, 2026. Confidence is confirmed.
  + 19
  + 1 Jan
  + 17
  + "sensor_telemetry": { "attempts": 19, "sensors": 9 }

## https://previdian.com/CVE-2026-120706
entries 2026-12-31/cve-2026-120706-geoserver-wps-file-read-and-ssrf-sees · +2/−2 lines since 2026-12-31T0355Z-intel (2026-12-31)
  + Updated 01 Jan 2027
  + 1 Jan

## https://previdian.com/CVE-2026-145705
entries 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · +3/−3 lines since 2026-12-31T0355Z-intel (2026-12-31)
  + Updated 01 Jan 2027
  + CVE-2026-145705 exploitation attempts over the last 24 days
  + 1 Jan

## https://previdian.com/CVE-2026-155121
entries 2026-12-04/mitel-misa-2026-0015-micollab-and-mivb-svi-vulnerabilities · +3/−3 lines since 2026-12-31T0355Z-intel (2026-12-31)
  + Updated 01 Jan 2027
  + CVE-2026-155121 exploitation attempts over the last 10 days
  + 1 Jan

## https://previdian.com/CVE-2026-94182
entries 2026-12-27/cve-2026-94182-papercut-ng-mf-weak-authentication · +36/−24 lines since 2026-12-31T0355Z-intel (2026-12-31)
  + Updated 01 Jan 2027
  + CVE-2026-94182 exploitation attempts over the last 16 days
  + Yes. Previdian sensors have observed 472 exploitation attempts, 47 unique attacker IPs, and 21 countries targeting CVE-2026-94182. First observed Dec 18, 2026; last observed Jan 01, 2027. Listed in CISA KEV. Also reporte
  + U.S. Cybersecurity and Infrastructure Security Agency (CISA) adds Trellix, PaperCut, and VMware vCenter flaws to its Known Exploited Vulnerabilities catalog. The U.S. Cybersecurity and Infrastructure Security Agency (CIS
  + U.S. Cybersecurity and Infrastructure Security Agency (CISA) adds Trellix, PaperCut, and VMware vCenter flaws to its Known Exploited Vulnerabilities catalog. The U.S. Cybersecurity and Infrastructure Security Agency (CIS
  + Ravie LakshmananDec 31, 2026Cyber Attacks / Enterprise Security The U.S. Cybersecurity and Infrastructure Security Agency (CISA) on Wednesday added eight security flaws impacting Trellix HX Console, Broadcom VMware vCent
  + 1. 16:20 UTC ### KEV confirmed by Security Affairs Exploitation attempts reported by an external source
  + 2. 09:32 UTC ### KEV confirmed by The Hacker News Exploitation attempts reported by an external source
  + … 28 more added lines (read the cached page)

## https://security-tracker.debian.org/tracker/CVE-2026-99362
entries 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root · +1/−1 lines since 2026-12-31T0355Z-intel (2026-12-31)
  + | | bookworm (security) | 6.1.197-1 | fixed |

## https://security.hitachivantara.com/api/v1/security-advisories/29294
entries 2026-12-29/cve-2026-160357-hitachi-content-platform · +42/−39 lines since 2026-12-29T0355Z-intel (2026-12-29)
  + "actions_to_be_taken": "Permanent fix: Planned for release 10.1.2 (release date to be confirmed).\nHot Fix: The hotfix versions, 9.7.3 and 10.1.1 HF1, are targeted for January 11.\nMitigation: Disable the metadata query 
  + "relation": "affected",
  + "text": "A critical security vulnerability affecting Hitachi Content Platform (HCP) has been identified and assigned CVE-2026-160357. The vulnerability could allow an unauthenticated remote attacker with network access t
  + "The issue involves the HCP Metadata Query (MQE Search) interface. The vulnerability results from the combined exploitation of HCP's authentication handling and XML processing, which could allow an unauthenticated remote
  + "Successful exploitation could allow an attacker to execute operating system commands, access sensitive information, gather system and network information, and maintain persistent access to the affected node.",
  + "text": "Permanent fix: Planned for release 10.1.2 (release date to be confirmed).\nHot Fix: The hotfix versions, 9.7.3 and 10.1.1 HF1, are targeted for January 11.\nMitigation: Disable the metadata query API (recommende
  + "Permanent fix: Planned for release 10.1.2 (release date to be confirmed).",
  + "Hot Fix: The hotfix versions, 9.7.3 and 10.1.1 HF1, are targeted for January 11.",
  + … 34 more added lines (read the cached page)

## https://status.haloservicesolutions.com/pages/incident/63ef45da7ee94905308a1a4a/6b318584f2a4d403d2308306
entries 2026-12-28/halopsa-halo2shell-public-exploit-chain-for-unauthenticated · +1/−0 lines since 2026-12-31T0355Z-intel (2026-12-31)
  + Update: We are aware of a Lupovis blog post circulating describing automated probing of one hosted instance on 2 to 4 December. The customer reported this to us at the time. It created test tickets through anonymous tick

## https://ubuntu.com/security/CVE-2026-145930
entries 2026-12-17/dirty-wrap-cve-2026-145930-linux-ktls-page-cache-write-gives · +24/−5 lines since 2026-12-31T0355Z-intel (2026-12-31)
  + Last updated 31 December 2026
  + | | 22.04 LTS jammy | Vulnerable work in progress in 5.15.0-220.230 |
  + | | 20.04 LTS focal | Vulnerable work in progress in 5.15.0-220.230\~20.04.1 |
  + | | 22.04 LTS jammy | Vulnerable work in progress in 6.8.0-166.166\~22.04.1 |
  + | | 24.04 LTS noble | Vulnerable work in progress in 6.8.0-1077.83 |
  + | | 24.04 LTS noble | Vulnerable work in progress in 6.8.0-1079.88 |
  + | | 24.04 LTS noble (FIPS-140 certified package with security fixes. Available with Ubuntu Pro) | Vulnerable work in progress in 6.8.0-1083.90+fips1 |
  + | | 24.04 LTS noble | Vulnerable work in progress in 6.8.0-1083.90 |
  + … 16 more added lines (read the cached page)

## https://ubuntu.com/security/CVE-2026-99362
entries 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root · +8/−5 lines since 2026-12-31T0355Z-intel (2026-12-31)
  + Last updated 31 December 2026
  + | | 24.04 LTS noble | Vulnerable work in progress in 7.0.0-1029.31\~24.04.2 |
  + | | 26.04 LTS resolute | Fixed in 7.0.0-1028.28 |
  + | | 22.04 LTS jammy | Fixed in 5.15.0-1118.121 |
  + | 24.04 LTS noble | Vulnerable work in progress in 7.0.0-1029.31~24.04.2 |
  + - [USN-9940-2](https://usn.ubuntu.com/USN-9940-2)
  + - 31 December 2026
  + - [USN-9944-1](https://usn.ubuntu.com/USN-9944-1)

## https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5387 (read as https://wid.cert-bund.de/.well-known/csaf/white/2026/wid-sec-w-2026-5387.json)
entries 2026-12-20/cve-2026-125632-samba-anonymous-svcctl-memory-disclosure · +7/−3 lines since 2026-12-31T0355Z-intel (2026-12-31)
  + "summary": "SUSE Security Update SUSE-SU-2026:6305-1 vom 2026-12-31",
  + "url": "https://lists.suse.com/pipermail/sle-security-updates/2026-December/032660.html"
  + "current_release_date": "2026-12-30T23:00:00.000+00:00",
  + "date": "2026-12-31T10:30:56.706+00:00",
  + "date": "2026-12-30T23:00:00.000+00:00",
  + "number": "7",
  + "version": "7"

## https://www.stepsecurity.io/blog/bytedance-ui-tars-cve-2026-81735-filesystem-server-escape
entries 2026-12-31/cve-2026-81735-ui-tars-mcp-servers-open-to-the-network · +23/−6 lines since 2026-12-31T0355Z-intel (2026-12-31)
  + ### Downloads of affected versions
  + npm counts downloads by version. From December 23 to 29, the seven days before the fix, most downloads of both servers were versions with the network flaw. Every download of the filesystem server was a version with the p
  + The network flaw column covers 1.2.0 through 1.2.29, including prereleases. Each of those versions pins a release of `mcp-http-server` that listens on every interface by default. About 45% of the downloads in the table c
  + ### Find the affected npm packages
  + Every version of the filesystem server needs to be replaced. For `mcp-http-server`, versions 1.2.0 through 1.2.4 have the vulnerable default. Check both pages again after the change to confirm that no affected copies are
  + StepSecurity Dev Machine Guard shows which machines have the affected packages and which AI tools are configured to run them.
  + title: "ByteDance MCP Filesystem Server: Symlinks in a Cloned Git Repo Expose SSH Keys and .zshrc"
  + | Package | Downloads | With the network flaw | With the path flaws |
  + … 15 more added lines (read the cached page)

## https://api-www.codesys.com/fileadmin/user_upload/CODESYS_Group/Ecosystem/Up-to-Date/Security/Security-Advisories/Advisory2026-17_RTS-300.pdf
entries 2026-12-01/codesys-control-cve-2026-127148-unauth-rce-online-protocol · +0/−11 lines since 2026-12-27T1406Z-audit (2026-12-27) · no signal words

## https://customercare.evidian.com/page/q009697
entries 2026-12-23/cve-2026-146670-evidian-web-access-manager-unauthenticated · +1/−1 lines since 2026-12-31T0355Z-intel (2026-12-31) · no signal words
  + <meta name="csrf-token" content="WArluwdG-o6_gXfy2chYkX5Uofu2ZphqAS6Y">

## https://www.cert.cyber.gouv.fr/alerte/CERTFR-2026-ALE-025/
entries 2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing · +9/−1 lines since 2026-12-31T0355Z-intel (2026-12-31) · no signal words
  + **\[Mise à jour du 31 décembre 2026\]**
  + L'éditeur a effectué plusieurs mises à jour de son avis, notamment pour indiquer que :
  + - la branche 24, pourtant encore activement maintenue, ne recevra pas de correctif pour les vulnérabilités citées à cause d'incompatibilités dans des bibliothèques tierces ;
  + - un nouvel indicateur de compromission a été ajouté (cf. section Recherches de compromission) ;
  + - la Foire Aux Questions a été complétée.
  + L'éditeur recommande de vérifier la présence de nouvelles machines, avec des noms aléatoires, de la forme de `device\devxtfuzd` qui s'afficherait comme “Development/Beta Generic Device”.
  + De plus, il serait possible de voir un message indiquant que la limite de machines a été atteinte, mais cet indicateur n'est pas encore pleinement qualifié.
  + - Présence de fichiers de greffon non installés par l'équipe dans le répertoire `[install dir]/server/lib-ext/` ;
  + … 1 more added lines (read the cached page)

Unreadable this fire (the snapshot keeps the last good read; open one by hand only when its entry's exploitation or fix status rests on it): https://activemq.apache.org/security-advisories.data/CVE-2026-149112-announcement.txt (fetch_source: all transports failed for https://activemq.apache.org/security-advisories.data/CVE-2026-149112-announcement.txt: direct=(); trafilatura=(no readab); https://activemq.apache.org/security-advisories.data/CVE-2026-149118-announcement.txt (fetch_source: all transports failed for https://activemq.apache.org/security-advisories.data/CVE-2026-149118-announcement.txt: direct=(); trafilatura=(no readab); https://activemq.apache.org/security-advisories.data/CVE-2026-154292-announcement.txt (fetch_source: all transports failed for https://activemq.apache.org/security-advisories.data/CVE-2026-154292-announcement.txt: direct=(); trafilatura=(no readab); https://status.n-able.com/2026/11/10/n-central-2026-4-hf2-release-notes/ (fetch_source: all transports failed for https://status.n-able.com/2026/11/10/n-central-2026-4-hf2-release-notes/: direct=(direct HTTP 403, 1863 B); trafilatura=); https://status.n-able.com/2026/11/16/n-central-2026-4-hf3-release-notes/ (fetch_source: all transports failed for https://status.n-able.com/2026/11/16/n-central-2026-4-hf3-release-notes/: direct=(direct HTTP 403, 1863 B); trafilatura=); https://status.n-able.com/2026/12/14/n-central-2026-4-2-release-notes/ (fetch_source: all transports failed for https://status.n-able.com/2026/12/14/n-central-2026-4-2-release-notes/: direct=(direct HTTP 403, 1863 B); trafilatura=(n); https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39626 (fetch_source: all transports failed for https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39626: direct=); https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/ (fetch_source: all transports failed for https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/: direct); https://www.drupal.org/psa-2026-12-21 (fetch_source: all transports failed for https://www.drupal.org/psa-2026-12-21: direct=(direct HTTP 429, 0 B); trafilatura=(no readable body); jina=(reader proxy); https://www.drupal.org/sa-core-2026-020 (fetch_source: all transports failed for https://www.drupal.org/sa-core-2026-020: direct=(direct HTTP 429, 0 B); trafilatura=(no readable body); jina=(reader pro); … 3 more

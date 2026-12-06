# Your mission (S1)

Which vulnerabilities entered *confirmed* in-the-wild exploitation in-window? Which new flaws carry the imminent-exploitation profile (pre-auth, internet-exposed class, public PoC, scanning)? For every scheduled multi-product release in the window (Patch Tuesday, Oracle, SAP, Adobe, Fortinet, Ivanti, Cisco bundles, a CERT's multi-product bundle), which CVEs are exploited, publicly disclosed, or pre-auth network-reachable at CVSS ≥ 9.0? Each returns as an item or with a one-line drop reason, read from the vendor's own structured table (risk matrix, CSAF, update guide). Did a vendor or CERT revise an advisory a recent entry cites (replaced hotfix, new exploitation status, incomplete fix)? The revision watch at the end of your slice answers it mechanically: every cited advisory that changed since an earlier fire read it, with the lines the publisher added. Each one that moves what a defender does is an `update-of` item. Watchlisted products (the definition's § Organization watchlist duties). Shape: exploitation ground truth first (KEV, EUVD), then advisories and exploit research. Every candidate CVE pivots to the vendor advisory for component, prerequisites, affected and fixed versions, exploitation status with the named cluster, and passages.

# Slice S1 — 29 records (window 26 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row).

## advisories-ncsc-nl — NCSC-NL — Security Advisories [essential/active, essential, lookback 26 h, rss, rel A]
url https://advisories.ncsc.nl/rss/advisories
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-04

## anssi-fr — ANSSI / CERT-FR [essential/active, essential, lookback 26 h, api, rel A]
url https://www.cert.ssi.gouv.fr/ · feed https://www.cert.ssi.gouv.fr/feed/
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-04

## bsi-de — BSI Germany — CERT-Bund WID [essential/active, essential, lookback 26 h, rss, rel A]
url https://wid.cert-bund.de/content/public/securityAdvisory/rss · recipe `bsi-rss --hours 48 --feed`
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-04

## cert-eu — CERT-EU [essential/active, essential, lookback 26 h, api, rel A]
url https://cert.europa.eu/publications/security-advisories · feed https://cert.europa.eu/publications/security-advisories-rss
probe: quiet, 0 unseen in-window item(s) — newest item 2026-11-18

## cert-pl — CERT Polska / NASK [essential/active, essential, lookback 26 h, rss, rel A]
url https://cert.pl/en/news/ · feed https://cert.pl/en/rss.xml
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-04

## cisa-advisories — CISA Cybersecurity Advisories [essential/active, essential, lookback 26 h, bridge, rel A]
url https://www.cisa.gov/news-events/cybersecurity-advisories · feed https://www.cisa.gov/cybersecurity-advisories/all.xml · recipe `cisa csaf-recent 10`
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-04

## cisa-kev — CISA Known Exploited Vulnerabilities Catalog [essential/active, essential, lookback 26 h, api, rel A]
url https://www.cisa.gov/known-exploited-vulnerabilities-catalog
notes ….08.18 and the four 2026-08-18 additions; the feed path works when every cisa.gov HTML path 403s. | 2026-09-30 (v4.18): KEV stays on `cisa-kev`, which reads in-container with no reader. CLAUDE.md now allows WebFetch on cisa.gov pages that have no structured recipe (news, alerts, directives), so the older 'Do NOT call WebFetch on cisa.gov' line applies to the KEV feed only. (2026-09-30T0634Z-audit)

## enisa-euvd — ENISA EU Vulnerability Database (EUVD) [essential/active, essential, lookback 26 h, api, rel A]
url https://euvd.enisa.europa.eu/ · recipe `enisa-euvd window --hours 48`
notes …ads the window itself with `fetch_source.py enisa-euvd window --hours <window>` (the search API paged, every record at 9.0+ published in the window plus the exploited listing's updates, compact rows) and closes slice.S1.md with it, CVEs already in cves_seen folded. The `recent` listings return eight rows each and are a spot check only. Drill a row through the vendor advisory its record references.

## ncsc-ch-security-hub — NCSC Switzerland — Cyber Security Hub (CSH) / GovCERT.ch [essential/active, essential, lookback 26 h, api, rel A]
url https://security-hub.ncsc.admin.ch/#/dashboard · recipe `ncsc-csh recent 1 --json`
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-04

## ncsc-uk — NCSC UK [essential/active, essential, lookback 26 h, bridge, rel A]
url https://www.ncsc.gov.uk/section/keep-up-to-date/reports-advisories · feed https://www.ncsc.gov.uk/api/1/services/v1/all-rss-feed.xml
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-03

## watchtowr — watchTowr Labs [essential/active, essential, lookback 26 h, rss, rel B]
url https://labs.watchtowr.com/ · feed https://labs.watchtowr.com/rss/
probe: quiet, 0 unseen in-window item(s) — newest item 2026-11-05

## fortinet-psirt — Fortinet FortiGuard PSIRT advisories [essential/active, essential, lookback 26 h, rss, rel A]
url https://www.fortiguard.com/psirt · feed https://filestore.fortinet.com/fortiguard/rss/ir.xml
probe: quiet, 0 unseen in-window item(s) — newest item 2026-11-20

## msrc-update-guide — Microsoft Security Response Center, Security Update Guide [essential/active, essential, lookback 26 h, api, rel A]
url https://msrc.microsoft.com/update-guide · recipe `msrc recent 10`
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-03

## paloalto-psirt — Palo Alto Networks Security Advisories [essential/active, essential, lookback 26 h, rss, rel A]
url https://security.paloaltonetworks.com/ · feed https://security.paloaltonetworks.com/rss.xml
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-01

## fbi-cyber-alerts — Federal Bureau of Investigation (Cyber Division) [standard/active, new, lookback 85 h, bridge, rel A]
url https://www.ic3.gov/PSA · feed https://www.ic3.gov/PSA/rss
probe: new, 1 unseen in-window item(s)
  - 2026-12-05 Cyber Actors Use Super Intelligence to Automate Attacks Against US Government and Private Sector <https://www.ic3.gov/PSA/2026/PSA261205>
notes … record every fire instead of waiting for rotation (5 dated items, newest 2026-12-01). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## infoguard-labs — InfoGuard Labs (Switzerland) [standard/active, new, lookback 26 h, rss, rel B]
url https://labs.infoguard.ch/ · feed https://labs.infoguard.ch/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-05 Lenovo ThinkPad Docking Station Persistence <https://labs.infoguard.ch/posts/lenovo_docking_station_persistence/>
notes …28, 61 d against the 60 d default); the blog has not moved, its listing shows eight posts at gaps of 6 to 53 days (2026-04-09 to 2026-09-28), so max_staleness_days is set to 110 for a low-cadence lab.

## mysites-guru — mySites.guru (Joomla/WordPress fleet security) [standard/active, new, lookback 26 h, rss, rel B]
url https://mysites.guru/blog/ · feed https://mysites.guru/rss.xml
probe: new, 3 unseen in-window item(s)
  - 2026-12-05 JoomGrabber 6.2.0 Fixes SQL Injection, XSS and Script File Saving <https://mysites.guru/blog/joomgrabber-6-2-0-security-release/>
  - 2026-12-05 JoomShopping 5.11.1 fixes guessable download links, but not on old orders <https://mysites.guru/blog/joomshopping-5-11-1-security-release/>
  - 2026-12-05 jDownloads 4.1.10 Adds CSRF Protection to Frontend Deletion of Downloads <https://mysites.guru/blog/jdownloads-4-1-10-security-release/>
notes …udits (2026-07-26, 08-02, 08-24) recovered a miss from this stream. `https://mysites.guru/rss.xml` returns HTTP 200 with dated items over direct transport (verified 2026-08-24). Do NOT re-pin to jina.

## safedep — SafeDep (open-source supply-chain research) [standard/active, new, lookback 26 h, rss, rel B]
url https://safedep.io/blog · feed https://safedep.io/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-05 How a GitHub Account Farm Fakes Developer History <https://safedep.io/blog/github-account-farm-fake-developer-history>
notes … `extract` reads each post. Candidate: promote to active after 3 contributing runs. | 2026-10-30 (2026-10-30T0255Z-intel): promoted to active, cited by published entries from at least 3 distinct runs.

## watchtowr-intelligence — watchTowr Intel (Rapid Reaction bulletins and Vulnerability FAQ pages) [standard/active, new, lookback 49 h, bridge, rel B]
url https://watchtowr.com/intelligence/ · feed https://watchtowr.com/feed/
probe: new, 1 unseen in-window item(s), 1 already cited
  - 2026-12-04 Frequently Asked Questions About the JetBrains TeamCity Authentication Bypass (CVE-2026-136858) <https://watchtowr.com/intelligence/jetbrains-teamcity-cve-2026-136858-faq/>
notes … record every fire instead of waiting for rotation (9 dated items, newest 2026-11-26). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## msrc-blog — Microsoft Security Response Center (MSRC) [standard/active, rotation, lookback 49 h, bridge, rel A]
url https://www.microsoft.com/en-us/msrc/blog
notes …d 0 bytes in a probe when the jina key pool answered HTTP 402; retry after the pool is refilled or read posts with `extract`. | 2026-12-03 (platform review, v4.64): fetch_method webfetch -> bridge: the health check reads it inside the container (extract+direct), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## openjdk-vulnerability-advisories — OpenJDK Vulnerability Advisories [standard/candidate, rotation, lookback 49 h, bridge, rel A]
url https://openjdk.org/groups/vulnerability/advisories/
notes …-25 (2026-10-25T0256Z-intel): S1 candidate: first-party advisory of record for OpenJDK, quarterly on the third Tuesday plus off-cycle pages; the 2026-10-24 advisory for CVE-2026-114820 carried the exact affected builds before any news outlet covered the second Oracle alert. Pages read cleanly with `extract`; the index lists no hrefs in extracted form, so drill by date slug (advisories/YYYY-MM-DD).

## redhat-product-security-cve — Red Hat Product Security (CVE pages and RHSA errata) [standard/active, rotation, lookback 49 h, bridge, rel A]
url https://access.redhat.com/security/cve/cve-2026-123710
notes …ccess.redhat.com/hydra/rest/securitydata/cve/<CVE>.json and security.access.redhat.com/data/csaf/v2/vex/<year>/<cve>.json; `extract` drops CVE and fix lists on errata pages, use `url --direct` there. | Added 2026-11-14 as a candidate (promote to active after 3 contributing runs). | 2026-11-15: promoted to active, cited by published entries from 3 or more distinct runs (state digest promotion_due).

## balbooa-blog — Balbooa (Gridbox vendor blog) [standard/candidate, rotation, lookback 26 h, bridge, rel A]
url https://www.balbooa.com/blog · recipe `extract https://www.balbooa.com/blog`
notes …ith `extract`, so the record URL moved there. The health probe's default read of the page is a JS shell, so `health_cmd` pins `extract`. With `extract` the page reads (dated 2026-11-04, five security-titled posts) but carries only one distinct security term because most of the newsroom is product news, so `content_scope: general-news` is set (the documented fix for a legitimately mixed publisher).

## ccb-belgium — Centre for Cybersecurity Belgium (CCB) [standard/active, rotation, lookback 26 h, bridge, rel A]
url https://ccb.belgium.be/advisories
notes …st surfaced" note is obsolete. | 2026-10-11 quality audit: extract https://ccb.belgium.be/advisories returns the ten latest warning titles and each warning page reads fully with extract. | 2026-10-25 (S1): `extract https://ccb.belgium.be/advisories` returns only date lines without titles or hrefs; the raw `url` fetch exposes /advisories/<slug> hrefs and each warning page then reads with `extract`.

## censys-advisories — Censys (rapid-response advisories) [standard/active, rotation, lookback 26 h, bridge, rel B]
url https://censys.com/advisory/n-able-n-central/
notes … one advisory, the N-able N-central one of 2026-11-09). Candidate: promote to active after 3 contributing runs. | 2026-11-11 promoted to active: cited by published entries from 3 distinct runs (state digest sources.promotion_due). | 2026-11-25 intel fire (v4.25): the record URL is a single N-central advisory page dated 2026-11-09, not a listing, so it cannot surface new items; needs a listing URL.

## cisa-directives — CISA Directives [standard/active, rotation, lookback 26 h, webfetch, rel A]
url https://www.cisa.gov/news-events/directives · recipe `sitemap https://www.cisa.gov/default/sitemap.xml --prefix https://www.cisa.gov/news-events/directives/`
probe: stale-feed — 2026-09-14
notes …s it relevant (12:31Z sweep); it reports webfetch-only only while the pool is empty. (2026-09-30T0634Z-audit) | 2026-11-17 intel run: the WebFetch listing carries no dates; each directive page must be drilled for its date. | 2026-12-02 (platform review, v4.40): health_cmd is a sitemap scoped to the publication path, so plan_sweep probes this feedless source and source_health reads the same listing

## danfoss-security-advisories — Danfoss security advisories (vendor PSIRT, coordinated vulnerability disclosure) [standard/candidate, rotation, lookback 26 h, bridge, rel A]
url https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/ · recipe `sitemap https://www.danfoss.com/sitemap.xml/en/ --prefix https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/`
probe: failed — upstream HTTP 403
  the host refuses or stalls this container: read the listing with `fetch_source.py extract <url>` once, and where that fails too, with `WebFetch` (the reader outside the container, outbound-links template)
notes …ix status for the Danfoss AK-SM/AK-SC refrigeration controllers that the store covers as an exploited campaign: DSA-2026-12-01 and -02 (2026-11-20) carried CVE ids and no-fix statements for the AK-SM 8xxA and legacy controllers. Reads cleanly with `extract` per advisory. | 2026-12-03 (platform review): the probe reads the English sitemap under the advisories path (one page per DSA, lastmod dated).

## exodus-intelligence — Exodus Intelligence (blog.exodusintel.com) [standard/active, rotation, lookback 26 h, rss, rel B]
url https://blog.exodusintel.com · feed https://blog.exodusintel.com/feed/
probe: stale-feed — 2026-07-27
notes …-29: recipe confirmed (feed https://blog.exodusintel.com/feed/ 20 returns 10 dated items; homepage, WP REST and sitemap agree). Publisher is quiet since 2026-07-27 (weekly Monday posts Jun 1-Jul 27 2026, before that 2025-10-20, 2025-08-04, 2024-12-02): bursty cadence, so max_staleness_days 260 (longest observed gap 245 d). Add rss_url so the probe and agents read the feed. (2026-09-29T2134Z-audit)

## github-advisory — GitHub Advisory Database [standard/active, rotation, lookback 26 h, bridge, rel B]
url https://github.com/advisories
notes …ies?severity=critical&per_page=30&sort=published&direction=desc'` works unauthenticated and was the only weekend-capable sweep. | 2026-11-25 intel fire (v4.25): recipe: `python3 tools/fetch_source.py url --direct "https://api.github.com/repos/<org>/<repo>/security-advisories?per_page=100&state=published"` returns GHSA records with no key and no reader credit (per_page=30 truncates a batch of 18+).

## enisa-euvd window (read by the planner: do not fetch the listings again)
Triage these lines like probe items: drill a record only when its product and mechanics can clear PD-11 (pre-auth, internet-facing class, exploited, a constituency product), through the vendor advisory its record references. A CVE already in cves_seen is covered ground: `coverage_lookup.py check` before treating it as new.
critical (9.0+) published 2026-12-05T00:55 to 2026-12-06T03:55 UTC: 29 record(s), 29 with no CVE in cves_seen
  - Totolink: 5 records, max 10.0, Totolink CA1200-PoE · CVE-2026-144988, CVE-2026-144990, CVE-2026-144991, CVE-2026-144993, CVE-2026-144994 · ref https://vuldb.com/vuln/449770 (a vendor batch: read the vendor's own bulletin, not each record)
  - EUVD-2026-145657 CVE-2026-144939 9.3 · Tenda AC5 03.03.14.11 · published 2026-12-05T14:30 · ref https://vuldb.com/vuln/449758 · A vulnerability was found in Tenda AC5 03.03.14.11. Affected by this vulnerability is the function app_set_ucloud_info_c
  - EUVD-2026-145656 CVE-2026-144937 9.4 · Tenda AC5 03.03.14.11 · published 2026-12-05T14:15 · ref https://vuldb.com/vuln/449757 · A vulnerability has been found in Tenda AC5 03.03.14.11. Affected is the function app_set_ucloud_info_manage_en of the c
  - EUVD-2026-145833 CVE-2026-145627 9.3 · Grokability, Inc. snipe-it 8.7.0 <8.8.0 · published 2026-12-06T03:33 · ref https://github.com/grokability/snipe-it/security/advisories/GHSA-gc22-r333-8q45 · Snipe-IT from 8.7.0 before 8.8.0 contains a CSS injection vulnerability that allows superusers to bypass the Custom CSS 
  - EUVD-2026-145733 CVE-2026-145620 9.3 · Grokability, Inc. snipe-it <8.8.0 · published 2026-12-06T03:33 · ref https://github.com/grokability/snipe-it/security/advisories/GHSA-f32g-98wf-c63c · Snipe-IT before 8.8.0 contains a stored cross-site scripting vulnerability because uploaded-file notes are HTML-encoded 
  - EUVD-2026-145808 CVE-2026-145653 9.3 · obot-platform obot 0.8.0 <0.28.2 · published 2026-12-06T03:33 · ref https://github.com/obot-platform/obot/security/advisories/GHSA-gjv5-3gxw-g748 · Obot 0.8.0 before 0.28.2 does not verify that the user completing an OAuth sign-in to a remote MCP server is the user wh
  - EUVD-2026-145807 CVE-2026-145654 9.3 · obot-platform obot 0.21.1 <0.28.2 · published 2026-12-06T03:33 · ref https://github.com/obot-platform/obot/security/advisories/GHSA-cp2w-pc8v-r54p · Obot from 0.21.1 before 0.28.2 contains an authorization bypass vulnerability that allows authenticated users to skip MC
  - EUVD-2026-145802 CVE-2026-145659 9.3 · BaaRai ARTEX 0.6.0 <0.7.0 · published 2026-12-06T03:33 · ref https://github.com/BaaRai/ARTEX/security/advisories/GHSA-9v26-q86m-gcj3 · ARTEX from 0.6.0 before 0.7.0 contains an IP pinning bypass vulnerability that lets proxy-routed requests skip the targe
  - EUVD-2026-145477 CVE-2026-138480 9.3 · Unknown Booknetic <6.2.0 · published 2026-12-05T12:09 · ref https://patchstack.com/database/wordpress/plugin/booknetic/vulnerability/wordpress-booknetic-plugin-6-2-0-sql-injection-vulnerability?_s_id=cve · Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') vulnerability in Booknetic Bookneti
  - EUVD-2026-145581 CVE-2026-138545 9.3 · Unknown Contact Form Entries ≤1.5.7 · published 2026-12-05T13:00 · ref https://patchstack.com/database/wordpress/plugin/contact-form-entries/vulnerability/wordpress-contact-form-entries-plugin-1-5-7-sql-injection-vulnerability?_s_id=cve · Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') vulnerability in CRM Perks Contact 
  - EUVD-2026-145318 CVE-2026-142685 9.8 · CatchThemes Essential Widgets ≤3.2.1 · published 2026-12-05T09:28 · ref https://www.wordfence.com/threat-intel/vulnerabilities/id/f0b55cf5-1749-46c6-803c-de9e3a5815cf?source=cve · The Essential Widgets plugin for WordPress is vulnerable to Privilege Escalation via Administrator Account Takeover in a
  - EUVD-2026-145556 CVE-2026-136037 9.3 · Evgeny Viner EvoLve ≤4.3.8 · published 2026-12-05T13:00 · ref https://patchstack.com/database/wordpress/theme/evolve/vulnerability/wordpress-evolve-theme-4-3-8-sql-injection-vulnerability?_s_id=cve · Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') vulnerability in Evgeny Viner EvoLv
  - EUVD-2026-145722 CVE-2026-141056 9.8 · ExpressTech Systems Quiz And Survey Master <11.3.3 · published 2026-12-05T16:00 · ref https://patchstack.com/database/wordpress/plugin/quiz-master-next/vulnerability/wordpress-quiz-and-survey-master-plugin-11-3-3-php-object-injection-vulnerability?_s_id=cve · Deserialization of Untrusted Data vulnerability in ExpressTech Quiz And Survey Master quiz-master-next allows Object Inj
  - EUVD-2026-145302 CVE-2026-142640 9.8 · FirePlugins FireBox – WooCommerce Popup Builder, Exit Intent Popup, Email Optin & Cart Abandonment ≤3.1.17 · published 2026-12-05T09:28 · ref https://www.wordfence.com/threat-intel/vulnerabilities/id/433e3e57-579f-43ef-9a1a-5f1fcac0daef?source=cve · The FireBox – WooCommerce Popup Builder, Exit Intent Popup, Email Optin & Cart Abandonment plugin for WordPress is vulne
  - EUVD-2026-145574 CVE-2026-138540 9.8 · Gravity Wiz GP Populate Anything 2.1.40 ≤2.1.83 · published 2026-12-05T13:00 · ref https://patchstack.com/database/wordpress/plugin/gp-populate-anything/vulnerability/wordpress-gp-populate-anything-plugin-2-1-40-2-1-83-php-object-injection-vulnerability?_s_id=cve · Deserialization of Untrusted Data vulnerability in Gravity Wiz GP Populate Anything gp-populate-anything allows Object I
  - EUVD-2026-145429 CVE-2026-141060 9.4 · OnTheGoSystems WooCommerce Multilingual & Multicurrency <5.9.2 · published 2026-12-05T12:09 · ref https://patchstack.com/database/wordpress/plugin/woocommerce-multilingual/vulnerability/wordpress-woocommerce-multilingual-multicurrency-plugin-5-9-2-arbitrary-code-execution-vulnerability?_s_id=cve · Improper Control of Generation of Code ('Code Injection') vulnerability in OnTheGoSystems WooCommerce Multilingual & Mul
  - EUVD-2026-145683 CVE-2026-136049 9.1 · weptile Mobile App for WooCommerce <0.5.2 · published 2026-12-05T14:00 · ref https://patchstack.com/database/wordpress/plugin/mobile-app-for-woocommerce/vulnerability/wordpress-mobile-app-for-woocommerce-plugin-0-5-2-broken-authentication-vulnerability?_s_id=cve · Weak Authentication vulnerability in ShopApper Mobile App for WooCommerce mobile-app-for-woocommerce allows Authenticati
  - EUVD-2026-145567 CVE-2026-141050 9.8 · Team Tangible Loops & Logic <4.3.4 · published 2026-12-05T13:00 · ref https://patchstack.com/database/wordpress/plugin/tangible-loops-and-logic/vulnerability/wordpress-loops-logic-plugin-4-3-4-local-file-inclusion-vulnerability?_s_id=cve · Improper Control of Filename for Include/Require Statement in PHP Program ('PHP Remote File Inclusion') vulnerability in
  - EUVD-2026-145685 CVE-2026-136071 9.8 · Tim's Solutions Tim’s Nextcloud SSO OAuth2 <2.1.0 · published 2026-12-05T14:00 · ref https://patchstack.com/database/wordpress/plugin/tims-nextcloud-sso-oauth2/vulnerability/wordpress-tim-s-nextcloud-sso-oauth2-plugin-2-1-0-privilege-escalation-vulnerability?_s_id=cve · Incorrect Privilege Assignment vulnerability in Tim's Solutions Tim’s Nextcloud SSO OAuth2 tims-nextcloud-sso-oauth2 all
  - EUVD-2026-145560 CVE-2026-141047 9.8 · Tribulant Software Newsletters <4.18.3 · published 2026-12-05T13:00 · ref https://patchstack.com/database/wordpress/plugin/newsletters-lite/vulnerability/wordpress-newsletters-plugin-4-18-3-php-object-injection-vulnerability?_s_id=cve · Deserialization of Untrusted Data vulnerability in Tribulant Software Newsletters newsletters-lite allows Object Injecti
  - EUVD-2026-145791 CVE-2026-145672 10.0 · berriai LiteLLM 1.105.0 <1.105.6; berriai LiteLLM 1.106.0 <1.106.5; berriai LiteLLM <1.103.10 · published 2026-12-06T03:33 · ref https://github.com/BerriAI/litellm/security/advisories/GHSA-w4c7-34wj-hqm8 · BerriAI LiteLLM before 1.103.10, 1.104.x before 1.104.8, 1.105.x before 1.105.6, and 1.106.x before 1.106.5 contains an 
  - EUVD-2026-145454 CVE-2026-138520 9.8 · e4jvikwp VikBooking Hotel Booking Engine & PMS <1.8.23 · published 2026-12-05T12:09 · ref https://patchstack.com/database/wordpress/plugin/vikbooking/vulnerability/wordpress-vikbooking-hotel-booking-engine-pms-plugin-1-8-23-local-file-inclusion-vulnerability?_s_id=cve · Improper Control of Filename for Include/Require Statement in PHP Program ('PHP Remote File Inclusion') vulnerability in
  - EUVD-2026-145747 CVE-2026-145606 9.2 · edgelesssys contrast <1.26.2 · published 2026-12-06T03:33 · ref https://github.com/edgelesssys/contrast/security/advisories/GHSA-7p6m-2ccv-jv97 · Contrast before 1.26.2 ships guest images with systemd-gpt-auto-generator enabled, which at boot mounts or activates pla
  - EUVD-2026-145811 CVE-2026-145650 10.0 · pnpm 12.0.0 <12.10.0 · published 2026-12-06T03:33 · ref https://github.com/pnpm/pnpm/security/advisories/GHSA-jg5c-8mvg-5wph · pnpm from 12.0.0 before 12.10.0 contains a path traversal vulnerability that allows malicious dependencies to write file
  - EUVD-2026-145570 CVE-2026-140992 9.8 · themerex Flexify <1.0.8 · published 2026-12-05T13:00 · ref https://patchstack.com/database/wordpress/theme/flexify/vulnerability/wordpress-flexify-theme-1-0-8-php-object-injection-vulnerability?_s_id=cve · Deserialization of Untrusted Data vulnerability in ThemeREX Flexify flexify allows Object Injection.This issue affects F
exploited listing, updated in the window: 3 record(s)
  - EUVD-2026-143799 CVE-2026-139934 9.8 · Microsoft · published 2026-12-03T23:20 · exploited since 2026-12-04 · ref https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-139934 · Incorrect authorization in Azure API Management allows an unauthorized attacker to elevate privileges over a network. · in cves_seen since 2026-12-04
  - EUVD-2026-141864 CVE-2026-80325 9.3 · Ping Identity · published 2026-12-02T20:46 · exploited since 2026-12-04 · ref https://support.pingidentity.com/s/article/PingIDM-SECADV202607 · Incorrect Permission Assignment for Critical Resource vulnerability in PingIDM allows an authenticated user to use polic · in cves_seen since 2026-12-05
  - EUVD-2026-141867 CVE-2026-80326 9.3 · Ping Identity · published 2026-12-02T20:48 · exploited since 2026-12-04 · ref https://support.pingidentity.com/s/article/PingIDM-SECADV202607 · Improper Preservation of Permissions vulnerability in PingIDM allows a lower privileged user to bypass field-level acces · in cves_seen since 2026-12-05

# Revised advisories behind covered entries — 3 changed of 98 watched (0 seeded, 1 unreadable, 94 unchanged)

Each page below is cited by the named entry and changed since the fire named read it. The fresh read is in this run's cache (`fetch_source.py --run <run-id> extract <URL>` serves it without a download). Triage each on its added lines first: return an `update-of:<entry-id>` item only when the change moves what a defender does (exploitation status or attribution, a fixed version added or replaced, newly affected products or versions, severity, a workaround withdrawn), after checking the entry does not already carry it, and name the revision as the page prints it. Navigation, styling and re-dated boilerplate are dropped. Removed lines are counted, never stored (a snapshot keeps line hashes only, so no file holds the old text): compare the added lines with the entry's own wording, and `--grep` the cached page for the rest (`fetch_source.py --run <run-id> --grep '<regex>' cached <URL>`). Record the outcome in one source_ledger row `{ id: revision-watch, attempted: true, in_horizon_items: <changed>, returned: <items>, note: "<host>: <one-word reason>; …" }`.

## https://security-tracker.debian.org/tracker/CVE-2026-114938
entries 2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce · +30/−0 lines since 2026-12-05T0355Z-intel (2026-12-05)
  + | **Name** | CVE-2026-114938 |
  + | **Source** | [CVE](https://www.cve.org/CVERecord?id=CVE-2026-114938) (at [NVD](https://nvd.nist.gov/vuln/detail/CVE-2026-114938); [CERT](https://www.kb.cert.org/vuls/byid?searchview=&query=CVE-2026-114938), [ENISA](htt
  + | [openjdk-17](https://security-tracker.debian.org/tracker/source-package/openjdk-17) ([PTS](https://tracker.debian.org/pkg/openjdk-17)) | bookworm | 17.0.19+10-1\~deb12u2 | vulnerable |
  + | | bookworm (security) | 17.0.21.1+2-1\~deb12u1 | fixed |
  + | | sid | 17.0.21.1+2-1 | fixed |
  + | [openjdk-21](https://security-tracker.debian.org/tracker/source-package/openjdk-21) ([PTS](https://tracker.debian.org/pkg/openjdk-21)) | trixie | 21.0.13+9-1\~deb13u2 | vulnerable |
  + | | trixie (security) | 21.0.13.1+2-1\~deb13u1 | fixed |
  + | | forky, sid | 21.0.13.1+2-1 | fixed |
  + … 22 more added lines (read the cached page)

## https://security-tracker.debian.org/tracker/CVE-2026-125396
entries 2026-11-23/ghostscript-cve-2026-125396-upload2shell-sandbox-escape · +15/−0 lines since 2026-12-05T0355Z-intel (2026-12-05)
  + | [ghostscript](https://security-tracker.debian.org/tracker/source-package/ghostscript) ([PTS](https://tracker.debian.org/pkg/ghostscript)) | bookworm | 10.0.0\~dfsg-11+deb12u8 | vulnerable |
  + | | bookworm (security) | 10.0.0\~dfsg-11+deb12u9 | fixed |
  + | | trixie (security), trixie | 10.05.1\~dfsg-1+deb13u3 | fixed |
  + | | forky, sid | 10.08.0\~dfsg-2 | fixed |
  + | Package | Type | Release | Fixed Version | Urgency | Origin | Debian Bugs |
  + Fixed by:[https://cgit.ghostscript.com/cgi-bin/cgit.cgi/ghostpdl.git/commit/?id=1484854e0c8ddfda1baa4ad4cd965b8a9790aa81](https://cgit.ghostscript.com/cgi-bin/cgit.cgi/ghostpdl.git/commit/?id=1484854e0c8ddfda1baa4ad4cd96
  + The table below lists information on source packages.
  + | Source Package | Release | Version | Status |
  + … 7 more added lines (read the cached page)

## https://security-tracker.debian.org/tracker/CVE-2026-99362
entries 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root · +22/−0 lines since 2026-12-05T0355Z-intel (2026-12-05)
  + | **Name** | CVE-2026-99362 |
  + | **Source** | [CVE](https://www.cve.org/CVERecord?id=CVE-2026-99362) (at [NVD](https://nvd.nist.gov/vuln/detail/CVE-2026-99362); [CERT](https://www.kb.cert.org/vuls/byid?searchview=&query=CVE-2026-99362), [ENISA](https:
  + | [linux](https://security-tracker.debian.org/tracker/source-package/linux) ([PTS](https://tracker.debian.org/pkg/linux)) | bookworm | 6.1.176-1 | vulnerable |
  + | | bookworm (security) | 6.1.192-3 | fixed |
  + | | trixie | 6.12.117-1 | fixed |
  + | | trixie (security) | 6.12.118-1 | fixed |
  + | | forky | 7.3.6-1 | fixed |
  + | | sid | 7.3.7-1 | fixed |
  + … 14 more added lines (read the cached page)

Unreadable this fire (the snapshot keeps the last good read; open one by hand only when its entry's exploitation or fix status rests on it): https://security-advisory.acronis.com/advisories/SEC-12645 (script shell)

# Your mission (S1)

Which vulnerabilities entered *confirmed* in-the-wild exploitation in-window? Which new flaws carry the imminent-exploitation profile (pre-auth, internet-exposed class, public PoC, scanning)? For every scheduled multi-product release in the window (Patch Tuesday, Oracle, SAP, Adobe, Fortinet, Ivanti, Cisco bundles, a CERT's multi-product bundle), which CVEs are exploited, publicly disclosed, or pre-auth network-reachable at CVSS ≥ 9.0? Each returns as an item or with a one-line drop reason, read from the vendor's own structured table (risk matrix, CSAF, update guide). Did a vendor or CERT revise an advisory a recent entry cites (replaced hotfix, new exploitation status, incomplete fix)? The revision watch at the end of your slice answers it mechanically: every cited advisory that changed since an earlier fire read it, with the lines the publisher added. Each one that moves what a defender does is an `update-of` item. Watchlisted products (the definition's § Organization watchlist duties). Shape: exploitation ground truth first (KEV, EUVD), then advisories and exploit research. Every candidate CVE pivots to the vendor advisory for component, prerequisites, affected and fixed versions, exploitation status with the named cluster, and passages.

# Slice S1 — 32 records (window 24 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row).

## advisories-ncsc-nl — NCSC-NL — Security Advisories [essential/active, essential, lookback 24 h, rss, rel A]
url https://advisories.ncsc.nl/rss/advisories
probe: quiet, 0 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items advisories-ncsc-nl` lists them) — 1 in-window item(s), all already cited or triaged by an earlier fire

## anssi-fr — ANSSI / CERT-FR [essential/active, essential, lookback 24 h, api, rel A]
url https://www.cert.ssi.gouv.fr/ · feed https://www.cert.ssi.gouv.fr/feed/
probe: quiet, 0 unseen in-window item(s), 2 already cited, 11 triaged and dropped by an earlier fire (`--items anssi-fr` lists them) — 13 in-window item(s), all already cited or triaged by an earlier fire

## bsi-de — BSI Germany — CERT-Bund WID [essential/active, essential, lookback 24 h, rss, rel A]
url https://wid.cert-bund.de/content/public/securityAdvisory/rss
probe: partial, 0 unseen in-window item(s), 60 triaged and dropped by an earlier fire (`--items bsi-de` lists them) — every item the feed holds is cited or triaged, but it reaches back only to 2026-12-02T11:28Z · the feed reaches back only to 2026-12-02T11:28Z: read the listing for what the source published between the lookback start and then
notes … (v4.25): the bsi-rss feed is capped at 250 items, which on 2026-11-23 covered only 09:55 to 12:37 UTC; use per-advisory csaf reads for the rest of a busy day. | 2026-12-02 (platform review): F5 and Juniper portals are unreadable to every transport, BeyondTrust's to all but a funded reader. Find their advisories here, then `bsi-csaf <WID-SEC-ID>` gives products, CVEs and the vendor reference URLs.

## cert-eu — CERT-EU [essential/active, essential, lookback 24 h, api, rel A]
url https://cert.europa.eu/publications/security-advisories
notes …ories back to Jan 2026. The direct-URL bridge on /publications/security-advisories is the DEAD rung (JS-rendered listing, empty <main>). Also a content-type point that explains the long zero-contribution streak: CERT-EU's advisory series is exclusively vendor-vulnerability bulletins, so the incidents/regulator sweep will structurally never credit this source; it belongs to the vulnerability sweep.

## cert-pl — CERT Polska / NASK [essential/active, essential, lookback 24 h, rss, rel A]
url https://cert.pl/en/news/ · feed https://cert.pl/en/rss.xml
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-01

## cisa-advisories — CISA Cybersecurity Advisories [essential/active, essential, lookback 24 h, bridge, rel A]
url https://www.cisa.gov/news-events/cybersecurity-advisories · feed https://www.cisa.gov/cybersecurity-advisories/all.xml · recipe `cisa csaf-recent 10`
probe: quiet, 0 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items cisa-advisories` lists them) — 1 in-window item(s), all already cited or triaged by an earlier fire

## cisa-kev — CISA Known Exploited Vulnerabilities Catalog [essential/active, essential, lookback 24 h, api, rel A]
url https://www.cisa.gov/known-exploited-vulnerabilities-catalog
notes ….08.18 and the four 2026-08-18 additions; the feed path works when every cisa.gov HTML path 403s. | 2026-09-30 (v4.18): KEV stays on `cisa-kev`, which reads in-container with no reader. CLAUDE.md now allows WebFetch on cisa.gov pages that have no structured recipe (news, alerts, directives), so the older 'Do NOT call WebFetch on cisa.gov' line applies to the KEV feed only. (2026-09-30T0634Z-audit)

## enisa-euvd — ENISA EU Vulnerability Database (EUVD) [essential/active, essential, lookback 24 h, api, rel A]
url https://euvd.enisa.europa.eu/ · recipe `enisa-euvd window --hours 48`
notes …ads the window itself with `fetch_source.py enisa-euvd window --hours <window>` (the search API paged, every record at 9.0+ published in the window plus the exploited listing's updates, compact rows) and closes slice.S1.md with it, CVEs already in cves_seen folded. The `recent` listings return eight rows each and are a spot check only. Drill a row through the vendor advisory its record references.

## ncsc-ch-security-hub — NCSC Switzerland — Cyber Security Hub (CSH) / GovCERT.ch [essential/active, essential, lookback 24 h, api, rel A]
url https://security-hub.ncsc.admin.ch/#/dashboard · recipe `ncsc-csh recent 1 --json`
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-01

## ncsc-uk — NCSC UK [essential/active, essential, lookback 24 h, bridge, rel A]
url https://www.ncsc.gov.uk/section/keep-up-to-date/reports-advisories · feed https://www.ncsc.gov.uk/api/1/services/v1/all-rss-feed.xml
probe: quiet, 0 unseen in-window item(s), 2 triaged and dropped by an earlier fire (`--items ncsc-uk` lists them) — 2 in-window item(s), all already cited or triaged by an earlier fire

## watchtowr — watchTowr Labs [essential/active, essential, lookback 24 h, rss, rel B]
url https://labs.watchtowr.com/ · feed https://labs.watchtowr.com/rss/
probe: quiet, 0 unseen in-window item(s) — newest item 2026-11-05

## fortinet-psirt — Fortinet FortiGuard PSIRT advisories [essential/active, essential, lookback 24 h, rss, rel A]
url https://www.fortiguard.com/psirt · feed https://filestore.fortinet.com/fortiguard/rss/ir.xml
probe: quiet, 0 unseen in-window item(s) — newest item 2026-11-20

## msrc-update-guide — Microsoft Security Response Center, Security Update Guide [essential/active, essential, lookback 24 h, api, rel A]
url https://msrc.microsoft.com/update-guide · recipe `msrc recent 10`
notes …16 (intel): the OData revised-CVE sweep with isMariner eq false and $orderby=latestRevisionDate desc works, and the revisions array carries each revision's text; `msrc release` rows carry no exploited or publiclyDisclosed values. | 2026-11-17 intel run: the revised-CVE sweep pages with `$skip` in steps of 100; `releaseNumber eq '2026-Nov' and exploited eq 'Yes'` returns a release's exploited rows.

## paloalto-psirt — Palo Alto Networks Security Advisories [essential/active, essential, lookback 24 h, rss, rel A]
url https://security.paloaltonetworks.com/ · feed https://security.paloaltonetworks.com/rss.xml
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-01

## chrome-releases — Chrome Releases (Security Updates) [standard/active, new, lookback 24 h, rss, rel A]
url https://chromereleases.googleblog.com/ · feed https://feeds.feedburner.com/GoogleChromeReleases · recipe `extract https://chromereleases.googleblog.com/search/label/Stable%20updates`
probe: new, 1 unseen in-window item(s), 5 triaged and dropped by an earlier fire (`--items chrome-releases` lists them)
  - 2026-12-02 Early Stable Update for Desktop <https://chromereleases.googleblog.com/2026/12/early-stable-update-for-desktop.html>
notes …m/2026/11/stable-channel-update-for-desktop.html) reads the full release notes. | 2026-11-23 run (2026-11-23T0355Z-intel): the post feed 302s: use the feedburner feed plus a raw url fetch on the post.

## pwn-ai — PWN.AI (Nigusu Kasahun) [standard/candidate, new, lookback 24 h, webfetch, rel B]
url https://pwn.ai/blog/ · recipe `sitemap https://pwn.ai/sitemap.xml --prefix https://pwn.ai/blog/`
probe: partial, 0 unseen in-window item(s), 1 already cited, 9 triaged and dropped by an earlier fire (`--items pwn-ai` lists them) — every item the feed holds is cited or triaged, but it reaches back only to 2026-12-02T13:16Z (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date) · the feed reaches back only to 2026-12-02T13:16Z: read the listing for what the source published between the lookback start and then
notes …te to active after 3 runs with content contribution. | 2026-11-23 run (2026-11-23T0355Z-intel): primary for the Ghostscript CVE-2026-125396 Upload2Shell entry (published); research page reads cleanly with extract; no feed. | 2026-12-02 (platform review, v4.40): health_cmd is a sitemap scoped to the publication path, so plan_sweep probes this feedless source and source_health reads the same listing

## snyk-research — Snyk Security Research [standard/active, new, lookback 24 h, rss, rel B]
url https://snyk.io/blog/ · feed https://snyk.io/blog/feed/
probe: new, 2 unseen in-window item(s)
  - 2026-12-02 Django4shell (CVE 2026 124827) Why GeoDjango Apps Patched In August Still Need An Update <https://snyk.io/blog/django4shell-cve-2026-124827-geodjango-rasterfield/>
  - 2026-12-02 CISA Just Warned About Agentic Offensive Frameworks: Here's What It Takes To Run One Safely <https://snyk.io/blog/agentic-offensive-frameworks-ai-pentester-safety/>
notes …2026-09-29: rss_url pinned to https://snyk.io/blog/feed/ (fetch_method is rss but the feed lived only in the notes, so it never reached the research slice). (2026-09-29 operator-directed setup review)

## splunk-advisories — Splunk Vulnerability Disclosure (advisory.splunk.com) [standard/active, new, lookback 24 h, bridge, rel A]
url https://advisory.splunk.com/advisories · feed https://advisory.splunk.com/feed
probe: new, 1 unseen in-window item(s)
  - 2026-12-02 SVD-2026-1201: Vulnerability in Ruby (CVE-2026-132825) on Splunk Products - December 2026 <https://advisory.splunk.com/advisories/SVD-2026-1201>
notes …record every fire instead of waiting for rotation (30 dated items, newest 2026-11-20). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## drupal-security — Drupal Security Team [standard/active, new, lookback 24 h, rss, rel A]
url https://www.drupal.org/security · feed https://www.drupal.org/security/all/rss.xml
probe: new, 21 unseen in-window item(s), 24 triaged and dropped by an earlier fire (`--items drupal-security` lists them)
  - 2026-12-02 DiBa Integration - Critical - Improper authentication - SA-CONTRIB-2026-360 <https://www.drupal.org/sa-contrib-2026-360>
  - 2026-12-02 Database Export UI - Critical - Information disclosure - SA-CONTRIB-2026-359 <https://www.drupal.org/sa-contrib-2026-359>
  - 2026-12-02 CSV Importer - Moderately critical - Cross-site request forgery - SA-CONTRIB-2026-358 <https://www.drupal.org/sa-contrib-2026-358>
  - 2026-12-02 Coffee - Moderately critical - Cross-site scripting - SA-CONTRIB-2026-357 <https://www.drupal.org/sa-contrib-2026-357>
  - 2026-12-02 CAS - Critical - Access bypass - SA-CONTRIB-2026-356 <https://www.drupal.org/sa-contrib-2026-356>
  - 2026-12-02 CAS - Moderately critical - Access bypass - SA-CONTRIB-2026-355 <https://www.drupal.org/sa-contrib-2026-355>
  - 2026-12-02 CAS - Moderately critical - Improper authentication - SA-CONTRIB-2026-354 <https://www.drupal.org/sa-contrib-2026-354>
  - 2026-12-02 CKEditor 5 Premium Features - Moderately critical - Cross-site request forgery - SA-CONTRIB-2026-353 <https://www.drupal.org/sa-contrib-2026-353>
  - 2026-12-02 CKEditor 5 Premium Features - Moderately critical - Cross-site request forgery - SA-CONTRIB-2026-352 <https://www.drupal.org/sa-contrib-2026-352>
  - 2026-12-02 Media Directories - Moderately critical - Access bypass - SA-CONTRIB-2026-351 <https://www.drupal.org/sa-contrib-2026-351>
  - 2026-12-02 Media Directories - Moderately critical - Cross-site scripting - SA-CONTRIB-2026-350 <https://www.drupal.org/sa-contrib-2026-350>
  - 2026-12-02 Media Directories - Moderately critical - Cross-site scripting - SA-CONTRIB-2026-349 <https://www.drupal.org/sa-contrib-2026-349>
  - … 9 more: `python3 tools/plan_sweep.py <run-id> --items drupal-security`
notes …SA body reads through the PSA feed (`feed https://www.drupal.org/security/psa/rss.xml`) and the core advisory feed `https://www.drupal.org/security/rss.xml`, and WebFetch returns summariser fragments.

## aws-security-bulletins — AWS Security Bulletins [standard/active, new, lookback 24 h, rss, rel A]
url https://aws.amazon.com/security/security-bulletins/ · feed https://aws.amazon.com/security/security-bulletins/feed/
probe: new, 2 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items aws-security-bulletins` lists them)
  - 2026-12-02 CVE-2026-142134 - Uncontrolled search path element in the workflow linting tools in AWS HealthOmics MCP Server <https://aws.amazon.com/security/security-bulletins/rss/2026-208-aws/>
  - 2026-12-02 CORRECTION: CVE-2026-141517 - Improper resolution of path equivalence in the containment of Strands Box on macOS <https://aws.amazon.com/security/security-bulletins/rss/2026-207-1-aws/>
notes …open items. Candidate: promote to active after 3 contributing runs. | 2026-11-24 intel fire (v4.25): promoted candidate to active: cited by 3 or more distinct runs (state digest sources.promotion_due)

## ubuntu-usn — Ubuntu Security Notices (Canonical) [standard/active, new, lookback 24 h, rss, rel A]
url https://ubuntu.com/security/notices · feed https://ubuntu.com/security/notices/rss.xml
probe: new, 10 unseen in-window item(s) · the feed reaches back only to 2026-12-02T21:08Z: read the listing for what the source published between the lookback start and then
  - 2026-12-02 USN-9463-1: Cyrus SASL vulnerability <https://ubuntu.com/security/notices/USN-9463-1>
  - 2026-12-02 USN-9461-1: ZoneMinder vulnerabilities <https://ubuntu.com/security/notices/USN-9461-1>
  - 2026-12-02 USN-9259-2: SQLite vulnerabilities <https://ubuntu.com/security/notices/USN-9259-2>
  - 2026-12-02 USN-9459-1: Radare2 vulnerabilities <https://ubuntu.com/security/notices/USN-9459-1>
  - 2026-12-02 USN-9458-1: PyMongo vulnerabilities <https://ubuntu.com/security/notices/USN-9458-1>
  - 2026-12-02 USN-9456-1: Netatalk vulnerabilities <https://ubuntu.com/security/notices/USN-9456-1>
  - 2026-12-02 USN-9455-1: mpv vulnerabilities <https://ubuntu.com/security/notices/USN-9455-1>
  - 2026-12-02 USN-9454-1: Mercurial vulnerability <https://ubuntu.com/security/notices/USN-9454-1>
  - 2026-12-02 USN-9449-1: ldb vulnerability <https://ubuntu.com/security/notices/USN-9449-1>
  - 2026-12-02 USN-8583-2: GIFLIB vulnerabilities <https://ubuntu.com/security/notices/USN-8583-2>
notes … kernel rows the store covers (Java4Shell USNs of 2026-11-18, nginx USN-9159-1 of 2026-11-19). The RSS feed parses with dated items on the direct transport; the per-CVE page https://ubuntu.com/security/CVE-<id> lists fixed builds per release and reads with `extract`. | 2026-11-24 intel fire (v4.25): promoted candidate to active: cited by 3 or more distinct runs (state digest sources.promotion_due)

## advisory-splunk — Splunk Security Advisories [standard/active, new, lookback 24 h, bridge, rel A]
url https://advisory.splunk.com/ · feed https://advisory.splunk.com/feed
probe: new, 1 unseen in-window item(s)
  - 2026-12-02 SVD-2026-1201: Vulnerability in Ruby (CVE-2026-132825) on Splunk Products - December 2026 <https://advisory.splunk.com/advisories/SVD-2026-1201>
notes …record every fire instead of waiting for rotation (30 dated items, newest 2026-11-20). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## android-security-bulletin — Android Open Source Project, Android Security Bulletin [standard/active, rotation, lookback 24 h, bridge, rel A]
url https://source.android.com/docs/security/bulletin/asb-overview
notes …atform review, v4.40, retro 2026-12-02T1507Z-intel R5): url re-pinned from the November 2026 bulletin to the bulletin overview, whose table lists each monthly bulletin with its published date and patch levels (reads cleanly with extract). Read the overview for the newest month, then extract that bulletin. No feed exists (feeds/ path 404), and the source.android.com sitemaps time out or answer 500.

## anthropic-research — Anthropic (anthropic.com/research), security research and disclosure writeups [standard/active, rotation, lookback 24 h, bridge, rel B]
url https://www.anthropic.com/research
notes …XECUTE (CVE-2026-97631) writeup of 2026-11-30 is a primary of the published entry 2026-12-02/pxecute-cve-2026-97631-edk2-pxe-icmp-overflow-secure-boot. Pages read cleanly with `extract`; listing recipe not yet probed; promote after 3 contributing runs. | 2026-12-02 2026-12-02 (intel run): promoted candidate to active, sources.promotion_due (cited by published entries from at least 3 distinct runs)

## apache-httpd-security — Apache HTTP Server Project security vulnerabilities page (2.4) [standard/candidate, rotation, lookback 24 h, bridge, rel A]
url https://httpd.apache.org/security/vulnerabilities_24.html
notes …Added 2026-11-12 (S1): the Apache HTTP Server project security page (2.4) is the primary for the most widely deployed web server; `extract` reads it in full with dates, fixed-by commits and release numbers, and the 2026-11-11 critical mod_http2 RCE reached the pipeline only through oss-security and an unscored EUVD row. Candidate: promote to active after 3 contributing runs.

## apple-security — Apple Security Advisories [standard/active, rotation, lookback 24 h, webfetch, rel A]
url https://support.apple.com/en-us/100100
notes …admiralty audit: A (HIGH->A) — Apple first-party PSIRT, authoritative for its own products; keep active. WebFetch summariser truncates the listing; use the bridge `url` to read the dated release table and take per-release /en-us/<id> URLs verbatim. | 2026-07-28: WebFetch returned a truncation notice; advisory table is client-side rendered. No demotion — transport/anti-bot block, not content death.

## arista-security-advisories — Arista Networks Security Advisories (incl. VeloCloud Orchestrator) [standard/active, rotation, lookback 24 h, bridge, rel A]
url https://www.arista.com/en/support/advisories-notices/security-advisory
notes …Added 2026-10-23 (2026-10-23T0256Z-intel): S1 candidate: first-party PSIRT for the VeloCloud Orchestrator line, which has had three vendor-confirmed exploited flaws in 2026 (CVE-2026-16812, CVE-2026-93952, CVE-2026-114625); `extract` reads each advisory page and every advisory has a CSAF at arista.com/assets/data/SecurityAdvisories/CSAF/arista_networks_security_advisory_<n>_CSAF.json.

## atlassian-security-advisories — Atlassian Security Advisories & Bulletins (Data Center / Server products) [standard/active, rotation, lookback 24 h, bridge, rel A]
url https://confluence.atlassian.com/security/security-advisories-bulletins-1236937381.html
notes …y (next 2026-10-20) plus out-of-band standalone pages. | 2026-10-25 (S1): the index `extract` returns stale text without per-bulletin hrefs; working two-step recipe: `url` index, grep href security-bulletin-<month>-<day>-<year>, `extract` the bulletin. | 2026-12-02 2026-12-02 (intel run): promoted candidate to active, sources.promotion_due (cited by published entries from at least 3 distinct runs)

## balbooa-blog — Balbooa (Gridbox vendor blog) [standard/candidate, rotation, lookback 24 h, bridge, rel A]
url https://www.balbooa.com/blog · recipe `extract https://www.balbooa.com/blog`
notes …ith `extract`, so the record URL moved there. The health probe's default read of the page is a JS shell, so `health_cmd` pins `extract`. With `extract` the page reads (dated 2026-11-04, five security-titled posts) but carries only one distinct security term because most of the newsroom is product news, so `content_scope: general-news` is set (the documented fix for a legitimately mixed publisher).

## belden-psirt — Belden PSIRT [standard/candidate, rotation, lookback 24 h, bridge, rel A]
url https://www.belden.com/security
notes …hrough `fetch_source.py pdf <URL>`, discovery through WebSearch; newest advisory seen PSIRT-6 of 2026-09-09, none inside the lookback. | 2026-11-23 run (2026-11-23T0355Z-intel): extract now returns the advisory table (served through the reader rung); newest PSIRT-9 is 2026-10-28, nothing in the window. | 2026-11-24 intel fire (v4.25): served through the jina reader only; nothing inside the window.

## broadcom-vmware-security-advisories — Broadcom VMware Security Advisories (VMSA) and the vmware/vcf-security-and-compliance-guidelines repository [standard/active, rotation, lookback 24 h, bridge, rel A]
url https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39495
notes … `extract`; no VMware PSIRT record existed although vCenter is a hypervisor management plane (VMSA-2026-0009 entry). Listing page still to be pinned. Read with `fetch_source.py extract <URL>`. | 2026-11-20: github.com is refused by the container egress (403), so the record points at the VMSA-2026-0009 advisory page that `extract` reads; pin the advisory listing and update the id as new VMSAs ship.

## ccb-belgium — Centre for Cybersecurity Belgium (CCB) [standard/active, rotation, lookback 25 h, bridge, rel A]
url https://ccb.belgium.be/advisories
notes …st surfaced" note is obsolete. | 2026-10-11 quality audit: extract https://ccb.belgium.be/advisories returns the ten latest warning titles and each warning page reads fully with extract. | 2026-10-25 (S1): `extract https://ccb.belgium.be/advisories` returns only date lines without titles or hrefs; the raw `url` fetch exposes /advisories/<slug> hrefs and each warning page then reads with `extract`.

## enisa-euvd window (read by the planner: do not fetch the listings again)
Triage these lines like probe items: drill a record only when its product and mechanics can clear PD-11 (pre-auth, internet-facing class, exploited, a constituency product), through the vendor advisory its record references. A CVE already in cves_seen is covered ground: `coverage_lookup.py check` before treating it as new.
critical (9.0+) published 2026-12-01T22:29 to 2026-12-02T23:29 UTC: 44 record(s), 43 with no CVE in cves_seen
  - WatchGuard: 7 records, max 9.5, Elastic Endpoint Security · CVE-2026-138697, CVE-2026-138715, CVE-2026-138716, CVE-2026-138721, CVE-2026-138722, CVE-2026-138723, CVE-2026-142041 (a vendor batch: read the vendor's own bulletin, not each record)
  - Spring: 4 records, max 9.4, Spring Boot; Spring LDAP; VMware Spring AI · CVE-2026-59367, CVE-2026-59411, CVE-2026-59414, CVE-2026-59417 (a vendor batch: read the vendor's own bulletin, not each record)
  - EUVD-2026-141477 CVE-2026-69179 9.1 · Media Manager TastyIgniter < 4.3.1 · published 2026-12-02T15:00 · TastyIgniter is an open-source online ordering, table reservation, and restaurant management system. Prior to version 4.
  - EUVD-2026-141479 CVE-2026-77612 9.1 · Media Manager TastyIgniter 4.0.0, < 4.3.1 · published 2026-12-02T15:01 · TastyIgniter is an open-source online ordering, table reservation, and restaurant management system. From version 4.0.0 
  - EUVD-2026-141476 CVE-2026-69178 9.1 · Media Manager TastyIgniter < 4.3.1 · published 2026-12-02T15:00 · TastyIgniter is an open-source online ordering, table reservation, and restaurant management system. Prior to version 4.
  - EUVD-2026-141499 CVE-2026-76099 9.0 · Docker mcp-gateway 0.9.3, < 0.43.1 · published 2026-12-02T15:44 · MCP Gateway allows easy and secure running and deployment of MCP servers. From version 0.9.3 to before version 0.43.1, t
  - EUVD-2026-141494 CVE-2026-76092 9.2 · Docker mcp-gateway 0.25.0, < 0.43.1 · published 2026-12-02T15:39 · MCP Gateway allows easy and secure running and deployment of MCP servers. From version 0.25.0 to before version 0.43.1, 
  - EUVD-2026-141867 CVE-2026-80326 9.3 · Ping Identity PingIDM 7.0.0 ≤7.0.4; Ping Identity PingIDM 8.1.0 ≤8.1.1; Ping Identity PingIDM 7.1.0 ≤7.1.6 · published 2026-12-02T21:32 · Improper Preservation of Permissions vulnerability in PingIDM allows a lower privileged user to bypass field-level acces
  - EUVD-2026-141864 CVE-2026-80325 9.3 · Ping Identity PingIDM 7.4.0 ≤7.4.3; Ping Identity PingIDM 8.0.0 ≤8.0.2; Ping Identity PingIDM 7.3.0 ≤7.3.3 · published 2026-12-02T21:32 · Incorrect Permission Assignment for Critical Resource vulnerability in PingIDM allows an authenticated user to use polic
  - EUVD-2026-141463 CVE-2026-142155 9.3 · CodeIgniter4 <4.7.5 · published 2026-12-02T14:37 · CodeIgniter4 before 4.7.5 has an upload validation bypass: the is_image and mime_in rules accept filenames whose trailin
  - EUVD-2026-141468 CVE-2026-142150 9.2 · CodeIgniter4 <4.7.6 · published 2026-12-02T14:37 · CodeIgniter4 before 4.7.6 contains an SQL injection vulnerability in Query::matchNamedBinds(), which substitutes named :
  - EUVD-2026-141403 CVE-2026-104695 9.8 · 3K Yazılım ve Bilişim Sistemleri Smart Mite Web Konsol <v1.1.0 · published 2026-12-02T13:27 · Improper neutralization of special elements used in an SQL command ('SQL injection') vulnerability in 3K Yazılım ve Bili
  - EUVD-2026-141679 CVE-2026-142327 9.1 · ArtalkJS Artalk ≤2.10.1 · published 2026-12-02T16:48 · Artalk through 2.10.1 contains an authentication bypass vulnerability that allows remote attackers to take over administ
  - EUVD-2026-141827 CVE-2026-138114 9.1 · Devolutions Server <2026.3.16; Devolutions Server <2026.2.26 · published 2026-12-02T21:32 · Improper authentication in the login feature in Devolutions Server 2026.3.15.0 and earlier allows an unauthenticated att
  - EUVD-2026-141813 CVE-2026-18543 9.3 · Fortra GoAnywhere MFT <7.10.3 · published 2026-12-02T21:32 · GoAnywhere MFT contains a stored cross-site scripting (XSS) vulnerability in the Recent Web User Logins dashboard gadget
  - EUVD-2026-141890 CVE-2026-136858 9.1 · JetBrains TeamCity <2026.3, 2026.2.3, 2026.1.7 · published 2026-12-02T21:18 · In JetBrains TeamCity before 2026.3, 2026.2.3, 2026.1.7 authentication bypass during agent registration allowed takeover
  - EUVD-2026-141576 CVE-2026-142254 9.1 · LimeSurvey ≤7.12.1+261125 · published 2026-12-02T16:49 · LimeSurvey through 7.12.1+261125 contains an improper expiration check in Authentication::newPassword() that allows unau
  - EUVD-2026-141859 CVE-2026-141353 10.0 · National Aeronautics and Space Administration (NASA) Trick Simulation Environment <25.1.0 · published 2026-12-02T21:32 · NASA Trick Simulation Environment prior to version 25.1.0 enables the "variable server" function by default with no auth
  - EUVD-2026-140775 CVE-2026-118856 9.1 · Semtech AirLink OS <6.1.0.39 · published 2026-12-01T22:58 · Semtech AOS trusts root certificates that chain to eight eMudhra intermediate certificate authority (CA) certificates wh
  - EUVD-2026-141247 CVE-2026-136043 9.8 · weptile Mobile App for WooCommerce ≤0.5.1 · published 2026-12-02T12:09 · Incorrect Privilege Assignment vulnerability in ShopApper Mobile App for WooCommerce mobile-app-for-woocommerce allows P
  - EUVD-2026-141591 CVE-2026-142239 9.1 · SimpleSAMLphp Saml2 5.0.0 <5.0.14; SimpleSAMLphp Saml2 6.3.0 <6.3.5; SimpleSAMLphp Saml2 7.0.0-rc1 <7.0.0-rc6 · published 2026-12-02T16:50 · SimpleSAMLphp SAML2 library before 5.0.14, 6.1.11, 6.2.9, 6.3.5, and 7.0.0-rc6 contains a signature verification bypass 
  - EUVD-2026-140859 CVE-2026-131965 9.8 · Unknown ActivityPub 8.0.0 <9.4.4 · published 2026-12-02T06:00 · The ActivityPub WordPress plugin before 9.4.4 does not properly validate the remote media it caches when displaying comm
  - EUVD-2026-140926 CVE-2026-136666 9.3 · Wireless Tsukamoto Co., Ltd. WTW-NEKO ≤4.9.63.0 · published 2026-12-02T07:20 · WTW-NEKO provided by Wireless Tsukamoto CO., LTD. uses hard-coded credentials, which may allow an attacker to obtain adm
  - EUVD-2026-141153 CVE-2026-142005 9.8 · Wren Security Wren:AM <15.3.1 · published 2026-12-02T10:03 · Wren:AM up to and including 15.3.0 deserializes the jato.clientSession request parameter of the legacy JATO user interfa
  - EUVD-2026-141384 CVE-2026-132092 9.3 · djangoproject Django 5.2 <5.2.20; djangoproject Django 6.1 <6.1.4; djangoproject Django 6.0 <6.0.11 · published 2026-12-02T13:21 · An issue was discovered in Django 6.1 before 6.1.4, 6.0 before 6.0.11, and 5.2 before 5.2.20. The `range` and `in` looku
  - EUVD-2026-141585 CVE-2026-142245 9.1 · getkin kin-openapi ≤0.153.0 · published 2026-12-02T16:49 · kin-openapi through 0.153.0 contains an authentication bypass vulnerability that allows unauthenticated attackers to ski
  - EUVD-2026-141738 CVE-2026-142487 9.3 · joinly-ai joinly 0.3.2 <0.5.4 · published 2026-12-02T17:42 · Joinly 0.3.2 before 0.5.4 contains an unsafe reflection vulnerability in the MCP server that allows unauthenticated netw
  - EUVD-2026-141687 CVE-2026-142319 9.2 · kyantech Palmr ≤3.3.2-beta · published 2026-12-02T16:48 · Palmr through 3.3.2-beta contains a missing authentication vulnerability in the adminPreValidation hook that allows unau
  - EUVD-2026-141736 CVE-2026-142489 9.3 · weborf <1.8 · published 2026-12-02T17:42 · Weborf before 1.8 contains a CRLF injection vulnerability in auth_check_request() in auth.c that allows unauthenticated 
  - EUVD-2026-141587 CVE-2026-142243 9.2 · ncarlier webhookd 1.21.0 <1.22.1 · published 2026-12-02T16:49 · Ncarlier webhookd from 1.21.0 before 1.22.1 contains a path traversal vulnerability in ResolveScript() that allows remot
  - EUVD-2026-141531 CVE-2026-76812 9.3 · ondata ckan-mcp-server < 0.4.110 · published 2026-12-02T17:11 · CKAN MCP Server is a tool for querying CKAN open data portals. Prior to version 0.4.110, on the project's shipped HTTP d
  - EUVD-2026-141132 CVE-2026-119231 9.1 · pikocode 3D Print Pricing Calculator FREE ≤1.4.8.9 · published 2026-12-02T09:28 · The 3D Print Pricing Calculator plugin for WordPress is vulnerable to limited file deletion due to insufficient file pat
  - EUVD-2026-141337 CVE-2026-126756 9.8 · webilia Listdom: AI-powered Business Directory with Classifieds Ads Listings ≤6.4.0 · published 2026-12-02T11:30 · The Listdom: AI-powered Business Directory with Classifieds Ads Listings plugin for WordPress is vulnerable to Deseriali
  - EUVD-2026-140791 CVE-2026-141591 9.2 · zcaceres mcp-fetch-server 1.1.0 <1.2.0 · published 2026-12-02T01:08 · mcp-fetch-server 1.1.0 before 1.2.0 contains a server-side request forgery vulnerability in validateUrl and validateReso
exploited listing, updated in the window: 0 record(s)
already in cves_seen (1): CVE-2026-137330 (2026-12-02)

# Revised advisories behind covered entries — 3 changed of 116 watched (20 seeded, 1 unreadable, 92 unchanged)

Each page below is cited by the named entry and changed since the fire named read it. The fresh read is in this run's cache (`fetch_source.py --run <run-id> extract <URL>` serves it without a download). Triage each on its added lines first: return an `update-of:<entry-id>` item only when the change moves what a defender does (exploitation status or attribution, a fixed version added or replaced, newly affected products or versions, severity, a workaround withdrawn), after checking the entry does not already carry it, and name the revision as the page prints it. Navigation, styling and re-dated boilerplate are dropped. Removed lines are counted, never stored (a snapshot keeps line hashes only, so no file holds the old text): compare the added lines with the entry's own wording, and `--grep` the cached page for the rest (`fetch_source.py --run <run-id> --grep '<regex>' cached <URL>`). Record the outcome in one source_ledger row `{ id: revision-watch, attempted: true, in_horizon_items: <changed>, returned: <items>, note: "<host>: <one-word reason>; …" }`.

## https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39639
entries 2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce · +5/−4 lines since 2026-12-02T1611Z-intel (2026-12-02)
  + | **Updated on:** | 2026-12-02 |
  + 2026-12-02: Fixed versions released for VMware Tanzu for Apache Kafka on Tanzu Platform (11.0.2, 10.4.6).
  + 02 December 2026
  + | VMware Tanzu for Apache Kafka on Tanzu Platform (kafka-tile) | Before 11.0.2 and 10.4.6 (OpenJDK 21.0.13+11 and 25.0.5.0.2+5 in the Kafka image) | 11.0.2, 10.4.6 | OpenJDK 21.0.13.1+5 and 25.0.5.1+5 in the Kafka image 
  + - VMware Tanzu for Apache Kafka on Tanzu Platform 11.0.2, 10.4.6

## https://ccb.belgium.be/advisories/warning-six-new-danfoss-vulnerabilities-refrigeration-controllers-risk-immediate-action
entries 2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack · +1/−0 lines since 2026-12-02T2049Z-intel (2026-12-02) · no signal words
  + Published Time: Tue, 01 Dec 2026 13:13:18 GMT

## https://support.quest.com/kace-systems-management-appliance/kb/4385046/quest-kace-response-to-cve-2026-109618-and-cve-2026-109619-php2shell
entries 2026-10-29/php2shell-trend-micro-apex-quest-kace-netapp-ontap · +2/−5 lines since 2026-12-02T2049Z-intel (2026-12-02) · no signal words
  + No results for undefined
  + © ALL RIGHTS RESERVED.

Unreadable this fire (the snapshot keeps the last good read; open one by hand only when its entry's exploitation or fix status rests on it): https://www.baselland.ch/politik-und-behorden/direktionen/sicherheitsdirektion/amt_fuer_migration/bewilligungen/faq-data/ (fetch_source: all transports failed for https://www.baselland.ch/politik-und-behorden/direktionen/sicherheitsdirektion/amt_fuer_migration/bewilligungen/faq-data)

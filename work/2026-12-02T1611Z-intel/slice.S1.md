# Your mission (S1)

Which vulnerabilities entered *confirmed* in-the-wild exploitation in-window? Which new flaws carry the imminent-exploitation profile (pre-auth, internet-exposed class, public PoC, scanning)? For every scheduled multi-product release in the window (Patch Tuesday, Oracle, SAP, Adobe, Fortinet, Ivanti, Cisco bundles, a CERT's multi-product bundle), which CVEs are exploited, publicly disclosed, or pre-auth network-reachable at CVSS ≥ 9.0? Each returns as an item or with a one-line drop reason, read from the vendor's own structured table (risk matrix, CSAF, update guide). Did a vendor or CERT revise an advisory a recent entry cites (replaced hotfix, new exploitation status, incomplete fix)? The revision watch at the end of your slice answers it mechanically: every cited advisory that changed since an earlier fire read it, with the lines the publisher added. Each one that moves what a defender does is an `update-of` item. Watchlisted products (the definition's § Organization watchlist duties). Shape: exploitation ground truth first (KEV, EUVD), then advisories and exploit research. Every candidate CVE pivots to the vendor advisory for component, prerequisites, affected and fixed versions, exploitation status with the named cluster, and passages.

# Slice S1 — 34 records (window 24 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row).

## advisories-ncsc-nl — NCSC-NL — Security Advisories [essential/active, essential, lookback 24 h, rss, rel A]
url https://advisories.ncsc.nl/rss/advisories
probe: quiet, 0 unseen in-window item(s), 1 triaged and dropped by an earlier fire — 1 in-window item(s), all already cited or triaged by an earlier fire

## anssi-fr — ANSSI / CERT-FR [essential/active, essential, lookback 24 h, api, rel A]
url https://www.cert.ssi.gouv.fr/ · feed https://www.cert.ssi.gouv.fr/feed/
probe: new, 4 unseen in-window item(s), 1 already cited
  - 2026-12-01 Multiples vulnérabilités dans OpenOffice (01 décembre 2026) <https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1649/>
  - 2026-12-01 Vulnérabilité dans Samba (01 décembre 2026) <https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1650/>
  - 2026-12-01 Multiples vulnérabilités dans les produits Foxit (01 décembre 2026) <https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1647/>
  - 2026-12-01 Multiples vulnérabilités dans Citrix XenServer (01 décembre 2026) <https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1651/>
notes …record every fire instead of waiting for rotation (40 dated items, newest 2026-12-01). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## bsi-de — BSI Germany — CERT-Bund WID [essential/active, essential, lookback 24 h, rss, rel A]
url https://wid.cert-bund.de/content/public/securityAdvisory/rss
probe: new, 24 unseen in-window item(s), 36 triaged and dropped by an earlier fire · the feed reaches back only to 2026-12-02T11:28Z: read the listing for what the source published between the lookback start and then
  - 2026-12-02 [UPDATE] [hoch] TianoCore EDK2 PXE Treiber: Schwachstelle ermöglicht Ausführen von beliebigem Programmcode und DoS <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-4136>
  - 2026-12-02 [UPDATE] [hoch] Dell Secure Connect Gateway: Mehrere Schwachstellen <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-4842>
  - 2026-12-02 [UPDATE] [hoch] Microsoft Windows: Mehrere Schwachstellen <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-4478>
  - 2026-12-02 [NEU] [mittel] PJSIP: Mehrere Schwachstellen ermöglichen Denial of Service <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-4942>
  - 2026-12-02 [NEU] [mittel] Laravel: Mehrere Schwachstellen <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-4941>
  - 2026-12-02 [NEU] [mittel] nginx-ui: Mehrere Schwachstellen <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-4940>
  - 2026-12-02 [NEU] [hoch] IBM SPSS: Mehrere Schwachstellen <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-4939>
  - 2026-12-02 [UPDATE] [mittel] Linux Kernel: Mehrere Schwachstellen <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-3588>
  - 2026-12-02 [UPDATE] [hoch] Linux Kernel: Mehrere Schwachstellen <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-3211>
  - 2026-12-02 [UPDATE] [mittel] Linux Kernel: Mehrere Schwachstellen <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-2832>
  - 2026-12-02 [UPDATE] [hoch] Linux Kernel: Mehrere Schwachstellen <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-1691>
  - 2026-12-02 [UPDATE] [hoch] Linux Kernel: Mehrere Schwachstellen <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2025-2929>
  - … 12 more in work/<run-id>/probe.json
notes … (v4.25): the bsi-rss feed is capped at 250 items, which on 2026-11-23 covered only 09:55 to 12:37 UTC; use per-advisory csaf reads for the rest of a busy day. | 2026-12-02 (platform review): F5 and Juniper portals are unreadable to every transport, BeyondTrust's to all but a funded reader. Find their advisories here, then `bsi-csaf <WID-SEC-ID>` gives products, CVEs and the vendor reference URLs.

## cert-eu — CERT-EU [essential/active, essential, lookback 24 h, api, rel A]
url https://cert.europa.eu/publications/security-advisories
notes …ories back to Jan 2026. The direct-URL bridge on /publications/security-advisories is the DEAD rung (JS-rendered listing, empty <main>). Also a content-type point that explains the long zero-contribution streak: CERT-EU's advisory series is exclusively vendor-vulnerability bulletins, so the incidents/regulator sweep will structurally never credit this source; it belongs to the vulnerability sweep.

## cert-pl — CERT Polska / NASK [essential/active, essential, lookback 24 h, rss, rel A]
url https://cert.pl/en/news/ · feed https://cert.pl/en/rss.xml
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-01

## cisa-advisories — CISA Cybersecurity Advisories [essential/active, essential, lookback 24 h, bridge, rel A]
url https://www.cisa.gov/news-events/cybersecurity-advisories · feed https://www.cisa.gov/cybersecurity-advisories/all.xml · recipe `cisa csaf-recent 10`
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-01

## cisa-kev — CISA Known Exploited Vulnerabilities Catalog [essential/active, essential, lookback 24 h, api, rel A]
url https://www.cisa.gov/known-exploited-vulnerabilities-catalog
notes ….08.18 and the four 2026-08-18 additions; the feed path works when every cisa.gov HTML path 403s. | 2026-09-30 (v4.18): KEV stays on `cisa-kev`, which reads in-container with no reader. CLAUDE.md now allows WebFetch on cisa.gov pages that have no structured recipe (news, alerts, directives), so the older 'Do NOT call WebFetch on cisa.gov' line applies to the KEV feed only. (2026-09-30T0634Z-audit)

## enisa-euvd — ENISA EU Vulnerability Database (EUVD) [essential/active, essential, lookback 24 h, api, rel A]
url https://euvd.enisa.europa.eu/ · recipe `enisa-euvd recent exploited`
notes … exploited list; the exploited=true search parameter returns nothing, and a search?text=<CVE> can return an unrelated record, so read the aliases field. | 2026-11-17 intel run: `url --direct 'https://euvdservices.enisa.europa.eu/api/search?fromScore=9&toScore=10&fromDate=YYYY-MM-DD&toDate=YYYY-MM-DD&page=0&size=100'` returns every record at 9.0+ in a window; `recent criticals` returns only 4 rows.

## ncsc-ch-security-hub — NCSC Switzerland — Cyber Security Hub (CSH) / GovCERT.ch [essential/active, essential, lookback 24 h, api, rel A]
url https://security-hub.ncsc.admin.ch/#/dashboard
notes … moves again. | 2026-10-02 (2026-10-02T0404Z-intel): `ncsc-csh recent N` posts that were never edited have no lastModified key (use .get('lastModified')); post URLs follow https://security-hub.ncsc.admin.ch/#/posts/<id>. | 2026-11-17 intel run: `ncsc-csh recent 25` exposes edits through each post's `history` and `lastModified` (posts edited without new ids); compare lastModified, not only created.

## ncsc-uk — NCSC UK [essential/active, essential, lookback 24 h, bridge, rel A]
url https://www.ncsc.gov.uk/section/keep-up-to-date/reports-advisories · feed https://www.ncsc.gov.uk/api/1/services/v1/all-rss-feed.xml
probe: new, 1 unseen in-window item(s), 1 triaged and dropped by an earlier fire
  - 2026-12-02 NCSC advises urgent action on migration to post-quantum cryptography <https://www.ncsc.gov.uk/news/ncsc-advises-urgent-action-on-migration-to-post-quantum-cryptography>
notes …log, none incident- or advisory-shaped. | 2026-10-09 (2026-10-09T0255Z-intel): `extract` returns the raw HTML page for news items; the article text is in the body markup and reads after tag stripping.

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
probe: quiet, 0 unseen in-window item(s), 1 already cited — 1 in-window item(s), all already cited or triaged by an earlier fire

## esentire — eSentire (Threat Response Unit / TRU) [standard/active, new, lookback 24 h, webfetch, rel B]
url https://www.esentire.com/security-advisories · feed https://www.esentire.com/security-advisories/rss
probe: new, 1 unseen in-window item(s)
  - 2026-12-01 Increase in ARTEX and Other Autonomous Penetration Testing Framework Usage <https://www.esentire.com/security-advisories/increase-in-artex-and-other-autonomous-penetration-testing-framework-usage>
notes …record every fire instead of waiting for rotation (60 dated items, newest 2026-12-01). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## fbi-cyber-alerts — Federal Bureau of Investigation (Cyber Division) [standard/active, new, lookback 62 h, bridge, rel A]
url https://www.ic3.gov/PSA · feed https://www.ic3.gov/PSA/rss
probe: new, 1 unseen in-window item(s)
  - 2026-12-01 Investment Fraud Scheme Involving Cryptocurrency and Travel to Europe <https://www.ic3.gov/PSA/2026/PSA261201>
notes … record every fire instead of waiting for rotation (5 dated items, newest 2026-12-01). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## mysites-guru — mySites.guru (Joomla/WordPress fleet security) [standard/active, new, lookback 24 h, rss, rel B]
url https://mysites.guru/blog/ · feed https://mysites.guru/rss.xml
probe: new, 1 unseen in-window item(s), 4 triaged and dropped by an earlier fire
  - 2026-12-02 RSForm!Pro 3.5.0 Fixes Guessable Upload Links, but Only Once You Switch It On <https://mysites.guru/blog/rsform-pro-3-5-0-security-release/>
notes …udits (2026-07-26, 08-02, 08-24) recovered a miss from this stream. `https://mysites.guru/rss.xml` returns HTTP 200 with dated items over direct transport (verified 2026-08-24). Do NOT re-pin to jina.

## pwn-ai — PWN.AI (Nigusu Kasahun) [standard/candidate, new, lookback 62 h, webfetch, rel B]
url https://pwn.ai/blog/ · recipe `sitemap https://pwn.ai/sitemap.xml --prefix https://pwn.ai/blog/`
probe: new, 9 unseen in-window item(s), 1 already cited (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date) · the feed reaches back only to 2026-12-02T13:10Z: read the listing for what the source published between the lookback start and then
  - 2026-12-02 kvmescape <https://pwn.ai/blog/kvmescape>
  - 2026-12-02 pwnescape <https://pwn.ai/blog/pwnescape>
  - 2026-12-02 imagemagick from arbitrary file read to rce in every policy zeroday <https://pwn.ai/blog/imagemagick-from-arbitrary-file-read-to-rce-in-every-policy-zeroday>
  - 2026-12-02 firecracker escape <https://pwn.ai/blog/firecracker-escape>
  - 2026-12-02 chrome escape <https://pwn.ai/blog/chrome-escape>
  - 2026-12-02 click2shell <https://pwn.ai/blog/click2shell>
  - 2026-12-02 the search for agi through security and novelity <https://pwn.ai/blog/the-search-for-agi-through-security-and-novelity>
  - 2026-12-02 select your own origin spoofing chrome s address bar with native ui <https://pwn.ai/blog/select-your-own-origin-spoofing-chrome-s-address-bar-with-native-ui>
  - 2026-12-02 cve 2025 54322 zeroday unauthenticated root rce affecting 70 000 hosts <https://pwn.ai/blog/cve-2025-54322-zeroday-unauthenticated-root-rce-affecting-70-000-hosts>
notes …te to active after 3 runs with content contribution. | 2026-11-23 run (2026-11-23T0355Z-intel): primary for the Ghostscript CVE-2026-125396 Upload2Shell entry (published); research page reads cleanly with extract; no feed. | 2026-12-02 (platform review, v4.40): health_cmd is a sitemap scoped to the publication path, so plan_sweep probes this feedless source and source_health reads the same listing

## trustwave-spiderlabs — LevelBlue (formerly Trustwave) SpiderLabs [standard/active, new, lookback 24 h, webfetch, rel B]
url https://www.levelblue.com/blogs/spiderlabs-blog · feed https://www.levelblue.com/blogs/spiderlabs-blog/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-02 BEC Attack Trends 2026: Industry Targeted, Executive Name Tricks, and Follow-up Emails <https://www.levelblue.com/blogs/spiderlabs-blog/bec-attack-trends-2026-industry-targeted-executive-name-tricks-and-follow-up-emails>
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## yeswehack — YesWeHack — Vulnerability Intelligence [standard/candidate, new, lookback 86 h, webfetch, rel B]
url https://www.yeswehack.com/blog · feed https://www.yeswehack.com/feed
probe: new, 2 unseen in-window item(s)
  - 2026-12-01 7 Bug Bounty tools every hunter needs in the age of AI <https://www.yeswehack.com/en/blog/top-7-hacking-tools-ai>
  - 2026-11-30 Java4Shell, Orange Tsai scores one for the humans, Sam Curry and Shubham Shah join forces – ethical hacker news roundup <https://www.yeswehack.com/en/blog/java4shell-orange-tsai-curry-shah>
notes …record every fire instead of waiting for rotation (60 dated items, newest 2026-12-01). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## patchstack — Patchstack (WordPress vulnerability research and exploitation telemetry) [standard/active, new, lookback 24 h, rss, rel B]
url https://patchstack.com/articles/ · feed https://patchstack.com/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-02 Bring a friend, get up to $50: the new Patchstack referral program <https://patchstack.com/articles/patchstack-referral-program-intro/>
notes …leanly. | 2026-11-29 intel run: the article of 2026-11-27 on WP Rocket CVE-2026-125812 (exploitation observed by Patchstack telemetry) was the primary of a published entry; `extract` reads it cleanly.

## cccs-alerts — Canadian Centre for Cyber Security, alerts and advisories feed [standard/active, new, lookback 24 h, rss, rel A]
url https://www.cyber.gc.ca/en/alerts-advisories · feed https://www.cyber.gc.ca/api/cccs/atom/v1/get?feed=alerts_advisories&lang=en
probe: new, 1 unseen in-window item(s), 3 triaged and dropped by an earlier fire
  - 2026-12-02 Django security advisory (AV26-1219) <https://cyber.gc.ca/en/alerts-advisories/django-security-advisory-av26-1219>
notes …raw HTML with the text inside. | 2026-10-09 (2026-10-09T0255Z-intel): promoted candidate to active: cited by published entries from the promotion-due count in the state digest (sources.promotion_due).

## picus-security-blog — Picus Security Blog [standard/candidate, new, lookback 110 h, bridge, rel B]
url https://www.picussecurity.com/resource/blog · recipe `sitemap https://www.picussecurity.com/sitemap.xml --prefix https://www.picussecurity.com/resource/blog/`
probe: new, 1 unseen in-window item(s) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-11-30 nginx2root cve 2026 123007 and four other nginx rce flaws explained <https://www.picussecurity.com/resource/blog/nginx2root-cve-2026-123007-and-four-other-nginx-rce-flaws-explained>
notes …urce` lists the posts. | 2026-12-02 (platform review, v4.40): health_cmd is a sitemap scoped to the publication path, so plan_sweep probes this feedless source and source_health reads the same listing

## ubuntu-usn — Ubuntu Security Notices (Canonical) [standard/active, new, lookback 24 h, rss, rel A]
url https://ubuntu.com/security/notices · feed https://ubuntu.com/security/notices/rss.xml
probe: partial, 0 unseen in-window item(s), 10 triaged and dropped by an earlier fire — every item the feed holds is cited or triaged, but it reaches back only to 2026-12-02T04:23Z · the feed reaches back only to 2026-12-02T04:23Z: read the listing for what the source published between the lookback start and then
notes … kernel rows the store covers (Java4Shell USNs of 2026-11-18, nginx USN-9159-1 of 2026-11-19). The RSS feed parses with dated items on the direct transport; the per-CVE page https://ubuntu.com/security/CVE-<id> lists fixed builds per release and reads with `extract`. | 2026-11-24 intel fire (v4.25): promoted candidate to active: cited by 3 or more distinct runs (state digest sources.promotion_due)

## github-blog-git — GitHub Blog (Git security announcements) [standard/active, rotation, lookback 110 h, bridge, rel A]
url https://github.blog/open-source/git/
notes …b Enterprise Server builds; the 2026-11-10 release was dropped by one fire and missed by the rest because no source in the store follows Git itself. | Fetch: `extract <URL>` of the announcement post. | Added 2026-11-14 as a candidate (promote to active after 3 contributing runs). | 2026-11-15: promoted to active, cited by published entries from 3 or more distinct runs (state digest promotion_due).

## plone-security-announcements — Plone community security announcements [standard/candidate, rotation, lookback 110 h, bridge, rel A]
url https://community.plone.org/t/plone-security-hotfix-20261110/23313
notes …Added 2026-11-12 (S1): the Plone security team announces fixes and pre-announcements on community.plone.org (the 2026-11-10 hotfix and the 2026-11-02 pre-announcement); `extract` reads the posts and the five GitHub advisories they link. Candidate for the CMS sweep; promote to active after 3 contributing runs.

## realvnc-security-advisories — RealVNC Help Center security advisories [standard/candidate, rotation, lookback 114 h, jina, rel A]
url https://help.realvnc.com/hc/en-us/articles/40824627217949-Security-Advisory-UDP-based-connection-vulnerability
notes …Added 2026-11-28 (S1): first-party advisory RVNC-2026-001 for remote-access software; `extract` falls through to the jina reader for this host, so the record keeps fetch_method jina until a direct transport reads it. Cited by the 2026-11-28 RealVNC entry. Candidate: promote to active after 3 contributing runs.

## redhat-product-security-cve — Red Hat Product Security (CVE pages and RHSA errata) [standard/active, rotation, lookback 110 h, bridge, rel A]
url https://access.redhat.com/security/cve/cve-2026-123710
notes …ccess.redhat.com/hydra/rest/securitydata/cve/<CVE>.json and security.access.redhat.com/data/csaf/v2/vex/<year>/<cve>.json; `extract` drops CVE and fix lists on errata pages, use `url --direct` there. | Added 2026-11-14 as a candidate (promote to active after 3 contributing runs). | 2026-11-15: promoted to active, cited by published entries from 3 or more distinct runs (state digest promotion_due).

## danfoss-security-advisories — Danfoss security advisories (vendor PSIRT, coordinated vulnerability disclosure) [standard/candidate, rotation, lookback 86 h, bridge, rel A]
url https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/
notes …2026-11-21 added as a candidate: First-party CVE and fix status for the Danfoss AK-SM/AK-SC refrigeration controllers that the store covers as an exploited campaign: DSA-2026-12-01 and -02 (2026-11-20) carried CVE ids and no-fix statements for the AK-SM 8xxA and legacy controllers. Reads cleanly with `extract` per advisory.

## debian-security-tracker — Debian Security Tracker [standard/active, rotation, lookback 90 h, bridge, rel A]
url https://security-tracker.debian.org/tracker/ · recipe `extract https://security-tracker.debian.org/tracker/CVE-2026-99362`
notes … flaws (the debian-lts-announce messages sit behind an Anubis challenge for the bridge transports; WebFetch reads them). Cited by the 2026-11-29 NFS2ROOT update. Candidate: promote to active after 3 contributing runs. | 2026-11-29 (2026-11-29T1406Z-audit): promoted candidate -> active: the state digest's promotion_due counts six contributing runs citing its per-CVE pages before the record existed.

## msrc-blog — Microsoft Security Response Center (MSRC) [standard/active, rotation, lookback 86 h, webfetch, rel A]
url https://www.microsoft.com/en-us/msrc/blog
notes …h per-post URLs (listing is an SPA shell, no working RSS). | 2026-10-13 (S1): the old msrc.microsoft.com/blog URL now 301-redirects to www.microsoft.com/en-us/msrc/blog; url updated in place; no in-window post. | 2026-11-10: 2026-11-10: `msrc.microsoft.com/blog/feed` returned 0 bytes in a probe when the jina key pool answered HTTP 402; retry after the pool is refilled or read posts with `extract`.

## searchlight-cyber — Searchlight Cyber [standard/active, rotation, lookback 86 h, webfetch, rel B]
url https://slcyber.io/research-center/
notes …07) and no article list by extract or raw fetch; may need a sitemap or a site: WebSearch probe. | 2026-10-06 (S1): `extract https://slcyber.io/research-center/` returns hrefs /research/<slug>; dates are only on the article pages. | 2026-10-25 (S1): `extract` of the listing shows no hrefs; raw `url https://slcyber.io/research-center/` exposes /research/<slug> hrefs, dated only on the article pages.

## cisa-directives — CISA Directives [standard/active, rotation, lookback 62 h, webfetch, rel A]
url https://www.cisa.gov/news-events/directives · recipe `sitemap https://www.cisa.gov/default/sitemap.xml --prefix https://www.cisa.gov/news-events/directives/`
probe: stale-feed — 2026-09-14
notes …s it relevant (12:31Z sweep); it reports webfetch-only only while the pool is empty. (2026-09-30T0634Z-audit) | 2026-11-17 intel run: the WebFetch listing carries no dates; each directive page must be drilled for its date. | 2026-12-02 (platform review, v4.40): health_cmd is a sitemap scoped to the publication path, so plan_sweep probes this feedless source and source_health reads the same listing

## hadrian-labs — Hadrian [standard/active, rotation, lookback 62 h, bridge, rel B]
url https://hadrian.io/blog
notes …15: second consecutive marketing-only sweep (2026-11-15); demotion candidate if the next sweep is also quiet. | 2026-11-22: third consecutive sweep returning marketing only (funding, guides): demotion candidate if the next sweep is also quiet. | 2026-11-30 (S1): fourth consecutive sweep returning product marketing only (newest 2026-11-24); demote if a fifth sweep returns nothing security-relevant.

# Revised advisories behind covered entries — 0 changed of 92 watched (91 seeded, 1 unreadable, 0 unchanged)

No cited advisory changed since an earlier fire read it. Nothing to triage here.

Unreadable this fire (the snapshot keeps the last good read; open one by hand only when its entry's exploitation or fix status rests on it): https://www.baselland.ch/politik-und-behorden/direktionen/sicherheitsdirektion/amt_fuer_migration/bewilligungen/faq-data/ (fetch_source: all transports failed for https://www.baselland.ch/politik-und-behorden/direktionen/sicherheitsdirektion/amt_fuer_migration/bewilligungen/faq-data)

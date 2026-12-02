# Your mission (S1)

Which vulnerabilities entered *confirmed* in-the-wild exploitation in-window? Which new flaws carry the imminent-exploitation profile (pre-auth, internet-exposed class, public PoC, scanning)? For every scheduled multi-product release in the window (Patch Tuesday, Oracle, SAP, Adobe, Fortinet, Ivanti, Cisco bundles, a CERT's multi-product bundle), which CVEs are exploited, publicly disclosed, or pre-auth network-reachable at CVSS ≥ 9.0? Each returns as an item or with a one-line drop reason, read from the vendor's own structured table (risk matrix, CSAF, update guide). Did a vendor or CERT revise an advisory a recent entry cites (replaced hotfix, new exploitation status, incomplete fix)? The revision watch at the end of your slice answers it mechanically: every cited advisory that changed since an earlier fire read it, with the lines the publisher added. Each one that moves what a defender does is an `update-of` item. Watchlisted products (the definition's § Organization watchlist duties). Shape: exploitation ground truth first (KEV, EUVD), then advisories and exploit research. Every candidate CVE pivots to the vendor advisory for component, prerequisites, affected and fixed versions, exploitation status with the named cluster, and passages.

# Slice S1 — 33 records (window 24 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row).

## advisories-ncsc-nl — NCSC-NL — Security Advisories [essential/active, essential, lookback 24 h, rss, rel A]
url https://advisories.ncsc.nl/rss/advisories
probe: quiet, 0 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items advisories-ncsc-nl` lists them) — 1 in-window item(s), all already cited or triaged by an earlier fire

## anssi-fr — ANSSI / CERT-FR [essential/active, essential, lookback 24 h, api, rel A]
url https://www.cert.ssi.gouv.fr/ · feed https://www.cert.ssi.gouv.fr/feed/
probe: new, 8 unseen in-window item(s), 1 already cited, 4 triaged and dropped by an earlier fire (`--items anssi-fr` lists them)
  - 2026-12-02 Vulnérabilité dans les produits Atlassian (02 décembre 2026) <https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1652/>
  - 2026-12-02 Vulnérabilité dans OpenOffice (02 décembre 2026) <https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1654/>
  - 2026-12-02 Multiples vulnérabilités dans Google Chrome (02 décembre 2026) <https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1653/>
  - 2026-12-02 Multiples vulnérabilités dans les produits Elastic (02 décembre 2026) <https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1659/>
  - 2026-12-02 Multiples vulnérabilités dans OpenSSL (02 décembre 2026) <https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1656/>
  - 2026-12-02 Multiples vulnérabilités dans Mattermost Server (02 décembre 2026) <https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1657/>
  - 2026-12-02 Multiples vulnérabilités dans Laravel (02 décembre 2026) <https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1658/>
  - 2026-12-02 Multiples vulnérabilités dans Mitel MiCollab (02 décembre 2026) <https://www.cert.cyber.gouv.fr/alerte/CERTFR-2026-ALE-018/>
notes …record every fire instead of waiting for rotation (40 dated items, newest 2026-12-01). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## bsi-de — BSI Germany — CERT-Bund WID [essential/active, essential, lookback 24 h, rss, rel A]
url https://wid.cert-bund.de/content/public/securityAdvisory/rss
probe: new, 12 unseen in-window item(s), 48 triaged and dropped by an earlier fire (`--items bsi-de` lists them) · the feed reaches back only to 2026-12-02T11:28Z: read the listing for what the source published between the lookback start and then
  - 2026-12-02 [NEU] [mittel] IBM AIX und VIOS: Mehrere Schwachstellen <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-4938>
  - 2026-12-02 [UPDATE] [hoch] Linux Kernel: Mehrere Schwachstellen <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-2852>
  - 2026-12-02 [UPDATE] [mittel] MIT Kerberos: Schwachstelle ermöglicht nicht spezifizierten Angriff <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-1900>
  - 2026-12-02 [UPDATE] [hoch] Linux Kernel: Mehrere Schwachstellen ermöglichen Denial of Service <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-1827>
  - 2026-12-02 [UPDATE] [hoch] Linux Kernel: Mehrere Schwachstellen <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-2077>
  - 2026-12-02 [UPDATE] [mittel] GNU libc: Mehrere Schwachstellen <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-1300>
  - 2026-12-02 [UPDATE] [mittel] Linux Kernel: Mehrere Schwachstellen <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-1252>
  - 2026-12-02 [UPDATE] [mittel] Linux Kernel: Mehrere Schwachstellen <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-2970>
  - 2026-12-02 [UPDATE] [hoch] Linux Kernel: Mehrere Schwachstellen <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-2730>
  - 2026-12-02 [UPDATE] [mittel] Linux Kernel: Mehrere Schwachstellen <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-2527>
  - 2026-12-02 [UPDATE] [mittel] Linux Kernel: Mehrere Schwachstellen <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-2208>
  - 2026-12-02 [UPDATE] [mittel] Linux Kernel: Mehrere Schwachstellen ermöglichen nicht spezifizierten Angriff <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-2403>
notes … (v4.25): the bsi-rss feed is capped at 250 items, which on 2026-11-23 covered only 09:55 to 12:37 UTC; use per-advisory csaf reads for the rest of a busy day. | 2026-12-02 (platform review): F5 and Juniper portals are unreadable to every transport, BeyondTrust's to all but a funded reader. Find their advisories here, then `bsi-csaf <WID-SEC-ID>` gives products, CVEs and the vendor reference URLs.

## cert-eu — CERT-EU [essential/active, essential, lookback 24 h, api, rel A]
url https://cert.europa.eu/publications/security-advisories
notes …ories back to Jan 2026. The direct-URL bridge on /publications/security-advisories is the DEAD rung (JS-rendered listing, empty <main>). Also a content-type point that explains the long zero-contribution streak: CERT-EU's advisory series is exclusively vendor-vulnerability bulletins, so the incidents/regulator sweep will structurally never credit this source; it belongs to the vulnerability sweep.

## cert-pl — CERT Polska / NASK [essential/active, essential, lookback 24 h, rss, rel A]
url https://cert.pl/en/news/ · feed https://cert.pl/en/rss.xml
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-01

## cisa-advisories — CISA Cybersecurity Advisories [essential/active, essential, lookback 24 h, bridge, rel A]
url https://www.cisa.gov/news-events/cybersecurity-advisories · feed https://www.cisa.gov/cybersecurity-advisories/all.xml · recipe `cisa csaf-recent 10`
probe: new, 1 unseen in-window item(s)
  - 2026-12-02 Defense Critical Infrastructure Community Coordination Guide <https://www.cisa.gov/resources-tools/resources/defense-critical-infrastructure-community-coordination-guide>
notes …02 it carries the 2026-11-30 agentic-framework alert and the KEV-addition alerts, so no separate alerts feed is needed. The direct read works again, and the probe swept it as quiet in the 13:25Z fire.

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
probe: quiet, 0 unseen in-window item(s), 1 already cited — 1 in-window item(s), all already cited or triaged by an earlier fire

## chrome-releases — Chrome Releases (Security Updates) [standard/active, new, lookback 24 h, rss, rel A]
url https://chromereleases.googleblog.com/ · feed https://feeds.feedburner.com/GoogleChromeReleases · recipe `extract https://chromereleases.googleblog.com/search/label/Stable%20updates`
probe: new, 1 unseen in-window item(s), 5 triaged and dropped by an earlier fire (`--items chrome-releases` lists them)
  - 2026-12-02 Chrome Beta for iOS Update <https://chromereleases.googleblog.com/2026/12/chrome-beta-for-ios-update.html>
notes …m/2026/11/stable-channel-update-for-desktop.html) reads the full release notes. | 2026-11-23 run (2026-11-23T0355Z-intel): the post feed 302s: use the feedburner feed plus a raw url fetch on the post.

## infoguard-labs — InfoGuard Labs (Switzerland) [standard/active, new, lookback 24 h, rss, rel B]
url https://labs.infoguard.ch/ · feed https://labs.infoguard.ch/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-02 AI Ate My Autoruns <https://labs.infoguard.ch/posts/ai_ate_my_autoruns/>
notes …28, 61 d against the 60 d default); the blog has not moved, its listing shows eight posts at gaps of 6 to 53 days (2026-04-09 to 2026-09-28), so max_staleness_days is set to 110 for a low-cadence lab.

## pwn-ai — PWN.AI (Nigusu Kasahun) [standard/candidate, new, lookback 24 h, webfetch, rel B]
url https://pwn.ai/blog/ · recipe `sitemap https://pwn.ai/sitemap.xml --prefix https://pwn.ai/blog/`
probe: partial, 0 unseen in-window item(s), 1 already cited, 9 triaged and dropped by an earlier fire (`--items pwn-ai` lists them) — every item the feed holds is cited or triaged, but it reaches back only to 2026-12-02T13:10Z (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date) · the feed reaches back only to 2026-12-02T13:10Z: read the listing for what the source published between the lookback start and then
notes …te to active after 3 runs with content contribution. | 2026-11-23 run (2026-11-23T0355Z-intel): primary for the Ghostscript CVE-2026-125396 Upload2Shell entry (published); research page reads cleanly with extract; no feed. | 2026-12-02 (platform review, v4.40): health_cmd is a sitemap scoped to the publication path, so plan_sweep probes this feedless source and source_health reads the same listing

## rapid7-research — Rapid7 Research [standard/active, new, lookback 44 h, bridge, rel B]
url https://www.rapid7.com/blog/ · feed https://www.rapid7.com/rss.xml · recipe `url --direct https://www.rapid7.com/blog/rss/`
probe: new, 2 unseen in-window item(s)
  - 2026-12-02 Rapid7 Named a Leader in the 2026 Gartner® Magic Quadrant™ for Integrated Security Operations Center Systems <https://www.rapid7.com/blog/post/so-rapid7-named-leader-2026-gartner-magic-quadrant-integrated-security-operations-center-systems-isocs>
  - 2026-12-02 Untrusted Email to Browser Authority: Calendar Forgery and Stored XSS in Zimbra (Part 2) <https://www.rapid7.com/blog/post/ve-calendar-forgery-and-stored-xss-in-zimbra-part-2>
notes … through it. | 2026-12-01: the CVE-2026-125958 disclosure (2026-11-30) reads with `extract` and is the source of an update record on 2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline.

## vulncheck — VulnCheck [standard/active, new, lookback 40 h, webfetch, rel B]
url https://www.vulncheck.com/blog · feed https://www.vulncheck.com/feed/blog/atom.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-02 Anthropic Post-Quantum Cryptography Breakthrough <https://www.vulncheck.com/blog/anthropic-post-quantum-cryptography-breakthrough>
notes …record every fire instead of waiting for rotation (60 dated items, newest 2026-11-27). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## cccs-alerts — Canadian Centre for Cyber Security, alerts and advisories feed [standard/active, new, lookback 24 h, rss, rel A]
url https://www.cyber.gc.ca/en/alerts-advisories · feed https://www.cyber.gc.ca/api/cccs/atom/v1/get?feed=alerts_advisories&lang=en
probe: new, 2 unseen in-window item(s), 2 triaged and dropped by an earlier fire (`--items cccs-alerts` lists them)
  - 2026-12-02 [Control systems] Advantech security advisory (AV26-1221) <https://cyber.gc.ca/en/alerts-advisories/control-systems-advantech-security-advisory-av26-1221>
  - 2026-12-02 HPE security advisory (AV26-1220) <https://cyber.gc.ca/en/alerts-advisories/hpe-security-advisory-av26-1220>
notes …raw HTML with the text inside. | 2026-10-09 (2026-10-09T0255Z-intel): promoted candidate to active: cited by published entries from the promotion-due count in the state digest (sources.promotion_due).

## drupal-security — Drupal Security Team [standard/active, new, lookback 160 h, rss, rel A]
url https://www.drupal.org/security · feed https://www.drupal.org/security/all/rss.xml
probe: new, 40 unseen in-window item(s)
  - 2026-12-02 Access Filter - Critical - Access bypass - SA-CONTRIB-2026-379 <https://www.drupal.org/sa-contrib-2026-379>
  - 2026-12-02 Skribble Digital Signatur Integration - Moderately critical - Information disclosure - SA-CONTRIB-2026-378 <https://www.drupal.org/sa-contrib-2026-378>
  - 2026-12-02 Single directory component Embed - Moderately critical - Cross-site scripting - SA-CONTRIB-2026-377 <https://www.drupal.org/sa-contrib-2026-377>
  - 2026-12-02 Redirect Bulk - Moderately critical - Cross-site scripting - SA-CONTRIB-2026-376 <https://www.drupal.org/sa-contrib-2026-376>
  - 2026-12-02 Protected Download - Moderately critical - Information disclosure - SA-CONTRIB-2026-375 <https://www.drupal.org/sa-contrib-2026-375>
  - 2026-12-02 ECA Expression Language - Moderately critical - Expression injection - SA-CONTRIB-2026-374 <https://www.drupal.org/sa-contrib-2026-374>
  - 2026-12-02 Direct Checkout by URL - Moderately critical - Improper input validation - SA-CONTRIB-2026-373 <https://www.drupal.org/sa-contrib-2026-373>
  - 2026-12-02 Allowed Formats - Moderately critical - Access bypass - SA-CONTRIB-2026-372 <https://www.drupal.org/sa-contrib-2026-372>
  - 2026-12-02 Commerce KBC Paypage - Critical - Unsupported - SA-CONTRIB-2026-371 <https://www.drupal.org/sa-contrib-2026-371>
  - 2026-12-02 Webhook Receiver - Critical - Access bypass - SA-CONTRIB-2026-370 <https://www.drupal.org/sa-contrib-2026-370>
  - 2026-12-02 Translation Management Tool - Moderately critical - Access bypass - SA-CONTRIB-2026-369 <https://www.drupal.org/sa-contrib-2026-369>
  - 2026-12-02 Section Library - Moderately critical - Cross-site scripting - SA-CONTRIB-2026-368 <https://www.drupal.org/sa-contrib-2026-368>
  - … 28 more: `python3 tools/plan_sweep.py <run-id> --items drupal-security`
notes …SA body reads through the PSA feed (`feed https://www.drupal.org/security/psa/rss.xml`) and the core advisory feed `https://www.drupal.org/security/rss.xml`, and WebFetch returns summariser fragments.

## nextjs-blog — Next.js (Vercel) blog and security updates [standard/candidate, new, lookback 24 h, rss, rel A]
url https://nextjs.org/blog · feed https://nextjs.org/feed.xml
probe: new, 2 unseen in-window item(s)
  - 2026-12-02 Native Languages in Next.js <https://nextjs.org/blog/native-languages-in-nextjs>
  - 2026-12-02 Next.js 16.5 <https://nextjs.org/blog/next-16-5>
notes …-10-19 intel run (main): product blog whose feed is legitimately mostly non-security (the health check saw two security terms); only the security-update posts matter, so `content_scope: general-news`.

## ubuntu-usn — Ubuntu Security Notices (Canonical) [standard/active, new, lookback 24 h, rss, rel A]
url https://ubuntu.com/security/notices · feed https://ubuntu.com/security/notices/rss.xml
probe: new, 3 unseen in-window item(s), 7 triaged and dropped by an earlier fire (`--items ubuntu-usn` lists them) · the feed reaches back only to 2026-12-02T04:24Z: read the listing for what the source published between the lookback start and then
  - 2026-12-02 USN-8495-2: nghttp2 regression <https://ubuntu.com/security/notices/USN-8495-2>
  - 2026-12-02 USN-9415-1: GPGME vulnerability <https://ubuntu.com/security/notices/USN-9415-1>
  - 2026-12-02 USN-9414-1: FreeRDP vulnerabilities <https://ubuntu.com/security/notices/USN-9414-1>
notes … kernel rows the store covers (Java4Shell USNs of 2026-11-18, nginx USN-9159-1 of 2026-11-19). The RSS feed parses with dated items on the direct transport; the per-CVE page https://ubuntu.com/security/CVE-<id> lists fixed builds per release and reads with `extract`. | 2026-11-24 intel fire (v4.25): promoted candidate to active: cited by 3 or more distinct runs (state digest sources.promotion_due)

## karimi-honeypot-data — Adel Karimi (Perplexity), honeypot-data reports [standard/active, rotation, lookback 64 h, bridge, rel B]
url https://github.com/0x4D31/honeypot-data/tree/main/reports/php2shell · recipe `url --direct https://api.github.com/repos/0x4D31/honeypot-data/commits?path=reports&per_page=3`
notes … a transient transport failure; no recipe change. | 2026-11-29 intel fire (v4.25): health_cmd moved from `extract` of the GitHub blob page (which falls through to the empty jina reader pool and reports needs-content-fix) to the dated commits API `url --direct 'https://api.github.com/repos/0x4D31/honeypot-data/commits?path=reports&per_page=3'`, which reads with no credit (newest commit 2026-10-26).

## zdi — Zero Day Initiative [standard/active, rotation, lookback 64 h, webfetch, rel B]
url https://www.zerodayinitiative.com/blog/
notes …2Own); primary for its own disclosures but third-party products so not A. No status change (active). | 2026-09-15 intel run: zerodayinitiative.com/blog listing returned only monthly patch-Tuesday roundups, latest dated 2026-09-08, outside this run's window. | 2026-10-15 (S1): `extract` on the listing returns no posts and WebFetch works; the monthly security update review resolves under thezdi.com.

## arista-security-advisories — Arista Networks Security Advisories (incl. VeloCloud Orchestrator) [standard/active, rotation, lookback 40 h, bridge, rel A]
url https://www.arista.com/en/support/advisories-notices/security-advisory
notes …Added 2026-10-23 (2026-10-23T0256Z-intel): S1 candidate: first-party PSIRT for the VeloCloud Orchestrator line, which has had three vendor-confirmed exploited flaws in 2026 (CVE-2026-16812, CVE-2026-93952, CVE-2026-114625); `extract` reads each advisory page and every advisory has a CSAF at arista.com/assets/data/SecurityAdvisories/CSAF/arista_networks_security_advisory_<n>_CSAF.json.

## gnupg-announce — GnuPG project announcements (gnupg-announce archive) [standard/candidate, rotation, lookback 40 h, bridge, rel A]
url https://lists.gnupg.org/pipermail/gnupg-announce/2026q4/date.html
notes … used for mail encryption in administrations; the 2026-11-20 GPGME double-free advisory (CVE-2026-129975) was found only through a news lead. Recipe: the archive is per quarter; `python3 tools/fetch_source.py url https://lists.gnupg.org/pipermail/gnupg-announce/2026q4/date.html` returns the raw message list (extract drops the hrefs), then `extract` on a message page; change the quarter in the URL.

## igel-kb-security — IGEL Technology (security notices) [standard/candidate, rotation, lookback 40 h, bridge, rel A]
url https://kb.igel.com/en/security-safety/current
notes …m). Recipe: `extract` of the index for titles and dates, then `extract` of each ISN page; ISNs often carry no CVE id, and IGEL's affected-version lists do not always line up with its fixed versions, so read both. | 2026-11-23 run (2026-11-23T0355Z-intel): the index slice omits ISN 2026-44; it was reached through BSI CSAF (WID-SEC-2026-4599). Both ISN 2026-44 and -50 dropped again as below the bar.

## openjdk-vulnerability-advisories — OpenJDK Vulnerability Advisories [standard/candidate, rotation, lookback 40 h, bridge, rel A]
url https://openjdk.org/groups/vulnerability/advisories/
notes …-25 (2026-10-25T0256Z-intel): S1 candidate: first-party advisory of record for OpenJDK, quarterly on the third Tuesday plus off-cycle pages; the 2026-10-24 advisory for CVE-2026-114820 carried the exact affected builds before any news outlet covered the second Oracle alert. Pages read cleanly with `extract`; the index lists no hrefs in extracted form, so drill by date slug (advisories/YYYY-MM-DD).

## tp-link-omada-psirt — TP-Link / Omada Networks PSIRT [standard/candidate, rotation, lookback 40 h, bridge, rel A]
url https://support.omadanetworks.com/en/bulletin/?bulletinsResourceTypeIdList=1111
notes …ols/fetch_source.py url "https://support.omadanetworks.com/en/bulletin/?bulletinsResourceTypeIdList=1111"` returns the server-rendered HTML with every bulletin link and its MM-DD-YYYY date (regex href="/en/bulletin/<id>/" plus the date strings). | 2026-10-17 (2026-10-17T0256Z-intel): S1: the bridge url listing is server-rendered with /en/bulletin/<id>/ links and dates; extract reads each bulletin.

## watchguard-psirt — WatchGuard PSIRT [standard/active, rotation, lookback 40 h, bridge, rel A]
url https://psirt.watchguard.com/
notes … no RSS (feed guesses returned 403); the listing and per-CVE pages read cleanly with `extract` (verified 2026-10-02). (2026-10-02T0404Z-intel) | 2026-10-18 (S1): `extract` of the listing carries no dates; read each advisory page for its date. | 2026-11-22: the per-CVE detail pages on www.watchguard.com return 404 on every transport; the working detail host is https://psirt.watchguard.com/CVE-<id>.

## zimbra-security-advisories — Zimbra Security Advisories and Releases wiki [standard/candidate, rotation, lookback 40 h, bridge, rel A]
url https://wiki.zimbra.com/wiki/Zimbra_Security_Advisories
notes … and re-test next fire. | 2026-10-25 (S1): the 503 maintenance page is gone; `extract https://wiki.zimbra.com/wiki/Zimbra_Security_Advisories` returns the full page, but the table's dates are not exposed in extracted form. | 2026-11-07 run 2026-11-07T0256Z-intel: the wiki table is undated; `feed https://blog.zimbra.com/feed/` gives release dates (10.1.21 = 2026-09-24, nothing newer at this sweep).

## adobe-psirt — Adobe PSIRT — Security Bulletins [standard/active, rotation, lookback 24 h, bridge, rel A]
url https://www.adobe.com/chimera-api/collection?originSelection=hawks&contentTypeTags=caas:content-type/documentation&collectionTags=caas:trust-center/security-bulletin&language=en&country=us&size=250&draft=false
notes …k-rewritten on 2026-09-30 (about 100 cards) and must not be used for recency. | 2026-10-14 intel run: per-bulletin pages (https://www.adobe.com/trust/security/products/<product>/<apsb-id>) carry the per-CVE blocks (category, impact, severity, CVSS) in accordion divs, not tables, so extract drops them: read the page raw with url and split on the CVE headings. Rotate into S1 on every second Tuesday.

# Revised advisories behind covered entries — 1 changed of 104 watched (9 seeded, 1 unreadable, 93 unchanged)

Each page below is cited by the named entry and changed since the fire named read it. The fresh read is in this run's cache (`fetch_source.py --run <run-id> extract <URL>` serves it without a download). Triage each on its added lines first: return an `update-of:<entry-id>` item only when the change moves what a defender does (exploitation status or attribution, a fixed version added or replaced, newly affected products or versions, severity, a workaround withdrawn), after checking the entry does not already carry it, and name the revision as the page prints it. Navigation, styling and re-dated boilerplate are dropped. Record the outcome in one source_ledger row `{ id: revision-watch, attempted: true, in_horizon_items: <changed>, returned: <items>, note: "<host>: <one-word reason>; …" }`.

## https://support.quest.com/kace-systems-management-appliance/kb/4385046/quest-kace-response-to-cve-2026-109618-and-cve-2026-109619-php2shell
entries 2026-10-29/php2shell-trend-micro-apex-quest-kace-netapp-ontap · +349/−318 lines since 2026-12-02T1611Z-intel (2026-12-02)
  + [](https://support.quest.com/kace-systems-management-appliance/kb/4385046/quest-kace-response-to-cve-2026-109618-and-cve-2026-109619-php2shell)[](https://support.quest.com/kace-systems-management-appliance/kb/4385046/que
  + * [Albania](javascript:SelectCountryQST('AL','/kace-systems-management-appliance/kb/4385046/quest-kace-response-to-cve-2026-109618-and-cve-2026-109619-php2shell', '425aa592-948a-4a98-bc9f-e9cdd5084807');)
  + * [Angola](javascript:SelectCountryQST('AO','/fr-fr/kace-systems-management-appliance/kb/4385046/quest-kace-response-to-cve-2026-109618-and-cve-2026-109619-php2shell', '425aa592-948a-4a98-bc9f-e9cdd5084807');)
  + * [Anguilla](javascript:SelectCountryQST('AI','/kace-systems-management-appliance/kb/4385046/quest-kace-response-to-cve-2026-109618-and-cve-2026-109619-php2shell', '425aa592-948a-4a98-bc9f-e9cdd5084807');)
  + * [Antigua & Barbuda](javascript:SelectCountryQST('AG','/kace-systems-management-appliance/kb/4385046/quest-kace-response-to-cve-2026-109618-and-cve-2026-109619-php2shell', '425aa592-948a-4a98-bc9f-e9cdd5084807');)
  + * [Argentina](javascript:SelectCountryQST('AR','/es-es/kace-systems-management-appliance/kb/4385046/quest-kace-response-to-cve-2026-109618-and-cve-2026-109619-php2shell', '425aa592-948a-4a98-bc9f-e9cdd5084807');)
  + * [Aruba](javascript:SelectCountryQST('AW','/kace-systems-management-appliance/kb/4385046/quest-kace-response-to-cve-2026-109618-and-cve-2026-109619-php2shell', '425aa592-948a-4a98-bc9f-e9cdd5084807');)
  + * [Australia](javascript:SelectCountryQST('AU','/kace-systems-management-appliance/kb/4385046/quest-kace-response-to-cve-2026-109618-and-cve-2026-109619-php2shell', '425aa592-948a-4a98-bc9f-e9cdd5084807');)
  + … 341 more added lines (read the cached page)

Unreadable this fire (the snapshot keeps the last good read; open one by hand only when its entry's exploitation or fix status rests on it): https://www.baselland.ch/politik-und-behorden/direktionen/sicherheitsdirektion/amt_fuer_migration/bewilligungen/faq-data/ (fetch_source: all transports failed for https://www.baselland.ch/politik-und-behorden/direktionen/sicherheitsdirektion/amt_fuer_migration/bewilligungen/faq-data)

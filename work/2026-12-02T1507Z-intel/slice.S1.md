# Your mission (S1)

Which vulnerabilities entered *confirmed* in-the-wild exploitation in-window? Which new flaws carry the imminent-exploitation profile (pre-auth, internet-exposed class, public PoC, scanning)? For every scheduled multi-product release in the window (Patch Tuesday, Oracle, SAP, Adobe, Fortinet, Ivanti, Cisco bundles, a CERT's multi-product bundle), which CVEs are exploited, publicly disclosed, or pre-auth network-reachable at CVSS ≥ 9.0? Each returns as an item or with a one-line drop reason, read from the vendor's own structured table (risk matrix, CSAF, update guide). Did a vendor or CERT revise an advisory a recent entry cites (replaced hotfix, new exploitation status, incomplete fix)? That is an `update-of` item. Watchlisted products (the definition's § Organization watchlist duties). Shape: exploitation ground truth first (KEV, EUVD), then advisories and exploit research. Every candidate CVE pivots to the vendor advisory for component, prerequisites, affected and fixed versions, exploitation status with the named cluster, and passages.

# Slice S1 — 29 records (window 24 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row).

## advisories-ncsc-nl — NCSC-NL — Security Advisories [essential/active, essential, lookback 24 h, rss, rel A]
url https://advisories.ncsc.nl/rss/advisories
probe: quiet, 0 unseen in-window item(s), 1 triaged and dropped by an earlier fire — 1 in-window item(s), all already cited or triaged by an earlier fire

## anssi-fr — ANSSI / CERT-FR [essential/active, essential, lookback 24 h, api, rel A]
url https://www.cert.ssi.gouv.fr/
notes …si.gouv.fr/cti/feed/ 8` lists the CERT-FR CTI reports (surfaced CERTFR-2026-CTI-008). | 2026-10-27 (S2): item links from the CERT-FR recipes now resolve under www.cert.cyber.gouv.fr; `feed https://www.cert.ssi.gouv.fr/alerte/feed/ 8` lists the CERTFR-2026-ALE alerts, `feed https://www.cert.ssi.gouv.fr/cti/feed/ 8` the CTI items, and `extract` of an ACT bulletin page returns its CVE/CVSS/PoC table.

## bsi-de — BSI Germany — CERT-Bund WID [essential/active, essential, lookback 24 h, rss, rel A]
url https://wid.cert-bund.de/content/public/securityAdvisory/rss
probe: new, 13 unseen in-window item(s), 12 triaged and dropped by an earlier fire
  - 2026-12-02 [UPDATE] [hoch] MariaDB: Mehrere Schwachstellen <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-3856>
  - 2026-12-02 [NEU] [mittel] Red Hat Enterprise Linux (libfontenc): Schwachstelle ermöglicht Privilegieneskalation <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-4918>
  - 2026-12-02 [UPDATE] [hoch] GIMP Plugins: Mehrere Schwachstellen ermöglichen Codeausführung und DoS <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-4891>
  - 2026-12-02 [UPDATE] [mittel] GIMP: Schwachstelle ermöglicht Denial of Service <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-4879>
  - 2026-12-02 [UPDATE] [hoch] Red Hat Satellite (python3.12, openvox-agent: ruby): Mehrere Schwachstellen <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-4817>
  - 2026-12-02 [UPDATE] [hoch] rsyslog: Schwachstelle ermöglicht SQL-Injection <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-4528>
  - 2026-12-02 [UPDATE] [hoch] rsyslog: Schwachstelle ermöglicht Manipulation von Dateien <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-4119>
  - 2026-12-02 [UPDATE] [hoch] Golang Go: Schwachstelle ermöglicht Umgehen von Sicherheitsvorkehrungen <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-4049>
  - 2026-12-02 [UPDATE] [mittel] GNU Emacs: Schwachstelle ermöglicht Codeausführung <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-3857>
  - 2026-12-02 [UPDATE] [mittel] Golang Go: Mehrere Schwachstellen <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-3841>
  - 2026-12-02 [UPDATE] [mittel] Red Hat Enterprise Linux (perl-Net-DNS, libmodulemd, json-glib, libreswan, idna): Mehrere Schwachstellen <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-4896>
  - 2026-12-02 [UPDATE] [hoch] Xwayland und X.Org X Server: Mehrere Schwachstellen <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-4511>
  - … 1 more in work/<run-id>/probe.json
notes …uniper portals are unreadable to every transport, BeyondTrust's to all but a funded reader. Find their advisories here, then `bsi-csaf <WID-SEC-ID>` gives products, CVEs and the vendor reference URLs.

## cert-eu — CERT-EU [essential/active, essential, lookback 24 h, api, rel A]
url https://cert.europa.eu/publications/security-advisories
notes …ories back to Jan 2026. The direct-URL bridge on /publications/security-advisories is the DEAD rung (JS-rendered listing, empty <main>). Also a content-type point that explains the long zero-contribution streak: CERT-EU's advisory series is exclusively vendor-vulnerability bulletins, so the incidents/regulator sweep will structurally never credit this source; it belongs to the vulnerability sweep.

## cert-pl — CERT Polska / NASK [essential/active, essential, lookback 24 h, rss, rel A]
url https://cert.pl/en/news/ · feed https://cert.pl/en/rss.xml
probe: quiet, 0 unseen in-window item(s), 1 triaged and dropped by an earlier fire — 1 in-window item(s), all already cited or triaged by an earlier fire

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
probe: quiet, 0 unseen in-window item(s), 1 triaged and dropped by an earlier fire — 1 in-window item(s), all already cited or triaged by an earlier fire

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
probe: new, 1 unseen in-window item(s), 4 triaged and dropped by an earlier fire
  - 2026-12-02 Chrome Beta for Android Update <https://chromereleases.googleblog.com/2026/12/chrome-beta-for-android-update.html>
notes …m/2026/11/stable-channel-update-for-desktop.html) reads the full release notes. | 2026-11-23 run (2026-11-23T0355Z-intel): the post feed 302s: use the feedburner feed plus a raw url fetch on the post.

## mysites-guru — mySites.guru (Joomla/WordPress fleet security) [standard/active, new, lookback 24 h, rss, rel B]
url https://mysites.guru/blog/ · feed https://mysites.guru/rss.xml
probe: new, 2 unseen in-window item(s), 2 triaged and dropped by an earlier fire
  - 2026-12-02 Fix All Joomla 4 Core Security Issues in One Click <https://mysites.guru/blog/how-to-fix-joomla-4-security-issues-with-a-single-click/>
  - 2026-12-02 AcyMailing 11.2.0 Fixes Three Security Flaws, Plus One It Did Not List <https://mysites.guru/blog/acymailing-11-2-0-security-release/>
notes …udits (2026-07-26, 08-02, 08-24) recovered a miss from this stream. `https://mysites.guru/rss.xml` returns HTTP 200 with dated items over direct transport (verified 2026-08-24). Do NOT re-pin to jina.

## tenable-research — Tenable Research [standard/active, new, lookback 24 h, rss, rel B]
url https://www.tenable.com/blog · feed https://feeds.feedburner.com/tenable/qaXL
probe: new, 1 unseen in-window item(s), 1 triaged and dropped by an earlier fire
  - 2026-12-02 Start with exposure: a BOD 26-04 compliance playbook for federal agencies <https://www.tenable.com/blog/start-with-exposure-a-bod-26-04-compliance-playbook-for-federal-agencies>
notes …with zero static post links, but the shell itself advertises the real feed: rss_url set to https://feeds.feedburner.com/tenable/qaXL (verified: 10 full-body dated items). fetch_method switched to rss.

## synology-security-advisories — Synology PSIRT (product security advisories) [standard/active, new, lookback 85 h, bridge, rel A]
url https://www.synology.com/security/advisory · feed https://www.synology.com/api/rssfeed/security/en-global
probe: new, 1 unseen in-window item(s)
  - 2026-12-02 Synology-SA-26:23 Secure SignIn Service <https://www.synology.com/en-global/support/security/Synology_SA_26_23>
notes …ree distinct runs (state digest promotion_due). | 2026-11-22: rss_url set; the feed returned dated SA items (SA-26:21 published 2026-11-19) on the direct transport. Advisory pages read with `extract`.

## ubuntu-usn — Ubuntu Security Notices (Canonical) [standard/active, new, lookback 24 h, rss, rel A]
url https://ubuntu.com/security/notices · feed https://ubuntu.com/security/notices/rss.xml
probe: new, 10 unseen in-window item(s)
  - 2026-12-02 USN-9413-1: Evolution vulnerability <https://ubuntu.com/security/notices/USN-9413-1>
  - 2026-12-02 USN-9389-1: OpenDKIM vulnerabilities <https://ubuntu.com/security/notices/USN-9389-1>
  - 2026-12-02 USN-9407-1: Xymon vulnerabilities <https://ubuntu.com/security/notices/USN-9407-1>
  - 2026-12-02 USN-9406-1: xfpt vulnerability <https://ubuntu.com/security/notices/USN-9406-1>
  - 2026-12-02 USN-9405-1: Xfig vulnerability <https://ubuntu.com/security/notices/USN-9405-1>
  - 2026-12-02 USN-9404-1: Undertow vulnerabilities <https://ubuntu.com/security/notices/USN-9404-1>
  - 2026-12-02 USN-9403-1: trapperkeeper-authorization vulnerability <https://ubuntu.com/security/notices/USN-9403-1>
  - 2026-12-02 USN-9402-1: tinc vulnerabilities <https://ubuntu.com/security/notices/USN-9402-1>
  - 2026-12-02 USN-9401-1: Teeworlds vulnerabilities <https://ubuntu.com/security/notices/USN-9401-1>
  - 2026-12-02 USN-9215-1: Slurm vulnerabilities <https://ubuntu.com/security/notices/USN-9215-1>
notes …y/CVE-<id> lists fixed builds per release and reads with `extract`. | 2026-11-24 intel fire (v4.25): promoted candidate to active: cited by 3 or more distinct runs (state digest sources.promotion_due)

## huntback — Huntback (decoy and honeypot telemetry) [standard/active, rotation, lookback 133 h, bridge, rel B]
url https://huntback.io/blog
notes …Shell (21 production servers incl. Hotfix 2 builds), cited for an exploitation-status change; articles read cleanly with extract. | Fetch: `extract <URL>` for listing and posts. | Added 2026-11-13 as a candidate (promote to active after 3 contributing runs). | 2026-11-28 (2026-11-28T0355Z-intel): promoted candidate -> active; cited by published entries from 4 distinct runs (sources.promotion_due).

## ibm-support-security-bulletins — IBM Support security bulletins [standard/active, rotation, lookback 133 h, bridge, rel A]
url https://www.ibm.com/support/pages/security-bulletin-ibm-mq-vulnerable-unauthenticated-remote-code-execution-cve-2026-10747 · recipe `extract https://www.ibm.com/support/pages/security-bulletin-ibm-mq-vulnerable-unauthenticated-remote-code-execution-cve-2026-10747`
notes …26-11-08T1309Z-audit): The record pins one bulletin and has no listing transport, so IBM's two API Connect bulletins of 2026-11-05 reached no fire. Working route: the ENISA EUVD score search (`url --direct 'https://euvdservices.enisa.europa.eu/api/search?fromScore=9&toScore=10&fromDate=<from>&toDate=<to>&size=100&page=<n>'`) for IBM rows, then `extract https://www.ibm.com/support/pages/node/<id>`.

## nginx-security-advisories — nginx.org security advisories (F5 / nginx project) [standard/active, rotation, lookback 133 h, bridge, rel A]
url https://nginx.org/en/security_advisories.html
notes …primary for nginx; `extract` reads the page in full with per-CVE vulnerable and fixed ranges and severity words (F5 K-articles on my.f5.com are an SPA no transport renders). Carried the nginx2root CVEs on 2026-11-18 and drove the 2026-11-19 entry. Added as a candidate; promote after three contributing runs. | 2026-11-20 promoted to active (cited by published entries from at least 3 distinct runs).

## oss-security — oss-security mailing list (openwall.com) [standard/active, rotation, lookback 133 h, bridge, rel B]
url https://www.openwall.com/lists/oss-security/
notes …f which a slice record surfaced first. No feed: `python3 tools/fetch_source.py extract https://www.openwall.com/lists/oss-security/YYYY/MM/DD/` lists each day's threads and `extract .../DD/<n>` reads a message; promote after three contributing runs. | 2026-11-07 run 2026-11-07T0256Z-intel: promoted candidate -> active: cited by published entries from 5 distinct runs (digest sources.promotion_due).

## trustwave-spiderlabs — LevelBlue (formerly Trustwave) SpiderLabs [standard/active, rotation, lookback 133 h, webfetch, rel B]
url https://www.levelblue.com/blogs/spiderlabs-blog
notes …elblue.com/blogs/spiderlabs-blog/<slug> for full malware/TTP analysis. AVOID: Don't use the legacy trustwave.com URL — it 301s to levelblue.com (already corrected in the source). WebFetch works directly, no bridge.. | 2026-07-05 admiralty audit: B — reputable vendor threat-research lab, original malware/TTP analysis; levelblue.com URL (post-rebrand) resolves cleanly via WebFetch. No status change.

## vates-security-advisories — Vates VMS Documentation (security advisories) [standard/candidate, rotation, lookback 133 h, bridge, rel A]
url https://docs.vates.tech/security-advisories/advisories/2026/vates-sa-2026-062/
notes …so health_cmd reads the index with `extract`; the 2026 listing path answers 403 on every transport, so list advisories from the index and read each VSA page with `extract`. | 2026-11-11 health: the index page has no security vocabulary for the probe, so the record url is one advisory page (as censys-advisories does); list advisories from https://docs.vates.tech/security-advisories/ with `extract`.

## xerox-security-bulletins — Xerox Security Bulletins (Xerox Security Content) [standard/candidate, rotation, lookback 133 h, bridge, rel A]
url https://security.business.xerox.com/en-us/documents/bulletins/
notes …Link, WorkCentre and Fiery printers; its PHP2Shell bulletin XRX26-016 (v4, 2026-10-28) was on no slice source and the store had no Xerox entry. `extract` reads the dated bulletin listing and `pdf <URL>` reads each bulletin in full. Candidate: promote after 3 contributing runs. | 2026-11-05 (FU4): the bulletin PDF href exists only in the raw index HTML: `url --direct` on the index, then `pdf <URL>`

## android-security-bulletin — Android Open Source Project, Android Security Bulletin [standard/active, rotation, lookback 109 h, bridge, rel A]
url https://source.android.com/docs/security/bulletin/2026/2026-11-01
notes …2026-11-08 run 2026-11-08T0256Z-intel: added as candidate. Monthly first-party Android and Pixel bulletin (2026-11-01 edition published 2026-11-02, revised 2026-11-06) with the critical Framework flaws and the limited-exploitation flag; reads cleanly with `extract`; no Android record existed.

## balbooa-blog — Balbooa (Gridbox vendor blog) [standard/candidate, rotation, lookback 109 h, bridge, rel A]
url https://www.balbooa.com/blog · recipe `extract https://www.balbooa.com/blog`
notes …ith `extract`, so the record URL moved there. The health probe's default read of the page is a JS shell, so `health_cmd` pins `extract`. With `extract` the page reads (dated 2026-11-04, five security-titled posts) but carries only one distinct security term because most of the newsroom is product news, so `content_scope: general-news` is set (the documented fix for a legitimately mixed publisher).

## broadcom-vmware-security-advisories — Broadcom VMware Security Advisories (VMSA) and the vmware/vcf-security-and-compliance-guidelines repository [standard/active, rotation, lookback 109 h, bridge, rel A]
url https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39495
notes … `extract`; no VMware PSIRT record existed although vCenter is a hypervisor management plane (VMSA-2026-0009 entry). Listing page still to be pinned. Read with `fetch_source.py extract <URL>`. | 2026-11-20: github.com is refused by the container egress (403), so the record points at the VMSA-2026-0009 advisory page that `extract` reads; pin the advisory listing and update the id as new VMSAs ship.

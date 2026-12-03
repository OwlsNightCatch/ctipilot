# Your mission (S1)

Which vulnerabilities entered *confirmed* in-the-wild exploitation in-window? Which new flaws carry the imminent-exploitation profile (pre-auth, internet-exposed class, public PoC, scanning)? For every scheduled multi-product release in the window (Patch Tuesday, Oracle, SAP, Adobe, Fortinet, Ivanti, Cisco bundles, a CERT's multi-product bundle), which CVEs are exploited, publicly disclosed, or pre-auth network-reachable at CVSS ≥ 9.0? Each returns as an item or with a one-line drop reason, read from the vendor's own structured table (risk matrix, CSAF, update guide). Did a vendor or CERT revise an advisory a recent entry cites (replaced hotfix, new exploitation status, incomplete fix)? The revision watch at the end of your slice answers it mechanically: every cited advisory that changed since an earlier fire read it, with the lines the publisher added. Each one that moves what a defender does is an `update-of` item. Watchlisted products (the definition's § Organization watchlist duties). Shape: exploitation ground truth first (KEV, EUVD), then advisories and exploit research. Every candidate CVE pivots to the vendor advisory for component, prerequisites, affected and fixed versions, exploitation status with the named cluster, and passages.

# Slice S1 — 28 records (window 24 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row).

## advisories-ncsc-nl — NCSC-NL — Security Advisories [essential/active, essential, lookback 24 h, rss, rel A]
url https://advisories.ncsc.nl/rss/advisories
probe: quiet, 0 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items advisories-ncsc-nl` lists them) — 1 in-window item(s), all already cited or triaged by an earlier fire

## anssi-fr — ANSSI / CERT-FR [essential/active, essential, lookback 24 h, api, rel A]
url https://www.cert.ssi.gouv.fr/ · feed https://www.cert.ssi.gouv.fr/feed/
probe: quiet, 0 unseen in-window item(s), 1 already cited, 7 triaged and dropped by an earlier fire (`--items anssi-fr` lists them) — 8 in-window item(s), all already cited or triaged by an earlier fire

## bsi-de — BSI Germany — CERT-Bund WID [essential/active, essential, lookback 24 h, rss, rel A]
url https://wid.cert-bund.de/content/public/securityAdvisory/rss · recipe `bsi-rss --hours 48 --feed`
probe: new, 27 unseen in-window item(s), 7 triaged and dropped by an earlier fire (`--items bsi-de` lists them)
  - 2026-12-02 [NEU] [mittel] OpenSSL: Mehrere Schwachstellen (WID-SEC-2026-4937) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-4937>
  - 2026-12-02 [NEU] [mittel] IBM i: Schwachstelle ermöglicht Privilegieneskalation (WID-SEC-2026-4936) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-4936>
  - 2026-12-02 [NEU] [mittel] libvirt: Schwachstelle ermöglicht Ausführen von beliebigem Programmcode mit Administratorrechten (WID-SEC-2026-4935) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-4935>
  - 2026-12-02 [NEU] [mittel] dormakaba Access Manager: Mehrere Schwachstellen (WID-SEC-2026-4934) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-4934>
  - 2026-12-02 [NEU] [hoch] Zammad: Mehrere Schwachstellen (WID-SEC-2026-4933) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-4933>
  - 2026-12-02 [NEU] [hoch] SaltStack Salt: Mehrere Schwachstellen (WID-SEC-2026-4932) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-4932>
  - 2026-12-02 [NEU] [mittel] OpenCTI: Schwachstelle ermöglicht Denial of Service (WID-SEC-2026-4931) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-4931>
  - 2026-12-02 [NEU] [mittel] CyberPanel: Schwachstelle ermöglicht Ausführen von beliebigem Programmcode mit Benutzerrechten (WID-SEC-2026-4930) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-4930>
  - 2026-12-02 [NEU] [mittel] FasterXML Jackson Dataformat und Core: Mehrere Schwachstellen ermöglichen Denial of Service (WID-SEC-2026-4929) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-4929>
  - 2026-12-02 [NEU] [mittel] Grafana: Schwachstelle ermöglicht Offenlegung von Informationen (WID-SEC-2026-4928) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-4928>
  - 2026-12-02 [NEU] [hoch] Exim: Schwachstelle ermöglicht Ausführen von beliebigem Programmcode mit Administratorrechten (WID-SEC-2026-4927) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-4927>
  - 2026-12-02 [NEU] [hoch] Android Patchday Dezember 2026: Mehrere Schwachstellen (WID-SEC-2026-4926) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-4926>
  - … 15 more: `python3 tools/plan_sweep.py <run-id> --items bsi-de`
notes …ours 48 --feed`, which backfills from the portal API (wid.cert-bund.de/content/public/securityAdvisory?sort=published,desc), and the planner probes it. `bsi-rss --hours N` lines backfill the same way.

## cert-eu — CERT-EU [essential/active, essential, lookback 24 h, api, rel A]
url https://cert.europa.eu/publications/security-advisories
notes …ories back to Jan 2026. The direct-URL bridge on /publications/security-advisories is the DEAD rung (JS-rendered listing, empty <main>). Also a content-type point that explains the long zero-contribution streak: CERT-EU's advisory series is exclusively vendor-vulnerability bulletins, so the incidents/regulator sweep will structurally never credit this source; it belongs to the vulnerability sweep.

## cert-pl — CERT Polska / NASK [essential/active, essential, lookback 24 h, rss, rel A]
url https://cert.pl/en/news/ · feed https://cert.pl/en/rss.xml
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-01

## cisa-advisories — CISA Cybersecurity Advisories [essential/active, essential, lookback 24 h, bridge, rel A]
url https://www.cisa.gov/news-events/cybersecurity-advisories · feed https://www.cisa.gov/cybersecurity-advisories/all.xml · recipe `cisa csaf-recent 10`
probe: failed — feed unreadable: direct=(upstream HTTP 403 (Akamai refuses this container's egress, as on cisa.gov: read the page or feed with WebFetch, the reader outside the container)); jina returned no items
  the host refuses or stalls this container: read the listing with `fetch_source.py extract <url>` once, and where that fails too, with `WebFetch` (the reader outside the container, outbound-links template)
notes …d hrefs. Ten rows cover about two weeks, so an intel window needs page 0 only and an audit sweep pages 0 and 1. | 2026-12-02 (platform review) all.xml lists alerts as well as advisories: read 2026-12-02 it carries the 2026-11-30 agentic-framework alert and the KEV-addition alerts, so no separate alerts feed is needed. The direct read works again, and the probe swept it as quiet in the 13:25Z fire.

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
notes …ns a release's exploited rows. | 2026-12-02 2026-12-02 (2026-12-02T2329Z-intel, S1): msrc cvrf is a 38 MB JSON the run cache does not retain; revised-CVE sweep recipe: url 'https://api.msrc.microsoft.com/sug/v2.0/en-US/vulnerability?$filter=isMariner%20eq%20false%20and%20latestRevisionDate%20ge%20<date>T00:00:00Z&$orderby=latestRevisionDate%20desc&$top=40' (caches, carries FAQ text and revisions).

## paloalto-psirt — Palo Alto Networks Security Advisories [essential/active, essential, lookback 24 h, rss, rel A]
url https://security.paloaltonetworks.com/ · feed https://security.paloaltonetworks.com/rss.xml
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-01

## chrome-releases — Chrome Releases (Security Updates) [standard/active, new, lookback 24 h, rss, rel A]
url https://chromereleases.googleblog.com/ · feed https://feeds.feedburner.com/GoogleChromeReleases · recipe `extract https://chromereleases.googleblog.com/search/label/Stable%20updates`
probe: new, 1 unseen in-window item(s), 6 triaged and dropped by an earlier fire (`--items chrome-releases` lists them)
  - 2026-12-02 Chrome for Android Update <https://chromereleases.googleblog.com/2026/12/chrome-for-android-update_02017500733.html>
notes …m/2026/11/stable-channel-update-for-desktop.html) reads the full release notes. | 2026-11-23 run (2026-11-23T0355Z-intel): the post feed 302s: use the feedburner feed plus a raw url fetch on the post.

## drupal-security — Drupal Security Team [standard/active, new, lookback 24 h, rss, rel A]
url https://www.drupal.org/security · feed https://www.drupal.org/security/all/rss.xml
probe: new, 9 unseen in-window item(s), 36 triaged and dropped by an earlier fire (`--items drupal-security` lists them)
  - 2026-12-02 Media Directories - Moderately critical - Cross-site request forgery - SA-CONTRIB-2026-348 <https://www.drupal.org/sa-contrib-2026-348>
  - 2026-12-02 SAML Authentication - Critical - Access bypass - SA-CONTRIB-2026-347 <https://www.drupal.org/sa-contrib-2026-347>
  - 2026-12-02 OpenID Connect / OAuth client - Critical - Access bypass - SA-CONTRIB-2026-346 <https://www.drupal.org/sa-contrib-2026-346>
  - 2026-12-02 OpenID Connect / OAuth client - Moderately critical - Improper authentication - SA-CONTRIB-2026-345 <https://www.drupal.org/sa-contrib-2026-345>
  - 2026-12-02 Stripe API - Critical - Access bypass - SA-CONTRIB-2026-343 <https://www.drupal.org/sa-contrib-2026-343>
  - 2026-12-02 Mail Safety - Critical - Cross-site scripting - SA-CONTRIB-2026-342 <https://www.drupal.org/sa-contrib-2026-342>
  - 2026-12-02 Mail Safety - Critical - Cross-site scripting - SA-CONTRIB-2026-344 <https://www.drupal.org/sa-contrib-2026-344>
  - 2026-12-02 Mail Safety - Critical - PHP object injection - SA-CONTRIB-2026-341 <https://www.drupal.org/sa-contrib-2026-341>
  - 2026-12-02 E-mail OTP Login - Critical - Improper authentication - SA-CONTRIB-2026-340 <https://www.drupal.org/sa-contrib-2026-340>
notes …SA body reads through the PSA feed (`feed https://www.drupal.org/security/psa/rss.xml`) and the core advisory feed `https://www.drupal.org/security/rss.xml`, and WebFetch returns summariser fragments.

## ubuntu-usn — Ubuntu Security Notices (Canonical) [standard/active, new, lookback 24 h, rss, rel A]
url https://ubuntu.com/security/notices · feed https://ubuntu.com/security/notices/rss.xml
probe: new, 7 unseen in-window item(s), 3 triaged and dropped by an earlier fire (`--items ubuntu-usn` lists them) · the feed reaches back only to 2026-12-02T21:16Z: read the listing for what the source published between the lookback start and then
  - 2026-12-03 USN-9467-1: Emacs vulnerability <https://ubuntu.com/security/notices/USN-9467-1>
  - 2026-12-02 USN-9465-1: spice-gtk vulnerabilities <https://ubuntu.com/security/notices/USN-9465-1>
  - 2026-12-02 USN-9450-1: matio vulnerabilities <https://ubuntu.com/security/notices/USN-9450-1>
  - 2026-12-02 USN-9451-1: NASM vulnerabilities <https://ubuntu.com/security/notices/USN-9451-1>
  - 2026-12-02 USN-9464-1: Puma vulnerabilities <https://ubuntu.com/security/notices/USN-9464-1>
  - 2026-12-02 USN-9462-1: alsa-lib vulnerability <https://ubuntu.com/security/notices/USN-9462-1>
  - 2026-12-02 USN-9460-1: xterm vulnerability <https://ubuntu.com/security/notices/USN-9460-1>
notes … kernel rows the store covers (Java4Shell USNs of 2026-11-18, nginx USN-9159-1 of 2026-11-19). The RSS feed parses with dated items on the direct transport; the per-CVE page https://ubuntu.com/security/CVE-<id> lists fixed builds per release and reads with `extract`. | 2026-11-24 intel fire (v4.25): promoted candidate to active: cited by 3 or more distinct runs (state digest sources.promotion_due)

## jetbrains-teamcity-blog — JetBrains TeamCity blog (blog.jetbrains.com/teamcity) [standard/candidate, new, lookback 29 h, rss, rel A]
url https://blog.jetbrains.com/teamcity/ · feed https://blog.jetbrains.com/teamcity/feed/
probe: new, 2 unseen in-window item(s), 1 already cited
  - 2026-12-02 TeamCity 2026.3: AI in Builds, Multinode Caches, Pipelines Enhancements, and More <https://blog.jetbrains.com/teamcity/2026/12/teamcity-2026-3/>
  - 2026-12-02 TeamCity 2026.2.3 and 2026.1.7 Bug-fixes <https://blog.jetbrains.com/teamcity/2026/12/teamcity-2026-2-3-2026-1-7-bugfix/>
notes …y advisories (CVE-2026-63077 in July, CVE-2026-136858 on 2026-12-02). RECIPE: `feed https://blog.jetbrains.com/teamcity/feed/ 20` (RSS with dated items, read cleanly this fire), then `extract <link>`.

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

## ccb-belgium — Centre for Cybersecurity Belgium (CCB) [standard/active, rotation, lookback 24 h, bridge, rel A]
url https://ccb.belgium.be/advisories
notes …st surfaced" note is obsolete. | 2026-10-11 quality audit: extract https://ccb.belgium.be/advisories returns the ten latest warning titles and each warning page reads fully with extract. | 2026-10-25 (S1): `extract https://ccb.belgium.be/advisories` returns only date lines without titles or hrefs; the raw `url` fetch exposes /advisories/<slug> hrefs and each warning page then reads with `extract`.

## enisa-euvd window (read by the planner: do not fetch the listings again)
Triage these lines like probe items: drill a record only when its product and mechanics can clear PD-11 (pre-auth, internet-facing class, exploited, a constituency product), through the vendor advisory its record references. A CVE already in cves_seen is covered ground: `coverage_lookup.py check` before treating it as new.
critical (9.0+) published 2026-12-02T02:56 to 2026-12-03T03:56 UTC: 50 record(s), 48 with no CVE in cves_seen, 40 of them already triaged by an earlier fire
  - EUVD-2026-142045 CVE-2026-75119 9.8 · IBM iDb2 Mirror for i 7.5; IBM iDb2 Mirror for i 7.6; IBM iDb2 Mirror for i 7.4 · published 2026-12-03T01:55 · ref https://www.ibm.com/support/pages/node/7298833 · IBM iDb2 Mirror for i 7.4, 7.5, and 7.6 could allow a remote attacker to execute arbitrary CL commands due to improper a
  - EUVD-2026-142021 CVE-2026-119106 9.8 · IBM AIX 7.3; IBM AIX 7.2; IBM VIOS 4.1 · published 2026-12-03T01:26 · ref https://www.ibm.com/support/pages/node/7298611 · IBM AIX 7.2, and 7.3 and VIOS 4.1 could allow a remote attacker to execute arbitrary code due to a heap-based buffer ove
  - EUVD-2026-142020 CVE-2026-121835 9.8 · IBM VIOS 4.1; IBM AIX 7.3; IBM AIX 7.2 · published 2026-12-03T01:23 · ref https://www.ibm.com/support/pages/node/7298611 · IBM AIX 7.2, and 7.3 and VIOS 4.1 could allow a remote attacker to execute arbitrary commands due to improper neutraliza
  - EUVD-2026-142017 CVE-2026-13136 10.0 · Synology MailPlus Server <4.0.1-31663; Synology MailPlus Server <4.0.1-21663 · published 2026-12-03T01:16 · ref https://www.synology.com/en-global/security/advisory/Synology_SA_26_11 · An incorrect authorization in the remote service of Synology MailPlus Server before 4.0.1-21663 and 4.0.1-31663 allows r
  - EUVD-2025-211389 CVE-2025-15660 9.6 · Synology MailPlus Server <4.0.0-31657; Synology MailPlus Server <4.0.0-21657 · published 2026-12-03T01:16 · ref https://www.synology.com/en-global/security/advisory/Synology_SA_26_11 · A use of cryptographically weak pseudo-random number generator (PRNG) in the redis of Synology MailPlus Server before 4.
  - EUVD-2026-142000 CVE-2026-142691 9.2 · Dolibarr ERP CRM 8.0.0 ≤24.0.4 · published 2026-12-03T00:09 · ref https://github.com/Dolibarr/dolibarr/commit/c65014dbeb63a369acaac70347a116afc60ee825 · Dolibarr ERP CRM 8.0.0 through 24.0.4 contains an authentication bypass and path traversal vulnerability in htdocs/dav/f
  - EUVD-2026-142003 CVE-2026-142475 9.4 · Shenzhen Hugsun Technology HS86Pro14 E1010.667.FE · published 2026-12-03T00:00 · ref https://vuldb.com/vuln/447923 · A vulnerability was determined in Shenzhen Hugsun Technology HS86Pro14 E1010.667.FE. This affects an unknown part of the
  - EUVD-2026-134207 CVE-2026-135389 9.1 · pion dtls 2.1.0, ≤ 2.2.12; pion dtls 3.0.0, < 3.1.14 · published 2026-12-03T01:50 · ref https://github.com/pion/dtls/security/advisories/GHSA-hhpj-h56m-9f2p · Pion DTLS: Client authentication bypass through premature DTLS 1.2 session caching
  - triaged and dropped by 2026-12-02T2329Z-intel (40, not covered since): CVE-2026-18543 (Fortra GoAnywhere MFT), CVE-2026-76812 (ondata ckan-mcp-server), CVE-2026-142243 (ncarlier webhookd), CVE-2026-141353 (National Aeronautics and Space Administration (NASA) Trick Simulation Environment), CVE-2026-80326 (Ping Identity PingIDM), CVE-2026-80325 (Ping Identity PingIDM), CVE-2026-138114 (Devolutions Server), CVE-2026-142319 (kyantech Palmr), CVE-2026-142487 (joinly-ai joinly), CVE-2026-69179 (Media Manager TastyIgniter), CVE-2026-59414 (Spring Boot), CVE-2026-142489 (weborf), CVE-2026-138723 (Elastic Endpoint Security), CVE-2026-138716 (Elastic Endpoint Security), CVE-2026-138715 (Elastic Endpoint Security), CVE-2026-138722 (Elastic Endpoint Security), CVE-2026-142041 (Elastic Endpoint Security), CVE-2026-138697 (Elastic Endpoint Security), CVE-2026-142239 (SimpleSAMLphp Saml2), CVE-2026-142245 (getkin kin-openapi), CVE-2026-142254 (LimeSurvey), CVE-2026-142327 (ArtalkJS Artalk), CVE-2026-138721 (Elastic Endpoint Security), CVE-2026-136043 (weptile Mobile App for WooCommerce) … 16 more. Re-open one only on a new fact (exploitation, a vendor advisory, a PoC).
exploited listing, updated in the window: 0 record(s)
already in cves_seen (2): CVE-2026-136858 (2026-12-02), CVE-2026-137330 (2026-12-02)

# Revised advisories behind covered entries — 3 changed of 116 watched (0 seeded, 1 unreadable, 112 unchanged)

Each page below is cited by the named entry and changed since the fire named read it. The fresh read is in this run's cache (`fetch_source.py --run <run-id> extract <URL>` serves it without a download). Triage each on its added lines first: return an `update-of:<entry-id>` item only when the change moves what a defender does (exploitation status or attribution, a fixed version added or replaced, newly affected products or versions, severity, a workaround withdrawn), after checking the entry does not already carry it, and name the revision as the page prints it. Navigation, styling and re-dated boilerplate are dropped. Removed lines are counted, never stored (a snapshot keeps line hashes only, so no file holds the old text): compare the added lines with the entry's own wording, and `--grep` the cached page for the rest (`fetch_source.py --run <run-id> --grep '<regex>' cached <URL>`). Record the outcome in one source_ledger row `{ id: revision-watch, attempted: true, in_horizon_items: <changed>, returned: <items>, note: "<host>: <one-word reason>; …" }`.

## https://access.redhat.com/hydra/rest/securitydata/cve/CVE-2026-99362.json
entries 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root · +7/−3 lines since 2026-12-02T1823Z-intel (2026-12-02)
  + "value": "Disable the NFS server service if NFS sharing is not required on the system, restrict network access to port 2049 to trusted networks, or disable the NFSv4.1 and NFSv4.2 protocol versions on the NFS server. The
  + "advisory": "RHSA-2026:107001",
  + "cpe": "cpe:/a:redhat:rhel_extras_rt_els:7",
  + "package": "kernel-rt-0:3.10.0-1160.172.1.rt56.1324.el7",
  + "product_name": "Red Hat Enterprise Linux 7 Extended Lifecycle Support",
  + "advisory": "RHSA-2026:107000",
  + "package": "kernel-0:3.10.0-1160.172.1.el7",

## https://ccb.belgium.be/advisories/warning-six-new-danfoss-vulnerabilities-refrigeration-controllers-risk-immediate-action
entries 2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack · +10/−48 lines since 2026-12-02T2329Z-intel (2026-12-02)
  + - **Update and Secure:** Monitor for security patches and upgrade as soon as they become available. At the time of writing, no patches were available for these newly disclosed vulnerabilities. Removing direct public inte
  + - **Temporary Mitigation:** In an emergency, simple filtering of the source IPs of refrigeration providers on a firewall is possible, but this should not be considered a sustainable solution.
  + ---
  + title: "Warning: Six New Danfoss Vulnerabilities - Refrigeration Controllers at Risk - Immediate Action Required!"
  + url: https://ccb.belgium.be/advisories/warning-six-new-danfoss-vulnerabilities-refrigeration-controllers-risk-immediate-action
  + language: en
  + # Warning: Six New Danfoss Vulnerabilities - Refrigeration Controllers at Risk - Immediate Action Required!
  + - **Remove Internet Exposure (only real solution):** Ensure management interfaces cannot be reached directly from the public internet. Restrict remote access to a secure VPN or a protected internal network.
  + … 2 more added lines (read the cached page)

## https://support.quest.com/kace-systems-management-appliance/kb/4385046/quest-kace-response-to-cve-2026-109618-and-cve-2026-109619-php2shell
entries 2026-10-29/php2shell-trend-micro-apex-quest-kace-netapp-ontap · +3/−0 lines since 2026-12-02T2329Z-intel (2026-12-02) · no signal words
  + Our website requires some cookies to function properly (required). In addition, other cookies may be used with your consent to enhance your experience, and analyze performance and traffic on our website. We also share in
  + Manage my Cookies
  + Reject All Accept Cookies

Unreadable this fire (the snapshot keeps the last good read; open one by hand only when its entry's exploitation or fix status rests on it): https://www.baselland.ch/politik-und-behorden/direktionen/sicherheitsdirektion/amt_fuer_migration/bewilligungen/faq-data/ (fetch_source: all transports failed for https://www.baselland.ch/politik-und-behorden/direktionen/sicherheitsdirektion/amt_fuer_migration/bewilligungen/faq-data)

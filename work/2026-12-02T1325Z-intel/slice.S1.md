# Your mission (S1)

Which vulnerabilities entered *confirmed* in-the-wild exploitation in-window? Which new flaws carry the imminent-exploitation profile (pre-auth, internet-exposed class, public PoC, scanning)? For every scheduled multi-product release in the window (Patch Tuesday, Oracle, SAP, Adobe, Fortinet, Ivanti, Cisco bundles, a CERT's multi-product bundle), which CVEs are exploited, publicly disclosed, or pre-auth network-reachable at CVSS ≥ 9.0? Each returns as an item or with a one-line drop reason, read from the vendor's own structured table (risk matrix, CSAF, update guide). Did a vendor or CERT revise an advisory a recent entry cites (replaced hotfix, new exploitation status, incomplete fix)? That is an `update-of` item. Watchlisted products (the definition's § Organization watchlist duties). Shape: exploitation ground truth first (KEV, EUVD), then advisories and exploit research. Every candidate CVE pivots to the vendor advisory for component, prerequisites, affected and fixed versions, exploitation status with the named cluster, and passages.

# Slice S1 — 25 records (window 24 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row).

## advisories-ncsc-nl — NCSC-NL — Security Advisories [essential/active, essential, lookback 24 h, rss, rel A]
url https://advisories.ncsc.nl/rss/advisories
probe: quiet, 0 unseen in-window item(s), 1 triaged and dropped by an earlier fire — 1 in-window item(s), all already cited or triaged by an earlier fire

## anssi-fr — ANSSI / CERT-FR [essential/active, essential, lookback 24 h, api, rel A]
url https://www.cert.ssi.gouv.fr/
notes …si.gouv.fr/cti/feed/ 8` lists the CERT-FR CTI reports (surfaced CERTFR-2026-CTI-008). | 2026-10-27 (S2): item links from the CERT-FR recipes now resolve under www.cert.cyber.gouv.fr; `feed https://www.cert.ssi.gouv.fr/alerte/feed/ 8` lists the CERTFR-2026-ALE alerts, `feed https://www.cert.ssi.gouv.fr/cti/feed/ 8` the CTI items, and `extract` of an ACT bulletin page returns its CVE/CVSS/PoC table.

## bsi-de — BSI Germany — CERT-Bund WID [essential/active, essential, lookback 24 h, rss, rel A]
url https://wid.cert-bund.de/content/public/securityAdvisory/rss
probe: new, 25 unseen in-window item(s)
  - 2026-12-02 [UPDATE] [kritisch] Microsoft Windows und Windows Server: Mehrere Schwachstellen <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-3892>
  - 2026-12-02 [UPDATE] [mittel] FreeRDP: Schwachstelle ermöglicht Denial of Service <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-4834>
  - 2026-12-02 [UPDATE] [mittel] FreeRDP: Mehrere Schwachstellen ermöglichen nicht spezifizierten Angriff <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-4265>
  - 2026-12-02 [UPDATE] [mittel] HAProxy: Mehrere Schwachstellen ermöglichen Denial of Service <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-4114>
  - 2026-12-02 [UPDATE] [mittel] TianoCore EDK2: Schwachstelle ermöglicht Denial of Service <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2024-3047>
  - 2026-12-02 [UPDATE] [mittel] Red Hat Enterprise Linux (gdm, openscap, cockpit-appstream, pyasn1): Mehrere Schwachstellen <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-4774>
  - 2026-12-02 [UPDATE] [mittel] QT: Schwachstelle ermöglicht Denial of Service <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-4585>
  - 2026-12-02 [UPDATE] [hoch] PostgreSQL: Mehrere Schwachstellen <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-4571>
  - 2026-12-02 [UPDATE] [hoch] Node.js: Mehrere Schwachstellen <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-4525>
  - 2026-12-02 [UPDATE] [hoch] Red Hat Enterprise Linux: Mehrere Schwachstellen <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-4542>
  - 2026-12-02 [UPDATE] [hoch] MariaDB: Schwachstelle ermöglicht Umgehen von Sicherheitsvorkehrungen <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-4367>
  - 2026-12-02 [UPDATE] [hoch] MariaDB: Mehrere Schwachstellen <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-4018>
  - … 13 more in work/<run-id>/probe.json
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

## veeam-kb-security — Veeam Knowledge Base (security bulletins) [standard/active, new, lookback 24 h, rss, rel A]
url https://www.veeam.com/knowledge-base.html?type=security · feed https://www.veeam.com/services/open/kb/rss-feed
probe: new, 8 unseen in-window item(s), 12 triaged and dropped by an earlier fire
  - 2026-12-01 List of Security Fixes and Improvements in Veeam Backup for Microsoft 365 <https://www.veeam.com/kb4962>
  - 2026-12-01 Release Information for Veeam KubeVirt Proxy <https://www.veeam.com/kb4880>
  - 2026-12-01 List of Security Fixes and Improvements in Veeam Plug-in for Proxmox VE <https://www.veeam.com/kb4920>
  - 2026-12-01 List of Security Fixes and Improvements in Veeam Plug-in for oVirt KVM <https://www.veeam.com/kb4919>
  - 2026-12-01 List of Security Fixes and Improvements in Veeam Plug-in for Scale Computing HyperCore <https://www.veeam.com/kb4921>
  - 2026-12-01 List of Security Fixes and Improvements in Veeam Plug-in for HPE Morpheus VM Essentials <https://www.veeam.com/kb4917>
  - 2026-12-01 List of Security Fixes and Improvements in Veeam Plug-in for Xen <https://www.veeam.com/kb4923>
  - 2026-12-01 List of Security Fixes and Improvements in Veeam Plug-in for KubeVirt <https://www.veeam.com/kb4922>
notes …f works (`feed https://www.veeam.com/services/open/kb/rss-feed 10` returns dated items) and carries the 'Vulnerabilities Resolved in ...' bulletins among them, so content_scope is set to general-news.

## onapsis — Onapsis Research Labs [standard/active, rotation, lookback 168 h, webfetch, rel B]
url https://onapsis.com/blog
notes …tries from 4 distinct runs; the bar is 3). The promotion had never been executed because nothing counted contributing runs — the digest now emits sources.promotion_due (tools/run_summary.py). | 2026-11-11 run note: advisory and threat-advisory posts (ICM2SHELL, ProxyGate, Patch Day analysis) read cleanly with `extract`; they carry the fixed kernel patch levels that SAP's login-walled notes do not.

## belden-psirt — Belden PSIRT [standard/candidate, rotation, lookback 155 h, bridge, rel A]
url https://www.belden.com/security
notes …hrough `fetch_source.py pdf <URL>`, discovery through WebSearch; newest advisory seen PSIRT-6 of 2026-09-09, none inside the lookback. | 2026-11-23 run (2026-11-23T0355Z-intel): extract now returns the advisory table (served through the reader rung); newest PSIRT-9 is 2026-10-28, nothing in the window. | 2026-11-24 intel fire (v4.25): served through the jina reader only; nothing inside the window.

## ncsc-nl-php2shell-tracker — NCSC-NL php2shell operational tracker (GitHub) [standard/active, rotation, lookback 155 h, bridge, rel A]
url https://github.com/NCSC-NL/php2shell
notes …ommunity-submitted rows are marked by the maintainer. | 2026-11-02 intel run (S1): the raw status list https://raw.githubusercontent.com/NCSC-NL/php2shell/main/software/changelog_software_list.md (about 680 KB, newest row dated 2026-10-30) names vendor estates no slice source covered (Xerox, Fiery, Siemens energy, Delta Controls); worth rotating into S1 while PHP2Shell vendor notices keep landing.

## oracle-cpu — Oracle Critical Patch Updates [standard/active, rotation, lookback 155 h, bridge, rel A]
url https://www.oracle.com/security-alerts/
notes …the CPU; October 2026 CPU released Tuesday 2026-10-20). Do not probe `cpuoct2026verbose.html` (404, burns reader credit). | 2026-11-18 run: the CSPU matrices read with `extract https://www.oracle.com/security-alerts/cspunov2026.html`, and the text version `cspunov2026verbose.html` carries Oracle's per-row wording; Oracle also publishes monthly CSPUs since May 2026 in addition to the quarterly CPU.

## seppmail-gateway-revision-history — SEPPmail GmbH (Gateway documentation revision history) [standard/candidate, rotation, lookback 155 h, bridge, rel A]
url https://docs.seppmail.com/en/20_revision-history.html
notes … 2026-11-05 (S1): first-party, dated per-CVE security section for the Swiss mail-encryption gateway (NCSC.ch is the CNA); it carried the 15.1.1 CVEs with affected and fixed versions the day they shipped and reads with extract. The page lists scores in a shared description, so take scores and vectors from the CNA text via the ENISA EUVD pages. Candidate: promote to active after 3 contributing runs.

## shadowserver — Shadowserver Foundation — News & Insights [standard/active, rotation, lookback 155 h, webfetch, rel B]
url https://www.shadowserver.org/news-insights/
notes …026-11-07T0256Z-intel: stale-content verdict investigated, not a moved blog: the listing https://www.shadowserver.org/news-insights/ still reads and shows items dated 2026-03-05, 2026-06-08, 2026-06-18, 2026-06-25 and 2026-09-07, a cadence of one to three months with no feed (/feed/, /news-insights/feed/ and /rss.xml answer 404). max_staleness_days set to 120 for a genuinely low-cadence publisher.

## splunk-advisories — Splunk Vulnerability Disclosure (advisory.splunk.com) [standard/active, rotation, lookback 155 h, bridge, rel A]
url https://advisory.splunk.com/advisories
notes … the SIEM many SOCs run; `extract` reads the listing (a large archive table) and each SVD page cleanly; found as the primary of the 2026-10-07 release (SVD-2026-1001 to -1005) through a BSI and CERT-FR lead. No RSS seen. | 2026-10-18 (S1): SVD-2026-1006 says advisories for Splunk Enterprise, Universal Forwarder and SOAR publish on 2026-10-21; rotate this source into S1 on 2026-10-21 or 2026-10-22.

## synacktiv — Synacktiv Publications [standard/active, rotation, lookback 155 h, webfetch, rel B]
url https://www.synacktiv.com/publications.html
notes …ttps://www.synacktiv.com/ to form the real URL. Some posts are in French.. | 2026-07-05 admiralty audit: B — first-hand vuln/exploit research; live. Keep active. Reminder: reconstruct article URLs as https://www.synacktiv.com/publications/<slug>. | 2026-10-23 (S2): recipe update: `extract https://www.synacktiv.com/publications.html` returns a dated list, so the WebFetch recipe is no longer needed.

## watchtowr-intelligence — watchTowr Intel (Rapid Reaction bulletins and Vulnerability FAQ pages) [standard/active, rotation, lookback 155 h, bridge, rel B]
url https://watchtowr.com/intelligence/
notes …AntiCsrf, Ruby2Shell, nginx2root, Java4Shell, PHP2Shell and others) are published under watchtowr.com/intelligence/, which reads cleanly with `extract` and states exploitation per CVE with dates. | 2026-11-26 intel run: promoted candidate to active after 14 contributing runs (state digest sources.promotion_due); S1 swept its Vulnerability FAQ pages, which carried the GeoServer exploitation report.

## apache-httpd-security — Apache HTTP Server Project security vulnerabilities page (2.4) [standard/candidate, rotation, lookback 131 h, bridge, rel A]
url https://httpd.apache.org/security/vulnerabilities_24.html
notes …Added 2026-11-12 (S1): the Apache HTTP Server project security page (2.4) is the primary for the most widely deployed web server; `extract` reads it in full with dates, fixed-by commits and release numbers, and the 2026-11-11 critical mod_http2 RCE reached the pipeline only through oss-security and an unscored EUVD row. Candidate: promote to active after 3 contributing runs.

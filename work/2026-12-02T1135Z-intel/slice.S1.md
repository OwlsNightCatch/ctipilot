# Slice S1 — 51 records (window 24 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, unseen by any entry: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row).

## advisories-ncsc-nl — NCSC-NL — Security Advisories [essential/active, essential, lookback 24 h, rss, rel A]
url https://advisories.ncsc.nl/rss/advisories
probe: new, 1 unseen in-window item(s)
  - 2026-12-02 NCSC-2026-0529 [1.00] [M/H] Kwetsbaarheid verholpen in Joomla <https://advisories.ncsc.nl/advisory?id=NCSC-2026-0529>
notes … reader credit. | 2026-10-22 (S1): advisories.ncsc.nl/advisory?id=<id> renders only a redirect to the SPA home through `extract`; `ncsc-nl csaf <id>` returns the full advisory and is the working read.

## anssi-fr — ANSSI / CERT-FR [essential/active, essential, lookback 24 h, api, rel A]
url https://www.cert.ssi.gouv.fr/
notes …si.gouv.fr/cti/feed/ 8` lists the CERT-FR CTI reports (surfaced CERTFR-2026-CTI-008). | 2026-10-27 (S2): item links from the CERT-FR recipes now resolve under www.cert.cyber.gouv.fr; `feed https://www.cert.ssi.gouv.fr/alerte/feed/ 8` lists the CERTFR-2026-ALE alerts, `feed https://www.cert.ssi.gouv.fr/cti/feed/ 8` the CTI items, and `extract` of an ACT bulletin page returns its CVE/CVSS/PoC table.

## bsi-de — BSI Germany — CERT-Bund WID [essential/active, essential, lookback 24 h, rss, rel A]
url https://wid.cert-bund.de/content/public/securityAdvisory/rss
probe: new, 25 unseen in-window item(s)
  - 2026-12-02 [UPDATE] [hoch] MIT Kerberos: Mehrere Schwachstellen <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-4435>
  - 2026-12-02 [UPDATE] [mittel] GNU patch: Schwachstelle ermöglicht Manipulation von Dateien <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-4173>
  - 2026-12-02 [UPDATE] [mittel] FreeType: Schwachstelle ermöglicht Denial of Service <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-3885>
  - 2026-12-02 [UPDATE] [niedrig] GNU libc: Schwachstelle ermöglicht Denial of Service <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-3618>
  - 2026-12-02 [UPDATE] [mittel] GNU libc: Mehrere Schwachstellen <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-3522>
  - 2026-12-02 [UPDATE] [mittel] GNU libc: Schwachstelle ermöglicht Denial of Service <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-3452>
  - 2026-12-02 [UPDATE] [niedrig] GNU libc: Schwachstelle ermöglicht Denial of Service <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-3317>
  - 2026-12-02 [UPDATE] [mittel] GNU libc: Schwachstelle ermöglicht nicht spezifizierten Angriff <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-3063>
  - 2026-12-02 [UPDATE] [mittel] GNU libc: Schwachstelle ermöglicht Denial of Service <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-3051>
  - 2026-12-02 [UPDATE] [mittel] GNU libc: Mehrere Schwachstellen <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-3014>
  - 2026-12-02 [UPDATE] [mittel] GNU libc: Schwachstelle ermöglicht Denial of Service <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-2740>
  - 2026-12-02 [UPDATE] [mittel] nghttp2: Schwachstelle ermöglicht Manipulation von Daten <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-2110>
  - … 13 more in work/<run-id>/probe.json
notes …uniper portals are unreadable to every transport, BeyondTrust's to all but a funded reader. Find their advisories here, then `bsi-csaf <WID-SEC-ID>` gives products, CVEs and the vendor reference URLs.

## cert-eu — CERT-EU [essential/active, essential, lookback 24 h, api, rel A]
url https://cert.europa.eu/publications/security-advisories
notes …ories back to Jan 2026. The direct-URL bridge on /publications/security-advisories is the DEAD rung (JS-rendered listing, empty <main>). Also a content-type point that explains the long zero-contribution streak: CERT-EU's advisory series is exclusively vendor-vulnerability bulletins, so the incidents/regulator sweep will structurally never credit this source; it belongs to the vulnerability sweep.

## cert-pl — CERT Polska / NASK [essential/active, essential, lookback 24 h, rss, rel A]
url https://cert.pl/en/news/ · feed https://cert.pl/en/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-01 Vulnerability in Mikrotik RouterOS software <https://cert.pl/en/posts/2026/12/CVE-2026-67280/>
notes … the feed for discovery. | 2026-09-29: fetch_method webfetch -> rss: rss_url is set and the 2026-08-05 note prefers the feed because /en/posts/ returns 403. (2026-09-29 operator-directed setup review)

## cisa-advisories — CISA Cybersecurity Advisories [essential/active, essential, lookback 24 h, bridge, rel A]
url https://www.cisa.gov/news-events/cybersecurity-advisories · feed https://www.cisa.gov/cybersecurity-advisories/all.xml · recipe `cisa csaf-recent 10`
probe: new, 3 unseen in-window item(s)
  - 2026-12-01 Nextgen Healthcare Mirth Connect <https://www.cisa.gov/news-events/ics-medical-advisories/icsma-26-335-01>
  - 2026-12-01 OFFIS DCMTK (DICOM Toolkit) <https://www.cisa.gov/news-events/ics-medical-advisories/icsma-26-335-02>
  - 2026-12-01 WAGO OS Linux <https://www.cisa.gov/news-events/ics-advisories/icsa-26-335-01>
notes …dvisories?page=1 returned the second page (rows 11 to 20, Oct 29 to Nov 13) with dates and hrefs. Ten rows cover about two weeks, so an intel window needs page 0 only and an audit sweep pages 0 and 1.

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
probe: new, 3 unseen in-window item(s)
  - 2026-12-02 Outsourced IT? Make Cyber Essentials easier <https://www.ncsc.gov.uk/blogs/outsourced-it-make-cyber-essentials-easier>
  - 2026-12-01 NCSC statement on recent post-quantum cryptography research <https://www.ncsc.gov.uk/news/ncsc-statement-on-recent-post-quantum-cryptography-research>
  - 2026-12-01 A major step change in AI's offensive cyber capability demands a response <https://www.ncsc.gov.uk/blogs/major-step-change-in-ais-offensive-cyber-capability-demands-response>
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
probe: quiet, 0 unseen in-window item(s), 1 already cited — 1 in-window item(s), all already cited

## chrome-releases — Chrome Releases (Security Updates) [standard/active, new, lookback 24 h, rss, rel A]
url https://chromereleases.googleblog.com/ · feed https://feeds.feedburner.com/GoogleChromeReleases · recipe `extract https://chromereleases.googleblog.com/search/label/Stable%20updates`
probe: new, 4 unseen in-window item(s)
  - 2026-12-01 Chrome for Android Update <http://chromereleases.googleblog.com/2026/12/chrome-for-android-update.html>
  - 2026-12-01 Extended Stable Update for Desktop <http://chromereleases.googleblog.com/2026/12/extended-stable-update-for-desktop.html>
  - 2026-12-01 Stable Channel Update for Desktop <http://chromereleases.googleblog.com/2026/12/stable-channel-update-for-desktop.html>
  - 2026-12-01 Beta Channel Update for ChromeOS / ChromeOS Flex <http://chromereleases.googleblog.com/2026/12/beta-channel-update-for-chromeos.html>
notes …m/2026/11/stable-channel-update-for-desktop.html) reads the full release notes. | 2026-11-23 run (2026-11-23T0355Z-intel): the post feed 302s: use the feedburner feed plus a raw url fetch on the post.

## cisco-psirt — Cisco PSIRT [standard/active, new, lookback 24 h, rss, rel A]
url https://sec.cloudapps.cisco.com/security/center/psirtrss20/CiscoSecurityAdvisory.xml
probe: new, 2 unseen in-window item(s)
  - 2026-12-01 Vulnerabilities in nginx Affecting Cisco Products: November 2026 <https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-nginx-nov-2026-e8jska2s?vs_f=Cisco%20Security%20Advisory%26vs_cat=Security%20Intelligence%26vs_type=RSS%26vs_p=Vulnerabilities%20in%20nginx%20Affecting%20Cisco%20Products:%20November%202026%26vs_k=1>
  - 2026-12-01 Vulnerability in PHP Affecting Cisco Products: November 2026 <https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-phpaftershell-nov-2026-kT9pL4Xe?vs_f=Cisco%20Security%20Advisory%26vs_cat=Security%20Intelligence%26vs_type=RSS%26vs_p=Vulnerability%20in%20PHP%20Affecting%20Cisco%20Products:%20November%202026%26vs_k=1>
notes …psirtrss20/CiscoSecurityAdvisory.xml 25` returns dated items including Interim revisions; the advisory page reads with extract (prose) and `url --direct` (vulnerable-products table, revision history).

## jpcert — JPCERT/CC (Japan) [standard/active, new, lookback 33 h, rss, rel A]
url https://www.jpcert.or.jp/english/index.html · feed https://www.jpcert.or.jp/english/rss/jpcert-en.rdf
probe: new, 1 unseen in-window item(s)
  - 2026-12-01 Security Alert: Alert Regarding OS Command Injection Vulnerability (CVE-2026-125615) in Movable Type <https://www.jpcert.or.jp/english/at/2026/at260036.html>
notes …lity audit: the HTML alert page returns an empty skeleton on extract and WebFetch; discovery via python3 tools/fetch_source.py feed https://www.jpcert.or.jp/english/rss/jpcert-en.rdf 20 (dated items).

## mysites-guru — mySites.guru (Joomla/WordPress fleet security) [standard/active, new, lookback 57 h, rss, rel B]
url https://mysites.guru/blog/ · feed https://mysites.guru/rss.xml
probe: new, 10 unseen in-window item(s)
  - 2026-12-01 One-Click Fix for the Critical File Cache Flaw in Joomla 3 <https://mysites.guru/blog/joomla-3-file-cache-object-injection-patch/>
  - 2026-12-01 Joomla 6.2.2 and 5.4.12 Fix a Critical File Cache Flaw <https://mysites.guru/blog/joomla-6-2-2-and-5-4-12-security-release/>
  - 2026-12-01 EDocman 4.3 for Joomla: Three Unauthenticated SQL Injections and an Exploited Document Overwrite Fixed <https://mysites.guru/blog/edocman-unauthenticated-vulnerabilities-disclosure/>
  - 2026-12-01 JCE 3.0.7 and 2.9.99.16 Fix a Pasted-Content Script Flaw <https://mysites.guru/blog/jce-3-0-7-security-update/>
  - 2026-11-30 Joomla 3 Error: Call to Undefined Method LanguageHelper::isValidTag() <https://mysites.guru/blog/joomla-3-languagehelper-isvalidtag-error/>
  - 2026-11-30 Pause mySites.guru Emails While You're Out of the Office <https://mysites.guru/blog/pause-mysites-guru-emails-out-of-office/>
  - 2026-11-30 Introducing Saved Views: Your Own Lists of Sites, Built From Rules <https://mysites.guru/blog/introducing-saved-views/>
  - 2026-11-30 Urgent Joomla Security Release on 1 December: Critical Impact, One Fix <https://mysites.guru/blog/joomla-security-release-1-december-2026/>
  - 2026-11-30 EasyStore 3.1.2 Fixes Four Flaws We Reported, and Its Changelog Names None of Them <https://mysites.guru/blog/easystore-3-1-2-security-release/>
  - 2026-11-30 Solidshop 1.9.0 fixes a variant price leak and cart price manipulation <https://mysites.guru/blog/solidshop-1-9-0-security-release/>
notes …udits (2026-07-26, 08-02, 08-24) recovered a miss from this stream. `https://mysites.guru/rss.xml` returns HTTP 200 with dated items over direct transport (verified 2026-08-24). Do NOT re-pin to jina.

## snyk-research — Snyk Security Research [standard/active, new, lookback 153 h, rss, rel B]
url https://snyk.io/blog/ · feed https://snyk.io/blog/feed/
probe: new, 2 unseen in-window item(s)
  - 2026-12-01 Stop Malicious Dependencies Before they Execute: Evo Dependency Firewall is Launching to Open Preview <https://snyk.io/blog/evo-dependency-firewall-open-preview/>
  - 2026-12-01 Snyk Named a Leader in the 2026 Gartner® Magic Quadrant™ for Application Security Testing (AST) <https://snyk.io/blog/snyk-named-leader-2026-gartner-magic-quadrant-application-security-testing/>
notes …2026-09-29: rss_url pinned to https://snyk.io/blog/feed/ (fetch_method is rss but the feed lived only in the notes, so it never reached the research slice). (2026-09-29 operator-directed setup review)

## socket-dev-blog — Socket Security (socket.dev blog) [standard/active, new, lookback 153 h, rss, rel B]
url https://socket.dev/blog · feed https://socket.dev/api/blog/feed.atom
probe: new, 2 unseen in-window item(s)
  - 2026-12-01 Socket Firewall Protection for VS Code and Open VSX Extensions Is Now Generally Available <https://socket.dev/blog/socket-firewall-editor-extensions?utm_medium=feed>
  - 2026-11-30 Introducing Function-Level Reachability for Rust <https://socket.dev/blog/rust-function-level-reachability?utm_medium=feed>
notes … (S4): `extract https://socket.dev/blog/litellm-attack-timeline` returns only the first paragraph (852 chars, article body is client-rendered); WebFetch read the full post. Recipe note for the record.

## sonatype — Sonatype (Software Supply Chain Research) [standard/active, new, lookback 81 h, rss, rel B]
url https://www.sonatype.com/blog · feed https://www.sonatype.com/blog/rss.xml
probe: new, 2 unseen in-window item(s)
  - 2026-12-02 Federal Zero Trust: Put Repositories on the Diagram <https://www.sonatype.com/blog/federal-zero-trust-put-repositories-on-the-diagram>
  - 2026-11-30 8 Questions to Ask Before Trusting an Open Source Package <https://www.sonatype.com/blog/8-questions-to-ask-before-trusting-an-open-source-package>
notes … rss_url pinned to https://www.sonatype.com/blog/rss.xml (fetch_method is rss but the feed lived only in the notes, so it never reached the research slice). (2026-09-29 operator-directed setup review)

## tenable-research — Tenable Research [standard/active, new, lookback 33 h, rss, rel B]
url https://www.tenable.com/blog · feed https://feeds.feedburner.com/tenable/qaXL
probe: new, 2 unseen in-window item(s)
  - 2026-12-01 Anthropic's lattice cryptography papers: Frequently asked questions about what they mean for post-quantum security <https://www.tenable.com/blog/anthropics-lattice-cryptography-papers-what-they-mean-for-post-quantum-security>
  - 2026-12-01 How to turn legacy remediation playbooks into AI agents and share them with everyone <https://www.tenable.com/blog/share-agentic-ai-skills-remediation-cyberagents-exchange>
notes …with zero static post links, but the shell itself advertises the real feed: rss_url set to https://feeds.feedburner.com/tenable/qaXL (verified: 10 full-body dated items). fetch_method switched to rss.

## trail-of-bits — Trail of Bits [standard/active, new, lookback 168 h, rss, rel B]
url https://blog.trailofbits.com/ · feed https://blog.trailofbits.com/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-01 Answering your questions about Anthropic's lattice cryptography results <https://blog.trailofbits.com/2026/12/01/answering-your-questions-about-anthropics-lattice-cryptography-results/>
notes …he blog.trailofbits.com host. | 2026-10-17 (2026-10-17T0256Z-intel): S1: `feed https://blog.trailofbits.com/feed/ 10` reads direct with dates; rss_url pinned and fetch_method switched webfetch -> rss.

## trendmicro-research — Trend Micro Research [standard/active, new, lookback 57 h, rss, rel B]
url https://www.trendaisecurity.com/en-us/resources-insights/trendai-security-blog · feed https://www.trendaisecurity.com/en-us/resources-insights/trendai-security-blog/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-11-30 Securing AI Agents on AWS: Why TrendAI Vision One™ AI Guard Belongs with Amazon Bedrock AgentCore Gateway <https://www.trendaisecurity.com/en-us/resources-insights/trendai-security-blog/ai-guard-amazon-bedrock-agentcore-gateway>
notes …the new listing carries 2026-10 posts (PHP2Shell, eMudhra); `extract` of the listing returns titles and links, and `extract` of each post returns its date (S3 2026-10-24, confirmed by the main agent).

## truesec — Truesec [standard/active, new, lookback 153 h, rss, rel B]
url https://www.truesec.com/hub/blog · feed https://www.truesec.com/hub/blog/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-11-27 ARTEX and the Attacks That Never Take a Weekend Off <https://www.truesec.com/hub/blog/artex-and-the-attacks-that-never-take-a-weekend-off>
notes …ebfetch -> rss with that rss_url; drill into /hub/blog/{slug} per post for full bodies as before. The direct bridge also reaches the HTML listing with HTTP 200, so the 502 was transient at the origin.

## siemens-productcert — Siemens ProductCERT security advisories [standard/active, new, lookback 24 h, rss, rel A]
url https://cert-portal.siemens.com/productcert/ · feed https://cert-portal.siemens.com/productcert/rss/advisories.atom
probe: new, 1 unseen in-window item(s), 1 already cited
  - 2026-12-01 SSA-579716 V1.1 (Last Update: 2026-12-01): Insufficient Session Expiration Vulnerability in Mendix Runtime <https://cert-portal.siemens.com/productcert/html/ssa-579716.html>
notes …26-11-29 intel run (S1): `extract` drops the first (product) column of the affected-products table; read the raw HTML with `url --direct` to get product names, the revision history survives `extract`.

## joomla-security-centre — Joomla! Security Centre (Joomla Security Strike Team) [standard/candidate, new, lookback 33 h, webfetch, rel A]
url https://developer.joomla.org/security-centre.html · feed https://developer.joomla.org/security-centre.feed?type=rss
probe: new, 1 unseen in-window item(s)
  - 2026-12-01 [20261201] - Core - PHP object injection through file cache guard handling <https://developer.joomla.org/security-centre/1158-20261201-core-php-object-injection-through-file-cache-guard-handling.html>
notes …transport, but WebFetch with the outbound-links template reads the listing (title, date, severity, URL per advisory; newest advisory 2026-09-16). fetch_method switched to webfetch; health_cmd removed.

## citrix-netscaler-security-bulletins — Citrix / Cloud Software Group, NetScaler security bulletins and Security Updates blog [standard/active, new, lookback 168 h, rss, rel A]
url https://community.citrix.com/techzone-blogs/110_security-updates/ · feed https://community.citrix.com/rss/3-citrix-tech-zone-blogs.xml/
probe: new, 1 unseen in-window item(s)
  - 2026-11-30 How Do I: Build re-usable configuration templates with Ansible? <https://community.citrix.com/techzone-blogs/netscaler/how-do-i-build-re-usable-configuration-templates-with-ansible-r1664/>
notes …ll post text. | 2026-11-13 run: `url --direct https://support.citrix.com/external/article/CTX<id>` returns the server-rendered bulletin; the per-CVE table is only in the jina text of the kbsearch URL.

## bishopfox-blog — Bishop Fox [standard/active, new, lookback 168 h, rss, rel B]
url https://bishopfox.com/blog · feed https://bishopfox.com/feeds/blog.rss
probe: new, 1 unseen in-window item(s)
  - 2026-11-25 icsScanner: Safe Active Vulnerability Scanning for ICS and OT Networks <https://bishopfox.com/blog/icsscanner-safe-vulnerability-scanning-ics-ot>
notes … `extract <link>`; /feed/rss returns 404. Promote to active after 3 contributing runs. | 2026-10-20 (2026-10-20T0256Z-intel): promoted candidate -> active, sources.promotion_due (3 contributing runs).

## patchstack — Patchstack (WordPress vulnerability research and exploitation telemetry) [standard/active, new, lookback 85 h, rss, rel B]
url https://patchstack.com/articles/ · feed https://patchstack.com/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-01 Introducing Patchstack for AI-built applications <https://patchstack.com/articles/introducing-patchstack-for-ai-built-applications/>
notes …leanly. | 2026-11-29 intel run: the article of 2026-11-27 on WP Rocket CVE-2026-125812 (exploitation observed by Patchstack telemetry) was the primary of a published entry; `extract` reads it cleanly.

## cccs-alerts — Canadian Centre for Cyber Security, alerts and advisories feed [standard/active, new, lookback 168 h, rss, rel A]
url https://www.cyber.gc.ca/en/alerts-advisories · feed https://www.cyber.gc.ca/api/cccs/atom/v1/get?feed=alerts_advisories&lang=en
probe: new, 15 unseen in-window item(s)
  - 2026-12-01 Apache Struts security advisory (AV26-1218) <https://cyber.gc.ca/en/alerts-advisories/apache-struts-security-advisory-av26-1218>
  - 2026-12-01 Zyxel security advisory (AV26-1217) <https://cyber.gc.ca/en/alerts-advisories/zyxel-security-advisory-av26-1217>
  - 2026-12-01 [Control systems] Codesys security advisory (AV26-1216) <https://cyber.gc.ca/en/alerts-advisories/control-systems-codesys-security-advisory-av26-1216>
  - 2026-11-30 [Control systems] ABB security advisory (AV26-1215) <https://cyber.gc.ca/en/alerts-advisories/control-systems-abb-security-advisory-av26-1215>
  - 2026-11-30 Dell security advisory (AV26-1213) <https://cyber.gc.ca/en/alerts-advisories/dell-security-advisory-av26-1213>
  - 2026-11-27 Drupal security advisory (AV26-1209) – Update 1 <https://cyber.gc.ca/en/alerts-advisories/drupal-security-advisory-av26-1209>
  - 2026-11-27 GeoServer security advisory (AV26-1207) – Update 1 <https://cyber.gc.ca/en/alerts-advisories/geoserver-security-advisory-av26-1207>
  - 2026-11-27 Mitel security advisory (AV26-1212) <https://cyber.gc.ca/en/alerts-advisories/mitel-security-advisory-av26-1212>
  - 2026-11-26 PostgreSQL security advisory (AV26-1211) <https://cyber.gc.ca/en/alerts-advisories/postgresql-security-advisory-av26-1211>
  - 2026-11-25 Mitel security advisory (AV26-1184) – Update 1 <https://cyber.gc.ca/en/alerts-advisories/mitel-security-advisory-av26-1184>
  - 2026-11-25 GitLab security advisory (AV26-1210) <https://cyber.gc.ca/en/alerts-advisories/gitlab-security-advisory-av26-1210>
  - 2026-11-25 [Control systems] Hitachi security advisory (AV26-1208) <https://cyber.gc.ca/en/alerts-advisories/control-systems-hitachi-security-advisory-av26-1208>
  - … 3 more in work/<run-id>/probe.json
notes …raw HTML with the text inside. | 2026-10-09 (2026-10-09T0255Z-intel): promoted candidate to active: cited by published entries from the promotion-due count in the state digest (sources.promotion_due).

## sonicwall-psirt — SonicWall PSIRT [standard/active, new, lookback 153 h, rss, rel A]
url https://psirt.global.sonicwall.com/vuln-list · feed https://psirtapi.global.sonicwall.com/api/v1/feed/rss.xml
probe: new, 2 unseen in-window item(s)
  - 2026-12-01 CVE-2026-98432 – Linux Kernel IPv4 TCP Use-After-Free Vulnerability: Impact on SonicWall Products <https://psirt.global.sonicwall.com/vuln-detail/SNWLID-2026-0020>
  - 2026-11-27 NGINX2ROOT Vulnerability SonicWall Product Impact <https://psirt.global.sonicwall.com/vuln-detail/SNWLID-2026-0022>
notes …ID-YYYY-NNNN` returns JSON with the affected_products and fixed_software tables, credits and revision_history (extract drops the tables). fetch_method moves from jina (key pool dead, HTTP 402) to rss.

## nextjs-blog — Next.js (Vercel) blog and security updates [standard/candidate, new, lookback 129 h, rss, rel A]
url https://nextjs.org/blog · feed https://nextjs.org/feed.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-01 Upcoming Next.js December Security Release <https://nextjs.org/blog/upcoming-nextjs-security-release-december-2026>
notes …-10-19 intel run (main): product blog whose feed is legitimately mostly non-security (the health check saw two security terms); only the security-update posts matter, so `content_scope: general-news`.

## nodejs-security-releases — Node.js project security releases (nodejs.org vulnerability blog) [standard/candidate, new, lookback 129 h, rss, rel A]
url https://nodejs.org/en/blog/vulnerability/ · feed https://nodejs.org/en/feed/vulnerability.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-02 Wednesday, December 9, 2026 Security Releases <https://nodejs.org/en/blog/vulnerability/december-2026-security-releases>
notes …etch_source.py feed` (dated items back to 2026-03-24) and the 2026-10-21 release carried CVE-2026-111497 (Node2Shell), which no source in the pipeline surfaced until NCSC-NL relayed it two days later.

## dotnet-blog — .NET Blog (Microsoft) [standard/candidate, new, lookback 105 h, rss, rel A]
url https://devblogs.microsoft.com/dotnet/ · feed https://devblogs.microsoft.com/dotnet/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-01 Build a .NET decision agent with Microsoft Agent Framework and Foundry <https://devblogs.microsoft.com/dotnet/build-a-decisionpowered-dotnet-agent-with-microsoft-agent-framework-and-microsoft-foundry/>
notes …date: promote to active after 3 contributing runs. | 2026-10-26: content_scope general-news, because the blog carries mostly non-security .NET posts and only the servicing posts are security relevant.

## jfrog-security-research — JFrog Security Research [standard/active, new, lookback 168 h, rss, rel B]
url https://research.jfrog.com/ · feed https://research.jfrog.com/rss.xml
probe: new, 2 unseen in-window item(s)
  - 2026-12-01 Use-After-Forget: From Cluster Bus Bug to RCE in Redis <https://jfrog.com/blog/from-cluster-bus-bug-to-rce-in-redis/>
  - 2026-12-01 Game Cheats, Real Theft: Malware Lures Across 3,500+ Hugging Face Spaces <https://research.jfrog.com/post/hf-spaces-market-cheats-but-serves-malware/>
notes …d article bodies read with `extract`. Candidate: promote to active after 3 contributing runs. | 2026-10-29: promoted to active (promotion_due: cited by published entries from 3 or more distinct runs).

## veeam-kb-security — Veeam Knowledge Base (security bulletins) [standard/active, new, lookback 129 h, rss, rel A]
url https://www.veeam.com/knowledge-base.html?type=security · feed https://www.veeam.com/services/open/kb/rss-feed
probe: new, 20 unseen in-window item(s)
  - 2026-12-01 Proxmox VE Backups Start New Backup Chains After Upgrading to Veeam Backup & Replication 13.2 <https://www.veeam.com/kb4890>
  - 2026-12-01 Release Information for Veeam Backup for Microsoft 365 8.7 <https://www.veeam.com/kb4982>
  - 2026-12-01 Guest Processing Fails for Windows VMs With Multiple virtio Disks Without Serial Numbers in Veeam Plug-In for KubeVirt <https://www.veeam.com/kb4978>
  - 2026-12-01 Granular sudo Permissions for Linux File-Level Restore ("Other OS File Restore") <https://www.veeam.com/kb4975>
  - 2026-12-01 Red Hat OpenStack: Changed Block Tracking and Snapshot Consistency Across Volumes <https://www.veeam.com/kb4946>
  - 2026-12-01 Reducing Memory Usage on Windows-Based Veeam Backup & Replication by Disabling Services of Unused Features <https://www.veeam.com/kb4848>
  - 2026-12-01 Upgrading to Veeam Plug-in for Nutanix AHV v11 <https://www.veeam.com/kb4907>
  - 2026-12-01 Guest processing of Windows VMs fails with "Original volume name is not specified for the shadow" after a QEMU Guest Agent update <https://www.veeam.com/kb4937>
  - 2026-12-01 How to Manually Remove Veeam Components from Proxmox VE Cluster Nodes <https://www.veeam.com/kb4931>
  - 2026-12-01 Prerequisites for Adding a Proxmox VE Cluster or Host <https://www.veeam.com/kb4936>
  - 2026-12-01 Build Numbers and Versions of Veeam Plug-In for OpenStack <https://www.veeam.com/kb4979>
  - 2026-12-01 Backup repository did not respond within 25 minutes while saving backup metadata. <https://www.veeam.com/kb4968>
  - … 8 more in work/<run-id>/probe.json
notes …f works (`feed https://www.veeam.com/services/open/kb/rss-feed 10` returns dated items) and carries the 'Vulnerabilities Resolved in ...' bulletins among them, so content_scope is set to general-news.

## safedep — SafeDep (open-source supply-chain research) [standard/active, new, lookback 153 h, rss, rel B]
url https://safedep.io/blog · feed https://safedep.io/rss.xml
probe: new, 3 unseen in-window item(s)
  - 2026-11-30 The npm Malware Window: What Databricks' 5,400 Packages Say About Your Install Defenses <https://safedep.io/blog/npm-malware-window-databricks-5400-packages>
  - 2026-11-26 Block Malicious Packages in Docker Builds on CI Runners <https://safedep.io/blog/block-malicious-packages-docker-builds>
  - 2026-11-26 One Package Security Policy for Developer Machines and Pull Requests <https://safedep.io/blog/cloud-policy-package-security-policy>
notes … `extract` reads each post. Candidate: promote to active after 3 contributing runs. | 2026-10-30 (2026-10-30T0255Z-intel): promoted to active, cited by published entries from at least 3 distinct runs.

## aws-security-bulletins — AWS Security Bulletins [standard/active, new, lookback 105 h, rss, rel A]
url https://aws.amazon.com/security/security-bulletins/ · feed https://aws.amazon.com/security/security-bulletins/feed/
probe: new, 3 unseen in-window item(s)
  - 2026-12-01 Issue with Language Servers for AWS - MCP consent, command execution and workspace boundary issues (CVE-2026-137931, CVE-2026-137932, CVE-2026-137933, CVE-2026-137934, CVE-2026-137935) <https://aws.amazon.com/security/security-bulletins/rss/2026-206-aws/>
  - 2026-12-01 CVE-2026-139820 - Relative path traversal in AWS postgresql-logfdw <https://aws.amazon.com/security/security-bulletins/rss/2026-205-aws/>
  - 2026-11-30 CVE-2026-137930 - Improper removal of sensitive information on redirect in Strands Agents Tools <https://aws.amazon.com/security/security-bulletins/rss/2026-204-aws/>
notes …open items. Candidate: promote to active after 3 contributing runs. | 2026-11-24 intel fire (v4.25): promoted candidate to active: cited by 3 or more distinct runs (state digest sources.promotion_due)

## typo3-security-advisories — TYPO3 Security Team (news.typo3.com/security) [standard/candidate, new, lookback 129 h, rss, rel A]
url https://news.typo3.com/security · feed https://typo3.org/rss-security · recipe `feed https://typo3.org/rss-security 20`
probe: new, 10 unseen in-window item(s)
  - 2026-12-01 TYPO3-EXT-SA-2026-048: Cross-Site Scripting in extension "Form log" (formlog) <https://news.typo3.com/security/advisory/typo3-ext-sa-2026-048>
  - 2026-12-01 TYPO3-EXT-SA-2026-047: Multiple vulnerabilities in extension "Media Upload" (media_upload) <https://news.typo3.com/security/advisory/typo3-ext-sa-2026-047>
  - 2026-12-01 TYPO3-EXT-SA-2026-046: Multiple vulnerabilities in bundled package in extension "Auth0" (auth0) <https://news.typo3.com/security/advisory/typo3-ext-sa-2026-046>
  - 2026-12-01 TYPO3-EXT-SA-2026-045: Security Bypass in bundled packages in extension "Firewall" (firewall) <https://news.typo3.com/security/advisory/typo3-ext-sa-2026-045>
  - 2026-12-01 TYPO3-EXT-SA-2026-044: SQL Injection in extension "Address Listing" (sic_address) <https://news.typo3.com/security/advisory/typo3-ext-sa-2026-044>
  - 2026-12-01 TYPO3-EXT-SA-2026-043: Multiple vulnerabilities in extension "Import & Export" (t3import_export) <https://news.typo3.com/security/advisory/typo3-ext-sa-2026-043>
  - 2026-12-01 TYPO3-EXT-SA-2026-042: Multiple vulnerabilities in extension "TCA API" (tca_api) <https://news.typo3.com/security/advisory/typo3-ext-sa-2026-042>
  - 2026-12-01 TYPO3-EXT-SA-2026-041: Multiple vulnerabilities in extension "OAuth2 authentication and authorization" (oauth2) <https://news.typo3.com/security/advisory/typo3-ext-sa-2026-041>
  - 2026-12-01 TYPO3-EXT-SA-2026-040: Path traversal in extension "Documentation Hub" (documentationhub) <https://news.typo3.com/security/advisory/typo3-ext-sa-2026-040>
  - 2026-12-01 TYPO3-EXT-SA-2026-039: Authentication Bypass in extension "GSB Core" (gsb_core) <https://news.typo3.com/security/advisory/typo3-ext-sa-2026-039>
notes …rom the feed (advisory titles are CWE class names such as "Server-Side Request Forgery"); the feed is readable, dated and current, so content_scope general-news applies the readable-and-current check.

## ubuntu-usn — Ubuntu Security Notices (Canonical) [standard/active, new, lookback 57 h, rss, rel A]
url https://ubuntu.com/security/notices · feed https://ubuntu.com/security/notices/rss.xml
probe: new, 10 unseen in-window item(s)
  - 2026-12-01 USN-9367-1: zvbi vulnerabilities <https://ubuntu.com/security/notices/USN-9367-1>
  - 2026-12-01 USN-9366-1: USBGuard vulnerability <https://ubuntu.com/security/notices/USN-9366-1>
  - 2026-12-01 USN-9365-1: The Sleuth Kit vulnerabilities <https://ubuntu.com/security/notices/USN-9365-1>
  - 2026-12-01 USN-9364-1: rubyzip vulnerabilities <https://ubuntu.com/security/notices/USN-9364-1>
  - 2026-12-01 USN-9363-1: Nokogiri vulnerabilities <https://ubuntu.com/security/notices/USN-9363-1>
  - 2026-12-01 USN-9362-1: rtpengine vulnerability <https://ubuntu.com/security/notices/USN-9362-1>
  - 2026-12-01 USN-9361-1: qBittorrent vulnerabilities <https://ubuntu.com/security/notices/USN-9361-1>
  - 2026-12-01 USN-9360-1: pgpdump vulnerability <https://ubuntu.com/security/notices/USN-9360-1>
  - 2026-12-01 USN-9359-1: pgAgent vulnerability <https://ubuntu.com/security/notices/USN-9359-1>
  - 2026-12-01 USN-9358-1: Apache Log4cxx vulnerabilities <https://ubuntu.com/security/notices/USN-9358-1>
notes …y/CVE-<id> lists fixed builds per release and reads with `extract`. | 2026-11-24 intel fire (v4.25): promoted candidate to active: cited by 3 or more distinct runs (state digest sources.promotion_due)

## zyxel-psirt — Zyxel Networks PSIRT (security advisories) [standard/candidate, rotation, lookback 168 h, bridge, rel A]
url https://www.zyxel.com/global/en/support/security-advisories
notes …xtract https://www.zyxel.com/global/en/support/security-advisories` returns the listing markup (served via direct-raw, slimmed): each advisory is an `<a href="/global/en/support/security-advisories/<slug>">` with a `<time datetime>` publication stamp, newest first, ten per page; `extract` per advisory reads the affected models, fixed firmware and CVEs. Candidate: promote after 3 contributing runs.

## horizon3-ai — Horizon3.ai (Attack Research / NodeZero) [standard/active, rotation, lookback 168 h, webfetch, rel B]
url https://horizon3.ai/attack-research/
notes …it: B — original vuln discovery/disclosure with PoC/IOC; stays active. Sparse cadence (CVE-driven) is normal, not a failure. | 2026-10-18 (S1): `extract` of the attack-blogs post URL reads the full body; the listing needs WebFetch. | 2026-10-22 (S1): confirmed: WebFetch of https://horizon3.ai/attack-research/ lists dated posts; `extract` of the post URL and of its PoC repository page read cleanly.

## ssd-disclosure — SSD Secure Disclosure [standard/active, rotation, lookback 168 h, bridge, rel B]
url https://ssd-disclosure.com/advisories/ · recipe `url --direct https://ssd-disclosure.com/wp-json/wp/v2/posts?per_page=12&_fields=date,link,title`
notes …, so the failure was transient and the record stays as it is. | 2026-11-10: `python3 tools/fetch_source.py url 'https://ssd-disclosure.com/wp-json/wp/v2/posts?per_page=12&_fields=date,link,title'` returned dated posts on 2026-11-10 (newest 2026-10-29); re-test before relying on it (the captcha has blocked other transports). | 2026-11-17 intel run: the wp-json recipe works (newest post 2026-10-29).

## advisory-splunk — Splunk Security Advisories [standard/active, rotation, lookback 168 h, bridge, rel A]
url https://advisory.splunk.com/
notes … SOAR) read cleanly per advisory with `extract <URL>`; the SIEM/SOAR platform SOC teams run. | 2026-11-25 intel fire (v4.25): promoted candidate -> active (cited by entries from 4+ distinct runs; SVD-2026-1103 entry published this fire). Recipe: `url https://advisory.splunk.com/` returns the full advisory table; `extract https://advisory.splunk.com/advisories/SVD-2026-NNNN` returns per-CVE detail.

## censys-advisories — Censys (rapid-response advisories) [standard/active, rotation, lookback 168 h, bridge, rel B]
url https://censys.com/advisory/n-able-n-central/
notes … one advisory, the N-able N-central one of 2026-11-09). Candidate: promote to active after 3 contributing runs. | 2026-11-11 promoted to active: cited by published entries from 3 distinct runs (state digest sources.promotion_due). | 2026-11-25 intel fire (v4.25): the record URL is a single N-central advisory page dated 2026-11-09, not a listing, so it cannot surface new items; needs a listing URL.

## ellio-threat-research — ELLIO Threat Research Lab [standard/candidate, rotation, lookback 168 h, bridge, rel B]
url https://ellio.tech/en/blog/ · recipe `extract https://ellio.tech/en/blog/node2shell-cve-2026-111497-rce-on-stock-nodejs-builds/`
notes …telemetry on mass exploitation; its post of 2026-10-26 recorded the first exploit traffic for CVE-2026-111497 and is cited by the Node2Shell entry. No RSS (feed and sitemap paths 404); `extract https://ellio.tech/en/blog/` reads titles and teasers without hrefs, WebFetch of the listing returns the hrefs, and `extract <post URL>` reads a post. Candidate: promote to active after 3 contributing runs.

## infoguard-labs — InfoGuard Labs (Switzerland) [standard/active, rotation, lookback 168 h, rss, rel B]
url https://labs.infoguard.ch/ · feed https://labs.infoguard.ch/rss.xml
probe: stale-feed — 2026-09-28
notes … recipe surfaced a 22-CVE Swiss original-research disclosure (TeamDavid) that the pipeline had never covered. | 2026-11-28 intel fire (v4.25): source_health flagged stale-content (newest post 2026-09-28, 61 d against the 60 d default); the blog has not moved, its listing shows eight posts at gaps of 6 to 53 days (2026-04-09 to 2026-09-28), so max_staleness_days is set to 110 for a low-cadence lab.

## mikrotik-routeros-changelog — MikroTik RouterOS release channels and changelogs (upgrade.mikrotik.com) [standard/candidate, rotation, lookback 168 h, bridge, rel A]
url https://upgrade.mikrotik.com/routeros/NEWESTa7.stable · recipe `url --direct https://upgrade.mikrotik.com/routeros/7.24/CHANGELOG`
notes …y the disclosure policy. The notice for CVE-2026-84411 was the primary of a published entry. | 2026-10-19 intel run S1: NEWESTa7.stable works; the NEWEST7.* channels return stale 2023 values; the 7.24 CHANGELOG at https://upgrade.mikrotik.com/routeros/7.24/CHANGELOG reads direct. | 2026-11-25 intel fire (v4.25): changelog read: `url --direct https://download.mikrotik.com/routeros/<ver>/CHANGELOG`.

## mitel-security-advisories — Mitel Product Security Advisories [standard/active, rotation, lookback 168 h, bridge, rel A]
url https://www.mitel.com/support/security-advisories
notes …ted command injection, drove the 2026-11-18 entry); `extract https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-NNNN` reads each advisory, no feed found, and the patch articles sit behind a customer login. Added as a candidate; promote after three contributing runs. | 2026-11-19: promoted to active after three contributing runs (state digest promotion_due).

## mozilla-mfsa — Mozilla Foundation Security Advisories [standard/active, rotation, lookback 168 h, webfetch, rel A]
url https://www.mozilla.org/en-US/security/advisories/
notes …-07-05 admiralty audit: A — first-party PSIRT, official MFSA advisories for Mozilla's own products; authoritative ground truth. Reliability HIGH->A, status stays active. A justified: definitive first-party disclosure source, direct authority over what it reports. | 2026-10-10: `extract` of the advisories index drops list items under most date headings; WebFetch of the index returns the advisories.

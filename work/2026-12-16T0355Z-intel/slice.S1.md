# Your mission (S1)

Which vulnerabilities entered *confirmed* in-the-wild exploitation in-window? Which new flaws carry the imminent-exploitation profile (pre-auth RCE on an exposed edge class plus a public PoC plus verified scanning, or mechanics that force the timeline)? A flaw the regular patch cycle handles is a one-line drop. For every scheduled multi-product release in the window (Patch Tuesday, Oracle, SAP, Adobe, Fortinet, Ivanti, Cisco bundles, a CERT's multi-product bundle), which CVEs are exploited, publicly disclosed, or pre-auth network-reachable at CVSS ≥ 9.0? Each returns as an item or with a one-line drop reason, read from the vendor's own structured table (risk matrix, CSAF, update guide: for Microsoft one `msrc triage <YYYY-Mon>` prints every row at this bar, v4.115, and for Oracle one `oracle triage <YYYY-Mon>`, v4.117). Did a vendor or CERT revise an advisory a recent entry cites, or one behind an entry that still marks a CVE no-patch (replaced hotfix, new exploitation status, incomplete fix)? The revision watch at the end of your slice answers it mechanically: every cited advisory that changed since an earlier fire read it, with the lines the publisher added. Each one that moves what a defender does is an `update-of` item. Watchlisted products (the definition's § Organization watchlist duties). Shape: exploitation ground truth first (KEV, EUVD), then advisories and exploit research. Every candidate CVE pivots to the vendor advisory for component, prerequisites, affected and fixed versions, exploitation status with the named cluster, and passages.

# Slice S1 — 58 records (window 26 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row). An item marked `[covered? <term> → <entry>]` names a story that in-window entry carries (its parenthesis: whether the entry cites this publisher, and whether the item is dated after the entry's last update, v4.122): open it only when its title promises a development the entry lacks, which an uncited publisher or a later date makes likely (`coverage_lookup.py check` prints the entry), and when the term is a false match, triage it as new. A mark reading `<CVE> (older entry)` names an entry outside the coverage window that carries the CVE: news on it is most likely a development, an update record on that entry when it clears PD-11.

## advisories-ncsc-nl — NCSC-NL — Security Advisories [essential/active, essential, lookback 26 h, rss, rel A]
url https://advisories.ncsc.nl/rss/advisories
probe: new, 2 unseen in-window item(s)
  - 2026-12-15 NCSC-2026-0568 [1.00] [M/H] Kwetsbaarheden verholpen in Trellix HX Console <https://advisories.ncsc.nl/advisory?id=NCSC-2026-0568>
  - 2026-12-15 NCSC-2026-0567 [1.00] [M/H] Kwetsbaarheden verholpen in HPE Networking Fabric Composer <https://advisories.ncsc.nl/advisory?id=NCSC-2026-0567>
notes …orking read. | 2026-12-05 v4.67: `extract https://advisories.ncsc.nl/advisory?id=<id>` reads the advisory through its CSAF and caches it under that URL; `ncsc-nl csaf <id>` caches the same text there.

## anssi-fr — ANSSI / CERT-FR [essential/active, essential, lookback 26 h, api, rel A]
url https://www.cert.ssi.gouv.fr/ · feed https://www.cert.ssi.gouv.fr/feed/
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-14

## bsi-de — BSI Germany — CERT-Bund WID [essential/active, essential, lookback 26 h, rss, rel A]
url https://wid.cert-bund.de/content/public/securityAdvisory/rss · recipe `bsi-rss --hours 48 --feed`, probed as `bsi-rss --hours 48 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 36 unseen in-window item(s)
  - 2026-12-15 [UPDATE] [kritisch] Redis: Mehrere Schwachstellen (WID-SEC-2025-2196) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2025-2196>
  - 2026-12-15 [NEU] [hoch] OWASP ModSecurity: Mehrere Schwachstellen (WID-SEC-2026-5300) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5300>
  - 2026-12-15 [NEU] [hoch] Net-SNMP: Mehrere Schwachstellen ermöglichen Ausführen von beliebigem Programmcode (WID-SEC-2026-5299) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5299>
  - 2026-12-15 [NEU] [niedrig] BigBlueButton: Mehrere Schwachstellen ermöglichen Denial of Service und Offenlegung (WID-SEC-2026-5298) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5298>
  - 2026-12-15 [NEU] [hoch] IBM DataPower Gateway: Mehrere Schwachstellen (WID-SEC-2026-5297) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5297>
  - 2026-12-15 [NEU] [mittel] Linksys Router: Schwachstelle ermöglicht Offenlegung von Informationen (WID-SEC-2026-5296) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5296>
  - 2026-12-15 [NEU] [mittel] Flowise: Schwachstelle ermöglicht Umgehen von Sicherheitsvorkehrungen (WID-SEC-2026-5295) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5295>
  - 2026-12-15 [NEU] [hoch] IBM QRadar SIEM: Mehrere Schwachstellen (WID-SEC-2026-5294) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5294>
  - 2026-12-15 [NEU] [mittel] GitLab: Schwachstelle ermöglicht Ausführen von beliebigem Programmcode mit Benutzerrechten (WID-SEC-2026-5293) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5293>
  - 2026-12-15 [NEU] [hoch] Zyxel Switch: Schwachstelle ermöglicht Privilegieneskalation und Codeausführung (WID-SEC-2026-5292) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5292>
  - 2026-12-15 [NEU] [hoch] N-able N-Central: Mehrere Schwachstellen (WID-SEC-2026-5291) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5291>
  - 2026-12-15 [NEU] [hoch] TYPO3 Core und Extensions: Mehrere Schwachstellen (WID-SEC-2026-5290) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5290>
  - … 24 more: `python3 tools/plan_sweep.py <run-id> --items bsi-de`
notes …ortal URL>` reads a WID-SEC advisory through its CSAF (notes, products, CVEs, references, revision history) and caches it under the portal URL entries cite; `bsi-csaf <id>` caches the same text there.

## cert-eu — CERT-EU [essential/active, essential, lookback 26 h, api, rel A]
url https://cert.europa.eu/publications/security-advisories · feed https://cert.europa.eu/publications/security-advisories-rss
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-10

## cert-pl — CERT Polska / NASK [essential/active, essential, lookback 26 h, rss, rel A]
url https://cert.pl/en/news/ · feed https://cert.pl/en/rss.xml
probe: new, 3 unseen in-window item(s)
  - 2026-12-15 Vulnerabilities in Mailgoose software <https://cert.pl/en/posts/2026/12/CVE-2026-151669/>
  - 2026-12-15 Vulnerabilities in LMS software <https://cert.pl/en/posts/2026/12/CVE-2026-147450/>
  - 2026-12-15 Vulnerability in djangorestframework-datatables software <https://cert.pl/en/posts/2026/12/CVE-2026-127144/>
notes …cted setup review) | 2026-12-13 2026-12-13 audit: RSS current (items of 2026-12-08 and 2026-12-11, CVE disclosures in niche products); zero window items is the publisher's content, not a recipe fault.

## cisa-advisories — CISA Cybersecurity Advisories [essential/active, essential, lookback 26 h, bridge, rel A]
url https://www.cisa.gov/news-events/cybersecurity-advisories · feed https://www.cisa.gov/cybersecurity-advisories/all.xml · recipe `cisa csaf-recent 10`
probe: new, 20 unseen in-window item(s)
  - 2026-12-15 Siemens Polarion <https://www.cisa.gov/news-events/ics-advisories/icsa-26-349-08>
  - 2026-12-15 Siemens COMOS <https://www.cisa.gov/news-events/ics-advisories/icsa-26-349-07>
  - 2026-12-15 Siemens WIBU CodeMeter Runtime <https://www.cisa.gov/news-events/ics-advisories/icsa-26-349-17>
  - 2026-12-15 Schneider Electric PowerLogic Engineering Suite <https://www.cisa.gov/news-events/ics-advisories/icsa-26-349-05>
  - 2026-12-15 Siemens SENTRON 7KT PAC1261 Data Manager <https://www.cisa.gov/news-events/ics-advisories/icsa-26-349-11>
  - 2026-12-15 CISA Adds Two Known Exploited Vulnerabilities to Catalog <https://www.cisa.gov/news-events/alerts/2026/12/15/cisa-adds-two-known-exploited-vulnerabilities-catalog>
  - 2026-12-15 Siemens SIMATIC S7 PLCs Web Server <https://www.cisa.gov/news-events/ics-advisories/icsa-26-349-13>
  - 2026-12-15 Schneider Electric Modicon, PacDrive, EcoStruxure Microgrid, Battery Energy Storage System <https://www.cisa.gov/news-events/ics-advisories/icsa-26-349-04>
  - 2026-12-15 Schneider Electric Google Brotli Decoder <https://www.cisa.gov/news-events/ics-advisories/icsa-26-349-03>
  - 2026-12-15 Siemens SCALANCE LPE9403 and LPE9423 <https://www.cisa.gov/news-events/ics-advisories/icsa-26-349-10>
  - 2026-12-15 Siemens debsbom <https://www.cisa.gov/news-events/ics-advisories/icsa-26-349-18>
  - 2026-12-15 Siemens Tecnomatix Plant Simulation <https://www.cisa.gov/news-events/ics-advisories/icsa-26-349-16>
  - … 8 more: `python3 tools/plan_sweep.py <run-id> --items cisa-advisories`
notes …02 it carries the 2026-11-30 agentic-framework alert and the KEV-addition alerts, so no separate alerts feed is needed. The direct read works again, and the probe swept it as quiet in the 13:25Z fire.

## cisa-kev — CISA Known Exploited Vulnerabilities Catalog [essential/active, essential, lookback 26 h, api, rel A]
url https://www.cisa.gov/known-exploited-vulnerabilities-catalog
notes ….08.18 and the four 2026-08-18 additions; the feed path works when every cisa.gov HTML path 403s. | 2026-09-30 (v4.18): KEV stays on `cisa-kev`, which reads in-container with no reader. CLAUDE.md now allows WebFetch on cisa.gov pages that have no structured recipe (news, alerts, directives), so the older 'Do NOT call WebFetch on cisa.gov' line applies to the KEV feed only. (2026-09-30T0634Z-audit)

## enisa-euvd — ENISA EU Vulnerability Database (EUVD) [essential/active, essential, lookback 26 h, api, rel A]
url https://euvd.enisa.europa.eu/ · recipe `enisa-euvd window --hours 48`
notes …ads the window itself with `fetch_source.py enisa-euvd window --hours <window>` (the search API paged, every record at 9.0+ published in the window plus the exploited listing's updates, compact rows) and closes slice.S1.md with it, CVEs already in cves_seen folded. The `recent` listings return eight rows each and are a spot check only. Drill a row through the vendor advisory its record references.

## ncsc-ch-security-hub — NCSC Switzerland — Cyber Security Hub (CSH) / GovCERT.ch [essential/active, essential, lookback 26 h, api, rel A]
url https://security-hub.ncsc.admin.ch/#/dashboard · recipe `ncsc-csh recent 1 --json`, probed as `ncsc-csh recent 60 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-11

## ncsc-uk — NCSC UK [essential/active, essential, lookback 26 h, bridge, rel A]
url https://www.ncsc.gov.uk/section/keep-up-to-date/reports-advisories · feed https://www.ncsc.gov.uk/api/1/services/v1/all-rss-feed.xml
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-09

## watchtowr — watchTowr Labs [essential/active, essential, lookback 26 h, rss, rel B]
url https://labs.watchtowr.com/ · feed https://labs.watchtowr.com/rss/
probe: quiet, 0 unseen in-window item(s) — newest item 2026-11-05
notes …`extract` reads it); the labs RSS feed does not carry them, so the feed under-collects. | 2026-12-13 2026-12-13 audit: RSS reads; newest post 2026-11-05, so the publisher was quiet through the window.

## fortinet-psirt — Fortinet FortiGuard PSIRT advisories [essential/active, essential, lookback 26 h, rss, rel A]
url https://fortiguard.fortinet.com/psirt · feed https://filestore.fortinet.com/fortiguard/rss/ir.xml
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-14

## msrc-update-guide — Microsoft Security Response Center, Security Update Guide [essential/active, essential, lookback 26 h, api, rel A]
url https://msrc.microsoft.com/update-guide · recipe `msrc recent 10`, probed as `msrc recent 60 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 10 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items msrc-update-guide` lists them)
  - 2026-12-15 CVE-2026-21413 Raw Image Extension Remote Code Execution Vulnerability [pre-auth network] (CVSS 9.8) (revised: Information published.) <https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-21413>
  - 2026-12-15 CVE-2026-62840 Linux Kernel Elevation of Privilege Vulnerability (CVSS 7.0) (revised: Information published.) <https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-62840>
  - 2026-12-15 CVE-2026-122658 HTTP.sys Information Disclosure Vulnerability (CVSS 4.7) (revised: Information published.) <https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-122658>
  - 2026-12-15 CVE-2026-130288 Microsoft Office Remote Code Execution Vulnerability (CVSS 8.8) (revised: Information published.) <https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-130288>
  - 2026-12-15 CVE-2026-126507 Windows Hyper-V Remote Code Execution Vulnerability (CVSS 7.5) (revised: Information published.) <https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-126507>
  - 2026-12-15 CVE-2026-130184 Microsoft Office SharePoint Spoofing Vulnerability (CVSS 6.5) (revised: Information published.) <https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-130184>
  - 2026-12-15 CVE-2026-121674 PowerShell Information Disclosure Vulnerability (CVSS 6.1) (revised: Information published.) <https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-121674>
  - 2026-12-15 CVE-2026-121680 Windows NTLM Spoofing Vulnerability (CVSS 7.5) (revised: Information published.) <https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-121680>
  - 2026-12-15 CVE-2026-123391 Microsoft Office SharePoint Elevation of Privilege Vulnerability (CVSS 8.8) (revised: Information published.) <https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-123391>
  - 2026-12-15 CVE-2026-119975 Visual Studio Code Remote Code Execution Vulnerability (CVSS 8.8) (revised: Information published.) <https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-119975>
notes … every row of its seven-day window and ranks those rows first, so the twelve the slice shows on a Patch Tuesday (about 1,100 rows) lead with the zero-day. Never `msrc cvrf` for a triage (about 40 MB).

## paloalto-psirt — Palo Alto Networks Security Advisories [essential/active, essential, lookback 26 h, rss, rel A]
url https://security.paloaltonetworks.com/ · feed https://security.paloaltonetworks.com/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-15 CVE-2026-0337 Idira PAM Self-Hosted - PSM: Sensitive Information Disclosure in Deployment Logs (Severity: MEDIUM) <https://security.paloaltonetworks.com/CVE-2026-0337>
notes …28 (S1): https://security.paloaltonetworks.com/json/CVE-<id> returns the advisory as CVE JSON with `exploits`, CVSS 4.0 metrics and a timestamped timeline; extract of the HTML page drops the Timeline.

## censys-blog — Censys Research [standard/active, new, lookback 26 h, rss, rel B]
url https://censys.com/resources/blog/ · feed https://censys.com/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-15 NSPM-19 Gives Agencies 30 Days to Build a Living Inventory: Here’s What It Will Take <https://censys.com/blog/nspm-19-gives-agencies-30-days-to-build-a-living-inventory-heres-what-it-will-take/>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## checkpoint-support — Check Point Software Technologies [standard/active, new, lookback 26 h, bridge, rel A]
url https://support.checkpoint.com/results/sk/sk185222 · recipe `enisa-euvd vendor checkpoint --days 7 --feed`, probed as `enisa-euvd vendor checkpoint --days 7 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 1 unseen in-window item(s)
  - 2026-12-15 checkpoint: checkpoint Quantum Security Management · 1 CVE(s) CVE-2026-146477 · max 8.7 <https://support.checkpoint.com/results/sk/sk1000494>
notes …days, one item per advisory they cite (health_cmd). EUVD carries a CNA's records within hours of the advisory and at any score, where the S1 EUVD window stops at 9.0. Read the advisory the item links.

## chrome-releases — Chrome Releases (Security Updates) [standard/active, new, lookback 26 h, rss, rel A]
url https://chromereleases.googleblog.com/ · feed https://feeds.feedburner.com/GoogleChromeReleases · recipe `extract https://chromereleases.googleblog.com/search/label/Stable%20updates`
probe: new, 5 unseen in-window item(s)
  - 2026-12-15 Chrome for Android Update <https://chromereleases.googleblog.com/2026/12/chrome-for-android-update_01932218289.html>
  - 2026-12-15 Extended Stable Update for Desktop <https://chromereleases.googleblog.com/2026/12/extended-stable-update-for-desktop_01746129279.html>
  - 2026-12-15 Stable Channel Update for Desktop <https://chromereleases.googleblog.com/2026/12/stable-channel-update-for-desktop_0515809033.html>
  - 2026-12-15 Chrome Stable for iOS Update <https://chromereleases.googleblog.com/2026/12/chrome-stable-for-ios-update_01243705994.html>
  - 2026-12-15 Chrome Dev for Android Update <https://chromereleases.googleblog.com/2026/12/chrome-dev-for-android-update_01792384643.html>
notes …m/2026/11/stable-channel-update-for-desktop.html) reads the full release notes. | 2026-11-23 run (2026-11-23T0355Z-intel): the post feed 302s: use the feedburner feed plus a raw url fetch on the post.

## hadrian-labs — Hadrian [standard/active, new, lookback 26 h, bridge, rel B]
url https://hadrian.io/blog · recipe `sitemap https://hadrian.io/sitemap.xml --prefix https://hadrian.io/blog/`
probe: new, 2 unseen in-window item(s) — 9 pages carry the lastmod 2026-12-15, a site-wide re-save rather than 9 new posts (7 listed by an earlier fire's probe and left out): take each post's date from the listing page before triaging (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-15 ai for offensive security access now sets the ceiling <https://hadrian.io/blog/ai-for-offensive-security-access-now-sets-the-ceiling>
  - 2026-12-15 forgotten internet assets 2027 <https://hadrian.io/blog/forgotten-internet-assets-2027>
notes …nt. | 2026-12-03 (platform review): the probe reads the site's sitemap under the blog path, slug titles and lastmod dates, so a re-saved old post can show as new (take each post's date from its page).

## keycloak — Keycloak Project (security advisories / release notes) [standard/active, new, lookback 26 h, rss, rel A]
url https://www.keycloak.org/security · feed https://www.keycloak.org/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-15 Keycloak 26.8.3 released <https://www.keycloak.org/2026/12/keycloak-2683-released>
notes …9-29: rss_url pinned to https://www.keycloak.org/rss.xml (fetch_method is rss but the feed lived only in the notes, so it never reached the research slice). (2026-09-29 operator-directed setup review)

## mozilla-mfsa — Mozilla Foundation Security Advisories [standard/active, new, lookback 26 h, bridge, rel A]
url https://www.mozilla.org/en-US/security/advisories/ · feed https://github.com/mozilla/foundation-security-advisories/commits/main/announce.atom
probe: new, 2 unseen in-window item(s)
  - 2026-12-15 Update advisory YML files <https://github.com/mozilla/foundation-security-advisories/commit/abdc2eb04f721d77516ddeb6d01c56359d4cad94>
  - 2026-12-15 Update advisory YML files <https://github.com/mozilla/foundation-security-advisories/commit/f3efeaed7df33bf473cf1dd6b40f3a4d7b53f282>
notes …s_url is the advisory repository's commit feed, whose titles carry no security vocabulary, so the health check judges the advisory listing (extract reads it); the planner still probes the commit feed.

## mysites-guru — mySites.guru (Joomla/WordPress fleet security) [standard/active, new, lookback 26 h, rss, rel B]
url https://mysites.guru/blog/ · feed https://mysites.guru/rss.xml
probe: new, 6 unseen in-window item(s)
  - 2026-12-15 Easy Local Google Fonts 6.1.0: Older Versions Saved Files That Were Not Fonts <https://mysites.guru/blog/easy-local-google-fonts-6-1-0-security-release/>
  - 2026-12-15 TZ Portfolio 5.0.0 Fixes a No-Login SQL Injection TZ Portfolio+ Still Has <https://mysites.guru/blog/tz-portfolio-5-0-0-sql-injection/>
  - 2026-12-15 Dropfiles 6.6.0: Visitors Could Read configuration.php Through the Import <https://mysites.guru/blog/dropfiles-6-6-0-security-release/>
  - 2026-12-15 HikaShop 6.8.5 Fixes a CardSave Flaw That Let Guests Mark Orders Paid <https://mysites.guru/blog/hikashop-6-8-5-security-release/>
  - 2026-12-15 Visforms 5.6.7, 6.2.4 and 6.3.1 Fix a Public SQL Injection Again <https://mysites.guru/blog/visforms-5-6-7-6-2-4-security-release/>
  - 2026-12-15 Astroid Framework 3.6.3 Fixes a Stored XSS in Article Type Fields <https://mysites.guru/blog/astroid-framework-3-6-3-stored-xss/>
notes …udits (2026-07-26, 08-02, 08-24) recovered a miss from this stream. `https://mysites.guru/rss.xml` returns HTTP 200 with dated items over direct transport (verified 2026-08-24). Do NOT re-pin to jina.

## pwn-ai — PWN.AI (Nigusu Kasahun) [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://pwn.ai/blog/ · recipe `sitemap https://pwn.ai/sitemap.xml --prefix https://pwn.ai/blog/`
probe: new, 2 unseen in-window item(s), 1 already cited, 7 triaged and dropped by an earlier fire (`--items pwn-ai` lists them) — an earlier fire's probe listed every unseen page: each lastmod moved on an old page, a revision or a re-save, so open one only where a revision would matter (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-16 cve 2025 54322 zeroday unauthenticated root rce affecting 70 000 hosts <https://pwn.ai/blog/cve-2025-54322-zeroday-unauthenticated-root-rce-affecting-70-000-hosts> [listed before: its lastmod moved, not a new post]
  - 2026-12-16 the search for agi through security and novelity <https://pwn.ai/blog/the-search-for-agi-through-security-and-novelity> [listed before: its lastmod moved, not a new post]
notes …e health check reads it inside the container (extract+direct), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## snyk-research — Snyk Security Research [standard/active, new, lookback 26 h, rss, rel B]
url https://snyk.io/blog/ · feed https://snyk.io/blog/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-15 From NSA Guidance to Action: Planning Your Post-Quantum Migration with Snyk <https://snyk.io/blog/planning-your-post-quantum-migration-snyk/>
notes …2026-09-29: rss_url pinned to https://snyk.io/blog/feed/ (fetch_method is rss but the feed lived only in the notes, so it never reached the research slice). (2026-09-29 operator-directed setup review)

## socket-dev-blog — Socket Security (socket.dev blog) [standard/active, new, lookback 26 h, rss, rel B]
url https://socket.dev/blog · feed https://socket.dev/api/blog/feed.atom
probe: new, 1 unseen in-window item(s)
  - 2026-12-15 Bex Supply Chain Attack Exfiltrates Cloud and Kubernetes Credentials Through Public GitHub Actions Logs <https://socket.dev/blog/bex-compromise?utm_medium=feed>
notes … (S4): `extract https://socket.dev/blog/litellm-attack-timeline` returns only the first paragraph (852 chars, article body is client-rendered); WebFetch read the full post. Recipe note for the record.

## sonatype — Sonatype (Software Supply Chain Research) [standard/active, new, lookback 26 h, rss, rel B]
url https://www.sonatype.com/blog · feed https://www.sonatype.com/blog/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-15 How CI/CD Strains Open Source and What Teams Can Do <https://www.sonatype.com/blog/how-ci/cd-strains-open-source-and-what-teams-can-do>
notes … rss_url pinned to https://www.sonatype.com/blog/rss.xml (fetch_method is rss but the feed lived only in the notes, so it never reached the research slice). (2026-09-29 operator-directed setup review)

## tenable-research — Tenable Research [standard/active, new, lookback 26 h, rss, rel B]
url https://www.tenable.com/blog · feed https://feeds.feedburner.com/tenable/qaXL
probe: new, 1 unseen in-window item(s)
  - 2026-12-15 Oracle December 2026 Critical Security Patch Update Addresses 281 CVEs <https://www.tenable.com/blog/oracle-december-2026-critical-security-patch-update-addresses-281-cves>
notes …with zero static post links, but the shell itself advertises the real feed: rss_url set to https://feeds.feedburner.com/tenable/qaXL (verified: 10 full-body dated items). fetch_method switched to rss.

## trustwave-spiderlabs — LevelBlue (formerly Trustwave) SpiderLabs [standard/active, new, lookback 26 h, rss, rel B]
url https://www.levelblue.com/blogs/spiderlabs-blog · feed https://www.levelblue.com/blogs/spiderlabs-blog/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-15 AnyDesk: Overview, Abuse Cases, and Security Countermeasures <https://www.levelblue.com/blogs/spiderlabs-blog/anydesk-overview-abuse-cases-and-security-countermeasures>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## gitlab-security — GitLab security releases [standard/active, new, lookback 26 h, rss, rel A]
url https://about.gitlab.com/releases/categories/releases/ · feed https://about.gitlab.com/security-releases.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-15 GitLab Critical Patch Release: 19.6.4, 19.5.11, 19.4.13 <https://docs.gitlab.com/releases/patches/patch-release-gitlab-19-6-4-released/>
notes …itlab.com/security-releases.xml 5` (direct; Critical Patch Release 19.4.1 dated 2026-09-23 at probe), then `extract` the release post for the per-CVE table. (2026-09-29 operator-directed setup review)

## siemens-productcert — Siemens ProductCERT security advisories [standard/active, new, lookback 26 h, rss, rel A]
url https://cert-portal.siemens.com/productcert/ · feed https://cert-portal.siemens.com/productcert/rss/advisories.atom
probe: new, 1 unseen in-window item(s)
  - 2026-12-15 SSA-944461 V1.0: SSH Vulnerability in Siveillance Intrusion <https://cert-portal.siemens.com/productcert/html/ssa-944461.html>
notes …26-11-29 intel run (S1): `extract` drops the first (product) column of the affected-products table; read the raw HTML with `url --direct` to get product names, the revision history survives `extract`.

## atlassian-security-advisories — Atlassian Security Advisories & Bulletins (Data Center / Server products) [standard/active, new, lookback 26 h, bridge, rel A]
url https://confluence.atlassian.com/security/security-advisories-bulletins-1236937381.html · feed https://jira.atlassian.com/sr/jira.issueviews:searchrequest-rss/temp/SearchRequest.xml?jqlQuery=labels%3Dsecurity+order+by+created+desc&tempMax=50
probe: new, 1 unseen in-window item(s)
  - 2026-12-15 [CONFSERVER-104686] DoS (Denial of Service) ws Dependency in Confluence Data Center <https://jira.atlassian.com/browse/CONFSERVER-104686> [covered? confluence → 2026-11-11/confluence-dc-cve-2026-90436-apache-axis-remote-api-rce (publisher not cited, dated after its last update)]
notes …c Jira as RSS, the security-labelled issues newest first (one ticket per product and flaw, with its CVE and fixed versions, the tickets the monthly bulletin collects). Cite the bulletin or the ticket.

## cccs-alerts — Canadian Centre for Cyber Security, alerts and advisories feed [standard/active, new, lookback 26 h, rss, rel A]
url https://www.cyber.gc.ca/en/alerts-advisories · feed https://www.cyber.gc.ca/api/cccs/atom/v1/get?feed=alerts_advisories&lang=en
probe: new, 4 unseen in-window item(s)
  - 2026-12-15 Mozilla security advisory (AV26-1268) <https://cyber.gc.ca/en/alerts-advisories/mozilla-security-advisory-av26-1268>
  - 2026-12-15 VMware security advisory (AV26-1203) – Update 1 <https://cyber.gc.ca/en/alerts-advisories/vmware-security-advisory-av26-1203>
  - 2026-12-15 GitLab security advisory (AV26-1267) <https://cyber.gc.ca/en/alerts-advisories/gitlab-security-advisory-av26-1267>
  - 2026-12-15 Apple security advisory (AV26-1266) <https://cyber.gc.ca/en/alerts-advisories/apple-security-advisory-av26-1266>
notes …raw HTML with the text inside. | 2026-10-09 (2026-10-09T0255Z-intel): promoted candidate to active: cited by published entries from the promotion-due count in the state digest (sources.promotion_due).

## nextjs-blog — Next.js (Vercel) blog and security updates [standard/candidate, new, lookback 26 h, rss, rel A]
url https://nextjs.org/blog · feed https://nextjs.org/feed.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-15 December 2026 Security Release <https://nextjs.org/blog/december-2026-security-release>
notes …-10-19 intel run (main): product blog whose feed is legitimately mostly non-security (the health check saw two security terms); only the security-update posts matter, so `content_scope: general-news`.

## dotnet-blog — .NET Blog (Microsoft) [standard/candidate, new, lookback 26 h, rss, rel A]
url https://devblogs.microsoft.com/dotnet/ · feed https://devblogs.microsoft.com/dotnet/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-15 Introducing IDecisionClient (experimental): Ask AI models for decisions in .NET <https://devblogs.microsoft.com/dotnet/decisions-dotnet-preview/>
notes …date: promote to active after 3 contributing runs. | 2026-10-26: content_scope general-news, because the blog carries mostly non-security .NET posts and only the servicing posts are security relevant.

## jfrog-security-research — JFrog Security Research [standard/active, new, lookback 26 h, rss, rel B]
url https://research.jfrog.com/ · feed https://research.jfrog.com/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-15 Agent Takeout: Hugging Face Model Delivers a RAT and Monero Miner Exclusively to Agents <https://research.jfrog.com/post/agent-akeout-hugging-face-model-delivers-a-ret-and-monero-miner-exclusively-to-agents/>
notes …d article bodies read with `extract`. Candidate: promote to active after 3 contributing runs. | 2026-10-29: promoted to active (promotion_due: cited by published entries from 3 or more distinct runs).

## veeam-kb-security — Veeam Knowledge Base (security bulletins) [standard/active, new, lookback 26 h, rss, rel A]
url https://www.veeam.com/knowledge-base.html?type=security · feed https://www.veeam.com/services/open/kb/rss-feed
probe: new, 9 unseen in-window item(s), 3 already cited
  - 2026-12-15 How to Enable View Customization in Veeam Service Provider Console 9.4 <https://www.veeam.com/kb4977>
  - 2026-12-15 How to assign several hosted Veeam Backup & Replication servers to one company in Veeam Service Provider Console v9.4 <https://www.veeam.com/kb4986>
  - 2026-12-15 Vulnerability Resolved in Veeam Recovery Orchestrator 13.1.2 <https://www.veeam.com/kb4981>
  - 2026-12-15 Veeam Customer Portal - Unified Role Model <https://www.veeam.com/kb4884>
  - 2026-12-15 List of Security Fixes and Improvements in Veeam Service Provider Console <https://www.veeam.com/kb4856>
  - 2026-12-15 Release Information for Veeam Service Provider Console 9 and Updates <https://www.veeam.com/kb4788>
  - 2026-12-15 Release Information for Veeam Backup & Replication 12.3 <https://www.veeam.com/kb4696>
  - 2026-12-15 Build Numbers and Versions of Veeam Service Provider Console <https://www.veeam.com/kb4464>
  - 2026-12-15 Build Numbers and Versions of Veeam Backup & Replication <https://www.veeam.com/kb2680>
notes …f works (`feed https://www.veeam.com/services/open/kb/rss-feed 10` returns dated items) and carries the 'Vulnerabilities Resolved in ...' bulletins among them, so content_scope is set to general-news.

## safedep — SafeDep (open-source supply-chain research) [standard/active, new, lookback 26 h, rss, rel B]
url https://safedep.io/blog · feed https://safedep.io/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-15 bex CI Compromise: Secrets Leaked Through Public GitHub Actions Logs <https://safedep.io/blog/bex-ci-compromise>
notes … `extract` reads each post. Candidate: promote to active after 3 contributing runs. | 2026-10-30 (2026-10-30T0255Z-intel): promoted to active, cited by published entries from at least 3 distinct runs.

## aws-security-bulletins — AWS Security Bulletins [standard/active, new, lookback 26 h, rss, rel A]
url https://aws.amazon.com/security/security-bulletins/ · feed https://aws.amazon.com/security/security-bulletins/feed/
probe: new, 4 unseen in-window item(s)
  - 2026-12-15 CVE-2026-151629 - Uncontrolled search path element in the update command in AWS CLI v2 on Windows <https://aws.amazon.com/security/security-bulletins/rss/2026-220-aws/>
  - 2026-12-15 CVE-2026-151630 - Improper preservation of per-user storage permissions in the Gen2 migration generator in AWS Amplify CLI <https://aws.amazon.com/security/security-bulletins/rss/2026-219-aws/>
  - 2026-12-15 Issue with Loom for AWS - Authorization, authentication and server-side request forgery issues <https://aws.amazon.com/security/security-bulletins/rss/2026-218-aws/>
  - 2026-12-15 Issue with Media Resource Manager - API authentication and authorization issues (CVE-2026-151562, CVE-2026-152803, CVE-CVE-2026-152804) <https://aws.amazon.com/security/security-bulletins/rss/2026-217-aws/>
notes …open items. Candidate: promote to active after 3 contributing runs. | 2026-11-24 intel fire (v4.25): promoted candidate to active: cited by 3 or more distinct runs (state digest sources.promotion_due)

## oss-security — oss-security mailing list (openwall.com) [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.openwall.com/lists/oss-security/ · feed https://seclists.org/rss/oss-sec.rss
probe: new, 15 unseen in-window item(s) · the feed reaches back only to 2026-12-15T20:02Z: read the listing for what the source published between the lookback start and then
  - 2026-12-15 Re: rsyslog: omusrmsg: local users can make rsyslogd overwrite files as root <https://seclists.org/oss-sec/2026/q4/1211>
  - 2026-12-15 Plone Security Hotfix 20261215: anonymous delete and rename, sandbox escape and more <https://seclists.org/oss-sec/2026/q4/1210>
  - 2026-12-15 Cookie versions before 0.5.0 for Perl (15 CVEs) <https://seclists.org/oss-sec/2026/q4/1209>
  - 2026-12-15 Re: Multiple vulnerabilities in Suricata before 8.0.9 <https://seclists.org/oss-sec/2026/q4/1208>
  - 2026-12-15 Apache Wicket: 10 CVEs fixed in 10.13.0 and 11.1.0 <https://seclists.org/oss-sec/2026/q4/1207>
  - 2026-12-15 Re: Multiple vulnerabilities in Suricata before 8.0.9 <https://seclists.org/oss-sec/2026/q4/1206>
  - 2026-12-15 Xen Security Advisory 552 v1 (CVE-2026-142569) - x86: race between update and replacement of a vCPU's time area <https://seclists.org/oss-sec/2026/q4/1205>
  - 2026-12-15 CVE-2026-140028: Apache Tomcat: TLS-mode cluster accepts unauthenticated channel messages over UDP <https://seclists.org/oss-sec/2026/q4/1204>
  - 2026-12-15 CVE-2026-138046: Apache Tomcat: Trailing slash on WebDAV PUT/DELETE/PROPPATCH bypasses exact-path and extension constraints <https://seclists.org/oss-sec/2026/q4/1203>
  - 2026-12-15 CVE-2026-137918: Apache Tomcat: HTTP/2 streams reset while queued for execution are never dequeued <https://seclists.org/oss-sec/2026/q4/1202>
  - 2026-12-15 CVE-2026-137115: Apache Tomcat: AsyncContext.dispatch() connection leak <https://seclists.org/oss-sec/2026/q4/1201>
  - 2026-12-15 CVE-2026-137599: Apache Tomcat: Context path normalization cubic CPU consumption <https://seclists.org/oss-sec/2026/q4/1200>
  - … 3 more: `python3 tools/plan_sweep.py <run-id> --items oss-security`
notes …s about a day or less, so the probe marks it partial when it falls short: read the openwall day index for the rest. Cite the openwall or seclists message URL. | 2026-12-03 (platform review): the month index https://www.openwall.com/lists/oss-security/<YYYY>/<MM>/ reads cleanly with extract and lists every post of the month (from the demoted duplicate openwall-oss-security, 2026-12-02T2049Z-intel).

## picus-security-blog — Picus Security Blog [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.picussecurity.com/resource/blog · recipe `sitemap https://www.picussecurity.com/sitemap.xml --prefix https://www.picussecurity.com/resource/blog/`
probe: new, 2 unseen in-window item(s), 2 triaged and dropped by an earlier fire (`--items picus-security-blog` lists them) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-15 automated ai red teaming how to test llm apps and agents continuously <https://www.picussecurity.com/resource/blog/automated-ai-red-teaming-how-to-test-llm-apps-and-agents-continuously>
  - 2026-12-15 ctem vs vulnerability management vs rbvm what actually changes <https://www.picussecurity.com/resource/blog/ctem-vs-vulnerability-management-vs-rbvm-what-actually-changes>
notes …urce` lists the posts. | 2026-12-02 (platform review, v4.40): health_cmd is a sitemap scoped to the publication path, so plan_sweep probes this feedless source and source_health reads the same listing

## censys-advisories — Censys (rapid-response advisories) [standard/active, new, lookback 26 h, bridge, rel B]
url https://censys.com/advisory/n-able-n-central/ · recipe `sitemap https://censys.com/advisory-sitemap.xml --prefix https://censys.com/advisory/`
probe: new, 1 unseen in-window item(s) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-15 cve 2026 142383 <https://censys.com/advisory/cve-2026-142383/> [covered? CVE-2026-142383 → 2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path (publisher not cited, dated after its last update)]
notes …itemap. | 2026-12-06 health_cmd: the advisory sitemap (184 pages, dated by lastmod) makes the record probeable; the record URL stays one advisory page. Prompted by the 2026-12-06T0355Z-intel retro R5.

## vates-security-advisories — Vates VMS Documentation (security advisories) [standard/active, new, lookback 26 h, rss, rel A]
url https://docs.vates.tech/security-advisories/advisories/2026/vates-sa-2026-062/ · feed https://docs.vates.tech/vsa/rss.xml
probe: new, 12 unseen in-window item(s)
  - 2026-12-15 VSA-2026-087: x86: Compat XENMEM_increase_reservation can hit BUG() (CVE-2026-142567 / XSA-550) (Important) <https://docs.vates.tech/security-advisories/advisories/2026/vates-sa-2026-087>
  - 2026-12-15 VSA-2026-086: x86: HVM guest emulated MMIO access may crash Xen (CVE-2026-142566 / XSA-549) (Important) <https://docs.vates.tech/security-advisories/advisories/2026/vates-sa-2026-086>
  - 2026-12-15 VSA-2026-085: Log injection in the sdncontroller.py XAPI plugin (Low) <https://docs.vates.tech/security-advisories/advisories/2026/vates-sa-2026-085>
  - 2026-12-15 VSA-2026-084: tcp: do not coalesce segments after FIN (CVE-2026-143152) (Moderate) <https://docs.vates.tech/security-advisories/advisories/2026/vates-sa-2026-084>
  - 2026-12-15 VSA-2026-083: x86: shared info page reference underflow on soft reset (CVE-2026-142565 / XSA-548) (Moderate) <https://docs.vates.tech/security-advisories/advisories/2026/vates-sa-2026-083>
  - 2026-12-15 VSA-2026-082: x86: VCVTPS2PH used by a guest to crash Xen (CVE-2026-142563 / XSA-542) (Moderate) <https://docs.vates.tech/security-advisories/advisories/2026/vates-sa-2026-082>
  - 2026-12-15 VSA-2026-081: libxl: OoB write in libxl__ms_vm_genid_set() (CVE-2026-119788 / XSA-539) (Moderate) <https://docs.vates.tech/security-advisories/advisories/2026/vates-sa-2026-081>
  - 2026-12-15 VSA-2026-080: x86/NPT: use-after-free due to GFN truncation (CVE-2026-119787 / XSA-538) (Critical) <https://docs.vates.tech/security-advisories/advisories/2026/vates-sa-2026-080>
  - 2026-12-15 VSA-2026-079: x86: incorrect IOMMU flushing in XENMEM_add_to_physmap and XEN_DMOP_relocate_memory (CVE-2026-119786 / XSA-537) (Moderate) <https://docs.vates.tech/security-advisories/advisories/2026/vates-sa-2026-079>
  - 2026-12-15 VSA-2026-078: Xen hypervisor grant table vulnerabilities (CVE-2026-142560 / XSA-540, CVE-2026-142564 / XSA-543) (Important) <https://docs.vates.tech/security-advisories/advisories/2026/vates-sa-2026-078>
  - 2026-12-15 VSA-2026-077: Linux kernel Xen driver vulnerabilities (CVE-2026-145923 / CVE-2026-145927 / XSA-544, CVE-2026-145924 / XSA-545, CVE-2026-145925 / XSA-546, CVE-2026-145926 / XSA-547) (Important) <https://docs.vates.tech/security-advisories/advisories/2026/vates-sa-2026-077>
  - 2026-12-15 VSA-2026-076: Xen hypervisor and tooling vulnerabilities (CVE-2026-119785 / XSA-533, CVE-2026-142561 / XSA-534, CVE-2026-119784 / XSA-536, CVE-2026-142562 / XSA-541, CVE-2026-142568 / XSA-551) (N/A) <https://docs.vates.tech/security-advisories/advisories/2026/vates-sa-2026-076>
notes …/xen-orchestra-appliance-unauthenticated-api-updater. | 2026-12-02 2026-12-02 run 2026-12-02T1611Z-intel: promoted candidate to active (promotion_due: cited by published entries from 3 distinct runs).

## redhat-product-security-cve — Red Hat Product Security (CVE pages and RHSA errata) [standard/active, new, lookback 26 h, bridge, rel A]
url https://access.redhat.com/security/cve/cve-2026-123710 · recipe `redhat-cve --days 14 --feed`, probed as `redhat-cve --days 14 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 3 unseen in-window item(s)
  - 2026-12-15 keycloak: Account takeover via reusable post-broker login completion state in identity brokering (CVE-2026-127227, Red Hat critical, CVSS 9.6) <https://access.redhat.com/security/cve/cve-2026-127227>
  - 2026-12-15 httpd: Linksys E2500: Linksys E2500 httpd: Authentication bypass via http_passwd parameter manipulation (CVE-2026-151623, Red Hat critical, CVSS 9.8) <https://access.redhat.com/security/cve/cve-2026-151623>
  - 2026-12-15 httpd: httpd: Unauthorized administrative access via authentication bypass (CVE-2026-151622, Red Hat critical, CVSS 9.8) <https://access.redhat.com/security/cve/cve-2026-151622>
notes …quiet days (the recipe lists Red Hat critical and important CVEs only) and the health check read the empty list as a shell; a 14-day window returns the current items (newest 2026-12-09 on 2026-12-13).

## github-blog-git — GitHub Blog (Git security announcements) [standard/active, new, lookback 26 h, bridge, rel A]
url https://github.blog/open-source/git/ · recipe `feed https://github.blog/open-source/git/feed/`
probe: new, 1 unseen in-window item(s)
  - 2026-12-15 How GitHub Copilot Fusion can save energy on coding agent tasks <https://blog.github.com/ai-and-ml/github-copilot/how-github-copilot-fusion-can-save-energy-on-coding-agent-tasks/>
notes … distinct runs (state digest promotion_due). | 2026-12-06 health_cmd: the category's WordPress feed reads cleanly and is dated. Prompted by the platform review of 2026-12-06 (unprobed active records).

## cis-msisac-advisories — Center for Internet Security (MS-ISAC) Cybersecurity Advisories [standard/candidate, new, lookback 26 h, rss, rel B]
url https://www.cisecurity.org/advisory · feed https://www.cisecurity.org/feed/advisories
probe: new, 1 unseen in-window item(s)
  - 2026-12-15 Multiple Vulnerabilities in Apple Products Could Allow for Arbitrary Code Execution <https://www.cisecurity.org/advisory/multiple-vulnerabilities-in-apple-products-could-allow-for-arbitrary-code-execution_2026-157>
notes …l) and gives a dated cross-vendor release calendar that doubles as a scheduled-release check for S1. An aggregator of vendor advisories, so reliability B and each item traces to the vendor's own page.

## typo3-security-advisories — TYPO3 Security Team (news.typo3.com/security) [standard/candidate, new, lookback 26 h, rss, rel A]
url https://news.typo3.com/security · feed https://typo3.org/rss-security · recipe `feed https://typo3.org/rss-security 20`
probe: new, 24 unseen in-window item(s)
  - 2026-12-15 TYPO3-EXT-SA-2026-062: Multiple vulnerabilities in "xima-typo3-recordlist" (xima_typo3_recordlist) <https://news.typo3.com/security/advisory/typo3-ext-sa-2026-062>
  - 2026-12-15 TYPO3-EXT-SA-2026-061: Multiple vulnerabilities in "The Semantilizer" (z7_semantilizer) <https://news.typo3.com/security/advisory/typo3-ext-sa-2026-061>
  - 2026-12-15 TYPO3-EXT-SA-2026-060: Multiple vulnerabilities in "Apache Solr for TYPO3" (solr) <https://news.typo3.com/security/advisory/typo3-ext-sa-2026-060>
  - 2026-12-15 TYPO3-EXT-SA-2026-059: Multiple vulnerabilities in "Import & Export" (t3import_export) <https://news.typo3.com/security/advisory/typo3-ext-sa-2026-059>
  - 2026-12-15 TYPO3-EXT-SA-2026-058: Multiple vulnerabilities in "TYPO3 Shop by coding.ms" (shop) <https://news.typo3.com/security/advisory/typo3-ext-sa-2026-058>
  - 2026-12-15 TYPO3-EXT-SA-2026-057: Multiple vulnerabilities in "Aimeos shop and e-commerce framework" (aimeos) <https://news.typo3.com/security/advisory/typo3-ext-sa-2026-057>
  - 2026-12-15 TYPO3-EXT-SA-2026-056: Multiple vulnerabilities in "Events" (t3events) <https://news.typo3.com/security/advisory/typo3-ext-sa-2026-056>
  - 2026-12-15 TYPO3-EXT-SA-2026-055: Cross-Site Request Forgery in "Shibboleth Authentication" (shibboleth_auth) <https://news.typo3.com/security/advisory/typo3-ext-sa-2026-055> [covered? shibboleth → 2026-12-02/shibboleth-sp-opensaml-c-critical-forged-session-flaw-in-the (publisher not cited, dated after its last update)]
  - 2026-12-15 TYPO3-EXT-SA-2026-054: Remote Code Execution in "StaticFileCache" (staticfilecache) <https://news.typo3.com/security/advisory/typo3-ext-sa-2026-054>
  - 2026-12-15 TYPO3-EXT-SA-2026-053: Business Logic Flaw in "Event management and registration" (sf_event_mgt) <https://news.typo3.com/security/advisory/typo3-ext-sa-2026-053>
  - 2026-12-15 TYPO3-EXT-SA-2026-052: Multiple vulnerabilities in "TYPO3 Content Blocks GUI" (content_blocks_gui) <https://news.typo3.com/security/advisory/typo3-ext-sa-2026-052>
  - 2026-12-15 TYPO3-EXT-SA-2026-051: Multiple vulnerabilities in "femanager" <https://news.typo3.com/security/advisory/typo3-ext-sa-2026-051>
  - … 12 more: `python3 tools/plan_sweep.py <run-id> --items typo3-security-advisories`
notes …untriaged until the audit re-sweep; when the feed fails, `extract https://typo3.org/help/security-advisories` lists core and extension advisories with dates, and each advisory page reads with extract.

## broadcom-vmware-security-advisories — Broadcom security advisories (VMware VMSA, Tanzu, Symantec, CA enterprise software) [standard/active, new, lookback 26 h, api, rel A]
url https://support.broadcom.com/web/ecx/security-advisory?segment=VC · recipe `broadcom 20 --feed`, probed as `broadcom 20 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 1 unseen in-window item(s), 2 whose every CVE an entry covers, 1 triaged and dropped by an earlier fire (`--items broadcom-vmware-security-advisories` lists them)
  - 2026-12-15 Tanzu Advisory for CVE-2026-115560 and 17 related CVEs (PHP security release) (Critical, 0 CVEs, revised 2026-12-15, first published 2026-11-24) <https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39824> [covered? CVE-2026-115560 → 2026-11-20/php-8-5-13-release-fpm-request-smuggling-session-flaws (publisher not cited, dated after its last update)]
notes … `extract`. Symantec's and some IMS ones redirect to a Broadcom sign-in (2026-12-03: 39897, 39845, 39632): the listing line is the lead, the CVE's EUVD record or the product's KB article the citation.

## ubuntu-usn — Ubuntu Security Notices (Canonical) [standard/active, new, lookback 26 h, rss, rel A]
url https://ubuntu.com/security/notices · feed https://ubuntu.com/security/notices/rss.xml
probe: new, 7 unseen in-window item(s)
  - 2026-12-16 USN-9811-1: Wget vulnerabilities <https://ubuntu.com/security/notices/USN-9811-1>
  - 2026-12-15 USN-8685-2: bzip2 vulnerability <https://ubuntu.com/security/notices/USN-8685-2>
  - 2026-12-15 USN-9810-1: GNU patch vulnerability <https://ubuntu.com/security/notices/USN-9810-1>
  - 2026-12-15 USN-9709-2: Varnish regression <https://ubuntu.com/security/notices/USN-9709-2>
  - 2026-12-15 USN-9809-1: Certbot update <https://ubuntu.com/security/notices/USN-9809-1>
  - 2026-12-15 USN-9808-1: LibBPF vulnerability <https://ubuntu.com/security/notices/USN-9808-1>
  - 2026-12-15 USN-9807-1: xdg-dbus-proxy vulnerabilities <https://ubuntu.com/security/notices/USN-9807-1>
notes …y/CVE-<id> lists fixed builds per release and reads with `extract`. | 2026-11-24 intel fire (v4.25): promoted candidate to active: cited by 3 or more distinct runs (state digest sources.promotion_due)

## watchtowr-intelligence — watchTowr Intel (Rapid Reaction bulletins and Vulnerability FAQ pages) [standard/active, new, lookback 26 h, bridge, rel B]
url https://watchtowr.com/intelligence/ · feed https://watchtowr.com/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-15 Frequently Asked Questions About the Vite Improper Encoding or Escaping of Output (CVE-2026-140097) <https://watchtowr.com/intelligence/vite-cve-2026-140097-faq/> [covered? CVE-2026-140097 → 2026-12-12/cve-2026-140097-vite-dev-server-request-injection-reads (publisher not cited, older than its last update)]
notes … record every fire instead of waiting for rotation (9 dated items, newest 2026-11-26). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## debian-security-tracker — Debian Security Tracker [standard/active, new, lookback 26 h, bridge, rel A]
url https://security-tracker.debian.org/tracker/ · feed https://www.debian.org/security/dsa · recipe `extract https://security-tracker.debian.org/tracker/CVE-2026-99362`
probe: new, 2 unseen in-window item(s)
  - 2026-12-15 DSA-6715-1 wpa - security update <https://lists.debian.org/debian-security-announce/2026/msg00638.html>
  - 2026-12-15 DSA-6714-1 shadow - security update <https://lists.debian.org/debian-security-announce/2026/msg00637.html>
notes …6-12-14 (S1): lists.debian.org and www.debian.org DSA pages answer extract with a proof-of-work challenge; extract security-tracker.debian.org/tracker/DSA-<n>-1 lists the DSA's CVEs and fixed version.

## anthropic-research — Anthropic (anthropic.com/research), security research and disclosure writeups [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.anthropic.com/research · recipe `sitemap https://www.anthropic.com/sitemap.xml --prefix https://www.anthropic.com/research/`
probe: new, 2 unseen in-window item(s) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-15 economic index data release december 2026 <https://www.anthropic.com/research/economic-index-data-release-december-2026>
  - 2026-12-15 economic index december 2026 report <https://www.anthropic.com/research/economic-index-december-2026-report>
notes …ns) | 2026-12-03 (platform review): the probe reads the site's sitemap under the blog path, slug titles and lastmod dates, so a re-saved old post can show as new (take each post's date from its page).

## euvd-exploited-vendor-watch — ENISA EUVD vendor watch (exploited edge, file-transfer, remote-access, webmail, print, identity, collaboration and AI-serving products without a feed) [standard/active, new, lookback 26 h, api, rel A]
url https://euvd.enisa.europa.eu/search · recipe `enisa-euvd vendor Progress Software SolarWinds Roundcube Fortra Juniper Networks Barracuda Networks BeyondTrust Commvault Cleo CrushFTP Gladinet SimpleHelp RARLAB CyberArk Nextcloud Moodle Jenkins PaperCut Ubiquiti SmarterTools geoserver Ping Identity Omnissa ownCloud ONLYOFFICE TrueConf Sangoma FreePBX Hikvision Ahsay Kentico BerriAI langflow --days 7 --feed`, probed as `enisa-euvd vendor Progress Software SolarWinds Roundcube Fortra Juniper Networks Barracuda Networks BeyondTrust Commvault Cleo CrushFTP Gladinet SimpleHelp RARLAB CyberArk Nextcloud Moodle Jenkins PaperCut Ubiquiti SmarterTools geoserver Ping Identity Omnissa ownCloud ONLYOFFICE TrueConf Sangoma FreePBX Hikvision Ahsay Kentico BerriAI langflow --days 7 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 3 unseen in-window item(s)
  - 2026-12-15 ownCloud: ownCloud ocis · 1 CVE(s) CVE-2026-152884 · max 5.3 <https://github.com/owncloud/ocis/blob/v8.2.4/services/proxy/pkg/middleware/policies.go#L67-L76>
  - 2026-12-15 SolarWinds : SolarWinds Application Performance Monitor · 1 CVE(s) CVE-2026-127240 · max 7.3 <https://www.solarwinds.com/trust-center/security-advisories/CVE-2026-127240>
  - 2026-12-15 SolarWinds : SolarWinds Observability · 2 CVE(s) CVE-2026-127239, CVE-2026-127241 · max 7.7 <https://www.solarwinds.com/trust-center/security-advisories/CVE-2026-127241>
notes …ne-security-advisories), so the earlier remark that Zoho is covered through manageengine-metal no longer holds. Thirty-three vendors read in 14 s and listed 15 advisories for the 7 days to 2026-12-07.

## acronis-advisory-db — Acronis Security Advisory Database (security-advisory.acronis.com) [standard/candidate, new, lookback 26 h, rss, rel A]
url https://security-advisory.acronis.com/ · feed https://security-advisory.acronis.com/feed
probe: new, 1 unseen in-window item(s)
  - 2026-12-15 Acronis Backup plugin for cPanel & WHM version 1.9.3 HF5 <https://security-advisory.acronis.com/updates/UPD-2612-a721-d5bc> [covered? acronis → 2026-12-04/acronis-backup-plugin-for-cpanel-whm-and-plesk-extension-cve (publisher cited, dated after its last update)]
notes …shell; only the jina reader renders the text), but the atom feed lists every advisory and update with title, CVE id and date, enough to triage; read the advisory text through jina when a CVE needs it.

## teamviewer-security-bulletins — TeamViewer Security Bulletins (teamviewer.com) [standard/candidate, new, lookback 26 h, bridge, rel A]
url https://www.teamviewer.com/en/resources/trust-center/security-bulletins/ · recipe `sitemap https://www.teamviewer.com/en/resources/trust-center/security-bulletins/ 20 --prefix https://www.teamviewer.com/en/resources/trust-center/security-bulletins/tv-`
probe: new, 1 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  TV-2026-1019 — Security Update for Vulnerabilities in TeamViewer Clients <https://www.teamviewer.com/en/resources/trust-center/security-bulletins/tv-2026-1019/> [covered? teamviewer → 2026-12-10/cve-2026-125690-teamviewer-clients-network-code-execution (publisher cited)]
notes … since the last fire's read. `extract <bulletin URL>` reads each bulletin, and the listing's table prints each bulletin's date, CVEs, CVSS and affected products. Promote after three contributing runs.

## ccb-belgium — Centre for Cybersecurity Belgium (CCB) [standard/active, rotation, lookback 26 h, bridge, rel A]
url https://ccb.belgium.be/advisories
notes …ct. | 2026-10-25 (S1): `extract https://ccb.belgium.be/advisories` returns only date lines without titles or hrefs; the raw `url` fetch exposes /advisories/<slug> hrefs and each warning page then reads with `extract`. | 2026-12-06 extract and url --direct 403 (Akamai), WebFetch 403; `fetch_source.py url <advisories URL>` without --direct (reader fallback) lists /advisories/<slug> hrefs with dates.

## danfoss-security-advisories — Danfoss security advisories (vendor PSIRT, coordinated vulnerability disclosure) [standard/candidate, rotation, lookback 26 h, bridge, rel A]
url https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/ · recipe `sitemap https://www.danfoss.com/sitemap.xml/en/ --prefix https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/`
probe: failed — upstream HTTP 403
  the host refuses or stalls this container: read the listing with `fetch_source.py extract <url>` once, and where that fails too, with `WebFetch` (the reader outside the container, outbound-links template)
notes …6-11-20) carried CVE ids and no-fix statements for the AK-SM 8xxA and legacy controllers. Reads cleanly with `extract` per advisory. | 2026-12-03 (platform review): the probe reads the English sitemap under the advisories path (one page per DSA, lastmod dated). | 2026-12-06 slice probe says 403 but `extract` of the advisories page reads the whole 2026 table (id, CVE, title, products, last update).

## horizon3-ai — Horizon3.ai (Attack Research / NodeZero) [standard/active, rotation, lookback 26 h, webfetch, rel B]
url https://horizon3.ai/attack-research/ · feed https://horizon3.ai/feed/
probe: failed — feed unreadable: direct=(upstream HTTP 403), the reader was not tried (--no-jina)
  the host refuses or stalls this container: read the listing with `WebFetch` (the record's fetch method, outbound-links template), and each post with `extract` first
notes … WebFetch read the attack-research listing: posts of 2026-12-09 and 2026-12-11 (NemesIIS, Cacti H3-2026-0093, Jira CVE-2026-21606, vCenter, Oracle EBS, Drupal), current and on topic; every CVE among them is covered. | 2026-12-14 2026-12-14 (S1): feed still 403; WebFetch of the attack-research listing returns each post's date and href with a truncated excerpt, enough to date posts and spot CVE ids.

## lupovis-blog — Lupovis (blog) [standard/candidate, rotation, lookback 29 h, bridge, rel B]
url https://www.lupovis.io/blog
notes …Added 2026-12-15T0355Z-intel: sensor-based vendor whose post of 2026-12-13 gave the first observed second-implant detail on the Vite dev-server flaw (CVE-2026-140097) ahead of the trade press. No feed found (rss.xml, feed, feed.xml all 404); read the blog index and posts with `fetch_source.py extract <URL>`.

## msrc-blog — Microsoft Security Response Center (MSRC) [standard/active, rotation, lookback 26 h, bridge, rel A]
url https://www.microsoft.com/en-us/msrc/blog
notes …d 0 bytes in a probe when the jina key pool answered HTTP 402; retry after the pool is refilled or read posts with `extract`. | 2026-12-03 (platform review, v4.64): fetch_method webfetch -> bridge: the health check reads it inside the container (extract+direct), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## enisa-euvd window (read by the planner: do not fetch the listings again)
Triage these lines like probe items: drill a record only when its product and mechanics can clear PD-11(b) (exploited, or pre-auth RCE on an exposed edge class with a public PoC and verified scanning, or mechanics that force the timeline, on a product the constituency runs), through the vendor advisory its record references. A CVE already in cves_seen is covered ground: `coverage_lookup.py check` before treating it as new.
critical (9.0+) published 2026-12-15T00:55 to 2026-12-16T03:55 UTC: 78 record(s), 78 with no CVE in cves_seen
  - Oracle Corporation: 17 records, max 9.9, Oracle Corporation Oracle Autonomous Database Serverless; Oracle Corporation Oracle Business Intelligence Enterprise Edition; Oracle Corporation Oracle Business Process Management Suite; Oracle Corporation Oracle Database Server · CVE-2026-127430, CVE-2026-127434, CVE-2026-127436, CVE-2026-127438, CVE-2026-127448, CVE-2026-127451, CVE-2026-127454, CVE-2026-127457, CVE-2026-127463, CVE-2026-127468, CVE-2026-127470, CVE-2026-127505 … 5 more · ref https://www.oracle.com/security-alerts/cspudec2026.html (a vendor batch: read the vendor's own bulletin, not each record)
  - D-Link: 8 records, max 10.0, D-Link AQUILA PRO AI M32; D-Link AQUILA PRO AI M60; D-Link DIR-505L; D-Link DIR-629 · CVE-2026-151568, CVE-2026-151571, CVE-2026-151616, CVE-2026-151619, CVE-2026-151994, CVE-2026-152163, CVE-2026-152164, CVE-2026-152603 · ref https://vuldb.com/vuln/458287 (a vendor batch: read the vendor's own bulletin, not each record)
  - Google: 5 records, max 9.6, Google Chrome · CVE-2026-147916, CVE-2026-147941, CVE-2026-147945, CVE-2026-148031, CVE-2026-148058 · ref https://chromereleases.googleblog.com/2026/12/stable-channel-update-for-desktop_01009249016.html (a vendor batch: read the vendor's own bulletin, not each record)
  - Netis: 4 records, max 10.0, Netis Systems NC63 · CVE-2026-152158, CVE-2026-152159, CVE-2026-152160, CVE-2026-152161 · ref https://vuldb.com/vuln/458162 (a vendor batch: read the vendor's own bulletin, not each record)
  - Pandora FMS: 4 records, max 9.3, Pandora FMS Pandora ITSM · CVE-2026-107109, CVE-2026-107111, CVE-2026-75788, CVE-2026-75789 · ref https://pandorafms.com/en/security/common-vulnerabilities-and-exposures/ (a vendor batch: read the vendor's own bulletin, not each record)
  - EUVD-2026-156925 CVE-2026-152697 9.9 · ? · published 2026-12-15T18:57 · ref https://access.redhat.com/security/cve/CVE-2026-152697 · A privilege escalation flaw was found in the Compliance Operator. A user with permission to create or modify certain Com
  - EUVD-2026-156394 CVE-2026-119789 9.1 · ? · published 2026-12-15T09:45 · ref https://access.redhat.com/security/cve/CVE-2026-119789 · A flaw was found in kubev2v/forklift, the upstream of Red Hat Migration Toolkit for Virtualization (MTV). A Provider's s
  - EUVD-2026-156776 CVE-2026-152749 9.6 · ? · published 2026-12-15T16:05 · ref https://access.redhat.com/security/cve/CVE-2026-133354 · Source review identified potential cross-tenant security-policy manipulation in Security Profiles Operator. Tenant-autho
  - EUVD-2026-156802 CVE-2026-152762 9.3 · xwiki-platform 17.3.0 <17.10.9; xwiki-platform 18.0.0-rc-1 <18.4.1; xwiki-platform 16.10.6 <17.0.0 · published 2026-12-15T16:27 · ref https://github.com/xwiki/xwiki-platform/security/advisories/GHSA-69vh-f8qx-74fg · XWiki Platform is a generic wiki platform. A vulnerability present in the root parameter of the Children macro allows a 
  - EUVD-2026-156609 CVE-2026-152679 9.3 · xwiki-platform 5.3-milestone-2 <16.10.18; xwiki-platform 17.0.0-rc-1 <17.10.9; xwiki-platform 18.0.0-rc-1 <18.4.0 · published 2026-12-15T14:09 · ref https://github.com/xwiki/xwiki-platform/security/advisories/GHSA-p7gw-pf6q-2q8x · XWiki Platform is a generic wiki platform. Three pages of WikiManager (JoinWiki, LeaveWiki and WikiActivityServiceCode) 
  - EUVD-2026-156261 CVE-2026-151668 9.3 · XWiki Pro Macros 1.31.0 <1.31.3 · published 2026-12-15T05:46 · ref https://github.com/xwikisas/xwiki-pro-macros/security/advisories/GHSA-7cx2-h582-jmh3 · XWiki Pro Macros is a set of macros for XWiki. Pro Macros is not bundled with XWiki Standard by default and must be inst
  - EUVD-2026-156445 CVE-2026-151623 10.0 · Linksys E2500 2.0.00.001 · published 2026-12-15T10:30 · ref https://vuldb.com/vuln/457486 · A vulnerability was detected in Linksys E2500 2.0.00.001. The affected element is an unknown function of the component h
  - EUVD-2026-156475 CVE-2026-151622 10.0 · Linksys WRT54GL 4.30.18 · published 2026-12-15T10:15 · ref https://vuldb.com/vuln/457485 · A security vulnerability has been detected in Linksys WRT54GL 4.30.18. Impacted is an unknown function of the component 
  - EUVD-2025-211422 CVE-2025-33021 10.0 · Nokia ZTS 25.3 and earlier releases · published 2026-12-15T14:03 · ref https://www.nokia.com/we-are-nokia/security/product-security-advisory/cve-2025-33021/ · An input validation vulnerability was discovered in ZTS' CLI and SFTP Log Services. The vulnerability could potentially 
  - EUVD-2026-156618 CVE-2026-5421 9.6 · Nokia Policy Controller NPC VNF 23.8 (inclusive) · published 2026-12-15T14:06 · ref https://www.nokia.com/we-are-nokia/security/product-security-advisory/cve-2026-5421/ · A SSRF vulnerability was identified in Nokia NPC SBI Service. The exploitation of the vulnerability could lead to remote
  - EUVD-2026-156480 CVE-2026-149917 9.2 · TYPO3 Extension "StaticFileCache" 13.0.0 <15.2.4; TYPO3 Extension "StaticFileCache" 16.0.0 <16.3.2 · published 2026-12-15T10:02 · ref https://news.typo3.com/security/advisory/typo3-ext-sa-2026-054 · The PHP file generator of the extension writes the request URI, response header values and the page content into the gen
  - EUVD-2026-156339 CVE-2026-138254 9.2 · TYPO3 CMS 12.0.0 <12.4.53; TYPO3 CMS 11.0.0 <11.5.58; TYPO3 CMS 14.0.0 <14.3.14 · published 2026-12-15T08:46 · ref https://news.typo3.com/security/advisory/typo3-core-sa-2026-035 · Finisher options in the form framework resolve placeholders a second time, after the submitted form values have already 
  - EUVD-2026-156552 CVE-2026-138658 9.3 · Zenitel VSFT <9.6.3.2 · published 2026-12-15T12:06 · ref https://www.zenitel.com/sites/default/files/2026-12/A100K12418-Zenitel-Security-Advisory_0.pdf · The access-limit lookup in the web interface (ipstweb) in Zenitel VSFT before 9.6.3.2 removes the trailing delimiter and
  - EUVD-2026-156553 CVE-2026-138659 9.3 · Zenitel VSFT <9.6.3.2 · published 2026-12-15T12:07 · ref https://www.zenitel.com/sites/default/files/2026-12/A100K12418-Zenitel-Security-Advisory_0.pdf · The web interface (ipstweb) in Zenitel VSFT before 9.6.3.2 does not require authentication for the user-management forms
  - EUVD-2026-157568 CVE-2026-152981 9.1 · n/a libetpan ≤2.0.1 · published 2026-12-16T00:07 · ref https://github.com/dinhvh/libetpan/pull/474 · libEtPan through 2.0.1 contains an improper certificate validation vulnerability in mailstream_openssl.c that fails to v
  - EUVD-2026-157569 CVE-2026-152982 9.1 · n/a libetpan ≤2.0.1 · published 2026-12-16T00:07 · ref https://github.com/dinhvh/libetpan/pull/474 · libEtPan through 2.0.1 contains an improper certificate validation vulnerability in the GnuTLS backend that accepts any 
  - EUVD-2026-156392 CVE-2026-149352 9.9 · secunet Security Networks AG secunet konnektor PTV6 <6.1.4 · published 2026-12-15T09:44 · ref https://turingpoint.de/advisories/tp-2026-178/ · An enrolled client system passes an XPath filter that the connector evaluates with document access enabled. Through it t
  - EUVD-2026-156398 CVE-2026-149353 10.0 · secunet Security Networks AG secunet konnektor PTV6 <6.1.4 · published 2026-12-15T09:49 · ref https://turingpoint.de/en/advisories/tp-2026-179/ · The alternative login for the factory reset accepts a fixed response outside the reset window. An unauthenticated attack
  - EUVD-2026-157226 CVE-2026-152952 9.3 · sooperset mcp-atlassian <0.24.1 · published 2026-12-15T21:44 · ref https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-cf68-pxw7-c8fr · mcp-atlassian before 0.24.1 contains a path injection and SSRF vulnerability that allows tool callers to make authentica
  - EUVD-2026-157211 CVE-2026-152979 10.0 · sooperset mcp-atlassian 0.22.0 <0.23.1 · published 2026-12-15T21:44 · ref https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-5j8j-256g-vvp5 · mcp-atlassian from 0.22.0 before 0.23.1 contains an authentication bypass vulnerability that allows unauthenticated atta
  - EUVD-2026-156510 CVE-2026-129701 9.8 · Apache Software Foundation Apache Grails Spring Security REST 8.0.0-M1 <8.0.1; Apache Software Foundation Apache Grails Spring Security REST 7.1.0 <7.1.8; Apache Software Foundation Grails Spring Security REST Plugin 1.5.0.M3 ≤7.0.0-M3 · published 2026-12-15T11:11 · ref https://lists.apache.org/thread.html/zp06lyrqodptzl94x7gpo95x13yhhv40 · Improper Verification of Cryptographic Signature vulnerability in the encrypted JWT support of Apache Grails Spring Secu
  - EUVD-2026-156483 CVE-2026-151621 10.0 · Belkin F7D4301 1.00.30 · published 2026-12-15T10:00 · ref https://vuldb.com/vuln/457484 · A weakness has been identified in Belkin F7D4301 1.00.30. This issue affects some unknown processing of the component HT
  - EUVD-2026-156383 CVE-2026-102440 9.9 · Bosch Smart Home SHC2 (BSHC2) 10.21 ≤10.37.6259-6144 · published 2026-12-15T09:25 · ref https://psirt.bosch.com/security-advisories/BOSCH-SA-829312.html · An out-of-bounds write vulnerability (CWE-787) in the Matter bridge service of the Bosch Smart Home Controller II (BSHC2
  - EUVD-2026-157187 CVE-2026-140311 9.2 · cisagov Malcolm ≤26.09.0 · published 2026-12-15T20:18 · ref https://www.cisa.gov/news-events/ics-advisories/icsa-26-349-01 · An authenticated user with upload access submits an HTML file containing an inline script through FilePond’s process ste
  - EUVD-2026-156981 CVE-2026-143980 9.3 · DDVTECH mistserver <3.13.1 · published 2026-12-15T19:50 · ref https://mistserver.org/download · MistServer before 3.13.1 contains a server-side request forgery vulnerability in the RTMP output handler that allows una
  - EUVD-2026-156454 CVE-2026-151937 10.0 · DrayTek Corporation Vigor3912 4.4.6.2; DrayTek Vigor3912S 4.4.6.2; DrayTek Corporation Vigor2962 4.4.6.3 · published 2026-12-15T10:45 · ref https://vuldb.com/vuln/457645 · A security flaw has been discovered in DrayTek Vigor2962, Vigor2962P, Vigor3910, Vigor3912 and Vigor3912S up to 4.4.6.3.
  - EUVD-2026-156805 CVE-2026-112349 9.3 · Imperial College London WACC Reference Compiler <2026-12-02 · published 2026-12-15T16:30 · ref https://teaching.doc.ic.ac.uk/wacc_compiler/ · Imperial College London WACC Reference Compiler, as deployed prior to the December 2026 sandboxing of emulated programs,
  - EUVD-2026-156299 CVE-2026-128787 9.3 · Mitsubishi Electric GX Works3 All versions · published 2026-12-15T06:14 · ref https://www.mitsubishielectric.com/psirt/vulnerability/pdf/2026-008_en.pdf · Authentication Bypass Using an Alternate Path or Channel vulnerability in Mitsubishi Electric GX Works3 allows a local a
  - EUVD-2026-156579 CVE-2026-133315 9.8 · NVIDIA Cosmos Framework All versions that do not include commit 418 · published 2026-12-15T13:46 · ref https://github.com/NVIDIA/product-security/tree/main/2026/5949 · NVIDIA Cosmos for Linux contains a vulnerability where an attacker could cause a deserialization of untrusted data. A su
  - EUVD-2026-156785 CVE-2026-77126 10.0 · RTI Connext Professional 6.1.2.16 <6.1.*; RTI Connext Professional 7.3.0 <7.3.1.8; RTI Connext Professional 7.4.0 <7.7.0.2 · published 2026-12-15T16:11 · ref https://www.rti.com/vulnerabilities/#cve-2026-77126 · Use of Externally-Controlled Format String vulnerability in RTI Connext Professional (Web Integration Service) allows Fo
  - EUVD-2026-156769 CVE-2026-127227 9.6 · Red Hat Single Sign-On 7.6 for RHEL 9 patch: 0:18.0.22-1.redhat_00002.1.el9sso; Red Hat build of Keycloak 26.4 patch: 26.4.19-2; Red Hat Single Sign-On 7.6 for RHEL 7 patch: 0:18.0.22-1.redhat_00002.1.el7sso · published 2026-12-15T16:01 · ref https://access.redhat.com/errata/RHSA-2026:115616 · A flaw was found in Keycloak. When completing an identity provider broker login flow, Keycloak records that the flow was
  - EUVD-2026-156954 CVE-2026-152871 9.1 · SAML-Toolkits python3-saml ≤1.16.0 · published 2026-12-15T19:37 · ref https://github.com/SAML-Toolkits/python3-saml/blob/v1.16.0/src/onelogin/saml2/utils.py#L889-L906 · python3-saml through 1.16.0 contains a metadata signature wrapping vulnerability in OneLogin_Saml2_Utils.validate_metada
  - EUVD-2026-156635 CVE-2026-152162 9.4 · TRENDnet TEW-635BRM 1.00.1C · published 2026-12-15T15:15 · ref https://vuldb.com/vuln/458165 · A vulnerability was determined in Trendnet TEW-635BRM 1.00.1C. This vulnerability affects the function Edit of the file 
  - EUVD-2026-156932 CVE-2026-152803 9.3 · aws media-resource-manager <1.0.4 · published 2026-12-15T19:13 · ref https://github.com/awslabs/media-resource-manager/releases/tag/v1.0.4 · Improper verification of cryptographic signature in the API authorizer in Media Resource Manager before 1.0.4 might allo
  - EUVD-2026-156640 CVE-2026-133468 9.2 · glpi-project glpi = 12.0.0; glpi-project glpi 0.71, < 11.0.12 · published 2026-12-15T15:25 · ref https://github.com/glpi-project/glpi/security/advisories/GHSA-x3fr-83qm-c3w5 · GLPI is a free asset and IT management software package. From 0.71 until 11.0.12 and 12.0.1, when GLPI is configured to 
  - EUVD-2026-156280 CVE-2026-120523 9.8 · n/a UserPro - Community and User Profile WordPress Plugin ≤5.1.17 · published 2026-12-15T06:44 · ref https://www.wordfence.com/threat-intel/vulnerabilities/id/5be96c08-7fbe-41a6-bb4d-83e0a60912db?source=cve · The UserPro - Community and User Profile WordPress Plugin plugin for WordPress is vulnerable to Privilege Escalation in 
  - EUVD-2026-156255 CVE-2026-83529 9.8 · rustaurius Front End Users ≤3.2.35 · published 2026-12-15T05:33 · ref https://www.wordfence.com/threat-intel/vulnerabilities/id/69d2f69d-945b-4ae5-afd7-7e0ea9098ba7?source=cve · The Front End Users plugin for WordPress is vulnerable to privilege escalation via account takeover in all versions up t
  - EUVD-2026-156666 CVE-2026-152634 9.3 · schmitech orbit <2.23.1 · published 2026-12-15T15:47 · ref https://github.com/schmitech/orbit/security/advisories/GHSA-4jqg-h6hg-7wgv · Schmitech ORBIT before 2.23.1 contains an authentication bypass vulnerability that allows remote unauthenticated attacke
  - EUVD-2023-60740 CVE-2023-54427 9.3 · songquanpeng one-api ≤0.6.11-preview.7 · published 2026-12-15T20:25 · ref https://github.com/songquanpeng/one-api/issues/516 · One-api through 0.6.11-preview.7 contains a use of default credentials vulnerability that allows unauthenticated remote 
  - EUVD-2026-156247 CVE-2026-135702 9.1 · ueberauth_apple ea05722f48cb755bd1103aaf980169ed81b4f399 <d228fae317d4fb433ff7185c3d284cdcbae55207; ueberauth_apple 0.4.0 <0.6.0; ueberauth_apple 0.6.1 <0.8.0 · published 2026-12-15T05:19 · ref https://cna.erlef.org/cves/CVE-2026-135702.html · Use of Less Trusted Source vulnerability in Ueberauth.Strategy.Apple in ueberauth ueberauth_apple allows an attacker wit
exploited listing, updated in the window: 5 record(s)
  - EUVD-2026-146593 CVE-2026-142119 9.8 · ONLYOFFICE · published 2026-12-07T08:32 · exploited since 2026-12-15 · ref https://www.onlyoffice.com/blog/2026/11/onlyoffice-workspace-12-9 · ONLYOFFICE Workspace versions 12.8 and earlier running on Mono do not validate the integrity of ViewState data on the af
  - EUVD-2026-136166 CVE-2026-123903 9.8 · VMware · published 2026-11-26T10:08 · exploited since 2026-12-15 · ref https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39626 · VMware vCenter contains an authentication bypass vulnerability in the VMware Directory Service. Broadcom has evaluated t · in cves_seen since 2026-11-25
  - EUVD-2026-153848 CVE-2026-141170 9.8 · Magnolia International Ltd. · published 2026-12-11T10:28 · exploited since 2026-12-11 · ref https://docs.magnolia-cms.com/product-docs/releases/release-notes-for-magnolia-dx-core-6.4.11/ · Server-side template injection in the FreeMarker-based e-mail rendering of Magnolia DX Core and Magnolia CMS Community E · in cves_seen since 2026-12-12
  - EUVD-2026-153468 CVE-2026-105519 8.1 · Microsoft · published 2026-12-10T19:17 · exploited since 2026-12-10 · ref https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-105519 · Improper resolution of path equivalence in Microsoft Internet Information Services allows an unauthorized attacker to ex · in cves_seen since 2026-12-11
  - EUVD-2026-152089 CVE-2026-147577 9.6 · Fortinet · published 2026-12-09T21:57 · exploited since 2026-12-09 · ref https://fortiguard.fortinet.com/psirt/#9222 · An improper authentication vulnerability in Fortinet FortiAnalyzer 8.0.1 through 8.0.2, FortiAnalyzer 7.6.8, FortiAnalyz · in cves_seen since 2026-12-10

# Revised advisories behind covered entries — 15 changed of 263 watched (0 seeded, 2 unreadable, 1 gone, 241 unchanged)

Each page below is cited by the named entry and changed since the fire named read it. The fresh read is in this run's cache: `fetch_source.py --run <run-id> --grep '<term>' cached <URL>` prints its matching passages without a download (for a page shown `read as` a twin, pass the twin URL). Triage each on its added lines first: return an `update-of:<entry-id>` item only when the change moves what a defender does (exploitation status or attribution, a fixed version or its date added or replaced, a product or version moved into or out of the affected list, severity, a workaround withdrawn), after checking the entry does not already carry it, and name the revision as the page prints it. A line marked `!` is the publisher's own revision note, a dated note saying what the revision added or a row moving products or fixes: a clause resting on what it added names that revision and its date, and it is never churn until you have checked every product and version it names against the entry's wording. Navigation, styling and re-dated boilerplate are dropped. Removed lines are counted, never stored (a snapshot keeps line hashes only, so no file holds the old text): compare the added lines with the entry's own wording, and `--grep` the cached page for the rest (`fetch_source.py --run <run-id> --grep '<regex>' cached <URL>`). Record the outcome in one source_ledger row `{ id: revision-watch, attempted: true, in_horizon_items: <changed>, returned: <items>, note: "<host>: <one-word reason>; …" }`.

## https://csaf.arubanetworking.hpe.com/2026/hpe_networking_-_hpesbnw05193.txt
entries 2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce, 2026-12-02/hpe-central-on-premises-21-cves-hard-coded-ssh-credentials · +30/−31 lines since 2026-12-02T1611Z-intel (2026-12-02)
  + Last Updated: 2026-Dec-15
  + Revision: 2
  + your instance is not vulnerable to this CVE
  + - ClearPass 6.14.1 Hotfix Patch to address vulnerability to
  + Revision 2 / 2026-Dec-15 / Updated Resolution section as software releases
  + cpuid -1 -l 7 -s 0 | grep -i vbmi # alternative command
  + If the first command returns no output, or the second command reports False,
  + Resolution sections further down in this document.
  + … 22 more added lines (read the cached page)

## https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-151540
entries 2026-12-10/cve-2026-145717-f5-big-ip-apm-unauthenticated-code-execution · +2/−2 lines since 2026-12-13T1406Z-audit (2026-12-13)
  + Assigner: f5. Published Dec 9, 2026, 3:39:21 PM, updated Dec 16, 2026, 1:11:55 AM.
  + When BIG-IP APM is provisioned and a Virtual Desktop Infrastructure (VDI) profile is configured on a virtual server, undisclosed requests may lead to remote code execution (RCE). Impact: An unauthenticated remote attacke

## https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-152089
entries 2026-12-10/cve-2026-147577-fortinet-fortimanager-and-fortianalyzer · +1/−1 lines since 2026-12-13T1406Z-audit (2026-12-13)
  + Assigner: fortinet. Published Dec 9, 2026, 9:57:49 PM, updated Dec 15, 2026, 10:51:50 AM.

## https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-153848
entries 2026-12-12/cve-2026-141170-magnolia-cms-unauthenticated-template · +1/−1 lines since 2026-12-13T1406Z-audit (2026-12-13)
  + Assigner: ENISA. Published Dec 11, 2026, 10:28:41 AM, updated Dec 15, 2026, 3:49:01 PM.

## https://hol.org/blog/cve-2026-126124-ivanti-itsm-rce
entries 2026-12-13/cve-2026-126124-ivanti-it-service-management-unauthenticated · +1/−1 lines since 2026-12-15T0355Z-intel (2026-12-15)
  + date_modified: "2026-12-16" # JSON-LD dateModified

## https://previdian.com/CVE-2026-145705
entries 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · +6/−5 lines since 2026-12-15T0355Z-intel (2026-12-15)
  + Updated 16 Dec 2026
  + date_modified: "2026-12-15" # JSON-LD dateModified
  + CVE-2026-145705 exploitation attempts over the last 8 days
  + 16 Dec
  + 72.9%
  + "epss_score": 0.72903,

## https://security-tracker.debian.org/tracker/CVE-2026-99362
entries 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root · +1/−1 lines since 2026-12-15T0355Z-intel (2026-12-15)
  + | [linux-6.12](https://security-tracker.debian.org/tracker/source-package/linux-6.12) ([PTS](https://tracker.debian.org/pkg/linux-6.12)) | bookworm (security) | 6.12.121-1\~deb12u1 | fixed |

## https://security.paloaltonetworks.com/CVE-2026-123633
entries 2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws · +2/−1 lines since 2026-12-13T1406Z-audit (2026-12-13)
  + - CVSS-BT: 9.2 /CVSS-B: 9.2 ([CVSS:4.0/AV:N/AC:H/AT:N/PR:N/UI:N/VC:H/VI:H/VA:H/SC:N/SI:N/SA:N/AU:Y/R:U/V:C/RE:M/U:Amber](https://www.first.org/cvss/calculator/4.0#CVSS:4.0/AV:N/AC:H/AT:N/PR:N/UI:N/VC:H/VI:H/VA:H/SC:N/SI:
  + CRITICAL

## https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39639
entries 2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce · +8/−5 lines since 2026-12-10T0355Z-intel (2026-12-10)
  + | **Updated on:** | 2026-12-15 |
  ! **This advisory will be updated as additional fixed versions are released.**
  + 2026-12-15: Fixed versions released for VMware Tanzu Greenplum Operator for VMware Tanzu Platform (11.0.2) and VMware Tanzu Greenplum Ingestion Operator for VMware Tanzu Platform (11.0.2).
  + 15 December 2026
  + | VMware Tanzu Greenplum Operator for VMware Tanzu Platform | Before 11.0.2 (OpenJDK 17.0.21.0.2 and 21.0.13.0.3 in 11.0.1) | 11.0.2 | OpenJDK 17.0.21.1+5 and 21.0.13.1+5 |
  + | VMware Tanzu Greenplum Ingestion Operator for VMware Tanzu Platform | Before 11.0.2 (OpenJDK 21.0.13.0.3 in 11.0.1) | 11.0.2 | OpenJDK 21.0.13.1 |
  + - VMware Tanzu Greenplum Operator for VMware Tanzu Platform 11.0.2
  + - VMware Tanzu Greenplum Ingestion Operator for VMware Tanzu Platform 11.0.2

## https://ubuntu.com/security/CVE-2026-99362
entries 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root · +3/−1 lines since 2026-12-15T0355Z-intel (2026-12-15)
  + Last updated 15 December 2026
  + | | 24.04 LTS noble | Vulnerable work in progress in 6.8.0-1054.59 |
  + | | 24.04 LTS noble | Vulnerable work in progress in 6.8.0-1043.44 |

## https://watchtowr.com/intelligence/active-exploitation-insights-from-nemesiis-cve-2026-142748/
entries 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · +3/−3 lines since 2026-12-13T1406Z-audit (2026-12-13)
  + date_modified: "2026-12-15" # JSON-LD dateModified
  + NemesIIS (CVE-2026-142748) is a Remote Code Execution via improper-code-generation vulnerability in the .NET Framework, reached through IIS and classic ASP.NET. It was originally discovered by Adam Kues of Searchlight Cy
  + The vulnerability is a combination of three logic errors, chained together:

## https://www.teamviewer.com/en/resources/trust-center/security-bulletins/tv-2026-1017/
entries 2026-12-10/cve-2026-125690-teamviewer-clients-network-code-execution · +22/−14 lines since 2026-12-10T0355Z-intel (2026-12-10)
  + A critical chain of vulnerabilities in TeamViewer clients could allow an unauthenticated remote attacker to execute arbitrary code on affected devices without requiring user interaction.
  + On affected systems, successful exploitation could result in code execution with SYSTEM/root privileges.
  + Security updates addressing the vulnerabilities have been released. We strongly urge all users to update to the latest available version immediately.
  + At the time of publication, TeamViewer has no indication that the vulnerabilities have been exploited in the wild. Additional technical information has been included in this bulletin as part of our coordinated vulnerabil
  + | **Description** | A critical vulnerability chain affecting TeamViewer clients has been identified and addressed. The vulnerability involves multiple security weaknesses in authentication handling and memory management 
  + | **Technical background** | The vulnerability chain involves weaknesses in the TeamViewer client's authentication and memory management mechanisms. Insufficient authentication validation could allow an attacker to bypas
  + | **Attack requirements and impact** | Successful exploitation requires an attacker to know the target device's TeamViewer ID and be able to initiate a connection to the affected client. Neither prior authentication nor 
  + | **Additional temporary server-side protective measures** | As an additional precaution, TeamViewer has implemented temporary server-side protective measures to reduce the exposure of devices running vulnerable client v
  + … 14 more added lines (read the cached page)

## https://www.upwind.io/blog/java4shell-what-we-know-now-and-what-comes-next/
entries 2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce · +1/−1 lines since 2026-12-15T0355Z-intel (2026-12-15)
  + date_modified: "2026-11-17" # meta article:modified_time

## https://access.redhat.com/hydra/rest/securitydata/cve/CVE-2026-99362.json
entries 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root · +21/−1 lines since 2026-12-15T0355Z-intel (2026-12-15) · no signal words
  + "advisory": "RHSA-2026:115172",
  + "release_date": "2026-12-15T00:00:00Z"
  + "advisory": "RHSA-2026:115082",
  + "advisory": "RHSA-2026:115026",
  + "advisory": "RHSA-2026:114424",
  + "advisory": "RHSA-2026:115062",
  + "cpe": "cpe:/o:redhat:rhel_e4s:9.2",
  + "advisory": "RHSA-2026:112665",
  + … 13 more added lines (read the cached page)

## https://fortiguard.fortinet.com/psirt/FG-IR-26-290
entries 2026-12-10/cve-2026-147577-fortinet-fortimanager-and-fortianalyzer · +2/−0 lines since 2026-12-12T0356Z-intel (2026-12-12) · no signal words
  + "a" at the beginning of this IoC is related to a malicious admin account with name "a"
  + If customer has a legitimate admin XXX on the device then the following file can be present on the device /tmp/XXX\_auth\_keys.bak

Gone (HTTP 404 or 410: the publisher removed or moved the page, a dead citation the quality audit repoints, so open one only when its entry's fix or exploitation status rests on it alone): https://watchtowr.com/intelligence/php-cve-2026-115560-faq/ (2026-11-20/php-8-5-13-release-fpm-request-smuggling-session-flaws)

Unreadable this fire (the snapshot keeps the last good read; open one by hand only when its entry's exploitation or fix status rests on it): https://horizon3.ai/attack-research/disclosures/cve-2026-102489-zammad-session-leak-rce/ (fetch_source: all transports failed for https://horizon3.ai/attack-research/disclosures/cve-2026-102489-zammad-session-leak-rce/: direct=(direct HTTP 403, 1645 ); https://security-advisory.acronis.com/advisories/SEC-12645 (script shell)

Re-rendered (almost no line matches the last read: a new layout or reader, re-seeded, not compared; open one by hand only when its entry's fix or exploitation status rests on it): https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/ (2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack); https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/dsa-2023-08-01/ (2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack); https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/dsa-2026-12-01/ (2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack); https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/dsa-2026-12-02/ (2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack)

# Your mission (S1)

Which vulnerabilities entered *confirmed* in-the-wild exploitation in-window? Which new flaws carry the imminent-exploitation profile (pre-auth RCE on an exposed edge class plus a public PoC plus verified scanning, or mechanics that force the timeline)? A flaw the regular patch cycle handles is a one-line drop, except one that gives an unauthenticated network attacker control of an edge, mail, identity or management product, which your definition returns as an item. For every scheduled multi-product release in the window (Patch Tuesday, Oracle, SAP, Adobe, Fortinet, Ivanti, Cisco bundles, a CERT's multi-product bundle), which CVEs are exploited, publicly disclosed, or pre-auth network-reachable at CVSS ≥ 9.0? Each returns as an item or with a one-line drop reason, read from the vendor's own structured table (risk matrix, CSAF, update guide: for Microsoft one `msrc triage <YYYY-Mon>` prints every row at this bar, and for Oracle one `oracle triage <YYYY-Mon>`). Did a vendor or CERT revise an advisory a recent entry cites, or one behind an entry that still marks a CVE no-patch (replaced hotfix, new exploitation status, incomplete fix)? The revision watch at the end of your slice, when it ran, answers it mechanically: every cited advisory that changed since an earlier fire read it, with the lines the publisher added. Each one that moves what a defender does is an `update-of` item. Products of the attack surface (the definition's § Attack surface duties). When `work/<run-id>/slice.S8.md` exists, a CVE in it is S8's: name it only when your source says more than its row. EUVD and the GitHub Advisory Database are read by the vulnerability stream and stand in no slice. Shape: exploitation ground truth first (KEV, the vendor's own word), then advisories and exploit research. Every candidate CVE pivots to the vendor advisory for component, prerequisites, affected and fixed versions, exploitation status with the named cluster, and passages.

# Slice S1 — 47 records (window 50 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row). An item marked `[covered? <term> → <entry>]` names a story that in-window entry carries (its parenthesis: whether the entry cites this publisher, and whether the item is dated after the entry's last update): open it only when its title promises a development the entry lacks, which an uncited publisher or a later date makes likely (`coverage_lookup.py check` prints the entry), and when the term is a false match, triage it as new. A mark reading `<CVE> (older entry)` names an entry outside the coverage window that carries the CVE: news on it is most likely a development, an update record on that entry when it clears PD-11.

## advisories-ncsc-nl — NCSC-NL — Security Advisories [essential/active, essential, lookback 50 h, rss, rel A]
url https://advisories.ncsc.nl/rss/advisories
probe: new, 3 unseen in-window item(s)
  - 2026-12-30 NCSC-2026-0603 [1.00] [M/H] Kwetsbaarheden verholpen in UniFi OS van Ubiquiti <https://advisories.ncsc.nl/advisory?id=NCSC-2026-0603>
  - 2026-12-29 NCSC-2026-0602 [1.00] [H/H] kwetsbaarheden verholpen in HaloPSA <https://advisories.ncsc.nl/advisory?id=NCSC-2026-0602> [covered? halopsa → 2026-12-28/halopsa-halo2shell-public-exploit-chain-for-unauthenticated (publisher not cited, dated after its last update)]
  - 2026-12-29 NCSC-2026-0601 [1.00] [M/H] Kwetsbaarheden verholpen in PaperCut MF/NG door PaperCut <https://advisories.ncsc.nl/advisory?id=NCSC-2026-0601> [covered? papercut → 2026-12-27/cve-2026-94182-papercut-ng-mf-weak-authentication (publisher not cited, dated after its last update); papercut → 2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing (publisher not cited, dated after its last update)]
notes …orking read. | 2026-12-05 v4.67: `extract https://advisories.ncsc.nl/advisory?id=<id>` reads the advisory through its CSAF and caches it under that URL; `ncsc-nl csaf <id>` caches the same text there.

## anssi-fr — ANSSI / CERT-FR [essential/active, essential, lookback 50 h, api, rel A]
url https://www.cert.ssi.gouv.fr/ · feed https://www.cert.ssi.gouv.fr/feed/
probe: new, 3 unseen in-window item(s)
  - 2026-12-30 Multiples vulnérabilités dans les produits Systancia (30 décembre 2026) <https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1757/> [covered? systancia → 2026-12-29/cve-2026-145722-and-cve-2026-145723-systancia-cyberelements (publisher not cited, dated after its last update)]
  - 2026-12-30 Multiples vulnérabilités dans Meteor (30 décembre 2026) <https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1758/>
  - 2026-12-30 Vulnérabilité dans Apache Perl (30 décembre 2026) <https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1759/>
notes …record every fire instead of waiting for rotation (40 dated items, newest 2026-12-01). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## bsi-de — BSI Germany — CERT-Bund WID [essential/active, essential, lookback 50 h, rss, rel A]
url https://wid.cert-bund.de/content/public/securityAdvisory/rss · recipe `bsi-rss --hours 48 --feed`, probed as `bsi-rss --hours 51 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 42 unseen in-window item(s)
  - 2026-12-30 [NEU] [mittel] GNOME Evolution: Mehrere Schwachstellen (WID-SEC-2026-5608) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5608>
  - 2026-12-30 [NEU] [hoch] OpenBSD: Mehrere Schwachstellen (WID-SEC-2026-5607) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5607>
  - 2026-12-30 [NEU] [mittel] Foxit PDF Editor: Mehrere Schwachstellen (WID-SEC-2026-5606) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5606>
  - 2026-12-30 [NEU] [mittel] ffmpeg: Mehrere Schwachstellen (WID-SEC-2026-5605) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5605>
  - 2026-12-30 [NEU] [mittel] OpenCTI: Schwachstelle ermöglicht Privilegieneskalation (WID-SEC-2026-5604) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5604>
  - 2026-12-30 [NEU] [hoch] xwiki: Mehrere Schwachstellen (WID-SEC-2026-5603) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5603> [covered? xwiki → 2026-12-29/cve-2026-160819-and-cve-2026-160938-xwiki-guest-code (publisher not cited, dated after its last update)]
  - 2026-12-30 [NEU] [mittel] rsyslog: Mehrere Schwachstellen ermöglichen Denial of Service (WID-SEC-2026-5602) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5602>
  - 2026-12-30 [NEU] [hoch] Apache ActiveMQ / Artemis: Mehrere Schwachstellen (WID-SEC-2026-5601) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5601> [covered? apache activemq → 2026-12-29/cve-2026-149118-apache-activemq-classic-websocket (publisher not cited, dated after its last update)]
  - 2026-12-30 [NEU] [hoch] Linux Kernel: Mehrere Schwachstellen (WID-SEC-2026-5600) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5600>
  - 2026-12-30 [NEU] [UNGEPATCHT] [mittel] Zabbix: Schwachstelle ermöglicht Umgehen von Sicherheitsvorkehrungen und Offenlegung von Informationen (WID-SEC-2026-5599) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5599>
  - 2026-12-30 [NEU] [hoch] Ubiquiti UniFi OS: Mehrere Schwachstellen (WID-SEC-2026-5598) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5598>
  - 2026-12-30 [NEU] [hoch] PJSIP: Mehrere Schwachstellen (WID-SEC-2026-5597) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5597>
  - … 30 more: `python3 tools/plan_sweep.py <run-id> --items bsi-de`
notes …ortal URL>` reads a WID-SEC advisory through its CSAF (notes, products, CVEs, references, revision history) and caches it under the portal URL entries cite; `bsi-csaf <id>` caches the same text there.

## cert-eu — CERT-EU [essential/active, essential, lookback 50 h, api, rel A]
url https://cert.europa.eu/publications/security-advisories · feed https://cert.europa.eu/publications/security-advisories-rss
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-21

## cisa-advisories — CISA Cybersecurity Advisories [essential/active, essential, lookback 50 h, bridge, rel A]
url https://www.cisa.gov/news-events/cybersecurity-advisories · feed https://www.cisa.gov/cybersecurity-advisories/all.xml · recipe `cisa csaf-recent 10`
probe: new, 2 unseen in-window item(s)
  - 2026-12-30 CISA Adds Eight Known Exploited Vulnerabilities to Catalog <https://www.cisa.gov/news-events/alerts/2026/12/30/cisa-adds-eight-known-exploited-vulnerabilities-catalog>
  - 2026-12-29 CISA Adds Four Known Exploited Vulnerabilities to Catalog <https://www.cisa.gov/news-events/alerts/2026/12/29/cisa-adds-four-known-exploited-vulnerabilities-catalog>
notes …02 it carries the 2026-11-30 agentic-framework alert and the KEV-addition alerts, so no separate alerts feed is needed. The direct read works again, and the probe swept it as quiet in the 13:25Z fire.

## cisa-kev — CISA Known Exploited Vulnerabilities Catalog [essential/active, essential, lookback 50 h, api, rel A]
url https://www.cisa.gov/known-exploited-vulnerabilities-catalog
notes ….08.18 and the four 2026-08-18 additions; the feed path works when every cisa.gov HTML path 403s. | 2026-09-30 (v4.18): KEV stays on `cisa-kev`, which reads in-container with no reader. CLAUDE.md now allows WebFetch on cisa.gov pages that have no structured recipe (news, alerts, directives), so the older 'Do NOT call WebFetch on cisa.gov' line applies to the KEV feed only. (2026-09-30T0634Z-audit)

## ncsc-ch-security-hub — NCSC Switzerland — Cyber Security Hub (CSH) / GovCERT.ch [essential/active, essential, lookback 50 h, api, rel A]
url https://security-hub.ncsc.admin.ch/#/dashboard · recipe `ncsc-csh recent 1 --json`, probed as `ncsc-csh recent 60 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 4 unseen in-window item(s), 1 already cited
  - 2026-12-30 [Advisory] HaloPSA: Unauthenticated Remote Code Execution (CVE-2026-160777) <https://security-hub.ncsc.admin.ch/#/posts/13435> [covered? CVE-2026-160777 → 2026-12-28/halopsa-halo2shell-public-exploit-chain-for-unauthenticated (publisher not cited, dated after its last update)]
  - 2026-12-29 [Advisory] Linux Kernel: IPv6 Firewall Rule Bypass (CVE-2026-157642) <https://security-hub.ncsc.admin.ch/#/posts/13434>
  - 2026-12-29 [Advisory] Citrix Endpoint Management: Cloud Breach via Axis Deserialization (CVE-2026-90436) <https://security-hub.ncsc.admin.ch/#/posts/13427> [covered? CVE-2026-90436 → 2026-12-29/citrix-endpoint-management-cloud-breached-through-apache (publisher not cited, dated after its last update); CVE-2026-90436 → 2026-12-26/cve-2026-103052-rsa-authentication-manager-ct-kip (publisher not cited, dated after its last update)]
  - 2026-12-29 [Advisory] Systancia CyberElements: Unauthenticated RCE Actively Exploited <https://security-hub.ncsc.admin.ch/#/posts/13426> [covered? cyberelements → 2026-12-29/cve-2026-145722-and-cve-2026-145723-systancia-cyberelements (publisher not cited, dated after its last update)]
notes …nd `--feed` the dashboard listing in feed shape, which the planner probes (a revised post counts from its revision). Cited posts are living pages: the revision watch reads each through its API record.

## ncsc-uk — NCSC UK [essential/active, essential, lookback 50 h, bridge, rel A]
url https://www.ncsc.gov.uk/section/keep-up-to-date/reports-advisories · feed https://www.ncsc.gov.uk/api/1/services/v1/all-rss-feed.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-30 NCSC statement on algorithms requiring post-quantum cryptography migration <https://www.ncsc.gov.uk/news/statement-on-algorithms-requiring-post-quantum-cryptography-migration> [covered? quantum → 2026-12-21/quantum-catdv-server-cve-2026-156441-zero-day-exploited (publisher not cited, dated after its last update)]
notes …log, none incident- or advisory-shaped. | 2026-10-09 (2026-10-09T0255Z-intel): `extract` returns the raw HTML page for news items; the article text is in the body markup and reads after tag stripping.

## fortinet-psirt — Fortinet FortiGuard PSIRT advisories [essential/active, essential, lookback 50 h, rss, rel A]
url https://fortiguard.fortinet.com/psirt · feed https://filestore.fortinet.com/fortiguard/rss/ir.xml
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-14

## msrc-update-guide — Microsoft Security Response Center, Security Update Guide [essential/active, essential, lookback 50 h, api, rel A]
url https://msrc.microsoft.com/update-guide · recipe `msrc recent 10`, probed as `msrc recent 60 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 5 unseen in-window item(s)
  - 2026-12-30 CVE-2026-145337 Remote Desktop Client Spoofing Vulnerability (CVSS 6.8) (revised: Information published.) <https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-145337>
  - 2026-12-29 CVE-2026-122560 Windows Host Guardian Service Elevation of Privilege Vulnerability (CVSS 7.8) (revised: Information published.) <https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-122560>
  - 2026-12-29 CVE-2026-122505 Windows EAP-TTLS Remote Code Execution Vulnerability (CVSS 8.8) (revised: Information published.) <https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-122505>
  - 2026-12-29 CVE-2026-119856 Win32k Information Disclosure Vulnerability (CVSS 5.5) (revised: Information published.) <https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-119856>
  - 2026-12-29 CVE-2026-119872 Windows USB Driver Elevation of Privilege Vulnerability (CVSS 6.4) (revised: Information published.) <https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-119872>
notes … every row of its seven-day window and ranks those rows first, so the twelve the slice shows on a Patch Tuesday (about 1,100 rows) lead with the zero-day. Never `msrc cvrf` for a triage (about 40 MB).

## paloalto-psirt — Palo Alto Networks Security Advisories [essential/active, essential, lookback 50 h, rss, rel A]
url https://security.paloaltonetworks.com/ · feed https://security.paloaltonetworks.com/rss.xml
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-24

## watchtowr-intelligence — watchTowr Intel (Rapid Reaction bulletins and Vulnerability FAQ pages) [essential/active, essential, lookback 50 h, bridge, rel B]
url https://watchtowr.com/intelligence/ · feed https://watchtowr.com/feed/
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-17

## aikido-security — Aikido Security (aikido.dev) [standard/active, new, lookback 50 h, rss, rel B]
url https://www.aikido.dev/blog · feed https://www.aikido.dev/blog/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-30 CISOs need to be technical and business-savvy. So why does this debate keep coming back? <https://www.aikido.dev/blog/technical-ciso-debate>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## cert-pl — CERT Polska / NASK [standard/active, new, lookback 50 h, rss, rel A]
url https://cert.pl/en/news/ · feed https://cert.pl/en/rss.xml
probe: new, 4 unseen in-window item(s)
  - 2026-12-30 Vulnerability in ZKTeco DL-852Q28B-LP camera <https://cert.pl/en/posts/2026/12/CVE-2026-156502/>
  - 2026-12-29 Vulnerabilities in Windu CMS software <https://cert.pl/en/posts/2026/12/CVE-2026-133670/>
  - 2026-12-29 Vulnerabilities in REDCap software <https://cert.pl/en/posts/2026/12/CVE-2026-113586/>
  - 2026-12-29 Vulnerability in Public Knowledge Project products <https://cert.pl/en/posts/2026/12/CVE-2026-139821/>
notes … its window items were CVE disclosures in niche products. | 2026-12-25 2026-12-25 platform review: feed reads, but carries mostly CVE notices for Polish products. No entry since October 2026 cites it.

## chrome-releases — Chrome Releases (Security Updates) [standard/active, new, lookback 50 h, rss, rel A]
url https://chromereleases.googleblog.com/ · feed https://feeds.feedburner.com/GoogleChromeReleases · recipe `extract https://chromereleases.googleblog.com/search/label/Stable%20updates`
probe: new, 2 unseen in-window item(s)
  - 2026-12-30 Dev Channel Update for ChromeOS / ChromeOS Flex <https://chromereleases.googleblog.com/2026/12/dev-channel-update-for-chromeos_01049179323.html>
  - 2026-12-29 Beta Channel Update for ChromeOS / ChromeOS Flex <https://chromereleases.googleblog.com/2026/12/beta-channel-update-for-chromeos_01972317161.html>
notes …m/2026/11/stable-channel-update-for-desktop.html) reads the full release notes. | 2026-11-23 run (2026-11-23T0355Z-intel): the post feed 302s: use the feedburner feed plus a raw url fetch on the post.

## esentire — eSentire (Threat Response Unit / TRU) [standard/active, new, lookback 50 h, rss, rel B]
url https://www.esentire.com/security-advisories · feed https://www.esentire.com/security-advisories/rss
probe: new, 1 unseen in-window item(s)
  - 2026-12-29 Update - PaperCut NG/MF Zero-Day Vulnerabilities Exploited in AI-Assisted Attacks <https://www.esentire.com/security-advisories/update-papercut-ng-mf-zero-day-vulnerabilities-exploited-in-ai-assisted-attacks> [covered? papercut ng → 2026-12-27/cve-2026-94182-papercut-ng-mf-weak-authentication (publisher not cited, older than its last update); papercut ng → 2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing (publisher cited, older than its last update)]
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## hadrian-labs — Hadrian [standard/active, new, lookback 50 h, bridge, rel B]
url https://hadrian.io/blog · recipe `sitemap https://hadrian.io/sitemap.xml --prefix https://hadrian.io/blog/`
probe: new, 3 unseen in-window item(s) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-30 cybersecurity predictions 2027 six from our hackers <https://hadrian.io/blog/cybersecurity-predictions-2027-six-from-our-hackers>
  - 2026-12-30 continuous penetration testing explained <https://hadrian.io/blog/continuous-penetration-testing-explained> [listed before: its lastmod moved, not a new post]
  - 2026-12-30 what is easm <https://hadrian.io/blog/what-is-easm> [listed before: its lastmod moved, not a new post]
notes …nt. | 2026-12-03 (platform review): the probe reads the site's sitemap under the blog path, slug titles and lastmod dates, so a re-saved old post can show as new (take each post's date from its page).

## mysites-guru — mySites.guru (Joomla/WordPress fleet security) [standard/active, new, lookback 50 h, rss, rel B]
url https://mysites.guru/blog/ · feed https://mysites.guru/rss.xml
probe: new, 12 unseen in-window item(s)
  - 2026-12-30 Easy Image Resizer 6.2.1.1 is a security update for Joomla 6 <https://mysites.guru/blog/easy-image-resizer-6-2-1-1-security-release/>
  - 2026-12-30 2026: The Year Everyone Needed mySites.guru <https://mysites.guru/blog/mysites-guru-2026-year-in-review/>
  - 2026-12-30 BwPostman 4.4.1 Stops Visitors Reading Unpublished Newsletters <https://mysites.guru/blog/bwpostman-4-4-1-security-release/>
  - 2026-12-30 JoomVideos 6.2.1 for Joomla: Nine More Security Fixes, a Day After 6.2.0 <https://mysites.guru/blog/joomvideos-6-2-1-security-release/>
  - 2026-12-30 VirtueMart 4.10.0 Fixes Forged Payment Notices: Update Joomla Shops <https://mysites.guru/blog/virtuemart-4-10-0-security-release/>
  - 2026-12-30 Easy Content Restriction needs a second security update on Joomla 5 and 6 <https://mysites.guru/blog/easy-content-restriction-6-1-1-2-5-2-2-3-security-release/>
  - 2026-12-30 Astroid 4.0.3 Fixes Script Flaws in the Map Widget and Widget Links <https://mysites.guru/blog/astroid-framework-4-0-3-security-release/>
  - 2026-12-30 Komento 4.0.9: Update Again, 4.0.8 May Still Have the SQL Injection <https://mysites.guru/blog/komento-4-0-9-one-click-update-security-fix/>
  - 2026-12-29 Fabrik 4.7.11 and 5.6.1 for Joomla Fix 12 Security Flaws <https://mysites.guru/blog/fabrik-4-7-11-5-6-1-security-release/>
  - 2026-12-29 RO Single Sign On 3.0.0 Fixes an Administrator MFA Bypass <https://mysites.guru/blog/ro-single-sign-on-3-0-0-mfa-bypass/>
  - 2026-12-29 Cleaned a Hacked YOOtheme Pro Site? Check /templates/ Again <https://mysites.guru/blog/yootheme-hack-check-templates-folder-again/> [covered? yootheme → 2026-12-24/cve-2026-154967-yootheme-pro-unauthenticated-php-function (publisher cited, dated after its last update)]
  - 2026-12-29 Phoca Gallery 6.1.10, Phoca Cart 6.2.4 and Restaurant Menu 6.1.1 fix security flaws <https://mysites.guru/blog/phoca-gallery-cart-restaurant-menu-security-releases/>
notes …ed 2026-08-24). Do NOT re-pin to jina. | 2026-12-29 2026-12-29T0355Z-intel: the feed reads and is current; flagged irrelevant only because this week's titles carry one security term. No recipe change.

## pwn-ai — PWN.AI (Nigusu Kasahun) [standard/candidate, new, lookback 50 h, bridge, rel B]
url https://pwn.ai/blog/ · recipe `sitemap https://pwn.ai/sitemap.xml --prefix https://pwn.ai/blog/`
probe: new, 3 unseen in-window item(s), 1 already cited, 6 triaged and dropped by an earlier fire (`--items pwn-ai` lists them) — an earlier fire's probe listed every unseen page: each lastmod moved on an old page, a revision or a re-save, so open one only where a revision would matter (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-31 select your own origin spoofing chrome s address bar with native ui <https://pwn.ai/blog/select-your-own-origin-spoofing-chrome-s-address-bar-with-native-ui> [listed before: its lastmod moved, not a new post]
  - 2026-12-30 cve 2025 54322 zeroday unauthenticated root rce affecting 70 000 hosts <https://pwn.ai/blog/cve-2025-54322-zeroday-unauthenticated-root-rce-affecting-70-000-hosts> [listed before: its lastmod moved, not a new post]
  - 2026-12-29 the search for agi through security and novelity <https://pwn.ai/blog/the-search-for-agi-through-security-and-novelity> [listed before: its lastmod moved, not a new post]
notes …e health check reads it inside the container (extract+direct), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## snyk-research — Snyk Security Research [standard/active, new, lookback 50 h, rss, rel B]
url https://snyk.io/blog/ · feed https://snyk.io/blog/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-30 The Proof Is in the Pudding: The Best of Snyk Content in 2026 <https://snyk.io/blog/best-of-snyk-content-2026-proof-is-in-the-pudding/>
notes …2026-09-29: rss_url pinned to https://snyk.io/blog/feed/ (fetch_method is rss but the feed lived only in the notes, so it never reached the research slice). (2026-09-29 operator-directed setup review)

## tp-link-omada-psirt — TP-Link / Omada Networks PSIRT [standard/candidate, new, lookback 50 h, bridge, rel A]
url https://support.omadanetworks.com/en/bulletin/?bulletinsResourceTypeIdList=1111 · recipe `enisa-euvd vendor TP-Link --days 7 --feed`, probed as `enisa-euvd vendor TP-Link --days 7 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 3 unseen in-window item(s)
  - 2026-12-29 TP-Link Systems Inc.: TP-Link Systems Inc. Omada Hardware Controller; TP-Link Systems Inc. Omada Software Controller · 1 CVE(s) CVE-2026-126506 · max 8.3 <https://support.omadanetworks.com/us/download/software/omada-controller>
  - 2026-12-29 TP-Link Systems Inc.: TP-Link Systems Inc. Omada Software Controller; TP-Link Systems Inc. Omada Hardware Controller · 2 CVE(s) CVE-2026-126504, CVE-2026-126505 · max 8.8 <https://support.omadanetworks.com/en/download/software/omada-controller/>
  - 2026-12-29 TP-Link Systems Inc.: TP-Link Systems Inc. Omada Hardware Controller; TP-Link Systems Inc. Omada Software Controller · 3 CVE(s) CVE-2026-126501, CVE-2026-126502, CVE-2026-126503 · max 9.3 <https://support.omadanetworks.com/en/download/software/omada-controller>
notes …days, one item per advisory they cite (health_cmd). EUVD carries a CNA's records within hours of the advisory and at any score, where the S1 EUVD window stops at 9.0. Read the advisory the item links.

## siemens-productcert — Siemens ProductCERT security advisories [standard/active, new, lookback 50 h, rss, rel A]
url https://cert-portal.siemens.com/productcert/ · feed https://cert-portal.siemens.com/productcert/rss/advisories.atom
probe: new, 4 unseen in-window item(s)
  - 2026-12-30 SSA-995096 V1.0: Denial-of-Service Vulnerability in RUGGEDCOM ROS Devices <https://cert-portal.siemens.com/productcert/html/ssa-995096.html>
  - 2026-12-30 SSA-723487 V2.1 (Last Update: 2026-12-30): RADIUS Protocol Susceptible to Forgery Attacks (CVE-2024-3596) - Impact to SCALANCE, RUGGEDCOM and Related Products <https://cert-portal.siemens.com/productcert/html/ssa-723487.html>
  - 2026-12-30 SSA-166980 V1.7 (Last Update: 2026-12-30): PHP2Shell Vulnerabilities in Siemens Products <https://cert-portal.siemens.com/productcert/html/ssa-166980.html> [covered? php2shell → 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november (publisher not cited, dated after its last update)]
  - 2026-12-30 SSA-096728 V1.0: Multiple Vulnerabilities in RUGGEDCOM ROS Devices <https://cert-portal.siemens.com/productcert/html/ssa-096728.html>
notes …26-11-29 intel run (S1): `extract` drops the first (product) column of the affected-products table; read the raw HTML with `url --direct` to get product names, the revision history survives `extract`.

## bishopfox-blog — Bishop Fox [standard/active, new, lookback 50 h, rss, rel B]
url https://bishopfox.com/blog · feed https://bishopfox.com/feeds/blog.rss
probe: new, 1 unseen in-window item(s)
  - 2026-12-29 Why AI Security Testing Needs Both Automation and Human Attackers <https://bishopfox.com/blog/why-ai-security-testing-needs-automation-human-attackers>
notes … `extract <link>`; /feed/rss returns 404. Promote to active after 3 contributing runs. | 2026-10-20 (2026-10-20T0256Z-intel): promoted candidate -> active, sources.promotion_due (3 contributing runs).

## cccs-alerts — Canadian Centre for Cyber Security, alerts and advisories feed [standard/active, new, lookback 50 h, rss, rel A]
url https://www.cyber.gc.ca/en/alerts-advisories · feed https://www.cyber.gc.ca/api/cccs/atom/v1/get?feed=alerts_advisories&lang=en
probe: new, 9 unseen in-window item(s)
  - 2026-12-30 VMware security advisory (AV26-1279) – Update 1 <https://cyber.gc.ca/en/alerts-advisories/vmware-security-advisory-av26-1279>
  - 2026-12-30 Trellix security advisory (AV26-1293) - Update 1 <https://cyber.gc.ca/en/alerts-advisories/trellix-security-advisory-av26-1293> [covered? trellix → 2026-12-16/trellix-hx-console-10-0-5-three-unauthenticated-critical (publisher not cited, dated after its last update)]
  - 2026-12-30 PaperCut security advisory (AV26-1305) - Update 1 <https://cyber.gc.ca/en/alerts-advisories/papercut-security-advisory-av26-1305> [covered? papercut → 2026-12-27/cve-2026-94182-papercut-ng-mf-weak-authentication (publisher not cited, dated after its last update); papercut → 2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing (publisher not cited, dated after its last update)]
  - 2026-12-30 Ubiquiti security advisory (AV26-1309) <https://cyber.gc.ca/en/alerts-advisories/ubiquiti-security-advisory-av26-1309>
  - 2026-12-30 Halo security advisory (AV26-1308) <https://cyber.gc.ca/en/alerts-advisories/halo-security-advisory-av26-1308>
  - 2026-12-29 [Control systems] Hitachi security advisory (AV26-1307) <https://cyber.gc.ca/en/alerts-advisories/control-systems-hitachi-security-advisory-av26-1307> [covered? hitachi → 2026-12-29/cve-2026-160357-hitachi-content-platform (publisher not cited, dated after its last update)]
  - 2026-12-29 Dell security advisory (AV26-1306) <https://cyber.gc.ca/en/alerts-advisories/dell-security-advisory-av26-1306>
  - 2026-12-29 IBM security advisory (AV26-1304) <https://cyber.gc.ca/en/alerts-advisories/ibm-security-advisory-av26-1304>
  - 2026-12-29 SonicWall security advisory (AV26-1289) – Update 1 <https://cyber.gc.ca/en/alerts-advisories/sonicwall-security-advisory-av26-1289>
notes …raw HTML with the text inside. | 2026-10-09 (2026-10-09T0255Z-intel): promoted candidate to active: cited by published entries from the promotion-due count in the state digest (sources.promotion_due).

## arista-security-advisories — Arista Networks Security Advisories (incl. VeloCloud Orchestrator) [standard/active, new, lookback 50 h, bridge, rel A]
url https://www.arista.com/en/support/advisories-notices/security-advisory · feed https://www.arista.com/en/support/advisories-notices/security-advisory-rss
probe: new, 1 unseen in-window item(s)
  - 2026-12-29 Security Advisory 0244 <https://www.arista.com/en/support/advisories-notices/security-advisory/25464-security-advisory-0244>
notes …/data/SecurityAdvisories/CSAF/arista_networks_security_advisory_<n>_CSAF.json. | 2026-12-03 (platform review): the advisories RSS lists every Security Advisory dated, newest first. The probe reads it.

## safedep — SafeDep (open-source supply-chain research) [standard/active, new, lookback 50 h, rss, rel B]
url https://safedep.io/blog · feed https://safedep.io/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-30 A Hijacked Release Account Shipped a Wallet-Token Stealer in IronWallet's MCP Server <https://safedep.io/blog/ironwallet-mcp-server-release-hijack>
notes … `extract` reads each post. Candidate: promote to active after 3 contributing runs. | 2026-10-30 (2026-10-30T0255Z-intel): promoted to active, cited by published entries from at least 3 distinct runs.

## aws-security-bulletins — AWS Security Bulletins [standard/active, new, lookback 50 h, rss, rel A]
url https://aws.amazon.com/security/security-bulletins/ · feed https://aws.amazon.com/security/security-bulletins/feed/
probe: new, 3 unseen in-window item(s)
  - 2026-12-30 CVE-2026-156607 - Document-Level Security bypass via aggregations in the OpenSearch Security Plugin <https://aws.amazon.com/security/security-bulletins/rss/2026-241-aws/>
  - 2026-12-30 CVE-2026-156608 - Improper verification of a communication endpoint in web experience auto-discovery in the Amazon Q Business browser extension <https://aws.amazon.com/security/security-bulletins/rss/2026-240-aws/>
  - 2026-12-30 CVE-2026-151871 - Missing authorization in the kernel-internal supervisor calls in the Arm Cortex-R82 MPU port in FreeRTOS-Kernel <https://aws.amazon.com/security/security-bulletins/rss/2026-239-aws/>
notes …open items. Candidate: promote to active after 3 contributing runs. | 2026-11-24 intel fire (v4.25): promoted candidate to active: cited by 3 or more distinct runs (state digest sources.promotion_due)

## oss-security — oss-security mailing list (openwall.com) [standard/active, new, lookback 50 h, bridge, rel B]
url https://www.openwall.com/lists/oss-security/ · feed https://seclists.org/rss/oss-sec.rss
probe: new, 15 unseen in-window item(s) · the feed reaches back only to 2026-12-30T06:02Z: read the listing for what the source published between the lookback start and then
  - 2026-12-31 Re: The GNU C Library security advisories update for 2026-12-08 <https://seclists.org/oss-sec/2026/q4/1409>
  - 2026-12-30 Re: The GNU C Library security advisories update for 2026-12-08 <https://seclists.org/oss-sec/2026/q4/1408>
  - 2026-12-30 Re: The GNU C Library security advisories update for 2026-12-08 <https://seclists.org/oss-sec/2026/q4/1407>
  - 2026-12-30 CVE-2026-126372: Vvveb <= 1.0.8.6: incomplete CVE-2026-41934 fix (vciy-2026-0009) <https://seclists.org/oss-sec/2026/q4/1406>
  - 2026-12-30 rustypaste <= 0.18.1: incomplete fix for CVE-2026-90774 and sibling path traversal (fixed in v0.18.2, vciy-2026-0001) <https://seclists.org/oss-sec/2026/q4/1405>
  - 2026-12-30 Nightingale <= v9.3.0: unauthenticated OpenSearch proxy routes and dashboard annotations (vciy-2026-0004) <https://seclists.org/oss-sec/2026/q4/1404>
  - 2026-12-30 Modoboa < 2.12.0: incomplete CVE-2026-56780 fix (vciy-2026-0005) <https://seclists.org/oss-sec/2026/q4/1403>
  - 2026-12-30 CVE-2026-141983: CordysCRM <= v1.9.7: incomplete CVE-2026-108692 fix in ModuleFieldController (vciy-2026-0006) <https://seclists.org/oss-sec/2026/q4/1402>
  - 2026-12-30 CVE-2026-160795 SOGo/SOPE web server path traversal allows unauthenticated file read <https://seclists.org/oss-sec/2026/q4/1401>
  - 2026-12-30 Re: The GNU C Library security advisories update for 2026-12-08 <https://seclists.org/oss-sec/2026/q4/1400>
  - 2026-12-30 Re: The GNU C Library security advisories update for 2026-12-08 <https://seclists.org/oss-sec/2026/q4/1399>
  - 2026-12-30 Re: The GNU C Library security advisories update for 2026-12-08 <https://seclists.org/oss-sec/2026/q4/1398>
  - … 3 more: `python3 tools/plan_sweep.py <run-id> --items oss-security`
notes …s about a day or less, so the probe marks it partial when it falls short: read the openwall day index for the rest. Cite the openwall or seclists message URL. | 2026-12-03 (platform review): the month index https://www.openwall.com/lists/oss-security/<YYYY>/<MM>/ reads cleanly with extract and lists every post of the month (from the demoted duplicate openwall-oss-security, 2026-12-02T2049Z-intel).

## picus-security-blog — Picus Security Blog [standard/candidate, new, lookback 50 h, bridge, rel B]
url https://www.picussecurity.com/resource/blog · recipe `sitemap https://www.picussecurity.com/sitemap.xml --prefix https://www.picussecurity.com/resource/blog/`
probe: new, 1 unseen in-window item(s) — 13 pages carry the lastmod 2026-12-29, a site-wide re-save rather than 13 new posts (13 listed by an earlier fire's probe and left out): take each post's date from the listing page before triaging (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-30 a real automated pentesting attack path case study <https://www.picussecurity.com/resource/blog/a-real-automated-pentesting-attack-path-case-study>
notes …urce` lists the posts. | 2026-12-02 (platform review, v4.40): health_cmd is a sitemap scoped to the publication path, so plan_sweep probes this feedless source and source_health reads the same listing

## github-blog-git — GitHub Blog (Git security announcements) [standard/active, new, lookback 50 h, bridge, rel A]
url https://github.blog/open-source/git/ · recipe `feed https://github.blog/open-source/git/feed/`
probe: new, 2 unseen in-window item(s)
  - 2026-12-30 Coding agents, automation, and Git under the hood: Top blog posts of 2026 <https://blog.github.com/ai-and-ml/generative-ai/coding-agents-automation-and-git-under-the-hood-top-blog-posts-of-2026/>
  - 2026-12-29 Niels Provos on bcrypt, honeypots, AI agents, and imagining how things go wrong <https://blog.github.com/security/niels-provos-on-bcrypt-honeypots-ai-agents-and-imagining-how-things-go-wrong/>
notes … distinct runs (state digest promotion_due). | 2026-12-06 health_cmd: the category's WordPress feed reads cleanly and is dated. Prompted by the platform review of 2026-12-06 (unprobed active records).

## cis-msisac-advisories — Center for Internet Security (MS-ISAC) Cybersecurity Advisories [standard/candidate, new, lookback 50 h, rss, rel B]
url https://www.cisecurity.org/advisory · feed https://www.cisecurity.org/feed/advisories
probe: new, 1 unseen in-window item(s)
  - 2026-12-28 Multiple Vulnerabilities in PaperCut NG/MF Could Allow for Remote Code Execution <https://www.cisecurity.org/advisory/multiple-vulnerabilities-in-papercut-ngmf-could-allow-for-remote-code-execution_2026-166> [covered? papercut ng → 2026-12-27/cve-2026-94182-papercut-ng-mf-weak-authentication (publisher not cited, older than its last update); papercut ng → 2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing (publisher not cited, older than its last update)]
notes …l) and gives a dated cross-vendor release calendar that doubles as a scheduled-release check for S1. An aggregator of vendor advisories, so reliability B and each item traces to the vendor's own page.

## broadcom-vmware-security-advisories — Broadcom security advisories (VMware VMSA, Tanzu, Symantec, CA enterprise software) [standard/active, new, lookback 50 h, api, rel A]
url https://support.broadcom.com/web/ecx/security-advisory?segment=VC · recipe `broadcom 20 --feed`, probed as `broadcom 20 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 1 unseen in-window item(s)
  - 2026-12-29 Tanzu Security Notice for CVE-2026-126533 (Kubernetes garbage collector token disclosure) (High, 1 CVEs, revised 2026-12-29, first published 2026-12-18) <https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/40173>
notes … `extract`. Symantec's and some IMS ones redirect to a Broadcom sign-in (2026-12-03: 39897, 39845, 39632): the listing line is the lead, the CVE's EUVD record or the product's KB article the citation.

## ubuntu-usn — Ubuntu Security Notices (Canonical) [standard/active, new, lookback 50 h, rss, rel A]
url https://ubuntu.com/security/notices · feed https://ubuntu.com/security/notices/rss.xml
probe: new, 10 unseen in-window item(s) · the feed reaches back only to 2026-12-29T07:45Z: read the listing for what the source published between the lookback start and then
  - 2026-12-30 USN-9939-1: Linux kernel (Real-time) vulnerabilities <https://ubuntu.com/security/notices/USN-9939-1>
  - 2026-12-30 USN-9940-1: Linux kernel (Real-time) vulnerabilities <https://ubuntu.com/security/notices/USN-9940-1>
  - 2026-12-30 USN-9897-2: Linux kernel (Real-time) vulnerabilities <https://ubuntu.com/security/notices/USN-9897-2>
  - 2026-12-30 USN-9938-1: Cry, Liquidsoap vulnerabilities <https://ubuntu.com/security/notices/USN-9938-1>
  - 2026-12-30 USN-9936-1: Graphviz vulnerabilities <https://ubuntu.com/security/notices/USN-9936-1>
  - 2026-12-29 USN-9935-1: UKUI Control Center vulnerability <https://ubuntu.com/security/notices/USN-9935-1>
  - 2026-12-29 USN-9934-1: cryptsetup vulnerabilities <https://ubuntu.com/security/notices/USN-9934-1>
  - 2026-12-29 USN-9927-1: SQLite vulnerabilities <https://ubuntu.com/security/notices/USN-9927-1>
  - 2026-12-29 USN-9933-1: HTCondor vulnerabilities <https://ubuntu.com/security/notices/USN-9933-1>
  - 2026-12-29 USN-9932-1: CharLS vulnerability <https://ubuntu.com/security/notices/USN-9932-1>
notes … kernel rows the store covers (Java4Shell USNs of 2026-11-18, nginx USN-9159-1 of 2026-11-19). The RSS feed parses with dated items on the direct transport; the per-CVE page https://ubuntu.com/security/CVE-<id> lists fixed builds per release and reads with `extract`. | 2026-11-24 intel fire (v4.25): promoted candidate to active: cited by 3 or more distinct runs (state digest sources.promotion_due)

## debian-security-tracker — Debian Security Tracker [standard/active, new, lookback 50 h, bridge, rel A]
url https://security-tracker.debian.org/tracker/ · feed https://www.debian.org/security/dsa · recipe `extract https://security-tracker.debian.org/tracker/CVE-2026-99362`
probe: new, 7 unseen in-window item(s)
  - 2026-12-30 DSA-6742-1 activemq - security update <https://lists.debian.org/debian-security-announce/2026/msg00666.html> [covered? activemq → 2026-12-29/cve-2026-149118-apache-activemq-classic-websocket (publisher not cited, dated after its last update)]
  - 2026-12-30 DSA-6741-1 imagemagick - security update <https://lists.debian.org/debian-security-announce/2026/msg00665.html>
  - 2026-12-30 DSA-6740-1 collectd - security update <https://lists.debian.org/debian-security-announce/2026/msg00664.html>
  - 2026-12-30 DSA-6739-1 linux - security update <https://lists.debian.org/debian-security-announce/2026/msg00663.html>
  - 2026-12-29 DSA-6738-1 exim4 - security update <https://lists.debian.org/debian-security-announce/2026/msg00662.html>
  - 2026-12-29 DSA-6737-1 pound - security update <https://lists.debian.org/debian-security-announce/2026/msg00661.html>
  - 2026-12-29 DSA-6736-1 xen - security update <https://lists.debian.org/debian-security-announce/2026/msg00660.html>
notes …6-12-14 (S1): lists.debian.org and www.debian.org DSA pages answer extract with a proof-of-work challenge; extract security-tracker.debian.org/tracker/DSA-<n>-1 lists the DSA's CVEs and fixed version.

## euvd-exploited-vendor-watch — ENISA EUVD vendor watch (exploited edge, file-transfer, remote-access, webmail, print, identity, collaboration and AI-serving products without a feed) [standard/active, new, lookback 50 h, api, rel A]
url https://euvd.enisa.europa.eu/search · recipe `enisa-euvd vendor Progress Software SolarWinds Roundcube Fortra Juniper Networks Barracuda Networks BeyondTrust Commvault Cleo CrushFTP Gladinet SimpleHelp RARLAB CyberArk Nextcloud Moodle Jenkins PaperCut Ubiquiti SmarterTools geoserver Ping Identity Omnissa ownCloud ONLYOFFICE TrueConf Sangoma FreePBX Hikvision Ahsay Kentico BerriAI langflow --days 7 --feed`, probed as `enisa-euvd vendor Progress Software SolarWinds Roundcube Fortra Juniper Networks Barracuda Networks BeyondTrust Commvault Cleo CrushFTP Gladinet SimpleHelp RARLAB CyberArk Nextcloud Moodle Jenkins PaperCut Ubiquiti SmarterTools geoserver Ping Identity Omnissa ownCloud ONLYOFFICE TrueConf Sangoma FreePBX Hikvision Ahsay Kentico BerriAI langflow --days 7 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 2 unseen in-window item(s)
  - 2026-12-30 Ubiquiti Inc: Ubiquiti Inc UniFi OS Server; Ubiquiti Inc Dream Machines; Ubiquiti Inc Network Video Recorders · 10 CVE(s) CVE-2026-162355, CVE-2026-162356, CVE-2026-162357, CVE-2026-162358 and 6 more  <https://community.ui.com/releases/Security-Advisory-Bulletin-075/b532d872-07a2-4281-aa7a-c276010e5ee6>
  - 2026-12-29 Ubiquiti Labs: Ubiquiti Labs VN: Photo & Video Editor · 1 CVE(s) CVE-2026-162010 · max 5.5 <https://play.google.com/store/apps/details?id=com.frontrow.vlog>
notes …ne-security-advisories), so the earlier remark that Zoho is covered through manageengine-metal no longer holds. Thirty-three vendors read in 14 s and listed 15 advisories for the 7 days to 2026-12-07.

## lupovis-blog — Lupovis (blog) [standard/active, new, lookback 50 h, bridge, rel B]
url https://www.lupovis.io/blog · recipe `sitemap https://www.lupovis.io/blog --prefix https://www.lupovis.io/blog/`
probe: new, 3 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  A Monero crew turned the PaperCut and Halo2Shell flaws into mining routes within a day One crew's own server log shows PaperCut NG/MF miners from 25 December, a day after PaperCut's warning, and HaloP <https://www.lupovis.io/blog/papercut-halo2shell-monero-crew-p2s> [covered? papercut ng → 2026-12-27/cve-2026-94182-papercut-ng-mf-weak-authentication (publisher not cited); papercut ng → 2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing (publisher not cited)]
  -  “Make it no-refusal”: what five criminals typed into their AI agent We pulled the prompt history off the servers of five criminals running the same AI coding agent: more than 1,500 commands, in four l <https://www.lupovis.io/blog/what-criminals-type-into-their-ai-agents>
  -  Before CVE-2026-149118: an AI agent rode an older ActiveMQ bug into a company's document system The day before Apache disclosed CVE-2026-149118, an AI agent used the older Jolokia flaw to make an Acti <https://www.lupovis.io/blog/activemq-ai-agent-alfresco-before-cve-2026-149118> [covered? CVE-2026-149118 → 2026-12-29/cve-2026-149118-apache-activemq-classic-websocket (publisher not cited)]
notes …2026-12-24 platform review 2026-12-24 (R6 of 2026-12-24T0355Z-intel): health_cmd lists the blog index post links, so the planner compares the listing with the last read and a quiet listing is skipped.

## field-effect — Field Effect (security intelligence blog) [standard/active, new, lookback 50 h, rss, rel B]
url https://fieldeffect.com/blog · feed https://fieldeffect.com/blog/rss.xml
probe: new, 2 unseen in-window item(s)
  - 2026-12-30 Ubiquiti patches three critical UniFi OS flaws <https://fieldeffect.com/blog/ubiquiti-patches-three-critical-unifi-os-flaws>
  - 2026-12-29 Apache Axis flaw exploited in Citrix Endpoint Management <https://fieldeffect.com/blog/citrix-cloud-breach-exposes-customer-credentials> [covered? citrix endpoint management → 2026-12-29/citrix-endpoint-management-cloud-breached-through-apache (publisher not cited, dated after its last update)]
notes …ies from 6 distinct runs (latest 2026-12-15T0355Z-intel; sources.promotion_due) | 2026-12-18 2026-12-18: declared feed /blog/feed 404s; working feed is /blog/rss.xml (items of 2026-12-17 read cleanly)

## vulncheck-advisories — VulnCheck advisories (CNA) [standard/active, rotation, lookback 73 h, bridge, rel B]
url https://www.vulncheck.com/advisories
notes …Added 2026-12-19T0355Z-intel: CNA records for open-source products that vendors publish only as GitHub commits (Nextcloud 2FA bypass CVE-2026-155682 in this fire). Reads with extract. | 2026-12-19 (2026-12-19T0355Z-intel): promoted candidate to active, cited by published entries from 22 distinct runs (latest 2026-12-10T0355Z-intel; sources.promotion_due)

## zdi — Zero Day Initiative [standard/active, rotation, lookback 73 h, rss, rel B]
url https://www.zerodayinitiative.com/blog/ · feed https://www.thezdi.com/blog?format=rss
probe: failed — feed unreadable via both transports: direct=(upstream HTTP 429); jina=(reader proxy failed: key …mBLzW1: balance exhausted (HTTP 402); anonymous free tier: invalid/revo)
notes …tform review): the blog's Squarespace RSS (thezdi.com/blog?format=rss) lists dated posts. The probe reads it. | 2026-12-03 (platform review, v4.64): fetch_method webfetch -> rss: its feed reads directly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## orange-cyberdefense-advisories — Orange Cyberdefense advisories (advisories.orangecyberdefense.com) [standard/candidate, rotation, lookback 53 h, bridge, rel B]
url https://advisories.orangecyberdefense.com/api/advisories/
notes …Added 2026-12-29T0355Z-intel: own advisories with an exploited-in-the-wild flag and fixed builds; carried the Systancia CyberElements chain and the Evidian fix detail. JSON list at /api/advisories/, one record at /api/advisories/<id>/; read with fetch_source.py extract.

## calif-codex — Calif / Codex security research (blog.calif.io) [standard/active, rotation, lookback 50 h, bridge, rel B]
url https://calif.io/research · feed https://blog.calif.io/feed · recipe `extract https://calif.io/research`
probe: stale-feed — 2026-10-16
notes …ce.py extract https://calif.io/research` is a clean dated listing and a better recipe than the Substack feed (feed newest 2026-10-16, listing newest 2026-10-29). | 2026-12-16 2026-12-16 (2026-12-16T0355Z-intel): source_health read the Substack feed (newest 2026-10-16) while the research listing carries Java4Shell (2026-11-17) and OEMpocalypse Part 2 (2026-11-26); health_cmd now reads that listing.

## ccb-belgium — Centre for Cybersecurity Belgium (CCB) [standard/active, rotation, lookback 50 h, bridge, rel A]
url https://ccb.belgium.be/advisories
notes …ch exposes /advisories/<slug> hrefs and each warning page then reads with `extract`. | 2026-12-06 extract and url --direct 403 (Akamai), WebFetch 403; `fetch_source.py url <advisories URL>` without --direct (reader fallback) lists /advisories/<slug> hrefs with dates. | 2026-12-18 2026-12-18: working recipe is url https://ccb.belgium.be/advisories without --direct; the --direct transport is blocked

## ellio-threat-research — ELLIO Threat Research Lab [standard/candidate, rotation, lookback 50 h, bridge, rel B]
url https://ellio.tech/en/blog/ · feed https://ellio.tech/en/blog/feed.xml · recipe `extract https://ellio.tech/en/blog/node2shell-cve-2026-111497-rce-on-stock-nodejs-builds/`
probe: stale-feed — 2026-10-25
notes …xtract <post URL>` reads a post. Candidate: promote to active after 3 contributing runs. | 2026-12-02 2026-12-02 (platform review, v4.40): rss_url set from feed autodiscovery, so the probe reads this record every fire instead of waiting for rotation (29 dated items, newest 2026-10-25). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## halo-status — Halo Service Solutions (status.haloservicesolutions.com) [standard/candidate, rotation, lookback 50 h, bridge, rel A]
url https://status.haloservicesolutions.com/
notes …Added 2026-12-28T0355Z-intel: the vendor's primary incident notices for HaloPSA (used by MSPs); reads with fetch_source.py extract on the incident URL.

## hivepro-threat-advisories — Hive Pro (threat advisories) [standard/candidate, rotation, lookback 50 h, bridge, rel C]
url https://www.hivepro.com/threat-advisory/
notes …Added 2026-12-16T0355Z-intel: origin of the 2026-12-10 first-hand account of AI-assisted exploitation of vCenter CVE-2026-123903 (SSO directory dump, STS key theft) that the CISA KEV addition of 2026-12-15 corroborated, found only through the S1 ledger. The listing and article pages read cleanly with `extract`; no feed probed.

## horizon3-ai — Horizon3.ai (Attack Research / NodeZero) [standard/active, rotation, lookback 50 h, webfetch, rel B, health webfetch-only: read it with `WebFetch`]
url https://horizon3.ai/attack-research/ · feed https://horizon3.ai/feed/
probe: failed — feed unreadable: direct=(upstream HTTP 403), the reader was not tried (--no-jina)
  the host refuses or stalls this container: read the listing with `WebFetch` (the record's fetch method, outbound-links template), and each post with `extract` first
notes …rch listing returns each post's date and href with a truncated excerpt, enough to date posts and spot CVE ids. | 2026-12-20 2026-12-20 audit: WebFetch with the outbound-links template read the attack-research listing: items dated 2026-12-09 to 2026-12-14 (IIS CVE-2026-105519, NemesIIS, Cacti H3-2026-0093, WP Rocket, Jira, vCenter, Oracle EBS), current and on topic; every CVE among them is covered.

## karimi-honeypot-data — Adel Karimi (Perplexity), honeypot-data reports [standard/active, rotation, lookback 50 h, bridge, rel B]
url https://github.com/0x4D31/honeypot-data/tree/main/reports/php2shell · feed https://github.com/0x4D31/honeypot-data/commits/main.atom · recipe `url --direct https://api.github.com/repos/0x4D31/honeypot-data/commits?path=reports&per_page=3`
probe: stale-feed — 2026-10-26
notes …t` of the GitHub blob page (which falls through to the empty jina reader pool and reports needs-content-fix) to the dated commits API `url --direct 'https://api.github.com/repos/0x4D31/honeypot-data/commits?path=reports&per_page=3'`, which reads with no credit (newest commit 2026-10-26). | 2026-12-03 (platform review): the repository's commit Atom feed dates every report added. The probe reads it.

# Revised advisories behind covered entries — 49 changed of 400 watched (0 seeded, 12 unreadable, 339 unchanged)

Each page below is cited by every entry named under it and changed since the fire named read it. An entry that cites a page is named whatever its age, so check each named entry on its own: one may already carry the change while an older one still states the opposite. The dedup lookup prints an older one as a single STORE line, so read its file `entries/<entry-id>.md`. The fresh read is in this run's cache: `fetch_source.py --run <run-id> --grep '<term>' cached <URL>` prints its matching passages without a download (for a page shown `read as` a twin, pass the twin URL). Triage each on its added lines first: return an `update-of:<entry-id>` item only when the change moves what a defender does (exploitation status or attribution, a fixed version or its date added or replaced, a product or version moved into or out of the affected list, severity, a workaround withdrawn), after checking the entry does not already carry it, and name the revision as the page prints it. A line marked `!` is the publisher's own revision note, a dated note saying what the revision added or a row moving products or fixes: a clause resting on what it added names that revision and its date, and it is never churn until you have checked every product and version it names against the entry's wording. A page whose added lines name a product, a fixed build or an upgrade target is dropped only with its own reason (the 2026-12-18 and 12-19 fires dropped Cisco ASA v1.1, Siemens SSA-810379 V1.2 and a Barracuda revision in a lumped list, and each had added a product, a configuration or a changed fix the entries lacked): name the line you checked and where the entry already says it. A fix counts as already in the entry only when the entry carries its condition too (a paid subscription, an edition, a branch, a configuration), not only the fixed version. Navigation, styling and re-dated boilerplate are dropped. Removed lines are counted, never stored (a snapshot keeps line hashes only, so no file holds the old text): compare the added lines with the entry's own wording, and `--grep` the cached page for the rest (`fetch_source.py --run <run-id> --grep '<regex>' cached <URL>`). Record the outcome in one source_ledger row `{ id: revision-watch, attempted: true, in_horizon_items: <changed>, returned: <items>, note: "<host>: <one-word reason>; …" }`.

## https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-161232
entries 2026-12-26/cve-2026-155261-rocket-terminal-emulator-web-edition · +3/−2 lines since 2026-12-29T0355Z-intel (2026-12-29)
  + Affected products: Rocket Software Rocket Terminal Emulator Web Edition (RTE Web) 10 <10.3.1.5; Rocket Software Rocket Web Deployment Manager (WDM) 10 <10.3.1.5.
  + Rocket Terminal Emulator Web Edition (RTE Web) and Rocket Web Deployment Manager (WDM) allow a remote, unauthenticated attacker to proxy WebSocket TCP connections to any addresses and ports accessible by a vulnerable sys
  + https://raw.githubusercontent.com/cisagov/CSAF/develop/csaf_files/IT/white/2026/va-26-351-01.json

## https://previdian.com/CVE-2026-110355
entries 2026-12-28/cve-2026-110355-imperia-cms-unauthenticated-server-side · +12/−11 lines since 2026-12-29T0355Z-intel (2026-12-29)
  + Updated 31 Dec 2026
  + CVE-2026-110355 exploitation attempts over the last 34 days
  + Yes. Previdian sensors have observed 18 exploitation attempts, 9 unique attacker IPs, and 6 countries targeting CVE-2026-110355. First observed Nov 29, 2026; last observed Dec 31, 2026. Confidence is confirmed.
  + 18
  + 9
  + LT · LU · NO · PK · RO · UA
  + 31 Dec
  + 31 Dec 2026
  + … 4 more added lines (read the cached page)

## https://previdian.com/CVE-2026-145705
entries 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · +13/−12 lines since 2026-12-29T0355Z-intel (2026-12-29)
  + Updated 31 Dec 2026
  + date_modified: "2026-12-31" # JSON-LD dateModified
  + CVE-2026-145705 exploitation attempts over the last 23 days
  + Yes. Previdian sensors have observed 104 exploitation attempts, 24 unique attacker IPs, and 13 countries targeting CVE-2026-145705. First observed Dec 10, 2026; last observed Dec 30, 2026. Listed in CISA KEV. Also report
  + 104
  + 24
  + 13
  + CH · CN · DE · FI · FR · HK · IN · KN · KR · NL · SG · TW · US
  + … 5 more added lines (read the cached page)

## https://previdian.com/CVE-2026-155121
entries 2026-12-04/mitel-misa-2026-0015-micollab-and-mivb-svi-vulnerabilities · +10/−12 lines since 2026-12-29T0355Z-intel (2026-12-29)
  + Updated 31 Dec 2026
  + CVE-2026-155121 exploitation attempts over the last 9 days
  + Yes. Previdian sensors have observed 191 exploitation attempts, 73 unique attacker IPs, and 19 countries targeting CVE-2026-155121. First observed Dec 24, 2026; last observed Dec 30, 2026. Also reported by third-party so
  + 191
  + 73
  + 31 Dec
  + 30 Dec 2026
  + First observed 24 Dec 2026 · Last observed 30 Dec 2026
  + … 2 more added lines (read the cached page)

## https://previdian.com/CVE-2026-94182
entries 2026-12-27/cve-2026-94182-papercut-ng-mf-weak-authentication · +34/−20 lines since 2026-12-29T0355Z-intel (2026-12-29)
  + Updated 31 Dec 2026
  + description: CVE-2026-94182 is a known exploited vulnerability affecting PaperCut NG/MF. Previdian sensors observed exploitation attempts targeting CVE-2026-94182. Affected versions are listed.
  + date_modified: "2026-12-31" # JSON-LD dateModified
  + In CISA KEV
  + Previdian sensors recorded exploitation attempts 4 days before CISA listed it.
  + Recorded 26 Dec 2026, added to CISA KEV on 30 Dec 2026.
  + CVE-2026-94182 exploitation attempts over the last 15 days
  + Yes. Previdian sensors have observed 440 exploitation attempts, 31 unique attacker IPs, and 17 countries targeting CVE-2026-94182. First observed Dec 18, 2026; last observed Dec 31, 2026. Listed in CISA KEV. Also reporte
  + … 26 more added lines (read the cached page)

## https://raw.githubusercontent.com/cisagov/vulnrichment/develop/2026/107xxx/CVE-2026-107101.json
entries 2026-12-16/trellix-hx-console-10-0-5-three-unauthenticated-critical · +12/−2 lines since 2026-12-20T0355Z-intel (2026-12-20)
  + "Exploitation": "active"
  + "reference": "https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2026-107101"
  + "type": "kev"
  + "url": "https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2026-107101"
  + "value": "CVE-2026-107101 added to CISA KEV"
  + "dateUpdated": "2026-12-30T20:58:24.831Z",
  + "timestamp": "2026-12-30T16:42:08.856452Z",
  + "dateAdded": "2026-12-30",
  + … 4 more added lines (read the cached page)

## https://raw.githubusercontent.com/cisagov/vulnrichment/develop/2026/107xxx/CVE-2026-107105.json
entries 2026-12-16/trellix-hx-console-10-0-5-three-unauthenticated-critical · +12/−3 lines since 2026-12-20T0355Z-intel (2026-12-20)
  + "Exploitation": "active"
  + "type": "kev",
  + "reference": "https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field\_cve=CVE-2026-107105"
  + "url": "https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field\_cve=CVE-2026-107105",
  + "value": "CVE-2026-107105 added to CISA KEV"
  + "dateUpdated": "2026-12-30T20:58:23.836Z",
  + "timestamp": "2026-12-30T16:42:03.136781Z"
  + "dateAdded": "2026-12-30",
  + … 4 more added lines (read the cached page)

## https://raw.githubusercontent.com/cisagov/vulnrichment/develop/2026/13xxx/CVE-2026-13403.json
entries 2026-12-16/trellix-hx-console-10-0-5-three-unauthenticated-critical · +12/−2 lines since 2026-12-20T0355Z-intel (2026-12-20)
  + "Exploitation": "active"
  + "reference": "https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2026-13403"
  + "type": "kev"
  + "url": "https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2026-13403"
  + "value": "CVE-2026-13403 added to CISA KEV"
  + "dateUpdated": "2026-12-30T20:58:24.503Z",
  + "timestamp": "2026-12-30T16:42:07.124980Z",
  + "dateAdded": "2026-12-30",
  + … 4 more added lines (read the cached page)

## https://security-hub.ncsc.admin.ch/#/posts/13424 (read as https://security-hub.ncsc.admin.ch/api/v1/posts/13424/details)
entries 2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing · +8/−0 lines since 2026-12-29T0355Z-intel (2026-12-29)
  + ** Update 29.12.2026**
  + PaperCut NG/MF 26.0.8 and 25.0.15 are now available. Refer to the 29 December security bulletin for the release, upgrade steps, CVE details and the current indicators of compromise.
  + },
  + "reason": "",
  + "timestamp": "2026-12-29T06:23:54.776356Z",
  + "type": "Edited"
  + "lastModified": "2026-12-29T06:23:54.776359Z",
  + Security Bulletin: https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/

## https://security-tracker.debian.org/tracker/CVE-2026-125632
entries 2026-12-20/cve-2026-125632-samba-anonymous-svcctl-memory-disclosure · +4/−2 lines since 2026-12-23T0355Z-intel (2026-12-23)
  + | samba (PTS) | bookworm | 2:4.17.12+dfsg-0+deb12u4 | vulnerable |
  + | bookworm (security) | 2:4.17.12+dfsg-0+deb12u5 | fixed |
  + | **References** | [DLA-5016-1](https://security-tracker.debian.org/tracker/DLA-5016-1), [DSA-6719-1](https://security-tracker.debian.org/tracker/DSA-6719-1) |
  + | samba | source | bookworm | 2:4.17.12+dfsg-0+deb12u5 | DLA-5016-1 |

## https://security-tracker.debian.org/tracker/CVE-2026-99362
entries 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root · +2/−2 lines since 2026-12-29T0355Z-intel (2026-12-29)
  + | | bookworm (security) | 6.1.196-1 | fixed |
  + | | trixie (security) | 6.12.123-1 | fixed |

## https://socradar.io/blog/us-government-exploitation-nemesiis-cve-2026-142748/
entries 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · +3/−2 lines since 2026-12-28T0355Z-intel (2026-12-28)
  + date_modified: "2026-12-29" # JSON-LD dateModified
  + - On **25 hosts**, the [threat actor](https://socradar.io/glossary/threat-actors/) **recorded SYSTEM-level execution** through PrintSpoofer, EfsPotato and PrintNotifyPotato variants, with GodPotato staged on the payload 
  + **Go deeper:** SOCRadar University’s free Agentic Offensive Frameworks 101 course covers NemesIIS up close, so you can [see NemesIIS tested at machine speed](https://university.socradar.io/course/agentic-offensive-framew

## https://starface.com/sicherheitsvorfall-bei-starface-telefonanlagen/
entries 2026-12-24/starface-phone-systems-takeover-without-login-hotfixes-do · +14/−2 lines since 2026-12-26T0355Z-intel (2026-12-26)
  + date_modified: "2026-12-30" # JSON-LD dateModified
  + **STARFACE-Sicherheitsupdate – aktuelle Informationen für Anwender und Partner**
  + **23. Dezember 2026 | Aktualisiert am 30. Dezember 2026**
  + Ab dem 20. Dezember 2026 kam es zu Angriffen auf STARFACE-Telefonanlagen. STARFACE hat die ausgenutzte Sicherheitslücke identifiziert und am 23. Dezember 2026 ein Sicherheitsupdate veröffentlicht, das diese Schwachstelle
  + Bitte wenden Sie sich an Ihren zuständigen STARFACE-Partner, um den Update-Stand Ihrer Telefonanlage zu überprüfen, eine mögliche Kompromittierung abzuklären und gegebenenfalls erforderliche Maßnahmen abzustimmen.
  + author: Elisabeth Zeeb
  + Als weitere Maßnahme zur Aufarbeitung des Sicherheitsvorfalls haben wir unseren STARFACE-Partnern Bereinigungsmodule zur Verfügung gestellt, die eine Entfernung der bislang bekannten Schadsoftware ermöglichen.
  + Der Schutz unserer Anwender und ihrer Daten hat für uns höchste Priorität. Wir haben den Sicherheitsvorfall unverzüglich den zuständigen Behörden gemeldet und arbeiten eng mit ihnen zusammen. Unsere STARFACE-Partner werd
  + … 6 more added lines (read the cached page)

## https://status.haloservicesolutions.com/pages/incident/63ef45da7ee94905308a1a4a/6b318584f2a4d403d2308306
entries 2026-12-28/halopsa-halo2shell-public-exploit-chain-for-unauthenticated · +2/−0 lines since 2026-12-29T0355Z-intel (2026-12-29)
  ! This is an update to our message posted on December 28, 2026 at 3:41PM UTC. We are continuing our security hardening work on anonymous and unauthenticated endpoints. No additional issues have been identified so far. Whil
  + We have temporarily taken trial instances offline as a precautionary measure while we complete additional security work. This will be until at least January 5th. We remain confident in the patches already released for pr

## https://support.freshdesk.com/support/solutions/articles/50000014592-freshdesk-security-notification-faq
entries 2026-12-27/freshworks-intruder-reached-freshdesk-production-databases · +3/−3 lines since 2026-12-27T0355Z-intel (2026-12-27)
  + 2. **If I was an affected customer, what specific data from my Freshdesk account may have been accessed?**
  + Our available logs do not capture the full contents of the data returned from such queries, so we cannot independently determine the exact records or volume of information the attacker may have obtained. We suggest that 
  + On December 20–21, 2026, we became aware that a threat actor gained unauthorized access to production databases in our Freshdesk environment. Upon discovery, we took immediate steps to address the identified vulnerabilit

## https://ubuntu.com/security/CVE-2026-99362
entries 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root · +8/−4 lines since 2026-12-28T0355Z-intel (2026-12-28)
  + Last updated 30 December 2026
  + | linux-realtime | 26.10 stonking | Fixed in 7.3.0-23.23.1 |
  + | | 26.04 LTS resolute | Fixed in 7.0.0-56.56.1 |
  + | | 24.04 LTS noble (Real-time kernel available with Ubuntu Pro) | Fixed in 7.0.0-56.56.1\~24.04.1 |
  + - [USN-9897-2](https://usn.ubuntu.com/USN-9897-2)
  + - 30 December 2026
  + - [USN-9940-1](https://usn.ubuntu.com/USN-9940-1)
  + - [USN-9939-1](https://usn.ubuntu.com/USN-9939-1)

## https://www.cert.cyber.gouv.fr/alerte/CERTFR-2026-ALE-025/
entries 2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing · +40/−10 lines since 2026-12-25T0355Z-intel (2026-12-25)
  + Le 29 décembre 2026, PaperCut a annoncé la disponibilité des versions correctives. L'éditeur a publié un bulletin de sécurité dans lequel il mentionne les étapes pour effectuer la mise à jour, les identifiants et le desc
  + La vulnérabilité CVE-2026-160619 affecte PaperCut MF et permet à un attaquant non authentifié d'exécuter du code arbitraire à distance.
  + La vulnérabilité CVE-2026-160620 affecte PaperCut MF/NG et permet à un attaquant de provoquer une élévation de privilège.
  + La vulnérabilité CVE-2026-160621 affecte PaperCut MF et permet à un attaquant d'exécuter du code arbitraire à distance avec les permissions du compte du serveur applicatif.
  + La vulnérabilité CVE-2026-160616 affecte PaperCut MF/NG et permet à un attaquant authentifié et non privilégié, de supprimer des contrôles de sécurité.
  + La vulnérabilité CVE-2026-160617 affecte PaperCut MF et permet à un attaquant authentifié de lire des données de configuration sensible.
  + La vulnérabilité CVE-2026-150054 affecte PaperCut MF/NG et permet à un attaquant avec un jeton d'authentification valide de contourner les vérifications d’autorisation.
  + La vulnérabilité CVE-2026-160618 affecte PaperCut MF et permet à un attaquant avec des accès privilégiés d'écrire des fichiers.
  + … 32 more added lines (read the cached page)

## https://www.lupovis.io/blog/vcenter-cve-2026-123903-exploitation-before-kev
entries 2026-11-25/vmsa-2026-0011-vcenter-bypass-esx-io-filter-rce · +1/−1 lines since 2026-12-20T1406Z-audit (2026-12-20)
  + date_modified: "2026-12-29" # JSON-LD dateModified

## https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/
entries 2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing, 2026-12-27/cve-2026-94182-papercut-ng-mf-weak-authentication · +46/−4 lines since 2026-12-29T0355Z-intel (2026-12-29)
  + Last updated December 31, 2026
  + | **What we’re doing** | Our security, engineering and support teams are working through the holiday period, investigating every report we receive and working with external security researchers and national cybersecurity
  + | **Area** | **Current status** | **Last updated** |
  + | **Where things stand** | PaperCut NG/MF 26.0.8 and 25.0.15 are available, and no further release is scheduled at this time. We’re aware of a small number of attacks on internet-facing servers before the release, and we
  + | [**CVE-2026-160621**](https://www.cve.org/CVERecord?id=CVE-2026-160621) PaperCut MF: Insufficient restrictions on card number conversion scripts | Installations upgraded from versions earlier than 22.1.1 may retain a l
  + - **Don’t rely on individual IP addresses alone.** An address that isn’t on any list doesn’t mean a connection was legitimate, and not finding the address above doesn’t mean a server is unaffected. Give more weight to th
  + Q Have you seen subsequent waves of attacks since the 26.0.8 or 25.0.15 release?
  + As of 30 December 2026, 5:10pm AEDT, we haven’t confirmed a subsequent wave of attacks on unpatched servers since 26.0.8 and 25.0.15 were released. We aren’t treating that as the end of it.
  + … 38 more added lines (read the cached page)

## https://www.sogo.nu/news/2026/sogo-v51213-released.html
entries 2026-12-29/cve-2026-160954-sogo-unauthenticated-sql-injection-through · +5/−5 lines since 2026-12-29T0355Z-intel (2026-12-29)
  + - Two SQL injections -> fixed. [CVE-2026-160954](https://www.cve.org/CVERecord?id=CVE-2026-160954) (session cookie)
  + - One buffer overflow -> fixed. [CVE-2026-160956](https://www.cve.org/CVERecord?id=CVE-2026-160956)
  + - LDAP filter injection -> fixed. [CVE-2026-160957](https://www.cve.org/CVERecord?id=CVE-2026-160957)
  + - Path traversal -> fixed. [CVE-2026-160955](https://www.cve.org/CVERecord?id=CVE-2026-160955)
  + *Other CVE IDs will be added once they are created*

## https://www.systancia.com/cstd-rce-pre-authentifiee-avec-elevation-de-privilege-pour-les-produits-cyberelements-gate-et-cyberelements-cleanroom/
entries 2026-12-29/cve-2026-145722-and-cve-2026-145723-systancia-cyberelements · +2/−2 lines since 2026-12-29T0355Z-intel (2026-12-29)
  + description: "Description des vulnérabilités Référence Type Impact Gravité CVE-2026-145722 Exécution de code à distance (RCE) Compromission d’une installation depuis le réseau Critique – CVSS 4.0 : 9.3 CVE-2026-145723 Él
  + date_modified: "2026-12-29" # JSON-LD dateModified

## https://www.vulncheck.com/advisories/webmin-through-2.680-authentication-bypass-via-pam-conversation-login-field-injection
entries 2026-12-23/cve-2026-156569-webmin-pam-conversation-login-bypass-to-root · +5/−0 lines since 2026-12-23T0355Z-intel (2026-12-23)
  + - VulnCheck KEV
  + [This advisory is in the VulnCheck KEV database](https://api.vulncheck.com/v3/index/vulncheck-kev?cve=CVE-2026-156569)
  + # Webmin through 2.680 Authentication Bypass via PAM Conversation Login Field Injection
  + [Go back](https://www.vulncheck.com/advisories)
  + ## Ready to get Started?

## https://www.vulncheck.com/blog/cisco-fmc-auth-bypass-cve-2026-20079
entries 2026-08-04/cve-2026-20079-cisco-secure-fmc-auth-bypass-root-hotfix · +5/−0 lines since 2026-12-16T0355Z-intel (2026-12-16)
  + # CVE-2026-20079 - Cisco FMC Authentication Bypass RCE Analysis
  + - Early Warning SystemReal-time alerting of changes in the vulnerability landscape so that you can take action before the attacks start.
  + [Go back](https://www.vulncheck.com/blog)
  + ## Ready to get Started?
  + - Vulnerability PrioritizationPrioritize vulnerabilities that matter based on the threat landscape and defer vulnerabilities that don't.

## https://www.vulncheck.com/blog/cve-2026-142748-nemesiis
entries 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · +5/−0 lines since 2026-12-13T1406Z-audit (2026-12-13)
  + # CVE-2026-142748: Microsoft .NET Framework RCE Analysis
  + - Early Warning SystemReal-time alerting of changes in the vulnerability landscape so that you can take action before the attacks start.
  + [Go back](https://www.vulncheck.com/blog)
  + ## Ready to get Started?
  + - Vulnerability PrioritizationPrioritize vulnerabilities that matter based on the threat landscape and defer vulnerabilities that don't.

## https://access.redhat.com/security/cve/CVE-2026-137688
entries 2026-12-24/cve-2026-137688-qemu-vhost-net-use-after-free-lets-guest · +11/−1 lines since 2026-12-24T0355Z-intel (2026-12-24) · no signal words
  + Disable vhost-net on untrusted or multi-tenant guest VMs
  + ~~~
  + Steps:
  + 1. Shut down the guest VM (a reboot from inside the guest is not sufficient).
  + 2. Edit its configuration:
  + virsh edit <guest-name>
  + 3. In each virtio network interface, add this line after <model type='virtio'/>:
  + <backend type='qemu'/>
  + … 3 more added lines (read the cached page)

## https://customercare.evidian.com/page/q009697
entries 2026-12-23/cve-2026-146670-evidian-web-access-manager-unauthenticated · +2/−2 lines since 2026-12-29T0355Z-intel (2026-12-29) · no signal words
  + <meta name="csrf-token" content="YGRsqHja-IL-n8zaRqFwB7F_6pltuEbpSPT0">
  + <script type="application/vnd.refined.config+json">{"siteConfig":{"jivJsFile":"/gen/js/jiv-bundle.af74711ff219507093e9.js","shikiFile":"/gen/js/shiki-highlighter-bundle.CkOBBJMT.js","embeddedConfluenceFile":"/gen/js/embe

## https://security.business.xerox.com/wp-content/uploads/2026/11/Xerox_Security_Bulletin_XRX26-016_PHP2Shell_CVE-2026-109618_CVE-2026-109619_v8.pdf
entries 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november · +0/−11 lines since 2026-12-29T0355Z-intel (2026-12-29) · no signal words

## https://security.business.xerox.com/wp-content/uploads/2026/12/Xerox-Security-Bulletin-XRX26-023-for-NemesIIS-CVE-2026-142748.pdf
entries 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · +0/−11 lines since 2026-12-29T0355Z-intel (2026-12-29) · no signal words

## https://securitydocs.business.xerox.com/wp-content/uploads/2026/11/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v6.pdf
entries 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november · +0/−11 lines since 2026-12-29T0355Z-intel (2026-12-29) · no signal words

## https://securitydocs.business.xerox.com/wp-content/uploads/2026/11/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v7.pdf
entries 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november · +0/−11 lines since 2026-12-29T0355Z-intel (2026-12-29) · no signal words

## https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5387 (read as https://wid.cert-bund.de/.well-known/csaf/white/2026/wid-sec-w-2026-5387.json)
entries 2026-12-20/cve-2026-125632-samba-anonymous-svcctl-memory-disclosure · +8/−3 lines since 2026-12-29T0355Z-intel (2026-12-29) · no signal words
  + "summary": "Debian Security Advisory DLA-5016 vom 2026-12-29",
  + "url": "https://lists.debian.org/debian-lts-announce/2026/12/msg00059.html"
  + "current_release_date": "2026-12-29T23:00:00.000+00:00",
  + "date": "2026-12-30T08:36:33.457+00:00",
  + "date": "2026-12-29T23:00:00.000+00:00",
  + "number": "6",
  + "summary": "Neue Updates von Debian aufgenommen"
  + "version": "6"

## https://www.mongodb.com/docs/ops-manager/current/release-notes/application/
entries 2026-12-26/cve-2026-155101-mongodb-ops-manager-unauthenticated-password · +2/−0 lines since 2026-12-26T0355Z-intel (2026-12-26) · no signal words
  + - Fixes a cross-tenant insecure direct object reference (IDOR) vulnerability where a project API key could alter IP access list entries that belong to another tenant.
  + - Fixes a vulnerability where automation job results from one project could be tampered with from another project.

## https://www.ncsc.gov.ie/pdfs/2612150283_CVE-2026-151937.pdf
entries 2026-12-16/cve-2026-151937-draytek-vigor2962-vigor3910-and-vigor3912 · +0/−11 lines since 2026-12-29T0355Z-intel (2026-12-29) · no signal words

## https://www.usehalo.com/checking-for-a-halo2shell-exploit
entries 2026-12-28/halopsa-halo2shell-public-exploit-chain-for-unauthenticated · +1/−1 lines since 2026-12-29T0355Z-intel (2026-12-29) · no signal words
  + **Reviewed: 28/12/2026**

## https://www.vulncheck.com/advisories/dixell-copeland-xweb-evo-hardcoded-administrator-backdoor-password
entries 2026-11-13/dixell-copeland-xweb-evo-vulncheck-cves-end-of-service · +3/−0 lines since 2026-12-07T0356Z-intel (2026-12-07) · no signal words
  + # Dixell/Copeland XWEB EVO Hardcoded Administrator Backdoor Password
  + [Go back](https://www.vulncheck.com/advisories)
  + ## Ready to get Started?

## https://www.vulncheck.com/advisories/dixell-copeland-xweb-evo-hardcoded-administrator-daily-password-authentication-bypass
entries 2026-11-13/dixell-copeland-xweb-evo-vulncheck-cves-end-of-service · +3/−0 lines since 2026-12-07T0356Z-intel (2026-12-07) · no signal words
  + # Dixell/Copeland XWEB EVO Hardcoded Administrator Daily Password Authentication Bypass
  + [Go back](https://www.vulncheck.com/advisories)
  + ## Ready to get Started?

## https://www.vulncheck.com/advisories/dixell-copeland-xweb-evo-pre-auth-os-command-injection-via-password-field
entries 2026-11-13/dixell-copeland-xweb-evo-vulncheck-cves-end-of-service · +3/−0 lines since 2026-12-07T0356Z-intel (2026-12-07) · no signal words
  + # Dixell/Copeland XWEB EVO Pre-Auth OS Command Injection via Password Field
  + [Go back](https://www.vulncheck.com/advisories)
  + ## Ready to get Started?

## https://www.vulncheck.com/advisories/dixell-copeland-xweb-evo-pre-authentication-os-command-injection-via-username
entries 2026-11-13/dixell-copeland-xweb-evo-vulncheck-cves-end-of-service · +3/−0 lines since 2026-12-07T0356Z-intel (2026-12-07) · no signal words
  + # Dixell/Copeland XWEB EVO Pre-Auth OS Command Injection via Username
  + [Go back](https://www.vulncheck.com/advisories)
  + ## Ready to get Started?

## https://www.vulncheck.com/advisories/dixell-copeland-xweb-evo-predictable-administrator-password-generation
entries 2026-11-13/dixell-copeland-xweb-evo-vulncheck-cves-end-of-service · +3/−0 lines since 2026-12-07T0356Z-intel (2026-12-07) · no signal words
  + # Dixell/Copeland XWEB EVO Predictable Administrator Password Generation
  + [Go back](https://www.vulncheck.com/advisories)
  + ## Ready to get Started?

## https://www.vulncheck.com/advisories/dixell-copeland-xweb-evo-predictable-root-password-generation
entries 2026-11-13/dixell-copeland-xweb-evo-vulncheck-cves-end-of-service · +3/−0 lines since 2026-12-07T0356Z-intel (2026-12-07) · no signal words
  + # Dixell/Copeland XWEB EVO Predictable Root Password Generation
  + [Go back](https://www.vulncheck.com/advisories)
  + ## Ready to get Started?

## https://www.vulncheck.com/advisories/dixell-copeland-xweb-evo-unauthenticated-command-injection-via-xwconsole-cgi
entries 2026-11-13/dixell-copeland-xweb-evo-vulncheck-cves-end-of-service · +3/−0 lines since 2026-12-07T0356Z-intel (2026-12-07) · no signal words
  + # Dixell/Copeland XWEB EVO Unauthenticated Command Injection via xwconsole.cgi
  + [Go back](https://www.vulncheck.com/advisories)
  + ## Ready to get Started?

## https://www.vulncheck.com/advisories/dixell-copeland-xweb-evo-unauthenticated-configuration-write-via-config-lua
entries 2026-11-13/dixell-copeland-xweb-evo-vulncheck-cves-end-of-service · +3/−0 lines since 2026-12-07T0356Z-intel (2026-12-07) · no signal words
  + # Dixell/Copeland XWEB EVO Unauthenticated Configuration Write via config.lua
  + [Go back](https://www.vulncheck.com/advisories)
  + ## Ready to get Started?

## https://www.vulncheck.com/advisories/flowise-authentication-bypass-via-oauth2-credential-refresh-endpoint
entries 2026-08-08/flowise-three-cves-vendor-sunset-no-fix-coming · +3/−0 lines since 2026-12-07T0356Z-intel (2026-12-07) · no signal words
  + # Flowise 3.1.4 Authentication Bypass via OAuth2 Credential Refresh Endpoint
  + [Go back](https://www.vulncheck.com/advisories)
  + ## Ready to get Started?

## https://www.vulncheck.com/advisories/flowise-before-prompt-injection-rce-via-csv-agent
entries 2026-08-08/flowise-three-cves-vendor-sunset-no-fix-coming · +3/−0 lines since 2026-12-07T0356Z-intel (2026-12-07) · no signal words
  + # Flowise before 3.1.3 Prompt Injection RCE via CSV Agent
  + [Go back](https://www.vulncheck.com/advisories)
  + ## Ready to get Started?

## https://www.vulncheck.com/advisories/flowise-idor-in-openai-assistants-integration
entries 2026-08-08/flowise-three-cves-vendor-sunset-no-fix-coming · +3/−0 lines since 2026-12-07T0356Z-intel (2026-12-07) · no signal words
  + # Flowise 3.1.4 IDOR in OpenAI Assistants Integration
  + [Go back](https://www.vulncheck.com/advisories)
  + ## Ready to get Started?

## https://www.vulncheck.com/advisories/flowise-missing-authorization-on-document-store-mutation-endpoints
entries 2026-08-08/flowise-three-cves-vendor-sunset-no-fix-coming · +3/−0 lines since 2026-12-07T0356Z-intel (2026-12-07) · no signal words
  + # Flowise 3.1.4 Missing Authorization on Document Store Mutation Endpoints
  + [Go back](https://www.vulncheck.com/advisories)
  + ## Ready to get Started?

## https://www.vulncheck.com/advisories/halopsa-2.250.115-and-beta-2.264.9-missing-authorization-via-knowledge-base-article-vote-in-api-kbarticle-vote
entries 2026-12-28/halopsa-halo2shell-public-exploit-chain-for-unauthenticated · +4/−0 lines since 2026-12-29T0355Z-intel (2026-12-29) · no signal words
  + # HaloPSA \< 2.250.115 and Beta \< 2.264.9 Missing Authorization via Knowledge Base Article Vote in /api/kbarticle/vote
  + [Go back](https://www.vulncheck.com/advisories)
  + - References
  + ## Ready to get Started?

## https://www.vulncheck.com/advisories/halopsa-2.250.115-and-beta-2.264.9-unauthenticated-authentication-bypass-via-slack-import-in-api-tickets
entries 2026-12-28/halopsa-halo2shell-public-exploit-chain-for-unauthenticated · +4/−0 lines since 2026-12-29T0355Z-intel (2026-12-29) · no signal words
  + # HaloPSA \< 2.250.115 and Beta \< 2.264.9 Unauthenticated Authentication Bypass via Slack Import in /api/Tickets
  + [Go back](https://www.vulncheck.com/advisories)
  + - References
  + ## Ready to get Started?

## https://www.vulncheck.com/advisories/sogo-2.0.0-before-5.12.13-unauthenticated-sql-injection-via-session-cookie
entries 2026-12-29/cve-2026-160954-sogo-unauthenticated-sql-injection-through · +3/−0 lines since 2026-12-29T0355Z-intel (2026-12-29) · no signal words
  + # SOGo 2.0.0 before 5.12.13 Unauthenticated SQL Injection via Session Cookie
  + [Go back](https://www.vulncheck.com/advisories)
  + ## Ready to get Started?

Unreadable this fire (the snapshot keeps the last good read; open one by hand only when its entry's exploitation or fix status rests on it): https://activemq.apache.org/security-advisories.data/CVE-2026-149118-announcement.txt (fetch_source: all transports failed for https://activemq.apache.org/security-advisories.data/CVE-2026-149118-announcement.txt: direct=(); trafilatura=(no readab); https://docs.pexip.com/admin/network_deployments.htm (fetch_source: all transports failed for https://docs.pexip.com/admin/network_deployments.htm: direct=(<urlopen error [Errno 104] Connection reset by peer>); tra); https://docs.pexip.com/admin/security_bulletins.htm (fetch_source: all transports failed for https://docs.pexip.com/admin/security_bulletins.htm: direct=(<urlopen error [Errno 104] Connection reset by peer>); traf); https://security.hitachivantara.com/api/v1/security-advisories/29294 (fetch_source: all transports failed for https://security.hitachivantara.com/api/v1/security-advisories/29294: direct=(<urlopen error [Errno 104] Connection rese); https://status.n-able.com/2026/11/10/n-central-2026-4-hf2-release-notes/ (fetch_source: all transports failed for https://status.n-able.com/2026/11/10/n-central-2026-4-hf2-release-notes/: direct=(direct HTTP 403, 1863 B); trafilatura=); https://status.n-able.com/2026/11/16/n-central-2026-4-hf3-release-notes/ (fetch_source: all transports failed for https://status.n-able.com/2026/11/16/n-central-2026-4-hf3-release-notes/: direct=(direct HTTP 403, 1863 B); trafilatura=); https://status.n-able.com/2026/12/14/n-central-2026-4-2-release-notes/ (fetch_source: all transports failed for https://status.n-able.com/2026/12/14/n-central-2026-4-2-release-notes/: direct=(direct HTTP 403, 1863 B); trafilatura=(n); https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39639 (fetch_source: all transports failed for https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39639: direct=); https://www.drupal.org/psa-2026-12-21 (fetch_source: all transports failed for https://www.drupal.org/psa-2026-12-21: direct=(direct HTTP 429, 0 B); trafilatura=(no readable body); jina=(reader proxy); https://www.drupal.org/sa-core-2026-020 (fetch_source: all transports failed for https://www.drupal.org/sa-core-2026-020: direct=(direct HTTP 429, 0 B); trafilatura=(no readable body); jina=(reader pro); … 2 more

# Your mission (S1)

Which vulnerabilities entered *confirmed* in-the-wild exploitation in-window? Which new flaws carry the imminent-exploitation profile (pre-auth RCE on an exposed edge class plus a public PoC plus verified scanning, or mechanics that force the timeline)? A flaw the regular patch cycle handles is a one-line drop. For every scheduled multi-product release in the window (Patch Tuesday, Oracle, SAP, Adobe, Fortinet, Ivanti, Cisco bundles, a CERT's multi-product bundle), which CVEs are exploited, publicly disclosed, or pre-auth network-reachable at CVSS ≥ 9.0? Each returns as an item or with a one-line drop reason, read from the vendor's own structured table (risk matrix, CSAF, update guide: for Microsoft one `msrc triage <YYYY-Mon>` prints every row at this bar, v4.115, and for Oracle one `oracle triage <YYYY-Mon>`, v4.117). Did a vendor or CERT revise an advisory a recent entry cites, or one behind an entry that still marks a CVE no-patch (replaced hotfix, new exploitation status, incomplete fix)? The revision watch at the end of your slice answers it mechanically: every cited advisory that changed since an earlier fire read it, with the lines the publisher added. Each one that moves what a defender does is an `update-of` item. Watchlisted products (the definition's § Organization watchlist duties). Shape: exploitation ground truth first (KEV, EUVD), then advisories and exploit research. Every candidate CVE pivots to the vendor advisory for component, prerequisites, affected and fixed versions, exploitation status with the named cluster, and passages.

# Slice S1 — 50 records (window 26 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row). An item marked `[covered? <term> → <entry>]` names a story that in-window entry carries (its parenthesis: whether the entry cites this publisher, and whether the item is dated after the entry's last update, v4.122): open it only when its title promises a development the entry lacks, which an uncited publisher or a later date makes likely (`coverage_lookup.py check` prints the entry), and when the term is a false match, triage it as new. A mark reading `<CVE> (older entry)` names an entry outside the coverage window that carries the CVE: news on it is most likely a development, an update record on that entry when it clears PD-11.

## advisories-ncsc-nl — NCSC-NL — Security Advisories [essential/active, essential, lookback 26 h, rss, rel A]
url https://advisories.ncsc.nl/rss/advisories
probe: new, 5 unseen in-window item(s)
  - 2026-12-18 NCSC-2026-0593 [1.00] [M/H] Kwetsbaarheid verholpen in Keycloak <https://advisories.ncsc.nl/advisory?id=NCSC-2026-0593>
  - 2026-12-18 NCSC-2026-0592 [1.00] [M/H] Kwetsbaarheid verholpen in Node.js <https://advisories.ncsc.nl/advisory?id=NCSC-2026-0592>
  - 2026-12-18 NCSC-2026-0591 [1.00] [H/H] Kwetsbaarheid verholpen in SonicWall SMA 1000 Series <https://advisories.ncsc.nl/advisory?id=NCSC-2026-0591> [covered? sonicwall sma 1000 → 2026-12-18/cve-2026-152654-sonicwall-sma-1000-management-api (publisher not cited, dated after its last update)]
  - 2026-12-18 NCSC-2026-0590 [1.00] [M/H] Kwetsbaarheden verholpen in VMware Workstation, Fusion en vCenter <https://advisories.ncsc.nl/advisory?id=NCSC-2026-0590> [covered? vcenter → 2026-11-25/vmsa-2026-0011-vcenter-bypass-esx-io-filter-rce (publisher not cited, dated after its last update)]
  - 2026-12-18 NCSC-2026-0589 [1.00] [M/H] Kwetsbaarheid verholpen in Ping Identity PingAM <https://advisories.ncsc.nl/advisory?id=NCSC-2026-0589> [covered? ping identity pingam → 2026-12-18/cve-2026-133146-ping-identity-pingam-a-registered-username (publisher not cited, dated after its last update)]
notes …orking read. | 2026-12-05 v4.67: `extract https://advisories.ncsc.nl/advisory?id=<id>` reads the advisory through its CSAF and caches it under that URL; `ncsc-nl csaf <id>` caches the same text there.

## anssi-fr — ANSSI / CERT-FR [essential/active, essential, lookback 26 h, api, rel A]
url https://www.cert.ssi.gouv.fr/ · feed https://www.cert.ssi.gouv.fr/feed/
probe: new, 3 unseen in-window item(s)
  - 2026-12-18 Vulnérabilité dans le noyau Linux (DirtyWrap) (18 décembre 2026) <https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1746/>
  - 2026-12-18 Vulnérabilité dans Node.js (18 décembre 2026) <https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1745/>
  - 2026-12-18 Vulnérabilité dans Sonicwall Secure Mobile Access 1000 (18 décembre 2026) <https://www.cert.cyber.gouv.fr/alerte/CERTFR-2026-ALE-024/>
notes …record every fire instead of waiting for rotation (40 dated items, newest 2026-12-01). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## bsi-de — BSI Germany — CERT-Bund WID [essential/active, essential, lookback 26 h, rss, rel A]
url https://wid.cert-bund.de/content/public/securityAdvisory/rss · recipe `bsi-rss --hours 48 --feed`, probed as `bsi-rss --hours 48 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 43 unseen in-window item(s)
  - 2026-12-18 [NEU] [hoch] Red Hat Ansible Automation Platform: Schwachstelle ermöglicht Umgehen von Sicherheitsvorkehrungen (WID-SEC-2026-5424) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5424>
  - 2026-12-18 [NEU] [mittel] NeoVIM: Schwachstelle ermöglicht Ausführen von beliebigem Programmcode mit Benutzerrechten (WID-SEC-2026-5423) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5423>
  - 2026-12-18 [NEU] [mittel] OpenTofu: Schwachstelle ermöglicht Offenlegung von Informationen (WID-SEC-2026-5422) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5422>
  - 2026-12-18 [NEU] [hoch] DrayTek Vigor: Mehrere Schwachstellen (WID-SEC-2026-5421) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5421> [covered? draytek → 2026-12-16/cve-2026-151937-draytek-vigor2962-vigor3910-and-vigor3912 (publisher not cited, dated after its last update)]
  - 2026-12-18 [NEU] [mittel] Element Web: Mehrere Schwachstellen (WID-SEC-2026-5420) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5420>
  - 2026-12-18 [NEU] [mittel] Hitachi Virtual Storage Platform One SDS Block: Schwachstelle ermöglicht Umgehen von Sicherheitsvorkehrungen (WID-SEC-2026-5419) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5419>
  - 2026-12-18 [NEU] [hoch] PHP: Mehrere Schwachstellen (WID-SEC-2026-5384) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5384>
  - 2026-12-18 [NEU] [mittel] vim: Mehrere Schwachstellen (WID-SEC-2026-5418) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5418>
  - 2026-12-18 [NEU] [mittel] SuiteCRM: Mehrere Schwachstellen ermöglichen Offenlegung von Informationen (WID-SEC-2026-5417) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5417>
  - 2026-12-18 [NEU] [hoch] Checkmk: Mehrere Schwachstellen (WID-SEC-2026-5416) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5416>
  - 2026-12-18 [NEU] [mittel] Traefik: Mehrere Schwachstellen (WID-SEC-2026-5415) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5415>
  - 2026-12-18 [NEU] [hoch] Portainer: Mehrere Schwachstellen (WID-SEC-2026-5414) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5414>
  - … 31 more: `python3 tools/plan_sweep.py <run-id> --items bsi-de`
notes …ortal URL>` reads a WID-SEC advisory through its CSAF (notes, products, CVEs, references, revision history) and caches it under the portal URL entries cite; `bsi-csaf <id>` caches the same text there.

## cert-eu — CERT-EU [essential/active, essential, lookback 26 h, api, rel A]
url https://cert.europa.eu/publications/security-advisories · feed https://cert.europa.eu/publications/security-advisories-rss
probe: failed — feed unreadable: direct=(upstream HTTP 502); jina returned no items
notes …CERT-EU's advisory series is exclusively vendor-vulnerability bulletins, so the incidents/regulator sweep will structurally never credit this source; it belongs to the vulnerability sweep. | 2026-12-03 (platform review, v4.64): the advisories RSS (the one `cert-eu recent` parses) is the probe feed, so a quiet day costs S1 no call. Its CET stamps read as UTC, an hour late, inside the window margin.

## cert-pl — CERT Polska / NASK [essential/active, essential, lookback 26 h, rss, rel A]
url https://cert.pl/en/news/ · feed https://cert.pl/en/rss.xml
probe: new, 3 unseen in-window item(s)
  - 2026-12-18 Vulnerability in Perfex CRM software <https://cert.pl/en/posts/2026/12/CVE-2026-132058/>
  - 2026-12-18 Vulnerabilities in Sinocare iCan i3 CGM software <https://cert.pl/en/posts/2026/12/CVE-2026-154243/>
  - 2026-12-18 Vulnerabilities in Sibionics GS3 CGM software <https://cert.pl/en/posts/2026/12/CVE-2026-154209/>
notes …cted setup review) | 2026-12-13 2026-12-13 audit: RSS current (items of 2026-12-08 and 2026-12-11, CVE disclosures in niche products); zero window items is the publisher's content, not a recipe fault.

## cisa-advisories — CISA Cybersecurity Advisories [essential/active, essential, lookback 26 h, bridge, rel A]
url https://www.cisa.gov/news-events/cybersecurity-advisories · feed https://www.cisa.gov/cybersecurity-advisories/all.xml · recipe `cisa csaf-recent 10`
probe: new, 1 unseen in-window item(s)
  - 2026-12-18 CISA Adds 10 Known Exploited Vulnerabilities to Catalog <https://www.cisa.gov/news-events/alerts/2026/12/18/cisa-adds-10-known-exploited-vulnerabilities-catalog>
notes …02 it carries the 2026-11-30 agentic-framework alert and the KEV-addition alerts, so no separate alerts feed is needed. The direct read works again, and the probe swept it as quiet in the 13:25Z fire.

## cisa-kev — CISA Known Exploited Vulnerabilities Catalog [essential/active, essential, lookback 26 h, api, rel A]
url https://www.cisa.gov/known-exploited-vulnerabilities-catalog
notes ….08.18 and the four 2026-08-18 additions; the feed path works when every cisa.gov HTML path 403s. | 2026-09-30 (v4.18): KEV stays on `cisa-kev`, which reads in-container with no reader. CLAUDE.md now allows WebFetch on cisa.gov pages that have no structured recipe (news, alerts, directives), so the older 'Do NOT call WebFetch on cisa.gov' line applies to the KEV feed only. (2026-09-30T0634Z-audit)

## enisa-euvd — ENISA EU Vulnerability Database (EUVD) [essential/active, essential, lookback 26 h, api, rel A]
url https://euvd.enisa.europa.eu/ · recipe `enisa-euvd window --hours 48`
notes …ads the window itself with `fetch_source.py enisa-euvd window --hours <window>` (the search API paged, every record at 9.0+ published in the window plus the exploited listing's updates, compact rows) and closes slice.S1.md with it, CVEs already in cves_seen folded. The `recent` listings return eight rows each and are a spot check only. Drill a row through the vendor advisory its record references.

## ncsc-ch-security-hub — NCSC Switzerland — Cyber Security Hub (CSH) / GovCERT.ch [essential/active, essential, lookback 26 h, api, rel A]
url https://security-hub.ncsc.admin.ch/#/dashboard · recipe `ncsc-csh recent 1 --json`, probed as `ncsc-csh recent 60 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 3 unseen in-window item(s)
  - 2026-12-18 [Advisory] Node.js: Critical Memory Corruption in V8 JSON.parse and Potential RCE (CVE-2026-143945) <https://security-hub.ncsc.admin.ch/#/posts/13398>
  - 2026-12-18 [Advisory] ServiceNow AI Platform: Unauthenticated Code Execution (CVE-2026-138442) <https://security-hub.ncsc.admin.ch/#/posts/13397>
  - 2026-12-18 [Advisory] SonicWall SMA 1000: Management API Authentication Bypass (CVE-2026-152654) <https://security-hub.ncsc.admin.ch/#/posts/13396> [covered? CVE-2026-152654 → 2026-12-18/cve-2026-152654-sonicwall-sma-1000-management-api (publisher not cited, dated after its last update)]
notes …nd `--feed` the dashboard listing in feed shape, which the planner probes (a revised post counts from its revision). Cited posts are living pages: the revision watch reads each through its API record.

## ncsc-uk — NCSC UK [essential/active, essential, lookback 26 h, bridge, rel A]
url https://www.ncsc.gov.uk/section/keep-up-to-date/reports-advisories · feed https://www.ncsc.gov.uk/api/1/services/v1/all-rss-feed.xml
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-16

## watchtowr — watchTowr Labs [essential/active, essential, lookback 26 h, rss, rel B]
url https://labs.watchtowr.com/ · feed https://labs.watchtowr.com/rss/
probe: quiet, 0 unseen in-window item(s) — newest item 2026-11-05
notes …`extract` reads it); the labs RSS feed does not carry them, so the feed under-collects. | 2026-12-13 2026-12-13 audit: RSS reads; newest post 2026-11-05, so the publisher was quiet through the window.

## fortinet-psirt — Fortinet FortiGuard PSIRT advisories [essential/active, essential, lookback 26 h, rss, rel A]
url https://fortiguard.fortinet.com/psirt · feed https://filestore.fortinet.com/fortiguard/rss/ir.xml
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-14

## msrc-update-guide — Microsoft Security Response Center, Security Update Guide [essential/active, essential, lookback 26 h, api, rel A]
url https://msrc.microsoft.com/update-guide · recipe `msrc recent 10`, probed as `msrc recent 60 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-17

## paloalto-psirt — Palo Alto Networks Security Advisories [essential/active, essential, lookback 26 h, rss, rel A]
url https://security.paloaltonetworks.com/ · feed https://security.paloaltonetworks.com/rss.xml
probe: new, 3 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items paloalto-psirt` lists them)
  - 2026-12-19 CVE-2026-0339 Idira PAM Self-Hosted - Digital Vault: Improper Authorization (Severity: MEDIUM) <https://security.paloaltonetworks.com/CVE-2026-0339>
  - 2026-12-19 CVE-2026-0332 Idira PAM Self-Hosted: Session Fixation Vulnerability in SAML Login (Severity: MEDIUM) <https://security.paloaltonetworks.com/CVE-2026-0332>
  - 2026-12-19 CVE-2026-0340 Idira PAM Self-Hosted: Authenticated Remote Code Execution (Severity: MEDIUM) <https://security.paloaltonetworks.com/CVE-2026-0340>
notes …28 (S1): https://security.paloaltonetworks.com/json/CVE-<id> returns the advisory as CVE JSON with `exploits`, CVSS 4.0 metrics and a timestamped timeline; extract of the HTML page drops the Timeline.

## aikido-security — Aikido Security (aikido.dev) [standard/active, new, lookback 26 h, rss, rel B]
url https://www.aikido.dev/blog · feed https://www.aikido.dev/blog/rss.xml
probe: new, 2 unseen in-window item(s)
  - 2026-12-18 Security by deception is back. Was it ever gone? <https://www.aikido.dev/blog/deception-technology-history-honeypots>
  - 2026-12-18 What is a honeypot? How AI honeypots trap AI attackers <https://www.aikido.dev/blog/what-is-a-honeypot>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## apple-security — Apple Security Advisories [standard/active, new, lookback 26 h, bridge, rel A]
url https://support.apple.com/en-us/100100 · recipe `enisa-euvd vendor Apple --days 7 --feed`, probed as `enisa-euvd vendor Apple --days 7 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 1 unseen in-window item(s)
  - 2026-12-18 appleple: appleple a-template.js · 1 CVE(s) CVE-2026-150281 · max 5.4 <https://github.com/appleple/a-template.js/security/advisories/GHSA-8rc5-9c93-g86f>
notes …: the health check reads it inside the container (health_cmd), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## censys-blog — Censys Research [standard/active, new, lookback 26 h, rss, rel B]
url https://censys.com/resources/blog/ · feed https://censys.com/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-18 Gophish at Global Scale: Tracing a Multi-Continent Phishing Campaign <https://censys.com/blog/gophish-at-global-scale-tracing-a-multi-continent-phishing-campaign/>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## chrome-releases — Chrome Releases (Security Updates) [standard/active, new, lookback 26 h, rss, rel A]
url https://chromereleases.googleblog.com/ · feed https://feeds.feedburner.com/GoogleChromeReleases · recipe `extract https://chromereleases.googleblog.com/search/label/Stable%20updates`
probe: new, 3 unseen in-window item(s)
  - 2026-12-18 Stable Channel Update for ChromeOS / ChromeOS Flex <https://chromereleases.googleblog.com/2026/12/stable-channel-update-for-chromeos_0949362430.html>
  - 2026-12-18 Chrome Dev for Desktop Update <https://chromereleases.googleblog.com/2026/12/chrome-dev-for-desktop-update_0214075180.html>
  - 2026-12-18 Chrome Dev for Android Update <https://chromereleases.googleblog.com/2026/12/chrome-dev-for-android-update_0422599747.html>
notes …m/2026/11/stable-channel-update-for-desktop.html) reads the full release notes. | 2026-11-23 run (2026-11-23T0355Z-intel): the post feed 302s: use the feedburner feed plus a raw url fetch on the post.

## projectzero — Google Project Zero [standard/active, new, lookback 26 h, rss, rel B]
url https://projectzero.google/ · feed https://projectzero.google/feed.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-18 Concurrency in the Linux IP stack using RSS and IP fragmentation <https://projectzero.google/2026/12/linux-ip-concurrency.html>
notes …ectzero.google/YYYY/MM/<slug>.html` for the body. Cadence is bursty (2026: Jan 14 x2, Jan 26, Jan 30, Feb 12, Feb 26, Mar 5, May 13, Sep 8, Sep 21), so max_staleness_days 125. (2026-09-29T2134Z-audit)

## pwn-ai — PWN.AI (Nigusu Kasahun) [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://pwn.ai/blog/ · recipe `sitemap https://pwn.ai/sitemap.xml --prefix https://pwn.ai/blog/`
probe: new, 7 unseen in-window item(s), 1 already cited, 1 triaged and dropped by an earlier fire (`--items pwn-ai` lists them) — an earlier fire's probe listed every unseen page: each lastmod moved on an old page, a revision or a re-save, so open one only where a revision would matter (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-19 pwnescape <https://pwn.ai/blog/pwnescape> [listed before: its lastmod moved, not a new post]
  - 2026-12-19 kvmescape <https://pwn.ai/blog/kvmescape> [listed before: its lastmod moved, not a new post]
  - 2026-12-19 imagemagick from arbitrary file read to rce in every policy zeroday <https://pwn.ai/blog/imagemagick-from-arbitrary-file-read-to-rce-in-every-policy-zeroday> [listed before: its lastmod moved, not a new post]
  - 2026-12-19 click2shell <https://pwn.ai/blog/click2shell> [listed before: its lastmod moved, not a new post]
  - 2026-12-19 firecracker escape <https://pwn.ai/blog/firecracker-escape> [listed before: its lastmod moved, not a new post]
  - 2026-12-18 chrome escape <https://pwn.ai/blog/chrome-escape> [listed before: its lastmod moved, not a new post]
  - 2026-12-18 select your own origin spoofing chrome s address bar with native ui <https://pwn.ai/blog/select-your-own-origin-spoofing-chrome-s-address-bar-with-native-ui> [listed before: its lastmod moved, not a new post]
notes …e health check reads it inside the container (extract+direct), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## rapid7-research — Rapid7 Research [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.rapid7.com/blog/ · feed https://www.rapid7.com/rss.xml · recipe `url --direct https://www.rapid7.com/blog/rss/`
probe: new, 1 unseen in-window item(s)
  - 2026-12-18 Metasploit Wrapup: NemesIIS, PHP2Shell, and a plugin to use NVIDIA’s garak scanner straight from Metasploit <https://www.rapid7.com/blog/post/pt-metasploit-wrapup-nemesiis-php2shell-nvidia-garak-plugin> [covered? php2shell → 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november (publisher not cited, dated after its last update); nemesiis → 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net (publisher not cited, dated after its last update)]
notes … through it. | 2026-12-01: the CVE-2026-125958 disclosure (2026-11-30) reads with `extract` and is the source of an update record on 2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline.

## sansec-research — Sansec [standard/active, new, lookback 26 h, rss, rel B]
url https://sansec.io/research · feed https://sansec.io/atom.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-18 WebRTC card skimmer targets furniture stores through RenCommerce's CDN <https://sansec.io/research/rencommerce-webrtc-skimmer>
notes …PSB ids). Use rss fetch_method, keep url as the human page. (2026-09-29T2134Z-audit) | 2026-10-16 BlockStrap analysis (2026-10-15) read with `extract` and used as an update to the Adobe October entry.

## snyk-research — Snyk Security Research [standard/active, new, lookback 26 h, rss, rel B]
url https://snyk.io/blog/ · feed https://snyk.io/blog/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-18 We Ran Evo on 1,000+ of Our Own Repos: Our Post-Quantum Answers Got Faster, Cheaper, and More Complete <https://snyk.io/blog/evo-cbom-post-quantum-benchmark/>
notes …2026-09-29: rss_url pinned to https://snyk.io/blog/feed/ (fetch_method is rss but the feed lived only in the notes, so it never reached the research slice). (2026-09-29 operator-directed setup review)

## socket-dev-blog — Socket Security (socket.dev blog) [standard/active, new, lookback 26 h, rss, rel B]
url https://socket.dev/blog · feed https://socket.dev/api/blog/feed.atom
probe: new, 1 unseen in-window item(s)
  - 2026-12-18 Vlad Kachur Show: The Race to Secure AI-Powered Software Development <https://socket.dev/blog/vlad-kachur-securing-ai-development?utm_medium=feed>
notes … (S4): `extract https://socket.dev/blog/litellm-attack-timeline` returns only the first paragraph (852 chars, article body is client-rendered); WebFetch read the full post. Recipe note for the record.

## ibm-support-security-bulletins — IBM Support security bulletins [standard/active, new, lookback 26 h, bridge, rel A]
url https://www.ibm.com/support/pages/security-bulletin-ibm-mq-vulnerable-unauthenticated-remote-code-execution-cve-2026-10747 · recipe `enisa-euvd vendor IBM --days 7 --feed`, probed as `enisa-euvd vendor IBM --days 7 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 12 unseen in-window item(s)
  - 2026-12-19 IBM: IBM Sterling B2B Integrator; IBM Sterling File Gateway · 1 CVE(s) CVE-2026-95677 · max 4.9 <https://www.ibm.com/support/pages/node/7300497>
  - 2026-12-19 IBM: IBM Sterling B2B Integrator; IBM Sterling File Gateway · 1 CVE(s) CVE-2026-95681 · max 7.7 <https://www.ibm.com/support/pages/node/7301129>
  - 2026-12-19 IBM: IBM Sterling File Gateway; IBM Sterling B2B Integrator · 1 CVE(s) CVE-2026-102575 · max 8.7 <https://www.ibm.com/support/pages/node/7300532>
  - 2026-12-19 IBM: IBM Sterling B2B Integrator; IBM Sterling File Gateway · 1 CVE(s) CVE-2026-105462 · max 7.2 <https://www.ibm.com/support/pages/node/7300797>
  - 2026-12-19 IBM: IBM Sterling B2B Integrator; IBM Sterling File Gateway · 1 CVE(s) CVE-2026-115551 · max 5.5 <https://www.ibm.com/support/pages/node/7300795>
  - 2026-12-18 IBM: IBM Financial Transaction Manager · 4 CVE(s) CVE-2026-18088, CVE-2026-18138, CVE-2026-18183, CVE-2026-18939 · max 9.3 <https://www.ibm.com/support/pages/node/7300731>
  - 2026-12-18 IBM: IBM TRIRIGA Application Platform · 1 CVE(s) CVE-2026-107374 · max 8.8 <https://www.ibm.com/support/pages/node/7301238>
  - 2026-12-18 IBM: IBM TRIRIGA Application Platform · 1 CVE(s) CVE-2026-108369 · max 7.5 <https://www.ibm.com/support/pages/node/7301239>
  - 2026-12-18 IBM: IBM TRIRIGA Application Platform · 1 CVE(s) CVE-2026-108370 · max 9.8 <https://www.ibm.com/support/pages/node/7301287>
  - 2026-12-18 IBM: IBM TRIRIGA Application Platform · 1 CVE(s) CVE-2026-120649 · max 6.5 <https://www.ibm.com/support/pages/node/7301240>
  - 2026-12-18 IBM: IBM Netezza Appliance -Cyclops; IBM Netezza Appliance - NPS; IBM Netezza Appliance - CallHome · 9 CVE(s) CVE-2026-128887, CVE-2026-128888, CVE-2026-128889, CVE-2026-128890 and 5 more · max 8.8 <https://www.ibm.com/support/pages/node/7301139>
  - 2026-12-18 IBM: IBM Netezza Appliance - CallHome; IBM Netezza Appliance -Cyclops; IBM Netezza Appliance - NPS · 1 CVE(s) CVE-2026-128891 · max 9.8 <https://www.ibm.com/support/pages/node/7301484>
notes …| 2026-12-07 (platform review, v4.96): health_cmd set so the planner probes this record mechanically, tested live: IBM's EUVD records (28 in the 14 days to 2026-12-07), like the other feedless PSIRTs.

## citrix-netscaler-security-bulletins — Citrix / Cloud Software Group, NetScaler security bulletins and Security Updates blog [standard/active, new, lookback 26 h, rss, rel A]
url https://community.citrix.com/techzone-blogs/110_security-updates/ · feed https://community.citrix.com/rss/3-citrix-tech-zone-blogs.xml/
probe: new, 1 unseen in-window item(s)
  - 2026-12-18 Security update regarding PHP CVEs released on December 17, 2026: NetScaler is not impacted <https://community.citrix.com/techzone-blogs/110_security-updates/security-update-regarding-php-cves-released-on-december-17-2026-netscaler-is-not-impacted-r1674/> [covered? netscaler → 2026-12-12/netscaler-adc-and-gateway-bulletin-ctx697390-four-critical (publisher not cited, dated after its last update); netscaler → 2026-12-11/plume-castle-flashhill-bootkit-on-netscaler-and-coldstart (publisher not cited, dated after its last update)]
notes …ll post text. | 2026-11-13 run: `url --direct https://support.citrix.com/external/article/CTX<id>` returns the server-rendered bulletin; the per-CVE table is only in the jina text of the kbsearch URL.

## cccs-alerts — Canadian Centre for Cyber Security, alerts and advisories feed [standard/active, new, lookback 26 h, rss, rel A]
url https://www.cyber.gc.ca/en/alerts-advisories · feed https://www.cyber.gc.ca/api/cccs/atom/v1/get?feed=alerts_advisories&lang=en
probe: new, 7 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items cccs-alerts` lists them)
  - 2026-12-18 Mitel security advisory (AV26-1227) – Update 2 <https://cyber.gc.ca/en/alerts-advisories/mitel-security-advisory-av26-1227>
  - 2026-12-18 SonicWall security advisory (AV26-1289) <https://cyber.gc.ca/en/alerts-advisories/sonicwall-security-advisory-av26-1289>
  - 2026-12-18 Spring security advisory (AV26-1288) <https://cyber.gc.ca/en/alerts-advisories/spring-security-advisory-av26-1288>
  - 2026-12-18 Google security advisory (AV26-1287) <https://cyber.gc.ca/en/alerts-advisories/google-security-advisory-av26-1287>
  - 2026-12-18 Nodejs security advisory (AV26-1286) <https://cyber.gc.ca/en/alerts-advisories/nodejs-security-advisory-av26-1286>
  - 2026-12-18 ServiceNow security advisory (AV26-1285) <https://cyber.gc.ca/en/alerts-advisories/servicenow-security-advisory-av26-1285>
  - 2026-12-18 Progress security advisory (AV26-1284) <https://cyber.gc.ca/en/alerts-advisories/progress-security-advisory-av26-1284>
notes …raw HTML with the text inside. | 2026-10-09 (2026-10-09T0255Z-intel): promoted candidate to active: cited by published entries from the promotion-due count in the state digest (sources.promotion_due).

## hpe-networking-psirt — HPE Networking (Aruba) Product Security Advisories (CSAF text) [standard/active, new, lookback 26 h, bridge, rel A]
url https://csaf.arubanetworking.hpe.com/2026/hpe_networking_-_hpesbnw05158.txt · recipe `enisa-euvd vendor HPE --days 7 --feed`, probed as `enisa-euvd vendor HPE --days 7 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 1 unseen in-window item(s)
  - 2026-12-18 Hewlett Packard Enterprise (HPE): HPE Integrated Lights-Out; Hewlett Packard Enterprise (HPE) HPE Integrated Lights-Out 7 (iLO 7) · 13 CVE(s) CVE-2026-155706, CVE-2026-155707, CVE-2026-155708, CVE-202 <https://support.hpe.com/hpesc/public/docDisplay?docId=hpesbhf05210en_us&docLocale=en_US>
notes …days, one item per advisory they cite (health_cmd). EUVD carries a CNA's records within hours of the advisory and at any score, where the S1 EUVD window stops at 9.0. Read the advisory the item links.

## connectwise-trust-center — ConnectWise Trust Center [standard/candidate, new, lookback 26 h, bridge, rel A]
url https://www.connectwise.com/company/trust/advisories · feed https://github.com/ConnectWise-Advisories/Disclosures/commits/main.atom · recipe `url --direct https://api.github.com/repos/ConnectWise-Advisories/Disclosures/commits?per_page=15`
probe: new, 2 unseen in-window item(s)
  - 2026-12-19 Add advisory for CVE-2026-155756 <https://github.com/ConnectWise-Advisories/Disclosures/commit/83fc666f5d4a009a92ee30308c8b0d54ec2d3b4c>
  - 2026-12-18 Add advisory for CVE-2026-146652 <https://github.com/ConnectWise-Advisories/Disclosures/commit/b24992614d0cbd22155909198c662118b9818af5>
notes …ery direct transport; `url --direct https://github.com/ConnectWise-Advisories/Disclosures/commits/main.atom` reads with no rate limit and carries the same disclosures (GitHub API 403/429, gh refused).

## veeam-kb-security — Veeam Knowledge Base (security bulletins) [standard/active, new, lookback 26 h, rss, rel A]
url https://www.veeam.com/knowledge-base.html?type=security · feed https://www.veeam.com/services/open/kb/rss-feed
probe: new, 1 unseen in-window item(s)
  - 2026-12-18 Release Information for Veeam KubeVirt Proxy <https://www.veeam.com/kb4880>
notes …f works (`feed https://www.veeam.com/services/open/kb/rss-feed 10` returns dated items) and carries the 'Vulnerabilities Resolved in ...' bulletins among them, so content_scope is set to general-news.

## safedep — SafeDep (open-source supply-chain research) [standard/active, new, lookback 26 h, rss, rel B]
url https://safedep.io/blog · feed https://safedep.io/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-18 CryRaster: A Four-Stage npm Attack That Drops a Windows RAT <https://safedep.io/blog/raster-svg-npm-svg-dropper>
notes … `extract` reads each post. Candidate: promote to active after 3 contributing runs. | 2026-10-30 (2026-10-30T0255Z-intel): promoted to active, cited by published entries from at least 3 distinct runs.

## aws-security-bulletins — AWS Security Bulletins [standard/active, new, lookback 26 h, rss, rel A]
url https://aws.amazon.com/security/security-bulletins/ · feed https://aws.amazon.com/security/security-bulletins/feed/
probe: new, 4 unseen in-window item(s)
  - 2026-12-18 CVE-2026-144287 - Use after free in the TCP listen handler in FreeRTOS-Plus-TCP <https://aws.amazon.com/security/security-bulletins/rss/2026-236-aws/>
  - 2026-12-18 Issue with FreeRTOS-Plus-TCP - TCP, NetBIOS and DHCP packet handling issues (CVE-2026-154233, CVE-2026-154234, CVE-2026-154235) <https://aws.amazon.com/security/security-bulletins/rss/2026-235-aws/>
  - 2026-12-18 Issue with AWS Lambda Deploy GitHub Action - Credential disclosure issues in deployment package creation (CVE-2026-155687, CVE-2026-155688) <https://aws.amazon.com/security/security-bulletins/rss/2026-234-aws/>
  - 2026-12-18 Issue with Deep Java Library (DJL) - Model loading and remote URL loading issues (CVE-2026-155221, CVE-2026-155222) <https://aws.amazon.com/security/security-bulletins/rss/2026-233-aws/>
notes …open items. Candidate: promote to active after 3 contributing runs. | 2026-11-24 intel fire (v4.25): promoted candidate to active: cited by 3 or more distinct runs (state digest sources.promotion_due)

## oss-security — oss-security mailing list (openwall.com) [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.openwall.com/lists/oss-security/ · feed https://seclists.org/rss/oss-sec.rss
probe: new, 11 unseen in-window item(s)
  - 2026-12-19 Re: [Golang] crypto/tls: ECH HRR acceptance state not rolled back on final ServerHello rejection (RFC 9849 §6.1.5 MUST terminate) <https://seclists.org/oss-sec/2026/q4/1253>
  - 2026-12-19 CVE-2026-92292: Net::SSLeay::Handle versions before 2.00 for Perl allow CRLF injection into the proxy CONNECT request via the host name in make_socket <https://seclists.org/oss-sec/2026/q4/1252>
  - 2026-12-19 CVE-2026-140125: Apache Pinot: Row-level security bypass in single-stage GAPFILL on offline and real-time physical tables <https://seclists.org/oss-sec/2026/q4/1251>
  - 2026-12-19 Fwd: [ANN] Prosody 13.0.9 security release <https://seclists.org/oss-sec/2026/q4/1250>
  - 2026-12-19 Fwd: krb5-1.22.5 is released <https://seclists.org/oss-sec/2026/q4/1249>
  - 2026-12-18 [Golang] crypto/tls: ECH HRR acceptance state not rolled back on final ServerHello rejection (RFC 9849 §6.1.5 MUST terminate) <https://seclists.org/oss-sec/2026/q4/1248>
  - 2026-12-18 MediaTek mt_wifi AP driver: WPA2/WPA3 authentication bypasses in GL.iNet's fixed firmware and in MediaTek's own source <https://seclists.org/oss-sec/2026/q4/1247>
  - 2026-12-18 CVE-2026-111799: Apache Druid: Remote code execution by users with read access via MSQ query context <https://seclists.org/oss-sec/2026/q4/1246>
  - 2026-12-18 [vim-security] security advisories for Vim <https://seclists.org/oss-sec/2026/q4/1245>
  - 2026-12-18 WebKitGTK and WPE WebKit Security Advisory WSA-2026-0008 <https://seclists.org/oss-sec/2026/q4/1244>
  - 2026-12-18 CVE-2026-148715: Apache Camel Karavan: Karavan: deactivating or deleting a user does not revoke the user's access <https://seclists.org/oss-sec/2026/q4/1243>
notes … index https://www.openwall.com/lists/oss-security/<YYYY>/<MM>/ reads cleanly with extract and lists every post of the month (from the demoted duplicate openwall-oss-security, 2026-12-02T2049Z-intel).

## picus-security-blog — Picus Security Blog [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.picussecurity.com/resource/blog · recipe `sitemap https://www.picussecurity.com/sitemap.xml --prefix https://www.picussecurity.com/resource/blog/`
probe: new, 4 unseen in-window item(s) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-18 cve 2026 131524 cisco asa and ftd vpn web server rce explained <https://www.picussecurity.com/resource/blog/cve-2026-131524-cisco-asa-and-ftd-vpn-web-server-rce-explained> [covered? CVE-2026-131524 → 2026-12-17/cisco-asa-and-ftd-cve-2026-131524-vpn-web-server-heap (publisher not cited, dated after its last update)]
  - 2026-12-18 critical vulnerabilities in php cve 2026 128988 and cve 2026 151070 <https://www.picussecurity.com/resource/blog/critical-vulnerabilities-in-php-cve-2026-128988-and-cve-2026-151070>
  - 2026-12-18 implement and improve a continuous threat exposure management ctem program <https://www.picussecurity.com/resource/blog/implement-and-improve-a-continuous-threat-exposure-management-ctem-program>
  - 2026-12-18 where does automated pentesting fit in ctem <https://www.picussecurity.com/resource/blog/where-does-automated-pentesting-fit-in-ctem> [listed before: its lastmod moved, not a new post]
notes …urce` lists the posts. | 2026-12-02 (platform review, v4.40): health_cmd is a sitemap scoped to the publication path, so plan_sweep probes this feedless source and source_health reads the same listing

## censys-advisories — Censys (rapid-response advisories) [standard/active, new, lookback 26 h, bridge, rel B]
url https://censys.com/advisory/n-able-n-central/ · recipe `sitemap https://censys.com/advisory-sitemap.xml --prefix https://censys.com/advisory/`
probe: new, 2 unseen in-window item(s) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-18 cve 2026 127227 <https://censys.com/advisory/cve-2026-127227/>
  - 2026-12-18 cve 2026 145717 <https://censys.com/advisory/cve-2026-145717/> [covered? CVE-2026-145717 → 2026-12-10/cve-2026-145717-f5-big-ip-apm-unauthenticated-code-execution (publisher not cited, dated after its last update)] [listed before: its lastmod moved, not a new post]
notes …itemap. | 2026-12-06 health_cmd: the advisory sitemap (184 pages, dated by lastmod) makes the record probeable; the record URL stays one advisory page. Prompted by the 2026-12-06T0355Z-intel retro R5.

## github-blog-git — GitHub Blog (Git security announcements) [standard/active, new, lookback 26 h, bridge, rel A]
url https://github.blog/open-source/git/ · recipe `feed https://github.blog/open-source/git/feed/`
probe: new, 1 unseen in-window item(s)
  - 2026-12-18 Adding custom CodeQL queries to Code Scanning <https://blog.github.com/security/adding-custom-codeql-queries-to-code-scanning/>
notes … distinct runs (state digest promotion_due). | 2026-12-06 health_cmd: the category's WordPress feed reads cleanly and is dated. Prompted by the platform review of 2026-12-06 (unprobed active records).

## cis-msisac-advisories — Center for Internet Security (MS-ISAC) Cybersecurity Advisories [standard/candidate, new, lookback 26 h, rss, rel B]
url https://www.cisecurity.org/advisory · feed https://www.cisecurity.org/feed/advisories
probe: new, 1 unseen in-window item(s)
  - 2026-12-18 Multiple Vulnerabilities in Mitel MiCollab and MiVoice Business Solution Virtual Instance Could Allow for Arbitrary Code Execution <https://www.cisecurity.org/advisory/multiple-vulnerabilities-in-mitel-micollab-and-mivoice-business-solution-virtual-instance-could-allow-for-arbitrary-code-execution_2026-162> [covered? mitel micollab → 2026-12-04/mitel-misa-2026-0015-micollab-and-mivb-svi-vulnerabilities (publisher not cited, dated after its last update); mitel micollab → 2026-11-18/mitel-micollab-misa-2026-0012-awv-unauth-command-injection (publisher not cited, dated after its last update)]
notes …l) and gives a dated cross-vendor release calendar that doubles as a scheduled-release check for S1. An aggregator of vendor advisories, so reliability B and each item traces to the vendor's own page.

## nsm-no — Nasjonal sikkerhetsmyndighet (NSM, Norway) [standard/candidate, new, lookback 26 h, rss, rel A]
url https://nsm.no/aktuelt/ · feed https://nsm.no/rss/alle-oppdateringer-fra-nsm/
probe: new, 1 unseen in-window item(s)
  - 2026-12-18 Vær forberedt på cyberoperasjoner i julen <https://nsm.no/aktuelt/vaer-forberedt-pa-cyberoperasjoner-i-julen>
notes … Norwegian national security authority; its 2026-11-20 post on the Azure API Management exploitation is the primary of a published entry. Feed verified; pages read with extract (Norwegian, translate).

## eye-research — Eye Security Research (blog) [standard/candidate, new, lookback 26 h, rss, rel B]
url https://labs.eye.security/ · feed https://labs.eye.security/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-18 Pull, sleep, commit, repeat: Git-based AI-assisted incident response <https://labs.eye.security/git-ai-incident-response/>
notes …rity Research published the 2026-11-24 GeoServer unauthenticated code-execution disclosure that the store cites; the feed is reachable and reads cleanly with `feed https://labs.eye.security/feed/ 10`.

## anthropic-research — Anthropic (anthropic.com/research), security research and disclosure writeups [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.anthropic.com/research · recipe `sitemap https://www.anthropic.com/sitemap.xml --prefix https://www.anthropic.com/research/`
probe: new, 3 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items anthropic-research` lists them) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-18 2026 05 <https://www.anthropic.com/research/working-papers/2026-05>
  - 2026-12-18 progress on flashprove <https://www.anthropic.com/research/progress-on-flashprove>
  - 2026-12-18 how researchers use claude <https://www.anthropic.com/research/how-researchers-use-claude> [listed before: its lastmod moved, not a new post]
notes …ns) | 2026-12-03 (platform review): the probe reads the site's sitemap under the blog path, slug titles and lastmod dates, so a re-saved old post can show as new (take each post's date from its page).

## jetbrains-teamcity-blog — JetBrains TeamCity blog (blog.jetbrains.com/teamcity) [standard/active, new, lookback 26 h, rss, rel A]
url https://blog.jetbrains.com/teamcity/ · feed https://blog.jetbrains.com/teamcity/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-18 From Build Queue to Production: Monitoring TeamCity With SquaredUp <https://blog.jetbrains.com/teamcity/2026/12/teamcity-squaredup/>
notes …ire), then `extract <link>`. | 2026-12-04 (2026-12-04T0355Z-intel): promoted candidate to active, cited by published entries from 4 distinct runs (latest 2026-12-02T2329Z-intel; sources.promotion_due)

## euvd-exploited-vendor-watch — ENISA EUVD vendor watch (exploited edge, file-transfer, remote-access, webmail, print, identity, collaboration and AI-serving products without a feed) [standard/active, new, lookback 26 h, api, rel A]
url https://euvd.enisa.europa.eu/search · recipe `enisa-euvd vendor Progress Software SolarWinds Roundcube Fortra Juniper Networks Barracuda Networks BeyondTrust Commvault Cleo CrushFTP Gladinet SimpleHelp RARLAB CyberArk Nextcloud Moodle Jenkins PaperCut Ubiquiti SmarterTools geoserver Ping Identity Omnissa ownCloud ONLYOFFICE TrueConf Sangoma FreePBX Hikvision Ahsay Kentico BerriAI langflow --days 7 --feed`, probed as `enisa-euvd vendor Progress Software SolarWinds Roundcube Fortra Juniper Networks Barracuda Networks BeyondTrust Commvault Cleo CrushFTP Gladinet SimpleHelp RARLAB CyberArk Nextcloud Moodle Jenkins PaperCut Ubiquiti SmarterTools geoserver Ping Identity Omnissa ownCloud ONLYOFFICE TrueConf Sangoma FreePBX Hikvision Ahsay Kentico BerriAI langflow --days 7 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 4 unseen in-window item(s)
  - 2026-12-18 Progress Software: Progress Software Telerik UI for ASP.NET Core; Progress Software Telerik UI for ASP.NET MVC · 2 CVE(s) CVE-2026-124706, CVE-2026-124707 · max 5.4 <https://www.telerik.com/aspnet-core-ui/documentation/knowledge-base/kb-security-client-template-xss-cve-2026-124707>
  - 2026-12-18 Progress Software: Progress Software Kendo UI for jQuery · 2 CVE(s) CVE-2026-127271, CVE-2026-141348 · max 5.4 <https://www.telerik.com/kendo-jquery-ui/documentation/knowledge-base/kb-security-odata-query-injection-cve-2026-141348>
  - 2026-12-18 nextcloud: HackerOne Nextcloud Server · 1 CVE(s) CVE-2026-155682 · max 8.6 <https://github.com/nextcloud/server/commit/f3ce964228e31e54b402d2da3ec2eb61bcc19e63>
  - 2026-12-18 Progress Software: Progress Software Flowmon · 9 CVE(s) CVE-2026-115335, CVE-2026-124674, CVE-2026-124675, CVE-2026-124676 and 5 more · max 8.8 <https://community.progress.com/s/article/PAB-CVE-2026-115335>
notes …ne-security-advisories), so the earlier remark that Zoho is covered through manageengine-metal no longer holds. Thirty-three vendors read in 14 s and listed 15 advisories for the 7 days to 2026-12-07.

## acronis-advisory-db — Acronis Security Advisory Database (security-advisory.acronis.com) [standard/candidate, new, lookback 26 h, rss, rel A]
url https://security-advisory.acronis.com/ · feed https://security-advisory.acronis.com/feed
probe: new, 3 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items acronis-advisory-db` lists them)
  - 2026-12-18 [HIGH] CVE-2026-155513 - Local privilege escalation due to missing authorization <https://security-advisory.acronis.com/advisories/SEC-12799>
  - 2026-12-18 Acronis Backup plugin for cPanel & WHM version 1.9.3 HF6 <https://security-advisory.acronis.com/updates/UPD-2612-c862-3fbe> [covered? acronis → 2026-12-04/acronis-backup-plugin-for-cpanel-whm-and-plesk-extension-cve (publisher cited, dated after its last update)]
  - 2026-12-18 [LOW] CVE-2026-155514 - Local information disclosure due to time-of-check to time-of-use race condition <https://security-advisory.acronis.com/advisories/SEC-12800>
notes …shell; only the jina reader renders the text), but the atom feed lists every advisory and update with title, CVE id and date, enough to triage; read the advisory text through jina when a CVE needs it.

## field-effect — Field Effect (security intelligence blog) [standard/active, new, lookback 26 h, rss, rel B]
url https://fieldeffect.com/blog · feed https://fieldeffect.com/blog/rss.xml
probe: new, 2 unseen in-window item(s)
  - 2026-12-18 SonicWall SMA 1000 flaw: Suspected exploitation <https://fieldeffect.com/blog/sonicwall-sma-1000-flaw-suspected-exploitation> [covered? sonicwall sma 1000 → 2026-12-18/cve-2026-152654-sonicwall-sma-1000-management-api (publisher not cited, dated after its last update)]
  - 2026-12-18 Field Effect MDR Earns Cohort-High Score in 2026 MITRE ATT&CK® Evaluations <https://fieldeffect.com/blog/mitre-attck-evaluations-results-2026>
notes …ies from 6 distinct runs (latest 2026-12-15T0355Z-intel; sources.promotion_due) | 2026-12-18 2026-12-18: declared feed /blog/feed 404s; working feed is /blog/rss.xml (items of 2026-12-17 read cleanly)

## calif-codex — Calif / Codex security research (blog.calif.io) [standard/active, rotation, lookback 26 h, bridge, rel B]
url https://calif.io/research · feed https://blog.calif.io/feed · recipe `extract https://calif.io/research`
probe: stale-feed — 2026-10-16
notes …ce.py extract https://calif.io/research` is a clean dated listing and a better recipe than the Substack feed (feed newest 2026-10-16, listing newest 2026-10-29). | 2026-12-16 2026-12-16 (2026-12-16T0355Z-intel): source_health read the Substack feed (newest 2026-10-16) while the research listing carries Java4Shell (2026-11-17) and OEMpocalypse Part 2 (2026-11-26); health_cmd now reads that listing.

## ccb-belgium — Centre for Cybersecurity Belgium (CCB) [standard/active, rotation, lookback 26 h, bridge, rel A]
url https://ccb.belgium.be/advisories
notes …ch exposes /advisories/<slug> hrefs and each warning page then reads with `extract`. | 2026-12-06 extract and url --direct 403 (Akamai), WebFetch 403; `fetch_source.py url <advisories URL>` without --direct (reader fallback) lists /advisories/<slug> hrefs with dates. | 2026-12-18 2026-12-18: working recipe is url https://ccb.belgium.be/advisories without --direct; the --direct transport is blocked

## hivepro-threat-advisories — Hive Pro (threat advisories) [standard/candidate, rotation, lookback 26 h, bridge, rel C]
url https://www.hivepro.com/threat-advisory/
notes …Added 2026-12-16T0355Z-intel: origin of the 2026-12-10 first-hand account of AI-assisted exploitation of vCenter CVE-2026-123903 (SSO directory dump, STS key theft) that the CISA KEV addition of 2026-12-15 corroborated, found only through the S1 ledger. The listing and article pages read cleanly with `extract`; no feed probed.

## horizon3-ai — Horizon3.ai (Attack Research / NodeZero) [standard/active, rotation, lookback 26 h, webfetch, rel B, health webfetch-only: read it with `WebFetch`]
url https://horizon3.ai/attack-research/ · feed https://horizon3.ai/feed/
probe: failed — feed unreadable: direct=(upstream HTTP 403), the reader was not tried (--no-jina)
  the host refuses or stalls this container: read the listing with `WebFetch` (the record's fetch method, outbound-links template), and each post with `extract` first
notes … WebFetch read the attack-research listing: posts of 2026-12-09 and 2026-12-11 (NemesIIS, Cacti H3-2026-0093, Jira CVE-2026-21606, vCenter, Oracle EBS, Drupal), current and on topic; every CVE among them is covered. | 2026-12-14 2026-12-14 (S1): feed still 403; WebFetch of the attack-research listing returns each post's date and href with a truncated excerpt, enough to date posts and spot CVE ids.

## lupovis-blog — Lupovis (blog) [standard/candidate, rotation, lookback 26 h, bridge, rel B]
url https://www.lupovis.io/blog
notes …Added 2026-12-15T0355Z-intel: sensor-based vendor whose post of 2026-12-13 gave the first observed second-implant detail on the Vite dev-server flaw (CVE-2026-140097) ahead of the trade press. No feed found (rss.xml, feed, feed.xml all 404); read the blog index and posts with `fetch_source.py extract <URL>`.

## msrc-blog — Microsoft Security Response Center (MSRC) [standard/active, rotation, lookback 26 h, bridge, rel A]
url https://www.microsoft.com/en-us/msrc/blog
notes …d 0 bytes in a probe when the jina key pool answered HTTP 402; retry after the pool is refilled or read posts with `extract`. | 2026-12-03 (platform review, v4.64): fetch_method webfetch -> bridge: the health check reads it inside the container (extract+direct), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## enisa-euvd window (read by the planner: do not fetch the listings again)
Triage these lines like probe items: drill a record only when its product and mechanics can clear PD-11(b) (exploited, or pre-auth RCE on an exposed edge class with a public PoC and verified scanning, or mechanics that force the timeline, on a product the constituency runs), through the vendor advisory its record references. A CVE already in cves_seen is covered ground: `coverage_lookup.py check` before treating it as new.
critical (9.0+) published 2026-12-18T00:55 to 2026-12-19T03:55 UTC: 71 record(s), 65 with no CVE in cves_seen, 5 of them already triaged by an earlier fire
  - Canonical: 9 records, max 9.9, Canonical LXD · CVE-2026-127164, CVE-2026-153033, CVE-2026-153034, CVE-2026-153047, CVE-2026-153050, CVE-2026-153051, CVE-2026-153053, CVE-2026-153054, CVE-2026-153056 · ref https://github.com/canonical/lxd/security/advisories/GHSA-6vv6-2xcf-pj85 (a vendor batch: read the vendor's own bulletin, not each record)
  - EUVD-2026-161503 CVE-2026-18088 9.3 · IBM Financial Transaction Manager 4.0.7.0; IBM Financial Transaction Manager 4.0.10.0; IBM Financial Transaction Manager 4.0.6.0 ≤4.0.6.0 iFix6 · published 2026-12-18T23:49 · ref https://www.ibm.com/support/pages/node/7300731 · IBM Financial Transaction Manager (FTM) 4.0.6.0 - 4.0.6.0 iFix6, 4.0.7.0, 4.0.8.0, 4.0.9.0, 4.0.10.0, and 4.0.11.0 - 4.0
  - EUVD-2026-161444 CVE-2026-108370 9.8 · IBM TRIRIGA Application Platform 5.0.0 ≤5.0.10 · published 2026-12-18T22:36 · ref https://www.ibm.com/support/pages/node/7301287 · IBM TRIRIGA Application Platform 5.0.0 through 5.0.10 could allow a remote unauthenticated attacker to execute arbitrary
  - EUVD-2026-161391 CVE-2026-128891 9.8 · IBM Netezza Appliance - CallHome 1.0.0.0 ≤1.0.2.7; IBM Netezza Appliance -Cyclops 11.3.0.2 ≤11.3.1.5 Interim Fix 002; IBM Netezza Appliance - NPS 11.3.0.2 ≤11.3.1.5 Interim Fix 002 · published 2026-12-18T20:37 · ref https://www.ibm.com/support/pages/node/7301484 · IBM Netezza Appliance CallHome 1.0.0.0 - 1.0.2.7, NPS 11.3.0.2-IF2 - 11.3.1.5, Cyclops 11.3.0.2-IF2 - 11.3.1.5, and Plat
  - EUVD-2026-161499 CVE-2026-153060 9.9 · Kubernetes cluster-api-provider-azure <1.26.3; Kubernetes cluster-api-provider-azure 1.27.0 <1.27.2; Kubernetes cluster-api-provider-azure 1.28.0 <1.28.2 · published 2026-12-18T23:42 · ref https://github.com/kubernetes-sigs/cluster-api-provider-azure/security/advisories/GHSA-hxf7-fh84-qwmh · A security issue was discovered in Cluster API Provider Azure (CAPZ) where the namespace field of AzureClusterIdentity.s
  - EUVD-2026-161498 CVE-2026-153059 9.6 · Kubernetes cluster-api-provider-azure 1.18.0 <1.26.3; Kubernetes cluster-api-provider-azure 1.27.0 <1.27.2; Kubernetes cluster-api-provider-azure 1.28.0 <1.28.2 · published 2026-12-18T23:42 · ref https://github.com/kubernetes-sigs/cluster-api-provider-azure/security/advisories/GHSA-qwpp-jxj9-mmg2 · A security issue was discovered in Cluster API Provider Azure (CAPZ) versions 1.18.0 and later where setting AzureCluste
  - EUVD-2026-161497 CVE-2026-150035 9.9 · Kubernetes cluster-api-provider-azure 1.27.0 <1.27.2; Kubernetes cluster-api-provider-azure 1.28.0 <1.28.2; Kubernetes cluster-api-provider-azure <1.26.3 · published 2026-12-18T23:42 · ref https://github.com/kubernetes-sigs/cluster-api-provider-azure/security/advisories/GHSA-j8rp-m8w3-6jwm · A security issue was discovered in Cluster API Provider Azure (CAPZ) where AzureClusterIdentity.spec.allowedNamespaces w
  - EUVD-2026-161016 CVE-2026-128897 10.0 · Secomea GateManager 11.9.626463021;0 · published 2026-12-18T13:38 · ref https://www.secomea.com/support/cybersecurity-advisory/ · Server-Side request forgery (SSRF) vulnerability in Secomea GateManager allows Server Side Request Forgery. This issue a
  - EUVD-2026-161011 CVE-2026-110515 9.9 · Secomea GateManager 11.9.626364010;0 · published 2026-12-18T13:30 · ref https://www.secomea.com/support/cybersecurity-advisory/ · Authorization bypass through User-Controlled key vulnerability in Secomea GateManager allows Accessing Functionality Not
  - EUVD-2026-161018 CVE-2026-128899 10.0 · Secomea GateManager 11.9.626463021;0 · published 2026-12-18T13:43 · ref https://www.secomea.com/support/cybersecurity-advisory/ · External control of file name or path vulnerability in Secomea GateManager allows File Manipulation. This issue affects 
  - EUVD-2026-160971 CVE-2026-155594 9.4 · zitadel 4.2.0 <4.20.8 · published 2026-12-18T12:28 · ref https://github.com/zitadel/zitadel/security/advisories/GHSA-qx3g-qf45-rmvq · ZITADEL 4.2.0 before 4.20.8 does not validate that admins[].roles values supplied to the Management API V1 project-creat
  - EUVD-2026-160973 CVE-2026-155592 9.4 · zitadel 4.15.2 <4.22.1 · published 2026-12-18T12:28 · ref https://github.com/zitadel/zitadel/security/advisories/GHSA-5gr8-8wfj-3rhc · ZITADEL from 4.15.2 before 4.22.1 contains an authorization bypass vulnerability that allows organization administrators
  - EUVD-2026-160968 CVE-2026-155597 9.3 · zitadel 4.15.2 <4.20.8 · published 2026-12-18T12:28 · ref https://github.com/zitadel/zitadel/security/advisories/GHSA-68mv-8rxc-2rrr · ZITADEL from 4.15.2 before 4.20.8 contains a privilege escalation vulnerability that allows organization administrators 
  - EUVD-2026-150606 CVE-2026-141691 9.6 · Google Chrome 158.0.8127.107 <158.0.8127.107 · published 2026-12-19T00:31 · ref https://chromereleases.googleblog.com/2026/12/stable-channel-update-for-desktop.html · Use after free in ANGLE in Google Chrome on on Android prior to 158.0.8127.107 allowed a remote attacker to execute arbi
  - EUVD-2026-150560 CVE-2026-141710 9.6 · Google Chrome 158.0.8127.107 <158.0.8127.107 · published 2026-12-19T00:31 · ref https://chromereleases.googleblog.com/2026/12/stable-channel-update-for-desktop.html · Use after free in SurfaceCapture in Google Chrome on on Windows prior to 158.0.8127.107 allowed a remote attacker levera
  - EUVD-2026-161319 CVE-2026-155911 9.3 · LinkPi ENC1 20231130 ≤20260930 · published 2026-12-18T21:02 · ref https://blog.quarkslab.com/linkpi-enc1-youre-live-as-root.html · LinkPi ENC1 builds 20231130 through 20260930 contain a missing authentication vulnerability in /link/relay.php that allo
  - EUVD-2026-161318 CVE-2026-155912 9.3 · LinkPi ENC1 20260731 ≤20260930 · published 2026-12-18T21:02 · ref https://blog.quarkslab.com/linkpi-enc1-youre-live-as-root.html · LinkPi ENC1 firmware builds 20260731 through 20260930 contain an unauthenticated OS command injection vulnerability in t
  - EUVD-2026-160623 CVE-2026-155217 10.0 · Tenda HG9 3.3.0-250113; Tenda HG10 3.3.0-250113 · published 2026-12-18T07:00 · ref https://vuldb.com/vuln/460788 · A security vulnerability has been detected in Tenda HG9 and HG10 3.3.0-250113. This affects the function generic_ate of 
  - EUVD-2026-160633 CVE-2026-155218 9.4 · Tenda HG9 56.1.1.11; Tenda HG10 56.1.1.11 · published 2026-12-18T07:15 · ref https://vuldb.com/vuln/460789 · A vulnerability was detected in Tenda HG9 and HG10 56.1.1.11. This impacts the function formImportOMCIShell of the compo
  - EUVD-2026-160888 CVE-2026-155294 10.0 · Totolink X6000R 9.4.0cu.1640_B20260528 · published 2026-12-18T10:30 · ref https://vuldb.com/vuln/460949 · A weakness has been identified in TOTOLINK X6000R 9.4.0cu.1640_B20260528. This issue affects some unknown processing of 
  - EUVD-2026-160886 CVE-2026-155295 10.0 · Totolink X6000R 9.4.0cu.1640_B20260528 · published 2026-12-18T10:45 · ref https://vuldb.com/vuln/460950 · A security vulnerability has been detected in TOTOLINK X6000R 9.4.0cu.1640_B20260528. Impacted is the function getVpnAcc
  - EUVD-2026-160783 CVE-2026-154903 9.9 · ? · published 2026-12-18T09:37 · ref https://access.redhat.com/security/cve/CVE-2026-133354 · A flaw was found in the Red Hat eBPF Manager Operator (bpfman). When the operator is installed through Operator Lifecycl
  - EUVD-2026-161322 CVE-2026-155908 9.3 · Agenta-AI agenta <0.133.2 · published 2026-12-18T21:02 · ref https://github.com/Agenta-AI/agenta/security/advisories/GHSA-8vcf-qp96-h3cw · Agenta before 0.133.2 contains a use of default credentials vulnerability that allows unauthenticated remote attackers t
  - EUVD-2026-160645 CVE-2026-152319 9.8 · parorrey JSON API User ≤4.1.4 · published 2026-12-18T08:00 · ref https://patchstack.com/database/wordpress/plugin/json-api-user/vulnerability/wordpress-json-api-user-plugin-4-1-4-privilege-escalation-vulnerability?_s_id=cve · Incorrect Privilege Assignment vulnerability in Ali Qureshi JSON API User json-api-user allows Privilege Escalation.This
  - EUVD-2026-161290 CVE-2026-155221 9.3 · deepjavalibrary djl <0.37.0 · published 2026-12-18T19:38 · ref https://github.com/deepjavalibrary/djl/releases/tag/v0.37.0 · Inclusion of functionality from an untrusted source exists in model loading in Amazon Deep Java Library before 0.37.0. T
  - EUVD-2026-160867 CVE-2026-150849 9.8 · andy_moyle Church Admin ≤5.1.16 · published 2026-12-18T11:00 · ref https://patchstack.com/database/wordpress/plugin/church-admin/vulnerability/wordpress-church-admin-plugin-5-1-16-php-object-injection-vulnerability?_s_id=cve · Deserialization of Untrusted Data vulnerability in Andy Moyle Church Admin church-admin allows Object Injection.This iss
  - EUVD-2026-160871 CVE-2026-150940 9.3 · msaari Relevanssi Live Ajax Search ≤2.6 · published 2026-12-18T11:00 · ref https://patchstack.com/database/wordpress/plugin/relevanssi-live-ajax-search/vulnerability/wordpress-relevanssi-live-ajax-search-plugin-2-6-sql-injection-vulnerability?_s_id=cve · Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') vulnerability in Christoph Vielgrad
  - EUVD-2026-161542 CVE-2026-155756 9.8 · ConnectWise R1Soft Server Backup Manager; Continuity Backup All versions prior to 6.18.8 · published 2026-12-19T01:44 · ref https://www.connectwise.com/company/trust/advisories · A condition in the R1Soft Server Backup and Continuity Backup Manager agent authentication process involving predictable
  - EUVD-2026-160923 CVE-2026-138673 9.8 · EticSoft Bilgi Teknolojileri Anonim Şirketi SanalPosPRO PrestaShop Payment Module 10.1.0 <10.1.1 · published 2026-12-18T11:15 · ref https://siberguvenlik.gov.tr/guvenlik-bildirimleri/detay/tr-26-1782 · Missing authentication for critical function vulnerability in EticSoft Bilgi Teknolojileri Anonim Şirketi SanalPosPRO Pr
  - EUVD-2026-161380 CVE-2026-144287 9.2 · aws FreeRTOS-Plus-TCP 4.2.0 ≤4.4.2 · published 2026-12-18T20:34 · ref https://github.com/FreeRTOS/FreeRTOS-Plus-TCP/releases/tag/V4.4.3 · Use after free in the TCP listen handler in Amazon FreeRTOS-Plus-TCP from V4.2.0 before V4.4.3 might allow remote unauth
  - EUVD-2026-160922 CVE-2026-137925 9.4 · Google Cloud Vertex AI <2026-11-09 · published 2026-12-18T11:12 · ref https://docs.cloud.google.com/gemini/platform/machine-learning/security-bulletins#gcp-2026-099 · An Execution with Unnecessary Privileges vulnerability in custom training jobs in Google Cloud Vertex AI prior to 2026-1
  - EUVD-2026-161378 CVE-2026-155706 9.2 · HPE Integrated Lights-Out iLO 7 1.19.00 ≤1.25.02; HPE Integrated Lights-Out iLO 6 1.10 ≤1.79; HPE Integrated Lights-Out iLO 5 1.35 ≤3.22 · published 2026-12-18T20:25 · ref https://support.hpe.com/hpesc/public/docDisplay?docId=hpesbhf05210en_us&docLocale=en_US · A security vulnerability in HPE Integrated Lights-Out 7, Lights-Out 6, and Lights-Out 5, IPMI-over-LAN under certain con
  - EUVD-2026-160662 CVE-2026-152461 10.0 · HustleWP Ultra Addons for Contact Form 7 Pro ≤1.8.25 · published 2026-12-18T08:00 · ref https://patchstack.com/database/wordpress/plugin/ultimate-addons-for-contact-form-7-pro/vulnerability/wordpress-ultra-addons-for-contact-form-7-pro-plugin-1-8-25-arbitrary-file-upload-vulnerability?_s_id=cve · Unrestricted Upload of File with Dangerous Type vulnerability in HustleWP Ultra Addons for Contact Form 7 Pro ultimate-a
  - EUVD-2026-160869 CVE-2026-148728 9.3 · Catch Themes Create ≤3.1.5 · published 2026-12-18T11:00 · ref https://patchstack.com/database/wordpress/plugin/mediavine-create/vulnerability/wordpress-create-plugin-3-1-5-sql-injection-vulnerability?_s_id=cve · Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') vulnerability in John-Michael L'All
  - EUVD-2026-160634 CVE-2026-155219 9.4 · Linksys MX6200 1.0.14; Linksys LN1400 1.0.14; Linksys MBE7000 1.0.14 · published 2026-12-18T07:30 · ref https://vuldb.com/vuln/460790 · A flaw has been found in Linksys LN1400, MBE7000 and MX6200 1.0.14. Affected is the function stopBlinkingNodeLed of the 
  - EUVD-2026-151344 CVE-2026-77039 9.2 · MBS Single-X 1.0.0 <6.0.12; MBS Double-X DALI 1.0.0 <6.0.12; MBS Double-A Profibus 1.0.0 <6.0.12 · published 2026-12-19T00:31 · ref https://www.certvde.com/en/advisories/VDE-2026-095/ · Because the web management interface sets session cookies without the Secure attribute, an unauthenticated remote attack
  - EUVD-2026-160956 CVE-2026-144039 9.8 · Marco van Wieren WPO365 ≤45.5 · published 2026-12-18T12:09 · ref https://patchstack.com/database/wordpress/plugin/wpo365-login/vulnerability/wordpress-wpo365-plugin-45-5-privilege-escalation-vulnerability?_s_id=cve · Incorrect Privilege Assignment vulnerability in Marco van Wieren WPO365 wpo365-login allows Privilege Escalation.This is
  - EUVD-2026-161010 CVE-2026-129697 9.8 · Myddleware 4.2.0 ≤4.3.1 · published 2026-12-18T13:28 · ref https://github.com/sbaresearch/advisories/tree/public/2026/SBA-ADV-20261110-01_Myddleware_Missing_Authentication · Missing authentication for critical function vulnerability in Myddleware allows unauthenticated attackers with network a
  - EUVD-2026-161450 CVE-2026-127465 9.8 · Oracle Corporation OpenGrok 1.15.0 · published 2026-12-18T22:54 · ref https://www.oracle.com/security-alerts/all-oracle-cves-outside-other-oracle-public-documents.html · Vulnerability in the OpenGrok product of Oracle Open Source Projects. The supported version that is affected is 1.15.0. 
  - EUVD-2026-161118 CVE-2026-132058 10.0 · CodeCanyon Perfex CRM <3.4.1 · published 2026-12-18T14:12 · ref https://cert.pl/posts/2026/12/CVE-2026-132058 · Perfex CRM is vulnerable to insecure deserialization of untrusted data at the /admin/authentication/ endpoint. The autol
  - EUVD-2026-160959 CVE-2026-128971 9.3 · TrustLynx SignBox (DMSS) archive-file-system <26.4.0.3 · published 2026-12-18T12:14 · ref https://trustlynx.com/blog/post/archive-service-security-advisory-2026-12 · The archive-file-system microservice of TrustLynx SignBox (DMSS) (Java package ee.digitalmind.dmssarchivefilesystem, art
  - EUVD-2026-160877 CVE-2026-150907 9.3 · WP Travel Engine ≤6.9.2 · published 2026-12-18T11:00 · ref https://patchstack.com/database/wordpress/plugin/wp-travel-engine/vulnerability/wordpress-wp-travel-engine-plugin-6-9-2-sql-injection-vulnerability?_s_id=cve · Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') vulnerability in WP Travel Engine W
  - EUVD-2026-160866 CVE-2026-150834 9.8 · WPZOOM Social Icons Widget & Block by WPZOOM ≤5.0.5 · published 2026-12-18T11:00 · ref https://patchstack.com/database/wordpress/plugin/social-icons-widget-by-wpzoom/vulnerability/wordpress-social-icons-widget-block-by-wpzoom-plugin-5-0-5-php-object-injection-vulnerability?_s_id=cve · Deserialization of Untrusted Data vulnerability in WPZOOM Social Icons Widget & Block by WPZOOM social-icons-widget-by-w
  - EUVD-2026-160639 CVE-2026-152597 9.3 · Woostify Pro <1.9.6 · published 2026-12-18T08:00 · ref https://patchstack.com/database/wordpress/plugin/woostify-pro/vulnerability/wordpress-woostify-pro-plugin-1-9-6-sql-injection-vulnerability?_s_id=cve · Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') vulnerability in Woostify Woostify 
  - EUVD-2026-161412 CVE-2026-152009 9.4 · budibase < 4.0.0 · published 2026-12-18T21:21 · ref https://github.com/Budibase/budibase/security/advisories/GHSA-6wc7-w493-mw5m · Budibase is an open-source low-code platform. In affected versions before 4.0.0, the datasource plugin loader in package
  - EUVD-2026-160939 CVE-2026-149350 9.2 · digital-peak.com DPMedia extension for Joomla 1.0.0-1.22.0 · published 2026-12-18T11:36 · ref https://joomla.digital-peak.com/products/dpmedia · Joomla Extension - digital-peak.com - Remote files stored in the web root with arbitrary extension, leading to code exec
  - EUVD-2026-161100 CVE-2026-155645 9.2 · gggeek phpxmlrpc <4.11.7 · published 2026-12-18T13:10 · ref https://github.com/gggeek/phpxmlrpc/security/advisories/GHSA-6mvh-rhx6-3rpp · phpxmlrpc before 4.11.7 contains a PHP code injection vulnerability in Wrapper::buildWrapMethodSource that allows malici
  - EUVD-2026-161400 CVE-2026-155920 9.3 · ggml-org llama.cpp b12658 ≤b13467 · published 2026-12-18T21:02 · ref https://github.com/ggml-org/llama.cpp/pull/34105 · llama.cpp b12658 through b13467 contains an out-of-bounds read and write vulnerability in deserialize_tensor() that allo
  - EUVD-2026-161507 CVE-2026-155382 9.8 · jo-duchan Tapflow < 0.27.0 · published 2026-12-18T23:59 · ref https://github.com/jo-duchan/tapflow/security/advisories/GHSA-pq37-jfvf-hhhc · Tapflow is a self-hosted platform for streaming iOS and Android simulators. In versions up to and including 0.26.1, the 
  - EUVD-2026-160966 CVE-2026-155599 9.1 · VoidAuth ≤1.19.4 · published 2026-12-18T12:28 · ref https://github.com/voidauth/voidauth/blob/v1.19.4/server/routes/public.ts#L116-L167 · VoidAuth through 1.19.4 contains an authentication bypass vulnerability that allows attackers to skip TOTP multi-factor 
  - EUVD-2026-161447 CVE-2026-86036 10.0 · weechat 4.3.0 < 4.9.4 · published 2026-12-18T22:42 · ref https://github.com/weechat/weechat/security/advisories/GHSA-68ff-gq39-pqjm · WeeChat (Wee Enhanced Environment for Chat) is a free chat client. In versions 4.3.0 through 4.9.3, WeeChat's relay pass
  - EUVD-2026-161117 CVE-2026-155698 9.3 · xwiki-contrib application-blog 9.4 <9.15.10 · published 2026-12-18T14:01 · ref https://github.com/xwiki-contrib/application-blog/security/advisories/GHSA-4pqv-xrv8-ccpf · The Blog Application lets XWiki users create and manage blog posts. It is not bundled with XWiki Standard by default and
  - triaged and dropped by 2026-12-18T0355Z-intel (5, not covered since): CVE-2026-149936 (Tycon Systems TPDIN-SC48-20 V3 (switch board firmware)), CVE-2026-149933 (Tycon Systems TPDIN-SC48-20 V3 (switch board firmware)), CVE-2026-149934 (Tycon Systems TPDIN-SC48-20 V3 (switch board firmware)), CVE-2026-149932 (Tycon Systems TPDIN-SC48-20 V3 (switch board firmware)), CVE-2026-155183 (DrayTek Vigor2960). Re-open one only on a new fact (exploitation, a vendor advisory, a PoC).
exploited listing, updated in the window: 8 record(s)
  - EUVD-2026-159863 CVE-2026-152070 8.8 · Acronis · published 2026-12-17T14:59 · exploited since 2026-12-18 · ref https://security-advisory.acronis.com/advisories/SEC-12765 · Local privilege escalation due to improper authorization in system log collection. The following products are affected: 
  - EUVD-2026-161143 CVE-2026-155117 7.8 · Mitel · published 2026-12-18T15:11 · exploited since 2026-12-02 · ref https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015 · A vulnerability in the NuPoint Unified Messaging (NPM) component of Mitel MiCollab through 10.3 (10.3.0.18) could allow  · in cves_seen since 2026-12-18
  - EUVD-2026-161176 CVE-2026-155112 8.8 · Mitel · published 2026-12-18T15:21 · exploited since 2026-12-02 · ref https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015 · A command injection vulnerability in the Audio, Web and Video Conferencing (AWV) component of Mitel MiCollab through 10. · in cves_seen since 2026-12-18
  - EUVD-2026-161178 CVE-2026-155111 8.1 · Mitel · published 2026-12-18T15:23 · exploited since 2026-12-02 · ref https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015 · A vulnerability in the Audio, Web and Video Conferencing (AWV) component of Mitel MiCollab through 10.3 (10.3.0.18) coul · in cves_seen since 2026-12-18
  - EUVD-2026-159858 CVE-2026-152079 8.8 · Acronis · published 2026-12-17T14:56 · exploited since 2026-12-18 · ref https://security-advisory.acronis.com/advisories/SEC-12778 · Local privilege escalation due to OS command injection vulnerability. The following products are affected: Acronis Backu
  - EUVD-2026-161131 CVE-2026-146868 9.9 · Mitel · published 2026-12-18T15:00 · exploited since 2026-12-02 · ref https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015 · An arbitrary file upload vulnerability in the MiCollab Client Service component of Mitel MiCollab and MiVoice Business S · in cves_seen since 2026-12-18
  - EUVD-2026-161184 CVE-2026-146879 6.5 · Mitel · published 2026-12-18T15:34 · exploited since 2026-12-02 · ref https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015 · A use of hard-coded credentials vulnerability in the Audio, Web and Video Conferencing (AWV) component of Mitel MiCollab · in cves_seen since 2026-12-18
  - EUVD-2026-161181 CVE-2026-146859 7.2 · Mitel · published 2026-12-18T15:29 · exploited since 2026-12-02 · ref https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015 · A command injection vulnerability in the Audio, Web, and Video Conferencing (AWV) component of Mitel MiCollab through 10 · in cves_seen since 2026-12-18
already in cves_seen (6): CVE-2026-146868 (2026-12-18), CVE-2026-146888 (2026-12-18), CVE-2026-155121 (2026-12-18), CVE-2026-155114 (2026-12-18), CVE-2026-155119 (2026-12-18), CVE-2026-155120 (2026-12-18)

# Revised advisories behind covered entries — 33 changed of 297 watched (0 seeded, 4 unreadable, 1 gone, 252 unchanged)

Each page below is cited by the named entry and changed since the fire named read it. The fresh read is in this run's cache: `fetch_source.py --run <run-id> --grep '<term>' cached <URL>` prints its matching passages without a download (for a page shown `read as` a twin, pass the twin URL). Triage each on its added lines first: return an `update-of:<entry-id>` item only when the change moves what a defender does (exploitation status or attribution, a fixed version or its date added or replaced, a product or version moved into or out of the affected list, severity, a workaround withdrawn), after checking the entry does not already carry it, and name the revision as the page prints it. A line marked `!` is the publisher's own revision note, a dated note saying what the revision added or a row moving products or fixes: a clause resting on what it added names that revision and its date, and it is never churn until you have checked every product and version it names against the entry's wording. Navigation, styling and re-dated boilerplate are dropped. Removed lines are counted, never stored (a snapshot keeps line hashes only, so no file holds the old text): compare the added lines with the entry's own wording, and `--grep` the cached page for the rest (`fetch_source.py --run <run-id> --grep '<regex>' cached <URL>`). Record the outcome in one source_ledger row `{ id: revision-watch, attempted: true, in_horizon_items: <changed>, returned: <items>, note: "<host>: <one-word reason>; …" }`.

## https://cert-portal.siemens.com/productcert/html/ssa-045512.html
entries 2026-11-07/cve-2026-111497-brotli-desigo-cc-mitel-openscape-cisco-duo · +7/−0 lines since 2026-12-17T0355Z-intel (2026-12-17)
  + ## Remediations by CVE (from Siemens ProductCERT's CSAF document: the page nests each CVE's mitigations, which the text above flattens)
  + ### CVE-2026-111497 (CVSS 9.8)
  + - mitigation: Temporarily disable Brotli compression and decompression at the application or proxy layer if it is not strictly required. (2 product(s): SICAM PAS CC >= V6.02, SICAM SCC >= V7.01)
  + - no_fix_planned: Currently no fix is planned (2 product(s): SICAM PAS CC >= V6.02, SICAM SCC >= V7.01)
  + - vendor_fix: Update to V36.8.0 or later version (1 product(s): Gridscale X PSS®E < V36.8.0)
  + - vendor_fix: Update to V5.4 or later version (1 product(s): Gridscale X DSA >= V5.3 < V5.4)
  + - vendor_fix: Install the latest .NET security updates via Windows Update. (5 product(s): Integrated PA Suite Tester, SENTRON Powermanager V8, SENTRON Powermanager V9, Desigo CC family V8, Desigo CC family V9)

## https://cert-portal.siemens.com/productcert/html/ssa-135195.html
entries 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · +19/−0 lines since 2026-12-18T0355Z-intel (2026-12-18)
  + ## Remediations by CVE (from Siemens ProductCERT's CSAF document: the page nests each CVE's mitigations, which the text above flattens)
  + ### CVE-2026-105519 (CVSS 8.1)
  + - mitigation: If sensitive application configuration data may have been exposed before the security update was installed, assess the system for potential compromise and rotate potentially disclosed secrets, such as ASP.N
  + - mitigation: If the security update cannot be installed immediately, consider temporarily disabling HTTP/2 and HTTP/3 in HTTP.sys. This may affect applications and services that depend on these protocols. Verify compati
  + - mitigation: If the security update cannot be installed immediately, restrict access to affected IIS web applications to trusted networks and hosts, for example by using a VPN, firewall rules, or IP allowlisting. These 
  + - mitigation: Restrict network access to the IIS web server to trusted networks and hosts only, for example with firewall rules. Do not expose the affected systems directly to the internet. Operate them within a protecte
  + - vendor_fix: Install the latest Windows and .NET security updates via Windows Update. Restrict network access until updates can be applied. (38 product(s): SIMATIC IPC BX-32A / IPC PX-32A, SIMATIC IPC BX-39A / IPC PX-39
  + ### CVE-2026-142748 (CVSS 9.8)
  + … 11 more added lines (read the cached page)

## https://cert-portal.siemens.com/productcert/html/ssa-242944.html
entries 2026-11-07/cve-2026-111497-brotli-desigo-cc-mitel-openscape-cisco-duo · +15/−0 lines since 2026-12-17T0355Z-intel (2026-12-17)
  + ## Remediations by CVE (from Siemens ProductCERT's CSAF document: the page nests each CVE's mitigations, which the text above flattens)
  + ### CVE-2026-111497 (CVSS 9.8)
  + - mitigation: Temporarily disable Brotli compression and decompression at the application or proxy layer if it is not strictly required (11 product(s): COMOS Walkinside, SIMATIC BRAUMAT >= V8.2 Update 1 < V8.2 Update 5, 
  + - mitigation: Temporarily disable Brotli compression and decompression at the application or proxy layer if it is not strictly required. In IIS Manager, select the PCS neo Web Site, open "Request Filtering" > "Rules", cl
  + - no_fix_planned: Currently no fix is planned (1 product(s): SIMATIC Profiling Tool)
  + - none_available: Currently no fix is available (14 product(s): COMOS Walkinside, SIMATIC PCS neo, SIMATIC WinCC Companion, SIMATIC WinCC Runtime Professional, SIMATIC WinCC Unified for Industrial Edge, SIMATIC WinCC Uni
  + - vendor_fix: Update to V2.15.4.1 or later version (1 product(s): User Management Component (UMC) < V2.15.4.1)
  + - vendor_fix: Update to V3.20.17.1 or later version (1 product(s): SIMATIC WinCC OA V3.20 < V3.20.17.1)
  + … 7 more added lines (read the cached page)

## https://cert-portal.siemens.com/productcert/html/ssa-272816.html
entries 2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce · +6/−0 lines since 2026-12-17T0355Z-intel (2026-12-17)
  + ## Remediations by CVE (from Siemens ProductCERT's CSAF document: the page nests each CVE's mitigations, which the text above flattens)
  + ### CVE-2026-114938 (CVSS 8.1)
  + - mitigation: Block direct internet access to IEM Pro / IEM Virtual IEMs should not be directly accessible from the Internet without restrictions. Inbound access should be limited to authorized sources through appropriat
  + - vendor_fix: Update to V1.15.21 or later version (1 product(s): Industrial Edge Management Pro V1 < V1.15.21)
  + - vendor_fix: Update to V2.3.3 or later version (1 product(s): Industrial Edge Management Pro V2 < V2.3.3)
  + - vendor_fix: Update to V3.0.3 or later version (1 product(s): Industrial Edge Management Virtual < V3.0.3)

## https://cert-portal.siemens.com/productcert/html/ssa-443410.html
entries 2026-11-07/cve-2026-111497-brotli-desigo-cc-mitel-openscape-cisco-duo · +13/−0 lines since 2026-12-17T0355Z-intel (2026-12-17)
  + ## Remediations by CVE (from Siemens ProductCERT's CSAF document: the page nests each CVE's mitigations, which the text above flattens)
  + ### CVE-2026-111497 (CVSS 9.8)
  + - mitigation: Uninstall all Management Applications and protect your IEM instance with a Firewall/WAF until a fix is available (1 product(s): Common Configurator (CC on IEM))
  + - none_available: Currently no fix is available (1 product(s): Common Configurator (CC on IEM))
  + - vendor_fix: Update to V1.15.1 or later version (1 product(s): Flow Creator Configurator < V1.15.1)
  + - vendor_fix: Update to V1.24.3 or later version (1 product(s): Cloud Connector Configurator < V1.24.3)
  + - vendor_fix: Update to V1.5.7 or later version (1 product(s): DataXess Configurator < V1.5.7)
  + - vendor_fix: Update to V2.3.10 or later version (1 product(s): Edge OPC UA Server Configurator < V2.3.10)
  + … 5 more added lines (read the cached page)

## https://cert-portal.siemens.com/productcert/html/ssa-678870.html
entries 2026-11-07/cve-2026-111497-brotli-desigo-cc-mitel-openscape-cisco-duo · +6/−0 lines since 2026-12-17T0355Z-intel (2026-12-17)
  + ## Remediations by CVE (from Siemens ProductCERT's CSAF document: the page nests each CVE's mitigations, which the text above flattens)
  + ### CVE-2026-111497 (CVSS 9.8)
  + - mitigation: Disable brotli compression and block brotli compression at the network firewall. (6 product(s): PADS Pro Essentials, PADS Pro Student Edition, PADS Professional, Xpedition Designer, Xpedition Enterprise, Hy
  + - mitigation: For Teamcenter manual mitigation instructions can be found here: https://support.sw.siemens.com/en-US/knowledge-base/PL8869204 (4 product(s): Teamcenter V2412, Teamcenter V2506, Teamcenter V2512, Teamcenter
  + - mitigation: The vulnerability can be mitigated on the IIS Reverse Proxy. Please see https://support.sw.siemens.com/en-US/knowledge-base/PL8869211 (13 product(s): Opcenter Execution Core, Opcenter Execution Discrete, Op
  + - none_available: Currently no fix is available (28 product(s): Opcenter Execution Core, Opcenter Execution Discrete, Opcenter Execution Foundation, Opcenter Execution Pharma, Opcenter Execution Process, Opcenter Intelli

## https://cert-portal.siemens.com/productcert/html/ssa-774070.html
entries 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · +10/−0 lines since 2026-12-17T0355Z-intel (2026-12-17)
  + ## Remediations by CVE (from Siemens ProductCERT's CSAF document: the page nests each CVE's mitigations, which the text above flattens)
  + ### CVE-2026-142748 (CVSS 9.8)
  + - mitigation: If the security update cannot be installed immediately, restrict access to affected IIS web applications to trusted networks and hosts, for example by using a VPN, firewall rules, or IP allowlisting. These 
  + - mitigation: Restrict network access to the IIS web server to trusted networks and hosts only, for example with firewall rules. Do not expose the affected systems directly to the internet. Operate them within a protecte
  + - vendor_fix: Install the latest Windows and .NET security updates via Windows Update. (8 product(s): Desigo CC family V10, Desigo CC family V8, Desigo CC family V9, SENTRON Powermanager V10, SENTRON Powermanager V8, SEN
  + ### CVE-2026-145705 (CVSS 7.5)
  + - mitigation: If sensitive application configuration data may have been exposed before the security update was installed, assess the system for potential compromise and rotate potentially disclosed secrets, such as ASP.N
  + - mitigation: If the security update cannot be installed immediately, consider temporarily disabling HTTP/2 and HTTP/3 in HTTP.sys. This may affect applications and services that depend on these protocols. Verify compati
  + … 2 more added lines (read the cached page)

## https://cert-portal.siemens.com/productcert/html/ssa-810379.html
entries 2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce · +4/−0 lines since 2026-12-18T0355Z-intel (2026-12-18)
  + ## Remediations by CVE (from Siemens ProductCERT's CSAF document: the page nests each CVE's mitigations, which the text above flattens)
  + ### CVE-2026-114938 (CVSS 8.1)
  + - mitigation: Update Java to a version that addresses the vulnerability once available. Until the update can be applied, add the following parameter to the client's JVM startup arguments: -XX:-UseBASE64Intrinsics (9 prod
  + - none_available: Currently no fix is available (9 product(s): Desigo CC Advanced Reporting V8, Desigo CC Advanced Reporting V9, F-FX2061-XL_xx_x (SWING) >= V4.1.0.R, F-FXS2002 Sinteso Works >= V13.0.0.R, F-FXS2009 Sinte

## https://cert-portal.siemens.com/productcert/html/ssa-935812.html
entries 2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws · +10/−0 lines since 2026-12-02T1611Z-intel (2026-12-02)
  + ## Remediations by CVE (from Siemens ProductCERT's CSAF document: the page nests each CVE's mitigations, which the text above flattens)
  + ### CVE-2026-113425 (CVSS 8.1)
  + - none_available: Currently no fix is available (5 product(s): Industrial Edge Cloud Device (IECD), Industrial Edge Virtual Device (IEVD), Industrial Edge Device Kit - arm64, Industrial Edge Device Kit - x86-64, Industri
  + ### CVE-2026-121810 (CVSS 8.1)
  + - mitigation: The following measure can be configured using a Web Application Firewall (WAF) or a reverse proxy: Disable HTTP/3/QUIC on affected services. (5 product(s): Industrial Edge Cloud Device (IECD), Industrial Ed
  + ### CVE-2026-123007 (CVSS 8.1)
  + - mitigation: The following measure can be configured using a Web Application Firewall (WAF) or a reverse proxy: Disable HTTP/2 on affected listeners. (5 product(s): Industrial Edge Cloud Device (IECD), Industrial Edge V
  + ### CVE-2026-123633 (CVSS 8.1)
  + … 2 more added lines (read the cached page)

## https://euvd.enisa.europa.eu/vulnerability/CVE-2026-73570
entries 2026-08-20/cve-2026-73570-zimbra-snmp-command-injection-exploited · +36/−15 lines since 2026-12-18T0355Z-intel (2026-12-18)
  + Updated: 2026-08-24 12:17
  + - [EUVD-2026-58069](https://euvd.enisa.europa.eu/vulnerability/CVE-2026-73570)
  + ### Exploitation Status
  + | EPSS Forecast | **76.62%** | Probability of exploitation in the wild in the next 30 days Exploit Prediction Scoring System from FIRST |
  + | CISA KEV | Added **2026-08-21** | CISA Known Exploited Vulnerabilities Catalog |
  + | EU KEV | Added **2026-08-18** | Reported by: * CNW CERT.PL EU Known Exploited Vulnerabilities |
  + | Honeypot sensors | First seen 2026-08-23 Trend: → STEADY | **-** connections · **-** unique IPs _/ 24h_ 7d avg: **-** · 30d avg: **-** · 90d avg: **-** Exploited vulnerabilities - Anomalies (Shadowserver) |
  + A remote code execution vulnerability exists in Zimbra Collaboration (ZCS) before 10.1.20 when the optional zimbra-snmp package is installed and SNMP notifications are enabled. Due to improper sanitization of untrusted i
  + … 28 more added lines (read the cached page)

## https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-141864
entries 2026-12-05/cve-2026-80325-and-cve-2026-80326-ping-identity-pingidm · +1/−1 lines since 2026-12-18T0355Z-intel (2026-12-18)
  + Assigner: Ping Identity. Published Dec 2, 2026, 8:46:50 PM, updated Dec 18, 2026, 4:55:21 AM.

## https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-141867
entries 2026-12-05/cve-2026-80325-and-cve-2026-80326-ping-identity-pingidm · +1/−1 lines since 2026-12-18T0355Z-intel (2026-12-18)
  + Assigner: Ping Identity. Published Dec 2, 2026, 8:48:10 PM, updated Dec 18, 2026, 4:55:22 AM.

## https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-152097
entries 2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path · +1/−1 lines since 2026-12-18T0355Z-intel (2026-12-18)
  + Assigner: fortinet. Published Dec 9, 2026, 9:58:39 PM, updated Dec 18, 2026, 4:10:43 PM.

## https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-159596
entries 2026-12-18/cve-2026-149344-regular-labs-library-for-joomla-3 · +1/−1 lines since 2026-12-18T0355Z-intel (2026-12-18)
  + Assigner: Joomla. Published Dec 17, 2026, 10:53:50 AM, updated Dec 18, 2026, 11:32:05 AM.

## https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-160005
entries 2026-12-18/cve-2026-133146-ping-identity-pingam-a-registered-username · +2/−2 lines since 2026-12-18T0355Z-intel (2026-12-18)
  + Assigner: Ping Identity. Published Dec 17, 2026, 4:05:59 PM, updated Dec 18, 2026, 5:50:33 PM.
  + An improper validation vulnerability exists within default, unhardened self-hosted platform deployments of PingAM (including deployments where PingIDM is configured for user management, as well as ForgeOps deployments) w

## https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-85431
entries 2026-12-18/cve-2026-86934-claris-filemaker-server-web-publishing-engine · +1/−1 lines since 2026-12-18T0355Z-intel (2026-12-18)
  + EPSS: <n>. Exploited since Dec 16, 2026, 12:00:00 AM.

## https://fortiguard.fortinet.com/psirt/FG-IR-26-280
entries 2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path · +13/−3 lines since 2026-12-17T0355Z-intel (2026-12-17)
  + | Updated Date | Dec 18, 2026 |
  + This vulnerability is currently under active exploitation with the following indicators of compromise:
  + ## Workaround:
  + 2026-12-18: Adding Known exploited
  + | Known Exploited | Yes |
  + IP:
  + 23.165.56.137
  + 45.148.124.127
  + … 5 more added lines (read the cached page)

## https://github.com/advisories/GHSA-7v3v-cq43-xpw8
entries 2026-12-18/cve-2026-133146-ping-identity-pingam-a-registered-username · +4/−1 lines since 2026-12-18T0355Z-intel (2026-12-18)
  + date_modified: "2026-12-18" # the advisory's updated time
  + - Published: 2026-12-17T18:34:40Z · updated 2026-12-18T15:31:32Z
  + - CVSS v3 vector: CVSS:3.1/AV:N/AC:H/PR:N/UI:N/S:U/C:H/I:H/A:H
  + Dec 18, 2026

## https://hol.org/blog/cve-2026-126124-ivanti-itsm-rce
entries 2026-12-13/cve-2026-126124-ivanti-it-service-management-unauthenticated · +9/−6 lines since 2026-12-18T0355Z-intel (2026-12-18)
  + date_modified: "2026-12-19" # JSON-LD dateModified
  + Facts, severity, and your answers — paste it where your team works.
  + One email per material change — KEV listings, patches, exploitation evidence. Never marketing.
  + Triaging as a team? [Track in Console](https://hol.org/security/console?tab=defender&cve=CVE-2026-126124) or use [Guard for teams](https://hol.org/guard/pricing?source_surface=cve_article) to route alerts into the channe
  + Two answers, one honest priority. Guidance, not a scan or guarantee — no account, and your answers never leave this page.
  + ### Incident brief
  + ### Get alerted when this advisory materially changes
  + ## Reviewed security records
  + … 1 more added lines (read the cached page)

## https://previdian.com/CVE-2026-145705
entries 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · +20/−17 lines since 2026-12-18T0355Z-intel (2026-12-18)
  + Updated 19 Dec 2026
  + date_modified: "2026-12-18" # JSON-LD dateModified
  + CVE-2026-145705 exploitation attempts over the last 11 days
  + 1. 10:20 UTC ### KEV confirmed by ENISA Exploitation attempts reported by an external source
  + 2. 21:10 UTC ### Added to CISA KEV Listed in the CISA Known Exploited Vulnerabilities catalog
  + 3. 10:21 UTC ### KEV confirmed by The Hacker News Exploitation attempts reported by an external source
  + 4. 19:21 UTC ### KEV confirmed by Palo Alto Unit42 Exploitation attempts reported by an external source
  + 6. 11:11 UTC ### Observed by Previdian sensors Previdian sensors observed exploitation attempts targeting this vulnerability.
  + … 12 more added lines (read the cached page)

## https://security-tracker.debian.org/tracker/CVE-2026-114938
entries 2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce · +8/−4 lines since 2026-12-18T0355Z-intel (2026-12-18)
  + | | sid | 17.0.22\~5ea-2 | fixed |
  + | | forky | 21.0.13.1+2-1 | fixed |
  + | | sid | 21.0.14\~5ea-1 | fixed |
  + | | sid | 25.0.6\~6ea-1 | fixed |
  + | [openjdk-27](https://security-tracker.debian.org/tracker/source-package/openjdk-27) ([PTS](https://tracker.debian.org/pkg/openjdk-27)) | sid | 27.0.1.1+4+ds1-1 | fixed |
  + | sid | 17.0.22~5ea-2 | fixed |
  + | sid | 21.0.14~5ea-1 | fixed |
  + | sid | 25.0.6~6ea-1 | fixed |

## https://socradar.io/blog/us-government-exploitation-nemesiis-cve-2026-142748/
entries 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · +2/−2 lines since 2026-12-17T0355Z-intel (2026-12-17)
  + The files record access to the web servers themselves, with no sign of lateral movement, Active Directory compromise, [ransomware](https://socradar.io/glossary/ransomware/) or bulk data theft. Three details widen the ris
  + A second public NemesIIS tool, documented in Chinese, was cloned into its own folder and copied into the working directory. From there, the operator built **their own variants**: [WAF](https://socradar.io/glossary/web-ap

## https://trust.barracuda.com/security/cve-2026-151754
entries 2026-12-17/cve-2026-151754-barracuda-email-security-gateway · +21/−6 lines since 2026-12-18T0355Z-intel (2026-12-18)
  ! *Updated December 18, 2026, at 5:00 pm EST: Indicators of compromise (IOCs) have been added.*
  + date_modified: "2026-12-18" # meta article:modified_time
  + Patch BNSF-40690 has been deployed automatically to ESG appliances. Please confirm that the patch has been applied. If the patch was not applied, customers should manually apply it as soon as possible. Guidance on how to
  + Customers who require assistance verifying their firmware version, applying the security patch, or reviewing an appliance for signs of compromise should contact Barracuda Support at [www.barracuda.com/support/contact](ht
  + | 58.241.7.174 | Attacker node (CN) |
  + | 123.203.135.164 | Attacker node (HK) |
  + | 103.40.172.18 | Attacker node (HK) |
  + | 180.158.190.248 | Attacker node (CN) |
  + … 13 more added lines (read the cached page)

## https://wiki.zimbra.com/wiki/Zimbra_Security_Advisories
entries 2026-08-20/cve-2026-73570-zimbra-snmp-command-injection-exploited · +1/−1 lines since 2026-12-18T0355Z-intel (2026-12-18)
  + | | Fixed an authenticated remote code execution (RCE) vulnerability by properly escaping the zimbraSpamSubjectTag attribute during configuration generation. | TBD | TBD | - | 10.1.23 | Anh Nguyen Quang Vũ |

## https://www.arista.com/en/support/advisories-notices/security-advisory/25219-security-advisory-0228
entries 2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce · +3/−4 lines since 2026-12-10T0355Z-intel (2026-12-10)
  + description: This security advisory is in response to the “Java4Shell” vulnerability (CVE-2026-114938), which affects software that uses the base64 decoder running on certain versions of the Java runtime on x86-64 system
  + date_modified: "2026-12-17" # JSON-LD dateModified
  + date_published: "2026-12-17" # JSON-LD datePublished

## https://www.rapid7.com/blog/post/ve-calendar-forgery-and-stored-xss-in-zimbra-part-2
entries 2026-12-02/zimbra-collaboration-suite-rapid7-pocs-for-nine-flaws · +2/−2 lines since 2026-12-18T0355Z-intel (2026-12-18)
  + date_modified: "2026-12-18" # JSON-LD dateModified
  + title: "Untrusted Email to Browser Authority: Calendar Forgery and Stored XSS in Zimbra (Part 2)"

## https://www.rapid7.com/blog/post/ve-zimbra-privilege-escalation-and-email-to-root-part-4
entries 2026-12-04/zimbra-onlyoffice-document-service-cve-2026-93643-and-cve · +2/−2 lines since 2026-12-18T0355Z-intel (2026-12-18)
  + date_modified: "2026-12-18" # JSON-LD dateModified
  + title: "Four Roads to Root: Local Privilege Escalation in Zimbra (Part 4)"

## https://access.redhat.com/hydra/rest/securitydata/cve/CVE-2026-99362.json
entries 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root · +13/−0 lines since 2026-12-18T0355Z-intel (2026-12-18) · no signal words
  + "advisory": "RHSA-2026:115935",
  + "cpe": "cpe:/a:redhat:openshift:4.16::el9",
  + "package": "openshift/ose-rhel-coreos-9:416.94.202612150128-0",
  + "product_name": "Red Hat OpenShift Container Platform 4.16",
  + "release_date": "2026-12-18T00:00:00Z"
  + "advisory": "RHSA-2026:116565",
  + "cpe": "cpe:/a:redhat:openshift:4.17::el9",
  + "package": "openshift/ose-rhel-coreos-9:417.94.202612151625-0",
  + … 5 more added lines (read the cached page)

## https://security.business.xerox.com/wp-content/uploads/2026/12/Xerox-Security-Bulletin-XRX26-023-for-NemesIIS-CVE-2026-142748.pdf
entries 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · +0/−11 lines since 2026-12-18T0355Z-intel (2026-12-18) · no signal words

## https://securitydocs.business.xerox.com/wp-content/uploads/2026/11/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v6.pdf
entries 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november · +0/−11 lines since 2026-12-18T0355Z-intel (2026-12-18) · no signal words

## https://securitydocs.business.xerox.com/wp-content/uploads/2026/11/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v7.pdf
entries 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november · +0/−11 lines since 2026-12-18T0355Z-intel (2026-12-18) · no signal words

## https://www.lupovis.io/blog/vcenter-cve-2026-123903-exploitation-before-kev
entries 2026-11-25/vmsa-2026-0011-vcenter-bypass-esx-io-filter-rce · +1/−1 lines since 2026-12-18T0355Z-intel (2026-12-18) · no signal words
  + [View the Data](https://insights.lupovis.io/threat-led-def)

## https://www.ncsc.gov.ie/pdfs/2612150283_CVE-2026-151937.pdf
entries 2026-12-16/cve-2026-151937-draytek-vigor2962-vigor3910-and-vigor3912 · +0/−11 lines since 2026-12-18T0355Z-intel (2026-12-18) · no signal words

Gone (HTTP 404 or 410: the publisher removed or moved the page, a dead citation the quality audit repoints, so open one only when its entry's fix or exploitation status rests on it alone): https://watchtowr.com/intelligence/php-cve-2026-115560-faq/ (2026-11-20/php-8-5-13-release-fpm-request-smuggling-session-flaws)

Unreadable this fire (the snapshot keeps the last good read; open one by hand only when its entry's exploitation or fix status rests on it): https://cert.europa.eu/publications/security-advisories/2026-022/ (370 characters); https://cert.europa.eu/publications/security-advisories/2026-024 (369 characters); https://security-advisory.acronis.com/advisories/SEC-12645 (script shell); https://security-advisory.acronis.com/updates/UPD-2612-a721-d5bc (script shell)

Re-rendered (almost no line matches the last read: a new layout or reader, re-seeded, not compared; open one by hand only when its entry's fix or exploitation status rests on it): https://psirt.global.sonicwall.com/vuln-detail/SNWLID-2026-0011 (2026-11-05/sonicwall-gms-eol-unauthenticated-file-read-no-fix); https://psirt.global.sonicwall.com/vuln-detail/SNWLID-2026-0019 (2026-11-05/sonicwall-gms-eol-unauthenticated-file-read-no-fix); https://psirt.global.sonicwall.com/vuln-detail/SNWLID-2026-0024 (2026-12-18/cve-2026-152654-sonicwall-sma-1000-management-api); https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/ (2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack); https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/dsa-2023-08-01/ (2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack); https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/dsa-2025-03-01/ (2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack); https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/dsa-2026-12-01/ (2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack)

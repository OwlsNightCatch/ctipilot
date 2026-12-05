# Your mission (S1)

Which vulnerabilities entered *confirmed* in-the-wild exploitation in-window? Which new flaws carry the imminent-exploitation profile (pre-auth, internet-exposed class, public PoC, scanning)? For every scheduled multi-product release in the window (Patch Tuesday, Oracle, SAP, Adobe, Fortinet, Ivanti, Cisco bundles, a CERT's multi-product bundle), which CVEs are exploited, publicly disclosed, or pre-auth network-reachable at CVSS ≥ 9.0? Each returns as an item or with a one-line drop reason, read from the vendor's own structured table (risk matrix, CSAF, update guide). Did a vendor or CERT revise an advisory a recent entry cites (replaced hotfix, new exploitation status, incomplete fix)? The revision watch at the end of your slice answers it mechanically: every cited advisory that changed since an earlier fire read it, with the lines the publisher added. Each one that moves what a defender does is an `update-of` item. Watchlisted products (the definition's § Organization watchlist duties). Shape: exploitation ground truth first (KEV, EUVD), then advisories and exploit research. Every candidate CVE pivots to the vendor advisory for component, prerequisites, affected and fixed versions, exploitation status with the named cluster, and passages.

# Slice S1 — 55 records (window 26 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row).

## advisories-ncsc-nl — NCSC-NL — Security Advisories [essential/active, essential, lookback 26 h, rss, rel A]
url https://advisories.ncsc.nl/rss/advisories
probe: new, 1 unseen in-window item(s)
  - 2026-12-04 NCSC-2026-0531 [1.00] [M/H] Kwetsbaarheden verholpen in Zimbra Collaboration Suite <https://advisories.ncsc.nl/advisory?id=NCSC-2026-0531>
notes … reader credit. | 2026-10-22 (S1): advisories.ncsc.nl/advisory?id=<id> renders only a redirect to the SPA home through `extract`; `ncsc-nl csaf <id>` returns the full advisory and is the working read.

## anssi-fr — ANSSI / CERT-FR [essential/active, essential, lookback 26 h, api, rel A]
url https://www.cert.ssi.gouv.fr/ · feed https://www.cert.ssi.gouv.fr/feed/
probe: new, 12 unseen in-window item(s)
  - 2026-12-04 Multiples vulnérabilités dans le noyau Linux de SUSE (04 décembre 2026) <https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1676/>
  - 2026-12-04 Multiples vulnérabilités dans le noyau Linux de Debian LTS (04 décembre 2026) <https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1679/>
  - 2026-12-04 Multiples vulnérabilités dans Xen (04 décembre 2026) <https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1671/>
  - 2026-12-04 Vulnérabilité dans MongoDB PHP Driver (04 décembre 2026) <https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1670/>
  - 2026-12-04 Multiples vulnérabilités dans les produits IBM (04 décembre 2026) <https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1680/>
  - 2026-12-04 Multiples vulnérabilités dans le noyau Linux de Red Hat (04 décembre 2026) <https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1677/>
  - 2026-12-04 Multiples vulnérabilités dans Synology DSM (04 décembre 2026) <https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1673/>
  - 2026-12-04 Multiples vulnérabilités dans le noyau Linux d'Ubuntu (04 décembre 2026) <https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1678/>
  - 2026-12-04 Multiples vulnérabilités dans Synacor Zimbra Collaboration (04 décembre 2026) <https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1675/>
  - 2026-12-04 Multiples vulnérabilités dans Shibboleth Identity Provider (04 décembre 2026) <https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1669/>
  - 2026-12-04 Multiples vulnérabilités dans SPIP (04 décembre 2026) <https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1672/>
  - 2026-12-04 Vulnérabilité dans Microsoft Azure (04 décembre 2026) <https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1674/>
notes …record every fire instead of waiting for rotation (40 dated items, newest 2026-12-01). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## bsi-de — BSI Germany — CERT-Bund WID [essential/active, essential, lookback 26 h, rss, rel A]
url https://wid.cert-bund.de/content/public/securityAdvisory/rss · recipe `bsi-rss --hours 48 --feed`
probe: new, 31 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items bsi-de` lists them)
  - 2026-12-04 [NEU] [mittel] Red Hat Enterprise Linux (insights-core, dnsmasq, HTTP::Date for Perl, perl-Text-CSV_XS): Mehrere Schwachstellen (WID-SEC-2026-5004) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5004>
  - 2026-12-04 [NEU] [mittel] FreeRDP: Mehrere Schwachstellen (WID-SEC-2026-5000) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5000>
  - 2026-12-04 [NEU] [hoch] Apache OFBiz: Mehrere Schwachstellen (WID-SEC-2026-5014) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5014>
  - 2026-12-04 [NEU] [hoch] OpenTofu: Schwachstelle ermöglicht Umgehen von Sicherheitsvorkehrungen (WID-SEC-2026-5013) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5013>
  - 2026-12-04 [NEU] [mittel] PHPMailer: Mehrere Schwachstellen (WID-SEC-2026-5012) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5012>
  - 2026-12-04 [NEU] [hoch] IBM i: Schwachstelle ermöglicht Ausführen von beliebigem Programmcode mit Administratorrechten (WID-SEC-2026-5011) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5011>
  - 2026-12-04 [NEU] [mittel] Shibboleth Identity Provider OpenID Connect OP plugin: Mehrere Schwachstellen ermöglichen Manipulation von Dateien (WID-SEC-2026-5010) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5010>
  - 2026-12-04 [NEU] [mittel] ffmpeg: Mehrere Schwachstellen ermöglichen Denial of Service (WID-SEC-2026-5009) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5009>
  - 2026-12-04 [NEU] [hoch] Snipe-IT: Mehrere Schwachstellen (WID-SEC-2026-5008) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5008>
  - 2026-12-04 [NEU] [hoch] Xen: Mehrere Schwachstellen (WID-SEC-2026-5007) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5007>
  - 2026-12-04 [NEU] [mittel] QT: Schwachstelle ermöglicht Denial of Service (WID-SEC-2026-5006) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5006>
  - 2026-12-04 [NEU] [mittel] Grafana: Mehrere Schwachstellen (WID-SEC-2026-5005) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5005>
  - … 19 more: `python3 tools/plan_sweep.py <run-id> --items bsi-de`
notes …ours 48 --feed`, which backfills from the portal API (wid.cert-bund.de/content/public/securityAdvisory?sort=published,desc), and the planner probes it. `bsi-rss --hours N` lines backfill the same way.

## cert-eu — CERT-EU [essential/active, essential, lookback 26 h, api, rel A]
url https://cert.europa.eu/publications/security-advisories · feed https://cert.europa.eu/publications/security-advisories-rss
probe: quiet, 0 unseen in-window item(s) — newest item 2026-11-18

## cert-pl — CERT Polska / NASK [essential/active, essential, lookback 26 h, rss, rel A]
url https://cert.pl/en/news/ · feed https://cert.pl/en/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-04 Vulnerability in proCertum SmartSign software <https://cert.pl/en/posts/2026/12/CVE-2026-113585/>
notes … the feed for discovery. | 2026-09-29: fetch_method webfetch -> rss: rss_url is set and the 2026-08-05 note prefers the feed because /en/posts/ returns 403. (2026-09-29 operator-directed setup review)

## cisa-advisories — CISA Cybersecurity Advisories [essential/active, essential, lookback 26 h, bridge, rel A]
url https://www.cisa.gov/news-events/cybersecurity-advisories · feed https://www.cisa.gov/cybersecurity-advisories/all.xml · recipe `cisa csaf-recent 10`
probe: new, 1 unseen in-window item(s)
  - 2026-12-04 CISA Adds Three Known Exploited Vulnerabilities to Catalog <https://www.cisa.gov/news-events/alerts/2026/12/04/cisa-adds-three-known-exploited-vulnerabilities-catalog>
notes …02 it carries the 2026-11-30 agentic-framework alert and the KEV-addition alerts, so no separate alerts feed is needed. The direct read works again, and the probe swept it as quiet in the 13:25Z fire.

## cisa-kev — CISA Known Exploited Vulnerabilities Catalog [essential/active, essential, lookback 26 h, api, rel A]
url https://www.cisa.gov/known-exploited-vulnerabilities-catalog
notes ….08.18 and the four 2026-08-18 additions; the feed path works when every cisa.gov HTML path 403s. | 2026-09-30 (v4.18): KEV stays on `cisa-kev`, which reads in-container with no reader. CLAUDE.md now allows WebFetch on cisa.gov pages that have no structured recipe (news, alerts, directives), so the older 'Do NOT call WebFetch on cisa.gov' line applies to the KEV feed only. (2026-09-30T0634Z-audit)

## enisa-euvd — ENISA EU Vulnerability Database (EUVD) [essential/active, essential, lookback 26 h, api, rel A]
url https://euvd.enisa.europa.eu/ · recipe `enisa-euvd window --hours 48`
notes …ads the window itself with `fetch_source.py enisa-euvd window --hours <window>` (the search API paged, every record at 9.0+ published in the window plus the exploited listing's updates, compact rows) and closes slice.S1.md with it, CVEs already in cves_seen folded. The `recent` listings return eight rows each and are a spot check only. Drill a row through the vendor advisory its record references.

## ncsc-ch-security-hub — NCSC Switzerland — Cyber Security Hub (CSH) / GovCERT.ch [essential/active, essential, lookback 26 h, api, rel A]
url https://security-hub.ncsc.admin.ch/#/dashboard · recipe `ncsc-csh recent 1 --json`
probe: quiet, 0 unseen in-window item(s), 3 already cited — 3 in-window item(s), all already cited or triaged by an earlier fire

## ncsc-uk — NCSC UK [essential/active, essential, lookback 26 h, bridge, rel A]
url https://www.ncsc.gov.uk/section/keep-up-to-date/reports-advisories · feed https://www.ncsc.gov.uk/api/1/services/v1/all-rss-feed.xml
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-03

## watchtowr — watchTowr Labs [essential/active, essential, lookback 26 h, rss, rel B]
url https://labs.watchtowr.com/ · feed https://labs.watchtowr.com/rss/
probe: quiet, 0 unseen in-window item(s) — newest item 2026-11-05

## fortinet-psirt — Fortinet FortiGuard PSIRT advisories [essential/active, essential, lookback 26 h, rss, rel A]
url https://www.fortiguard.com/psirt · feed https://filestore.fortinet.com/fortiguard/rss/ir.xml
probe: quiet, 0 unseen in-window item(s) — newest item 2026-11-20

## msrc-update-guide — Microsoft Security Response Center, Security Update Guide [essential/active, essential, lookback 26 h, api, rel A]
url https://msrc.microsoft.com/update-guide · recipe `msrc recent 10`
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-03

## paloalto-psirt — Palo Alto Networks Security Advisories [essential/active, essential, lookback 26 h, rss, rel A]
url https://security.paloaltonetworks.com/ · feed https://security.paloaltonetworks.com/rss.xml
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-01

## 0patch-blog — ACROS Security / 0patch [standard/active, new, lookback 168 h, rss, rel B]
url https://blog.0patch.com/ · feed https://blog.0patch.com/feeds/posts/default
probe: new, 1 unseen in-window item(s)
  - 2026-12-02 Micropatches released for Microsoft Outlook Spoofing Vulnerability (CVE-2026-124194) <https://0patch.com/blog/micropatches-released-for-microsoft-outlook-spoofing-vulnerability-cve-2026-12419>
notes …e Blogger feed ends 2026-10-21 and blog.0patch.com now serves a JS app at 0patch.com/blog whose post list is not server-rendered; November micropatch posts cannot be listed without a hydrating reader.

## aikido-security — Aikido Security (aikido.dev) [standard/active, new, lookback 26 h, rss, rel B]
url https://www.aikido.dev/blog · feed https://www.aikido.dev/blog/rss.xml
probe: new, 2 unseen in-window item(s)
  - 2026-12-05 What are transitive dependencies and how do you secure them? <https://www.aikido.dev/blog/transitive-dependencies>
  - 2026-12-04 Top software security tools for fintech and payments <https://www.aikido.dev/blog/top-software-security-tools-for-fintech>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## chrome-releases — Chrome Releases (Security Updates) [standard/active, new, lookback 26 h, rss, rel A]
url https://chromereleases.googleblog.com/ · feed https://feeds.feedburner.com/GoogleChromeReleases · recipe `extract https://chromereleases.googleblog.com/search/label/Stable%20updates`
probe: new, 2 unseen in-window item(s)
  - 2026-12-04 Chrome Dev for Desktop Update <https://chromereleases.googleblog.com/2026/12/chrome-dev-for-desktop-update.html>
  - 2026-12-04 Chrome Dev for Android Update <https://chromereleases.googleblog.com/2026/12/chrome-dev-for-android-update.html>
notes …m/2026/11/stable-channel-update-for-desktop.html) reads the full release notes. | 2026-11-23 run (2026-11-23T0355Z-intel): the post feed 302s: use the feedburner feed plus a raw url fetch on the post.

## cisco-psirt — Cisco PSIRT [standard/active, new, lookback 26 h, rss, rel A]
url https://sec.cloudapps.cisco.com/security/center/psirtrss20/CiscoSecurityAdvisory.xml
probe: new, 2 unseen in-window item(s)
  - 2026-12-04 Cisco Informational for Emergency Distrust of eMudhra Root and Intermediate Certificate Authorities <https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-emudhra-info-ScS22A1r?vs_f=Cisco%20Security%20Advisory%26vs_cat=Security%20Intelligence%26vs_type=RSS%26vs_p=Cisco%20Informational%20for%20Emergency%20Distrust%20of%20eMudhra%20Root%20and%20Intermediate%20Certificate%20Authorities%26vs_k=1>
  - 2026-12-04 ClamAV Vulnerabilities Affecting Cisco Products: November 2026 <https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-clamav-multi-e93M3vdA?vs_f=Cisco%20Security%20Advisory%26vs_cat=Security%20Intelligence%26vs_type=RSS%26vs_p=ClamAV%20Vulnerabilities%20Affecting%20Cisco%20Products:%20November%202026%26vs_k=1>
notes …psirtrss20/CiscoSecurityAdvisory.xml 25` returns dated items including Interim revisions; the advisory page reads with extract (prose) and `url --direct` (vulnerable-products table, revision history).

## greynoise — GreyNoise Labs [standard/active, new, lookback 74 h, bridge, rel B]
url https://www.greynoise.io/blog · feed https://www.greynoise.io/blog/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-04 GreyNoise Releases AI Threats Tracker <https://www.greynoise.io/blog/ai-threats-tracker>
notes …record every fire instead of waiting for rotation (60 dated items, newest 2026-11-23). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## hadrian-labs — Hadrian [standard/active, new, lookback 26 h, bridge, rel B]
url https://hadrian.io/blog · recipe `sitemap https://hadrian.io/sitemap.xml --prefix https://hadrian.io/blog/`
probe: new, 4 unseen in-window item(s), 2 triaged and dropped by an earlier fire (`--items hadrian-labs` lists them) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-04 post quantum readiness now in hadrian <https://hadrian.io/blog/post-quantum-readiness-now-in-hadrian>
  - 2026-12-04 hadrian launches hadrian legion putting its hackers and their research in the spotlight <https://hadrian.io/blog/hadrian-launches-hadrian-legion-putting-its-hackers-and-their-research-in-the-spotlight>
  - 2026-12-04 state attackers ai speed response time 2027 <https://hadrian.io/blog/state-attackers-ai-speed-response-time-2027>
  - 2026-12-04 top 5 hacker predictions for 2025 <https://hadrian.io/blog/top-5-hacker-predictions-for-2025>
notes …nt. | 2026-12-03 (platform review): the probe reads the site's sitemap under the blog path, slug titles and lastmod dates, so a re-saved old post can show as new (take each post's date from its page).

## infoguard-labs — InfoGuard Labs (Switzerland) [standard/active, new, lookback 59 h, rss, rel B]
url https://labs.infoguard.ch/ · feed https://labs.infoguard.ch/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-02 AI Ate My Autoruns <https://labs.infoguard.ch/posts/ai_ate_my_autoruns/>
notes …28, 61 d against the 60 d default); the blog has not moved, its listing shows eight posts at gaps of 6 to 53 days (2026-04-09 to 2026-09-28), so max_staleness_days is set to 110 for a low-cadence lab.

## mozilla-mfsa — Mozilla Foundation Security Advisories [standard/active, new, lookback 66 h, bridge, rel A]
url https://www.mozilla.org/en-US/security/advisories/ · feed https://github.com/mozilla/foundation-security-advisories/commits/main/announce.atom
probe: new, 1 unseen in-window item(s)
  - 2026-12-04 Update advisory YML files <https://github.com/mozilla/foundation-security-advisories/commit/94f248313972a91fbbaf95a1cbf0d86c6ccca87a>
notes …s_url is the advisory repository's commit feed, whose titles carry no security vocabulary, so the health check judges the advisory listing (extract reads it); the planner still probes the commit feed.

## mysites-guru — mySites.guru (Joomla/WordPress fleet security) [standard/active, new, lookback 26 h, rss, rel B]
url https://mysites.guru/blog/ · feed https://mysites.guru/rss.xml
probe: new, 2 unseen in-window item(s)
  - 2026-12-04 Solidres Feedback 2.2.2 fixes a SQL injection in guest reviews <https://mysites.guru/blog/solidres-feedback-2-2-2-security-release/>
  - 2026-12-04 Every Joomla Upgrade Now Cleans Up After Itself <https://mysites.guru/blog/clean-up-after-every-joomla-upgrade/>
notes …udits (2026-07-26, 08-02, 08-24) recovered a miss from this stream. `https://mysites.guru/rss.xml` returns HTTP 200 with dated items over direct transport (verified 2026-08-24). Do NOT re-pin to jina.

## onapsis — Onapsis Research Labs [standard/active, new, lookback 64 h, rss, rel B]
url https://onapsis.com/blog · feed https://onapsis.com/feed/
probe: new, 2 unseen in-window item(s)
  - 2026-12-04 Onapsis Agentic Gateway <https://onapsis.com/resources/solution-briefs/onapsis-agentic-gateway/>
  - 2026-12-04 Beyond the AI Efficiency Promise: The Real Cost of LLM-Based Code Security Scans <https://onapsis.com/resources/white-papers/real-cost-of-llm-based-code-security-scans/>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## pwn-ai — PWN.AI (Nigusu Kasahun) [standard/candidate, new, lookback 54 h, bridge, rel B]
url https://pwn.ai/blog/ · recipe `sitemap https://pwn.ai/sitemap.xml --prefix https://pwn.ai/blog/`
probe: new, 9 unseen in-window item(s), 1 already cited (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-05 cve 2025 54322 zeroday unauthenticated root rce affecting 70 000 hosts <https://pwn.ai/blog/cve-2025-54322-zeroday-unauthenticated-root-rce-affecting-70-000-hosts>
  - 2026-12-05 pwnescape <https://pwn.ai/blog/pwnescape>
  - 2026-12-05 kvmescape <https://pwn.ai/blog/kvmescape>
  - 2026-12-05 click2shell <https://pwn.ai/blog/click2shell>
  - 2026-12-05 imagemagick from arbitrary file read to rce in every policy zeroday <https://pwn.ai/blog/imagemagick-from-arbitrary-file-read-to-rce-in-every-policy-zeroday>
  - 2026-12-05 firecracker escape <https://pwn.ai/blog/firecracker-escape>
  - 2026-12-04 chrome escape <https://pwn.ai/blog/chrome-escape>
  - 2026-12-04 select your own origin spoofing chrome s address bar with native ui <https://pwn.ai/blog/select-your-own-origin-spoofing-chrome-s-address-bar-with-native-ui>
  - 2026-12-04 the search for agi through security and novelity <https://pwn.ai/blog/the-search-for-agi-through-security-and-novelity>
notes …e health check reads it inside the container (extract+direct), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## rapid7-research — Rapid7 Research [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.rapid7.com/blog/ · feed https://www.rapid7.com/rss.xml · recipe `url --direct https://www.rapid7.com/blog/rss/`
probe: new, 1 unseen in-window item(s)
  - 2026-12-04 Cisco, Atlassian, and Zimbra ETR coverage in a 15-module release <https://www.rapid7.com/blog/post/pt-cisco-atlassian-and-zimbra-etr-coverage-in-a-15-module-release>
notes … through it. | 2026-12-01: the CVE-2026-125958 disclosure (2026-11-30) reads with `extract` and is the source of an update record on 2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline.

## snyk-research — Snyk Security Research [standard/active, new, lookback 54 h, rss, rel B]
url https://snyk.io/blog/ · feed https://snyk.io/blog/feed/
probe: new, 2 unseen in-window item(s)
  - 2026-12-04 NSA Advises Inventorying Your Cryptography First: Here's How to Start Today <https://snyk.io/blog/nsa-post-quantum-cryptography-inventory-cbom/>
  - 2026-12-02 CISA Just Warned About Agentic Offensive Frameworks: Here's What It Takes To Run One Safely <https://snyk.io/blog/agentic-offensive-frameworks-ai-pentester-safety/>
notes …2026-09-29: rss_url pinned to https://snyk.io/blog/feed/ (fetch_method is rss but the feed lived only in the notes, so it never reached the research slice). (2026-09-29 operator-directed setup review)

## socket-dev-blog — Socket Security (socket.dev blog) [standard/active, new, lookback 26 h, rss, rel B]
url https://socket.dev/blog · feed https://socket.dev/api/blog/feed.atom
probe: new, 1 unseen in-window item(s)
  - 2026-12-04 Socket Zero Introduces Automated Remediation PRs <https://socket.dev/blog/automated-remediation-prs?utm_medium=feed>
notes … (S4): `extract https://socket.dev/blog/litellm-attack-timeline` returns only the first paragraph (852 chars, article body is client-rendered); WebFetch read the full post. Recipe note for the record.

## sonatype — Sonatype (Software Supply Chain Research) [standard/active, new, lookback 66 h, rss, rel B]
url https://www.sonatype.com/blog · feed https://www.sonatype.com/blog/rss.xml
probe: new, 2 unseen in-window item(s)
  - 2026-12-04 AI, Cryptography, and the Post-Quantum Transition <https://www.sonatype.com/blog/ai-cryptography-and-the-post-quantum-transition>
  - 2026-12-02 Federal Zero Trust: Put Repositories on the Diagram <https://www.sonatype.com/blog/federal-zero-trust-put-repositories-on-the-diagram>
notes … rss_url pinned to https://www.sonatype.com/blog/rss.xml (fetch_method is rss but the feed lived only in the notes, so it never reached the research slice). (2026-09-29 operator-directed setup review)

## vulncheck — VulnCheck [standard/active, new, lookback 59 h, rss, rel B]
url https://www.vulncheck.com/blog · feed https://www.vulncheck.com/feed/blog/atom.xml
probe: new, 2 unseen in-window item(s)
  - 2026-12-04 OpenEMR Electronic Health Record Platform Under Siege <https://www.vulncheck.com/blog/openemr-under-siege>
  - 2026-12-02 Anthropic Post-Quantum Cryptography Breakthrough <https://www.vulncheck.com/blog/anthropic-post-quantum-cryptography-breakthrough>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## citrix-netscaler-security-bulletins — Citrix / Cloud Software Group, NetScaler security bulletins and Security Updates blog [standard/active, new, lookback 26 h, rss, rel A]
url https://community.citrix.com/techzone-blogs/110_security-updates/ · feed https://community.citrix.com/rss/3-citrix-tech-zone-blogs.xml/
probe: new, 1 unseen in-window item(s)
  - 2026-12-04 Post-quantum cryptography: Citrix is ready, and we are here to help <https://community.citrix.com/techzone-blogs/platform-services/post-quantum-cryptography-citrix-is-ready-and-we-are-here-to-help-r1667/>
notes …ll post text. | 2026-11-13 run: `url --direct https://support.citrix.com/external/article/CTX<id>` returns the server-rendered bulletin; the per-CVE table is only in the jina text of the kbsearch URL.

## bishopfox-blog — Bishop Fox [standard/active, new, lookback 26 h, rss, rel B]
url https://bishopfox.com/blog · feed https://bishopfox.com/feeds/blog.rss
probe: new, 1 unseen in-window item(s)
  - 2026-12-04 Fund, Fix, Kill in 2027 <https://bishopfox.com/blog/fund-fix-kill-in-2027>
notes … `extract <link>`; /feed/rss returns 404. Promote to active after 3 contributing runs. | 2026-10-20 (2026-10-20T0256Z-intel): promoted candidate -> active, sources.promotion_due (3 contributing runs).

## patchstack — Patchstack (WordPress vulnerability research and exploitation telemetry) [standard/active, new, lookback 61 h, rss, rel B]
url https://patchstack.com/articles/ · feed https://patchstack.com/feed/
probe: new, 2 unseen in-window item(s)
  - 2026-12-04 Beyond WordPress: Patchstack Bug Bounty Program Expands to JavaScript / npm <https://patchstack.com/articles/beyond-wordpress-patchstack-bug-bounty-program-expands-to-javascript-npm/>
  - 2026-12-02 Bring a friend, get up to $50: the new Patchstack referral program <https://patchstack.com/articles/patchstack-referral-program-intro/>
notes …leanly. | 2026-11-29 intel run: the article of 2026-11-27 on WP Rocket CVE-2026-125812 (exploitation observed by Patchstack telemetry) was the primary of a published entry; `extract` reads it cleanly.

## cccs-alerts — Canadian Centre for Cyber Security, alerts and advisories feed [standard/active, new, lookback 26 h, rss, rel A]
url https://www.cyber.gc.ca/en/alerts-advisories · feed https://www.cyber.gc.ca/api/cccs/atom/v1/get?feed=alerts_advisories&lang=en
probe: new, 3 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items cccs-alerts` lists them)
  - 2026-12-04 Microsoft security advisory (AV26-1232) <https://cyber.gc.ca/en/alerts-advisories/microsoft-security-advisory-av26-1232>
  - 2026-12-04 Google security advisory (AV26-1231) <https://cyber.gc.ca/en/alerts-advisories/google-security-advisory-av26-1231>
  - 2026-12-04 Acronis security advisory (AV26-1230) <https://cyber.gc.ca/en/alerts-advisories/acronis-security-advisory-av26-1230>
notes …raw HTML with the text inside. | 2026-10-09 (2026-10-09T0255Z-intel): promoted candidate to active: cited by published entries from the promotion-due count in the state digest (sources.promotion_due).

## nextjs-blog — Next.js (Vercel) blog and security updates [standard/candidate, new, lookback 59 h, rss, rel A]
url https://nextjs.org/blog · feed https://nextjs.org/feed.xml
probe: new, 2 unseen in-window item(s)
  - 2026-12-02 Native Languages in Next.js <https://nextjs.org/blog/native-languages-in-nextjs>
  - 2026-12-02 Next.js 16.5 <https://nextjs.org/blog/next-16-5>
notes …-10-19 intel run (main): product blog whose feed is legitimately mostly non-security (the health check saw two security terms); only the security-update posts matter, so `content_scope: general-news`.

## nodejs-security-releases — Node.js project security releases (nodejs.org vulnerability blog) [standard/candidate, new, lookback 66 h, rss, rel A]
url https://nodejs.org/en/blog/vulnerability/ · feed https://nodejs.org/en/feed/vulnerability.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-02 Wednesday, December 9, 2026 Security Releases <https://nodejs.org/en/blog/vulnerability/december-2026-security-releases>
notes …etch_source.py feed` (dated items back to 2026-03-24) and the 2026-10-21 release carried CVE-2026-111497 (Node2Shell), which no source in the pipeline surfaced until NCSC-NL relayed it two days later.

## veeam-kb-security — Veeam Knowledge Base (security bulletins) [standard/active, new, lookback 26 h, rss, rel A]
url https://www.veeam.com/knowledge-base.html?type=security · feed https://www.veeam.com/services/open/kb/rss-feed
probe: new, 2 unseen in-window item(s)
  - 2026-12-04 Support Statement — Upcoming Retention Policy Changes for Veeam Data Cloud for Salesforce <https://www.veeam.com/kb4980>
  - 2026-12-04 Shared Server Compatibility of Veeam Backup for Microsoft 365 and Veeam Backup & Replication <https://www.veeam.com/kb4325>
notes …f works (`feed https://www.veeam.com/services/open/kb/rss-feed 10` returns dated items) and carries the 'Vulnerabilities Resolved in ...' bulletins among them, so content_scope is set to general-news.

## safedep — SafeDep (open-source supply-chain research) [standard/active, new, lookback 66 h, rss, rel B]
url https://safedep.io/blog · feed https://safedep.io/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-04 Fake Telegram CVE Exploit Installs Epsilon Stealer <https://safedep.io/blog/pyparserdecode-fake-telegram-cve-epsilon-stealer>
notes … `extract` reads each post. Candidate: promote to active after 3 contributing runs. | 2026-10-30 (2026-10-30T0255Z-intel): promoted to active, cited by published entries from at least 3 distinct runs.

## oss-security — oss-security mailing list (openwall.com) [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.openwall.com/lists/oss-security/ · feed https://seclists.org/rss/oss-sec.rss
probe: new, 13 unseen in-window item(s)
  - 2026-12-05 XZ Utils 5.8.5 released with security fixes <https://seclists.org/oss-sec/2026/q4/1019>
  - 2026-12-04 CVE-2026-48963: Apache Solr: Rule-Based Authorization 'READ' permission gives unexpected access <https://seclists.org/oss-sec/2026/q4/1018>
  - 2026-12-04 CVE-2026-130019: Apache Polaris: Improper verification of table metadata <https://seclists.org/oss-sec/2026/q4/1017>
  - 2026-12-04 CVE-2026-130017: Apache Polaris: Improper validation of file paths in cleanup operations <https://seclists.org/oss-sec/2026/q4/1016>
  - 2026-12-04 CVE-2026-130015: Apache Polaris: Incorrect authorization in location overlap validation <https://seclists.org/oss-sec/2026/q4/1015>
  - 2026-12-04 CVE-2026-129974: Apache Polaris: Incorrect authorization in table rename operation <https://seclists.org/oss-sec/2026/q4/1014>
  - 2026-12-04 CVE-2026-129962: Apache Polaris: Incorrect validation in handling of catalog allowed locations <https://seclists.org/oss-sec/2026/q4/1013>
  - 2026-12-04 CVE-2026-129921: Apache Polaris: Incorrect authorization in location-overlap validation <https://seclists.org/oss-sec/2026/q4/1012>
  - 2026-12-04 Re: Vast.ai: 276-entry assessment, 17 Critical returned as P4 or Duplicate, no fix confirmed on day 46 <https://seclists.org/oss-sec/2026/q4/1011>
  - 2026-12-04 Vast.ai: 276-entry assessment, 17 Critical returned as P4 or Duplicate, no fix confirmed on day 46 <https://seclists.org/oss-sec/2026/q4/1010>
  - 2026-12-04 Re: Sun RPC cross-request information disclosure due to stale buffer read <https://seclists.org/oss-sec/2026/q4/1009>
  - 2026-12-04 CVE-2026-55109: Apache Ozone: Missing Authorization on some Ozone Recon endpoints <https://seclists.org/oss-sec/2026/q4/1008>
  - … 1 more: `python3 tools/plan_sweep.py <run-id> --items oss-security`
notes … index https://www.openwall.com/lists/oss-security/<YYYY>/<MM>/ reads cleanly with extract and lists every post of the month (from the demoted duplicate openwall-oss-security, 2026-12-02T2049Z-intel).

## picus-security-blog — Picus Security Blog [standard/candidate, new, lookback 57 h, bridge, rel B]
url https://www.picussecurity.com/resource/blog · recipe `sitemap https://www.picussecurity.com/sitemap.xml --prefix https://www.picussecurity.com/resource/blog/`
probe: new, 2 unseen in-window item(s) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-04 picus named a leader in exposure management and breach and attack simulation in g2s winter 2027 reports <https://www.picussecurity.com/resource/blog/picus-named-a-leader-in-exposure-management-and-breach-and-attack-simulation-in-g2s-winter-2027-reports>
  - 2026-12-02 cvss is officially dead what cisas bod 26 04 means for everyone <https://www.picussecurity.com/resource/blog/cvss-is-officially-dead-what-cisas-bod-26-04-means-for-everyone>
notes …urce` lists the posts. | 2026-12-02 (platform review, v4.40): health_cmd is a sitemap scoped to the publication path, so plan_sweep probes this feedless source and source_health reads the same listing

## huntback — Huntback (decoy and honeypot telemetry) [standard/active, new, lookback 62 h, bridge, rel B]
url https://huntback.io/blog · feed https://huntback.io/blog/feed.xml
probe: new, 3 unseen in-window item(s)
  - 2026-12-04 A botnet had a vBulletin2Shell scanner in three days. Its first sweep tested 21,114 servers and found no forums <https://huntback.io/blog/vbulletin2shell-cve-2026-137330-botnet-census-scanner>
  - 2026-12-04 13,231 mail servers queued: inside a botnet's Zimbra module for CVE-2026-73570 <https://huntback.io/blog/zimbra-cve-2026-73570-botnet-kit-13231-mail-servers>
  - 2026-12-04 4EverAble2Shell three weeks on: who came after the first miner <https://huntback.io/blog/ncentral-4everable2shell-three-weeks-on>
notes …record every fire instead of waiting for rotation (30 dated items, newest 2026-11-24). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## ubuntu-usn — Ubuntu Security Notices (Canonical) [standard/active, new, lookback 26 h, rss, rel A]
url https://ubuntu.com/security/notices · feed https://ubuntu.com/security/notices/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-04 USN-9527-1: rsyslog vulnerabilities <https://ubuntu.com/security/notices/USN-9527-1>
notes …y/CVE-<id> lists fixed builds per release and reads with `extract`. | 2026-11-24 intel fire (v4.25): promoted candidate to active: cited by 3 or more distinct runs (state digest sources.promotion_due)

## advisory-splunk — Splunk Security Advisories [standard/active, new, lookback 54 h, bridge, rel A]
url https://advisory.splunk.com/ · feed https://advisory.splunk.com/feed
probe: new, 1 unseen in-window item(s)
  - 2026-12-02 SVD-2026-1201: Vulnerability in Ruby (CVE-2026-132825) on Splunk Products - December 2026 <https://advisory.splunk.com/advisories/SVD-2026-1201>
notes …record every fire instead of waiting for rotation (30 dated items, newest 2026-11-20). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## debian-security-tracker — Debian Security Tracker [standard/active, new, lookback 26 h, bridge, rel A]
url https://security-tracker.debian.org/tracker/ · feed https://www.debian.org/security/dsa · recipe `extract https://security-tracker.debian.org/tracker/CVE-2026-99362`
probe: new, 2 unseen in-window item(s)
  - 2026-12-04 DSA-6683-1 rtpengine - security update <https://lists.debian.org/debian-security-announce/2026/msg00605.html>
  - 2026-12-04 DSA-6682-1 openssl - security update <https://lists.debian.org/debian-security-announce/2026/msg00604.html>
notes … per-CVE pages before the record existed. | 2026-12-03 (platform review): the DSA RDF feed lists every Debian security advisory dated, linking the debian-security-announce message. The probe reads it.

## anthropic-research — Anthropic (anthropic.com/research), security research and disclosure writeups [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.anthropic.com/research · recipe `sitemap https://www.anthropic.com/sitemap.xml --prefix https://www.anthropic.com/research/`
probe: new, 2 unseen in-window item(s) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-04 economics <https://www.anthropic.com/research/team/economics>
  - 2026-12-04 measuring capabilities pacing frontier <https://www.anthropic.com/research/measuring-capabilities-pacing-frontier>
notes …ns) | 2026-12-03 (platform review): the probe reads the site's sitemap under the blog path, slug titles and lastmod dates, so a re-saved old post can show as new (take each post's date from its page).

## balbooa-blog — Balbooa (Gridbox vendor blog) [standard/candidate, rotation, lookback 49 h, bridge, rel A]
url https://www.balbooa.com/blog · recipe `extract https://www.balbooa.com/blog`
notes …ith `extract`, so the record URL moved there. The health probe's default read of the page is a JS shell, so `health_cmd` pins `extract`. With `extract` the page reads (dated 2026-11-04, five security-titled posts) but carries only one distinct security term because most of the newsroom is product news, so `content_scope: general-news` is set (the documented fix for a legitimately mixed publisher).

## ccb-belgium — Centre for Cybersecurity Belgium (CCB) [standard/active, rotation, lookback 49 h, bridge, rel A]
url https://ccb.belgium.be/advisories
notes …st surfaced" note is obsolete. | 2026-10-11 quality audit: extract https://ccb.belgium.be/advisories returns the ten latest warning titles and each warning page reads fully with extract. | 2026-10-25 (S1): `extract https://ccb.belgium.be/advisories` returns only date lines without titles or hrefs; the raw `url` fetch exposes /advisories/<slug> hrefs and each warning page then reads with `extract`.

## censys-advisories — Censys (rapid-response advisories) [standard/active, rotation, lookback 26 h, bridge, rel B]
url https://censys.com/advisory/n-able-n-central/
notes … one advisory, the N-able N-central one of 2026-11-09). Candidate: promote to active after 3 contributing runs. | 2026-11-11 promoted to active: cited by published entries from 3 distinct runs (state digest sources.promotion_due). | 2026-11-25 intel fire (v4.25): the record URL is a single N-central advisory page dated 2026-11-09, not a listing, so it cannot surface new items; needs a listing URL.

## cisa-directives — CISA Directives [standard/active, rotation, lookback 26 h, webfetch, rel A]
url https://www.cisa.gov/news-events/directives · recipe `sitemap https://www.cisa.gov/default/sitemap.xml --prefix https://www.cisa.gov/news-events/directives/`
probe: stale-feed — 2026-09-14
notes …s it relevant (12:31Z sweep); it reports webfetch-only only while the pool is empty. (2026-09-30T0634Z-audit) | 2026-11-17 intel run: the WebFetch listing carries no dates; each directive page must be drilled for its date. | 2026-12-02 (platform review, v4.40): health_cmd is a sitemap scoped to the publication path, so plan_sweep probes this feedless source and source_health reads the same listing

## danfoss-security-advisories — Danfoss security advisories (vendor PSIRT, coordinated vulnerability disclosure) [standard/candidate, rotation, lookback 26 h, bridge, rel A]
url https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/ · recipe `sitemap https://www.danfoss.com/sitemap.xml/en/ --prefix https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/`
probe: failed — upstream HTTP 403
  the host refuses or stalls this container: read the listing with `fetch_source.py extract <url>` once, and where that fails too, with `WebFetch` (the reader outside the container, outbound-links template)
notes …ix status for the Danfoss AK-SM/AK-SC refrigeration controllers that the store covers as an exploited campaign: DSA-2026-12-01 and -02 (2026-11-20) carried CVE ids and no-fix statements for the AK-SM 8xxA and legacy controllers. Reads cleanly with `extract` per advisory. | 2026-12-03 (platform review): the probe reads the English sitemap under the advisories path (one page per DSA, lastmod dated).

## exodus-intelligence — Exodus Intelligence (blog.exodusintel.com) [standard/active, rotation, lookback 26 h, rss, rel B]
url https://blog.exodusintel.com · feed https://blog.exodusintel.com/feed/
probe: stale-feed — 2026-07-27
notes …-29: recipe confirmed (feed https://blog.exodusintel.com/feed/ 20 returns 10 dated items; homepage, WP REST and sitemap agree). Publisher is quiet since 2026-07-27 (weekly Monday posts Jun 1-Jul 27 2026, before that 2025-10-20, 2025-08-04, 2024-12-02): bursty cadence, so max_staleness_days 260 (longest observed gap 245 d). Add rss_url so the probe and agents read the feed. (2026-09-29T2134Z-audit)

## github-advisory — GitHub Advisory Database [standard/active, rotation, lookback 26 h, bridge, rel B]
url https://github.com/advisories
notes …ies?severity=critical&per_page=30&sort=published&direction=desc'` works unauthenticated and was the only weekend-capable sweep. | 2026-11-25 intel fire (v4.25): recipe: `python3 tools/fetch_source.py url --direct "https://api.github.com/repos/<org>/<repo>/security-advisories?per_page=100&state=published"` returns GHSA records with no key and no reader credit (per_page=30 truncates a batch of 18+).

## github-blog-git — GitHub Blog (Git security announcements) [standard/active, rotation, lookback 26 h, bridge, rel A]
url https://github.blog/open-source/git/
notes …b Enterprise Server builds; the 2026-11-10 release was dropped by one fire and missed by the rest because no source in the store follows Git itself. | Fetch: `extract <URL>` of the announcement post. | Added 2026-11-14 as a candidate (promote to active after 3 contributing runs). | 2026-11-15: promoted to active, cited by published entries from 3 or more distinct runs (state digest promotion_due).

## horizon3-ai — Horizon3.ai (Attack Research / NodeZero) [standard/active, rotation, lookback 26 h, rss, rel B]
url https://horizon3.ai/attack-research/ · feed https://horizon3.ai/feed/
probe: failed — feed unreadable via both transports: direct=(upstream HTTP 403); jina=(reader proxy relayed an upstream block/challenge)
  the host refuses or stalls this container: read the listing with `fetch_source.py extract <url>` once, and where that fails too, with `WebFetch` (the reader outside the container, outbound-links template)
notes …ed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts. | 2026-12-03 (platform review, v4.64): fetch_method webfetch -> rss: its feed reads directly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## ibm-support-security-bulletins — IBM Support security bulletins [standard/active, rotation, lookback 26 h, bridge, rel A]
url https://www.ibm.com/support/pages/security-bulletin-ibm-mq-vulnerable-unauthenticated-remote-code-execution-cve-2026-10747 · recipe `extract https://www.ibm.com/support/pages/security-bulletin-ibm-mq-vulnerable-unauthenticated-remote-code-execution-cve-2026-10747`
notes …26-11-08T1309Z-audit): The record pins one bulletin and has no listing transport, so IBM's two API Connect bulletins of 2026-11-05 reached no fire. Working route: the ENISA EUVD score search (`url --direct 'https://euvdservices.enisa.europa.eu/api/search?fromScore=9&toScore=10&fromDate=<from>&toDate=<to>&size=100&page=<n>'`) for IBM rows, then `extract https://www.ibm.com/support/pages/node/<id>`.

## enisa-euvd window (read by the planner: do not fetch the listings again)
Triage these lines like probe items: drill a record only when its product and mechanics can clear PD-11 (pre-auth, internet-facing class, exploited, a constituency product), through the vendor advisory its record references. A CVE already in cves_seen is covered ground: `coverage_lookup.py check` before treating it as new.
critical (9.0+) published 2026-12-04T00:55 to 2026-12-05T03:55 UTC: 37 record(s), 37 with no CVE in cves_seen, 4 of them already triaged by an earlier fire
  - dotCMS: 8 records, max 9.4, dotCMS · CVE-2026-115523, CVE-2026-115977, CVE-2026-115991, CVE-2026-126099, CVE-2026-126106, CVE-2026-126111, CVE-2026-64883, CVE-2026-64884 · ref https://dev.dotcms.com/docs/manage/access-and-security/security-and-privacy/known-security-issues?issueNumber=SI-171 (a vendor batch: read the vendor's own bulletin, not each record)
  - joomboost.com: 4 records, max 9.3, joomboost.com JoomInvoice extension for Joomla; joomboost.com JoomMedia extension for Joomla; joomboost.com JoomRecipe extension for Joomla · CVE-2026-136358, CVE-2026-136364, CVE-2026-136369, CVE-2026-136376 · ref https://www.joomboost.com/joomla-components/39-joomrecipe.html (a vendor batch: read the vendor's own bulletin, not each record)
  - EUVD-2026-144495 CVE-2026-45262 9.9 · neorazorx facturascripts < 2026.2 · published 2026-12-04T17:13 · ref https://github.com/NeoRazorX/facturascripts/security/advisories/GHSA-5qmh-x653-g8qj · FacturaScripts is an open source accounting and invoicing software. Prior to version 2026.2, Core/Where.php::sqlColumn()
  - EUVD-2026-144500 CVE-2026-77526 9.9 · neorazorx facturascripts 2025, < 2026.3 · published 2026-12-04T17:18 · ref https://github.com/NeoRazorX/facturascripts/security/advisories/GHSA-hgjx-r89m-m7v4 · FacturaScripts is an open source accounting and invoicing software. From version 2025 to before version 2026.3, FacturaS
  - EUVD-2026-144494 CVE-2026-47677 9.3 · neorazorx facturascripts < 2026.3 · published 2026-12-04T17:13 · ref https://github.com/NeoRazorX/facturascripts/security/advisories/GHSA-c67f-gmxw-mj93 · FacturaScripts is an open source accounting and invoicing software. Prior to version 2026.3, there is an authentication 
  - EUVD-2026-144334 CVE-2026-145040 9.3 · WWBN AVideo <29.9.0 · published 2026-12-04T16:10 · ref https://github.com/WWBN/AVideo/security/advisories/GHSA-p26w-9mq2-6cf7 · WWBN AVideo before 29.9.0 contains a blind sql injection vulnerability that allows unauthenticated attackers to infer da
  - EUVD-2026-144323 CVE-2026-145051 9.3 · WWBN AVideo <29.9.0 · published 2026-12-04T16:10 · ref https://github.com/WWBN/AVideo/security/advisories/GHSA-9wm7-g9h5-92xq · WWBN AVideo before 29.9.0 contains an authentication bypass vulnerability in the LoginWordPress plugin that allows unaut
  - EUVD-2026-144895 CVE-2026-118325 9.3 · ZKTeco BioTime Pro <2.0.2 · published 2026-12-04T22:47 · ref https://github.com/mandiant/Vulnerability-Disclosures/blob/master/2026/MNDT-2026-0055.md · Hard-coded cryptographic key and initialization vector in password reset token validation in ZKTeco BioTime Pro versions
  - EUVD-2026-144893 CVE-2026-118323 9.3 · ZKTeco BioTime Pro <2.0.2 · published 2026-12-04T22:46 · ref https://github.com/mandiant/Vulnerability-Disclosures/blob/master/2026/MNDT-2026-0053.md · Improper neutralization of special elements used in an OS command in language-management endpoint in ZKTeco BioTime Pro 
  - EUVD-2026-144335 CVE-2026-145039 9.4 · siyuan-note SiYuan 3.8.11-beta.3 <3.8.11; siyuan-note SiYuan 3.8.10 <3.8.11 · published 2026-12-04T16:10 · ref https://github.com/siyuan-note/siyuan/security/advisories/GHSA-vjx3-h5hv-9fm4 · SiYuan before 3.8.11 contains a stored cross-site scripting vulnerability in the protyle asset picker's renderAssetList,
  - EUVD-2026-144336 CVE-2026-145038 9.0 · siyuan-note SiYuan 3.8.8-alpha.4 <3.8.11 · published 2026-12-04T16:10 · ref https://github.com/siyuan-note/siyuan/security/advisories/GHSA-78xr-q649-34c6 · SiYuan 3.8.8-alpha.4 before 3.8.11 contains a stored cross-site scripting vulnerability because the unused asset cleanup
  - EUVD-2026-144604 CVE-2026-11705 9.0 · Arista Networks Terminattr v1.35.0 <v1.36.0; Arista Networks EOS 4.31.0F ≤4.31.10M; Arista Networks Terminattr 1.0.0 <v1.31.0 · published 2026-12-04T19:13 · ref https://www.arista.com/en/support/advisories-notices/security-advisory/24112-security-advisory-0143 · On affected platforms running Arista EOS with Streaming Telemetry Agent (TerminAttr) configured to run as TerminAttrRW, 
  - EUVD-2026-144736 CVE-2026-144884 10.0 · D-Link DIR-505 1.10B02 · published 2026-12-04T20:30 · ref https://vuldb.com/vuln/449687 · A vulnerability was determined in D-Link DIR-505 1.10B02. The affected element is the function get_input_entries of the 
  - EUVD-2026-144134 CVE-2026-130609 10.0 · DİA Yazılım Sanayi ve Ticaret A.Ş. DİA ERP <e300928f495bdcd09298d641f008d713584a024a · published 2026-12-04T11:36 · ref https://siberguvenlik.gov.tr/guvenlik-bildirimleri/detay/tr-26-1695 · Deserialization of untrusted data vulnerability in DİA Yazılım Sanayi ve Ticaret A.Ş. DİA ERP allows Cross Frame Scripti
  - EUVD-2026-144257 CVE-2026-144956 9.1 · SpectoLabs hoverfly <1.12.17 · published 2026-12-04T14:42 · ref https://github.com/SpectoLabs/hoverfly/security/advisories/GHSA-p5c5-p2gx-h6q6 · Hoverfly before 1.12.17 contains an improper certificate validation vulnerability in GetHttpClient in core/http.go that 
  - EUVD-2026-144464 CVE-2026-129109 9.4 · Tigera Calico Cloud <24.1.2; Tigera Calico Enterprise 3.23.0-0 <3.23.4; Tigera Calico <3.32.4 · published 2026-12-04T16:56 · ref https://github.com/projectcalico/calico/pull/14506 · Calico installations managed by the Tigera Operator install a FlexVolume driver (nodeagent~uds/uds) on every Linux node 
  - EUVD-2026-144135 CVE-2026-121827 9.8 · ManageEngine Applications Manager <182800 · published 2026-12-04T11:37 · ref https://www.manageengine.com/products/applications_manager/security-updates/security-updates-cve-2026-121827.html · ZohoCorp ManageEngine Applications Manager versions 182800 and below were affected by an remote command execution vulner
  - EUVD-2026-144835 CVE-2026-145360 9.1 · epiral bb-browser 0.12.0 ≤0.14.2 · published 2026-12-04T21:12 · ref https://github.com/epiral/bb-browser/issues/246 · bb-browser 0.12.0 through 0.14.2 contains a missing authentication vulnerability that allows remote attackers to invoke 
  - EUVD-2026-144349 CVE-2026-145025 9.4 · getgrav grav <1.1.21 · published 2026-12-04T16:11 · ref https://github.com/getgrav/grav/security/advisories/GHSA-fqv4-9pm4-v2q2 · Grav API plugin before 1.1.21 validates the client-supplied admin_base_url or Origin header with PHP parse_url() but pla
  - EUVD-2026-144277 CVE-2026-145153 9.2 · langchain4j-mariadb <1.5.4-beta11; langchain4j-mongodb-atlas <1.5.4-beta11; langchain4j-milvus 1.6.0-beta12 <1.11.12-beta19 · published 2026-12-04T16:09 · ref https://github.com/langchain4j/langchain4j/security/advisories/GHSA-6wgf-c23j-fj2v · LangChain4j before 1.5.4-beta11, 1.11.12-beta19, 1.19.4-beta29, and 1.23.0-beta33 contains an injection vulnerability in
  - EUVD-2026-144836 CVE-2026-145359 9.2 · MCPJungle 0.1.11 ≤0.4.7 · published 2026-12-04T21:12 · ref https://github.com/Teycir/mcpjungle-init-rce · MCPJungle 0.1.11 through 0.4.7 contains a missing authentication vulnerability in the POST /init endpoint that allows un
  - EUVD-2026-144319 CVE-2026-145055 9.3 · mervinpraison PraisonAI <4.8.0; mervinpraison PraisonAI <1.8.0; mervinpraison PraisonAI <0.2.0 · published 2026-12-04T16:10 · ref https://github.com/MervinPraison/PraisonAI/security/advisories/GHSA-9426-q567-pc36 · PraisonAI pip praisonai before 4.8.0, praisonaiagents and npm praisonai before 1.8.0, and praisonai-bot, praisonai-brows
  - EUVD-2026-144459 CVE-2026-77432 9.3 · simukappu activity_notification < 2.7.0 · published 2026-12-04T16:41 · ref https://github.com/simukappu/activity_notification/security/advisories/GHSA-h5xx-m7vj-5vg2 · activity_notification provides integrated user activity notifications for Ruby on Rails. Prior to version 2.7.0, the not
  - triaged and dropped by 2026-12-04T0355Z-intel (4, not covered since): CVE-2026-144579 (lexiforest curl_cffi), CVE-2026-144598 (sysadminsmedia homebox), CVE-2026-105103 (Elinktek UZ801 4G LTE USB Dongle), CVE-2026-105104 (Elinktek UZ801 4G LTE USB Dongle). Re-open one only on a new fact (exploitation, a vendor advisory, a PoC).
exploited listing, updated in the window: 4 record(s)
  - EUVD-2026-143799 CVE-2026-139934 9.8 · Microsoft · published 2026-12-03T23:20 · exploited since 2026-12-04 · ref https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-139934 · Incorrect authorization in Azure API Management allows an unauthorized attacker to elevate privileges over a network. · in cves_seen since 2026-12-04
  - EUVD-2026-141864 CVE-2026-80325 9.3 · Ping Identity · published 2026-12-02T20:46 · exploited since 2026-12-04 · ref https://support.pingidentity.com/s/article/PingIDM-SECADV202607 · Incorrect Permission Assignment for Critical Resource vulnerability in PingIDM allows an authenticated user to use polic
  - EUVD-2026-141867 CVE-2026-80326 9.3 · Ping Identity · published 2026-12-02T20:48 · exploited since 2026-12-04 · ref https://support.pingidentity.com/s/article/PingIDM-SECADV202607 · Improper Preservation of Permissions vulnerability in PingIDM allows a lower privileged user to bypass field-level acces
  - EUVD-2026-143373 CVE-2026-87887 7.5 · Acronis · published 2026-12-03T14:18 · exploited since 2026-12-03 · ref https://security-advisory.acronis.com/advisories/SEC-12645 · Sensitive information disclosure due to improper authorization. The following products are affected: Acronis Backup plug · in cves_seen since 2026-12-04

# Revised advisories behind covered entries — 4 changed of 98 watched (1 seeded, 2 unreadable, 91 unchanged)

Each page below is cited by the named entry and changed since the fire named read it. The fresh read is in this run's cache (`fetch_source.py --run <run-id> extract <URL>` serves it without a download). Triage each on its added lines first: return an `update-of:<entry-id>` item only when the change moves what a defender does (exploitation status or attribution, a fixed version added or replaced, newly affected products or versions, severity, a workaround withdrawn), after checking the entry does not already carry it, and name the revision as the page prints it. Navigation, styling and re-dated boilerplate are dropped. Removed lines are counted, never stored (a snapshot keeps line hashes only, so no file holds the old text): compare the added lines with the entry's own wording, and `--grep` the cached page for the rest (`fetch_source.py --run <run-id> --grep '<regex>' cached <URL>`). Record the outcome in one source_ledger row `{ id: revision-watch, attempted: true, in_horizon_items: <changed>, returned: <items>, note: "<host>: <one-word reason>; …" }`.

## https://ccb.belgium.be/advisories/warning-six-new-danfoss-vulnerabilities-refrigeration-controllers-risk-immediate-action
entries 2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack · +47/−10 lines since 2026-12-03T0356Z-intel (2026-12-03)
  + * **Update and Secure:** Monitor for security patches and upgrade as soon as they become available. At the time of writing, no patches were available for these newly disclosed vulnerabilities. Removing direct public inte
  + * **Temporary Mitigation:** In an emergency, simple filtering of the source IPs of refrigeration providers on a firewall is possible, but this should not be considered a sustainable solution.
  + Title: Warning: Six New Danfoss Vulnerabilities - Refrigeration Controllers at Risk - Immediate Action Required!
  + URL Source: https://ccb.belgium.be/advisories/warning-six-new-danfoss-vulnerabilities-refrigeration-controllers-risk-immediate-action
  + Markdown Content:
  + [](https://ccb.belgium.be/advisories/warning-six-new-danfoss-vulnerabilities-refrigeration-controllers-risk-immediate-action)
  + Published : 12/11/2026
  + * **Remove Internet Exposure (only real solution):** Ensure management interfaces cannot be reached directly from the public internet. Restrict remote access to a secure VPN or a protected internal network.
  + … 39 more added lines (read the cached page)

## https://security-tracker.debian.org/tracker/CVE-2026-114938
entries 2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce · +0/−31 lines since 2026-12-02T1823Z-intel (2026-12-02) · no signal words

## https://security-tracker.debian.org/tracker/CVE-2026-125396
entries 2026-11-23/ghostscript-cve-2026-125396-upload2shell-sandbox-escape · +0/−15 lines since 2026-12-02T1823Z-intel (2026-12-02) · no signal words

## https://security-tracker.debian.org/tracker/CVE-2026-99362
entries 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root · +0/−22 lines since 2026-12-04T0355Z-intel (2026-12-04) · no signal words

Unreadable this fire (the snapshot keeps the last good read; open one by hand only when its entry's exploitation or fix status rests on it): https://security-advisory.acronis.com/advisories/SEC-12645 (script shell); https://www.baselland.ch/politik-und-behorden/direktionen/sicherheitsdirektion/amt_fuer_migration/bewilligungen/faq-data/ (fetch_source: all transports failed for https://www.baselland.ch/politik-und-behorden/direktionen/sicherheitsdirektion/amt_fuer_migration/bewilligungen/faq-data)

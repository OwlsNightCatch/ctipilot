# Your mission (S1)

Which vulnerabilities entered *confirmed* in-the-wild exploitation in-window? Which new flaws carry the imminent-exploitation profile (pre-auth RCE on an exposed edge class plus a public PoC plus verified scanning, or mechanics that force the timeline)? A flaw the regular patch cycle handles is a one-line drop. For every scheduled multi-product release in the window (Patch Tuesday, Oracle, SAP, Adobe, Fortinet, Ivanti, Cisco bundles, a CERT's multi-product bundle), which CVEs are exploited, publicly disclosed, or pre-auth network-reachable at CVSS ≥ 9.0? Each returns as an item or with a one-line drop reason, read from the vendor's own structured table (risk matrix, CSAF, update guide: for Microsoft one `msrc triage <YYYY-Mon>` prints every row at this bar, v4.115, and for Oracle one `oracle triage <YYYY-Mon>`, v4.117). Did a vendor or CERT revise an advisory a recent entry cites, or one behind an entry that still marks a CVE no-patch (replaced hotfix, new exploitation status, incomplete fix)? The revision watch at the end of your slice answers it mechanically: every cited advisory that changed since an earlier fire read it, with the lines the publisher added. Each one that moves what a defender does is an `update-of` item. Watchlisted products (the definition's § Organization watchlist duties). Shape: exploitation ground truth first (KEV, EUVD), then advisories and exploit research. Every candidate CVE pivots to the vendor advisory for component, prerequisites, affected and fixed versions, exploitation status with the named cluster, and passages.

# Slice S1 — 44 records (window 26 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row). An item marked `[covered? <term> → <entry>]` names a story that in-window entry carries (its parenthesis: whether the entry cites this publisher, and whether the item is dated after the entry's last update, v4.122): open it only when its title promises a development the entry lacks, which an uncited publisher or a later date makes likely (`coverage_lookup.py check` prints the entry), and when the term is a false match, triage it as new. A mark reading `<CVE> (older entry)` names an entry outside the coverage window that carries the CVE: news on it is most likely a development, an update record on that entry when it clears PD-11.

## advisories-ncsc-nl — NCSC-NL — Security Advisories [essential/active, essential, lookback 26 h, rss, rel A]
url https://advisories.ncsc.nl/rss/advisories
probe: new, 1 unseen in-window item(s)
  - 2026-12-14 NCSC-2026-0566 [1.00] [M/H] Kwetsbaarheden verholpen in Citrix NetScaler Console en NetScaler Console Agent <https://advisories.ncsc.nl/advisory?id=NCSC-2026-0566> [covered? netscaler → 2026-12-12/netscaler-adc-and-gateway-bulletin-ctx697390-four-critical (publisher not cited, dated after its last update); netscaler → 2026-12-11/plume-castle-flashhill-bootkit-on-netscaler-and-coldstart (publisher not cited, dated after its last update)]
notes …orking read. | 2026-12-05 v4.67: `extract https://advisories.ncsc.nl/advisory?id=<id>` reads the advisory through its CSAF and caches it under that URL; `ncsc-nl csaf <id>` caches the same text there.

## anssi-fr — ANSSI / CERT-FR [essential/active, essential, lookback 26 h, api, rel A]
url https://www.cert.ssi.gouv.fr/ · feed https://www.cert.ssi.gouv.fr/feed/
probe: new, 2 unseen in-window item(s)
  - 2026-12-14 Bulletin d'actualité CERTFR-2026-ACT-052 (14 décembre 2026) <https://www.cert.cyber.gouv.fr/actualite/CERTFR-2026-ACT-052/>
  - 2026-12-14 Multiples vulnérabilités dans Xen (14 décembre 2026) <https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1737/>
notes …record every fire instead of waiting for rotation (40 dated items, newest 2026-12-01). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## bsi-de — BSI Germany — CERT-Bund WID [essential/active, essential, lookback 26 h, rss, rel A]
url https://wid.cert-bund.de/content/public/securityAdvisory/rss · recipe `bsi-rss --hours 48 --feed`, probed as `bsi-rss --hours 48 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 37 unseen in-window item(s)
  - 2026-12-14 [NEU] [hoch] IBM AIX: Mehrere Schwachstellen (WID-SEC-2026-5270) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5270>
  - 2026-12-14 [NEU] [mittel] PJSIP: Schwachstelle ermöglicht Denial of Service (WID-SEC-2026-5269) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5269>
  - 2026-12-14 [NEU] [hoch] Dassault SolidWorks eDrawings: Mehrere Schwachstellen ermöglichen Codeausführung (WID-SEC-2026-5268) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5268>
  - 2026-12-14 [NEU] [hoch] GNU Emacs: Schwachstelle ermöglicht Codeausführung (WID-SEC-2026-5267) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5267>
  - 2026-12-14 [NEU] [mittel] homebrew: Mehrere Schwachstellen ermöglichen Ausführen von beliebigem Programmcode mit Benutzerrechten (WID-SEC-2026-5266) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5266>
  - 2026-12-14 [NEU] [mittel] nginx-ui: Mehrere Schwachstellen (WID-SEC-2026-5265) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5265>
  - 2026-12-14 [NEU] [mittel] sudo: Schwachstelle ermöglicht Denial of Service (WID-SEC-2026-5264) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5264>
  - 2026-12-14 [NEU] [mittel] CUPS: Mehrere Schwachstellen ermöglichen Denial of Service (WID-SEC-2026-5263) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5263>
  - 2026-12-14 [NEU] [hoch] vBulletin: Mehrere Schwachstellen (WID-SEC-2026-5262) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5262> [covered? vbulletin → 2026-12-02/vbulletin2shell-cve-2026-137330-unauthenticated-one-request (publisher not cited, dated after its last update)]
  - 2026-12-14 [NEU] [mittel] Google Cloud Platform: Schwachstelle ermöglicht Umgehen von Sicherheitsvorkehrungen (WID-SEC-2026-5261) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5261>
  - 2026-12-14 [NEU] [mittel] Apache Airflow: Mehrere Schwachstellen (WID-SEC-2026-5260) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5260>
  - 2026-12-14 [NEU] [mittel] QEMU: Mehrere Schwachstellen (WID-SEC-2026-5259) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5259>
  - … 25 more: `python3 tools/plan_sweep.py <run-id> --items bsi-de`
notes …ortal URL>` reads a WID-SEC advisory through its CSAF (notes, products, CVEs, references, revision history) and caches it under the portal URL entries cite; `bsi-csaf <id>` caches the same text there.

## cert-eu — CERT-EU [essential/active, essential, lookback 26 h, api, rel A]
url https://cert.europa.eu/publications/security-advisories · feed https://cert.europa.eu/publications/security-advisories-rss
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-10

## cert-pl — CERT Polska / NASK [essential/active, essential, lookback 26 h, rss, rel A]
url https://cert.pl/en/news/ · feed https://cert.pl/en/rss.xml
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-11

## cisa-advisories — CISA Cybersecurity Advisories [essential/active, essential, lookback 26 h, bridge, rel A]
url https://www.cisa.gov/news-events/cybersecurity-advisories · feed https://www.cisa.gov/cybersecurity-advisories/all.xml · recipe `cisa csaf-recent 10`
probe: new, 1 unseen in-window item(s)
  - 2026-12-14 G7 Cybersecurity Working Group Statement on Strengthening Small and Medium-Sized Enterprises’ Cybersecurity Capabilities <https://www.cisa.gov/resources-tools/resources/g7-cybersecurity-working-group-statement-strengthening-small-and-medium-sized-enterprises>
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
probe: new, 1 unseen in-window item(s)
  - 2026-12-14 SSHole password authentication bypass (CVE-2026-123158) <https://fortiguard.fortinet.com/psirt/FG-IR-26-297> [covered? CVE-2026-123158 (older entry) → 2026-11-06/cve-2026-123158-openssh-musl-no-pam-password-bypass-sshole (publisher not cited)]
notes …-12-13 audit: url moved to fortiguard.fortinet.com, the host every fire cites (FG-IR advisory pages); www.fortiguard.com/psirt serves the same listing, but the window review matched no citation to it.

## msrc-update-guide — Microsoft Security Response Center, Security Update Guide [essential/active, essential, lookback 26 h, api, rel A]
url https://msrc.microsoft.com/update-guide · recipe `msrc recent 10`, probed as `msrc recent 60 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 1 unseen in-window item(s)
  - 2026-12-14 CVE-2026-130134 Microsoft Office Visio Remote Code Execution Vulnerability [exploitation more likely] (CVSS 7.8) (revised: Information published.) <https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-130134>
notes … every row of its seven-day window and ranks those rows first, so the twelve the slice shows on a Patch Tuesday (about 1,100 rows) lead with the zero-day. Never `msrc cvrf` for a triage (about 40 MB).

## paloalto-psirt — Palo Alto Networks Security Advisories [essential/active, essential, lookback 26 h, rss, rel A]
url https://security.paloaltonetworks.com/ · feed https://security.paloaltonetworks.com/rss.xml
probe: new, 1 unseen in-window item(s), 1 already cited
  - 2026-12-14 CVE-2026-0343 PAN-OS: Authenticated Remote Code Execution (RCE) (Severity: MEDIUM) <https://security.paloaltonetworks.com/CVE-2026-0343>
notes …28 (S1): https://security.paloaltonetworks.com/json/CVE-<id> returns the advisory as CVE JSON with `exploits`, CVSS 4.0 metrics and a timestamped timeline; extract of the HTML page drops the Timeline.

## aikido-security — Aikido Security (aikido.dev) [standard/active, new, lookback 26 h, rss, rel B]
url https://www.aikido.dev/blog · feed https://www.aikido.dev/blog/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-14 Introducing Sidequest <https://www.aikido.dev/blog/aikido-sidequest-ai-attacker-decoys>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## apple-security — Apple Security Advisories [standard/active, new, lookback 26 h, bridge, rel A]
url https://support.apple.com/en-us/100100 · recipe `enisa-euvd vendor Apple --days 7 --feed`, probed as `enisa-euvd vendor Apple --days 7 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 5 unseen in-window item(s) · the feed reaches back only to 2026-12-14T21:22Z: read the listing for what the source published between the lookback start and then
  - 2026-12-14 Apple: Apple macOS; Apple tvOS; Apple iOS and iPadOS · 134 CVE(s) CVE-2026-113882, CVE-2026-113893, CVE-2026-113919, CVE-2026-113920 and 130 more · max 8.8 <https://support.apple.com/en-us/150141>
  - 2026-12-14 Apple: Apple macOS; Apple Safari; Apple visionOS · 135 CVE(s) CVE-2026-112579, CVE-2026-112580, CVE-2026-112587, CVE-2026-112590 and 131 more · max 9.8 <https://support.apple.com/en-us/150143>
  - 2026-12-14 Apple: Apple macOS; Apple iOS and iPadOS; Apple watchOS · 14 CVE(s) CVE-2026-112631, CVE-2026-112636, CVE-2026-112641, CVE-2026-112644 and 10 more · max 6.5 <https://support.apple.com/en-us/149227>
  - 2026-12-14 Apple: Apple iOS and iPadOS; Apple macOS; Apple tvOS · 10 CVE(s) CVE-2026-112435, CVE-2026-112490, CVE-2026-112635, CVE-2026-112694 and 6 more · max 6.2 <https://support.apple.com/en-us/149230>
  - 2026-12-14 Apple: Apple macOS; Apple iOS and iPadOS; Apple watchOS · 7 CVE(s) CVE-2026-112663, CVE-2026-112674, CVE-2026-113911, CVE-2026-113980 and 3 more · max 3.3 <https://support.apple.com/en-us/149521>
notes …s records within hours of the advisory and at any score, where the S1 EUVD window stops at 9.0. Read the advisory the item links. | 2026-12-03 (platform review, v4.64): fetch_method webfetch -> bridge: the health check reads it inside the container (health_cmd), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## cisco-psirt — Cisco PSIRT [standard/active, new, lookback 26 h, rss, rel A]
url https://sec.cloudapps.cisco.com/security/center/psirtrss20/CiscoSecurityAdvisory.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-14 Vulnerabilities in nginx Affecting Cisco Products: November 2026 <https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-nginx-nov-2026-e8jska2s?vs_f=Cisco%20Security%20Advisory%26vs_cat=Security%20Intelligence%26vs_type=RSS%26vs_p=Vulnerabilities%20in%20nginx%20Affecting%20Cisco%20Products:%20November%202026%26vs_k=1>
notes …psirtrss20/CiscoSecurityAdvisory.xml 25` returns dated items including Interim revisions; the advisory page reads with extract (prose) and `url --direct` (vulnerable-products table, revision history).

## github-advisory — GitHub Advisory Database [standard/active, new, lookback 26 h, bridge, rel B]
url https://github.com/advisories · recipe `ghsa 100 --feed`, probed as `ghsa 100 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 2 unseen in-window item(s)
  - 2026-12-14 Convex Auth v1: Account takeover with phone sign-in (npm:@convex-dev/auth, CVSS 9.3) <https://github.com/advisories/GHSA-v5f6-vr9p-5pr6>
  - 2026-12-14 Convex Auth v1: Password brute force bypassing the sign-in rate limit (npm:@convex-dev/auth, CVSS 9.3) <https://github.com/advisories/GHSA-8294-qrgq-r2pw>
notes …ge, summary). S1 read this record by hand in every fire of 2026-12-04 to 12-07, up to 100 records with their full descriptions. `ghsa 100 --days N` prints the lines, `--severity high` widens the read.

## hadrian-labs — Hadrian [standard/active, new, lookback 26 h, bridge, rel B]
url https://hadrian.io/blog · recipe `sitemap https://hadrian.io/sitemap.xml --prefix https://hadrian.io/blog/`
probe: new, 1 unseen in-window item(s) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-14 nspm 19 why validated exposures beat scan results <https://hadrian.io/blog/nspm-19-why-validated-exposures-beat-scan-results>
notes …nt. | 2026-12-03 (platform review): the probe reads the site's sitemap under the blog path, slug titles and lastmod dates, so a re-saved old post can show as new (take each post's date from its page).

## horizon3-ai — Horizon3.ai (Attack Research / NodeZero) [standard/active, new, lookback 26 h, webfetch, rel B]
url https://horizon3.ai/attack-research/ · feed https://horizon3.ai/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-14 CVE-2026-105519 | Microsoft Internet Information Services Access Restriction Bypass Vulnerability <https://horizon3.ai/attack-research/vulnerabilities/cve-2026-105519/> [covered? CVE-2026-105519 → 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw (publisher not cited, dated after its last update)]
notes …hem is covered. | 2026-12-14 2026-12-14 (S1): feed still 403; WebFetch of the attack-research listing returns each post's date and href with a truncated excerpt, enough to date posts and spot CVE ids.

## keycloak — Keycloak Project (security advisories / release notes) [standard/active, new, lookback 26 h, rss, rel A]
url https://www.keycloak.org/security · feed https://www.keycloak.org/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-14 Breaking Changes in Keycloak 27: A Major Cleanup Release <https://www.keycloak.org/2026/12/keycloak-27-breaking-changes>
notes …9-29: rss_url pinned to https://www.keycloak.org/rss.xml (fetch_method is rss but the feed lived only in the notes, so it never reached the research slice). (2026-09-29 operator-directed setup review)

## mysites-guru — mySites.guru (Joomla/WordPress fleet security) [standard/active, new, lookback 26 h, rss, rel B]
url https://mysites.guru/blog/ · feed https://mysites.guru/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-14 JCE 3.0.8 and 2.9.99.17 Keep File Actions Inside Profile Folders <https://mysites.guru/blog/jce-3-0-8-security-update/>
notes …udits (2026-07-26, 08-02, 08-24) recovered a miss from this stream. `https://mysites.guru/rss.xml` returns HTTP 200 with dated items over direct transport (verified 2026-08-24). Do NOT re-pin to jina.

## pwn-ai — PWN.AI (Nigusu Kasahun) [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://pwn.ai/blog/ · recipe `sitemap https://pwn.ai/sitemap.xml --prefix https://pwn.ai/blog/`
probe: new, 7 unseen in-window item(s), 1 already cited — an earlier fire's probe listed every unseen page: each lastmod moved on an old page, a revision or a re-save, so open one only where a revision would matter (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-15 imagemagick from arbitrary file read to rce in every policy zeroday <https://pwn.ai/blog/imagemagick-from-arbitrary-file-read-to-rce-in-every-policy-zeroday> [listed before: its lastmod moved, not a new post]
  - 2026-12-15 pwnescape <https://pwn.ai/blog/pwnescape> [listed before: its lastmod moved, not a new post]
  - 2026-12-15 firecracker escape <https://pwn.ai/blog/firecracker-escape> [listed before: its lastmod moved, not a new post]
  - 2026-12-15 chrome escape <https://pwn.ai/blog/chrome-escape> [listed before: its lastmod moved, not a new post]
  - 2026-12-15 select your own origin spoofing chrome s address bar with native ui <https://pwn.ai/blog/select-your-own-origin-spoofing-chrome-s-address-bar-with-native-ui> [listed before: its lastmod moved, not a new post]
  - 2026-12-15 kvmescape <https://pwn.ai/blog/kvmescape> [listed before: its lastmod moved, not a new post]
  - 2026-12-14 click2shell <https://pwn.ai/blog/click2shell> [listed before: its lastmod moved, not a new post]
notes …e health check reads it inside the container (extract+direct), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## rapid7-research — Rapid7 Research [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.rapid7.com/blog/ · feed https://www.rapid7.com/rss.xml · recipe `url --direct https://www.rapid7.com/blog/rss/`
probe: new, 1 unseen in-window item(s)
  - 2026-12-14 NIC Inventory Model: Vulnerability Data that Keeps Pace with Changing Networks <https://www.rapid7.com/blog/post/pt-nic-inventory-model-vulnerability-data-keeps-pace-with-changing-networks>
notes … through it. | 2026-12-01: the CVE-2026-125958 disclosure (2026-11-30) reads with `extract` and is the source of an update record on 2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline.

## socket-dev-blog — Socket Security (socket.dev blog) [standard/active, new, lookback 26 h, rss, rel B]
url https://socket.dev/blog · feed https://socket.dev/api/blog/feed.atom
probe: new, 1 unseen in-window item(s)
  - 2026-12-14 19 Malicious Firefox Add-ons Steal Banking Credentials From Banco do Brasil Corporate Customers <https://socket.dev/blog/malicious-firefox-add-ons-banco-do-brasil?utm_medium=feed>
notes … (S4): `extract https://socket.dev/blog/litellm-attack-timeline` returns only the first paragraph (852 chars, article body is client-rendered); WebFetch read the full post. Recipe note for the record.

## ssd-disclosure — SSD Secure Disclosure [standard/active, new, lookback 26 h, bridge, rel B]
url https://ssd-disclosure.com/advisories/ · recipe `sitemap https://ssd-disclosure.com/post-sitemap.xml`
probe: new, 2 unseen in-window item(s) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-14 macroview pre auth rce <https://ssd-disclosure.com/macroview-pre-auth-rce/>
  - 2026-12-14 advisories <https://ssd-disclosure.com/advisories/> [listed before: its lastmod moved, not a new post]
notes …emap (every advisory, lastmod dated). The wp-json posts query stays a manual listing: `fetch_source.py url --direct https://ssd-disclosure.com/wp-json/wp/v2/posts?per_page=12&_fields=date,link,title`.

## tenable-research — Tenable Research [standard/active, new, lookback 26 h, rss, rel B]
url https://www.tenable.com/blog · feed https://feeds.feedburner.com/tenable/qaXL
probe: new, 1 unseen in-window item(s)
  - 2026-12-14 White House memo NSPM-19 urges fed agencies to use SI to inventory assets: Learn about the requirements, deadlines, and how Tenable can help <https://www.tenable.com/blog/nspm-19-federal-cybersecurity-requirements-deadlines-tenable-one-exposure-management>
notes …with zero static post links, but the shell itself advertises the real feed: rss_url set to https://feeds.feedburner.com/tenable/qaXL (verified: 10 full-body dated items). fetch_method switched to rss.

## wordfence — Wordfence Threat Intelligence [standard/active, new, lookback 26 h, rss, rel B]
url https://www.wordfence.com/blog/ · feed https://www.wordfence.com/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-14 PSA: Supply Chain Compromise in Popup Maker via Poisoned Notification Feeds <https://www.wordfence.com/blog/2026/12/popup-maker-supply-chain-compromise/>
notes …article-body recipe. | 2026-10-18 (S3): the feed https://www.wordfence.com/feed/ works directly and surfaced the Rank Math PSA within hours; `extract` of the blog is served through the metered reader.

## citrix-netscaler-security-bulletins — Citrix / Cloud Software Group, NetScaler security bulletins and Security Updates blog [standard/active, new, lookback 26 h, rss, rel A]
url https://community.citrix.com/techzone-blogs/110_security-updates/ · feed https://community.citrix.com/rss/3-citrix-tech-zone-blogs.xml/
probe: new, 1 unseen in-window item(s)
  - 2026-12-15 Post-Quantum Cryptography FAQ for Citrix DaaS Local and Citrix NetScaler <https://community.citrix.com/techzone-blogs/platform-services/post-quantum-cryptography-faq-for-citrix-daas-local-and-citrix-netscaler-r1672/> [covered? netscaler → 2026-12-12/netscaler-adc-and-gateway-bulletin-ctx697390-four-critical (publisher not cited, dated after its last update); netscaler → 2026-12-11/plume-castle-flashhill-bootkit-on-netscaler-and-coldstart (publisher not cited, dated after its last update)]
notes …ll post text. | 2026-11-13 run: `url --direct https://support.citrix.com/external/article/CTX<id>` returns the server-rendered bulletin; the per-CVE table is only in the jina text of the kbsearch URL.

## cccs-alerts — Canadian Centre for Cyber Security, alerts and advisories feed [standard/active, new, lookback 26 h, rss, rel A]
url https://www.cyber.gc.ca/en/alerts-advisories · feed https://www.cyber.gc.ca/api/cccs/atom/v1/get?feed=alerts_advisories&lang=en
probe: new, 3 unseen in-window item(s)
  - 2026-12-14 Progress security advisory (AV26-1265) <https://cyber.gc.ca/en/alerts-advisories/progress-security-advisory-av26-1265>
  - 2026-12-14 Red Hat security advisory (AV26-1264) <https://cyber.gc.ca/en/alerts-advisories/red-hat-security-advisory-av26-1264>
  - 2026-12-14 Dell security advisory (AV26-1263) <https://cyber.gc.ca/en/alerts-advisories/dell-security-advisory-av26-1263>
notes …raw HTML with the text inside. | 2026-10-09 (2026-10-09T0255Z-intel): promoted candidate to active: cited by published entries from the promotion-due count in the state digest (sources.promotion_due).

## arista-security-advisories — Arista Networks Security Advisories (incl. VeloCloud Orchestrator) [standard/active, new, lookback 26 h, bridge, rel A]
url https://www.arista.com/en/support/advisories-notices/security-advisory · feed https://www.arista.com/en/support/advisories-notices/security-advisory-rss
probe: new, 1 unseen in-window item(s)
  - 2026-12-14 Security Advisory 0240 <https://www.arista.com/en/support/advisories-notices/security-advisory/25288-security-advisory-0240>
notes …/data/SecurityAdvisories/CSAF/arista_networks_security_advisory_<n>_CSAF.json. | 2026-12-03 (platform review): the advisories RSS lists every Security Advisory dated, newest first. The probe reads it.

## jfrog-security-research — JFrog Security Research [standard/active, new, lookback 26 h, rss, rel B]
url https://research.jfrog.com/ · feed https://research.jfrog.com/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-14 Garbage In, Tokens Out: CVE-2026-126533 PoC <https://research.jfrog.com/post/garbage-in-tokens-out/>
notes …d article bodies read with `extract`. Candidate: promote to active after 3 contributing runs. | 2026-10-29: promoted to active (promotion_due: cited by published entries from 3 or more distinct runs).

## veeam-kb-security — Veeam Knowledge Base (security bulletins) [standard/active, new, lookback 26 h, rss, rel A]
url https://www.veeam.com/knowledge-base.html?type=security · feed https://www.veeam.com/services/open/kb/rss-feed
probe: new, 1 unseen in-window item(s)
  - 2026-12-14 Backup Jobs Take Longer During the Finalizing Step After Upgrading to Veeam Backup & Replication v13.2 <https://www.veeam.com/kb4950>
notes …f works (`feed https://www.veeam.com/services/open/kb/rss-feed 10` returns dated items) and carries the 'Vulnerabilities Resolved in ...' bulletins among them, so content_scope is set to general-news.

## aws-security-bulletins — AWS Security Bulletins [standard/active, new, lookback 26 h, rss, rel A]
url https://aws.amazon.com/security/security-bulletins/ · feed https://aws.amazon.com/security/security-bulletins/feed/
probe: new, 2 unseen in-window item(s)
  - 2026-12-14 Issue with AWS Defect Detection Application - Edge CV Portal authorization issues (CVE-2026-150126, CVE-2026-150290, CVE-2026-150291) Scope: AWS <https://aws.amazon.com/security/security-bulletins/rss/2026-216-aws/>
  - 2026-12-14 CVE-2026-150272 - Missing authentication for the Chef local mode server in the AWS-ApplyChefRecipes document in AWS Systems Manager <https://aws.amazon.com/security/security-bulletins/rss/2026-215-aws/>
notes …open items. Candidate: promote to active after 3 contributing runs. | 2026-11-24 intel fire (v4.25): promoted candidate to active: cited by 3 or more distinct runs (state digest sources.promotion_due)

## oss-security — oss-security mailing list (openwall.com) [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.openwall.com/lists/oss-security/ · feed https://seclists.org/rss/oss-sec.rss
probe: new, 15 unseen in-window item(s) · the feed reaches back only to 2026-12-14T06:18Z: read the listing for what the source published between the lookback start and then
  - 2026-12-14 Fwd: Security vulnerability fixed in WeeChat 4.10.6 <https://seclists.org/oss-sec/2026/q4/1160>
  - 2026-12-14 Fwd: krb5-1.22.4 is released <https://seclists.org/oss-sec/2026/q4/1159>
  - 2026-12-14 File-Path versions before 2.21 for Perl (4 CVEs) <https://seclists.org/oss-sec/2026/q4/1158>
  - 2026-12-14 Re: Stuck CVE record: CVE-2026-79062 (MediaTek WiFi driver) <https://seclists.org/oss-sec/2026/q4/1157>
  - 2026-12-14 Re: Stuck CVE record: CVE-2026-79062 (MediaTek WiFi driver) <https://seclists.org/oss-sec/2026/q4/1156>
  - 2026-12-14 Module-Load versions before 0.40 for Perl (2 CVEs) <https://seclists.org/oss-sec/2026/q4/1155>
  - 2026-12-14 CVE-2026-144932: Apache OFBiz: Reflected Cross-site Scripting in Order Search via the hideFields Parameter <https://seclists.org/oss-sec/2026/q4/1154>
  - 2026-12-14 CVE-2026-144929: Apache OFBiz: Missing Authorization in Web Analytics Configuration Enables Stored Cross-site Scripting <https://seclists.org/oss-sec/2026/q4/1153>
  - 2026-12-14 CVE-2026-111983: Apache JSPWIKI: Blog RSS may disclose ACL-protected entries <https://seclists.org/oss-sec/2026/q4/1152>
  - 2026-12-14 rsyslog: mmanon/pmdb2diag: heap out-of-bounds read/write when the MSG offset stays unset (GHSA-5ffx-w6g8-6wqj) <https://seclists.org/oss-sec/2026/q4/1151>
  - 2026-12-14 CVE-2026-146862: Apache Airflow: Execution API: deferred-task trigger kwargs stored unencrypted in the metadata database <https://seclists.org/oss-sec/2026/q4/1150>
  - 2026-12-14 CVE-2026-146861: Apache Airflow: DagWarnings API leaks code from co-located Dags the user cannot read <https://seclists.org/oss-sec/2026/q4/1149>
  - … 3 more: `python3 tools/plan_sweep.py <run-id> --items oss-security`
notes …s about a day or less, so the probe marks it partial when it falls short: read the openwall day index for the rest. Cite the openwall or seclists message URL. | 2026-12-03 (platform review): the month index https://www.openwall.com/lists/oss-security/<YYYY>/<MM>/ reads cleanly with extract and lists every post of the month (from the demoted duplicate openwall-oss-security, 2026-12-02T2049Z-intel).

## picus-security-blog — Picus Security Blog [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.picussecurity.com/resource/blog · recipe `sitemap https://www.picussecurity.com/sitemap.xml --prefix https://www.picussecurity.com/resource/blog/`
probe: new, 3 unseen in-window item(s) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-14 how ai finds critical web server zero days nemesiis and artex <https://www.picussecurity.com/resource/blog/how-ai-finds-critical-web-server-zero-days-nemesiis-and-artex> [covered? artex → 2026-10-30/vapor-panda-artex-agentic-campaign-foreign-ministries (publisher not cited, dated after its last update); artex → 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse (publisher not cited, dated after its last update)]
  - 2026-12-14 best ai red teaming tools in 2027 open source options compared <https://www.picussecurity.com/resource/blog/best-ai-red-teaming-tools-in-2027-open-source-options-compared>
  - 2026-12-14 cve 2026 142748 nemesiis asp net unauthenticated rce explained <https://www.picussecurity.com/resource/blog/cve-2026-142748-nemesiis-asp-net-unauthenticated-rce-explained> [covered? CVE-2026-142748 → 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net (publisher not cited, older than its last update)] [listed before: its lastmod moved, not a new post]
notes …urce` lists the posts. | 2026-12-02 (platform review, v4.40): health_cmd is a sitemap scoped to the publication path, so plan_sweep probes this feedless source and source_health reads the same listing

## censys-advisories — Censys (rapid-response advisories) [standard/active, new, lookback 26 h, bridge, rel B]
url https://censys.com/advisory/n-able-n-central/ · recipe `sitemap https://censys.com/advisory-sitemap.xml --prefix https://censys.com/advisory/`
probe: new, 1 unseen in-window item(s) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-14 cve 2026 141111 <https://censys.com/advisory/cve-2026-141111/> [covered? CVE-2026-141111 → 2026-12-12/netscaler-adc-and-gateway-bulletin-ctx697390-four-critical (publisher not cited, dated after its last update)]
notes …itemap. | 2026-12-06 health_cmd: the advisory sitemap (184 pages, dated by lastmod) makes the record probeable; the record URL stays one advisory page. Prompted by the 2026-12-06T0355Z-intel retro R5.

## broadcom-vmware-security-advisories — Broadcom security advisories (VMware VMSA, Tanzu, Symantec, CA enterprise software) [standard/active, new, lookback 26 h, api, rel A]
url https://support.broadcom.com/web/ecx/security-advisory?segment=VC · recipe `broadcom 20 --feed`, probed as `broadcom 20 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 2 unseen in-window item(s), 1 whose every CVE an entry covers
  - 2026-12-14 Data Center Security Manager Security Update for Java4Shell (Critical, 0 CVEs, revised 2026-12-14, first published 2026-12-11) <https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39958>
  - 2026-12-14 Symantec Endpoint Protection Security Update for PHPAfterShell (Critical, 0 CVEs, revised 2026-12-14, first published 2026-12-08) <https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39925>
notes … `extract`. Symantec's and some IMS ones redirect to a Broadcom sign-in (2026-12-03: 39897, 39845, 39632): the listing line is the lead, the CVE's EUVD record or the product's KB article the citation.

## ubuntu-usn — Ubuntu Security Notices (Canonical) [standard/active, new, lookback 26 h, rss, rel A]
url https://ubuntu.com/security/notices · feed https://ubuntu.com/security/notices/rss.xml
probe: new, 10 unseen in-window item(s) · the feed reaches back only to 2026-12-14T09:03Z: read the listing for what the source published between the lookback start and then
  - 2026-12-14 USN-9800-1: uutils coreutils vulnerabilities <https://ubuntu.com/security/notices/USN-9800-1>
  - 2026-12-14 USN-9799-1: OpenCV vulnerabilities <https://ubuntu.com/security/notices/USN-9799-1>
  - 2026-12-14 USN-9792-1: Pango vulnerabilities <https://ubuntu.com/security/notices/USN-9792-1>
  - 2026-12-14 USN-9798-1: WavPack vulnerabilities <https://ubuntu.com/security/notices/USN-9798-1>
  - 2026-12-14 USN-9796-1: nginx vulnerabilities <https://ubuntu.com/security/notices/USN-9796-1>
  - 2026-12-14 USN-9797-1: Puppet vulnerabilities <https://ubuntu.com/security/notices/USN-9797-1>
  - 2026-12-14 USN-9794-1: GNU binutils vulnerability <https://ubuntu.com/security/notices/USN-9794-1>
  - 2026-12-14 USN-9795-1: Mbed TLS vulnerabilities <https://ubuntu.com/security/notices/USN-9795-1>
  - 2026-12-14 USN-9793-1: GCC vulnerability <https://ubuntu.com/security/notices/USN-9793-1>
  - 2026-12-14 USN-9791-1: Samba vulnerability <https://ubuntu.com/security/notices/USN-9791-1>
notes … kernel rows the store covers (Java4Shell USNs of 2026-11-18, nginx USN-9159-1 of 2026-11-19). The RSS feed parses with dated items on the direct transport; the per-CVE page https://ubuntu.com/security/CVE-<id> lists fixed builds per release and reads with `extract`. | 2026-11-24 intel fire (v4.25): promoted candidate to active: cited by 3 or more distinct runs (state digest sources.promotion_due)

## debian-security-tracker — Debian Security Tracker [standard/active, new, lookback 26 h, bridge, rel A]
url https://security-tracker.debian.org/tracker/ · feed https://www.debian.org/security/dsa · recipe `extract https://security-tracker.debian.org/tracker/CVE-2026-99362`
probe: new, 2 unseen in-window item(s)
  - 2026-12-14 DSA-6713-1 gst-plugins-bad1.0 - security update <https://lists.debian.org/debian-security-announce/2026/msg00636.html>
  - 2026-12-14 DSA-6712-1 network-manager-sstp - security update <https://lists.debian.org/debian-security-announce/2026/msg00635.html>
notes …6-12-14 (S1): lists.debian.org and www.debian.org DSA pages answer extract with a proof-of-work challenge; extract security-tracker.debian.org/tracker/DSA-<n>-1 lists the DSA's CVEs and fixed version.

## euvd-exploited-vendor-watch — ENISA EUVD vendor watch (exploited edge, file-transfer, remote-access, webmail, print, identity, collaboration and AI-serving products without a feed) [standard/active, new, lookback 26 h, api, rel A]
url https://euvd.enisa.europa.eu/search · recipe `enisa-euvd vendor Progress Software SolarWinds Roundcube Fortra Juniper Networks Barracuda Networks BeyondTrust Commvault Cleo CrushFTP Gladinet SimpleHelp RARLAB CyberArk Nextcloud Moodle Jenkins PaperCut Ubiquiti SmarterTools geoserver Ping Identity Omnissa ownCloud ONLYOFFICE TrueConf Sangoma FreePBX Hikvision Ahsay Kentico BerriAI langflow --days 7 --feed`, probed as `enisa-euvd vendor Progress Software SolarWinds Roundcube Fortra Juniper Networks Barracuda Networks BeyondTrust Commvault Cleo CrushFTP Gladinet SimpleHelp RARLAB CyberArk Nextcloud Moodle Jenkins PaperCut Ubiquiti SmarterTools geoserver Ping Identity Omnissa ownCloud ONLYOFFICE TrueConf Sangoma FreePBX Hikvision Ahsay Kentico BerriAI langflow --days 7 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 1 unseen in-window item(s)
  - 2026-12-15 ONLYOFFICE: ONLYOFFICE Document Server · 1 CVE(s) CVE-2026-152084 · max 5.3 <https://github.com/ONLYOFFICE/DocumentServer/blob/master/CHANGELOG.md>
notes …ne-security-advisories), so the earlier remark that Zoho is covered through manageengine-metal no longer holds. Thirty-three vendors read in 14 s and listed 15 advisories for the 7 days to 2026-12-07.

## teamviewer-security-bulletins — TeamViewer Security Bulletins (teamviewer.com) [standard/candidate, new, lookback 26 h, bridge, rel A]
url https://www.teamviewer.com/en/resources/trust-center/security-bulletins/ · recipe `sitemap https://www.teamviewer.com/en/resources/trust-center/security-bulletins/ 20 --prefix https://www.teamviewer.com/en/resources/trust-center/security-bulletins/tv-`
probe: new, 1 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  TV-2026-1018 — Security Advisory: TeamViewer Response to Microsoft .NET Framework / ASP.NET Vulnerability CVE-2026-142748 (“NemesIIS”) <https://www.teamviewer.com/en/resources/trust-center/security-bulletins/tv-2026-1018/> [covered? CVE-2026-142748 → 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net (publisher not cited); teamviewer → 2026-12-10/cve-2026-125690-teamviewer-clients-network-code-execution (publisher cited)]
notes … since the last fire's read. `extract <bulletin URL>` reads each bulletin, and the listing's table prints each bulletin's date, CVEs, CVSS and affected products. Promote after three contributing runs.

## ccb-belgium — Centre for Cybersecurity Belgium (CCB) [standard/active, rotation, lookback 26 h, bridge, rel A]
url https://ccb.belgium.be/advisories
notes …ct. | 2026-10-25 (S1): `extract https://ccb.belgium.be/advisories` returns only date lines without titles or hrefs; the raw `url` fetch exposes /advisories/<slug> hrefs and each warning page then reads with `extract`. | 2026-12-06 extract and url --direct 403 (Akamai), WebFetch 403; `fetch_source.py url <advisories URL>` without --direct (reader fallback) lists /advisories/<slug> hrefs with dates.

## msrc-blog — Microsoft Security Response Center (MSRC) [standard/active, rotation, lookback 26 h, bridge, rel A]
url https://www.microsoft.com/en-us/msrc/blog
notes …d 0 bytes in a probe when the jina key pool answered HTTP 402; retry after the pool is refilled or read posts with `extract`. | 2026-12-03 (platform review, v4.64): fetch_method webfetch -> bridge: the health check reads it inside the container (extract+direct), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## enisa-euvd window (read by the planner: do not fetch the listings again)
Triage these lines like probe items: drill a record only when its product and mechanics can clear PD-11(b) (exploited, or pre-auth RCE on an exposed edge class with a public PoC and verified scanning, or mechanics that force the timeline, on a product the constituency runs), through the vendor advisory its record references. A CVE already in cves_seen is covered ground: `coverage_lookup.py check` before treating it as new.
critical (9.0+) published 2026-12-14T00:55 to 2026-12-15T03:55 UTC: 57 record(s), 57 with no CVE in cves_seen, 4 of them already triaged by an earlier fire
  - Google: 12 records, max 9.6, Google Chrome; Google MCP Toolbox · CVE-2026-115487, CVE-2026-141700, CVE-2026-141701, CVE-2026-141702, CVE-2026-141707, CVE-2026-141714, CVE-2026-141741, CVE-2026-141742, CVE-2026-147929, CVE-2026-147933, CVE-2026-147938, CVE-2026-148023 · ref https://chromereleases.googleblog.com/2026/12/stable-channel-update-for-desktop.html (a vendor batch: read the vendor's own bulletin, not each record)
  - BaaRai: 6 records, max 9.4, BaaRai ARTEX · CVE-2026-151883, CVE-2026-151906, CVE-2026-151911, CVE-2026-151915, CVE-2026-151921, CVE-2026-151925 · ref https://github.com/BaaRai/ARTEX/security/advisories/GHSA-hcmg-76vw-8c4v (a vendor batch: read the vendor's own bulletin, not each record)
  - TRENDnet: 4 records, max 10.0, TRENDnet TEW-635BRM · CVE-2026-151115, CVE-2026-151116, CVE-2026-151117, CVE-2026-151118 · ref https://vuldb.com/vuln/457272 (a vendor batch: read the vendor's own bulletin, not each record)
  - EUVD-2026-155652 CVE-2026-107101 9.2 · Trellix HX Console 10.0.5 and all prior versions · published 2026-12-14T19:34 · ref https://support.trellix.com/s/article/000015975 · An authentication bypass via host header injection vulnerability, exists in HX version 10.0.5. It leads to the attacker 
  - EUVD-2026-155651 CVE-2026-107105 9.2 · Trellix HX Console 10.0.5 and all prior versions · published 2026-12-14T19:31 · ref https://support.trellix.com/s/article/000015975 · An unauthenticated remote attacker with access to an HX Console 10.0.5, may send specially-crafted data to the HX consol
  - EUVD-2026-155649 CVE-2026-13403 10.0 · Trellix HX Console 10.0.5 and all prior versions · published 2026-12-14T19:30 · ref https://support.trellix.com/s/article/000015975 · An unauthenticated user executes arbitrary commands on the Trellix HX Console 10.0.5, it exposes a PDF generation endpoi
  - EUVD-2026-155163 CVE-2026-142142 9.0 · fabrikar.com Fabrik extension for Joomla 5.0.0-5.5.0; fabrikar.com Fabrik extension for Joomla 1.0.0-4.7.9 · published 2026-12-14T12:26 · ref https://www.fabrikar.com/ · Joomla Extension - fabrikar.com - Remote code execution via user placeholders in evaluated templates in Fabrik 1.0.0-4.7
  - EUVD-2026-155169 CVE-2026-145514 9.2 · fabrikar.com Fabrik extension for Joomla 5.0.0-5.5.0; fabrikar.com Fabrik extension for Joomla 1.0.0-4.7.9 · published 2026-12-14T12:30 · ref https://www.fabrikar.com/ · Joomla Extension - fabrikar.com - Unauthenticated SQL injection in form and list processing in Fabrik 1.0.0-4.7.9, 5.0.0
  - EUVD-2026-155195 CVE-2026-145515 9.2 · fabrikar.com Fabrik extension for Joomla 1.0.0-4.7.9 · published 2026-12-14T12:36 · ref https://www.fabrikar.com/ · Joomla Extension - fabrikar.com - Privilege escalation via Juser plugin in Fabrik 1.0.0-4.7.9 - The Juser form plugin di
  - EUVD-2026-155584 CVE-2026-151682 9.1 · ? · published 2026-12-14T17:12 · ref https://access.redhat.com/security/cve/CVE-2026-133354 · Source review identified potential custom-host authorization bypass in Automation Orchestrator Operator. A tenant-contro
  - EUVD-2026-155583 CVE-2026-151681 9.9 · ? · published 2026-12-14T17:12 · ref https://access.redhat.com/security/cve/CVE-2026-133354 · Source review identified potential unauthorized operator installation in Automation Portal Operator. A tenant-created po
  - EUVD-2026-155991 CVE-2026-145393 9.8 · Apple macOS <27.3; Apple macOS <15.8.4; Apple macOS <26.7.4 · published 2026-12-14T21:22 · ref https://support.apple.com/en-us/150143 · A validation issue was addressed with improved input sanitization. This issue is fixed in macOS Golden Gate 27.3, macOS 
  - EUVD-2026-155784 CVE-2026-132473 9.8 · Apple macOS <27.3 · published 2026-12-14T21:21 · ref https://support.apple.com/en-us/150143 · A path handling issue was addressed with improved validation. This issue is fixed in macOS Golden Gate 27.3. A remote at
  - EUVD-2026-156082 CVE-2026-151342 9.4 · D-Link DIR-600L 2.17b02 · published 2026-12-14T22:15 · ref https://vuldb.com/vuln/457378 · A vulnerability was detected in D-Link DIR-600L 2.17b02. This affects an unknown function of the file /etc/services/INET
  - EUVD-2026-156078 CVE-2026-151308 9.5 · D-Link DCS-6501LH 3.03.02 · published 2026-12-14T22:00 · ref https://vuldb.com/vuln/457377 · A security vulnerability has been detected in D-Link DCS-6501LH 3.03.02. The impacted element is the function aoni_produ
  - EUVD-2026-155112 CVE-2026-151105 10.0 · Fanvil V64 2.12.17.4; Fanvil V64 2.12.17.3; Fanvil V64 2.12.17.1 · published 2026-12-14T11:00 · ref https://vuldb.com/vuln/457252 · A vulnerability was detected in Fanvil V64 up to 2.12.17.7/2.12.26.1. This vulnerability affects unknown code of the com
  - EUVD-2026-155105 CVE-2026-151104 10.0 · Fanvil i16S 2.12.19; Fanvil i16S 2.12.12; Fanvil i16S 2.12.2 · published 2026-12-14T10:45 · ref https://vuldb.com/vuln/457251 · A security vulnerability has been detected in Fanvil i16S up to 2.12.19. This affects an unknown part of the file /custo
  - EUVD-2026-155676 CVE-2026-150291 9.3 · aws DefectDetectionApplication <d02a182b · published 2026-12-14T20:17 · ref https://github.com/awslabs/DefectDetectionApplication/commit/d02a182b · Reliance on a user-modifiable identity attribute in a security decision in the Edge CV Portal in AWS Defect Detection Ap
  - EUVD-2026-155672 CVE-2026-150126 9.3 · aws DefectDetectionApplication <d02a182b · published 2026-12-14T20:13 · ref https://github.com/awslabs/DefectDetectionApplication/commit/d02a182b · Authorization bypass through a user-controlled bucket name in the Edge CV Portal in AWS Defect Detection Application bef
  - EUVD-2026-155130 CVE-2026-135912 9.8 · Apache Software Foundation Apache CXF 4.0.0 <4.1.10; Apache Software Foundation Apache CXF <3.6.14; Apache Software Foundation Apache CXF 4.2.0 <4.2.5 · published 2026-12-14T11:32 · ref https://github.com/apache/cxf/commit/bfb81ca9f977f5ba8d63fdb94d3812730d257c4b · Apache CXF’s JMS transport refuses inbound ObjectMessages unless allowObjectMessages is enabled, but it always read inbo
  - EUVD-2026-155117 CVE-2026-151106 10.0 · BlackVue K970X Plus 1.003 · published 2026-12-14T11:15 · ref https://vuldb.com/vuln/457253 · A flaw has been found in BlackVue K970X Plus 1.003. This issue affects the function main of the file /res/System/www/bla
  - EUVD-2026-155563 CVE-2026-147453 9.2 · Eclipse Foundation · published 2026-12-14T17:34 · ref https://github.com/eclipse-ee4j/mojarra/commit/278a8a4456fad50bb867bbf907bc49ddd2210e29 · In Eclipse Mojarra versions 2.3.3.102 through 4.0.31, 4.1.0 through 4.1.22 and 5.0.0-M1 through 5.0.0-M14, the Facelets 
  - EUVD-2026-155133 CVE-2026-151108 9.3 · MSI Gaming App 6.2.0.98 · published 2026-12-14T11:45 · ref https://vuldb.com/vuln/457255 · A vulnerability was found in MSI Gaming App 6.2.0.98. The affected element is an unknown function in the library WinRing
  - EUVD-2026-155280 CVE-2026-144899 9.2 · NACEX module for PrestaShop versions prior to the latest one · published 2026-12-14T12:14 · ref https://www.incibe.es/en/incibe-cert/notices/aviso/multiple-vulnerabilities-nacex-module-prestashop · Exposure of sensitive information in the log files of the NACEX module for PrestaShop. The module stores NACEX service l
  - EUVD-2026-156029 CVE-2026-129920 9.2 · NI InstrumentStudio <27.0.0; NI grpc-device ≤2.20.0 · published 2026-12-14T21:33 · ref https://www.ni.com/en/support/security/available-critical-and-security-updates-for-ni-software/2026/heap-based-buffer-overflow-vulnerability-in-ni-grpc-sideband.html · There is a heap-based buffer overflow vulnerability in NI grpc-sideband due to a missing length validation when moniker 
  - EUVD-2026-155499 CVE-2026-133833 9.1 · Progress ShareFile Storage Zones Controller 6.0.0 ≤6.0.3 · published 2026-12-14T16:03 · ref https://support.sharefile.com/s/article/Security-vulnerability-fix-for-ShareFile-Storage-Zones-Controller-5-x-and-6-x-November-2026 · In Progress ShareFile Storage Zones Controller v6.0.0 through v6.0.3, insufficient verification of the authenticity of W
  - EUVD-2026-155315 CVE-2026-151156 10.0 · Ruijie ReyeeOS 2.248 · published 2026-12-14T13:45 · ref https://vuldb.com/vuln/457287 · A security vulnerability has been detected in Ruijie ReyeeOS 2.248. Impacted is an unknown function of the component Eas
  - EUVD-2026-155071 CVE-2026-121015 9.3 · Shiptimize for WooCommerce ≤3.1.86 · published 2026-12-14T09:08 · ref https://patchstack.com/database/wordpress/plugin/shiptimize-for-woocommerce/vulnerability/wordpress-shiptimize-for-woocommerce-plugin-3-1-86-sql-injection-vulnerability?_s_id=cve · Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') vulnerability in Shiptimize Shiptim
  - EUVD-2026-155894 CVE-2026-151302 10.0 · Tenda W18E 16.01.0.23(5258) · published 2026-12-14T21:15 · ref https://vuldb.com/vuln/457374 · A vulnerability was identified in Tenda W18E 16.01.0.23(5258). This issue affects some unknown processing of the compone
  - EUVD-2026-155460 CVE-2026-151641 9.4 · ToolJet <4.0.11-lts · published 2026-12-14T14:54 · ref https://github.com/ToolJet/ToolJet/commit/da88215992127126b3b6523df7ea236fbf09ac63 · ToolJet before 4.0.11-lts contains an sql injection vulnerability that allows builder accounts to execute SQL as the Too
  - EUVD-2026-155025 CVE-2026-150795 10.0 · Totolink A950RG 4.1.2cu.5268_B20221104; Totolink A950RG 4.1.2cu.5204_B20210112 · published 2026-12-14T05:00 · ref https://vuldb.com/vuln/457147 · A vulnerability was found in TOTOLINK A950RG 4.1.2cu.5204_B20210112/4.1.2cu.5268_B20221104. This affects an unknown func
  - EUVD-2026-156087 CVE-2026-151973 9.3 · net-snmp 5.10.pre2 <5.10.rc2 · published 2026-12-14T22:23 · ref https://github.com/net-snmp/net-snmp/security/advisories/GHSA-6wr7-vrc6-9j96 · Net-SNMP snmpd 5.10.pre2 before 5.10.rc2 contains a missing authorization vulnerability where Linux builds lacking netli
  - EUVD-2026-155031 CVE-2026-150804 9.4 · open-gsd gsd-core 1.3; open-gsd gsd-core 1.16; open-gsd gsd-core 1.14 · published 2026-12-14T06:00 · ref https://vuldb.com/vuln/457159 · A security flaw has been discovered in open-gsd gsd-core up to 1.24.0. This impacts the function createStateIO of the fi
  - EUVD-2026-155314 CVE-2026-151563 9.3 · XWiki Pro Macros 1.23.2 <1.31.3 · published 2026-12-14T13:43 · ref https://github.com/xwikisas/xwiki-pro-macros/security/advisories/GHSA-2m38-cvpc-75xg · XWiki Pro Macros is a set of macros for XWiki. Pro Macros is not bundled with XWiki Standard by default and must be inst
  - triaged and dropped by 2026-12-14T0355Z-intel (4, not covered since): CVE-2026-151154 (FusionPBX), CVE-2026-151181 (Yurunsoft YurunHttp), CVE-2026-151184 (Yurunsoft YurunHttp), CVE-2026-151155 (NASA SBN-Client). Re-open one only on a new fact (exploitation, a vendor advisory, a PoC).
exploited listing, updated in the window: 3 record(s)
  - EUVD-2026-139792 CVE-2026-140097 9.1 · vitejs · published 2026-11-30T22:25 · exploited since 2026-12-11 · ref https://github.com/vitejs/vite/security/advisories/GHSA-p4f5-76q4-ffq7 · Vite is a frontend tooling framework for JavaScript. From 4.0.0 until 6.4.6, 7.3.8, 8.1.7, 8.2.5, and 8.3.7 in Vite, and · in cves_seen since 2026-12-12
  - EUVD-2026-153468 CVE-2026-105519 8.1 · Microsoft · published 2026-12-10T19:17 · exploited since 2026-12-10 · ref https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-105519 · Improper resolution of path equivalence in Microsoft Internet Information Services allows an unauthorized attacker to ex · in cves_seen since 2026-12-11
  - EUVD-2026-149816 CVE-2026-142748 9.8 · Microsoft · published 2026-12-08T17:59 · exploited since 2026-12-09 · ref https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-142748 · Improper control of generation of code ('code injection') in .NET Framework allows an unauthorized attacker to execute c · in cves_seen since 2026-12-10

# Revised advisories behind covered entries — 21 changed of 262 watched (0 seeded, 1 unreadable, 1 gone, 2 partial, 233 unchanged)

Each page below is cited by the named entry and changed since the fire named read it. The fresh read is in this run's cache: `fetch_source.py --run <run-id> --grep '<term>' cached <URL>` prints its matching passages without a download (for a page shown `read as` a twin, pass the twin URL). Triage each on its added lines first: return an `update-of:<entry-id>` item only when the change moves what a defender does (exploitation status or attribution, a fixed version or its date added or replaced, a product or version moved into or out of the affected list, severity, a workaround withdrawn), after checking the entry does not already carry it, and name the revision as the page prints it. A line marked `!` is the publisher's own revision note, a dated note saying what the revision added or a row moving products or fixes: a clause resting on what it added names that revision and its date, and it is never churn until you have checked every product and version it names against the entry's wording. Navigation, styling and re-dated boilerplate are dropped. Removed lines are counted, never stored (a snapshot keeps line hashes only, so no file holds the old text): compare the added lines with the entry's own wording, and `--grep` the cached page for the rest (`fetch_source.py --run <run-id> --grep '<regex>' cached <URL>`). Record the outcome in one source_ledger row `{ id: revision-watch, attempted: true, in_horizon_items: <changed>, returned: <items>, note: "<host>: <one-word reason>; …" }`.

## https://access.redhat.com/hydra/rest/securitydata/cve/CVE-2026-99362.json
entries 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root · +127/−1 lines since 2026-12-14T0355Z-intel (2026-12-14)
  + "affected_release": [
  + "product_name": "Red Hat Enterprise Linux 10.0 Extended Update Support",
  + "product_name": "Red Hat Enterprise Linux 10.2 Extended Update Support",
  + "product_name": "Red Hat Enterprise Linux 8.4 Advanced Mission Critical Update Support",
  + "product_name": "Red Hat Enterprise Linux 8.4 Extended Update Support Long-Life Add-On",
  + "product_name": "Red Hat Enterprise Linux 8.6 Advanced Mission Critical Update Support",
  + "product_name": "Red Hat Enterprise Linux 8.6 Extended Update Support Long-Life Add-On",
  + "product_name": "Red Hat Enterprise Linux 8.8 Telecommunications Update Service",
  + … 119 more added lines (read the cached page)

## https://cert-portal.siemens.com/productcert/html/ssa-774070.html
entries 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · +2/−1 lines since 2026-12-11T0355Z-intel (2026-12-11)
  ! | V1.2 (2026-12-14): | Added SENTRON Powermanager V8, V9, and V10 to the list of affected products |
  + | Current Version: | V1.2 |

## https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-139792
entries 2026-12-12/cve-2026-140097-vite-dev-server-request-injection-reads · +1/−1 lines since 2026-12-13T1406Z-audit (2026-12-13)
  + Assigner: GitHub_M. Published Nov 30, 2026, 10:25:25 PM, updated Dec 14, 2026, 1:59:12 PM.

## https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-152097
entries 2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path · +3/−3 lines since 2026-12-13T1406Z-audit (2026-12-13)
  + Assigner: fortinet. Published Dec 9, 2026, 9:58:39 PM, updated Dec 14, 2026, 10:13:54 AM.
  + Affected products: Fortinet FortiWeb 7.4.10 ≤7.4.13; Fortinet FortiWeb 8.0.2 ≤8.0.5; Fortinet FortiWeb 7.2.12; Fortinet FortiWeb 7.6.5 ≤7.6.9.
  + An improper limitation of a pathname to a restricted directory ('path traversal') vulnerability in Fortinet FortiWeb 8.0.2 through 8.0.5, FortiWeb 7.6.5 through 7.6.9, FortiWeb 7.4.10 through 7.4.13, FortiWeb 7.2.12 may 

## https://fortiguard.fortinet.com/psirt/FG-IR-26-280
entries 2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path · +8/−1 lines since 2026-12-11T0355Z-intel (2026-12-11)
  + ## Virtual Patch
  ! 2026-12-14: updated affected version
  + | FortiWeb 7.4 | 7.4.10 through 7.4.13 | Upgrade to 7.4.14 or above |
  + ## Acknowledgement
  + Internally discovered and reported by Gwendal Guegniaud of the Fortinet Product Security team with the use of the frontier AI model: Claude Mythos.
  + No
  + ## Timeline
  + 2026-12-09: Initial publication

## https://hol.org/blog/cve-2026-126124-ivanti-itsm-rce
entries 2026-12-13/cve-2026-126124-ivanti-it-service-management-unauthenticated · +6/−4 lines since 2026-12-14T0355Z-intel (2026-12-14)
  + date_modified: "2026-12-15" # JSON-LD dateModified
  + [CVE-2026-126124 live advisoryAffected packages, fixed versions, CISA KEV status, and EPSS scores.Open advisory](https://hol.org/guard/security/cves/CVE-2026-126124)
  + [HOL Stack RadarFilter active KEV & critical CVEs across your exact vendor stack.Open Stack Radar](https://hol.org/security/radar)
  + ## Continue on HOL Security & Plugins
  + [Live CVE RSS feed](https://hol.org/security/feeds/cves.xml)
  + [HOL Guard DesktopFree local supply-chain & AI-agent protection for Windows, macOS, and Linux.Download free](https://hol.org/guard/download?source_surface=blog_bridge)

## https://kubiobuilder.com/security-incident-dec-5th/
entries 2026-12-07/extendthemes-plugin-vendor-feeds-poisoned-kubio-and-seven · +2/−2 lines since 2026-12-13T1406Z-audit (2026-12-13)
  + date_modified: "2026-12-14" # JSON-LD dateModified
  + [https://static-assets.kubiobuilder.com/security/kubio-incident-check.zip](https://static-assets.kubiobuilder.com/security/kubio-incident-check.zip)

## https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-105519 (read as https://api.msrc.microsoft.com/sug/v2.0/en-US/vulnerability/CVE-2026-105519)
entries 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw · +3/−1 lines since 2026-12-13T0356Z-intel (2026-12-13)
  + "latestRevisionDate": "2026-12-14T08:00:00-08:00",
  + "revisionDate": "2026-12-14T08:00:00-08:00",
  + "version": 2.2

## https://previdian.com/CVE-2026-145705
entries 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · +30/−17 lines since 2026-12-14T0355Z-intel (2026-12-14)
  + Updated 15 Dec 2026
  + date_modified: "2026-12-14" # JSON-LD dateModified
  + Affected products include Microsoft / Windows 10 Version 1809 and 11 other products, including affected before \*.
  + Ethereum blockchain explorer and search engine Etherscan disclosed on Monday that some of its servers were compromised by exploiting two recently disclosed security flaws in Microsoft ASP.NET and Internet Information Ser
  + Ethereum blockchain explorer and search engine Etherscan disclosed on Monday that some of its servers were compromised by exploiting two recently disclosed security flaws in Microsoft ASP.NET and Internet Information Ser
  + Ravie LakshmananDec 14, 2026Cybersecurity News / Hacking A lot of security advice boils down to checking who sent you something. This week, that wouldn't have helped much. Attackers used a plugin’s own notice board to sp
  + 1. 10:21 UTC ### KEV confirmed by The Hacker News Exploitation attempts reported by an external source
  + 2. 19:21 UTC ### KEV confirmed by Palo Alto Unit42 Exploitation attempts reported by an external source
  + … 22 more added lines (read the cached page)

## https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-nginx-nov-2026-e8jska2s
entries 2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws · +6/−3 lines since 2026-12-10T0355Z-intel (2026-12-10)
  + [CSCwx92289](https://bst.cloudapps.cisco.com/bugsearch/bug/CSCwx92289)3.5 Patch 5 (Dec 2026) IOS Software Not affected - IOS XE Software Not affected - IOS XR Software Not affected - MDS 9000 Series Multilayer Switches N
  + 26.08-01 (Dec 2026)Vulnerability Management (formerly Kenna.VM) Affected 1.30.7 (Nov 2026) Webex Assistant for Meetings Affected 1.15.16 (Nov 2026) Webex Calling Affected Cloud remediated - no customer action required. W
  + - For information about [fixed software releases](https://sec.cloudapps.cisco.com/security/center/resources/security_vulnerability_policy.html#fixes), consult the Cisco bugs identified in the [Affected Products](https://
  + In all cases, customers should ensure that the devices to be upgraded contain sufficient memory and confirm that current hardware and software configurations will continue to be supported properly by the new release. If 
  ! - Version Description Section Status Date 1.11 Updated fixed release information for Webex Calling and Webex Meetings. Added IOS to Priority Products. Affected Products Interim 2026-DEC-14 1.10 Updated fixed release info
  + When [considering software upgrades](https://sec.cloudapps.cisco.com/security/center/resources/security_vulnerability_policy.html#fixes), customers are advised to regularly consult the advisories for Cisco products, whic

## https://security-tracker.debian.org/tracker/CVE-2026-99362
entries 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root · +2/−1 lines since 2026-12-12T0356Z-intel (2026-12-12)
  + | | forky | 7.3.8-1 | fixed |
  + | | sid | 7.3.9-1 | fixed |

## https://socradar.io/blog/us-government-exploitation-nemesiis-cve-2026-142748/
entries 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · +2/−2 lines since 2026-12-13T1406Z-audit (2026-12-13)
  + The files record access to the web servers themselves, with no sign of lateral movement, Active Directory compromise, [ransomware](https://socradar.io/glossary/ransomware/) or bulk data theft. Three details widen the ris
  + A second public NemesIIS tool, documented in Chinese, was cloned into its own folder and copied into the working directory. From there, the operator built **their own variants**: [WAF](https://socradar.io/glossary/web-ap

## https://ubuntu.com/security/CVE-2026-99362
entries 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root · +67/−10 lines since 2026-12-11T0355Z-intel (2026-12-11)
  + Last updated 14 December 2026
  + | | 16.04 LTS xenial | Vulnerable work in progress in 4.15.0-275.287\~16.04.2 |
  + | | 24.04 LTS noble | Vulnerable work in progress in 7.0.0-56.56\~24.04.1 |
  + | | 18.04 LTS bionic | Vulnerable work in progress in 4.15.0-1187.193 |
  + | | 24.04 LTS noble | Vulnerable work in progress in 6.8.0-1076.82 |
  + | | 18.04 LTS bionic | Vulnerable work in progress in 4.15.0-1203.216 |
  + | | 18.04 LTS bionic | Vulnerable work in progress in 5.4.0-1174.185\~18.04.1 |
  + | | 16.04 LTS xenial | Vulnerable work in progress in 4.15.0-1203.216\~16.04.1 |
  + … 59 more added lines (read the cached page)

## https://unit42.paloaltonetworks.com/nemesiis-cve-2026-142748/
entries 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · +36/−35 lines since 2026-12-14T0355Z-intel (2026-12-14)
  ! *Updated Dec 14, 2026 at 2:00 p.m. PT to address minor grammatical errors.*
  + date_modified: "2026-12-14" # meta article:modified_time
  + We observed an attacker exploiting CVE-2026-142748 to deploy ransomware to a vulnerable Exchange server. The file extension .sorry and ransom note match the Sorry ransomware family, which emerged in 2026.
  + Palo Alto Networks recommends immediate patching of all three vulnerabilities in accordance with vendor guidance. We further recommend the synchronized rotation of [ASP.NET](https://asp.net) machineKeys. Table 1 below li
  + | CVE-2026-145705 | Out-of-Bounds Read | Windows http.sys driver across Windows 10 (versions 1809, 21H2 and 22H2), Windows 11 (versions 24H2, 25H2, 26H1 and 26H2), and Windows Server (2019, 2022 and 2025) systems, partic
  + CVE-2026-105519 is a distinct flaw from NemesIIS and requires an additional patch released on Dec. 10, 2026, to mitigate.
  + On Dec. 12, 2026, we observed an attacker exploiting CVE-2026-142748 to deploy ransomware to a vulnerable Exchange server. The .sorry file extension and the ransom note match the [Sorry ransomware family](https://www.wat
  + A single exploit request carries the attack from initial access to encryption, with no additional manual threat actor activity or prior reconnaissance. Encryption can begin within seconds of exploitation.
  + … 28 more added lines (read the cached page)

## https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/
entries 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · +8/−7 lines since 2026-12-13T1406Z-audit (2026-12-13)
  + date_modified: "2026-12-14" # JSON-LD dateModified
  + On December 10 an operator ran reconnaissance on servers worldwide and collected credentials from some of them (clustering confidence: medium). Its tools are named after the vulnerability: a script called nemesis\_collec
  + - Patch and restart. Install the December 2026 .NET Framework update for
  + [CVE-2026-142748](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-142748) and the Windows cumulative update for [CVE-2026-145705](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-145705) , th
  + - cs-uri-stem containing both aspnet\_webadmin and Shared+Sub+New, with a traversal into ==Windows/WinSxS/x86\_netfx4-aspnet\_webadmin\_b03f5f7f11d50a3a\_*none*/default.aspx. Attackers try about 50 build paths; on the se
  + - App-pool cmd.exe redirecting output to %TEMP%\o, o\_\*.txt, KB.tmp or nms.txt.
  + - A Zoom-signed zoom.exe running from a W folder under a temp directory, or from %APPDATA%, with WINMM.dll in the same folder.
  + - Script output matching -P-RUN| or -PROC|.

## https://www.bitdefender.com/en-us/blog/businessinsights/technical-advisory-nemesiis-rce-in-iis-and-aspnet-framework-cve-2026-142748
entries 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · +1/−1 lines since 2026-12-13T1406Z-audit (2026-12-13)
  + **Find unpatched servers across your fleet.** We prepared two queries for [<u>Live Search</u>](https://techzone.bitdefender.com/en/security-layers/detection/live-search.html), the GravityZone feature that runs osquery (S

## https://www.upwind.io/blog/java4shell-what-we-know-now-and-what-comes-next/
entries 2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce · +7/−7 lines since 2026-12-06T1406Z-audit (2026-12-06)
  + author: Yonatan Lewkowicz Updated
  + description: "Update: OpenJDK, Oracle, and Calif have now published. This post reflects the official advisories, Calif's full write-up, and our own lab results."
  + date_modified: "2026-12-14" # meta article:modified_time
  + To learn more about how Upwind finds exposed Java workloads and detects exploitation at runtime, [schedule a demo](https://content.upwind.io/contact).
  + url: https://www.upwind.io/blog/java4shell-what-we-know-now-and-what-comes-next/
  + date_published: "2026-11-17" # meta article:published_time
  + # Java4Shell: What We Know Now and What Comes Next

## https://security.business.xerox.com/wp-content/uploads/2026/12/Xerox-Security-Bulletin-XRX26-023-for-NemesIIS-CVE-2026-142748.pdf
entries 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · +0/−11 lines since 2026-12-14T0355Z-intel (2026-12-14) · no signal words

## https://security.paloaltonetworks.com/CVE-2026-0342
entries 2026-12-10/cve-2026-0342-palo-alto-networks-pan-os-saml-signature-flaw · +3/−3 lines since 2026-12-13T1406Z-audit (2026-12-13) · no signal words
  + | [PAN-OS 11.2](https://www.paloaltonetworks.com/network-security/pan-os) | \< 11.2.4-h26 \< 11.2.7-h26 \< 11.2.10-h20 \< 11.2.13-h7 \< 11.2.16-h4 | >= 11.2.4-h26 >= 11.2.7-h26 >= 11.2.10-h20 >= 11.2.13-h7 >= 11.2.16-h4 
  + | [PAN-OS 11.1](https://www.paloaltonetworks.com/network-security/pan-os) | \< 11.1.4-h41 \< 11.1.6-h43 \< 11.1.7-h15 \< 11.1.10-h39 \< 11.1.13-h19 \< 11.1.16-h8 | >= 11.1.4-h41 >= 11.1.6-h43 >= 11.1.7-h15 >= 11.1.10-h39
  + | [PAN-OS 10.2](https://www.paloaltonetworks.com/network-security/pan-os) | \< 10.2.7-h42 \< 10.2.10-h46 \< 10.2.13-h30 \< 10.2.16-h15 \< 10.2.18-h16 | >= 10.2.7-h42 >= 10.2.10-h46 >= 10.2.13-h30 >= 10.2.16-h15 >= 10.2.1

## https://securitydocs.business.xerox.com/wp-content/uploads/2026/11/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v6.pdf
entries 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november · +0/−11 lines since 2026-12-14T0355Z-intel (2026-12-14) · no signal words

## https://securitydocs.business.xerox.com/wp-content/uploads/2026/11/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v7.pdf
entries 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november · +0/−11 lines since 2026-12-14T0355Z-intel (2026-12-14) · no signal words

Gone (HTTP 404 or 410: the publisher removed or moved the page, a dead citation the quality audit repoints, so open one only when its entry's fix or exploitation status rests on it alone): https://watchtowr.com/intelligence/php-cve-2026-115560-faq/ (2026-11-20/php-8-5-13-release-fpm-request-smuggling-session-flaws)

Unreadable this fire (the snapshot keeps the last good read; open one by hand only when its entry's exploitation or fix status rests on it): https://security-advisory.acronis.com/advisories/SEC-12645 (script shell)

Re-rendered (almost no line matches the last read: a new layout or reader, re-seeded, not compared; open one by hand only when its entry's fix or exploitation status rests on it): https://horizon3.ai/attack-research/disclosures/cve-2026-102489-zammad-session-leak-rce/ (2026-10-02/zammad-cve-2026-102489-102490-exploited-divd-breach); https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/dsa-2023-08-01/ (2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack); https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/dsa-2025-03-01/ (2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack); https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/dsa-2026-12-01/ (2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack)

2 GitHub advisories came back without the API record their snapshot carries: not compared this fire, their last full snapshots stand. Nothing to open.

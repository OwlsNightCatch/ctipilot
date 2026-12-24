# Your mission (S1)

Which vulnerabilities entered *confirmed* in-the-wild exploitation in-window? Which new flaws carry the imminent-exploitation profile (pre-auth RCE on an exposed edge class plus a public PoC plus verified scanning, or mechanics that force the timeline)? A flaw the regular patch cycle handles is a one-line drop. For every scheduled multi-product release in the window (Patch Tuesday, Oracle, SAP, Adobe, Fortinet, Ivanti, Cisco bundles, a CERT's multi-product bundle), which CVEs are exploited, publicly disclosed, or pre-auth network-reachable at CVSS ≥ 9.0? Each returns as an item or with a one-line drop reason, read from the vendor's own structured table (risk matrix, CSAF, update guide: for Microsoft one `msrc triage <YYYY-Mon>` prints every row at this bar, v4.115, and for Oracle one `oracle triage <YYYY-Mon>`, v4.117). Did a vendor or CERT revise an advisory a recent entry cites, or one behind an entry that still marks a CVE no-patch (replaced hotfix, new exploitation status, incomplete fix)? The revision watch at the end of your slice answers it mechanically: every cited advisory that changed since an earlier fire read it, with the lines the publisher added. Each one that moves what a defender does is an `update-of` item. Watchlisted products (the definition's § Organization watchlist duties). Shape: exploitation ground truth first (KEV, EUVD), then advisories and exploit research. Every candidate CVE pivots to the vendor advisory for component, prerequisites, affected and fixed versions, exploitation status with the named cluster, and passages.

# Slice S1 — 47 records (window 26 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row). An item marked `[covered? <term> → <entry>]` names a story that in-window entry carries (its parenthesis: whether the entry cites this publisher, and whether the item is dated after the entry's last update, v4.122): open it only when its title promises a development the entry lacks, which an uncited publisher or a later date makes likely (`coverage_lookup.py check` prints the entry), and when the term is a false match, triage it as new. A mark reading `<CVE> (older entry)` names an entry outside the coverage window that carries the CVE: news on it is most likely a development, an update record on that entry when it clears PD-11.

## advisories-ncsc-nl — NCSC-NL — Security Advisories [essential/active, essential, lookback 26 h, rss, rel A]
url https://advisories.ncsc.nl/rss/advisories
probe: new, 2 unseen in-window item(s)
  - 2026-12-23 NCSC-2026-0596 [1.00] [M/H] Kwetsbaarheden verholpen in Adobe Photoshop <https://advisories.ncsc.nl/advisory?id=NCSC-2026-0596>
  - 2026-12-23 NCSC-2026-0595 [1.00] [M/H] Kwetsbaarheden verholpen in Adobe Experience Manager en Adobe Experience Manager Forms <https://advisories.ncsc.nl/advisory?id=NCSC-2026-0595>
notes …orking read. | 2026-12-05 v4.67: `extract https://advisories.ncsc.nl/advisory?id=<id>` reads the advisory through its CSAF and caches it under that URL; `ncsc-nl csaf <id>` caches the same text there.

## anssi-fr — ANSSI / CERT-FR [essential/active, essential, lookback 26 h, api, rel A]
url https://www.cert.ssi.gouv.fr/ · feed https://www.cert.ssi.gouv.fr/feed/
probe: new, 2 unseen in-window item(s)
  - 2026-12-23 Vulnérabilité dans Evidian Web Access Manager (23 décembre 2026) <https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1751/>
  - 2026-12-23 Vulnérabilité dans MongoDB Ops Manager (23 décembre 2026) <https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1752/>
notes …record every fire instead of waiting for rotation (40 dated items, newest 2026-12-01). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## bsi-de — BSI Germany — CERT-Bund WID [essential/active, essential, lookback 26 h, rss, rel A]
url https://wid.cert-bund.de/content/public/securityAdvisory/rss · recipe `bsi-rss --hours 48 --feed`, probed as `bsi-rss --hours 48 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 31 unseen in-window item(s)
  - 2026-12-23 [NEU] [hoch] Camunda: Mehrere Schwachstellen (WID-SEC-2026-5518) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5518>
  - 2026-12-23 [NEU] [hoch] TeamViewer Full Client: Mehrere Schwachstellen ermöglichen Privilegieneskalation (WID-SEC-2026-5517) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5517> [covered? teamviewer → 2026-12-10/cve-2026-125690-teamviewer-clients-network-code-execution (publisher not cited, dated after its last update)]
  - 2026-12-23 [NEU] [hoch] Proxmox Virtual Environment: Mehrere Schwachstellen (WID-SEC-2026-5516) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5516> [covered? proxmox → 2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw (publisher not cited, dated after its last update)]
  - 2026-12-23 [NEU] [mittel] Kibana: Mehrere Schwachstellen (WID-SEC-2026-5502) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5502>
  - 2026-12-23 [NEU] [hoch] OpenProject: Mehrere Schwachstellen (WID-SEC-2026-5515) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5515>
  - 2026-12-23 [NEU] [hoch] SOS GmbH JobScheduler: Mehrere Schwachstellen (WID-SEC-2026-5514) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5514>
  - 2026-12-23 [NEU] [hoch] n8n: Mehrere Schwachstellen (WID-SEC-2026-5513) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5513>
  - 2026-12-23 [NEU] [hoch] QEMU: Mehrere Schwachstellen (WID-SEC-2026-5512) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5512>
  - 2026-12-23 [NEU] [UNGEPATCHT] [hoch] OpenJPEG: Mehrere Schwachstellen (WID-SEC-2026-5511) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5511>
  - 2026-12-23 [NEU] [mittel] HAProxy : Mehrere Schwachstellen ermöglichen Denial of Service (WID-SEC-2026-5510) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5510>
  - 2026-12-23 [NEU] [mittel] GNU Emacs: Mehrere Schwachstellen ermöglichen Codeausführung (WID-SEC-2026-5509) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5509>
  - 2026-12-23 [NEU] [hoch] Red Hat OpenShift GitOps: Mehrere Schwachstellen (WID-SEC-2026-5508) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5508>
  - … 19 more: `python3 tools/plan_sweep.py <run-id> --items bsi-de`
notes …ortal URL>` reads a WID-SEC advisory through its CSAF (notes, products, CVEs, references, revision history) and caches it under the portal URL entries cite; `bsi-csaf <id>` caches the same text there.

## cert-eu — CERT-EU [essential/active, essential, lookback 26 h, api, rel A]
url https://cert.europa.eu/publications/security-advisories · feed https://cert.europa.eu/publications/security-advisories-rss
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-21

## cert-pl — CERT Polska / NASK [essential/active, essential, lookback 26 h, rss, rel A]
url https://cert.pl/en/news/ · feed https://cert.pl/en/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-23 Vulnerabilities in DRIMO CMS software <https://cert.pl/en/posts/2026/12/CVE-2026-123821/>
notes … publisher's content, not a recipe fault. | 2026-12-20 2026-12-20 audit: RSS current (newest item 2026-12-18); no window entry cites it because its window items were CVE disclosures in niche products.

## cisa-advisories — CISA Cybersecurity Advisories [essential/active, essential, lookback 26 h, bridge, rel A]
url https://www.cisa.gov/news-events/cybersecurity-advisories · feed https://www.cisa.gov/cybersecurity-advisories/all.xml · recipe `cisa csaf-recent 10`
probe: new, 1 unseen in-window item(s)
  - 2026-12-23 CISA Adds Four Known Exploited Vulnerabilities to Catalog <https://www.cisa.gov/news-events/alerts/2026/12/23/cisa-adds-four-known-exploited-vulnerabilities-catalog>
notes …02 it carries the 2026-11-30 agentic-framework alert and the KEV-addition alerts, so no separate alerts feed is needed. The direct read works again, and the probe swept it as quiet in the 13:25Z fire.

## cisa-kev — CISA Known Exploited Vulnerabilities Catalog [essential/active, essential, lookback 26 h, api, rel A]
url https://www.cisa.gov/known-exploited-vulnerabilities-catalog
notes ….08.18 and the four 2026-08-18 additions; the feed path works when every cisa.gov HTML path 403s. | 2026-09-30 (v4.18): KEV stays on `cisa-kev`, which reads in-container with no reader. CLAUDE.md now allows WebFetch on cisa.gov pages that have no structured recipe (news, alerts, directives), so the older 'Do NOT call WebFetch on cisa.gov' line applies to the KEV feed only. (2026-09-30T0634Z-audit)

## enisa-euvd — ENISA EU Vulnerability Database (EUVD) [essential/active, essential, lookback 26 h, api, rel A]
url https://euvd.enisa.europa.eu/ · recipe `enisa-euvd window --hours 48`
notes …ads the window itself with `fetch_source.py enisa-euvd window --hours <window>` (the search API paged, every record at 9.0+ published in the window plus the exploited listing's updates, compact rows) and closes slice.S1.md with it, CVEs already in cves_seen folded. The `recent` listings return eight rows each and are a spot check only. Drill a row through the vendor advisory its record references.

## ncsc-ch-security-hub — NCSC Switzerland — Cyber Security Hub (CSH) / GovCERT.ch [essential/active, essential, lookback 26 h, api, rel A]
url https://security-hub.ncsc.admin.ch/#/dashboard · recipe `ncsc-csh recent 1 --json`, probed as `ncsc-csh recent 60 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-21

## ncsc-uk — NCSC UK [essential/active, essential, lookback 26 h, bridge, rel A]
url https://www.ncsc.gov.uk/section/keep-up-to-date/reports-advisories · feed https://www.ncsc.gov.uk/api/1/services/v1/all-rss-feed.xml
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-16

## watchtowr — watchTowr Labs [essential/active, essential, lookback 26 h, rss, rel B]
url https://labs.watchtowr.com/ · feed https://labs.watchtowr.com/rss/
probe: quiet, 0 unseen in-window item(s) — newest item 2026-11-05
notes …26-11-05, a quiet publisher); the intelligence FAQ on PHP CVE-2026-115560 the 2026-11-20 PHP entry cited now answers 404 and the /intelligence/ listing no longer lists it, so the entry was re-sourced.

## fortinet-psirt — Fortinet FortiGuard PSIRT advisories [essential/active, essential, lookback 26 h, rss, rel A]
url https://fortiguard.fortinet.com/psirt · feed https://filestore.fortinet.com/fortiguard/rss/ir.xml
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-14

## msrc-update-guide — Microsoft Security Response Center, Security Update Guide [essential/active, essential, lookback 26 h, api, rel A]
url https://msrc.microsoft.com/update-guide · recipe `msrc recent 10`, probed as `msrc recent 60 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: quiet, 0 unseen in-window item(s), 1 already cited — 1 in-window item(s), all already cited or triaged by an earlier fire

## paloalto-psirt — Palo Alto Networks Security Advisories [essential/active, essential, lookback 26 h, rss, rel A]
url https://security.paloaltonetworks.com/ · feed https://security.paloaltonetworks.com/rss.xml
probe: quiet, 0 unseen in-window item(s), 2 already cited — 2 in-window item(s), all already cited or triaged by an earlier fire

## aikido-security — Aikido Security (aikido.dev) [standard/active, new, lookback 26 h, rss, rel B]
url https://www.aikido.dev/blog · feed https://www.aikido.dev/blog/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-23 How to defend against ARTEX AI attacks: what to fix, what to watch and where to set traps <https://www.aikido.dev/blog/how-to-defend-against-artex-ai-attacks>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## mysites-guru — mySites.guru (Joomla/WordPress fleet security) [standard/active, new, lookback 26 h, rss, rel B]
url https://mysites.guru/blog/ · feed https://mysites.guru/rss.xml
probe: new, 4 unseen in-window item(s)
  - 2026-12-23 HikaShop 6.8.6 Fixes a PayPal Express Flaw That Mixed Guests Up With Customers <https://mysites.guru/blog/hikashop-6-8-6-security-release/>
  - 2026-12-23 EasyDiscuss 5.0.18 Security Release: Stored XSS and Attachment Fixes <https://mysites.guru/blog/easydiscuss-5-0-18-security-release/>
  - 2026-12-23 Quix 6.5.2 Removes a File Manager Script With No Login Check <https://mysites.guru/blog/quix-6-5-2-security-release/>
  - 2026-12-23 YOOtheme Pro 5.0.60 Fixes a Critical Flaw That Needs No Login: 5.0.59 Is Not Safe <https://mysites.guru/blog/yootheme-pro-5-0-60-security-release/>
notes …udits (2026-07-26, 08-02, 08-24) recovered a miss from this stream. `https://mysites.guru/rss.xml` returns HTTP 200 with dated items over direct transport (verified 2026-08-24). Do NOT re-pin to jina.

## pwn-ai — PWN.AI (Nigusu Kasahun) [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://pwn.ai/blog/ · recipe `sitemap https://pwn.ai/sitemap.xml --prefix https://pwn.ai/blog/`
probe: new, 3 unseen in-window item(s), 1 already cited, 6 triaged and dropped by an earlier fire (`--items pwn-ai` lists them) — an earlier fire's probe listed every unseen page: each lastmod moved on an old page, a revision or a re-save, so open one only where a revision would matter (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-24 the search for agi through security and novelity <https://pwn.ai/blog/the-search-for-agi-through-security-and-novelity> [listed before: its lastmod moved, not a new post]
  - 2026-12-24 select your own origin spoofing chrome s address bar with native ui <https://pwn.ai/blog/select-your-own-origin-spoofing-chrome-s-address-bar-with-native-ui> [listed before: its lastmod moved, not a new post]
  - 2026-12-23 cve 2025 54322 zeroday unauthenticated root rce affecting 70 000 hosts <https://pwn.ai/blog/cve-2025-54322-zeroday-unauthenticated-root-rce-affecting-70-000-hosts> [listed before: its lastmod moved, not a new post]
notes …e health check reads it inside the container (extract+direct), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## searchlight-cyber — Searchlight Cyber [standard/active, new, lookback 26 h, bridge, rel B]
url https://slcyber.io/research-center/ · recipe `sitemap https://www.slcyber.io/sitemap.xml --prefix https://www.slcyber.io/research/`
probe: new, 1 unseen in-window item(s) — an earlier fire's probe listed every unseen page: each lastmod moved on an old page, a revision or a re-save, so open one only where a revision would matter (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-23 nemesiis writeup <https://www.slcyber.io/research/nemesiis-writeup> [covered? nemesiis → 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net (publisher not cited, dated after its last update)] [listed before: its lastmod moved, not a new post]
notes …: the health check reads it inside the container (health_cmd), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## shadowserver — Shadowserver Foundation — News & Insights [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.shadowserver.org/news-insights/ · recipe `sitemap https://www.shadowserver.org/wp-sitemap-posts-ss_news-1.xml`
probe: new, 1 unseen in-window item(s) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-23 nemesiis cve 2026 142748 nearly 2 weeks on a look back at the data <https://www.shadowserver.org/news/nemesiis-cve-2026-142748-nearly-2-weeks-on-a-look-back-at-the-data/> [covered? CVE-2026-142748 → 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net (publisher not cited, dated after its last update)]
notes …: the health check reads it inside the container (health_cmd), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## snyk-research — Snyk Security Research [standard/active, new, lookback 26 h, rss, rel B]
url https://snyk.io/blog/ · feed https://snyk.io/blog/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-23 Machine-Speed Attacks Need Machine-Speed Defense: Snyk Partners with CMU CyLab <https://snyk.io/blog/snyk-partners-with-cmu-cylab/>
notes …2026-09-29: rss_url pinned to https://snyk.io/blog/feed/ (fetch_method is rss but the feed lived only in the notes, so it never reached the research slice). (2026-09-29 operator-directed setup review)

## socket-dev-blog — Socket Security (socket.dev blog) [standard/active, new, lookback 26 h, rss, rel B]
url https://socket.dev/blog · feed https://socket.dev/api/blog/feed.atom
probe: new, 2 unseen in-window item(s)
  - 2026-12-23 pyxcp Supply Chain Compromise Uncovers Widespread Malware Distribution Across GitHub <https://socket.dev/blog/pyxcp-compromise?utm_medium=feed>
  - 2026-12-23 6 Malicious Chrome Extensions Pose as Rust Game Companions to Steal Steam Sessions <https://socket.dev/blog/rust-steam-chrome-extensions?utm_medium=feed>
notes … (S4): `extract https://socket.dev/blog/litellm-attack-timeline` returns only the first paragraph (852 chars, article body is client-rendered); WebFetch read the full post. Recipe note for the record.

## tenable-research — Tenable Research [standard/active, new, lookback 26 h, rss, rel B]
url https://www.tenable.com/blog · feed https://feeds.feedburner.com/tenable/qaXL
probe: new, 1 unseen in-window item(s)
  - 2026-12-23 Oh SnApigee! How a vulnerability chain left customer data exposed in Google Cloud’s API gateway <https://www.tenable.com/blog/oh-snapigee-how-a-vulnerability-chain-left-customer-data-exposed-in-google-clouds-api-gateway>
notes …with zero static post links, but the shell itself advertises the real feed: rss_url set to https://feeds.feedburner.com/tenable/qaXL (verified: 10 full-body dated items). fetch_method switched to rss.

## trail-of-bits — Trail of Bits [standard/active, new, lookback 26 h, rss, rel B]
url https://blog.trailofbits.com/ · feed https://blog.trailofbits.com/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-23 It’s 10 p.m. Do you know what your crypto is doing? <https://blog.trailofbits.com/2026/12/23/its-10-p.m.-do-you-know-what-your-crypto-is-doing/>
notes …he blog.trailofbits.com host. | 2026-10-17 (2026-10-17T0256Z-intel): S1: `feed https://blog.trailofbits.com/feed/ 10` reads direct with dates; rss_url pinned and fetch_method switched webfetch -> rss.

## wiz-blog — Wiz Research Blog [standard/active, new, lookback 26 h, rss, rel B]
url https://www.wiz.io/blog · feed https://www.wiz.io/feed/rss.xml
probe: new, 2 unseen in-window item(s)
  - 2026-12-23 Cyber Incident Velocity in the Age of AI-Enabled Attackers <https://www.wiz.io/blog/ai-cyber-incident-trends-data>
  - 2026-12-23 Santa’s Second List: Which AI Agents Are Naughty or Nice? <https://www.wiz.io/blog/naughty-nice-list-ai-agents>
notes …led. | 2026-12-23 2026-12-23T0355Z-intel: the cloud-threat-landscape feed stops at 2026-10-21 while the site feed carries posts of 2026-12-17, so rss_url now points at https://www.wiz.io/feed/rss.xml.

## tp-link-omada-psirt — TP-Link / Omada Networks PSIRT [standard/candidate, new, lookback 26 h, bridge, rel A]
url https://support.omadanetworks.com/en/bulletin/?bulletinsResourceTypeIdList=1111 · recipe `enisa-euvd vendor TP-Link --days 7 --feed`, probed as `enisa-euvd vendor TP-Link --days 7 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 1 unseen in-window item(s)
  - 2026-12-23 TP-Link Systems Inc.: TP-Link Systems Inc. Tapo RV20 Max; TP-Link Systems Inc. Tapo RV20 Max Plus; TP-Link Systems Inc. Tapo RV30 Max Plus · 3 CVE(s) CVE-2026-155258, CVE-2026-155259, CVE-2026-155260  <https://www.tp-link.com/us/support/download/>
notes …days, one item per advisory they cite (health_cmd). EUVD carries a CNA's records within hours of the advisory and at any score, where the S1 EUVD window stops at 9.0. Read the advisory the item links.

## ibm-support-security-bulletins — IBM Support security bulletins [standard/active, new, lookback 26 h, bridge, rel A]
url https://www.ibm.com/support/pages/security-bulletin-ibm-mq-vulnerable-unauthenticated-remote-code-execution-cve-2026-10747 · recipe `enisa-euvd vendor IBM --days 7 --feed`, probed as `enisa-euvd vendor IBM --days 7 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 26 unseen in-window item(s)
  - 2026-12-23 IBM: IBM CPDS · 1 CVE(s) CVE-2025-13517 · max 7.5 <https://www.ibm.com/support/pages/node/7301467>
  - 2026-12-23 IBM: IBM Cloud Pak for Data · 1 CVE(s) CVE-2026-6814 · max 4.9 <https://www.ibm.com/support/pages/node/7301565>
  - 2026-12-23 IBM: IBM Cloud Pak for Data · 1 CVE(s) CVE-2026-155723 · max 9.1 <https://www.ibm.com/support/pages/node/7301955>
  - 2026-12-23 IBM: IBM ContextForge MCP Gateway · 1 CVE(s) CVE-2026-130564 · max 7.4 <https://www.ibm.com/support/pages/node/7300255>
  - 2026-12-23 IBM: IBM ContextForge MCP Gateway · 1 CVE(s) CVE-2026-128883 · max 8.1 <https://www.ibm.com/support/pages/node/7300252>
  - 2026-12-23 IBM: IBM ContextForge MCP Gateway · 1 CVE(s) CVE-2026-127068 · max 8.5 <https://www.ibm.com/support/pages/node/7300250>
  - 2026-12-23 IBM: IBM PowerVM Hypervisor · 1 CVE(s) CVE-2026-80111 · max 4.2 <https://www.ibm.com/support/pages/node/7301557>
  - 2026-12-23 IBM: IBM PowerVM Hypervisor · 1 CVE(s) CVE-2026-118361 · max 8.0 <https://www.ibm.com/support/pages/node/7300771>
  - 2026-12-23 IBM: IBM PowerVM Hypervisor · 1 CVE(s) CVE-2026-80100 · max 6.4 <https://www.ibm.com/support/pages/node/7301558>
  - 2026-12-23 IBM: IBM PowerVM Hypervisor · 1 CVE(s) CVE-2026-107673 · max 6.8 <https://www.ibm.com/support/pages/node/7301559>
  - 2026-12-23 IBM: IBM PowerVM Hypervisor · 1 CVE(s) CVE-2026-107344 · max 7.5 <https://www.ibm.com/support/pages/node/7300777>
  - 2026-12-23 IBM: IBM DB2 · 1 CVE(s) CVE-2026-150023 · max 6.5 <https://www.ibm.com/support/pages/node/7301360>
  - … 14 more: `python3 tools/plan_sweep.py <run-id> --items ibm-support-security-bulletins`
notes …| 2026-12-07 (platform review, v4.96): health_cmd set so the planner probes this record mechanically, tested live: IBM's EUVD records (28 in the 14 days to 2026-12-07), like the other feedless PSIRTs.

## atlassian-security-advisories — Atlassian Security Advisories & Bulletins (Data Center / Server products) [standard/active, new, lookback 26 h, bridge, rel A]
url https://confluence.atlassian.com/security/security-advisories-bulletins-1236937381.html · feed https://jira.atlassian.com/sr/jira.issueviews:searchrequest-rss/temp/SearchRequest.xml?jqlQuery=labels%3Dsecurity+order+by+created+desc&tempMax=50
probe: new, 1 unseen in-window item(s)
  - 2026-12-23 [CONFSERVER-104686] DoS (Denial of Service) ws Dependency in Confluence Data Center <https://jira.atlassian.com/browse/CONFSERVER-104686>
notes …c Jira as RSS, the security-labelled issues newest first (one ticket per product and flaw, with its CVE and fixed versions, the tickets the monthly bulletin collects). Cite the bulletin or the ticket.

## cccs-alerts — Canadian Centre for Cyber Security, alerts and advisories feed [standard/active, new, lookback 26 h, rss, rel A]
url https://www.cyber.gc.ca/en/alerts-advisories · feed https://www.cyber.gc.ca/api/cccs/atom/v1/get?feed=alerts_advisories&lang=en
probe: new, 5 unseen in-window item(s)
  - 2026-12-23 MongoDB security advisory (AV26-1301) <https://cyber.gc.ca/en/alerts-advisories/mongodb-security-advisory-av26-1301>
  - 2026-12-23 Adobe security advisory (AV26-1300) <https://cyber.gc.ca/en/alerts-advisories/adobe-security-advisory-av26-1300>
  - 2026-12-23 PHP Group security advisory (AV26-1299) <https://cyber.gc.ca/en/alerts-advisories/php-group-security-advisory-av26-1299>
  - 2026-12-23 HPE security advisory (AV26-1298) <https://cyber.gc.ca/en/alerts-advisories/hpe-security-advisory-av26-1298>
  - 2026-12-23 TeamViewer security advisory (AV26-1297) <https://cyber.gc.ca/en/alerts-advisories/teamviewer-security-advisory-av26-1297> [covered? teamviewer → 2026-12-10/cve-2026-125690-teamviewer-clients-network-code-execution (publisher not cited, dated after its last update)]
notes …raw HTML with the text inside. | 2026-10-09 (2026-10-09T0255Z-intel): promoted candidate to active: cited by published entries from the promotion-due count in the state digest (sources.promotion_due).

## jfrog-security-research — JFrog Security Research [standard/active, new, lookback 26 h, rss, rel B]
url https://research.jfrog.com/ · feed https://research.jfrog.com/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-23 Hugging Face's Commit History Exposed an Attacker's AI Infrastructure Testing Lab <https://research.jfrog.com/post/hf-commit-history-exposed-an-attackers-ai-infrastructure-testing-lab/>
notes …d article bodies read with `extract`. Candidate: promote to active after 3 contributing runs. | 2026-10-29: promoted to active (promotion_due: cited by published entries from 3 or more distinct runs).

## veeam-kb-security — Veeam Knowledge Base (security bulletins) [standard/active, new, lookback 26 h, rss, rel A]
url https://www.veeam.com/knowledge-base.html?type=security · feed https://www.veeam.com/services/open/kb/rss-feed
probe: new, 1 unseen in-window item(s)
  - 2026-12-23 Red Hat OpenStack: Changed Block Tracking and Snapshot Consistency Across Volumes <https://www.veeam.com/kb4946>
notes …f works (`feed https://www.veeam.com/services/open/kb/rss-feed 10` returns dated items) and carries the 'Vulnerabilities Resolved in ...' bulletins among them, so content_scope is set to general-news.

## oss-security — oss-security mailing list (openwall.com) [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.openwall.com/lists/oss-security/ · feed https://seclists.org/rss/oss-sec.rss
probe: new, 15 unseen in-window item(s) · the feed reaches back only to 2026-12-23T23:59Z: read the listing for what the source published between the lookback start and then
  - 2026-12-24 Apache Artemis: 17 CVEs fixed in 2.58.0 <https://seclists.org/oss-sec/2026/q4/1311>
  - 2026-12-24 JSON-Schema-Validate versions before 0.9.3 for Perl (5 CVEs) <https://seclists.org/oss-sec/2026/q4/1310>
  - 2026-12-24 CVE-2026-158693: URI::Template versions from 0.14_01 before 0.25 for Perl allow checks on template values to be bypassed via NFKC normalization before percent-encoding <https://seclists.org/oss-sec/2026/q4/1309>
  - 2026-12-24 CVE-2026-130487: JSON::YY versions before 0.07 for Perl allow stack exhaustion via unbounded recursion when decoding deeply nested JSON <https://seclists.org/oss-sec/2026/q4/1308>
  - 2026-12-24 CVE-2026-149924: HTTP::Promise versions before 0.8.0 for Perl free the headers of a request still in use when cloning it to follow a redirect <https://seclists.org/oss-sec/2026/q4/1307>
  - 2026-12-24 BenchProctor 2026.12.23: Scorer 3.0.0, broken-check vulnerable cases, and C/C++ sanitizer verification <https://seclists.org/oss-sec/2026/q4/1306>
  - 2026-12-24 Lemonldap-NG-Portal for Perl (14 CVEs) <https://seclists.org/oss-sec/2026/q4/1305>
  - 2026-12-24 Lemonldap-NG-Common for Perl (2 CVEs) <https://seclists.org/oss-sec/2026/q4/1304>
  - 2026-12-24 CVE-2026-158426: Dist::AutomationPolicy versions before 0.2.3 for Perl allow a policy file to set the path it is saved to via a filename key in from_json <https://seclists.org/oss-sec/2026/q4/1303>
  - 2026-12-24 rsyslog: 4 security advisories published 2026-12-23 <https://seclists.org/oss-sec/2026/q4/1302>
  - 2026-12-24 rsyslog: TLS (OpenSSL driver): wildcard permitted peers match other certificate subject fields, letting non-permitted peers connect (GHSA-cgw2-vc9c-p4g9) <https://seclists.org/oss-sec/2026/q4/1301>
  - 2026-12-24 CVE-2026-146782: Apache Beam ElasticsearchIO: Java SDK ElasticsearchIO bulk request injection <https://seclists.org/oss-sec/2026/q4/1300>
  - … 3 more: `python3 tools/plan_sweep.py <run-id> --items oss-security`
notes …s about a day or less, so the probe marks it partial when it falls short: read the openwall day index for the rest. Cite the openwall or seclists message URL. | 2026-12-03 (platform review): the month index https://www.openwall.com/lists/oss-security/<YYYY>/<MM>/ reads cleanly with extract and lists every post of the month (from the demoted duplicate openwall-oss-security, 2026-12-02T2049Z-intel).

## picus-security-blog — Picus Security Blog [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.picussecurity.com/resource/blog · recipe `sitemap https://www.picussecurity.com/sitemap.xml --prefix https://www.picussecurity.com/resource/blog/`
probe: new, 1 unseen in-window item(s) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-23 how to test ai guardrails a practical method for guardrails ai gateways and ai firewalls <https://www.picussecurity.com/resource/blog/how-to-test-ai-guardrails-a-practical-method-for-guardrails-ai-gateways-and-ai-firewalls>
notes …urce` lists the posts. | 2026-12-02 (platform review, v4.40): health_cmd is a sitemap scoped to the publication path, so plan_sweep probes this feedless source and source_health reads the same listing

## ubuntu-usn — Ubuntu Security Notices (Canonical) [standard/active, new, lookback 26 h, rss, rel A]
url https://ubuntu.com/security/notices · feed https://ubuntu.com/security/notices/rss.xml
probe: new, 10 unseen in-window item(s) · the feed reaches back only to 2026-12-23T16:11Z: read the listing for what the source published between the lookback start and then
  - 2026-12-23 USN-9923-1: GNU C Library vulnerabilities <https://ubuntu.com/security/notices/USN-9923-1>
  - 2026-12-23 USN-9916-1: libheif regression <https://ubuntu.com/security/notices/USN-9916-1>
  - 2026-12-23 USN-9905-1: Linux kernel (Xilinx) vulnerabilities <https://ubuntu.com/security/notices/USN-9905-1>
  - 2026-12-23 USN-9922-1: Linux kernel (NVIDIA Tegra) vulnerabilities <https://ubuntu.com/security/notices/USN-9922-1>
  - 2026-12-23 USN-9921-1: Linux kernel vulnerabilities <https://ubuntu.com/security/notices/USN-9921-1>
  - 2026-12-23 USN-9920-1: Linux kernel vulnerabilities <https://ubuntu.com/security/notices/USN-9920-1>
  - 2026-12-23 USN-9919-1: Linux kernel (Azure) vulnerabilities <https://ubuntu.com/security/notices/USN-9919-1>
  - 2026-12-23 USN-9918-1: Linux kernel (AWS FIPS) vulnerabilities <https://ubuntu.com/security/notices/USN-9918-1>
  - 2026-12-23 USN-9917-1: Linux kernel vulnerabilities <https://ubuntu.com/security/notices/USN-9917-1>
  - 2026-12-23 USN-9912-1: Linux kernel (Xilinx ZynqMP) vulnerabilities <https://ubuntu.com/security/notices/USN-9912-1>
notes … kernel rows the store covers (Java4Shell USNs of 2026-11-18, nginx USN-9159-1 of 2026-11-19). The RSS feed parses with dated items on the direct transport; the per-CVE page https://ubuntu.com/security/CVE-<id> lists fixed builds per release and reads with `extract`. | 2026-11-24 intel fire (v4.25): promoted candidate to active: cited by 3 or more distinct runs (state digest sources.promotion_due)

## eye-research — Eye Security Research (blog) [standard/candidate, new, lookback 26 h, rss, rel B]
url https://labs.eye.security/ · feed https://labs.eye.security/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-23 How an ARTEX case grew into tarpits.ai <https://labs.eye.security/how-tarpits-ai-started/>
notes …rity Research published the 2026-11-24 GeoServer unauthenticated code-execution disclosure that the store cites; the feed is reachable and reads cleanly with `feed https://labs.eye.security/feed/ 10`.

## debian-security-tracker — Debian Security Tracker [standard/active, new, lookback 26 h, bridge, rel A]
url https://security-tracker.debian.org/tracker/ · feed https://www.debian.org/security/dsa · recipe `extract https://security-tracker.debian.org/tracker/CVE-2026-99362`
probe: new, 2 unseen in-window item(s)
  - 2026-12-23 DSA-6731-1 spip - security update <https://lists.debian.org/debian-security-announce/2026/msg00655.html>
  - 2026-12-23 DSA-6727-2 sudo - regression update <https://lists.debian.org/debian-security-announce/2026/msg00654.html>
notes …6-12-14 (S1): lists.debian.org and www.debian.org DSA pages answer extract with a proof-of-work challenge; extract security-tracker.debian.org/tracker/DSA-<n>-1 lists the DSA's CVEs and fixed version.

## anthropic-research — Anthropic (anthropic.com/research), security research and disclosure writeups [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.anthropic.com/research · recipe `sitemap https://www.anthropic.com/sitemap.xml --prefix https://www.anthropic.com/research/`
probe: new, 1 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items anthropic-research` lists them) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-23 tools for a golden library <https://www.anthropic.com/research/tools-for-a-golden-library>
notes …ns) | 2026-12-03 (platform review): the probe reads the site's sitemap under the blog path, slug titles and lastmod dates, so a re-saved old post can show as new (take each post's date from its page).

## acronis-advisory-db — Acronis Security Advisory Database (security-advisory.acronis.com) [standard/candidate, new, lookback 26 h, rss, rel A]
url https://security-advisory.acronis.com/ · feed https://security-advisory.acronis.com/feed
probe: new, 1 unseen in-window item(s)
  - 2026-12-23 Acronis Cyber Protect Cloud Agent update C26.12 <https://security-advisory.acronis.com/updates/UPD-2612-3662-113d> [covered? acronis → 2026-12-04/acronis-backup-plugin-for-cpanel-whm-and-plesk-extension-cve (publisher cited, dated after its last update)]
notes …shell; only the jina reader renders the text), but the atom feed lists every advisory and update with title, CVE id and date, enough to triage; read the advisory text through jina when a CVE needs it.

## field-effect — Field Effect (security intelligence blog) [standard/active, new, lookback 26 h, rss, rel B]
url https://fieldeffect.com/blog · feed https://fieldeffect.com/blog/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-23 Trellix HX zero-day exploitation <https://fieldeffect.com/blog/trellix-hx-zero-day-exploitation> [covered? trellix → 2026-12-16/trellix-hx-console-10-0-5-three-unauthenticated-critical (publisher not cited, dated after its last update)]
notes …ies from 6 distinct runs (latest 2026-12-15T0355Z-intel; sources.promotion_due) | 2026-12-18 2026-12-18: declared feed /blog/feed 404s; working feed is /blog/rss.xml (items of 2026-12-17 read cleanly)

## proxmox-psa — Proxmox Server Solutions (forum.proxmox.com) [standard/active, new, lookback 29 h, rss, rel A]
url https://forum.proxmox.com/threads/proxmox-virtual-environment-security-advisories.149331/latest · feed https://forum.proxmox.com/forums/security-advisories.26/index.rss
probe: new, 2 unseen in-window item(s)
  - 2026-12-23 Proxmox Virtual Environment - Security Advisories <https://forum.proxmox.com/threads/proxmox-virtual-environment-security-advisories.149331/> [covered? proxmox → 2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw (publisher cited, dated after its last update)]
  - 2026-12-23 Proxmox Mail Gateway - Security Advisories <https://forum.proxmox.com/threads/proxmox-mail-gateway-security-advisories.149333/> [covered? proxmox → 2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw (publisher cited, dated after its last update)]
notes …ge with extract (/threads/<slug>.<id>/latest, or page-N) and list every PSA of the window, a CVE id or not. Cite the post link (/threads/<slug>.<id>/post-<id>), which extract reads as that post alone.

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
notes …rch listing returns each post's date and href with a truncated excerpt, enough to date posts and spot CVE ids. | 2026-12-20 2026-12-20 audit: WebFetch with the outbound-links template read the attack-research listing: items dated 2026-12-09 to 2026-12-14 (IIS CVE-2026-105519, NemesIIS, Cacti H3-2026-0093, WP Rocket, Jira, vCenter, Oracle EBS), current and on topic; every CVE among them is covered.

## lupovis-blog — Lupovis (blog) [standard/active, rotation, lookback 26 h, bridge, rel B]
url https://www.lupovis.io/blog
notes …he first observed second-implant detail on the Vite dev-server flaw (CVE-2026-140097) ahead of the trade press. No feed found (rss.xml, feed, feed.xml all 404); read the blog index and posts with `fetch_source.py extract <URL>`. | 2026-12-21 (2026-12-21T0355Z-intel): promoted candidate to active, cited by published entries from 3 distinct runs (latest 2026-12-12T0356Z-intel; sources.promotion_due)

## msrc-blog — Microsoft Security Response Center (MSRC) [standard/active, rotation, lookback 26 h, bridge, rel A]
url https://www.microsoft.com/en-us/msrc/blog
notes …d 0 bytes in a probe when the jina key pool answered HTTP 402; retry after the pool is refilled or read posts with `extract`. | 2026-12-03 (platform review, v4.64): fetch_method webfetch -> bridge: the health check reads it inside the container (extract+direct), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## samba-security — Samba Team security advisories (samba.org/samba/security) [standard/candidate, rotation, lookback 26 h, bridge, rel A]
url https://www.samba.org/samba/security/
notes …s with extract. | 2026-12-20 2026-12-20 (2026-12-20T0355Z-intel): /samba/security/ is a meta-refresh stub that extract follows to /samba/history/security.html; per-CVE pages /samba/security/<CVE>.html read cleanly with extract and print no date (the advisory index table and BSI/Ubuntu carry 2026-12-17). The 2026-12-17 release (eight CVEs, one pre-auth) was first published as an entry on this fire.

## vulncheck-advisories — VulnCheck advisories (CNA) [standard/active, rotation, lookback 26 h, bridge, rel B]
url https://www.vulncheck.com/advisories
notes …Added 2026-12-19T0355Z-intel: CNA records for open-source products that vendors publish only as GitHub commits (Nextcloud 2FA bypass CVE-2026-155682 in this fire). Reads with extract. | 2026-12-19 (2026-12-19T0355Z-intel): promoted candidate to active, cited by published entries from 22 distinct runs (latest 2026-12-10T0355Z-intel; sources.promotion_due)

## enisa-euvd window (read by the planner: do not fetch the listings again)
Triage these lines like probe items: drill a record only when its product and mechanics can clear PD-11(b) (exploited, or pre-auth RCE on an exposed edge class with a public PoC and verified scanning, or mechanics that force the timeline, on a product the constituency runs), through the vendor advisory its record references. A CVE already in cves_seen is covered ground: `coverage_lookup.py check` before treating it as new.
critical (9.0+) published 2026-12-23T00:55 to 2026-12-24T03:55 UTC: 55 record(s), 55 with no CVE in cves_seen
  - EUVD-2026-166430 CVE-2026-159194 9.9 · Forgejo 16.0.0 <17.0.5; Forgejo <15.0.15 · published 2026-12-24T00:12 · ref https://codeberg.org/forgejo/forgejo/src/branch/forgejo/release-notes-published/17.0.5.md · the record says "exploited in the wild" · Forgejo before 15.0.15 and 16.x before 17.0.5 allows execution of an attacker-supplied workflow with a pull_request_targ
  - IBM: 7 records, max 9.8, IBM Cloud Pak for Data; IBM Security Verify Access; IBM Verify Identity Access · CVE-2026-125351, CVE-2026-13261, CVE-2026-155723, CVE-2026-16820, CVE-2026-16995, CVE-2026-17205, CVE-2026-19495 · ref https://www.ibm.com/support/pages/node/7301955 (a vendor batch: read the vendor's own bulletin, not each record)
  - Totolink: 6 records, max 10.0, Totolink A950RG; Totolink N300RT; Totolink N350RT · CVE-2026-158533, CVE-2026-158534, CVE-2026-158535, CVE-2026-158536, CVE-2026-158544, CVE-2026-158545 · ref https://vuldb.com/vuln/464285 (a vendor batch: read the vendor's own bulletin, not each record)
  - Mitel: 4 records, max 10.0, Mitel MiVoice Business Solution Virtual Instance (MiVB SVI); Mitel micollab · CVE-2026-158912, CVE-2026-158921, CVE-2026-158923, CVE-2026-158924 · ref https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0005 (a vendor batch: read the vendor's own bulletin, not each record)
  - EUVD-2026-165990 CVE-2026-158933 9.3 · Gravitee API Management 4.4.0 <4.10.44; Gravitee API Management 4.11.0 <4.11.41; Gravitee API Management 4.12.0 <4.12.35 · published 2026-12-23T16:26 · ref https://github.com/gravitee-io/gravitee-api-management/commit/c7992a28abe898b253ba773dc1375a19728ac4bd · Gravitee API Management 4.4.0 before 4.10.44, 4.11.0 before 4.11.41, 4.12.0 before 4.12.35, 4.13.0 before 4.13.13, and 4
  - EUVD-2026-165914 CVE-2026-158883 9.3 · Gravitee API Management 4.11.0 <4.11.45; Gravitee API Management 4.13.0 <4.13.18; Gravitee API Management 4.12.0 <4.12.39 · published 2026-12-23T15:04 · ref https://github.com/gravitee-io/gravitee-api-management/commit/2faba339d0eee4a21fd3c7da6d04f463a525e955 · Gravitee API Management through 4.9.42, 4.10.x before 4.10.48, 4.11.x before 4.11.45, 4.12.x before 4.12.39, 4.13.x befo
  - EUVD-2026-165991 CVE-2026-158540 10.0 · Tenda AC8 02.03.01.90_multi · published 2026-12-23T16:30 · ref https://vuldb.com/vuln/464266 · A vulnerability was found in Tenda AC8 02.03.01.90_multi. Affected is an unknown function of the file /goform/setWizard.
  - EUVD-2026-165933 CVE-2026-158537 10.0 · Tenda FH1201 1.2.0.19(946) · published 2026-12-23T15:45 · ref https://vuldb.com/vuln/464263 · A vulnerability was detected in Tenda FH1201 1.2.0.19(946). The impacted element is the function getwebuserpwd of the fi
  - EUVD-2026-165511 CVE-2026-157121 9.3 · Thinking Software Efence ≤1.2.66 DB 55 · published 2026-12-23T07:42 · ref https://www.twcert.org.tw/tw/cp-132-11615-a370f-1.html · EFence developed by Thinking Software Technology has a SQL Injection vulnerability, allowing unauthenticated remote atta
  - EUVD-2026-165509 CVE-2026-157122 9.3 · Thinking Software Efence ≤1.2.66 DB 55 · published 2026-12-23T07:45 · ref https://www.twcert.org.tw/tw/cp-132-11615-a370f-1.html · EFence developed by Thinking Software Technology has a SQL Injection vulnerability, allowing unauthenticated remote atta
  - EUVD-2026-166056 CVE-2026-158986 9.1 · patrickhener goshs 2.0.0 <2.1.9 · published 2026-12-23T17:41 · ref https://github.com/goshs-labs/goshs/security/advisories/GHSA-qjjr-pc25-pj69 · goshs 2.0.0 before 2.1.9 contains an authentication bypass vulnerability that allows unauthenticated attackers to log in
  - EUVD-2026-166055 CVE-2026-158987 9.3 · patrickhener goshs 2.0.0 <2.1.9 · published 2026-12-23T17:41 · ref https://github.com/goshs-labs/goshs/security/advisories/GHSA-q8c9-w8wx-m36c · goshs 2.0.0 before 2.1.9 contains a missing authentication vulnerability in the Check() startup guard that allows unauth
  - EUVD-2026-166413 CVE-2026-159159 9.3 · pb33f libopenapi-validator <0.16.3 · published 2026-12-23T23:48 · ref https://github.com/pb33f/libopenapi-validator/security/advisories/GHSA-jqw8-43g9-626f · libopenapi-validator before 0.16.3 contains an authentication bypass vulnerability in ValidateHttpRequest path matching 
  - EUVD-2026-166412 CVE-2026-159160 9.3 · pb33f libopenapi-validator <0.16.3 · published 2026-12-23T23:48 · ref https://github.com/pb33f/libopenapi-validator/security/advisories/GHSA-jqw8-43g9-626f · Pb33f libopenapi-validator before 0.16.3 contains an authentication bypass vulnerability that allows unauthenticated att
  - EUVD-2026-165997 CVE-2026-158191 9.9 · ? · published 2026-12-23T17:09 · ref https://access.redhat.com/kb/7151146 · A tenant with only namespace-scoped edit can create, edit, or delete PeerPod resources custom resources in their own nam
  - EUVD-2026-165450 CVE-2026-144413 9.1 · Barn2 WooCommerce Multiple Email Recipients ≤1.2.16 · published 2026-12-23T06:43 · ref https://www.wordfence.com/threat-intel/vulnerabilities/id/d8f6237d-8542-48c1-9ba7-cdaf68d051f0?source=cve · The WooCommerce Multiple Email Recipients plugin for WordPress is vulnerable to Privilege Escalation via Account Takeove
  - EUVD-2026-165942 CVE-2026-158539 10.0 · D-Link DIR-823X 250416 · published 2026-12-23T16:15 · ref https://vuldb.com/vuln/464265 · A vulnerability has been found in D-Link DIR-823X 250416. This impacts an unknown function of the file /usr/sbin/goahead
  - EUVD-2026-165565 CVE-2026-123821 9.2 · DRIMO CMS 2.0 · published 2026-12-23T11:24 · ref https://cert.pl/posts/2026/12/CVE-2026-123821 · DRIMO CMS provides an alternative method of gaining access to the system. The functionality is executed every time a log
  - EUVD-2026-165918 CVE-2026-158879 9.3 · InsForge ≤2.3.5 · published 2026-12-23T15:04 · ref https://github.com/InsForge/InsForge/issues/2175 · InsForge through 2.3.5 contains an authentication bypass vulnerability in findOrCreateThirdPartyUser() that links OAuth 
  - EUVD-2026-165650 CVE-2026-14284 9.8 · keras-team/keras unspecified <3.12.3, 3.15.0 · published 2026-12-23T13:31 · ref https://huntr.com/bounties/98fde685-0b1d-47d0-a477-805715c3de62 · A vulnerability in keras-team/keras versions prior to 3.12.3 and 3.15.0 allows for arbitrary code execution when deseria
  - EUVD-2026-166250 CVE-2026-159120 9.2 · MongoDB, Inc. Ops Manager 8.0.0 <8.0.25; MongoDB, Inc. Ops Manager 7.0.0 <7.0.23 · published 2026-12-23T21:31 · ref https://www.mongodb.com/docs/ops-manager/current/release-notes/application/#ops-manager-server-900 · A flaw in password reset handling in the Ops Manager login service can expose a valid password reset credential to an un
  - EUVD-2026-165671 CVE-2026-19235 9.8 · Mysoft Dijital Dönüşüm A.Ş. Kargo CRM 03.045 <04.0268 · published 2026-12-23T13:46 · ref https://siberguvenlik.gov.tr/guvenlik-bildirimleri/detay/tr-26-1808 · Improper neutralization of special elements used in an SQL command ('SQL injection') vulnerability in Mysoft Dijital Dön
  - EUVD-2026-165355 CVE-2026-158145 9.4 · Panabit Smart Application Gateway TANGr7p10 · published 2026-12-23T04:30 · ref https://vuldb.com/vuln/463926 · A vulnerability was identified in Panabit Smart Application Gateway TANGr7p10. Affected by this vulnerability is an unkn
  - EUVD-2026-165390 CVE-2026-139968 9.3 · Six Apart Ltd. Movable Type Premium Advanced Edition 2.21; Six Apart Ltd. Movable Type patch: 9.3.3; Six Apart Ltd. Movable Type Premium Advanced Edition patch: 9.3.3 · published 2026-12-23T05:52 · ref https://movabletype.org/news/2026/12/mt-933-released.html · Movable Type contains a code injection vulnerability, which may allow a remote unauthenticated attacker to execute arbit
  - EUVD-2026-165634 CVE-2026-158779 9.3 · Smart Gateways B.V. Smart Meter Gateway ≤2026120201 · published 2026-12-23T12:24 · ref https://www.zeroscience.mk/#/advisories/ZSL-2026-6040 · Smart Gateways Smart Meter Gateway firmware through 2026120201 contains a default credentials vulnerability that allows 
  - EUVD-2026-166397 CVE-2026-159174 9.3 · Tanq16 local-content-share ≤37 · published 2026-12-23T23:48 · ref https://github.com/Tanq16/local-content-share/pull/57 · Tanq16 local-content-share through 37 contains a path traversal vulnerability in the /raw/, /download/, /delete/, /edit/
  - EUVD-2026-165712 CVE-2026-19180 9.4 · XONA CSG 5.3.0 · published 2026-12-23T14:18 · ref https://www.xonasystems.com/advisories/xsa-2026-002 · Missing authentication for critical function vulnerability in XONA CSG. This issue affects CSG: 5.3.0.
  - EUVD-2026-165503 CVE-2026-133008 9.8 · Yordam Bilişim Teknoloji Dan. Eğit. ve Elekt. Sist. San. Tic. A.Ş. Yordam Medya Arşiv Yönetim Otomasyonu <V.2.1.3 · published 2026-12-23T08:15 · ref https://siberguvenlik.gov.tr/guvenlik-bildirimleri/detay/tr-26-1807 · Unrestricted upload of file with dangerous type vulnerability in Yordam Bilişim Teknoloji Dan. Eğit. Ve Elekt. Sist. San
  - EUVD-2026-166062 CVE-2026-155818 9.3 · Zbtlink WG3526 26.08.08; Zbtlink Z8103AX 26.08.06 · published 2026-12-23T18:28 · ref https://www.zbtlink.com/products/wg3526-smart-wifi-wireless-router-4g-dual-band-gigabit-long-range-router-with-sim-card · Zbtlink WG3526 firmware 26.08.08 and Zbtlink Z8103AX firmware 26.08.06 contain an unauthenticated OS command injection i
  - EUVD-2026-166420 CVE-2026-159153 9.3 · blacklight platypush <1.4.2 · published 2026-12-23T23:49 · ref https://github.com/blacklight/platypush/security/advisories/GHSA-8722-g7jc-8v8r · Platypush before 1.4.2 contains a path traversal vulnerability in the unauthenticated GET /resources/<path> route that a
  - EUVD-2026-165976 CVE-2026-158947 9.2 · cocoindex-io cocoindex 1.0.0-alpha.7 <1.0.4 · published 2026-12-23T16:25 · ref https://github.com/cocoindex-io/cocoindex/pull/1947 · CocoIndex 1.0.0-alpha.7 before 1.0.4 contains an sql injection vulnerability in its Postgres and SQLite target connector
  - EUVD-2026-166446 CVE-2026-102883 9.2 · esm-dev esm.sh < 138 · published 2026-12-24T00:38 · ref https://github.com/esm-dev/esm.sh/security/advisories/GHSA-qcj6-wfc2-w359 · esm.sh is a no-build content delivery network (CDN) for web development. In versions 137_4 and earlier, when esm.sh buil
  - EUVD-2026-166421 CVE-2026-159152 10.0 · facileManager <6.0.11 · published 2026-12-23T23:49 · ref https://github.com/facileManager/facileManager/security/advisories/GHSA-5v84-fh5m-7446 · facileManager before 6.0.11 contains a missing authentication vulnerability in the client-installer branch of admin-serv
  - EUVD-2026-166289 CVE-2026-159138 9.3 · kirschbaum-development eloquent-power-joins <4.4.0 · published 2026-12-23T23:49 · ref https://github.com/kirschbaum-development/eloquent-power-joins/issues/283 · Kirschbaum-development eloquent-power-joins before 4.4.0 contains an sql injection vulnerability that allows attackers t
  - EUVD-2026-165696 CVE-2026-158813 9.3 · milvus-io milvus 3.0.0 <3.0.3; milvus-io milvus 2.6.16 <2.6.25 · published 2026-12-23T14:15 · ref https://github.com/milvus-io/milvus/security/advisories/GHSA-v48h-wg8v-4qxq · Milvus 2.6.16 before 2.6.25 and 3.0.0 before 3.0.3 contains a missing authentication vulnerability in HandleAlterConfig(
  - EUVD-2026-165683 CVE-2026-158827 9.1 · moghtech komodo 2.0.0 <2.4.0 · published 2026-12-23T14:15 · ref https://github.com/moghtech/komodo/commit/92fd75dedf355ed0f92bfcdcb8e3fa32ce869451 · Komodo 2.0.0 before 2.4.0 contains an authentication bypass vulnerability that allows unauthenticated attackers to act a
  - EUVD-2026-166158 CVE-2026-155832 9.3 · nocobase 1.7.0 <2.2.59 · published 2026-12-23T20:59 · ref https://github.com/nocobase/nocobase/pull/11993 · NocoBase @nocobase/plugin-block-template from 1.7.0 prior to 2.2.59 contains a privilege escalation vulnerability in the
  - EUVD-2026-166434 CVE-2026-154786 9.6 · open-webui 0.13.0, < 0.13.5 · published 2026-12-24T00:17 · ref https://github.com/open-webui/open-webui/security/advisories/GHSA-p369-m483-pcw7 · Open WebUI is a self-hosted artificial intelligence platform designed to operate entirely offline. Starting in version 0
  - EUVD-2026-165904 CVE-2026-158897 9.3 · shy3130 tick-stock-panel <0.1.86 · published 2026-12-23T15:04 · ref https://github.com/shy3130/tick-stock-panel/pull/122 · tick-stock-panel before 0.1.86 contains a code injection vulnerability that allows unauthenticated attackers to bypass s
  - EUVD-2026-165928 CVE-2026-154989 9.3 · storejextensions.org JRealtime Analytics extension for Joomla 1.0.0-3.16.5 · published 2026-12-23T15:23 · ref https://storejextensions.org/extensions/jrealtime_analytics.html · Joomla Extension - storejextensions.org - Unauthenticated SQL injection in heatmap view in JRealtime Analytics extension
  - EUVD-2026-165940 CVE-2026-154967 9.3 · yootheme.com YOOtheme Pro extension for Joomla 4.5.0-4.5.36; yootheme.com YOOtheme Pro extension for Joomla 5.0.0-5.0.59 · published 2026-12-23T16:07 · ref https://www.yootheme.com/ · Joomla Extension - yootheme.com - Unauthenticated remote code execution via GraphQL directives in YOOtheme Pro 4.5.0-4.5
exploited listing, updated in the window: 6 record(s)
  - EUVD-2026-162503 CVE-2026-156441 9.1 · Quantum · published 2026-12-21T01:45 · exploited since 2026-12-23 · ref https://www.quantum.com/en/service-support/security-bulletins/ · Quantum CatDV Server before 10.8.1 does not properly restrict creation of user accounts. A remote attacker can create an · in cves_seen since 2026-12-21
  - EUVD-2026-162494 CVE-2026-156442 7.7 · Quantum · published 2026-12-21T01:54 · exploited since 2026-12-23 · ref https://www.quantum.com/en/service-support/security-bulletins/ · Quantum CatDV Server before 10.8.1 allows authenticated users to degrade confidentiality and integrity via the network, 
  - EUVD-2026-165387 CVE-2026-144980 8.7 · Six Apart Ltd. · published 2026-12-23T05:51 · exploited since 2026-12-23 · ref https://movabletype.org/news/2026/12/mt-933-released.html · Movable Type contains an observable discrepancy vulnerability, which may allow a remote unauthenticated attacker to obta
  - EUVD-2026-139969 CVE-2026-125615 9.3 · Six Apart Ltd. · published 2026-12-01T07:37 · exploited since 2026-12-23 · ref https://movabletype.org/news/2026/12/mt-932-released.html · Movable Type and PowerCMS contain an OS command injection vulnerability. If a remote unauthenticated attacker sends a sp
  - EUVD-2026-160281 CVE-2026-138442 9.3 · Servicenow · published 2026-12-17T19:46 · exploited since 2026-12-22 · ref https://support.servicenow.com/kb?id=kb_article_view&sysparm_article=KB3241765 · ServiceNow has remediated a sandbox escape security issue that was identified in the ServiceNow AI Platform. This issue  · in cves_seen since 2026-12-20
  - EUVD-2026-163445 CVE-2026-145459 7.0 · Apple · published 2026-12-21T20:46 · exploited since 2026-12-22 · ref https://support.apple.com/en-us/150281 · The issue was addressed by restricting folders where SQLite databases are processed during backup. This issue is fixed i · in cves_seen since 2026-12-22

# Revised advisories behind covered entries — 20 changed of 321 watched (0 seeded, 0 unreadable, 291 unchanged)

Each page below is cited by the named entry and changed since the fire named read it. The fresh read is in this run's cache: `fetch_source.py --run <run-id> --grep '<term>' cached <URL>` prints its matching passages without a download (for a page shown `read as` a twin, pass the twin URL). Triage each on its added lines first: return an `update-of:<entry-id>` item only when the change moves what a defender does (exploitation status or attribution, a fixed version or its date added or replaced, a product or version moved into or out of the affected list, severity, a workaround withdrawn), after checking the entry does not already carry it, and name the revision as the page prints it. A line marked `!` is the publisher's own revision note, a dated note saying what the revision added or a row moving products or fixes: a clause resting on what it added names that revision and its date, and it is never churn until you have checked every product and version it names against the entry's wording. A page whose added lines name a product, a fixed build or an upgrade target is dropped only with its own reason (v4.148: the 2026-12-18 and 12-19 fires dropped Cisco ASA v1.1, Siemens SSA-810379 V1.2 and a Barracuda revision in a lumped list, and each had added a product, a configuration or a changed fix the entries lacked): name the line you checked and where the entry already says it. Navigation, styling and re-dated boilerplate are dropped. Removed lines are counted, never stored (a snapshot keeps line hashes only, so no file holds the old text): compare the added lines with the entry's own wording, and `--grep` the cached page for the rest (`fetch_source.py --run <run-id> --grep '<regex>' cached <URL>`). Record the outcome in one source_ledger row `{ id: revision-watch, attempted: true, in_horizon_items: <changed>, returned: <items>, note: "<host>: <one-word reason>; …" }`.

## https://ccb.belgium.be/advisories/warning-critical-sandbox-escape-and-multiple-vulnerabilities-servicenow-ai-platform
entries 2026-12-20/servicenow-ai-platform-cve-2026-138442-unauthenticated · +2/−1 lines since 2026-12-20T1406Z-audit (2026-12-20)
  + **Last update:** 22/12/2026
  + **Update 22/12/2026:** ServiceNow confirms that it detected limited exploitation of CVE-2026-138442 prior to remediation, and that customers identified as affected were notified directly. The Canadian Centre for Cyber Se

## https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-151540
entries 2026-12-10/cve-2026-145717-f5-big-ip-apm-unauthenticated-code-execution · +1/−1 lines since 2026-12-20T1406Z-audit (2026-12-20)
  + EPSS: <n>. Exploited since Dec 5, 2026, 12:00:00 AM.

## https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-162503
entries 2026-12-21/quantum-catdv-server-cve-2026-156441-zero-day-exploited · +1/−1 lines since 2026-12-22T0355Z-intel (2026-12-22)
  + EPSS: <n>. Exploited since Dec 23, 2026, 12:00:00 AM.

## https://forum.proxmox.com/threads/proxmox-virtual-environment-security-advisories.149331/post-878881
entries 2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw · +18/−20 lines since 2026-12-23T0355Z-intel (2026-12-23)
  + `passwd -e <user>` or `passwd -i <days> <user>`). This issue only affected expiration set at the PAM level, the expiration settings in PBS/PDM which are available for configuration over the API/UI were not affected, and 
  + Proxmox Virtual Environment - Security Advisories | Page 7 | Proxmox Support Forum
  + (post 878881 of the thread alone, as the link names it, 2026-12-22T13:14:00+0100)
  + Proxmox VE, Proxmox Backup Server, Proxmox Mailgateway and Proxmox Datacenter Manager can be configured to allow logins via PAM for an explicitly configured subset of PAM accounts (by adding corresponding entries to the 
  + `root@pam` user can be enabled this way.
  + PAM allows setting an account passwordless (via
  + `passwd -d`), which does not disable the account. PAM also allows locking an account (via `passwd -l`), which sets an invalid password hash, disabling password-based logins as a result. PAM also allows setting an expiry 
  + \- a user entry corresponding to the PAM account must be explicitly configured in PVE/PBS/PMG/PDM's user configuration
  + … 10 more added lines (read the cached page)

## https://forum.proxmox.com/threads/proxmox-virtual-environment-security-advisories.149331/post-878885
entries 2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw · +8/−25 lines since 2026-12-23T0355Z-intel (2026-12-23)
  + Missing handling of some error conditions during PAM authentication might allow an attacker to obtain an authentication ticket for arbitrary enabled users in the PAM realm.
  + Proxmox Virtual Environment - Security Advisories | Page 7 | Proxmox Support Forum
  + (post 878885 of the thread alone, as the link names it, 2026-12-22T13:15:02+0100)
  + ### Subject: PSA-2026-00141-1: PAM authentication error handling
  + **Packages**: libpve-access-control
  + This issue was reported privately by ozgun kultekin, wakefield (wakefield.co), and independently by Miikie \<
  + [miikieyes@proton.me](mailto:miikieyes@proton.me)>.
  + \- libpve-access-control >= 9.2.6

## https://grafana.com/security/security-advisories/cve-2026-142621
entries 2026-12-23/cve-2026-142621-grafana-sql-expressions-memory-corruption · +5/−2 lines since 2026-12-23T0355Z-intel (2026-12-23)
  + title: "CVE-2026-142621: RCE in SQL Expressions via Memory Corruption"
  + url: https://grafana.com/security/security-advisories/cve-2026-142621/
  + description: A race condition in Grafana's SQL expressions feature could corrupt memory in the Grafana server. A user with the Viewer role, or an anonymous visitor…
  + tags: ['Logs', 'Grafana', 'Traces', 'Metrics', 'Observability', 'Monitoring', 'Analytics']
  + pagetype: website

## https://hol.org/blog/cve-2026-126124-ivanti-itsm-rce
entries 2026-12-13/cve-2026-126124-ivanti-it-service-management-unauthenticated · +2/−2 lines since 2026-12-23T0355Z-intel (2026-12-23)
  + date_modified: "2026-12-24" # JSON-LD dateModified
  + Triaging as a team? [Track in Console](https://hol.org/security/console?tab=defender&cve=CVE-2026-126124) or use [Guard for teams](https://hol.org/pricing?source_surface=cve_article) to route alerts into the channels you

## https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-142748 (read as https://api.msrc.microsoft.com/sug/v2.0/en-US/vulnerability/CVE-2026-142748)
entries 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · +6/−1 lines since 2026-12-11T0355Z-intel (2026-12-11)
  ! "description": "<p><strong>Why was this CVE revised on December 23, 2026?</strong></p>\n<p>The December 2026 security updates that address this vulnerability were not being offered to Hyper-V systems. Microsoft has updat
  + "latestRevisionDate": "2026-12-23T08:00:00-08:00",
  + "description": "<p>Microsoft has corrected an issue that prevented the December 2026 security updates from being offered to Hyper-V systems by updating the update offering metadata. Customers who have already installed t
  + "revisionDate": "2026-12-23T08:00:00-08:00",
  + "unformattedDescription": "Microsoft has corrected an issue that prevented the December 2026 security updates from being offered to Hyper-V systems by updating the update offering metadata. Customers who have already ins
  + "version": 2.2

## https://previdian.com/CVE-2026-145705
entries 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · +7/−6 lines since 2026-12-23T0355Z-intel (2026-12-23)
  + Updated 24 Dec 2026
  + CVE-2026-145705 exploitation attempts over the last 16 days
  + CVE-2026-145705 & iis2bleed
  + 13 Dec
  + 17 Dec
  + 24 Dec
  + github · Created 2026-12-23 15:32:29 UTC · 0 stars · AI assessment 84%

## https://security-tracker.debian.org/tracker/CVE-2026-99362
entries 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root · +1/−1 lines since 2026-12-20T1406Z-audit (2026-12-20)
  + | | sid | 7.3.11-1 | fixed |

## https://ubuntu.com/security/CVE-2026-99362
entries 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root · +177/−118 lines since 2026-12-23T0355Z-intel (2026-12-23)
  + Last updated 23 December 2026
  + | | 24.04 LTS noble | Fixed in 6.8.0-163.163 |
  + | | 22.04 LTS jammy | Fixed in 5.15.0-217.227 |
  + | | 20.04 LTS focal | Fixed in 5.4.0-259.279 |
  + | | 18.04 LTS bionic | Fixed in 4.15.0-275.287 |
  + | | 16.04 LTS xenial | Fixed in 4.4.0-300.334 |
  + | | 16.04 LTS xenial | Fixed in 4.15.0-275.287\~16.04.2 |
  + | | 18.04 LTS bionic | Fixed in 5.4.0-259.279\~18.04.1 |
  + … 169 more added lines (read the cached page)

## https://www.tenable.com/blog/oracle24shell-cve-2026-127507-frequently-asked-questions-about-remote-code-execution
entries 2026-12-16/oracle-december-2026-critical-security-patch-update-27-cves · +29/−16 lines since 2026-12-18T0355Z-intel (2026-12-18)
  ! **Update December 23:** The blog has been updated to include details on exploit probes, exploit code and temporary mitigations. It also adds answers on XML DB, affected editions and databases that are not reachable from 
  + | Is a patch available? | Yes. Oracle’s December Critical Security Patch Update addresses CVE-2026-127507. | December 22, 2026 |
  + date_modified: "2026-12-23" # JSON-LD dateModified
  + | Has Oracle24Shell been exploited in the wild? | [<u>Xint</u>](https://www.oracle24shell.com/#polish-faq) says it does not know whether the flaw has been used in real-world attacks. Its public demonstration used a test 
  + | Is exploit code available? | Several third-party GitHub repositories that claim to provide exploit code appeared after Oracle released its patch. Tenable has not verified them. [<u>Datadog Security Research</u>](https:
  + | Is a patch available? | Yes. [<u>Oracle’s December Critical Security Patch Update</u>](https://www.oracle.com/security-alerts/cspudec2026.html) addresses CVE-2026-127507. | December 22, 2026 |
  + | Which systems should I prioritize? | Start with affected databases that untrusted clients can reach through the Oracle Net listener, including those on internal networks. | December 22, 2026 |
  + | How has Tenable Research classified Oracle24Shell in Vulnerability Watch? | [<u>Vulnerability of Interest (VOI)</u>](https://www.tenable.com/cve/CVE-2026-127507). | December 22, 2026 |
  + … 21 more added lines (read the cached page)

## https://forum.proxmox.com/threads/proxmox-virtual-environment-security-advisories.149331/post-878886
entries 2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw · +10/−25 lines since 2026-12-23T0355Z-intel (2026-12-23) · no signal words
  + Proxmox Virtual Environment - Security Advisories | Page 7 | Proxmox Support Forum
  + (post 878886 of the thread alone, as the link names it, 2026-12-22T13:16:14+0100)
  + ### Subject: PSA-2026-00142-1: Missing validation of values in perlmod String conversions
  + **Packages**: librust-perlmod-dev, libpve-rs-perl, libpmg-rs-perl
  + The perlmod library used for integrating Rust code into perl applications, which is used by Proxmox VE and Proxmox Mailgateway, passed perl UTF-8 strings to Rust's
  + `std::rs::from_utf8_unchecked`. perl's internal UTF-8 representation allows byte sequences which are not valid UTF-8 for Rust, which could be abused to trigger panics in the Rust code made available via perlmod.
  + This issue was reported privately by ozgun kultekin, wakefield (wakefield.co).
  + \- librust-perlmod-dev >= 0.15.0-1
  + … 2 more added lines (read the cached page)

## https://security.business.xerox.com/wp-content/uploads/2026/11/Xerox_Security_Bulletin_XRX26-016_PHP2Shell_CVE-2026-109618_CVE-2026-109619_v8.pdf
entries 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november · +0/−11 lines since 2026-12-23T0355Z-intel (2026-12-23) · no signal words

## https://security.business.xerox.com/wp-content/uploads/2026/12/Xerox-Security-Bulletin-XRX26-023-for-NemesIIS-CVE-2026-142748.pdf
entries 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · +0/−11 lines since 2026-12-23T0355Z-intel (2026-12-23) · no signal words

## https://securitydocs.business.xerox.com/wp-content/uploads/2026/11/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v6.pdf
entries 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november · +0/−11 lines since 2026-12-23T0355Z-intel (2026-12-23) · no signal words

## https://securitydocs.business.xerox.com/wp-content/uploads/2026/11/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v7.pdf
entries 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november · +0/−11 lines since 2026-12-23T0355Z-intel (2026-12-23) · no signal words

## https://socradar.io/blog/global-nemesiis-campaign-cve-2026-142748/
entries 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · +1/−1 lines since 2026-12-21T0355Z-intel (2026-12-21) · no signal words
  + The operator is unattributed. Operator notes, agent notes and LLM answers are in Chinese, which is not enough to name a group. The activity is consistent with espionage-style collection, and no ransomware or encryption w

## https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5387 (read as https://wid.cert-bund.de/.well-known/csaf/white/2026/wid-sec-w-2026-5387.json)
entries 2026-12-20/cve-2026-125632-samba-anonymous-svcctl-memory-disclosure · +22/−3 lines since 2026-12-23T0355Z-intel (2026-12-23) · no signal words
  + "summary": "Red Hat Security Advisory RHSA-2026:121482 vom 2026-12-22",
  + "url": "https://access.redhat.com/errata/RHSA-2026:121482"
  + "summary": "Red Hat Security Advisory RHSA-2026:121483 vom 2026-12-22",
  + "url": "https://access.redhat.com/errata/RHSA-2026:121483"
  + "summary": "Rocky Linux Security Advisory RLSA-2026:121381 vom 2026-12-22",
  + "url": "https://errata.build.resf.org/RLSA-2026:121381"
  + "current_release_date": "2026-12-22T23:00:00.000+00:00",
  + "date": "2026-12-23T08:38:44.960+00:00",
  + … 14 more added lines (read the cached page)

## https://www.ncsc.gov.ie/pdfs/2612150283_CVE-2026-151937.pdf
entries 2026-12-16/cve-2026-151937-draytek-vigor2962-vigor3910-and-vigor3912 · +0/−11 lines since 2026-12-23T0355Z-intel (2026-12-23) · no signal words

Re-rendered (almost no line matches the last read: a new layout or reader, re-seeded, not compared; open one by hand only when its entry's fix or exploitation status rests on it): https://cmslr.carel.com/documents/d/global/202673_security_advisory (2026-12-22/cve-2026-149358-carel-boss-hvac-r-supervisors-predictable); https://forum.proxmox.com/threads/proxmox-virtual-environment-security-advisories.149331/post-878805 (2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw); https://forum.proxmox.com/threads/proxmox-virtual-environment-security-advisories.149331/post-878811 (2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw); https://forum.proxmox.com/threads/proxmox-virtual-environment-security-advisories.149331/post-878896 (2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw); https://labs.cloudsecurityalliance.org/research/csa-research-note-netscaler-svm-cve-2026-141110-agentic-expl/ (2026-12-12/netscaler-adc-and-gateway-bulletin-ctx697390-four-critical); https://news.typo3.com/security/advisory/typo3-core-sa-2026-035 (2026-12-16/typo3-december-2026-releases-unauthenticated-disclosure); https://news.typo3.com/security/advisory/typo3-core-sa-2026-036 (2026-12-16/typo3-december-2026-releases-unauthenticated-disclosure); https://news.typo3.com/security/advisory/typo3-core-sa-2026-040 (2026-12-16/typo3-december-2026-releases-unauthenticated-disclosure); https://news.typo3.com/security/advisory/typo3-ext-sa-2026-054 (2026-12-16/typo3-december-2026-releases-unauthenticated-disclosure); https://www.sonicwall.com/support/product-notification/gms-eol-announcement/250502113335697 (2026-11-05/sonicwall-gms-eol-unauthenticated-file-read-no-fix)

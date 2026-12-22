# Your mission (S1)

Which vulnerabilities entered *confirmed* in-the-wild exploitation in-window? Which new flaws carry the imminent-exploitation profile (pre-auth RCE on an exposed edge class plus a public PoC plus verified scanning, or mechanics that force the timeline)? A flaw the regular patch cycle handles is a one-line drop. For every scheduled multi-product release in the window (Patch Tuesday, Oracle, SAP, Adobe, Fortinet, Ivanti, Cisco bundles, a CERT's multi-product bundle), which CVEs are exploited, publicly disclosed, or pre-auth network-reachable at CVSS ≥ 9.0? Each returns as an item or with a one-line drop reason, read from the vendor's own structured table (risk matrix, CSAF, update guide: for Microsoft one `msrc triage <YYYY-Mon>` prints every row at this bar, v4.115, and for Oracle one `oracle triage <YYYY-Mon>`, v4.117). Did a vendor or CERT revise an advisory a recent entry cites, or one behind an entry that still marks a CVE no-patch (replaced hotfix, new exploitation status, incomplete fix)? The revision watch at the end of your slice answers it mechanically: every cited advisory that changed since an earlier fire read it, with the lines the publisher added. Each one that moves what a defender does is an `update-of` item. Watchlisted products (the definition's § Organization watchlist duties). Shape: exploitation ground truth first (KEV, EUVD), then advisories and exploit research. Every candidate CVE pivots to the vendor advisory for component, prerequisites, affected and fixed versions, exploitation status with the named cluster, and passages.

# Slice S1 — 54 records (window 26 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row). An item marked `[covered? <term> → <entry>]` names a story that in-window entry carries (its parenthesis: whether the entry cites this publisher, and whether the item is dated after the entry's last update, v4.122): open it only when its title promises a development the entry lacks, which an uncited publisher or a later date makes likely (`coverage_lookup.py check` prints the entry), and when the term is a false match, triage it as new. A mark reading `<CVE> (older entry)` names an entry outside the coverage window that carries the CVE: news on it is most likely a development, an update record on that entry when it clears PD-11.

## advisories-ncsc-nl — NCSC-NL — Security Advisories [essential/active, essential, lookback 26 h, rss, rel A]
url https://advisories.ncsc.nl/rss/advisories
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-19

## anssi-fr — ANSSI / CERT-FR [essential/active, essential, lookback 26 h, api, rel A]
url https://www.cert.ssi.gouv.fr/ · feed https://www.cert.ssi.gouv.fr/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-21 Menace associée aux environnements agentiques offensifs et recommandations (21 décembre 2026) <https://www.cert.cyber.gouv.fr/cti/CERTFR-2026-CTI-011/>
notes …record every fire instead of waiting for rotation (40 dated items, newest 2026-12-01). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## bsi-de — BSI Germany — CERT-Bund WID [essential/active, essential, lookback 26 h, rss, rel A]
url https://wid.cert-bund.de/content/public/securityAdvisory/rss · recipe `bsi-rss --hours 48 --feed`, probed as `bsi-rss --hours 48 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 50 unseen in-window item(s)
  - 2026-12-21 [NEU] [mittel] ProFTPD: Mehrere Schwachstellen ermöglichen Denial of Service (WID-SEC-2026-5469) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5469>
  - 2026-12-21 [NEU] [kritisch] Mitel MiCollab: Mehrere Schwachstellen ermöglichen Ausführen von beliebigem Programmcode mit Administratorrechten (WID-SEC-2026-5468) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5468> [covered? mitel micollab → 2026-12-04/mitel-misa-2026-0015-micollab-and-mivb-svi-vulnerabilities (publisher not cited, dated after its last update)]
  - 2026-12-21 [NEU] [hoch] Red Hat Quay: Mehrere Schwachstellen (WID-SEC-2026-5467) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5467> [covered? red hat quay → 2026-11-14/red-hat-quay-signing-key-takeover-cve-2026-123710 (publisher not cited, dated after its last update)]
  - 2026-12-21 [NEU] [hoch] FreeRDP: Mehrere Schwachstellen (WID-SEC-2026-5466) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5466>
  - 2026-12-21 [NEU] [hoch] Tanium Endpoint Management: Mehrere Schwachstellen (WID-SEC-2026-5465) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5465>
  - 2026-12-21 [NEU] [mittel] PJSIP: Mehrere Schwachstellen (WID-SEC-2026-5464) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5464>
  - 2026-12-21 [NEU] [hoch] Red Hat Ansible Automation Platform: Schwachstelle ermöglicht Umgehung von Sicherheitsvorkehrungen (WID-SEC-2026-5463) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5463>
  - 2026-12-21 [NEU] [hoch] Red Hat OpenShift Logging Subsystem: Mehrere Schwachstellen ermöglichen Privilegieneskalation (WID-SEC-2026-5462) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5462>
  - 2026-12-21 [NEU] [UNGEPATCHT] [mittel] Red Hat Undertow: Schwachstelle ermöglicht Manipulation von Daten (WID-SEC-2026-5461) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5461>
  - 2026-12-21 [NEU] [mittel] LibreOffice: Mehrere Schwachstellen (WID-SEC-2026-5460) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5460>
  - 2026-12-21 [NEU] [mittel] MISP: Mehrere Schwachstellen ermöglichen Cross-Site Scripting (WID-SEC-2026-5459) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5459>
  - 2026-12-21 [NEU] [mittel] Microsoft .NET und WSL2: Mehrere Schwachstellen (WID-SEC-2026-5458) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5458>
  - … 38 more: `python3 tools/plan_sweep.py <run-id> --items bsi-de`
notes …ortal URL>` reads a WID-SEC advisory through its CSAF (notes, products, CVEs, references, revision history) and caches it under the portal URL entries cite; `bsi-csaf <id>` caches the same text there.

## cert-eu — CERT-EU [essential/active, essential, lookback 26 h, api, rel A]
url https://cert.europa.eu/publications/security-advisories · feed https://cert.europa.eu/publications/security-advisories-rss
probe: quiet, 0 unseen in-window item(s), 1 already cited — 1 in-window item(s), all already cited or triaged by an earlier fire

## cert-pl — CERT Polska / NASK [essential/active, essential, lookback 26 h, rss, rel A]
url https://cert.pl/en/news/ · feed https://cert.pl/en/rss.xml
probe: new, 2 unseen in-window item(s)
  - 2026-12-21 Vulnerabilities in qcadoo MES software <https://cert.pl/en/posts/2026/12/CVE-2026-141174/>
  - 2026-12-21 Vulnerabilities in ResourceSpace CMS software <https://cert.pl/en/posts/2026/12/CVE-2026-133931/>
notes … publisher's content, not a recipe fault. | 2026-12-20 2026-12-20 audit: RSS current (newest item 2026-12-18); no window entry cites it because its window items were CVE disclosures in niche products.

## cisa-advisories — CISA Cybersecurity Advisories [essential/active, essential, lookback 26 h, bridge, rel A]
url https://www.cisa.gov/news-events/cybersecurity-advisories · feed https://www.cisa.gov/cybersecurity-advisories/all.xml · recipe `cisa csaf-recent 10`
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-18

## cisa-kev — CISA Known Exploited Vulnerabilities Catalog [essential/active, essential, lookback 26 h, api, rel A]
url https://www.cisa.gov/known-exploited-vulnerabilities-catalog
notes ….08.18 and the four 2026-08-18 additions; the feed path works when every cisa.gov HTML path 403s. | 2026-09-30 (v4.18): KEV stays on `cisa-kev`, which reads in-container with no reader. CLAUDE.md now allows WebFetch on cisa.gov pages that have no structured recipe (news, alerts, directives), so the older 'Do NOT call WebFetch on cisa.gov' line applies to the KEV feed only. (2026-09-30T0634Z-audit)

## enisa-euvd — ENISA EU Vulnerability Database (EUVD) [essential/active, essential, lookback 26 h, api, rel A]
url https://euvd.enisa.europa.eu/ · recipe `enisa-euvd window --hours 48`
notes …ads the window itself with `fetch_source.py enisa-euvd window --hours <window>` (the search API paged, every record at 9.0+ published in the window plus the exploited listing's updates, compact rows) and closes slice.S1.md with it, CVEs already in cves_seen folded. The `recent` listings return eight rows each and are a spot check only. Drill a row through the vendor advisory its record references.

## ncsc-ch-security-hub — NCSC Switzerland — Cyber Security Hub (CSH) / GovCERT.ch [essential/active, essential, lookback 26 h, api, rel A]
url https://security-hub.ncsc.admin.ch/#/dashboard · recipe `ncsc-csh recent 1 --json`, probed as `ncsc-csh recent 60 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 4 unseen in-window item(s)
  - 2026-12-21 [Advisory] Samba: Critical Unauthenticated Memory Disclosure and Heap Overflow <https://security-hub.ncsc.admin.ch/#/posts/13403> [covered? samba → 2026-12-20/cve-2026-125632-samba-anonymous-svcctl-memory-disclosure (publisher not cited, dated after its last update)]
  - 2026-12-21 [Advisory] XWiki: Unauthenticated RCE via WikiManager Pages (CVE-2026-152679) <https://security-hub.ncsc.admin.ch/#/posts/13402>
  - 2026-12-21 [Advisory] Xen Orchestra: Unauthenticated Root RCE & LDAP Bypass <https://security-hub.ncsc.admin.ch/#/posts/13401>
  - 2026-12-21 [Advisory] Node.js: Critical Memory Corruption in V8 JSON.parse and Potential RCE (CVE-2026-143945) (revised 2026-12-21) <https://security-hub.ncsc.admin.ch/#/posts/13398>
notes …nd `--feed` the dashboard listing in feed shape, which the planner probes (a revised post counts from its revision). Cited posts are living pages: the revision watch reads each through its API record.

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
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-17

## paloalto-psirt — Palo Alto Networks Security Advisories [essential/active, essential, lookback 26 h, rss, rel A]
url https://security.paloaltonetworks.com/ · feed https://security.paloaltonetworks.com/rss.xml
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-19

## apple-security — Apple Security Advisories [standard/active, new, lookback 26 h, bridge, rel A]
url https://support.apple.com/en-us/100100 · recipe `enisa-euvd vendor Apple --days 7 --feed`, probed as `enisa-euvd vendor Apple --days 7 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 2 unseen in-window item(s)
  - 2026-12-21 Apple: Apple macOS · 1 CVE(s) CVE-2026-145449 · max 0.0 <https://support.apple.com/en-us/150145>
  - 2026-12-21 Apple: Apple Safari; Apple visionOS; Apple HomePod · 3 CVE(s) CVE-2026-114015, CVE-2026-145443, CVE-2026-145459 · max 8.1 <https://support.apple.com/en-us/150281>
notes …: the health check reads it inside the container (health_cmd), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## chrome-releases — Chrome Releases (Security Updates) [standard/active, new, lookback 26 h, rss, rel A]
url https://chromereleases.googleblog.com/ · feed https://feeds.feedburner.com/GoogleChromeReleases · recipe `extract https://chromereleases.googleblog.com/search/label/Stable%20updates`
probe: new, 1 unseen in-window item(s)
  - 2026-12-21 Dev Channel Update for ChromeOS / ChromeOS Flex <https://chromereleases.googleblog.com/2026/12/dev-channel-update-for-chromeos_01370688671.html>
notes …m/2026/11/stable-channel-update-for-desktop.html) reads the full release notes. | 2026-11-23 run (2026-11-23T0355Z-intel): the post feed 302s: use the feedburner feed plus a raw url fetch on the post.

## cisco-psirt — Cisco PSIRT [standard/active, new, lookback 26 h, rss, rel A]
url https://sec.cloudapps.cisco.com/security/center/psirtrss20/CiscoSecurityAdvisory.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-21 Vulnerabilities in nginx Affecting Cisco Products: November 2026 <https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-nginx-nov-2026-e8jska2s?vs_f=Cisco%20Security%20Advisory%26vs_cat=Security%20Intelligence%26vs_type=RSS%26vs_p=Vulnerabilities%20in%20nginx%20Affecting%20Cisco%20Products:%20November%202026%26vs_k=1>
notes …psirtrss20/CiscoSecurityAdvisory.xml 25` returns dated items including Interim revisions; the advisory page reads with extract (prose) and `url --direct` (vulnerable-products table, revision history).

## esentire — eSentire (Threat Response Unit / TRU) [standard/active, new, lookback 26 h, rss, rel B]
url https://www.esentire.com/security-advisories · feed https://www.esentire.com/security-advisories/rss
probe: new, 1 unseen in-window item(s)
  - 2026-12-21 ClickDimensions Application Secrets Abused to Access Microsoft Cloud Environments <https://www.esentire.com/security-advisories/clickdimensions-application-secrets-abused-to-access-microsoft-cloud-environments>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## greynoise — GreyNoise Labs [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.greynoise.io/blog · feed https://www.greynoise.io/blog/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-21 GreyNoise Expands Alerting Capabilities Across All Platform Tiers <https://www.greynoise.io/blog/scheduled-and-real-time-alerts>
notes …record every fire instead of waiting for rotation (60 dated items, newest 2026-11-23). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## keycloak — Keycloak Project (security advisories / release notes) [standard/active, new, lookback 26 h, rss, rel A]
url https://www.keycloak.org/security · feed https://www.keycloak.org/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-21 Keycloak 26.8.4 released <https://www.keycloak.org/2026/12/keycloak-2684-released> [covered? keycloak → 2026-12-19/cve-2026-127227-red-hat-keycloak-external-identity-brokering (publisher cited, older than its last update)]
notes …9-29: rss_url pinned to https://www.keycloak.org/rss.xml (fetch_method is rss but the feed lived only in the notes, so it never reached the research slice). (2026-09-29 operator-directed setup review)

## mysites-guru — mySites.guru (Joomla/WordPress fleet security) [standard/active, new, lookback 26 h, rss, rel B]
url https://mysites.guru/blog/ · feed https://mysites.guru/rss.xml
probe: new, 6 unseen in-window item(s)
  - 2026-12-21 Phoca Gallery 6.1.9 was fixed twice under one version number <https://mysites.guru/blog/phoca-gallery-6-1-9-guest-image-disclosure/>
  - 2026-12-21 Vik Rent Items 1.8.8 fixes a customer takeover and an SQL injection <https://mysites.guru/blog/vik-rent-items-1-8-8-security-release/>
  - 2026-12-21 Astroid Framework 4.0.0 Fixes a Captcha Bypass and a Dozen Other Flaws <https://mysites.guru/blog/astroid-framework-4-0-0-security-release/>
  - 2026-12-21 Easybook Reloaded 6.1.1.1 and 5.1.2.1 fix security flaws on Joomla 6 and 5 <https://mysites.guru/blog/easybook-reloaded-6-1-1-1-security-release/>
  - 2026-12-21 JW Player Advanced's playlist script let any visitor list server folders <https://mysites.guru/blog/jw-player-advanced-security-release/>
  - 2026-12-21 Kunena 7.1.3 and 6.4.21 Stop Guests Deleting Files and Downloading Private Attachments <https://mysites.guru/blog/kunena-7-1-3-security-release/>
notes …udits (2026-07-26, 08-02, 08-24) recovered a miss from this stream. `https://mysites.guru/rss.xml` returns HTTP 200 with dated items over direct transport (verified 2026-08-24). Do NOT re-pin to jina.

## pwn-ai — PWN.AI (Nigusu Kasahun) [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://pwn.ai/blog/ · recipe `sitemap https://pwn.ai/sitemap.xml --prefix https://pwn.ai/blog/`
probe: new, 2 unseen in-window item(s), 1 already cited, 7 triaged and dropped by an earlier fire (`--items pwn-ai` lists them) — an earlier fire's probe listed every unseen page: each lastmod moved on an old page, a revision or a re-save, so open one only where a revision would matter (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-21 select your own origin spoofing chrome s address bar with native ui <https://pwn.ai/blog/select-your-own-origin-spoofing-chrome-s-address-bar-with-native-ui> [listed before: its lastmod moved, not a new post]
  - 2026-12-21 the search for agi through security and novelity <https://pwn.ai/blog/the-search-for-agi-through-security-and-novelity> [listed before: its lastmod moved, not a new post]
notes …e health check reads it inside the container (extract+direct), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## rapid7-research — Rapid7 Research [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.rapid7.com/blog/ · feed https://www.rapid7.com/rss.xml · recipe `url --direct https://www.rapid7.com/blog/rss/`
probe: new, 1 unseen in-window item(s)
  - 2026-12-21 Inside an ARTEX Operator Workflow: How Automation Scales Credential Theft and Follow-on Access <https://www.rapid7.com/blog/post/inside-an-artex-operator-workflow-how-automation-scales-credential-theft-and-follow-on-access>
notes … through it. | 2026-12-01: the CVE-2026-125958 disclosure (2026-11-30) reads with `extract` and is the source of an update record on 2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline.

## sonatype — Sonatype (Software Supply Chain Research) [standard/active, new, lookback 26 h, rss, rel B]
url https://www.sonatype.com/blog · feed https://www.sonatype.com/blog/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-21 LiteLLM Proxy Vulnerabilities Put AI Credentials at Risk <https://www.sonatype.com/blog/litellm-proxy-vulnerabilities-put-ai-credentials-at-risk>
notes … rss_url pinned to https://www.sonatype.com/blog/rss.xml (fetch_method is rss but the feed lived only in the notes, so it never reached the research slice). (2026-09-29 operator-directed setup review)

## tenable-research — Tenable Research [standard/active, new, lookback 26 h, rss, rel B]
url https://www.tenable.com/blog · feed https://feeds.feedburner.com/tenable/qaXL
probe: new, 1 unseen in-window item(s)
  - 2026-12-21 Frontier AI keeps getting better at prioritizing attack paths: What Tenable learned testing Anthropic's Claude Opus 5.6 <https://www.tenable.com/blog/tenable-tests-anthropic-claude-opus-5-6-attack-path-analysis-benchmarks>
notes …with zero static post links, but the shell itself advertises the real feed: rss_url set to https://feeds.feedburner.com/tenable/qaXL (verified: 10 full-body dated items). fetch_method switched to rss.

## vulncheck — VulnCheck [standard/active, new, lookback 26 h, rss, rel B]
url https://www.vulncheck.com/blog · feed https://www.vulncheck.com/feed/blog/atom.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-21 Hunting for Agentic Offensive Frameworks in VulnCheck Canary Intelligence <https://www.vulncheck.com/blog/hunting-for-artex>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## tp-link-omada-psirt — TP-Link / Omada Networks PSIRT [standard/candidate, new, lookback 26 h, bridge, rel A]
url https://support.omadanetworks.com/en/bulletin/?bulletinsResourceTypeIdList=1111 · recipe `enisa-euvd vendor TP-Link --days 7 --feed`, probed as `enisa-euvd vendor TP-Link --days 7 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 4 unseen in-window item(s)
  - 2026-12-21 TP-Link Systems Inc.: TP-Link Systems Inc. TL-MR100 (EU) V3.20; TP-Link Systems Inc. TL-MR6400 (EU) V7; TP-Link Systems Inc. TL-MR100-Outdoor (EU) V1 · 3 CVE(s) CVE-2026-130030, CVE-2026-130032, CVE-2 <https://www.tp-link.com/en/support/download/tl-mr100/v3.20/#Firmware>
  - 2026-12-21 TP-Link Systems Inc.: TP-Link Systems Inc. M8200 (EU) V1.0 · 1 CVE(s) CVE-2026-155403 · max 8.7 <https://www.tp-link.com/en/support/download/m8200/>
  - 2026-12-21 TP-Link System Inc.: TP-Link System Inc. Kasa EP25 v2.6 · 2 CVE(s) CVE-2026-150028, CVE-2026-150029 · max 8.5 <https://www.tp-link.com/us/support/download/ep25p4/v2.60/#Firmware-Release-Notes>
  - 2026-12-21 TP-Link Systems Inc.: TP-Link Systems Inc. Archer AX12 V1 · 1 CVE(s) CVE-2026-114172 · max 8.5 <https://www.tp-link.com/en/support/download/archer-ax12/#Firmware>
notes …days, one item per advisory they cite (health_cmd). EUVD carries a CNA's records within hours of the advisory and at any score, where the S1 EUVD window stops at 9.0. Read the advisory the item links.

## cccs-alerts — Canadian Centre for Cyber Security, alerts and advisories feed [standard/active, new, lookback 26 h, rss, rel A]
url https://www.cyber.gc.ca/en/alerts-advisories · feed https://www.cyber.gc.ca/api/cccs/atom/v1/get?feed=alerts_advisories&lang=en
probe: new, 3 unseen in-window item(s)
  - 2026-12-21 ConnectWise security advisory (AV26-1292) <https://cyber.gc.ca/en/alerts-advisories/connectwise-security-advisory-av26-1292>
  - 2026-12-21 Red Hat security advisory (AV26-1291) <https://cyber.gc.ca/en/alerts-advisories/red-hat-security-advisory-av26-1291>
  - 2026-12-21 IBM security advisory (AV26-1290) <https://cyber.gc.ca/en/alerts-advisories/ibm-security-advisory-av26-1290>
notes …raw HTML with the text inside. | 2026-10-09 (2026-10-09T0255Z-intel): promoted candidate to active: cited by published entries from the promotion-due count in the state digest (sources.promotion_due).

## drupal-security — Drupal Security Team [standard/active, new, lookback 26 h, rss, rel A]
url https://www.drupal.org/security · feed https://www.drupal.org/security/all/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-21 SA-CORE-2026-020: Notice of increased risk and recommended mitigations - PSA-2026-12-21 <https://classic.drupal.org/psa-2026-12-21>
notes …e to every in-container transport; the RSS feed https://www.drupal.org/security/all/rss.xml carries the risk line (score, exploit rating, affected versions, CVE) for each SA and is the working recipe.

## synology-security-advisories — Synology PSIRT (product security advisories) [standard/active, new, lookback 26 h, bridge, rel A]
url https://www.synology.com/security/advisory · feed https://www.synology.com/api/rssfeed/security/en-global
probe: new, 1 unseen in-window item(s)
  - 2026-12-22 Synology-SA-26:25 PHP <https://www.synology.com/en-global/support/security/Synology_SA_26_25> [covered? synology → 2026-11-22/synology-dsm-oauth-api-cve-2026-120382-unauth-file-write (publisher cited, dated after its last update)]
notes …ree distinct runs (state digest promotion_due). | 2026-11-22: rss_url set; the feed returned dated SA items (SA-26:21 published 2026-11-19) on the direct transport. Advisory pages read with `extract`.

## dotnet-blog — .NET Blog (Microsoft) [standard/candidate, new, lookback 26 h, rss, rel A]
url https://devblogs.microsoft.com/dotnet/ · feed https://devblogs.microsoft.com/dotnet/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-21 QR scanning, photo effects, and live filters in CameraView v9 <https://devblogs.microsoft.com/dotnet/whats-new-in-cameraview-v9/>
notes …date: promote to active after 3 contributing runs. | 2026-10-26: content_scope general-news, because the blog carries mostly non-security .NET posts and only the servicing posts are security relevant.

## jfrog-security-research — JFrog Security Research [standard/active, new, lookback 26 h, rss, rel B]
url https://research.jfrog.com/ · feed https://research.jfrog.com/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-21 LeaderboardCoup - Massive skills.sh campaign uses 8,000+ “top rated” malicious skills to deliver a Windows infostealer <https://research.jfrog.com/post/leaderboardcoup-skills-sh-campaign-windows-infostealer/>
notes …d article bodies read with `extract`. Candidate: promote to active after 3 contributing runs. | 2026-10-29: promoted to active (promotion_due: cited by published entries from 3 or more distinct runs).

## veeam-kb-security — Veeam Knowledge Base (security bulletins) [standard/active, new, lookback 26 h, rss, rel A]
url https://www.veeam.com/knowledge-base.html?type=security · feed https://www.veeam.com/services/open/kb/rss-feed
probe: new, 4 unseen in-window item(s)
  - 2026-12-21 Instant Recovery to Microsoft Azure fails with "The access path is not valid" <https://www.veeam.com/kb4991>
  - 2026-12-21 How to Suppress the Software Updates Summary Email <https://www.veeam.com/kb4959>
  - 2026-12-21 How to Import Veeam ONE Report Packs <https://www.veeam.com/kb2316>
  - 2026-12-21 How to Manually Recreate the Veeam ONE Database <https://www.veeam.com/kb2312>
notes …f works (`feed https://www.veeam.com/services/open/kb/rss-feed 10` returns dated items) and carries the 'Vulnerabilities Resolved in ...' bulletins among them, so content_scope is set to general-news.

## safedep — SafeDep (open-source supply-chain research) [standard/active, new, lookback 26 h, rss, rel B]
url https://safedep.io/blog · feed https://safedep.io/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-21 Malicious Agent Skills on skills.sh Drop a Windows Stealer <https://safedep.io/blog/malicious-agent-skills-skills-sh-infostealer>
notes … `extract` reads each post. Candidate: promote to active after 3 contributing runs. | 2026-10-30 (2026-10-30T0255Z-intel): promoted to active, cited by published entries from at least 3 distinct runs.

## aws-security-bulletins — AWS Security Bulletins [standard/active, new, lookback 26 h, rss, rel A]
url https://aws.amazon.com/security/security-bulletins/ · feed https://aws.amazon.com/security/security-bulletins/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-21 CVE-2026-155803 - Template injection in the web application deployment tool of AWS Serverless MCP Server <https://aws.amazon.com/security/security-bulletins/rss/2026-237-aws/>
notes …open items. Candidate: promote to active after 3 contributing runs. | 2026-11-24 intel fire (v4.25): promoted candidate to active: cited by 3 or more distinct runs (state digest sources.promotion_due)

## oss-security — oss-security mailing list (openwall.com) [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.openwall.com/lists/oss-security/ · feed https://seclists.org/rss/oss-sec.rss
probe: new, 1 unseen in-window item(s)
  - 2026-12-21 OpenWRT: uhttpd pre-auth RCE etc. prior to 25.12.7 <https://seclists.org/oss-sec/2026/q4/1257>
notes … index https://www.openwall.com/lists/oss-security/<YYYY>/<MM>/ reads cleanly with extract and lists every post of the month (from the demoted duplicate openwall-oss-security, 2026-12-02T2049Z-intel).

## picus-security-blog — Picus Security Blog [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.picussecurity.com/resource/blog · recipe `sitemap https://www.picussecurity.com/sitemap.xml --prefix https://www.picussecurity.com/resource/blog/`
probe: new, 7 unseen in-window item(s) — 41 pages carry the lastmod 2026-12-21, a site-wide re-save rather than 41 new posts (34 listed by an earlier fire's probe and left out): take each post's date from the listing page before triaging (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-21 why breach and attack simulation solutions are the safest way for security validation <https://www.picussecurity.com/resource/blog/why-breach-and-attack-simulation-solutions-are-the-safest-way-for-security-validation>
  - 2026-12-21 validate security controls <https://www.picussecurity.com/resource/blog/validate-security-controls>
  - 2026-12-21 series c funding announcement <https://www.picussecurity.com/resource/blog/series-c-funding-announcement>
  - … 4 more: `python3 tools/plan_sweep.py <run-id> --items picus-security-blog`
notes …urce` lists the posts. | 2026-12-02 (platform review, v4.40): health_cmd is a sitemap scoped to the publication path, so plan_sweep probes this feedless source and source_health reads the same listing

## github-blog-git — GitHub Blog (Git security announcements) [standard/active, new, lookback 26 h, bridge, rel A]
url https://github.blog/open-source/git/ · recipe `feed https://github.blog/open-source/git/feed/`
probe: new, 2 unseen in-window item(s)
  - 2026-12-21 Highlights from Git 2.98 <https://blog.github.com/open-source/git/highlights-from-git-2-98/>
  - 2026-12-21 These are the Copilot skills GitHub employees use every day <https://blog.github.com/ai-and-ml/github-copilot/these-are-the-copilot-skills-github-employees-use-every-day/>
notes … distinct runs (state digest promotion_due). | 2026-12-06 health_cmd: the category's WordPress feed reads cleanly and is dated. Prompted by the platform review of 2026-12-06 (unprobed active records).

## broadcom-vmware-security-advisories — Broadcom security advisories (VMware VMSA, Tanzu, Symantec, CA enterprise software) [standard/active, new, lookback 26 h, api, rel A]
url https://support.broadcom.com/web/ecx/security-advisory?segment=VC · recipe `broadcom 20 --feed`, probed as `broadcom 20 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 1 unseen in-window item(s)
  - 2026-12-21 Enterprise Security Group Security Advisory for Critical Vulnerabilities in PHP (CVE-2026-151070, CVE-2026-150630, CVE-2026-151113, CVE-2026-150691, CVE-2026-128988) (Critical, 0 CVEs) <https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/40188>
notes … `extract`. Symantec's and some IMS ones redirect to a Broadcom sign-in (2026-12-03: 39897, 39845, 39632): the listing line is the lead, the CVE's EUVD record or the product's KB article the citation.

## ubuntu-usn — Ubuntu Security Notices (Canonical) [standard/active, new, lookback 26 h, rss, rel A]
url https://ubuntu.com/security/notices · feed https://ubuntu.com/security/notices/rss.xml
probe: new, 3 unseen in-window item(s)
  - 2026-12-21 USN-9847-2: Linux kernel (Raspberry Pi) vulnerabilities <https://ubuntu.com/security/notices/USN-9847-2>
  - 2026-12-21 USN-9782-2: jq vulnerabilities <https://ubuntu.com/security/notices/USN-9782-2>
  - 2026-12-21 USN-9888-1: PHP vulnerabilities <https://ubuntu.com/security/notices/USN-9888-1>
notes …y/CVE-<id> lists fixed builds per release and reads with `extract`. | 2026-11-24 intel fire (v4.25): promoted candidate to active: cited by 3 or more distinct runs (state digest sources.promotion_due)

## nsm-no — Nasjonal sikkerhetsmyndighet (NSM, Norway) [standard/candidate, new, lookback 26 h, rss, rel A]
url https://nsm.no/aktuelt/ · feed https://nsm.no/rss/alle-oppdateringer-fra-nsm/
probe: new, 1 unseen in-window item(s)
  - 2026-12-21 NSM forventer cyberoperasjoner i julen – ta systemer av nett! <https://nsm.no/aktuelt/nsm-forventer-cyberoperasjoner-i-julen-ta-systemer-av-nett>
notes … Norwegian national security authority; its 2026-11-20 post on the Azure API Management exploitation is the primary of a published entry. Feed verified; pages read with extract (Norwegian, translate).

## debian-security-tracker — Debian Security Tracker [standard/active, new, lookback 26 h, bridge, rel A]
url https://security-tracker.debian.org/tracker/ · feed https://www.debian.org/security/dsa · recipe `extract https://security-tracker.debian.org/tracker/CVE-2026-99362`
probe: new, 2 unseen in-window item(s)
  - 2026-12-21 DSA-6728-1 webkit2gtk - security update <https://lists.debian.org/debian-security-announce/2026/msg00651.html>
  - 2026-12-21 DSA-6727-1 sudo - security update <https://lists.debian.org/debian-security-announce/2026/msg00650.html>
notes …6-12-14 (S1): lists.debian.org and www.debian.org DSA pages answer extract with a proof-of-work challenge; extract security-tracker.debian.org/tracker/DSA-<n>-1 lists the DSA's CVEs and fixed version.

## anthropic-research — Anthropic (anthropic.com/research), security research and disclosure writeups [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.anthropic.com/research · recipe `sitemap https://www.anthropic.com/sitemap.xml --prefix https://www.anthropic.com/research/`
probe: new, 2 unseen in-window item(s) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-22 ai changing ai research <https://www.anthropic.com/research/ai-changing-ai-research>
  - 2026-12-21 aligning claude <https://www.anthropic.com/research/aligning-claude>
notes …ns) | 2026-12-03 (platform review): the probe reads the site's sitemap under the blog path, slug titles and lastmod dates, so a re-saved old post can show as new (take each post's date from its page).

## euvd-exploited-vendor-watch — ENISA EUVD vendor watch (exploited edge, file-transfer, remote-access, webmail, print, identity, collaboration and AI-serving products without a feed) [standard/active, new, lookback 26 h, api, rel A]
url https://euvd.enisa.europa.eu/search · recipe `enisa-euvd vendor Progress Software SolarWinds Roundcube Fortra Juniper Networks Barracuda Networks BeyondTrust Commvault Cleo CrushFTP Gladinet SimpleHelp RARLAB CyberArk Nextcloud Moodle Jenkins PaperCut Ubiquiti SmarterTools geoserver Ping Identity Omnissa ownCloud ONLYOFFICE TrueConf Sangoma FreePBX Hikvision Ahsay Kentico BerriAI langflow --days 7 --feed`, probed as `enisa-euvd vendor Progress Software SolarWinds Roundcube Fortra Juniper Networks Barracuda Networks BeyondTrust Commvault Cleo CrushFTP Gladinet SimpleHelp RARLAB CyberArk Nextcloud Moodle Jenkins PaperCut Ubiquiti SmarterTools geoserver Ping Identity Omnissa ownCloud ONLYOFFICE TrueConf Sangoma FreePBX Hikvision Ahsay Kentico BerriAI langflow --days 7 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 1 unseen in-window item(s)
  - 2026-12-21 Ubiquiti Inc: Ubiquiti Inc UniFi Mobile Routers · 6 CVE(s) CVE-2026-156816, CVE-2026-156817, CVE-2026-156818, CVE-2026-156819 and 2 more · max 7.2 <https://community.ui.com/releases/Security-Advisory-Bulletin-074/54fce862-9199-4e30-aa8d-25099f0073e8>
notes …ne-security-advisories), so the earlier remark that Zoho is covered through manageengine-metal no longer holds. Thirty-three vendors read in 14 s and listed 15 advisories for the 7 days to 2026-12-07.

## field-effect — Field Effect (security intelligence blog) [standard/active, new, lookback 26 h, rss, rel B]
url https://fieldeffect.com/blog · feed https://fieldeffect.com/blog/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-21 Eight Additional Mitel MiCollab Exploited <https://fieldeffect.com/blog/eight-additional-mitel-micollab-exploited> [covered? mitel micollab → 2026-12-04/mitel-misa-2026-0015-micollab-and-mivb-svi-vulnerabilities (publisher not cited, dated after its last update)]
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

## wiz-blog — Wiz Research Blog [standard/active, rotation, lookback 26 h, rss, rel B]
url https://www.wiz.io/blog · feed https://www.wiz.io/api/feed/cloud-threat-landscape/rss.xml
probe: stale-feed — 2026-10-21
notes …iz CIRT posts on 2026-10-19 and 2026-10-20; it was in no slice this fire, so include it in the next rotation. | 2026-12-03 (platform review, v4.64): fetch_method webfetch -> rss: its feed reads directly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## enisa-euvd window (read by the planner: do not fetch the listings again)
Triage these lines like probe items: drill a record only when its product and mechanics can clear PD-11(b) (exploited, or pre-auth RCE on an exposed edge class with a public PoC and verified scanning, or mechanics that force the timeline, on a product the constituency runs), through the vendor advisory its record references. A CVE already in cves_seen is covered ground: `coverage_lookup.py check` before treating it as new.
critical (9.0+) published 2026-12-21T00:55 to 2026-12-22T03:55 UTC: 69 record(s), 68 with no CVE in cves_seen, 3 of them already triaged by an earlier fire
  - Google: 17 records, max 9.6, Google Chrome · CVE-2026-141753, CVE-2026-141755, CVE-2026-141777, CVE-2026-141778, CVE-2026-141785, CVE-2026-141796, CVE-2026-141809, CVE-2026-141823, CVE-2026-141825, CVE-2026-141841, CVE-2026-141844, CVE-2026-141874 … 5 more · ref https://chromereleases.googleblog.com/2026/12/stable-channel-update-for-desktop_01009249016.html (a vendor batch: read the vendor's own bulletin, not each record)
  - Totolink: 10 records, max 10.0, Totolink A3700R; Totolink A950RG; Totolink CA3000X-PoE · CVE-2026-156281, CVE-2026-156337, CVE-2026-156338, CVE-2026-156339, CVE-2026-156340, CVE-2026-156347, CVE-2026-156581, CVE-2026-156583, CVE-2026-156584, CVE-2026-156586 · ref https://vuldb.com/vuln/462548 (a vendor batch: read the vendor's own bulletin, not each record)
  - EUVD-2026-163616 CVE-2026-156591 9.4 · D-Link DCS-1130L 1.08.8707; D-Link DCS-1100 1.08.8707 · published 2026-12-22T01:30 · ref https://vuldb.com/vuln/462553 · A vulnerability was detected in D-Link DCS-1100 and DCS-1130L 1.08.8707. This affects the function doIt of the file /var
  - EUVD-2026-163617 CVE-2026-156590 10.0 · D-Link DIR-868L 2.03B01; D-Link DIR-868L 2.05B02 · published 2026-12-22T01:15 · ref https://vuldb.com/vuln/462552 · A security vulnerability has been detected in D-Link DIR-868L 2.03B01/2.05B02. Affected by this issue is some unknown fu
  - EUVD-2026-162852 CVE-2026-156354 10.0 · D-Link DCS-933L 1.14.11 · published 2026-12-21T10:00 · ref https://vuldb.com/vuln/462212 · A flaw has been found in D-Link DCS-933L 1.14.11. This affects the function landap_change_idpassword of the component la
  - EUVD-2026-163597 CVE-2026-156589 10.0 · TRENDnet TV-IP751WIC 1.03.03 · published 2026-12-22T01:00 · ref https://vuldb.com/vuln/462551 · A weakness has been identified in TRENDnet TV-IP751WIC 1.03.03. Affected by this vulnerability is the function landap_au
  - EUVD-2026-163596 CVE-2026-156588 10.0 · TRENDnet TEW-751DR 1.03B03 · published 2026-12-22T00:45 · ref https://vuldb.com/vuln/462550 · A security flaw has been discovered in TRENDnet TEW-751DR 1.03B03. Affected is the function genacgi_main of the file /ht
  - EUVD-2026-163595 CVE-2026-156587 10.0 · TRENDnet TV-IP121W 1.1.1 Build 36 · published 2026-12-22T00:30 · ref https://vuldb.com/vuln/462549 · A vulnerability was identified in TRENDnet TV-IP121W 1.1.1 Build 36. This impacts an unknown function. Such manipulation
  - EUVD-2026-163274 CVE-2026-154685 9.3 · joomcoder.com JoomCCK extension for Joomla 1.0-6.4.4 · published 2026-12-21T16:59 · ref https://www.joomcoder.com/ · Joomla Extension - joomcoder.com - Privilege escalation through user group selection in Register field in JoomCCK extens
  - EUVD-2026-163267 CVE-2026-154683 9.3 · joomcoder.com JoomCCK extension for Joomla 1.0-6.4.4 · published 2026-12-21T16:55 · ref https://www.joomcoder.com/ · Joomla Extension - joomcoder.com - Unauthenticated OS command injection in Audio field in JoomCCK extension 1.0-6.4.4 - 
  - EUVD-2026-163249 CVE-2026-154684 9.3 · joomcoder.com JoomCCK extension for Joomla 1.0-6.4.4 · published 2026-12-21T16:44 · ref https://www.joomcoder.com/ · Joomla Extension - joomcoder.com - Unauthenticated SQL injection in Multi-level select and Geo fields in JoomCCK extensi
  - EUVD-2026-162908 CVE-2026-152231 9.6 · Apache Software Foundation Apache Syncope 3.0.0-M0 ≤3.0.16; Apache Software Foundation Apache Syncope 4.1.0-M0 ≤4.1.4; Apache Software Foundation Apache Syncope 4.0.0-M0 ≤4.0.9 · published 2026-12-21T11:58 · ref https://lists.apache.org/thread.html/swfh054tf7hphhybq4qkbo6yfggt7y87 · Improper neutralization of special elements used in an expression language statement ('expression language injection') v
  - EUVD-2026-163143 CVE-2026-134176 9.8 · Apache Software Foundation Apache Roller 6.1.6 ≤6.1.7 · published 2026-12-21T14:49 · ref https://github.com/apache/roller/commit/2a289ce356890e789955089cd84af73a5cecaacb · Improper Neutralization of Special Elements used in an Expression Language Statement ('Expression Language Injection') v
  - EUVD-2026-162947 CVE-2026-156532 9.5 · Openpanel-dev openpanel <3.16.2 · published 2026-12-21T12:53 · ref https://github.com/Openpanel-dev/openpanel/security/advisories/GHSA-49hg-9qhc-4623 · OpenPanel before 3.16.2 decodes images fetched from caller-supplied URLs in its unauthenticated /misc/og and /misc/favic
  - EUVD-2026-162949 CVE-2026-156530 9.4 · Openpanel-dev openpanel <3.38.0 · published 2026-12-21T12:53 · ref https://github.com/Openpanel-dev/openpanel/security/advisories/GHSA-8vg5-8rxw-wx38 · OpenPanel before 3.38.0 contains a sandbox escape vulnerability in the webhook JavaScript template validator that allows
  - EUVD-2026-162864 CVE-2026-156488 9.2 · Pydantic logfire 0.27.0 <6.0.1 · published 2026-12-21T09:32 · ref https://github.com/pydantic/logfire/security/advisories/GHSA-jr2p-9px8-3rhq · When an application logs a user-controlled mapping through the LogfireLoggingHandler of the Logfire Python SDK, as in lo
  - EUVD-2026-162865 CVE-2026-156489 9.2 · Pydantic logfire 3.12.0 <6.0.1 · published 2026-12-21T09:32 · ref https://github.com/pydantic/logfire/security/advisories/GHSA-rgqf-mf77-7rcf · When an application instrumented with logfire.instrument_mcp() from the Logfire Python SDK calls a tool of an MCP server
  - EUVD-2026-163308 CVE-2026-155390 9.1 · ShaneIsrael fireshare < 1.7.9 · published 2026-12-21T17:45 · ref https://github.com/fireshare-app/fireshare/security/advisories/GHSA-rj8v-23p2-jprf · Fireshare facilitates self-hosted media and link sharing. Prior to version 1.7.9, an SSRF vulnerability where logged-in 
  - EUVD-2026-163309 CVE-2026-155389 9.8 · ShaneIsrael fireshare < 1.7.8 · published 2026-12-21T17:45 · ref https://github.com/fireshare-app/fireshare/security/advisories/GHSA-j6gq-jchg-q883 · Fireshare facilitates self-hosted media and link sharing. Prior to version 1.7.8, an unauthenticated LDAP Injection in a
  - EUVD-2026-162743 CVE-2026-86704 9.8 · Unknown PasswordFree <1.1.8 · published 2026-12-21T06:00 · ref https://wpscan.com/vulnerability/ff9d3053-be3e-4cb9-903e-cea48be9eb15/ · The PasswordFree WordPress plugin before 1.1.8 does not correctly verify the login code on one of its REST routes, allow
  - EUVD-2026-162745 CVE-2026-87751 9.8 · Unknown WooCommerce Live Preview <3.0.0 · published 2026-12-21T06:00 · ref https://wpscan.com/vulnerability/e6ba031f-261a-4b16-9a66-d00a11a06a4a/ · The WooCommerce Live Preview WordPress plugin before 3.0.0 does not validate the type or extension of uploaded files bef
  - EUVD-2026-163368 CVE-2026-85269 9.3 · Google Cloud Dataproc Metastore <2026-11-26; Google Cloud Managed Service for Apache Spark (Cloud Dataproc) 2.3.0 <2.3.42 · published 2026-12-21T18:57 · ref https://docs.cloud.google.com/dataproc-metastore/docs/release-notes#December_19_2026 · A Deserialization of Untrusted Data vulnerability in the Thrift metastore expression processing component in Google Clou
  - EUVD-2026-163130 CVE-2026-156537 9.3 · rennf93 guard-core <3.13.0 · published 2026-12-21T14:28 · ref https://github.com/Guard-Core/guard-core/security/advisories/GHSA-x96c-fcg2-x2f9 · Guard Core before 3.13.0 contains an authentication bypass vulnerability in the require_auth and api_key_auth decorators
  - EUVD-2026-163318 CVE-2026-156789 9.3 · pion interceptor <2.1.2 · published 2026-12-21T17:30 · ref https://github.com/Hacker-Valley-Media/Interceptor/issues/274 · Interceptor before 2.1.2 contains a missing origin validation vulnerability in startWsServer that allows remote attacker
  - EUVD-2026-163564 CVE-2026-156935 9.3 · smodels <3.3.0 · published 2026-12-21T22:45 · ref https://github.com/SModelS/smodels/issues/58 · SModelS before 3.3.0 contains an eval injection vulnerability in DatabaseServer.lookUpResult() that allows unauthenticat
  - EUVD-2026-163271 CVE-2026-154392 9.1 · Sonatype Nexus Repository 3 3.0.0 <3.99.0 · published 2026-12-21T16:57 · ref https://support.sonatype.com/hc/en-us/articles/58676340610963/ · Nexus Repository 3 does not properly invalidate format-specific bearer tokens when a local user account is deleted. If a
  - EUVD-2026-163447 CVE-2026-70625 9.2 · teableio teable 1.7.0 ≤1.10.0 · published 2026-12-21T21:06 · ref https://help.teable.ai/en/deploy/env#secrets-and-rotation · Teable self-hosted 1.7.0 through 1.10.0, including release build release.2026-12-19T13-35-10Z.4428, contains an insecure
  - EUVD-2026-163121 CVE-2026-156555 9.2 · WGDashboard <4.3.5 · published 2026-12-21T14:28 · ref https://github.com/WGDashboard/WGDashboard/security/advisories/GHSA-498c-2w7w-wq2c · WGDashboard before 4.3.5 contains a race condition in the auth_req hook that stores API key validation in process-wide D
  - EUVD-2026-163467 CVE-2026-152738 9.8 · WebPros Sitejet Builder for cPanel <4.15.6-1 · published 2026-12-21T22:03 · ref https://support.cpanel.net/hc/en-us/articles/45887408663063-Vulnerability-CVE-2026-152738-Unauthenticated-Remote-Code-Execution-in-Sitejet-Builder-for-cPanel · Argument injection in Sitejet Builder for cPanel before 4.15.6 allows remote attackers to execute arbitrary commands as 
  - EUVD-2026-163107 CVE-2026-156569 9.3 · Webmin ≤2.680 · published 2026-12-21T14:28 · ref https://github.com/webmin/webmin/commit/c65f8296891ad2b2fa740810a78359edcff68d40 · Webmin through 2.680 contains an authentication bypass vulnerability in miniserv's full PAM conversation login that allo
  - EUVD-2026-162880 CVE-2026-156447 9.6 · Yealink MeetingBar A40 289.320.0.5 <289.320.0.106; Yealink CTP25 311.320.0.5 <311.320.0.137 · published 2026-12-21T10:52 · ref https://www.yealink.com/en/trust-center/security-bulletins/arbitrary-file-read-and-write-vulnerability-in-file-transfer-of-yealink-devices · The file transfer service of Yealink Devices does not enforce path scope restrictions. An actor with valid credentials m
  - EUVD-2026-163099 CVE-2026-156577 9.3 · alerta 8.6.0 <9.1.1 · published 2026-12-21T14:28 · ref https://github.com/alerta/alerta/security/advisories/GHSA-6mmw-cxmg-7xx3 · Alerta 8.6.0 before 9.1.1 contains a missing authorization vulnerability in the permission decorator that lets unauthent
  - EUVD-2026-163326 CVE-2026-156781 9.1 · authlib joserfc 1.7.7 <1.8.0 · published 2026-12-21T17:30 · ref https://github.com/authlib/joserfc/commit/bf664155d1d057779c0db93ac2e677dba75c86e5 · Authlib joserfc 1.7.7 before 1.8.0 contains an incomplete denylist in OctBinding.import_from_bytes() that accepts certif
  - EUVD-2026-163122 CVE-2026-156554 9.3 · Daptin <0.13.85 · published 2026-12-21T14:28 · ref https://github.com/daptin/daptin/security/advisories/GHSA-f2q3-963q-6wwp · Daptin before 0.13.85 contains an authentication bypass vulnerability that allows unauthenticated attackers to impersona
  - EUVD-2026-163348 CVE-2026-150277 9.0 · dedicatedcode reitti < 5.8.0 · published 2026-12-21T18:14 · ref https://github.com/dedicatedcode/reitti/security/advisories/GHSA-5xp7-4c9r-2wxr · Reitti is a personal location tracking and analysis application. Reitti allows users to create custom map styles. Prior 
  - EUVD-2026-163574 CVE-2026-156925 9.3 · ikaros-dev ikaros 0.11.0 <1.2.7 · published 2026-12-21T22:46 · ref https://github.com/ikaros-dev/ikaros/security/advisories/GHSA-8wch-8qwh-4r87 · Ikaros 0.11.0 before 1.2.7 contains a missing authentication vulnerability that allows unauthenticated attackers to acce
  - EUVD-2026-163535 CVE-2026-156964 9.3 · khoj-ai khoj 1.42.0 <2.0.0 · published 2026-12-21T22:45 · ref https://github.com/khoj-ai/khoj/commit/1a98b6f946cbe01017842ad936d0e99262dbbd41 · Khoj 1.42.0 before 2.0.0 contains an insecure default configuration that exposes the computer service's VNC port 5900 on
  - EUVD-2026-139548 CVE-2026-139877 9.1 · n/a mysql2 <3.25.0 · published 2026-12-21T19:32 · ref https://github.com/sidorares/node-mysql2/security/advisories/GHSA-f763-mv98-7rv9 · mysql2: SQL injection under the server's NO_BACKSLASH_ESCAPES SQL mode
  - EUVD-2026-163106 CVE-2026-156570 9.3 · xtekky gpt4free ≤9.2.8 · published 2026-12-21T14:28 · ref https://github.com/xtekky/gpt4free/issues/3652 · gpt4free through 9.2.8 contains a missing authentication vulnerability in the POST /mcp JSON-RPC endpoint that allows un
  - EUVD-2026-163359 CVE-2026-155815 9.3 · yzfly mcp-python-interpreter 1.2.4 ≤1.2.5 · published 2026-12-21T18:29 · ref https://github.com/yzfly/mcp-python-interpreter/issues/17 · mcp-python-interpreter versions 1.2.4 through 1.2.5 contain a missing authentication vulnerability in the streamable-htt
  - triaged and dropped by 2026-12-21T0355Z-intel (3, not covered since): CVE-2026-156256 (Linksys Velop LN1100), CVE-2026-156255 (Linksys Velop LN1100), CVE-2026-156254 (Linksys Velop LN1100). Re-open one only on a new fact (exploitation, a vendor advisory, a PoC).
exploited listing, updated in the window: 0 record(s)
already in cves_seen (1): CVE-2026-156441 (2026-12-21)

# Revised advisories behind covered entries — 16 changed of 297 watched (0 seeded, 0 unreadable, 280 unchanged)

Each page below is cited by the named entry and changed since the fire named read it. The fresh read is in this run's cache: `fetch_source.py --run <run-id> --grep '<term>' cached <URL>` prints its matching passages without a download (for a page shown `read as` a twin, pass the twin URL). Triage each on its added lines first: return an `update-of:<entry-id>` item only when the change moves what a defender does (exploitation status or attribution, a fixed version or its date added or replaced, a product or version moved into or out of the affected list, severity, a workaround withdrawn), after checking the entry does not already carry it, and name the revision as the page prints it. A line marked `!` is the publisher's own revision note, a dated note saying what the revision added or a row moving products or fixes: a clause resting on what it added names that revision and its date, and it is never churn until you have checked every product and version it names against the entry's wording. A page whose added lines name a product, a fixed build or an upgrade target is dropped only with its own reason (v4.148: the 2026-12-18 and 12-19 fires dropped Cisco ASA v1.1, Siemens SSA-810379 V1.2 and a Barracuda revision in a lumped list, and each had added a product, a configuration or a changed fix the entries lacked): name the line you checked and where the entry already says it. Navigation, styling and re-dated boilerplate are dropped. Removed lines are counted, never stored (a snapshot keeps line hashes only, so no file holds the old text): compare the added lines with the entry's own wording, and `--grep` the cached page for the rest (`fetch_source.py --run <run-id> --grep '<regex>' cached <URL>`). Record the outcome in one source_ledger row `{ id: revision-watch, attempted: true, in_horizon_items: <changed>, returned: <items>, note: "<host>: <one-word reason>; …" }`.

## https://cert-portal.siemens.com/productcert/csaf/ssa-810379.json
entries 2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce · +14/−8 lines since 2026-12-20T1406Z-audit (2026-12-20)
  ! - 2026-12-21 v4: Added fixed versions to Sinteso FS20 EN engineering and SWING tools
  + - mitigation: Update Java to a version that addresses the vulnerability once available. Until the update can be applied, add the following parameter to the client's JVM startup arguments: -XX:-UseBASE64Intrinsics (9 prod
  + - none_available: Currently no fix is available (4 product(s): Desigo CC Advanced Reporting V8, Desigo CC Advanced Reporting V9, Siveillance Control, Siveillance Control Pro)
  + - vendor_fix: Update to V13.0.1.R or later version (1 product(s): F-FXS2009 SintesoView >= V13.0.0.R < V13.0.1.R)
  + - vendor_fix: Update to V13.0.1.R or later version (1 product(s): F-FXS7009 Cerberus Remote >= V13.0.0.R < V13.0.1.R)
  + - vendor_fix: Update to V13.0.1.R or later version (1 product(s): F-FXS2002 Sinteso Works >= V13.0.0.R < V13.0.1.R)
  + - vendor_fix: Update to V13.0.1.R or later version (1 product(s): F-FXS7212 Cerberus Engineering tool >= V13.0.0.R < V13.0.1.R)
  + - vendor_fix: Update to V4.1.1.R or later version (1 product(s): F-FX2061-XL_xx_x (SWING) >= V4.1.0.R < V4.1.1.R)
  + … 6 more added lines (read the cached page)

## https://cert-portal.siemens.com/productcert/html/ssa-810379.html
entries 2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce · +18/−10 lines since 2026-12-20T1406Z-audit (2026-12-20)
  + | All versions >= V4.1.0.R \< V4.1.1.R affected by [CVE-2026-114938](https://cert-portal.siemens.com/productcert/html/ssa-810379.html#cve-2026-114938) | Update to V4.1.1.R or later version |
  + | All versions >= V13.0.0.R \< V13.0.1.R affected by [CVE-2026-114938](https://cert-portal.siemens.com/productcert/html/ssa-810379.html#cve-2026-114938) | Update to V13.0.1.R or later version |
  + Product-specific remediations or mitigations can be found in the section
  + [Known Affected Products](https://cert-portal.siemens.com/productcert/html/ssa-810379.html#affected-products-section).
  ! | V1.3 (2026-12-21): | Added fixed versions to Sinteso FS20 EN engineering and SWING tools |
  + | F-FX2061-XL_xx_x (SWING) All versions >= V4.1.0.R < V4.1.1.R affected by CVE-2026-114938 | Update to V4.1.1.R or later version See further recommendations from section Mitigations |
  + | F-FXS2002 Sinteso Works All versions >= V13.0.0.R < V13.0.1.R affected by CVE-2026-114938 | Update to V13.0.1.R or later version See further recommendations from section Mitigations |
  + | F-FXS2009 SintesoView All versions >= V13.0.0.R < V13.0.1.R affected by CVE-2026-114938 | Update to V13.0.1.R or later version See further recommendations from section Mitigations |
  + … 10 more added lines (read the cached page)

## https://cert.europa.eu/publications/security-advisories/2026-029
entries 2026-12-19/cve-2026-127227-red-hat-keycloak-external-identity-brokering · +4/−1 lines since 2026-12-21T0355Z-intel (2026-12-21)
  + \[1\] [https://access.redhat.com/security/cve/cve-2026-127227](https://access.redhat.com/security/cve/cve-2026-127227)
  + - *21/12/2026 --- v1.1 -- Add missing references*
  + \[2\] [https://github.com/keycloak/keycloak/releases/tag/26.8.3](https://github.com/keycloak/keycloak/releases/tag/26.8.3)
  + \[3\] [https://access.redhat.com/errata/RHSA-2026:115617](https://access.redhat.com/errata/RHSA-2026:115617)

## https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-162503
entries 2026-12-21/quantum-catdv-server-cve-2026-156441-zero-day-exploited · +1/−1 lines since 2026-12-21T0355Z-intel (2026-12-21)
  + # EUVD-2026-162503 (CVE-2026-156441, GHSA-6r3h-48p6-55fc)

## https://hol.org/blog/cve-2026-126124-ivanti-itsm-rce
entries 2026-12-13/cve-2026-126124-ivanti-it-service-management-unauthenticated · +1/−1 lines since 2026-12-21T0355Z-intel (2026-12-21)
  + date_modified: "2026-12-22" # JSON-LD dateModified

## https://previdian.com/CVE-2026-145705
entries 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · +4/−4 lines since 2026-12-21T0355Z-intel (2026-12-21)
  + Updated 22 Dec 2026
  + date_modified: "2026-12-21" # JSON-LD dateModified
  + CVE-2026-145705 exploitation attempts over the last 14 days
  + 22 Dec

## https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-nginx-nov-2026-e8jska2s
entries 2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws · +4/−3 lines since 2026-12-18T0355Z-intel (2026-12-18)
  + [Shield available](https://bst.cloudapps.cisco.com/bugsearch/bug/CSCwx92292)Nexus 7000 Series Switches Not affected - Nexus 9000 Series Fabric Switches in ACI mode Not affected - Secure Firewall Adaptive Security Applian
  ! - Version Description Section Status Date 1.13 Added information about Live Protect shield availability for Cisco NX-OS Software. Affected Products Interim 2026-DEC-21 1.12 Added a fixed release to Catalyst Center. Added
  + 10.7.1 (Dec 2026)
  + | Nexus 3000/9000 Series Switches in standalone NX-OS mode | CSCwx92292 | 10.3.11 (Dec 2026)10.4.9 (Jan 2027)10.5.7 (Dec 2026)10.6.5 (Feb 2027)10.7.1 (Dec 2026)Shield available |

## https://socradar.io/blog/us-government-exploitation-nemesiis-cve-2026-142748/
entries 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · +3/−3 lines since 2026-12-19T0355Z-intel (2026-12-19)
  + The files record access to the web servers themselves, with no sign of lateral movement, Active Directory compromise, ransomware or bulk data theft. Three details widen the risk: shells ran under domain accounts on at le
  + - On **25 hosts**, the threat actor **recorded SYSTEM-level execution** through PrintSpoofer, EfsPotato and PrintNotifyPotato variants, with GodPotato staged on the payload server
  + A second public NemesIIS tool, documented in Chinese, was cloned into its own folder and copied into the working directory. From there, the operator built **their own variants**: WAF-evasion versions, a dual-mode version

## https://access.redhat.com/security/cve/CVE-2026-114461
entries 2026-12-19/cve-2026-127227-red-hat-keycloak-external-identity-brokering · +2/−2 lines since 2026-12-20T1406Z-audit (2026-12-20) · no signal words
  + | Red Hat build of Keycloak 26.4 | RHSA-2026:115617 | 2026-12-15 | keycloak-services, rhbk/keycloak-rhel9 |
  + | Red Hat build of Keycloak 26.6 | RHSA-2026:115628 | 2026-12-15 | keycloak-services, rhbk/keycloak-rhel9 |

## https://access.redhat.com/security/cve/CVE-2026-127227
entries 2026-12-19/cve-2026-127227-red-hat-keycloak-external-identity-brokering · +2/−2 lines since 2026-12-20T0355Z-intel (2026-12-20) · no signal words
  + | Red Hat build of Keycloak 26.4 | RHSA-2026:115617 | 2026-12-15 | keycloak-services, rhbk/keycloak-rhel9 |
  + | Red Hat build of Keycloak 26.6 | RHSA-2026:115628 | 2026-12-15 | keycloak-services, rhbk/keycloak-rhel9 |

## https://github.com/mandiant/Vulnerability-Disclosures/blob/master/2026/MNDT-2026-0059.md
entries 2026-12-17/cve-2026-151754-barracuda-email-security-gateway · +1/−0 lines since 2026-12-17T0355Z-intel (2026-12-17) · no signal words
  + - 2026-12-11: Issue reported to Mandiant by Barracuda and CVE reservation requested

## https://security.business.xerox.com/wp-content/uploads/2026/12/Xerox-Security-Bulletin-XRX26-023-for-NemesIIS-CVE-2026-142748.pdf
entries 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · +0/−11 lines since 2026-12-21T0355Z-intel (2026-12-21) · no signal words

## https://securitydocs.business.xerox.com/wp-content/uploads/2026/11/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v6.pdf
entries 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november · +0/−11 lines since 2026-12-21T0355Z-intel (2026-12-21) · no signal words

## https://securitydocs.business.xerox.com/wp-content/uploads/2026/11/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v7.pdf
entries 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november · +0/−11 lines since 2026-12-21T0355Z-intel (2026-12-21) · no signal words

## https://www.ncsc.gov.ie/pdfs/2612150283_CVE-2026-151937.pdf
entries 2026-12-16/cve-2026-151937-draytek-vigor2962-vigor3910-and-vigor3912 · +0/−11 lines since 2026-12-21T0355Z-intel (2026-12-21) · no signal words

## https://www.quantum.com/en/service-support/security-bulletins/
entries 2026-12-21/quantum-catdv-server-cve-2026-156441-zero-day-exploited · +1/−0 lines since 2026-12-21T0355Z-intel (2026-12-21) · no signal words
  + Open

Re-rendered (almost no line matches the last read: a new layout or reader, re-seeded, not compared; open one by hand only when its entry's fix or exploitation status rests on it): https://news.typo3.com/security/advisory/typo3-core-sa-2026-040 (2026-12-16/typo3-december-2026-releases-unauthenticated-disclosure)

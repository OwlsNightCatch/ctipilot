# Your mission (S1)

Which vulnerabilities entered *confirmed* in-the-wild exploitation in-window? Which new flaws carry the imminent-exploitation profile (pre-auth RCE on an exposed edge class plus a public PoC plus verified scanning, or mechanics that force the timeline)? A flaw the regular patch cycle handles is a one-line drop. For every scheduled multi-product release in the window (Patch Tuesday, Oracle, SAP, Adobe, Fortinet, Ivanti, Cisco bundles, a CERT's multi-product bundle), which CVEs are exploited, publicly disclosed, or pre-auth network-reachable at CVSS ≥ 9.0? Each returns as an item or with a one-line drop reason, read from the vendor's own structured table (risk matrix, CSAF, update guide: for Microsoft one `msrc triage <YYYY-Mon>` prints every row at this bar, v4.115, and for Oracle one `oracle triage <YYYY-Mon>`, v4.117). Did a vendor or CERT revise an advisory a recent entry cites, or one behind an entry that still marks a CVE no-patch (replaced hotfix, new exploitation status, incomplete fix)? The revision watch at the end of your slice answers it mechanically: every cited advisory that changed since an earlier fire read it, with the lines the publisher added. Each one that moves what a defender does is an `update-of` item. Watchlisted products (the definition's § Organization watchlist duties). Shape: exploitation ground truth first (KEV, EUVD), then advisories and exploit research. Every candidate CVE pivots to the vendor advisory for component, prerequisites, affected and fixed versions, exploitation status with the named cluster, and passages.

# Slice S1 — 57 records (window 26 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row). An item marked `[covered? <term> → <entry>]` names a story that in-window entry carries: open it only when its title promises a development the entry lacks (`coverage_lookup.py check` prints the entry), and when the term is a false match, triage it as new. A mark reading `<CVE> (older entry)` names an entry outside the coverage window that carries the CVE: news on it is most likely a development, an update record on that entry when it clears PD-11.

## advisories-ncsc-nl — NCSC-NL — Security Advisories [essential/active, essential, lookback 26 h, rss, rel A]
url https://advisories.ncsc.nl/rss/advisories
probe: new, 9 unseen in-window item(s)
  - 2026-12-10 NCSC-2026-0561 [1.00] [H/H] Kwetsbaarheden verholpen in Microsoft Internet Information Services (IIS) <https://advisories.ncsc.nl/advisory?id=NCSC-2026-0561>
  - 2026-12-10 NCSC-2026-0560 [1.00] [H/H] Kwetsbaarheden verholpen in Citrix NetScaler <https://advisories.ncsc.nl/advisory?id=NCSC-2026-0560>
  - 2026-12-10 NCSC-2026-0559 [1.00] [M/H] Kwetsbaarheden verholpen in Palo Alto Networks PAN-OS <https://advisories.ncsc.nl/advisory?id=NCSC-2026-0559> [covered? palo alto networks pan os → 2026-12-10/cve-2026-0342-palo-alto-networks-pan-os-saml-signature-flaw; palo alto networks pan os → 2026-10-22/pan-os-panorama-php2shell-mgmt-interface-no-fixed-release]
  - 2026-12-10 NCSC-2026-0558 [1.00] [M/H] Kwetsbaarheden verholpen in Adobe Dreamweaver Desktop <https://advisories.ncsc.nl/advisory?id=NCSC-2026-0558>
  - 2026-12-10 NCSC-2026-0557 [1.00] [M/H] Kwetsbaarheden verholpen in Adobe Acrobat Reader <https://advisories.ncsc.nl/advisory?id=NCSC-2026-0557>
  - 2026-12-10 NCSC-2026-0556 [1.00] [M/H] Kwetsbaarheden verholpen in Adobe Experience Manager <https://advisories.ncsc.nl/advisory?id=NCSC-2026-0556>
  - 2026-12-10 NCSC-2026-0555 [1.00] [M/H] Kwetsbaarheden verholpen in meerdere Fortinet producten <https://advisories.ncsc.nl/advisory?id=NCSC-2026-0555>
  - 2026-12-10 NCSC-2026-0554 [1.00] [M/H] Kwetsbaarheden verholpen in Drupal Webform module en andere modules <https://advisories.ncsc.nl/advisory?id=NCSC-2026-0554>
  - 2026-12-10 NCSC-2026-0553 [1.00] [H/H] Kwetsbaarheid verholpen in Cisco Secure Email Gateway <https://advisories.ncsc.nl/advisory?id=NCSC-2026-0553> [covered? cisco secure email gateway → 2026-12-10/cve-2026-131530-cisco-secure-email-gateway-unauthenticated]
notes …orking read. | 2026-12-05 v4.67: `extract https://advisories.ncsc.nl/advisory?id=<id>` reads the advisory through its CSAF and caches it under that URL; `ncsc-nl csaf <id>` caches the same text there.

## anssi-fr — ANSSI / CERT-FR [essential/active, essential, lookback 26 h, api, rel A]
url https://www.cert.ssi.gouv.fr/ · feed https://www.cert.ssi.gouv.fr/feed/
probe: new, 10 unseen in-window item(s)
  - 2026-12-10 Multiples vulnérabilités dans MongoDB (10 décembre 2026) <https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1720/>
  - 2026-12-10 Multiples vulnérabilités dans les produits Palo Alto Networks (10 décembre 2026) <https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1716/>
  - 2026-12-10 Multiples vulnérabilités dans Papercut (10 décembre 2026) <https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1721/>
  - 2026-12-10 Multiples vulnérabilités dans les produits Fortinet (10 décembre 2026) <https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1718/>
  - 2026-12-10 Multiples vulnérabilités dans Apache HTTP Server (10 décembre 2026) <https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1714/>
  - 2026-12-10 Vulnérabilité dans Cisco Secure Email Gateway (10 décembre 2026) <https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1719/> [covered? cisco secure email gateway → 2026-12-10/cve-2026-131530-cisco-secure-email-gateway-unauthenticated]
  - 2026-12-10 Multiples vulnérabilités dans LibreNMS (10 décembre 2026) <https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1715/>
  - 2026-12-10 Multiples vulnérabilités dans Traefik (10 décembre 2026) <https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1717/>
  - 2026-12-10 Multiples vulnérabilités dans Xen (10 décembre 2026) <https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1713/>
  - 2026-12-10 Vulnérabilité dans Cisco Secure Email Gateway (10 décembre 2026) <https://www.cert.cyber.gouv.fr/alerte/CERTFR-2026-ALE-022/> [covered? cisco secure email gateway → 2026-12-10/cve-2026-131530-cisco-secure-email-gateway-unauthenticated]
notes …record every fire instead of waiting for rotation (40 dated items, newest 2026-12-01). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## bsi-de — BSI Germany — CERT-Bund WID [essential/active, essential, lookback 26 h, rss, rel A]
url https://wid.cert-bund.de/content/public/securityAdvisory/rss · recipe `bsi-rss --hours 48 --feed`, probed as `bsi-rss --hours 48 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 37 unseen in-window item(s)
  - 2026-12-10 [NEU] [hoch] Portainer: Mehrere Schwachstellen (WID-SEC-2026-5195) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5195>
  - 2026-12-10 [NEU] [mittel] PJSIP: Schwachstelle ermöglicht Denial of Service (WID-SEC-2026-5194) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5194>
  - 2026-12-10 [NEU] [mittel] Linux Kernel: Mehrere Schwachstellen ermöglichen nicht spezifizierten Angriff (WID-SEC-2026-5193) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5193>
  - 2026-12-10 [NEU] [mittel] rsyslog: Schwachstelle ermöglicht Denial of Service (WID-SEC-2026-5192) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5192>
  - 2026-12-10 [NEU] [mittel] OpenJPEG: Schwachstelle ermöglicht Denial of Service (WID-SEC-2026-5191) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5191>
  - 2026-12-10 [NEU] [mittel] Devolutions Remote Desktop Manager: Mehrere Schwachstellen (WID-SEC-2026-5190) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5190>
  - 2026-12-10 [NEU] [mittel] ProFTPD: Schwachstelle ermöglicht Umgehen von Sicherheitsvorkehrungen (WID-SEC-2026-5189) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5189>
  - 2026-12-10 [NEU] [hoch] Dropbear SSH: Schwachstelle ermöglicht Offenlegung von Informationen (WID-SEC-2026-5188) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5188>
  - 2026-12-10 [NEU] [mittel] Composer: Schwachstelle ermöglicht Ausführen von beliebigem Programmcode mit Benutzerrechten (WID-SEC-2026-5187) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5187>
  - 2026-12-10 [NEU] [hoch] Budibase: Mehrere Schwachstellen (WID-SEC-2026-5186) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5186>
  - 2026-12-10 [NEU] [mittel] Argo Workflows: Schwachstelle ermöglicht Denial of Service (WID-SEC-2026-5185) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5185>
  - 2026-12-10 [NEU] [hoch] xwiki: Schwachstelle ermöglicht Codeausführung (WID-SEC-2026-5184) <https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5184>
  - … 25 more: `python3 tools/plan_sweep.py <run-id> --items bsi-de`
notes …ortal URL>` reads a WID-SEC advisory through its CSAF (notes, products, CVEs, references, revision history) and caches it under the portal URL entries cite; `bsi-csaf <id>` caches the same text there.

## cert-eu — CERT-EU [essential/active, essential, lookback 26 h, api, rel A]
url https://cert.europa.eu/publications/security-advisories · feed https://cert.europa.eu/publications/security-advisories-rss
probe: new, 3 unseen in-window item(s), 1 already cited
  - 2026-12-10 2026-027: Critical Vulnerabilities in Citrix NetScaler Products <https://cert.europa.eu/publications/security-advisories/2026-027/>
  - 2026-12-10 2026-026: Critical Code Injection Vulnerability in Cisco Secure Email Gateway <https://cert.europa.eu/publications/security-advisories/2026-026/> [covered? cisco secure email gateway → 2026-12-10/cve-2026-131530-cisco-secure-email-gateway-unauthenticated]
  - 2026-12-10 2026-025: Critical Vulnerability in F5 BIG-IP Access Policy Manager <https://cert.europa.eu/publications/security-advisories/2026-025/> [covered? f5 big ip access policy manager → 2026-12-10/cve-2026-145717-f5-big-ip-apm-unauthenticated-code-execution]
notes …3 (platform review, v4.64): the advisories RSS (the one `cert-eu recent` parses) is the probe feed, so a quiet day costs S1 no call. Its CET stamps read as UTC, an hour late, inside the window margin.

## cert-pl — CERT Polska / NASK [essential/active, essential, lookback 26 h, rss, rel A]
url https://cert.pl/en/news/ · feed https://cert.pl/en/rss.xml
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-08

## cisa-advisories — CISA Cybersecurity Advisories [essential/active, essential, lookback 26 h, bridge, rel A]
url https://www.cisa.gov/news-events/cybersecurity-advisories · feed https://www.cisa.gov/cybersecurity-advisories/all.xml · recipe `cisa csaf-recent 10`
probe: new, 9 unseen in-window item(s)
  - 2026-12-10 CISA Adds Four Known Exploited Vulnerabilities to Catalog <https://www.cisa.gov/news-events/alerts/2026/12/10/cisa-adds-four-known-exploited-vulnerabilities-catalog>
  - 2026-12-10 Systerel S2OPC <https://www.cisa.gov/news-events/ics-advisories/icsa-26-344-06>
  - 2026-12-10 Sunhillo Sureline <https://www.cisa.gov/news-events/ics-advisories/icsa-26-344-05>
  - 2026-12-10 Cirrus Link Solutions, LLC. MQTT Engine module for Inductive Automation Ignition <https://www.cisa.gov/news-events/ics-advisories/icsa-26-344-01>
  - 2026-12-10 Dynon SkyView HDX EFIS <https://www.cisa.gov/news-events/ics-advisories/icsa-26-344-03>
  - 2026-12-10 Sungrow Logger1000A <https://www.cisa.gov/news-events/ics-advisories/icsa-26-344-04>
  - 2026-12-10 CyberPower Systems PowerPanel Business Edition (PPBE) <https://www.cisa.gov/news-events/ics-advisories/icsa-26-344-02>
  - 2026-12-10 Mindray TE5, TE7, TE7 Max Ultrasound Machines <https://www.cisa.gov/news-events/ics-medical-advisories/icsma-26-344-01>
  - 2026-12-10 Critical Vulnerability Impacting ASP.NET and .NET Framework Requires Immediate Patching <https://www.cisa.gov/news-events/alerts/2026/12/10/critical-vulnerability-impacting-aspnet-and-net-framework-requires-immediate-patching>
notes …02 it carries the 2026-11-30 agentic-framework alert and the KEV-addition alerts, so no separate alerts feed is needed. The direct read works again, and the probe swept it as quiet in the 13:25Z fire.

## cisa-kev — CISA Known Exploited Vulnerabilities Catalog [essential/active, essential, lookback 26 h, api, rel A]
url https://www.cisa.gov/known-exploited-vulnerabilities-catalog
notes ….08.18 and the four 2026-08-18 additions; the feed path works when every cisa.gov HTML path 403s. | 2026-09-30 (v4.18): KEV stays on `cisa-kev`, which reads in-container with no reader. CLAUDE.md now allows WebFetch on cisa.gov pages that have no structured recipe (news, alerts, directives), so the older 'Do NOT call WebFetch on cisa.gov' line applies to the KEV feed only. (2026-09-30T0634Z-audit)

## enisa-euvd — ENISA EU Vulnerability Database (EUVD) [essential/active, essential, lookback 26 h, api, rel A]
url https://euvd.enisa.europa.eu/ · recipe `enisa-euvd window --hours 48`
notes …ads the window itself with `fetch_source.py enisa-euvd window --hours <window>` (the search API paged, every record at 9.0+ published in the window plus the exploited listing's updates, compact rows) and closes slice.S1.md with it, CVEs already in cves_seen folded. The `recent` listings return eight rows each and are a spot check only. Drill a row through the vendor advisory its record references.

## ncsc-ch-security-hub — NCSC Switzerland — Cyber Security Hub (CSH) / GovCERT.ch [essential/active, essential, lookback 26 h, api, rel A]
url https://security-hub.ncsc.admin.ch/#/dashboard · recipe `ncsc-csh recent 1 --json`, probed as `ncsc-csh recent 60 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 10 unseen in-window item(s)
  - 2026-12-10 [Advisory] Citrix NetScaler: Multiple Critical RCE and Auth Flaws <https://security-hub.ncsc.admin.ch/#/posts/13354>
  - 2026-12-10 [Advisory] Microsoft IIS: New Access Bypass Leading to RCE, Actively Exploited (CVE-2026-105519) <https://security-hub.ncsc.admin.ch/#/posts/13353>
  - 2026-12-10 [Advisory] Ivanti: Critical RCE and Authentication Bypass Vulnerabilities <https://security-hub.ncsc.admin.ch/#/posts/13350>
  - 2026-12-10 [Advisory] Microsoft Windows HTTP.sys: Memory Disclosure Leading to RCE (CVE-2026-145705) <https://security-hub.ncsc.admin.ch/#/posts/13349> [covered? CVE-2026-145705 → 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net]
  - 2026-12-10 [Advisory] F5 BIG-IP APM: Exploited Unauthenticated RCE via VDI Profile (CVE-2026-145717) <https://security-hub.ncsc.admin.ch/#/posts/13348> [covered? CVE-2026-145717 → 2026-12-10/cve-2026-145717-f5-big-ip-apm-unauthenticated-code-execution]
  - 2026-12-10 [Advisory] Apache Airflow FAB Provider: Admin API Token Authentication Bypass (CVE-2026-120352) <https://security-hub.ncsc.admin.ch/#/posts/13346>
  - 2026-12-10 [Advisory] Fortinet FortiWeb: Unauthenticated Admin Authentication Bypass (CVE-2026-142383) <https://security-hub.ncsc.admin.ch/#/posts/13337>
  - 2026-12-10 [Advisory] PaperCut NG/MF: Multiple Critical Flaws <https://security-hub.ncsc.admin.ch/#/posts/13336>
  - 2026-12-10 [Advisory] Fortinet: Authentication Bypass leading to Code Execution (CVE-2026-147577) <https://security-hub.ncsc.admin.ch/#/posts/13335> [covered? CVE-2026-147577 → 2026-12-10/cve-2026-147577-fortinet-fortimanager-and-fortianalyzer]
  - 2026-12-10 [Advisory] Cisco Secure Email Gateway: Root Remote Code Execution (CVE-2026-131530) <https://security-hub.ncsc.admin.ch/#/posts/13334> [covered? CVE-2026-131530 → 2026-12-10/cve-2026-131530-cisco-secure-email-gateway-unauthenticated]
notes …nd `--feed` the dashboard listing in feed shape, which the planner probes (a revised post counts from its revision). Cited posts are living pages: the revision watch reads each through its API record.

## ncsc-uk — NCSC UK [essential/active, essential, lookback 26 h, bridge, rel A]
url https://www.ncsc.gov.uk/section/keep-up-to-date/reports-advisories · feed https://www.ncsc.gov.uk/api/1/services/v1/all-rss-feed.xml
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-09

## watchtowr — watchTowr Labs [essential/active, essential, lookback 26 h, rss, rel B]
url https://labs.watchtowr.com/ · feed https://labs.watchtowr.com/rss/
probe: quiet, 0 unseen in-window item(s) — newest item 2026-11-05
notes …hTowr now publishes vulnerability FAQs under https://watchtowr.com/intelligence/ (the PHP2Shell FAQ is there and `extract` reads it); the labs RSS feed does not carry them, so the feed under-collects.

## fortinet-psirt — Fortinet FortiGuard PSIRT advisories [essential/active, essential, lookback 26 h, rss, rel A]
url https://www.fortiguard.com/psirt · feed https://filestore.fortinet.com/fortiguard/rss/ir.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-10 Out-of-bound write <https://fortiguard.fortinet.com/psirt/FG-IR-26-281>
notes …l run: the PSIRT RSS `https://filestore.fortinet.com/fortiguard/rss/ir.xml` reads (S1; newest FG-IR-26-188, 2026-11-02) while the HTML listing is stale and omits FG-IR-26-186 to -188; prefer the feed.

## msrc-update-guide — Microsoft Security Response Center, Security Update Guide [essential/active, essential, lookback 26 h, api, rel A]
url https://msrc.microsoft.com/update-guide · recipe `msrc recent 10`, probed as `msrc recent 60 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 25 unseen in-window item(s), 1 already cited, 2 triaged and dropped by an earlier fire (`--items msrc-update-guide` lists them)
  - 2026-12-10 CVE-2026-105519 Microsoft Internet Information Services Remote Code Execution Vulnerability [exploited, publicly disclosed] (CVSS 8.1) <https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-105519>
  - 2026-12-10 CVE-2026-139933 Microsoft Teams SDK Spoofing Vulnerability [pre-auth network] (CVSS 9.1) <https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-139933>
  - 2026-12-10 CVE-2026-118158 Microsoft Exchange Server Remote Code Execution Vulnerability [pre-auth network] (CVSS 9.8) (revised: Information published.) <https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-118158> [covered? microsoft exchange server → 2026-12-07/exchange-server-se-owa-cross-site-scripting-cve-2026-145693]
  - 2026-12-10 CVE-2026-132569 Microsoft Exchange Server Remote Code Execution Vulnerability [exploitation more likely] (CVSS 8.1) (revised: Information published.) <https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-132569> [covered? microsoft exchange server → 2026-12-07/exchange-server-se-owa-cross-site-scripting-cve-2026-145693]
  - 2026-12-10 CVE-2026-118207 Microsoft Exchange Server Remote Code Execution Vulnerability [exploitation more likely] (CVSS 8.8) (revised: Information published.) <https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-118207> [covered? microsoft exchange server → 2026-12-07/exchange-server-se-owa-cross-site-scripting-cve-2026-145693]
  - 2026-12-10 CVE-2026-145712 Windows Distributed File System (DFS) Elevation of Privilege Vulnerability (CVSS 7.8) <https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-145712>
  - 2026-12-10 CVE-2026-145711 Windows Admin Center Elevation of Privilege Vulnerability (CVSS 8.8) <https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-145711>
  - 2026-12-10 CVE-2026-145713 Microsoft AutoUpdate (MAU) Elevation of Privilege Vulnerability (CVSS 7.0) <https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-145713>
  - 2026-12-10 CVE-2026-139921 Microsoft Exchange Server Elevation of Privilege Vulnerability (CVSS 5.4) (revised: Information published.) <https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-139921> [covered? microsoft exchange server → 2026-12-07/exchange-server-se-owa-cross-site-scripting-cve-2026-145693]
  - 2026-12-10 CVE-2026-132571 Microsoft Exchange Server Information Disclosure Vulnerability (CVSS 5.9) (revised: Information published.) <https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-132571> [covered? microsoft exchange server → 2026-12-07/exchange-server-se-owa-cross-site-scripting-cve-2026-145693]
  - 2026-12-10 CVE-2026-139917 Microsoft Exchange Server Elevation of Privilege Vulnerability (CVSS 7.4) (revised: Information published.) <https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-139917> [covered? microsoft exchange server → 2026-12-07/exchange-server-se-owa-cross-site-scripting-cve-2026-145693]
  - 2026-12-10 CVE-2026-132572 Microsoft Exchange Server Remote Code Execution Vulnerability (CVSS 8.1) (revised: Information published.) <https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-132572> [covered? microsoft exchange server → 2026-12-07/exchange-server-se-owa-cross-site-scripting-cve-2026-145693]
  - … 13 more in the probe, ranked below these: `python3 tools/fetch_source.py --run <run-id> msrc triage 2026-Dec` prints the release's every row at the bar in one call (never `--items` for a release day)
notes … every row of its seven-day window and ranks those rows first, so the twelve the slice shows on a Patch Tuesday (about 1,100 rows) lead with the zero-day. Never `msrc cvrf` for a triage (about 40 MB).

## paloalto-psirt — Palo Alto Networks Security Advisories [essential/active, essential, lookback 26 h, rss, rel A]
url https://security.paloaltonetworks.com/ · feed https://security.paloaltonetworks.com/rss.xml
probe: quiet, 0 unseen in-window item(s), 1 already cited, 1 triaged and dropped by an earlier fire (`--items paloalto-psirt` lists them) — 2 in-window item(s), all already cited or triaged by an earlier fire

## 0patch-blog — ACROS Security / 0patch [standard/active, new, lookback 26 h, rss, rel B]
url https://blog.0patch.com/ · feed https://blog.0patch.com/feeds/posts/default
probe: new, 1 unseen in-window item(s)
  - 2026-12-10 Micropatches released for "NemesIIS" .NET Framework Remote Code Execution Vulnerability (CVE-2026-142748) <https://0patch.com/blog/micropatches-released-for-nemesiis-net-framework-remote-code-execution-vulnerabil> [covered? CVE-2026-142748 → 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net]
notes …e Blogger feed ends 2026-10-21 and blog.0patch.com now serves a JS app at 0patch.com/blog whose post list is not server-rendered; November micropatch posts cannot be listed without a hydrating reader.

## aikido-security — Aikido Security (aikido.dev) [standard/active, new, lookback 26 h, rss, rel B]
url https://www.aikido.dev/blog · feed https://www.aikido.dev/blog/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-10 Top Intruder alternatives for continuous vulnerability monitoring <https://www.aikido.dev/blog/intruder-alternatives>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## censys-blog — Censys Research [standard/active, new, lookback 26 h, rss, rel B]
url https://censys.com/resources/blog/ · feed https://censys.com/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-10 NemesIIS (CVE-2026-142748): Technical Analysis <https://censys.com/blog/nemesiis-cve-2026-142748-technical-analysis/> [covered? CVE-2026-142748 → 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net]
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## cisa-directives — CISA Directives [standard/active, new, lookback 26 h, webfetch, rel A]
url https://www.cisa.gov/news-events/directives · recipe `sitemap https://www.cisa.gov/default/sitemap.xml --prefix https://www.cisa.gov/news-events/directives/`
probe: new, 1 unseen in-window item(s) — an earlier fire's probe listed every unseen page: each lastmod moved on an old page, a revision or a re-save, so open one only where a revision would matter (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-10 bod 26 04 implementation guidance prioritizing security updates based risk <https://www.cisa.gov/news-events/directives/bod-26-04-implementation-guidance-prioritizing-security-updates-based-risk> [listed before: its lastmod moved, not a new post]
notes … drilled for its date. | 2026-12-02 (platform review, v4.40): health_cmd is a sitemap scoped to the publication path, so plan_sweep probes this feedless source and source_health reads the same listing

## cisco-psirt — Cisco PSIRT [standard/active, new, lookback 26 h, rss, rel A]
url https://sec.cloudapps.cisco.com/security/center/psirtrss20/CiscoSecurityAdvisory.xml
probe: new, 2 unseen in-window item(s)
  - 2026-12-10 Cisco IOS and IOS XE Software SNMPv3 Configuration Restriction Vulnerability <https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-snmpv3-qKEYvzsy?vs_f=Cisco%20Security%20Advisory%26vs_cat=Security%20Intelligence%26vs_type=RSS%26vs_p=Cisco%20IOS%20and%20IOS%20XE%20Software%20SNMPv3%20Configuration%20Restriction%20Vulnerability%26vs_k=1>
  - 2026-12-10 Cisco Advance Notification for Publication of December 16, 2026, Security Advisories <https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-notice-j8koP0jH?vs_f=Cisco%20Security%20Advisory%26vs_cat=Security%20Intelligence%26vs_type=RSS%26vs_p=Cisco%20Advance%20Notification%20for%20Publication%20of%20December%2016,%202026,%20Security%20Advisories%26vs_k=1>
notes …psirtrss20/CiscoSecurityAdvisory.xml 25` returns dated items including Interim revisions; the advisory page reads with extract (prose) and `url --direct` (vulnerable-products table, revision history).

## github-advisory — GitHub Advisory Database [standard/active, new, lookback 26 h, bridge, rel B]
url https://github.com/advisories · recipe `ghsa 100 --feed`, probed as `ghsa 100 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 3 unseen in-window item(s)
  - 2026-12-11 Kubeflow Model Registry allows cross-tenant access through an overly broad Istio authorization policy (Go:github.com/kubeflow/hub) <https://github.com/advisories/GHSA-r7g8-78wq-m666>
  - 2026-12-11 Spiral Framework: Session id path traversal in spiral/session leading to arbitrary file write (Composer:spiral/framework) <https://github.com/advisories/GHSA-c84m-p8px-4wpx>
  - 2026-12-11 Kargo: Privilege escalation via Generic Resource Creation API Endpoints (Go:github.com/akuity/kargo) <https://github.com/advisories/GHSA-xx8h-gw9m-m95p>
notes …ge, summary). S1 read this record by hand in every fire of 2026-12-04 to 12-07, up to 100 records with their full descriptions. `ghsa 100 --days N` prints the lines, `--severity high` widens the read.

## hadrian-labs — Hadrian [standard/active, new, lookback 26 h, bridge, rel B]
url https://hadrian.io/blog · recipe `sitemap https://hadrian.io/sitemap.xml --prefix https://hadrian.io/blog/`
probe: new, 1 unseen in-window item(s) — 11 pages carry the lastmod 2026-12-10, a site-wide re-save rather than 11 new posts (10 listed by an earlier fire's probe and left out): take each post's date from the listing page before triaging (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-10 ai built apps attack surface 2027 <https://hadrian.io/blog/ai-built-apps-attack-surface-2027>
notes …nt. | 2026-12-03 (platform review): the probe reads the site's sitemap under the blog path, slug titles and lastmod dates, so a re-saved old post can show as new (take each post's date from its page).

## mysites-guru — mySites.guru (Joomla/WordPress fleet security) [standard/active, new, lookback 26 h, rss, rel B]
url https://mysites.guru/blog/ · feed https://mysites.guru/rss.xml
probe: new, 6 unseen in-window item(s)
  - 2026-12-10 Fabrik 4.7.10 and 5.6 for Joomla Fix 15 Security Flaws <https://mysites.guru/blog/fabrik-4-7-10-5-6-security-release/>
  - 2026-12-10 Smart Slider 3.5.1.43 fixes the SQL injection we reported, and far more it never listed <https://mysites.guru/blog/smart-slider-3-5-1-43-security-fixes/>
  - 2026-12-10 Easy Calendar 6.7.0: Any Visitor Could Edit a Joomla Calendar's Prices <https://mysites.guru/blog/easy-calendar-6-7-0-security-release/>
  - 2026-12-10 SEBLOD 6.1.0 Closes a CSRF Hole in saveFieldAjax (CVE-2026-145522) <https://mysites.guru/blog/seblod-6-1-0-security-release/>
  - 2026-12-10 Droptables 4.3.9 Fixes an SQL Injection in Joomla Table Editing <https://mysites.guru/blog/droptables-4-3-9-security-release/>
  - 2026-12-10 Aimy Extensions Move Their Joomla Update Feeds to HTTPS (CVE-2026-141202) <https://mysites.guru/blog/aimy-extensions-update-feed-https-cve-2026-141202/>
notes …udits (2026-07-26, 08-02, 08-24) recovered a miss from this stream. `https://mysites.guru/rss.xml` returns HTTP 200 with dated items over direct transport (verified 2026-08-24). Do NOT re-pin to jina.

## projectzero — Google Project Zero [standard/active, new, lookback 26 h, rss, rel B]
url https://projectzero.google/ · feed https://projectzero.google/feed.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-10 Testing ubiquitous binary formats, Part 1: zlib(s) <https://projectzero.google/2026/12/ubiquitous-binary-zlib.html>
notes …ectzero.google/YYYY/MM/<slug>.html` for the body. Cadence is bursty (2026: Jan 14 x2, Jan 26, Jan 30, Feb 12, Feb 26, Mar 5, May 13, Sep 8, Sep 21), so max_staleness_days 125. (2026-09-29T2134Z-audit)

## rapid7-research — Rapid7 Research [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.rapid7.com/blog/ · feed https://www.rapid7.com/rss.xml · recipe `url --direct https://www.rapid7.com/blog/rss/`
probe: new, 3 unseen in-window item(s)
  - 2026-12-10 SantAI Fraud: How Stolen Data and AI Make Christmas Scams Harder to Spot <https://www.rapid7.com/blog/post/ai-fraud-stolen-data-strengthening-christmas-scams>
  - 2026-12-10 Put Your Security Data to Work in the AI Tools You Choose <https://www.rapid7.com/blog/post/ai-make-your-security-data-work-for-ai-tools>
  - 2026-12-10 Breaking the Document-Service Boundary: SSRF and Remote Code Execution in Zimbra (Part 3) <https://www.rapid7.com/blog/post/ve-zimbra-document-service-ssrf-and-rce-part-3>
notes … through it. | 2026-12-01: the CVE-2026-125958 disclosure (2026-11-30) reads with `extract` and is the source of an update record on 2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline.

## snyk-research — Snyk Security Research [standard/active, new, lookback 26 h, rss, rel B]
url https://snyk.io/blog/ · feed https://snyk.io/blog/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-10 Contained, and Visible: Bringing Agentic Development Security and Dependency Firewall Into Docker <https://snyk.io/blog/contained-and-visible-bringing-agentic-development-security-and-dependency-firewall-into-docker/>
notes …2026-09-29: rss_url pinned to https://snyk.io/blog/feed/ (fetch_method is rss but the feed lived only in the notes, so it never reached the research slice). (2026-09-29 operator-directed setup review)

## socket-dev-blog — Socket Security (socket.dev blog) [standard/active, new, lookback 26 h, rss, rel B]
url https://socket.dev/blog · feed https://socket.dev/api/blog/feed.atom
probe: new, 2 unseen in-window item(s)
  - 2026-12-10 Changelog Podcast: Ahmad Nassri on Securing Software in the Age of AI Agents <https://socket.dev/blog/changelog-ai-agents?utm_medium=feed>
  - 2026-12-10 Open Source Foundations Warn Against Sorona's Unauthorized Bug Bounty Programs <https://socket.dev/blog/sorona-bug-bounty?utm_medium=feed>
notes … (S4): `extract https://socket.dev/blog/litellm-attack-timeline` returns only the first paragraph (852 chars, article body is client-rendered); WebFetch read the full post. Recipe note for the record.

## sonatype — Sonatype (Software Supply Chain Research) [standard/active, new, lookback 26 h, rss, rel B]
url https://www.sonatype.com/blog · feed https://www.sonatype.com/blog/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-10 Two December Vulnerabilities Put IIS Inventory to the Test <https://www.sonatype.com/blog/two-december-vulnerabilities-put-iis-inventory-to-the-test>
notes … rss_url pinned to https://www.sonatype.com/blog/rss.xml (fetch_method is rss but the feed lived only in the notes, so it never reached the research slice). (2026-09-29 operator-directed setup review)

## tenable-research — Tenable Research [standard/active, new, lookback 26 h, rss, rel B]
url https://www.tenable.com/blog · feed https://feeds.feedburner.com/tenable/qaXL
probe: new, 2 unseen in-window item(s)
  - 2026-12-10 CVE-2026-105519: Frequently asked questions about Microsoft IIS zero-day vulnerability patched out of band <https://www.tenable.com/blog/cve-2026-105519-frequently-asked-questions-about-microsoft-iis-zero-day-vulnerability-patched>
  - 2026-12-10 Log4Shell 5 years later: What we learned, and what we’re still getting wrong <https://www.tenable.com/blog/log4shell-5-years-later-what-we-learned-and-what-were-still-getting-wrong>
notes …with zero static post links, but the shell itself advertises the real feed: rss_url set to https://feeds.feedburner.com/tenable/qaXL (verified: 10 full-body dated items). fetch_method switched to rss.

## trail-of-bits — Trail of Bits [standard/active, new, lookback 26 h, rss, rel B]
url https://blog.trailofbits.com/ · feed https://blog.trailofbits.com/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-10 Unpatched critical vulnerabilities in orjson <https://blog.trailofbits.com/2026/12/10/unpatched-critical-vulnerabilities-in-orjson/>
notes …he blog.trailofbits.com host. | 2026-10-17 (2026-10-17T0256Z-intel): S1: `feed https://blog.trailofbits.com/feed/ 10` reads direct with dates; rss_url pinned and fetch_method switched webfetch -> rss.

## truesec — Truesec [standard/active, new, lookback 26 h, rss, rel B]
url https://www.truesec.com/hub/blog · feed https://www.truesec.com/hub/blog/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-10 NemesIIS – Attackers Have Moved from Testing to Attack Tools <https://www.truesec.com/hub/blog/nemesiis-attackers-have-moved-from-testing-to-attack-tools>
notes …ebfetch -> rss with that rss_url; drill into /hub/blog/{slug} per post for full bodies as before. The direct bridge also reaches the HTML listing with HTTP 200, so the 502 was transient at the origin.

## vulncheck — VulnCheck [standard/active, new, lookback 26 h, rss, rel B]
url https://www.vulncheck.com/blog · feed https://www.vulncheck.com/feed/blog/atom.xml
probe: new, 2 unseen in-window item(s)
  - 2026-12-10 The 2026 Rise in Known Exploited Vulnerabilities <https://www.vulncheck.com/blog/exploitation-on-the-rise>
  - 2026-12-10 Pass the Hash: Unauthenticated Root on the Xiaomi Mi Router 3 Family <https://www.vulncheck.com/blog/xiaomi-mi-router-3-pass-the-hash-unauth-root>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## yeswehack — YesWeHack — Vulnerability Intelligence [standard/candidate, new, lookback 26 h, rss, rel B]
url https://www.yeswehack.com/blog · feed https://www.yeswehack.com/feed
probe: new, 1 unseen in-window item(s)
  - 2026-12-10 Agentic Pentest White Paper: Agents that think like adversaries <https://www.yeswehack.com/en/blog/agentic-pentest-white-paper-offsec-expertise-on-demand>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## wordfence — Wordfence Threat Intelligence [standard/active, new, lookback 26 h, rss, rel B]
url https://www.wordfence.com/blog/ · feed https://www.wordfence.com/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-10 Wordfence Intelligence Weekly WordPress Vulnerability Report (November 30, 2026 to December 6, 2026) <https://www.wordfence.com/blog/2026/12/wordfence-intelligence-weekly-wordpress-vulnerability-report-november-30-2026-to-december-6-2026/>
notes …article-body recipe. | 2026-10-18 (S3): the feed https://www.wordfence.com/feed/ works directly and surfaced the Rank Math PSA within hours; `extract` of the blog is served through the metered reader.

## siemens-productcert — Siemens ProductCERT security advisories [standard/active, new, lookback 26 h, rss, rel A]
url https://cert-portal.siemens.com/productcert/ · feed https://cert-portal.siemens.com/productcert/rss/advisories.atom
probe: new, 4 unseen in-window item(s)
  - 2026-12-10 SSA-774070 V1.1 (Last Update: 2026-12-10): NemesIIS and iis2bleed Vulnerabilities in Siemens Products <https://cert-portal.siemens.com/productcert/html/ssa-774070.html>
  - 2026-12-10 SSA-339744 V1.1 (Last Update: 2026-12-10): Two Vulnerabilities in SIMATIC S7 PLC Web Server <https://cert-portal.siemens.com/productcert/html/ssa-339744.html>
  - 2026-12-10 SSA-100665 V1.1 (Last Update: 2026-12-10): Two Vulnerabilities in SIMATIC S7-1500 <https://cert-portal.siemens.com/productcert/html/ssa-100665.html>
  - 2026-12-10 SSA-774070 V1.0: NemesIIS and iis2bleed Vulnerabilities in Siemens Products <https://cert-portal.siemens.com/productcert/html/ssa-774070.html>
notes …26-11-29 intel run (S1): `extract` drops the first (product) column of the affected-products table; read the raw HTML with `url --direct` to get product names, the revision history survives `extract`.

## citrix-netscaler-security-bulletins — Citrix / Cloud Software Group, NetScaler security bulletins and Security Updates blog [standard/active, new, lookback 97 h, rss, rel A]
url https://community.citrix.com/techzone-blogs/110_security-updates/ · feed https://community.citrix.com/rss/3-citrix-tech-zone-blogs.xml/
probe: new, 2 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items citrix-netscaler-security-bulletins` lists them)
  - 2026-12-10 NetScaler WAF Signatures Update v190 <https://community.citrix.com/techzone-blogs/110_security-updates/netscaler-waf-signatures-update-v190-r1670/>
  - 2026-12-10 Security updates for NetScaler ADC, NetScaler Gateway, and NetScaler Console <https://community.citrix.com/techzone-blogs/110_security-updates/security-updates-for-netscaler-adc-netscaler-gateway-and-netscaler-console-r1669/>
notes …ll post text. | 2026-11-13 run: `url --direct https://support.citrix.com/external/article/CTX<id>` returns the server-rendered bulletin; the per-CVE table is only in the jina text of the kbsearch URL.

## cccs-alerts — Canadian Centre for Cyber Security, alerts and advisories feed [standard/active, new, lookback 26 h, rss, rel A]
url https://www.cyber.gc.ca/en/alerts-advisories · feed https://www.cyber.gc.ca/api/cccs/atom/v1/get?feed=alerts_advisories&lang=en
probe: new, 10 unseen in-window item(s)
  - 2026-12-11 AL26-031 - Vulnerability impacting Microsoft Internet Information Services (IIS) - CVE-2026-105519 <https://cyber.gc.ca/en/alerts-advisories/al26-031-vulnerability-impacting-microsoft-internet-information-services-iis-cve-2026-105519>
  - 2026-12-10 Microsoft security advisory (AV26-1260) <https://cyber.gc.ca/en/alerts-advisories/microsoft-security-advisory-av26-1260>
  - 2026-12-10 SolarWinds security advisory (AV26-1259) <https://cyber.gc.ca/en/alerts-advisories/solarwinds-security-advisory-av26-1259>
  - 2026-12-10 Fortinet security advisory (AV26-1256) – Update 1 <https://cyber.gc.ca/en/alerts-advisories/fortinet-security-advisory-av26-1256>
  - 2026-12-10 Palo Alto Networks security advisory (AV26-1253) – Update 1 <https://cyber.gc.ca/en/alerts-advisories/palo-alto-networks-security-advisory-av26-1253>
  - 2026-12-10 JetBrains security advisory (AV26-1224) – Update 2 <https://cyber.gc.ca/en/alerts-advisories/jetbrains-security-advisory-av26-1224> [covered? jetbrains → 2026-12-02/jetbrains-teamcity-on-premises-cve-2026-136858]
  - 2026-12-10 Atlassian security advisory (AV26-1258) <https://cyber.gc.ca/en/alerts-advisories/atlassian-security-advisory-av26-1258>
  - 2026-12-10 Citrix security advisory (AV26-1257) <https://cyber.gc.ca/en/alerts-advisories/citrix-security-advisory-av26-1257>
  - 2026-12-10 Apache security advisory (AV26-1255) <https://cyber.gc.ca/en/alerts-advisories/apache-security-advisory-av26-1255>
  - 2026-12-10 GitLab security advisory (AV26-1254) <https://cyber.gc.ca/en/alerts-advisories/gitlab-security-advisory-av26-1254>
notes …raw HTML with the text inside. | 2026-10-09 (2026-10-09T0255Z-intel): promoted candidate to active: cited by published entries from the promotion-due count in the state digest (sources.promotion_due).

## nextjs-blog — Next.js (Vercel) blog and security updates [standard/candidate, new, lookback 26 h, rss, rel A]
url https://nextjs.org/blog · feed https://nextjs.org/feed.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-10 How Next.js makes your apps safer, faster, and better with every release <https://nextjs.org/blog/how-nextjs-makes-your-apps-safer-faster-and-better-with-every-release>
notes …-10-19 intel run (main): product blog whose feed is legitimately mostly non-security (the health check saw two security terms); only the security-update posts matter, so `content_scope: general-news`.

## veeam-kb-security — Veeam Knowledge Base (security bulletins) [standard/active, new, lookback 26 h, rss, rel A]
url https://www.veeam.com/knowledge-base.html?type=security · feed https://www.veeam.com/services/open/kb/rss-feed
probe: new, 1 unseen in-window item(s)
  - 2026-12-10 After Upgrading to Veeam Backup & Replication v13.2, Capacity Tier Offload Starts a Health Check <https://www.veeam.com/kb4987>
notes …f works (`feed https://www.veeam.com/services/open/kb/rss-feed 10` returns dated items) and carries the 'Vulnerabilities Resolved in ...' bulletins among them, so content_scope is set to general-news.

## safedep — SafeDep (open-source supply-chain research) [standard/active, new, lookback 26 h, rss, rel B]
url https://safedep.io/blog · feed https://safedep.io/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-10 zotero-mcp-server Compromised: Malicious 0.18.1 on PyPI and Docker Images <https://safedep.io/blog/zotero-mcp-server-pypi-compromise>
notes … `extract` reads each post. Candidate: promote to active after 3 contributing runs. | 2026-10-30 (2026-10-30T0255Z-intel): promoted to active, cited by published entries from at least 3 distinct runs.

## xerox-security-bulletins — Xerox Security Bulletins (Xerox Security Content) [standard/candidate, new, lookback 26 h, bridge, rel A]
url https://security.business.xerox.com/en-us/documents/bulletins/ · feed https://security.business.xerox.com/en-us/documents/bulletins/feed
probe: new, 2 unseen in-window item(s)
  - 2026-12-10 Xerox-Security-Bulletin-XRX26-023 for NemesIIS-CVE-2026-142748 <https://security.business.xerox.com/wp-content/uploads/2026/12/Xerox-Security-Bulletin-XRX26-023-for-NemesIIS-CVE-2026-142748.pdf> [covered? CVE-2026-142748 → 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net]
  - 2026-12-10 Xerox Security Bulletin XRX26-022 SPAR Release 122.xxx.056.31800 – R26-08 Fixes PHP2Shell <https://security.business.xerox.com/wp-content/uploads/2026/12/Xerox-Security-Bulletin-XRX26-022-SPAR-Release-122.xxx_.056.31800-R26-08-Fixes-PHP2Shell-.pdf> [covered? php2shell → 2026-05-15/cve-2026-46300-linux-kernel-local-privilege-escalation-via-x; php2shell → 2026-10-22/pan-os-panorama-php2shell-mgmt-interface-no-fixed-release]
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-12-01). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## oss-security — oss-security mailing list (openwall.com) [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.openwall.com/lists/oss-security/ · feed https://seclists.org/rss/oss-sec.rss
probe: new, 13 unseen in-window item(s)
  - 2026-12-11 Re: Unpatched vulnerabilities in orjson <https://seclists.org/oss-sec/2026/q4/1090>
  - 2026-12-11 CVE-2026-28920 found in apple-zlib with LLM-assisted fuzzing <https://seclists.org/oss-sec/2026/q4/1089>
  - 2026-12-11 Unpatched vulnerabilities in orjson <https://seclists.org/oss-sec/2026/q4/1088>
  - 2026-12-10 Xen Security Advisory 547 v2 (CVE-2026-145926) - Linux: guest can trigger DoS via xen-netback <https://seclists.org/oss-sec/2026/q4/1087>
  - 2026-12-10 Xen Security Advisory 546 v2 (CVE-2026-145925) - Linux: possible memory corruption via multicast filter addresses <https://seclists.org/oss-sec/2026/q4/1086>
  - 2026-12-10 Xen Security Advisory 545 v2 (CVE-2026-145924) - Linux: pciback allows reads of unassigned PCI config space <https://seclists.org/oss-sec/2026/q4/1085>
  - 2026-12-10 Xen Security Advisory 544 v2 (CVE-2026-145923,CVE-2026-145927) - Linux: frontends and backends can trigger UAF in each other <https://seclists.org/oss-sec/2026/q4/1084>
  - 2026-12-10 [OSSA-2026-058] OpenStack Mistral: Mistral X-Target headers allow cross-tenant resource access (CVE-2026-144709) <https://seclists.org/oss-sec/2026/q4/1083>
  - 2026-12-10 [OSSA-2026-057] OpenStack Skyline: Skyline Prometheus query API leaks metrics across projects (CVE-2026-131921) <https://seclists.org/oss-sec/2026/q4/1082>
  - 2026-12-10 rsyslog: imfile: local users can crash rsyslogd through followed symlinks in watched directories (GHSA-cc95-63cx-9c9v) <https://seclists.org/oss-sec/2026/q4/1081>
  - 2026-12-10 CVE-2026-132172: Apache Camel Kamelets: spring-rabbitmq-source and spring-rabbitmq-sink disable TLS certificate and host name verification for amqps <https://seclists.org/oss-sec/2026/q4/1080>
  - 2026-12-10 Samba 4.25.3, 4.24.10 and 4.23.14 Security Releases are available for Download <https://seclists.org/oss-sec/2026/q4/1079>
  - … 1 more: `python3 tools/plan_sweep.py <run-id> --items oss-security`
notes … index https://www.openwall.com/lists/oss-security/<YYYY>/<MM>/ reads cleanly with extract and lists every post of the month (from the demoted duplicate openwall-oss-security, 2026-12-02T2049Z-intel).

## picus-security-blog — Picus Security Blog [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.picussecurity.com/resource/blog · recipe `sitemap https://www.picussecurity.com/sitemap.xml --prefix https://www.picussecurity.com/resource/blog/`
probe: new, 1 unseen in-window item(s), 2 triaged and dropped by an earlier fire (`--items picus-security-blog` lists them) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-10 what australias breaches say about your environment <https://www.picussecurity.com/resource/blog/what-australias-breaches-say-about-your-environment>
notes …urce` lists the posts. | 2026-12-02 (platform review, v4.40): health_cmd is a sitemap scoped to the publication path, so plan_sweep probes this feedless source and source_health reads the same listing

## censys-advisories — Censys (rapid-response advisories) [standard/active, new, lookback 26 h, bridge, rel B]
url https://censys.com/advisory/n-able-n-central/ · recipe `sitemap https://censys.com/advisory-sitemap.xml --prefix https://censys.com/advisory/`
probe: new, 2 unseen in-window item(s) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-10 cve 2026 145717 <https://censys.com/advisory/cve-2026-145717/> [covered? CVE-2026-145717 → 2026-12-10/cve-2026-145717-f5-big-ip-apm-unauthenticated-code-execution]
  - 2026-12-10 cve 2026 105519 <https://censys.com/advisory/cve-2026-105519/>
notes …itemap. | 2026-12-06 health_cmd: the advisory sitemap (184 pages, dated by lastmod) makes the record probeable; the record URL stays one advisory page. Prompted by the 2026-12-06T0355Z-intel retro R5.

## github-blog-git — GitHub Blog (Git security announcements) [standard/active, new, lookback 26 h, bridge, rel A]
url https://github.blog/open-source/git/ · recipe `feed https://github.blog/open-source/git/feed/`
probe: new, 1 unseen in-window item(s)
  - 2026-12-10 Update on the May 2026 GitHub security incident <https://blog.github.com/security/update-on-the-may-2026-github-security-incident/>
notes … distinct runs (state digest promotion_due). | 2026-12-06 health_cmd: the category's WordPress feed reads cleanly and is dated. Prompted by the platform review of 2026-12-06 (unprobed active records).

## cis-msisac-advisories — Center for Internet Security (MS-ISAC) Cybersecurity Advisories [standard/candidate, new, lookback 26 h, rss, rel B]
url https://www.cisecurity.org/advisory · feed https://www.cisecurity.org/feed/advisories
probe: new, 4 unseen in-window item(s)
  - 2026-12-10 A Vulnerability in Microsoft Internet Information Services (IIS) Could Allow for Remote Code Execution <https://www.cisecurity.org/advisory/a-vulnerability-in-microsoft-internet-information-services-iis-could-allow-for-remote-code-execution_2026-155>
  - 2026-12-10 Multiple Vulnerabilities in Citrix NetScaler ADC, Gateway, and SVM Could Allow for Remote Code Execution <https://www.cisecurity.org/advisory/multiple-vulnerabilities-in-citrix-netscaler-adc-gateway-and-svm-could-allow-for-remote-code-execution_2026-154>
  - 2026-12-10 Multiple Vulnerabilities in Google Chrome Could Allow for Arbitrary Code Execution <https://www.cisecurity.org/advisory/multiple-vulnerabilities-in-google-chrome-could-allow-for-arbitrary-code-execution_2026-153>
  - 2026-12-10 Multiple Vulnerabilities in Fortinet Products Could Allow for Arbitrary Code Execution <https://www.cisecurity.org/advisory/multiple-vulnerabilities-in-fortinet-products-could-allow-for-arbitrary-code-execution_2026-152>
notes …l) and gives a dated cross-vendor release calendar that doubles as a scheduled-release check for S1. An aggregator of vendor advisories, so reliability B and each item traces to the vendor's own page.

## nginx-security-advisories — nginx.org security advisories (F5 / nginx project) [standard/active, new, lookback 26 h, bridge, rel A]
url https://nginx.org/en/security_advisories.html · feed https://nginx.org/index.rss
probe: new, 1 unseen in-window item(s)
  - 2026-12-10 njs-1.0.3 version has been released, featuring the js_fetch_conf_command directive, updated js_fetch_protocols defaults, and extensive hardening across the engines and nginx modules. <https://nginx.org/#2026-12-10>
notes …t least 3 distinct runs). | 2026-12-03 (platform review): nginx.org/index.rss announces each release, and security releases name their CVEs. The probe reads it, the advisories page stays the citation.

## broadcom-vmware-security-advisories — Broadcom security advisories (VMware VMSA, Tanzu, Symantec, CA enterprise software) [standard/active, new, lookback 26 h, api, rel A]
url https://support.broadcom.com/web/ecx/security-advisory?segment=VC · recipe `broadcom 20 --feed`, probed as `broadcom 20 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 1 unseen in-window item(s), 1 already cited, 1 whose every CVE an entry covers, 1 triaged and dropped by an earlier fire (`--items broadcom-vmware-security-advisories` lists them)
  - 2026-12-11 Data Center Security Manager Security Update for Java4Shell (Critical, 0 CVEs) <https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39958>
notes … `extract`. Symantec's and some IMS ones redirect to a Broadcom sign-in (2026-12-03: 39897, 39845, 39632): the listing line is the lead, the CVE's EUVD record or the product's KB article the citation.

## ubuntu-usn — Ubuntu Security Notices (Canonical) [standard/active, new, lookback 26 h, rss, rel A]
url https://ubuntu.com/security/notices · feed https://ubuntu.com/security/notices/rss.xml
probe: new, 10 unseen in-window item(s) · the feed reaches back only to 2026-12-10T14:43Z: read the listing for what the source published between the lookback start and then
  - 2026-12-11 USN-9783-1: GNU patch vulnerabilities <https://ubuntu.com/security/notices/USN-9783-1>
  - 2026-12-10 USN-9753-2: CUPS regression <https://ubuntu.com/security/notices/USN-9753-2>
  - 2026-12-10 USN-9785-1: Mbed TLS vulnerabilities <https://ubuntu.com/security/notices/USN-9785-1>
  - 2026-12-10 USN-9784-1: Apache HTTP Server vulnerabilities <https://ubuntu.com/security/notices/USN-9784-1>
  - 2026-12-10 USN-9756-2: libXi vulnerabilities <https://ubuntu.com/security/notices/USN-9756-2>
  - 2026-12-10 USN-9763-1: DjVuLibre vulnerabilities <https://ubuntu.com/security/notices/USN-9763-1>
  - 2026-12-10 USN-9762-1: ImageMagick vulnerabilities <https://ubuntu.com/security/notices/USN-9762-1>
  - 2026-12-10 USN-9782-1: jq vulnerabilities <https://ubuntu.com/security/notices/USN-9782-1>
  - 2026-12-10 USN-9781-1: Linux kernel vulnerability <https://ubuntu.com/security/notices/USN-9781-1>
  - 2026-12-10 USN-9780-1: Linux kernel vulnerabilities <https://ubuntu.com/security/notices/USN-9780-1>
notes … kernel rows the store covers (Java4Shell USNs of 2026-11-18, nginx USN-9159-1 of 2026-11-19). The RSS feed parses with dated items on the direct transport; the per-CVE page https://ubuntu.com/security/CVE-<id> lists fixed builds per release and reads with `extract`. | 2026-11-24 intel fire (v4.25): promoted candidate to active: cited by 3 or more distinct runs (state digest sources.promotion_due)

## watchtowr-intelligence — watchTowr Intel (Rapid Reaction bulletins and Vulnerability FAQ pages) [standard/active, new, lookback 26 h, bridge, rel B]
url https://watchtowr.com/intelligence/ · feed https://watchtowr.com/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-10 Frequently Asked Questions About the Microsoft IIS Remote Code Execution (CVE-2026-105519) <https://watchtowr.com/intelligence/microsoft-iis-cve-2026-105519-faq/>
notes … record every fire instead of waiting for rotation (9 dated items, newest 2026-11-26). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## eye-research — Eye Security Research (blog) [standard/candidate, new, lookback 26 h, rss, rel B]
url https://labs.eye.security/ · feed https://labs.eye.security/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-10 The Certificate that Brought its own Trust to AD FS <https://labs.eye.security/the-certificate-that-brought-its-own-trust-to-ad-fs/>
notes …rity Research published the 2026-11-24 GeoServer unauthenticated code-execution disclosure that the store cites; the feed is reachable and reads cleanly with `feed https://labs.eye.security/feed/ 10`.

## debian-security-tracker — Debian Security Tracker [standard/active, new, lookback 26 h, bridge, rel A]
url https://security-tracker.debian.org/tracker/ · feed https://www.debian.org/security/dsa · recipe `extract https://security-tracker.debian.org/tracker/CVE-2026-99362`
probe: new, 6 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items debian-security-tracker` lists them)
  - 2026-12-10 DSA-6704-1 nsd - security update <https://lists.debian.org/debian-security-announce/2026/msg00627.html>
  - 2026-12-10 DSA-6703-1 emacs - security update <https://lists.debian.org/debian-security-announce/2026/msg00626.html>
  - 2026-12-10 DSA-6702-1 tryton-server - security update <https://lists.debian.org/debian-security-announce/2026/msg00625.html>
  - 2026-12-10 DSA-6701-1 samba - security update <https://lists.debian.org/debian-security-announce/2026/msg00624.html>
  - 2026-12-10 DSA-6700-1 containerd - security update <https://lists.debian.org/debian-security-announce/2026/msg00623.html>
  - 2026-12-10 DSA-6699-1 apache2 - security update <https://lists.debian.org/debian-security-announce/2026/msg00622.html>
notes … per-CVE pages before the record existed. | 2026-12-03 (platform review): the DSA RDF feed lists every Debian security advisory dated, linking the debian-security-announce message. The probe reads it.

## anthropic-research — Anthropic (anthropic.com/research), security research and disclosure writeups [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.anthropic.com/research · recipe `sitemap https://www.anthropic.com/sitemap.xml --prefix https://www.anthropic.com/research/`
probe: new, 2 unseen in-window item(s), 2 triaged and dropped by an earlier fire (`--items anthropic-research` lists them) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-10 acceleration in ai capabilities <https://www.anthropic.com/research/acceleration-in-ai-capabilities>
  - 2026-12-10 2026 04 <https://www.anthropic.com/research/working-papers/2026-04>
notes …ns) | 2026-12-03 (platform review): the probe reads the site's sitemap under the blog path, slug titles and lastmod dates, so a re-saved old post can show as new (take each post's date from its page).

## euvd-exploited-vendor-watch — ENISA EUVD vendor watch (exploited edge, file-transfer, remote-access, webmail, print, identity, collaboration and AI-serving products without a feed) [standard/active, new, lookback 26 h, api, rel A]
url https://euvd.enisa.europa.eu/search · recipe `enisa-euvd vendor Progress Software SolarWinds Roundcube Fortra Juniper Networks Barracuda Networks BeyondTrust Commvault Cleo CrushFTP Gladinet SimpleHelp RARLAB CyberArk Nextcloud Moodle Jenkins PaperCut Ubiquiti SmarterTools geoserver Ping Identity Omnissa ownCloud ONLYOFFICE TrueConf Sangoma FreePBX Hikvision Ahsay Kentico BerriAI langflow --days 7 --feed`, probed as `enisa-euvd vendor Progress Software SolarWinds Roundcube Fortra Juniper Networks Barracuda Networks BeyondTrust Commvault Cleo CrushFTP Gladinet SimpleHelp RARLAB CyberArk Nextcloud Moodle Jenkins PaperCut Ubiquiti SmarterTools geoserver Ping Identity Omnissa ownCloud ONLYOFFICE TrueConf Sangoma FreePBX Hikvision Ahsay Kentico BerriAI langflow --days 7 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 7 unseen in-window item(s)
  - 2026-12-11 Hikvision: Hikvision HikCentral Professional · 4 CVE(s) CVE-2026-57591, CVE-2026-57592, CVE-2026-57593, CVE-2026-57594 · max 9.1 <https://www.hikvision.com/en/support/cybersecurity/security-advisory/security-vulnerabilities-in-hikcentral-professional-20261209/>
  - 2026-12-11 Fortra: Fortra DCS for Windows · 1 CVE(s) CVE-2026-142529 · max 4.3 <https://fortra.com/security/advisories/product-security/fi-2026-039>
  - 2026-12-11 Fortra: Fortra DCS for Windows · 1 CVE(s) CVE-2026-123457 · max 8.8 <https://fortra.com/security/advisories/product-security/fi-2026-037>
  - 2026-12-11 Fortra: Fortra DCS for Windows · 1 CVE(s) CVE-2026-123459 · max 6.5 <https://fortra.com/security/advisories/product-security/fi-2026-038>
  - 2026-12-10 Progress Software: Progress Software Kendo UI for jQuery · 3 CVE(s) CVE-2026-127267, CVE-2026-127268, CVE-2026-127269 · max 7.1 <https://www.telerik.com/kendo-jquery-ui/documentation/knowledge-base/kb-security-kendo-editable-validation-message-xss-cve-2026-127267>
  - 2026-12-10 SolarWinds : SolarWinds Web Help Desk · 4 CVE(s) CVE-2026-127238, CVE-2026-28332, CVE-2026-28333, CVE-2026-28334 · max 9.9 <https://documentation.solarwinds.com/en/success_center/whd/content/release_notes/whd_2026-4_release_notes.htm>
  - 2026-12-10 PaperCut: PaperCut Print Deploy; PaperCut Print Deploy Client; PaperCut NG/MF · 8 CVE(s) CVE-2026-101119, CVE-2026-11953, CVE-2026-11955, CVE-2026-12368 and 4 more · max 9.3 <https://www.papercut.com/kb/Main/security-bulletin-dec-2026/>
notes …ne-security-advisories), so the earlier remark that Zoho is covered through manageengine-metal no longer holds. Thirty-three vendors read in 14 s and listed 15 advisories for the 7 days to 2026-12-07.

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
notes …nd held none of the five disclosures the listing dated 2026-12-03 and -04 (H3-2026-0093 4HTTP2SHELL, CVE-2026-125812, CVE-2026-21606, CVE-2026-123890, CVE-2026-76268), so it would read quiet while posts go unseen. The listing's own dates move on re-saves (ten posts read 2026-12-03 that Google dates from late October on), so a post's date comes from its page. WebFetch of the listing stays the read.

## msrc-blog — Microsoft Security Response Center (MSRC) [standard/active, rotation, lookback 26 h, bridge, rel A]
url https://www.microsoft.com/en-us/msrc/blog
notes …d 0 bytes in a probe when the jina key pool answered HTTP 402; retry after the pool is refilled or read posts with `extract`. | 2026-12-03 (platform review, v4.64): fetch_method webfetch -> bridge: the health check reads it inside the container (extract+direct), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## enisa-euvd window (read by the planner: do not fetch the listings again)
Triage these lines like probe items: drill a record only when its product and mechanics can clear PD-11(b) (exploited, or pre-auth RCE on an exposed edge class with a public PoC and verified scanning, or mechanics that force the timeline, on a product the constituency runs), through the vendor advisory its record references. A CVE already in cves_seen is covered ground: `coverage_lookup.py check` before treating it as new.
critical (9.0+) published 2026-12-10T00:55 to 2026-12-11T03:55 UTC: 76 record(s), 76 with no CVE in cves_seen, 2 of them already triaged by an earlier fire
  - Citrix: 6 records, max 9.4, Citrix NetScaler ADC; Citrix NetScaler SVM; Cloud Software Group NetScaler Gateway; NetSclaer NetScaler Console · CVE-2026-141110, CVE-2026-141111, CVE-2026-141112, CVE-2026-141113, CVE-2026-141122, CVE-2026-141123 · ref https://support.citrix.com/support-home/kbsearch/article?articleNumber=CTX697402 (a vendor batch: read the vendor's own bulletin, not each record)
  - EUVD-2026-153338 CVE-2026-133567 9.1 · cisagov Malcolm ≤26.10.0 · published 2026-12-10T16:44 · ref https://github.com/cisagov/Malcolm · Malcolm contains an authentication bypass vulnerability affecting multiple NGINX redirect locations. Authentication chec
  - EUVD-2026-153257 CVE-2026-133559 9.1 · cisagov Malcolm ≤26.10.0 · published 2026-12-10T16:42 · ref https://github.com/cisagov/Malcolm · When configured to use a remote NetBox instance, Malcolm fails to validate TLS certificates for certain NetBox API commu
  - EUVD-2026-153242 CVE-2026-129519 9.3 · cisagov Malcolm ≤26.10.0 · published 2026-12-10T16:29 · ref https://github.com/cisagov/Malcolm · An authenticated attacker with access to the /extracted-files endpoint and the required role can exploit an improper NGI
  - EUVD-2026-153236 CVE-2026-149309 10.0 · D-Link DIR-868L 2.03b01 · published 2026-12-10T16:00 · ref https://vuldb.com/vuln/455780 · A vulnerability was determined in D-Link DIR-868L 2.03b01. Impacted is the function SetMACFilters2 of the component HNAP
  - EUVD-2026-153135 CVE-2026-149308 10.0 · D-Link DIR-868L 2.03b01 · published 2026-12-10T15:30 · ref https://vuldb.com/vuln/455781 · A vulnerability was identified in D-Link DIR-868L 2.03b01. The affected element is an unknown function of the file /htdo
  - EUVD-2026-153121 CVE-2026-149307 10.0 · D-Link DIR-868L 2.01b05; D-Link DIR-868L 2.05WW; D-Link DIR-868L 2.05b01 · published 2026-12-10T15:00 · ref https://vuldb.com/vuln/455779 · A vulnerability was found in D-Link DIR-868L 2.01b05/2.03b01/2.05/2.05WW/2.05b01. This issue affects some unknown proces
  - EUVD-2026-153687 CVE-2026-57593 9.0 · Hikvision HikCentral Professional V2.3.0~V3.1.1 · published 2026-12-11T01:52 · ref https://www.hikvision.com/en/support/cybersecurity/security-advisory/security-vulnerabilities-in-hikcentral-professional-20261209/ · There is a Command Injection Vulnerability in the backup function of some HikCentral Professional versions. Due to insuf
  - EUVD-2026-153686 CVE-2026-57592 9.1 · Hikvision HikCentral Professional V2.6.0~V3.1.1 · published 2026-12-11T01:52 · ref https://www.hikvision.com/en/support/cybersecurity/security-advisory/security-vulnerabilities-in-hikcentral-professional-20261209/ · There is an Access Control Vulnerability in some HikCentral Professional versions. An unauthenticated user could exploit
  - EUVD-2026-153685 CVE-2026-57591 9.1 · Hikvision HikCentral Professional V2.0~V3.1.1 · published 2026-12-11T01:51 · ref https://www.hikvision.com/en/support/cybersecurity/security-advisory/security-vulnerabilities-in-hikcentral-professional-20261209/ · There is a Command Injection Vulnerability in the ISAPI protocol of some HikCentral Professional versions. Due to insuff
  - EUVD-2026-152378 CVE-2026-6894 9.0 · PaperCut Print Deploy <1.10.4437; PaperCut Print Deploy Client <3104 · published 2026-12-10T04:18 · ref https://www.papercut.com/kb/Main/security-bulletin-dec-2026/ · An issue was identified in the update synchronization mechanism of the Print Deploy component of PaperCut NG/MF. The app
  - EUVD-2026-152373 CVE-2026-85099 9.2 · PaperCut NG/MF 25.0.0 <25.0.13; PaperCut NG/MF <24.1.10; PaperCut NG/MF 26.0.0 <26.0.5 · published 2026-12-10T04:27 · ref https://www.papercut.com/kb/Main/security-bulletin-dec-2026/ · An authentication bypass vulnerability exists in PaperCut NG/MF multi-server synchronization components. Under specific 
  - EUVD-2026-152394 CVE-2026-94182 9.3 · PaperCut NG/MF <25.0.14; PaperCut NG/MF 26.0.0 <26.0.7 · published 2026-12-10T05:08 · ref https://www.papercut.com/kb/Main/security-bulletin-dec-2026/ · A weak authentication vulnerability exists in PaperCut NG/MF’s XML-RPC system. Under some circumstances an attacker can 
  - EUVD-2026-153341 CVE-2026-127238 9.8 · SolarWinds  Web Help Desk ≤2026.2.1 · published 2026-12-10T16:47 · ref https://documentation.solarwinds.com/en/success_center/whd/content/release_notes/whd_2026-4_release_notes.htm · SolarWinds Web Help Desk was found to be affected by a broken access control vulnerability that may allow an authenticat
  - EUVD-2026-153340 CVE-2026-28333 9.9 · SolarWinds  Web Help Desk ≤2026.2.1 · published 2026-12-10T16:45 · ref https://documentation.solarwinds.com/en/success_center/whd/content/release_notes/whd_2026-4_release_notes.htm · SolarWinds Web Help Desk was found to be affected by a remote code execution vulnerability when an injected malicious pa
  - EUVD-2026-153334 CVE-2026-28334 9.1 · SolarWinds  Web Help Desk ≤2026.2.1 · published 2026-12-10T16:44 · ref https://documentation.solarwinds.com/en/success_center/whd/content/release_notes/whd_2026-4_release_notes.htm · SolarWinds Web Help Desk was found to be affected by a remote code execution vulnerability when an injected malicious pa
  - EUVD-2026-153094 CVE-2026-149431 9.4 · siyuan-note SiYuan <3.9.0 · published 2026-12-10T14:50 · ref https://github.com/siyuan-note/siyuan/security/advisories/GHSA-39g2-44x3-g53m · SiYuan before 3.9.0 contains a code execution vulnerability that allows web-based attackers to run JavaScript by forging
  - EUVD-2026-153088 CVE-2026-149437 9.4 · siyuan-note SiYuan <3.9.0 · published 2026-12-10T14:49 · ref https://github.com/siyuan-note/siyuan/security/advisories/GHSA-h6jh-fjr2-79xf · SiYuan before 3.9.0 contains a stored cross-site scripting vulnerability that allows attackers to inject markup through 
  - EUVD-2026-153087 CVE-2026-149438 9.4 · siyuan-note SiYuan <3.9.0 · published 2026-12-10T14:49 · ref https://github.com/siyuan-note/siyuan/security/advisories/GHSA-wr57-qh52-42m4 · SiYuan Desktop before 3.9.0 contains a stored cross-site scripting vulnerability that allows attackers to inject markup 
  - EUVD-2026-153390 CVE-2026-57482 9.3 · aerospike-server 8.1.0, < 8.1.2.2; aerospike-server 8.0.0, < 8.0.0.17; aerospike-server 7.1.0, < 7.1.0.25 · published 2026-12-10T18:06 · ref https://github.com/aerospike/aerospike-server/security/advisories/GHSA-qp22-87wx-g4c3 · Aerospike Database Server is a flash-optimized, in-memory NoSQL database. From 3.1.3 until 5.7.0.32, 7.1.0.25, 7.2.0.19,
  - EUVD-2026-153391 CVE-2026-55756 9.3 · aerospike-server 8.0.0, < 8.0.0.17; aerospike-server 8.1.0, < 8.1.2.2; aerospike-server 3.1.3, < 5.7.0.32 · published 2026-12-10T18:08 · ref https://github.com/aerospike/aerospike-server/security/advisories/GHSA-6xcw-p55g-prjw · Aerospike Database Server is a flash-optimized, in-memory NoSQL database. From 3.1.3 until 5.7.0.32, 7.1.0.25, 7.2.0.19,
  - EUVD-2026-152883 CVE-2026-137827 9.8 · Apache Software Foundation Apache HTTP Server 2.4.17 ≤2.4.71 · published 2026-12-10T12:48 · ref https://httpd.apache.org/security/vulnerabilities_24.html · Missing synchronization in mod_http2 in Apache HTTP Server 2.4.17 through 2.4.71 allows a remote attacker to corrupt hea
  - EUVD-2026-152881 CVE-2026-130807 9.8 · Apache Software Foundation Apache HTTP Server 2.4.17 ≤2.4.71 · published 2026-12-10T12:48 · ref https://httpd.apache.org/security/vulnerabilities_24.html · Use after free in mod_ssl in Apache Software Foundation Apache HTTP Server 2.4.17 through 2.4.71 on all platforms allows
  - EUVD-2026-152885 CVE-2026-144879 9.6 · Payara Platform Payara Server 4.1.2.191 <4.1.2.191.60; Payara Platform Payara Server 6.0.0 <6.43.0; Payara Platform Payara Server 5.181 ≤5.201.2 · published 2026-12-10T12:39 · ref https://docs.azul.com/payara/version/4/release-notes/release-notes-4.1.2.191.60.html · A critical Remote Code Execution (RCE) vulnerability was identified in the server-side template rendering mechanism used
  - EUVD-2026-152886 CVE-2026-144878 9.1 · Payara Platform Payara Server 5.2020.2 ≤5.2022.5; Payara Platform Payara Server 7.0.0 <7.5.0; Payara Platform Payara Server 4.1.2.191 <4.1.2.191.60 · published 2026-12-10T12:38 · ref https://docs.azul.com/payara/version/4/release-notes/release-notes-4.1.2.191.60.html · An authenticated Remote Code Execution (RCE) vulnerability was identified in Administration Console. A user with access 
  - EUVD-2026-153380 CVE-2026-55869 9.1 · Haivision  srt < 1.5.6 · published 2026-12-10T17:54 · ref https://github.com/Haivision/srt/security/advisories/GHSA-6xg9-784j-24rm · Secure Reliable Transport (SRT) is an open source protocol and technology stack for reliable, secure, low-latency video 
  - EUVD-2026-153379 CVE-2026-55868 9.1 · Haivision  srt < 1.5.6 · published 2026-12-10T17:52 · ref https://github.com/Haivision/srt/security/advisories/GHSA-4mc6-qmpp-g7gw · Secure Reliable Transport (SRT) is an open source protocol and technology stack for reliable, secure, low-latency video 
  - EUVD-2026-152601 CVE-2026-94303 9.8 · Janitza electronics UMG 605-PRO 0.0.0; Janitza electronics UMG 605-PRO 5.029; Janitza electronics UMG 509-PRO 5.029 · published 2026-12-10T09:32 · ref https://www.certvde.com/en/advisories/VDE-2026-106/ · The firmware update process checks a device-model identifier and an unkeyed MD5 checksum but does not verify a vendor si
  - EUVD-2026-152600 CVE-2026-94302 9.8 · Janitza electronics UMG 604-PRO 5.029; Janitza electronics UMG 512-PRO 0.0.0; Janitza electronics UMG 512-PRO 5.029 · published 2026-12-10T09:31 · ref https://www.certvde.com/en/advisories/VDE-2026-106/ · The device processes HTTP query parameters that write configuration variables before performing authentication and reque
  - EUVD-2026-152636 CVE-2026-141960 9.3 · extensionsforjoomla.com VikAppointments extension for Joomla 1.0.0-1.7.9 · published 2026-12-10T09:59 · ref https://extensionsforjoomla.com/components-modules/vik-appointments · Joomla Extension - extensionsforjoomla.com - Unauthenticated SQL injection in rating filters in VikAppointments extensio
  - EUVD-2026-152622 CVE-2026-141957 9.5 · extensionsforjoomla.com VikAppointments extension for Joomla 1.0.0-1.7.11 · published 2026-12-10T09:50 · ref https://extensionsforjoomla.com/components-modules/vik-appointments · Joomla Extension - extensionsforjoomla.com - Unauthenticated unrestricted file upload in custom fields in VikAppointment
  - EUVD-2026-153664 CVE-2026-129747 9.3 · Cirrus Link Solutions Azure Injector (IoT Hub / IoT Central / IoT Edge Hub / Event Hub) 4.0.17 ≤4.0.36; Cirrus Link Solutions AWS Injector (Kinesis / DynamoDB) 4.0.17 ≤4.0.36; Cirrus Link Solutions MQTT Transmission 5.0.0 ≤5.0.4 · published 2026-12-11T00:11 · ref https://docs.cirrus-link.com/security/CLS-SA-2026-002 · The database account is an administrator account with an empty password. An attacker who can reach the port can connect 
  - EUVD-2026-153673 CVE-2026-123004 9.4 · CyberPower PowerPanel Business <4.12.4 · published 2026-12-11T01:07 · ref https://download.cyberpower.com/psa/cyberpower/PSA-051-26001.pdf · A path traversal vulnerability exists in the profile import functionality that could allow an authenticated administrato
  - EUVD-2026-153362 CVE-2026-126961 9.8 · Devman OpenCart Google Marketing Tools 12.0.6 · published 2026-12-10T16:56 · ref https://www.zerodayinitiative.com/advisories/ZDI-26-1070/ · Devman OpenCart Google Marketing Tools Extension product_id_key Deserialization of Untrusted Data Remote Code Execution 
  - EUVD-2026-153047 CVE-2026-141126 9.5 · The Eclipse Foundation Eclipse Hono 2.0.0 ≤2.7.0 · published 2026-12-10T13:49 · ref https://gitlab.eclipse.org/security/vulnerability-reports/-/work_items/552 · In Eclipse Hono versions 2.0.0 through 2.7.0, the JDBC based Device Registry does not enforce authentication for its HTT
  - EUVD-2026-153116 CVE-2026-149408 9.0 · Finsys dockhand ≤1.0.58 · published 2026-12-10T14:50 · ref https://github.com/Finsys/dockhand/security/advisories/GHSA-v84w-wfwr-xv8p · Dockhand through 1.0.58 contains an improper authorization vulnerability that allows non-admin users with settings:edit 
  - EUVD-2026-152952 CVE-2026-142347 9.2 · InHand Networks IR305 <1.0.130; InHand Networks IR302 <3.5.120; InHand Networks IR315 <1.0.130 · published 2026-12-10T14:15 · ref https://www.inhand.com/wp-content/uploads/2026/12/InHand-PSA-2026-12A_EN.pdf · InHand Networks IR302 prior to 3.5.120 and IR305 and IR315 prior to 1.0.130 contain an OS command injection vulnerabilit
  - EUVD-2026-152672 CVE-2026-137800 9.2 · LENZE c520 1.13.0 <2.0.0; LENZE c430 1.13.0 <2.0.0; LENZE c550 1.13.0 <2.0.0 · published 2026-12-10T10:19 · ref https://www.certvde.com/en/advisories/VDE-2026-193/ · An unauthenticated remote attacker in a man-in-the-middle position is able to read and modify OPC UA PubSub communicatio
  - EUVD-2026-152599 CVE-2026-10728 9.1 · ARM mbed TLS ≤3.6.6; ARM mbed TLS 4.0.0 ≤4.1.0 · published 2026-12-10T09:18 · ref https://www.incibe.es/en/incibe-cert/notices/aviso/incorrect-validation-x509-certificates-mbed-tls · Incorrect interpretation of the BasicConstraints extension in certain X.509 certificates when the CA Boolean field is om
  - EUVD-2026-153521 CVE-2026-139933 9.1 · Microsoft Teams SDK 1.0.0 <2.2.2 · published 2026-12-10T21:24 · ref https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-139933 · Improper verification of cryptographic signature in Microsoft Teams SDK allows an unauthorized attacker to perform spoof
  - EUVD-2026-152581 CVE-2026-129842 9.8 · Signum Technology Promotion and Training Inc. windesk.fm 2026-02-27 ≤2026-12-01 · published 2026-12-10T08:23 · ref https://siberguvenlik.gov.tr/guvenlik-bildirimleri/detay/tr-26-1729 · Improper neutralization of special elements used in an SQL command ('SQL injection') vulnerability in Signum Teknoloji T
  - EUVD-2026-153417 CVE-2026-149771 9.8 · The OpenNMS Group  Meridian 2024.1.0 <2024.3.16; The OpenNMS Group  Meridian 2026.0.0 <2026.0.3; OpenStack Horizon 36.0.0 <37.0.0 · published 2026-12-10T18:42 · ref https://github.com/OpenNMS/opennms/pull/9236 · An authentication bypass vulnerability exists in the bundled Hawtio management console of OpenNMS Meridian and Horizon. 
  - EUVD-2026-153620 CVE-2026-149991 9.3 · ThreeMammals Ocelot ≤25.0.3 · published 2026-12-10T23:47 · ref https://github.com/ThreeMammals/Ocelot/security/advisories/GHSA-q34q-29jm-3r62 · Ocelot through 25.0.3 contains an incorrect comparison vulnerability in IPSecurityPolicy.Security that allows unauthenti
  - EUVD-2026-153113 CVE-2026-149411 9.2 · WWBN AVideo 29.1.0 <29.10.0 · published 2026-12-10T14:50 · ref https://github.com/WWBN/AVideo/security/advisories/GHSA-ggfr-w8qv-5cq3 · WWBN AVideo from 29.1.0 before 29.10.0 contains an incomplete fix in the Meet plugin's uploadRecordedVideo.json.php endp
  - EUVD-2026-153367 CVE-2026-100284 9.3 · Western Digital My Cloud OS 3 ≤2.42.115 · published 2026-12-10T17:05 · ref https://www.westerndigital.com/support/product-security/wdc-26005-my-cloud-os-3-command-injection-vulnerabilities · Multiple OS command injection vulnerabilities in the SNMP management CGI (/cgi-bin/snmp_mgr.cgi) of Western Digital My C
  - EUVD-2026-152957 CVE-2026-135497 9.3 · Xiaomi Technology Co., Ltd. Mi Router Pro (R3P) <2.16.31; Xiaomi Technology Co., Ltd. Mi Router 3C (R3L) ≤2.14.46; Xiaomi Technology Co., Ltd. Mi Router 3 (R3) 2.27.120 · published 2026-12-10T14:17 · ref https://www.vulncheck.com/blog/xiaomi-mi-router-3-pass-the-hash-unauth-root · Xiaomi Mi Router 3 (R3), Mi Router Pro (R3P), Mi Router HD (R3D), and Mi Router 3C (R3L) contain a path traversal vulner
  - EUVD-2026-153382 CVE-2026-86004 9.6 · bphndigitalservice ildis < 4.17.1 · published 2026-12-10T17:56 · ref https://github.com/bphndigitalservice/ildis/security/advisories/GHSA-prrm-3g6v-35vv · ILDIS is an Indonesian Law Documentation Information System for managing legal documents. Prior to 4.17.1, the create, u
  - EUVD-2026-153522 CVE-2026-149920 9.3 · statamic CMS 4.0.0-beta.1 <4.18.10; statamic CMS 6.0.0-beta.1 <6.0.0-beta.4; statamic CMS 5.0.0-beta.1 <5.12.6 · published 2026-12-10T21:44 · ref https://www.hckrt.com/hacktivity/HCKRT-435GN4 · If you have a Craft site with a public GraphQL endpoint that allows anonymous queries, you should update immediately. If
  - EUVD-2026-152338 CVE-2026-142540 9.1 · databasebackup WP Database Backup – Unlimited Database & Files Backup by Backup for WP ≤7.16 · published 2026-12-10T03:26 · ref https://www.wordfence.com/threat-intel/vulnerabilities/id/6da52c15-342d-4b07-b904-33dd8aada8c4?source=cve · The WP Database Backup – Unlimited Database & Files Backup by Backup for WP plugin for WordPress is vulnerable to Arbitr
  - EUVD-2026-152448 CVE-2026-116625 9.8 · dgamoni LocateAndFilter ≤1.7.1 · published 2026-12-10T06:41 · ref https://www.wordfence.com/threat-intel/vulnerabilities/id/55c06f38-7423-45f0-9ad0-440c111e2b1c?source=cve · The LocateAndFilter plugin for WordPress is vulnerable to Remote Code Execution in all versions up to, and including, 1.
  - EUVD-2026-153260 CVE-2026-149676 9.2 · dnsmasq 2.93 ≤2.93 · published 2026-12-10T15:49 · ref https://thekelleys.org.uk/gitweb/?p=dnsmasq.git%3Ba=commit%3Bh=295d5467055ecdbad118748fde788c13d2966887 · dnsmasq 2.93 contains a signal handler race condition that allows remote attackers to corrupt memory by interleaving PIP
  - EUVD-2026-153400 CVE-2026-96785 10.0 · dromara MaxKey https://github.com/dromara/MaxKey/releases/tag/4.2.0 · published 2026-12-10T18:12 · ref https://github.com/dromara/MaxKey/security/advisories/GHSA-923q-pfgg-g74r · MaxKey is a single sign-on and identity and access management (IAM) product that supports standard protocols such as OAu
  - EUVD-2026-152927 CVE-2026-149483 9.3 · dzikoysk reposilite 3.0.0 <3.6.7 · published 2026-12-10T14:05 · ref https://github.com/dzikoysk/reposilite/commit/45c2109c28034a21aaa73d5eebea11dacf85a30c · Reposilite from 3.0.0 before 3.6.7 contains an authentication bypass vulnerability in LdapAuthenticator.authenticate tha
  - EUVD-2026-153644 CVE-2026-149967 9.3 · fosrl Pangolin <1.27.0 · published 2026-12-10T23:48 · ref https://github.com/fosrl/pangolin/security/advisories/GHSA-9xxh-cx3p-fx3m · Pangolin before 1.27.0 contains an incorrect authorization vulnerability in createTarget() and updateTarget() that fails
  - EUVD-2026-153059 CVE-2026-149466 9.3 · getgrav grav 2.0.0 <2.2.35 · published 2026-12-10T14:49 · ref https://github.com/getgrav/grav/security/advisories/GHSA-q3hm-3pg3-x54r · Grav from 2.0.0 before 2.2.35 contains an authorization bypass vulnerability that allows page editors to overwrite or st
  - EUVD-2026-152621 CVE-2026-136772 9.5 · joomboost.com JoomGrabber extension for Joomla 1.0.0-6.1.7 · published 2026-12-10T09:50 · ref https://www.joomboost.com/joomla-components/181-joomgrabber.html · Joomla Extension - joomboost.com - Unrestricted file upload via grabbed files in JoomGrabber extension 1.0.0-6.1.7 - Gra
  - EUVD-2026-152620 CVE-2026-141215 9.0 · joomunited.com Dropfiles extension for Joomla 1.0.0-6.5.15 · published 2026-12-10T09:50 · ref https://www.joomunited.com/products/dropfiles · Joomla Extension - joomunited.com - Unrestricted file upload in chunked upload handler in Dropfiles extension 1.0.0-6.5.
  - EUVD-2026-153652 CVE-2026-149959 9.0 · Kite <0.19.0 · published 2026-12-10T23:48 · ref https://github.com/kite-org/kite/security/advisories/GHSA-vqrv-mp6m-c73h · Kite before 0.19.0 contains a cross-site WebSocket hijacking vulnerability because the shared upgrader in pkg/wsutil/wsu
  - EUVD-2026-153420 CVE-2026-63631 9.9 · JetBrains Hub < 0.3.11 · published 2026-12-10T18:46 · ref https://github.com/kubeflow/hub/security/advisories/GHSA-r7g8-78wq-m666 · Kubeflow Model Registry provides a central interface for indexing and managing machine learning models, versions, and ar
  - EUVD-2026-152442 CVE-2026-130636 9.8 · James Laforge Infocob CRM Forms ≤2.7.0 · published 2026-12-10T06:41 · ref https://www.wordfence.com/threat-intel/vulnerabilities/id/0beec858-a1ab-44ca-9335-39452338fcb9?source=cve · The Infocob CRM Forms plugin for WordPress is vulnerable to Arbitrary File Upload in all versions up to, and including, 
  - EUVD-2026-153416 CVE-2026-86048 9.5 · left-curve 0.20.0, < 0.28.0 · published 2026-12-10T18:40 · ref https://github.com/left-curve/left-curve/security/advisories/GHSA-mrmp-9x6x-r6p8 · Dango is a decentralized perpetual futures exchange. From 0.20.0 until 0.28.0, process_index_price_for_pair selected the
  - EUVD-2026-153563 CVE-2026-18407 9.3 · node-wkhtmltopdf 0.3.0 ≤0.4.0 · published 2026-12-10T23:42 · ref https://fluidattacks.com/advisories/au5 · node-wkhtmltopdf versions 0.3.0 through 0.4.0 derive command-line option names from arbitrary options-object keys and, o
  - EUVD-2026-153192 CVE-2026-149491 9.4 · OPNsense core <1.35.0 · published 2026-12-10T14:48 · ref https://github.com/openremote/core/security/advisories/GHSA-264q-8pq4-cq45 · OpenRemote core before 1.35.0 contains a stored cross-site scripting vulnerability that allows realm asset writers to in
  - EUVD-2026-153375 CVE-2026-145783 9.3 · pgadmin.org pgAdmin 4 4.30 <9.20 · published 2026-12-10T17:22 · ref https://github.com/pgadmin-org/pgadmin4/issues/10950 · In server mode, when kerberos is listed in AUTHENTICATION_SOURCES, pgAdmin 4 logs a user in with a Kerberos ticket that 
  - EUVD-2026-152390 CVE-2026-131840 9.1 · properfraction ProfilePress – Paid Membership, Online Courses (LMS), Ecommerce, User Registration & Login Form, User Profile & Restrict Content ≤4.18.1 · published 2026-12-10T04:26 · ref https://www.wordfence.com/threat-intel/vulnerabilities/id/823fd48f-c16b-4d2c-bd65-b17df448fbf1?source=cve · The ProfilePress – Paid Membership, Online Courses (LMS), Ecommerce, User Registration & Login Form, User Profile & Rest
  - EUVD-2026-153208 CVE-2026-149667 9.3 · redimp otterwiki 2.2.0 <2.27.0 · published 2026-12-10T15:49 · ref https://github.com/redimp/otterwiki/commit/08046c1d814a233589286ac4da84a9988c9ec610 · An Otter Wiki 2.2.0 before 2.27.0 contains an improper link resolution vulnerability in Wiki.upload_attachments that all
  - EUVD-2026-153535 CVE-2026-96779 9.8 · rovanni NewClaw < 2.0.1 · published 2026-12-10T22:32 · ref https://github.com/rovanni/NewClaw/security/advisories/GHSA-jpx8-29mp-v4hw · NewClaw is a local-first cognitive assistant with persistent semantic memory, native tool calling, provider fallback, an
  - EUVD-2026-153497 CVE-2026-93415 9.9 · taylanbakircioglu haproxy-openmanager < 1.8.10 · published 2026-12-10T19:56 · ref https://github.com/taylanbakircioglu/haproxy-openmanager/security/advisories/GHSA-7rhv-c5pc-69r8 · HAProxy OpenManager is a web-based platform for centrally managing and monitoring HAProxy environments. Prior to 1.8.10,
  - EUVD-2026-153237 CVE-2026-149710 9.2 · xwiki-platform 1.1-rc-2 <16.10.18; xwiki-platform 18.0.0-rc-1 <18.4.1; xwiki-platform 17.0.0-rc-1 <17.10.10 · published 2026-12-10T16:04 · ref https://github.com/xwiki/xwiki-platform/security/advisories/GHSA-hcvw-m582-qfw5 · XWiki Platform is a generic wiki platform. A vulnerability in the Panels.EditTranslations page allows a guest attacker t
  - triaged and dropped by 2026-12-10T0355Z-intel (2, not covered since): CVE-2026-149213 (Webmin), CVE-2026-142369 (bitcrowd chromic_pdf). Re-open one only on a new fact (exploitation, a vendor advisory, a PoC).
exploited listing, updated in the window: 8 record(s)
  - EUVD-2026-141890 CVE-2026-136858 9.1 · JetBrains · published 2026-12-02T21:18 · exploited since 2026-12-10 · ref https://www.jetbrains.com/privacy-security/issues-fixed/ · In JetBrains TeamCity before 2026.3, 2026.2.3, 2026.1.7 authentication bypass during agent registration allowed takeover · in cves_seen since 2026-12-02
  - EUVD-2026-152089 CVE-2026-147577 9.6 · Fortinet · published 2026-12-09T21:57 · exploited since 2026-12-09 · ref https://fortiguard.fortinet.com/psirt/#9222 · An improper authentication vulnerability in Fortinet FortiAnalyzer 8.0.1 through 8.0.2, FortiAnalyzer 7.6.8, FortiAnalyz · in cves_seen since 2026-12-10
  - EUVD-2026-153468 CVE-2026-105519 8.1 · Microsoft · published 2026-12-10T19:17 · exploited since 2026-12-10 · ref https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-105519 · Improper resolution of path equivalence in Microsoft Internet Information Services allows an unauthorized attacker to ex
  - EUVD-2026-152142 CVE-2026-0342 8.3 · Palo Alto Networks · published 2026-12-09T22:39 · exploited since 2026-12-10 · ref https://security.paloaltonetworks.com/CVE-2026-0342 · An improper validation vulnerability in the SAML authentication feature of Palo Alto Networks PAN-OS® software allows an · in cves_seen since 2026-12-10
  - EUVD-2026-131648 CVE-2026-23871 3.5 · Facebook · published 2026-11-20T16:03 · exploited since 2026-12-09 · ref https://www.facebook.com/security/advisories/cve-2026-23871 · Incomplete validation of external ad-reply URLs in WhatsApp for Android and WhatsApp Business for Android before 2.26.17
  - EUVD-2026-151655 CVE-2026-131530 6.5 · Cisco · published 2026-12-09T16:22 · exploited since 2026-12-09 · ref https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-esa-code-inj-8zUTerfW · A vulnerability in the Anti-Spam engine of Cisco AsyncOS Software for Cisco Secure Email Gateway could allow an unauthen · in cves_seen since 2026-12-10
  - EUVD-2026-149816 CVE-2026-142748 9.8 · Microsoft · published 2026-12-08T17:59 · exploited since 2026-12-09 · ref https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-142748 · Improper control of generation of code ('code injection') in .NET Framework allows an unauthorized attacker to execute c · in cves_seen since 2026-12-10
  - EUVD-2026-151552 CVE-2026-144435 8.5 · F5 · published 2026-12-09T15:39 · exploited since 2026-12-09 · ref https://my.f5.com/manage/s/article/K000163962 · Description: An authenticated attacker with high-level administrative access to the AI Guardrails and Red Team web inter · in cves_seen since 2026-12-10

# Revised advisories behind covered entries — 21 changed of 200 watched (1 seeded, 2 unreadable, 2 partial, 171 unchanged)

Each page below is cited by the named entry and changed since the fire named read it. The fresh read is in this run's cache: `fetch_source.py --run <run-id> --grep '<term>' cached <URL>` prints its matching passages without a download (for a page shown `read as` a twin, pass the twin URL). Triage each on its added lines first: return an `update-of:<entry-id>` item only when the change moves what a defender does (exploitation status or attribution, a fixed version or its date added or replaced, a product or version moved into or out of the affected list, severity, a workaround withdrawn), after checking the entry does not already carry it, and name the revision as the page prints it. A line marked `!` is the publisher's own revision note about affected products or fixes: it is never churn until you have checked every product and version it names against the entry's wording. Navigation, styling and re-dated boilerplate are dropped. Removed lines are counted, never stored (a snapshot keeps line hashes only, so no file holds the old text): compare the added lines with the entry's own wording, and `--grep` the cached page for the rest (`fetch_source.py --run <run-id> --grep '<regex>' cached <URL>`). Record the outcome in one source_ledger row `{ id: revision-watch, attempted: true, in_horizon_items: <changed>, returned: <items>, note: "<host>: <one-word reason>; …" }`.

## https://access.redhat.com/hydra/rest/securitydata/cve/CVE-2026-99362.json
entries 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root · +3/−0 lines since 2026-12-04T0355Z-intel (2026-12-04)
  + "package": "kpatch-patch",
  + "advisory": "RHSA-2026:110569",
  + "release_date": "2026-12-08T00:00:00Z"

## https://advisory.splunk.com/advisories/SVD-2026-1102
entries 2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce · +3/−2 lines since 2026-12-02T1611Z-intel (2026-12-02)
  + **Last Updated:** 2026-12-10
  + - 2026-12-10: Updated Events Service fix version from 26.7.4 to 26.7.2
  + | AppDynamics On-Premises Events Service\* | Upgrade to 26.7.2 or higher |

## https://cert.europa.eu/publications/security-advisories/2026-024
entries 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · +8/−3 lines since 2026-12-10T0355Z-intel (2026-12-10)
  + - *10/12/2026 --- v1.1 -- Add information about the new vulnerability CVE-2026-105519*
  + **\[New\]** On 10 December 2026, Microsoft released an out-of-band IIS security update addressing the vulnerability CVE-2026-105519. This flaw allows an unauthenticated attacker to bypass certain application access restr
  + **\[New\]** The vulnerability **CVE-2026-105519**, with a CVSS score of 8.1, is due to improper resolution of path equivalence in Microsoft Internet Information Services (IIS) allows an unauthorised attacker to execute c
  + **\[New\] CVE-2026-105519** affects Windows 10, Windows 11 and Windows Server 2022 and 2025. Successful exploitation requires an affected application to use ASP.NET Forms authentication and configuration-based access res
  + Fixed builds and update packages for each platform are listed in the vendor advisories \[4, 6, 8\].
  + - **\[Updated\]** Installing the latest Windows and .NET Framework security updates applicable to the host configuration, regardless of the applications hosted, and restarting the affected servers \[1, 4, 7\].
  + - **\[New\]** For CVE-2026-105519, Microsoft advises to use Azure Front Door as an interim mitigation and to add a custom Web Application Firewall (WAF) rule designed to block exploitation of CVE-2026-105519 \[7\].
  + \[8\] [https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-105519](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-105519)

## https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-141890
entries 2026-12-02/jetbrains-teamcity-on-premises-cve-2026-136858 · +2/−2 lines since 2026-12-06T1406Z-audit (2026-12-06)
  + Assigner: JetBrains. Published Dec 2, 2026, 9:18:46 PM, updated Dec 10, 2026, 4:10:12 PM.
  + EPSS: 1.66. Exploited since Dec 10, 2026, 12:00:00 AM.

## https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-143373
entries 2026-12-04/acronis-backup-plugin-for-cpanel-whm-and-plesk-extension-cve · +1/−1 lines since 2026-12-06T1406Z-audit (2026-12-06)
  + EPSS: 4.83. Exploited since Dec 3, 2026, 12:00:00 AM.

## https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-145859
entries 2026-12-02/shibboleth-sp-opensaml-c-critical-forged-session-flaw-in-the · +1/−1 lines since 2026-12-10T0355Z-intel (2026-12-10)
  + Assigner: mitre. Published Dec 6, 2026, 8:07:04 AM, updated Dec 11, 2026, 2:07:55 AM.

## https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-151540
entries 2026-12-10/cve-2026-145717-f5-big-ip-apm-unauthenticated-code-execution · +2/−2 lines since 2026-12-10T0355Z-intel (2026-12-10)
  + Assigner: f5. Published Dec 9, 2026, 3:39:21 PM, updated Dec 10, 2026, 4:57:01 AM.
  + EPSS: 0.0. Exploited since Dec 5, 2024, 12:00:00 AM.

## https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-151655
entries 2026-12-10/cve-2026-131530-cisco-secure-email-gateway-unauthenticated · +1/−1 lines since 2026-12-10T0355Z-intel (2026-12-10)
  + Assigner: cisco. Published Dec 9, 2026, 4:22:02 PM, updated Dec 10, 2026, 4:56:59 AM.

## https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-152089
entries 2026-12-10/cve-2026-147577-fortinet-fortimanager-and-fortianalyzer · +2/−2 lines since 2026-12-10T0355Z-intel (2026-12-10)
  + Assigner: fortinet. Published Dec 9, 2026, 9:57:49 PM, updated Dec 10, 2026, 4:10:12 PM.
  + EPSS: 0.0. Exploited since Dec 9, 2026, 12:00:00 AM.

## https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-152105
entries 2026-12-10/cve-2026-147577-fortinet-fortimanager-and-fortianalyzer · +1/−1 lines since 2026-12-10T0355Z-intel (2026-12-10)
  + Assigner: fortinet. Published Dec 9, 2026, 9:59:03 PM, updated Dec 10, 2026, 2:59:39 PM.

## https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-38034
entries 2026-12-10/cve-2026-52910-linux-kernel-bpf-socket-reuseport-use-after · +2/−2 lines since 2026-12-10T0355Z-intel (2026-12-10)
  + Assigner: Linux. Published Jun 19, 2026, 2:43:33 PM, updated Dec 10, 2026, 4:55:43 AM.
  + EPSS: 0.16. Exploited since Dec 9, 2026, 12:00:00 AM.

## https://github.com/geoserver/geoserver/security/advisories/GHSA-hgm3-wq4h-8vvq
entries 2026-11-25/geoserver-five-step-unauthenticated-rce-chain-public-poc · +1/−1 lines since 2026-12-02T1611Z-intel (2026-12-02)
  + 4. [CVE-2026-129245](https://github.com/advisories/GHSA-hgm3-wq4h-8vvq): Predictable remember-me key allows administrator session forgery

## https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-145693 (read as https://api.msrc.microsoft.com/sug/v2.0/en-US/vulnerability/CVE-2026-145693)
entries 2026-12-07/exchange-server-se-owa-cross-site-scripting-cve-2026-145693 · +8/−1 lines since 2026-12-10T0355Z-intel (2026-12-10)
  + "description": "<p><strong>If the Exchange Subscription Edition (SE) Cumulative Update 1 is installed, will the Exchange Server be protected from this vulnerability?</strong></p>\n<p>No, if you install the Exchange SE CU
  + "latestRevisionDate": "2026-12-10T08:00:00-08:00",
  + "description": "<p>Added an FAQ explaining special circumstances regarding the installation of Exchange Subscription Edition (SE) Cumulative Update 1. Customer running Exchange Server should read this <a href=\"https://t
  + "revisionDate": "2026-12-10T08:00:00-08:00",
  + "unformattedDescription": "Added an FAQ explaining special circumstances regarding the installation of Exchange Subscription Edition (SE) Cumulative Update 1. Customer running Exchange Server should read this [Exchange B
  + "notificationNeeded": true,
  + "notificationSent": true,
  + "version": 1.1

## https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-oct2026-node-js-Jj3SQ19u
entries 2026-11-07/cve-2026-111497-brotli-desigo-cc-mitel-openscape-cisco-duo · +1/−1 lines since 2026-12-10T0355Z-intel (2026-12-10)
  ! - Version Description Section Status Date 1.17 Updated fixed release number and added bug ID for Secure Workload. Affected Products Final 2026-DEC-09 1.16 Updated NX-OS Software fixed release dates. Affected Products Fin

## https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39635
entries 2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce · +5/−3 lines since 2026-12-10T0355Z-intel (2026-12-10)
  ! 2026-12-10 17:00 PT - Data Center Security Manager moved to affected.
  + 11 December 2026
  + **Data Center Security (DCS) Manager -** [https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39958](https://support.broadcom.com/web/ecx/support-content-notification
  + Data Loss Prevention (DLP) - [https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/CriticalAlerts/0/39643](https://support.broadcom.com/web/ecx/support-content-notification/-/external/cont
  + **Carbon Black Cloud CWP ApplianceCarbon Black Cloud Sensor GatewayHSM Agent**

## https://ubuntu.com/security/CVE-2026-99362
entries 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root · +39/−21 lines since 2026-12-10T0355Z-intel (2026-12-10)
  + Last updated 10 December 2026
  + | linux | 26.10 stonking | Fixed in 7.3.0-15.15 |
  + | | 26.04 LTS resolute | Fixed in 7.0.0-48.48 |
  + | | 24.04 LTS noble | Vulnerable work in progress in 6.8.0-163.163 |
  + | | 22.04 LTS jammy | Vulnerable work in progress in 5.15.0-217.227 |
  + | | 20.04 LTS focal | Vulnerable work in progress in 5.4.0-259.279 |
  + | | 18.04 LTS bionic | Vulnerable work in progress in 4.15.0-275.287 |
  + | | 14.04 LTS trusty | Vulnerable work in progress in 4.4.0-300.334\~14.04.1 |
  + … 31 more added lines (read the cached page)

## https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015
entries 2026-12-04/mitel-misa-2026-0015-micollab-and-mivb-svi-vulnerabilities · +5/−4 lines since 2026-12-04T0355Z-intel (2026-12-04)
  + Last Updated: 2026-12-10
  + Revision: 2.0
  + | MiCollab | 10.3 (10.3.0.18) and earlier | Mitel has provided configuration hardening guidance and scripts for MiCollab v10.3 to reduce exposure to exploitation. Update to this version and apply the provided hardening s
  + | MiVoice Business Solution Virtual Instance (MiVB SVI) | R2.1.0.9 and earlier | Mitel has provided configuration hardening guidance for R2.1.0.9 to reduce exposure to exploitation. Update to current version and apply th
  + | 2.0 | 2026-12-10 | Solution updated with additional compatibility for MiCollab hardening script. |

## https://github.com/jburgess-r7/zimbra-vulnerability-tracker/blob/main/vulnerabilities/CVE-2026-93646.md
entries 2026-12-04/zimbra-onlyoffice-document-service-cve-2026-93643-and-cve · +1/−0 lines since 2026-12-07T0356Z-intel (2026-12-07) · no signal words
  + | publication\_date | 2026-12-03 |

## https://github.com/zitadel/zitadel/security/advisories/GHSA-qqv8-37gw-ww2q
entries 2026-11-28/kudelski-offensive-ai-identity-lifecycle-insurer · +1/−1 lines since 2026-12-02T2329Z-intel (2026-12-02) · no signal words
  + **Scope note:** This issue affects the hosted **Login V2** UI only, for all organizations of an instance that use it; it does not cross instances. It is the authenticated counterpart to [GHSA-45f2-5q3r-xgg6](https://gith

## https://www.cert.cyber.gouv.fr/alerte/CERTFR-2026-ALE-018/
entries 2026-11-18/mitel-micollab-misa-2026-0012-awv-unauth-command-injection · +1/−1 lines since 2026-12-06T1406Z-audit (2026-12-06) · no signal words
  + Le CERT-FR recommande de rechercher ces indicateurs de compromission. En présence de l'un d'eux, vous êtes potentiellement compromis : contactez le [CERT-FR](https://www.cert.cyber.gouv.fr/contact).

## https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/dsa-2026-12-01/
entries 2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack · +4/−1 lines since 2026-12-10T0355Z-intel (2026-12-10) · no signal words
  + *
  + [Apps](https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/dsa-2026-12-01/ "Apps")
  + MyApps
  + - errorMessages.notLoggedIn

Gone (HTTP 404 or 410: the publisher removed or moved the page, a dead citation the quality audit repoints, so open one only when its entry's fix or exploitation status rests on it alone): https://watchtowr.com/intelligence/php-cve-2026-115560-faq/ (2026-11-20/php-8-5-13-release-fpm-request-smuggling-session-flaws)

Unreadable this fire (the snapshot keeps the last good read; open one by hand only when its entry's exploitation or fix status rests on it): https://security-advisory.acronis.com/advisories/SEC-12645 (script shell)

Re-rendered (almost no line matches the last read: a new layout or reader, re-seeded, not compared; open one by hand only when its entry's fix or exploitation status rests on it): https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/ (2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack); https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/dsa-2023-08-01/ (2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack); https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/dsa-2026-12-02/ (2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack)

2 GitHub advisories came back without the API record their snapshot carries: not compared this fire, their last full snapshots stand. Nothing to open.

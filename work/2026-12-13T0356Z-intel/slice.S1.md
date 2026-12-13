# Your mission (S1)

Which vulnerabilities entered *confirmed* in-the-wild exploitation in-window? Which new flaws carry the imminent-exploitation profile (pre-auth RCE on an exposed edge class plus a public PoC plus verified scanning, or mechanics that force the timeline)? A flaw the regular patch cycle handles is a one-line drop. For every scheduled multi-product release in the window (Patch Tuesday, Oracle, SAP, Adobe, Fortinet, Ivanti, Cisco bundles, a CERT's multi-product bundle), which CVEs are exploited, publicly disclosed, or pre-auth network-reachable at CVSS ≥ 9.0? Each returns as an item or with a one-line drop reason, read from the vendor's own structured table (risk matrix, CSAF, update guide: for Microsoft one `msrc triage <YYYY-Mon>` prints every row at this bar, v4.115, and for Oracle one `oracle triage <YYYY-Mon>`, v4.117). Did a vendor or CERT revise an advisory a recent entry cites, or one behind an entry that still marks a CVE no-patch (replaced hotfix, new exploitation status, incomplete fix)? The revision watch at the end of your slice answers it mechanically: every cited advisory that changed since an earlier fire read it, with the lines the publisher added. Each one that moves what a defender does is an `update-of` item. Watchlisted products (the definition's § Organization watchlist duties). Shape: exploitation ground truth first (KEV, EUVD), then advisories and exploit research. Every candidate CVE pivots to the vendor advisory for component, prerequisites, affected and fixed versions, exploitation status with the named cluster, and passages.

# Slice S1 — 23 records (window 26 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row). An item marked `[covered? <term> → <entry>]` names a story that in-window entry carries: open it only when its title promises a development the entry lacks (`coverage_lookup.py check` prints the entry), and when the term is a false match, triage it as new. A mark reading `<CVE> (older entry)` names an entry outside the coverage window that carries the CVE: news on it is most likely a development, an update record on that entry when it clears PD-11.

## advisories-ncsc-nl — NCSC-NL — Security Advisories [essential/active, essential, lookback 26 h, rss, rel A]
url https://advisories.ncsc.nl/rss/advisories
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-11

## anssi-fr — ANSSI / CERT-FR [essential/active, essential, lookback 26 h, api, rel A]
url https://www.cert.ssi.gouv.fr/ · feed https://www.cert.ssi.gouv.fr/feed/
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-11

## bsi-de — BSI Germany — CERT-Bund WID [essential/active, essential, lookback 26 h, rss, rel A]
url https://wid.cert-bund.de/content/public/securityAdvisory/rss · recipe `bsi-rss --hours 48 --feed`, probed as `bsi-rss --hours 48 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-11

## cert-eu — CERT-EU [essential/active, essential, lookback 26 h, api, rel A]
url https://cert.europa.eu/publications/security-advisories · feed https://cert.europa.eu/publications/security-advisories-rss
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-10

## cert-pl — CERT Polska / NASK [essential/active, essential, lookback 26 h, rss, rel A]
url https://cert.pl/en/news/ · feed https://cert.pl/en/rss.xml
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-11

## cisa-advisories — CISA Cybersecurity Advisories [essential/active, essential, lookback 26 h, bridge, rel A]
url https://www.cisa.gov/news-events/cybersecurity-advisories · feed https://www.cisa.gov/cybersecurity-advisories/all.xml · recipe `cisa csaf-recent 10`
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-11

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
notes …hTowr now publishes vulnerability FAQs under https://watchtowr.com/intelligence/ (the PHP2Shell FAQ is there and `extract` reads it); the labs RSS feed does not carry them, so the feed under-collects.

## fortinet-psirt — Fortinet FortiGuard PSIRT advisories [essential/active, essential, lookback 26 h, rss, rel A]
url https://www.fortiguard.com/psirt · feed https://filestore.fortinet.com/fortiguard/rss/ir.xml
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-10

## msrc-update-guide — Microsoft Security Response Center, Security Update Guide [essential/active, essential, lookback 26 h, api, rel A]
url https://msrc.microsoft.com/update-guide · recipe `msrc recent 10`, probed as `msrc recent 60 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-11

## paloalto-psirt — Palo Alto Networks Security Advisories [essential/active, essential, lookback 26 h, rss, rel A]
url https://security.paloaltonetworks.com/ · feed https://security.paloaltonetworks.com/rss.xml
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-11

## 0patch-blog — ACROS Security / 0patch [standard/active, new, lookback 26 h, rss, rel B]
url https://blog.0patch.com/ · feed https://blog.0patch.com/feeds/posts/default
probe: new, 1 unseen in-window item(s)
  - 2026-12-12 Micropatches released for Microsoft Internet Information Services RCE Vulnerability (CVE-2026-105519) <https://0patch.com/blog/micropatches-released-for-microsoft-internet-information-services-rce-vulnerabili> [covered? CVE-2026-105519 → 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw]
notes …e Blogger feed ends 2026-10-21 and blog.0patch.com now serves a JS app at 0patch.com/blog whose post list is not server-rendered; November micropatch posts cannot be listed without a hydrating reader.

## aikido-security — Aikido Security (aikido.dev) [standard/active, new, lookback 26 h, rss, rel B]
url https://www.aikido.dev/blog · feed https://www.aikido.dev/blog/rss.xml
probe: new, 2 unseen in-window item(s)
  - 2026-12-12 Top 7 Microsoft Defender for Cloud alternatives in 2026 <https://www.aikido.dev/blog/microsoft-defender-alternatives>
  - 2026-12-12 Top Echo.ai alternatives for hardened container images in 2026 <https://www.aikido.dev/blog/echo-alternatives>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## oss-security — oss-security mailing list (openwall.com) [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.openwall.com/lists/oss-security/ · feed https://seclists.org/rss/oss-sec.rss
probe: new, 7 unseen in-window item(s)
  - 2026-12-13 Merge DICOM Toolkit 5.23.0: unauthenticated decoder stack exhaustion, worklist SCP stack and heap overflows, worklist patient identity corruption <https://seclists.org/oss-sec/2026/q4/1134>
  - 2026-12-12 CVE-2026-149590: Arbitrary code execution vulnerability in Emacs <https://seclists.org/oss-sec/2026/q4/1133>
  - 2026-12-12 MediaTek mt_wifi AP driver: WPA2/WPA3 authentication bypass, SAE key recovery, pre-auth DoS, and more <https://seclists.org/oss-sec/2026/q4/1132>
  - 2026-12-12 The GNU C Library security advisories update for 2026-12-11 <https://seclists.org/oss-sec/2026/q4/1131>
  - 2026-12-12 CVE-2026-136121: Apache Velocity Engine: SecureUberspector lets templates read system properties <https://seclists.org/oss-sec/2026/q4/1130>
  - 2026-12-12 CVE-2026-8246: XML::LibXML versions before 2.0210_11 for Perl abort on an integer overflow when joining more than 2 GiB of SAX character data <https://seclists.org/oss-sec/2026/q4/1129>
  - 2026-12-12 CVE-2026-149992: XML::Parser versions before 2.61 for Perl read out of bounds when a document names a crafted encoding map in the current working directory <https://seclists.org/oss-sec/2026/q4/1128>
notes … index https://www.openwall.com/lists/oss-security/<YYYY>/<MM>/ reads cleanly with extract and lists every post of the month (from the demoted duplicate openwall-oss-security, 2026-12-02T2049Z-intel).

## watchtowr-intelligence — watchTowr Intel (Rapid Reaction bulletins and Vulnerability FAQ pages) [standard/active, new, lookback 26 h, bridge, rel B]
url https://watchtowr.com/intelligence/ · feed https://watchtowr.com/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-12 Active Exploitation Insights from “NemesIIS” CVE-2026-142748 <https://watchtowr.com/intelligence/active-exploitation-insights-from-nemesiis-cve-2026-142748/> [covered? CVE-2026-142748 → 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net]
notes … record every fire instead of waiting for rotation (9 dated items, newest 2026-11-26). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## debian-security-tracker — Debian Security Tracker [standard/active, new, lookback 26 h, bridge, rel A]
url https://security-tracker.debian.org/tracker/ · feed https://www.debian.org/security/dsa · recipe `extract https://security-tracker.debian.org/tracker/CVE-2026-99362`
probe: new, 1 unseen in-window item(s)
  - 2026-12-12 DSA-6707-1 unbound - security update <https://lists.debian.org/debian-security-announce/2026/msg00630.html>
notes … per-CVE pages before the record existed. | 2026-12-03 (platform review): the DSA RDF feed lists every Debian security advisory dated, linking the debian-security-announce message. The probe reads it.

## ccb-belgium — Centre for Cybersecurity Belgium (CCB) [standard/active, rotation, lookback 26 h, bridge, rel A]
url https://ccb.belgium.be/advisories
notes …ct. | 2026-10-25 (S1): `extract https://ccb.belgium.be/advisories` returns only date lines without titles or hrefs; the raw `url` fetch exposes /advisories/<slug> hrefs and each warning page then reads with `extract`. | 2026-12-06 extract and url --direct 403 (Akamai), WebFetch 403; `fetch_source.py url <advisories URL>` without --direct (reader fallback) lists /advisories/<slug> hrefs with dates.

## horizon3-ai — Horizon3.ai (Attack Research / NodeZero) [standard/active, rotation, lookback 29 h, webfetch, rel B]
url https://horizon3.ai/attack-research/ · feed https://horizon3.ai/feed/
probe: failed — feed unreadable: direct=(upstream HTTP 403), the reader was not tried (--no-jina)
  the host refuses or stalls this container: read the listing with `WebFetch` (the record's fetch method, outbound-links template), and each post with `extract` first
notes …nd held none of the five disclosures the listing dated 2026-12-03 and -04 (H3-2026-0093 4HTTP2SHELL, CVE-2026-125812, CVE-2026-21606, CVE-2026-123890, CVE-2026-76268), so it would read quiet while posts go unseen. The listing's own dates move on re-saves (ten posts read 2026-12-03 that Google dates from late October on), so a post's date comes from its page. WebFetch of the listing stays the read.

## msrc-blog — Microsoft Security Response Center (MSRC) [standard/active, rotation, lookback 26 h, bridge, rel A]
url https://www.microsoft.com/en-us/msrc/blog
notes …d 0 bytes in a probe when the jina key pool answered HTTP 402; retry after the pool is refilled or read posts with `extract`. | 2026-12-03 (platform review, v4.64): fetch_method webfetch -> bridge: the health check reads it inside the container (extract+direct), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## typo3-security-advisories — TYPO3 Security Team (news.typo3.com/security) [standard/candidate, rotation, lookback 26 h, rss, rel A]
url https://news.typo3.com/security · feed https://typo3.org/rss-security · recipe `feed https://typo3.org/rss-security 20`
probe: failed — feed unreadable via both transports: direct=(Connection reset by peer); jina=(reader proxy failed: key …mBLzW1: balance exhausted (HTTP 402); anonymous free tier: HTTP 422 — generate )
  the host refuses or stalls this container: read the listing with `fetch_source.py extract <url>` once, and where that fails too, with `WebFetch` (the reader outside the container, outbound-links template)
notes …nt check. | 2026-12-06 (2026-12-06T1406Z-audit) the feed was unreadable on both transports during the 2026-12-05/06 fires and the extension advisories TYPO3-EXT-SA-2026-039 to -048 of 2026-12-01 went untriaged until the audit re-sweep; when the feed fails, `extract https://typo3.org/help/security-advisories` lists core and extension advisories with dates, and each advisory page reads with extract.

## enisa-euvd window (read by the planner: do not fetch the listings again)
Triage these lines like probe items: drill a record only when its product and mechanics can clear PD-11(b) (exploited, or pre-auth RCE on an exposed edge class with a public PoC and verified scanning, or mechanics that force the timeline, on a product the constituency runs), through the vendor advisory its record references. A CVE already in cves_seen is covered ground: `coverage_lookup.py check` before treating it as new.
critical (9.0+) published 2026-12-12T00:56 to 2026-12-13T03:56 UTC: 20 record(s), 20 with no CVE in cves_seen
  - ?: 4 records, max 9.9, products unnamed · CVE-2026-123146, CVE-2026-124957, CVE-2026-128884, CVE-2026-130877 · ref https://access.redhat.com/security/cve/CVE-2026-124957 (a vendor batch: read the vendor's own bulletin, not each record)
  - lxc: 4 records, max 9.4, lxc incus · CVE-2026-150681, CVE-2026-150682, CVE-2026-150683, CVE-2026-150684 · ref https://github.com/lxc/incus/security/advisories/GHSA-mmh3-jfjc-6vc2 (a vendor batch: read the vendor's own bulletin, not each record)
  - EUVD-2026-154717 CVE-2026-150458 10.0 · BlackVue K970X Plus 1.003 · published 2026-12-13T03:30 · ref https://vuldb.com/vuln/456781 · A security flaw has been discovered in BlackVue K970X Plus 1.003. Impacted is the function main of the file /res/System/
  - EUVD-2026-154659 CVE-2026-150457 9.3 · BlackVue DR590X-2CH 1.010 · published 2026-12-13T03:30 · ref https://vuldb.com/vuln/456780 · A vulnerability was identified in BlackVue DR590X-2CH 1.010. This issue affects some unknown processing of the file /mnt
  - EUVD-2026-154542 CVE-2026-150674 9.1 · better-auth 1.8.0-beta.0 <1.8.0-beta.5; better-auth 1.3.7 <1.7.16 · published 2026-12-12T14:16 · ref https://github.com/better-auth/better-auth/security/advisories/GHSA-2f9c-7xj7-gh55 · better-auth 1.3.7 before 1.7.16 and 1.8.0-beta.0 before 1.8.0-beta.5 contains an authentication bypass vulnerability in 
  - EUVD-2026-154541 CVE-2026-150675 9.1 · electron 1.8.0-beta.0 <1.8.0-beta.5; electron 1.5.0-beta.12 <1.7.16 · published 2026-12-12T14:16 · ref https://github.com/better-auth/better-auth/security/advisories/GHSA-9p5w-h4pr-fcrc · @better-auth/electron 1.5.0-beta.12 before 1.7.16 and 1.8.0-beta.0 before 1.8.0-beta.5 contains an authentication bypass
  - EUVD-2026-154585 CVE-2026-150428 9.4 · ADSLR HV MB4P 20261112 · published 2026-12-12T17:30 · ref https://vuldb.com/vuln/456705 · A vulnerability has been found in ADSLR HV MB4P up to 20261112. The affected element is an unknown function of the file 
  - EUVD-2026-154646 CVE-2026-150454 10.0 · NASA Core Flight System 7.0.2-rc2-oss · published 2026-12-13T03:30 · ref https://vuldb.com/vuln/456777 · A vulnerability has been found in NASA Core Flight System up to 7.0.2-rc2-oss. Affected by this issue is the function TO
  - EUVD-2025-211416 CVE-2025-8387 9.8 · PX-lab Zombify ≤1.7.5 · published 2026-12-12T08:27 · ref https://www.wordfence.com/threat-intel/vulnerabilities/id/76585f83-4581-4344-af17-18563e8f4b30?source=cve · The Zombify plugin for WordPress is vulnerable to arbitrary file uploads due to missing file type validation in the zf_c
  - EUVD-2026-154606 CVE-2026-132151 9.9 · Red Hat Cluster Observability Operator coo-1.5 · published 2026-12-12T18:12 · ref https://access.redhat.com/security/vulnerabilities/RHSB-2026-022 · A flaw was found in Cluster Observability Operator. An authenticated low-privileged user can configure customized observ
  - EUVD-2026-154529 CVE-2026-150421 10.0 · WAVLINK WL-WN570HA2 M_V260622; WAVLINK WL-WN570HA1-B M_V260622 · published 2026-12-12T14:00 · ref https://vuldb.com/vuln/456697 · A vulnerability was found in WAVLINK WL-WN570HA1-B and WL-WN570HA2 M_V260622. This impacts an unknown function of the fi
  - EUVD-2026-154604 CVE-2026-144982 9.1 · LinuxMint Mint 0.1.0 <1.12.0; LinuxMint Mint 1cb46db287279277c5e0fd1a66f1af6f759aca2e <d253f7a7b89881672c6a01fabc425393592e60c6 · published 2026-12-12T17:58 · ref https://github.com/elixir-mint/mint/security/advisories/GHSA-7hwx-r6jm-pwgw · Improper certificate validation vulnerability in elixir-mint mint allows a network attacker to impersonate any host to a
  - EUVD-2026-154581 CVE-2026-150703 9.4 · gitroomhq postiz-new-support-bot <3f45afd546dca5f12a8abb8d48cdd34a4d62bc52 · published 2026-12-12T17:24 · ref https://github.com/gitroomhq/postiz-new-support-bot · The Postiz support bot serves the Postiz community server on Discord. Its administrator commands, its web configuration 
  - EUVD-2026-154567 CVE-2026-150649 9.3 · letta-ai letta ≤0.16.8 · published 2026-12-12T14:16 · ref https://www.lasso.security/vulnerability-database/cve-2026-77936 · Letta through 0.16.8 contains an insecure default configuration in compose.yaml that exposes the letta_db PostgreSQL sup
exploited listing, updated in the window: 2 record(s)
  - EUVD-2026-139792 CVE-2026-140097 9.1 · vitejs · published 2026-11-30T22:25 · exploited since 2026-12-11 · ref https://github.com/vitejs/vite/security/advisories/GHSA-p4f5-76q4-ffq7 · Vite is a frontend tooling framework for JavaScript. From 4.0.0 until 6.4.6, 7.3.8, 8.1.7, 8.2.5, and 8.3.7 in Vite, and · in cves_seen since 2026-12-12
  - EUVD-2026-153468 CVE-2026-105519 8.1 · Microsoft · published 2026-12-10T19:17 · exploited since 2026-12-10 · ref https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-105519 · Improper resolution of path equivalence in Microsoft Internet Information Services allows an unauthorized attacker to ex · in cves_seen since 2026-12-11

# Revised advisories behind covered entries — 11 changed of 208 watched (0 seeded, 2 unreadable, 1 partial, 193 unchanged)

Each page below is cited by the named entry and changed since the fire named read it. The fresh read is in this run's cache: `fetch_source.py --run <run-id> --grep '<term>' cached <URL>` prints its matching passages without a download (for a page shown `read as` a twin, pass the twin URL). Triage each on its added lines first: return an `update-of:<entry-id>` item only when the change moves what a defender does (exploitation status or attribution, a fixed version or its date added or replaced, a product or version moved into or out of the affected list, severity, a workaround withdrawn), after checking the entry does not already carry it, and name the revision as the page prints it. A line marked `!` is the publisher's own revision note about affected products or fixes: it is never churn until you have checked every product and version it names against the entry's wording. Navigation, styling and re-dated boilerplate are dropped. Removed lines are counted, never stored (a snapshot keeps line hashes only, so no file holds the old text): compare the added lines with the entry's own wording, and `--grep` the cached page for the rest (`fetch_source.py --run <run-id> --grep '<regex>' cached <URL>`). Record the outcome in one source_ledger row `{ id: revision-watch, attempted: true, in_horizon_items: <changed>, returned: <items>, note: "<host>: <one-word reason>; …" }`.

## https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-139792
entries 2026-12-12/cve-2026-140097-vite-dev-server-request-injection-reads · +2/−2 lines since 2026-12-12T0356Z-intel (2026-12-12)
  + Assigner: GitHub_M. Published Nov 30, 2026, 10:25:25 PM, updated Dec 12, 2026, 4:55:16 AM.
  + EPSS: 4.62. Exploited since Dec 11, 2026, 12:00:00 AM.

## https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-141890
entries 2026-12-02/jetbrains-teamcity-on-premises-cve-2026-136858 · +1/−1 lines since 2026-12-12T0356Z-intel (2026-12-12)
  + EPSS: 10.79. Exploited since Dec 10, 2026, 12:00:00 AM.

## https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-151540
entries 2026-12-10/cve-2026-145717-f5-big-ip-apm-unauthenticated-code-execution · +1/−1 lines since 2026-12-12T0356Z-intel (2026-12-12)
  + EPSS: 12.46. Exploited since Dec 5, 2024, 12:00:00 AM.

## https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-151655
entries 2026-12-10/cve-2026-131530-cisco-secure-email-gateway-unauthenticated · +1/−1 lines since 2026-12-12T0356Z-intel (2026-12-12)
  + EPSS: 9.97. Exploited since Dec 9, 2026, 12:00:00 AM.

## https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-152089
entries 2026-12-10/cve-2026-147577-fortinet-fortimanager-and-fortianalyzer · +1/−1 lines since 2026-12-12T0356Z-intel (2026-12-12)
  + EPSS: 4.0. Exploited since Dec 9, 2026, 12:00:00 AM.

## https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-153848
entries 2026-12-12/cve-2026-141170-magnolia-cms-unauthenticated-template · +1/−1 lines since 2026-12-12T0356Z-intel (2026-12-12)
  + EPSS: 1.46. Exploited since Dec 11, 2026, 12:00:00 AM.

## https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-38034
entries 2026-12-10/cve-2026-52910-linux-kernel-bpf-socket-reuseport-use-after · +1/−1 lines since 2026-12-12T0356Z-intel (2026-12-12)
  + EPSS: 0.67. Exploited since Dec 9, 2026, 12:00:00 AM.

## https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-105519 (read as https://api.msrc.microsoft.com/sug/v2.0/en-US/vulnerability/CVE-2026-105519)
entries 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw · +6/−2 lines since 2026-12-12T0356Z-intel (2026-12-12)
  + "description": "<p><strong>According to the CVSS metric, the attack complexity is high (AC:H). What does that mean for this vulnerability?</strong></p>\n<p>Successful exploitation requires an affected application to use 
  + "latestRevisionDate": "2026-12-12T08:00:00-08:00",
  + "description": "<p>Updated FAQ information. This is an informational change only.</p>\n",
  + "revisionDate": "2026-12-12T08:00:00-08:00",
  + "unformattedDescription": "Updated FAQ information. This is an informational change only.",
  + "version": 2.1

## https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-145859
entries 2026-12-02/shibboleth-sp-opensaml-c-critical-forged-session-flaw-in-the · +1/−1 lines since 2026-12-11T0355Z-intel (2026-12-11) · no signal words
  + EPSS: 0.54.

## https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-152097
entries 2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path · +1/−1 lines since 2026-12-12T0356Z-intel (2026-12-12) · no signal words
  + EPSS: 2.27.

## https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-152105
entries 2026-12-10/cve-2026-147577-fortinet-fortimanager-and-fortianalyzer · +1/−1 lines since 2026-12-12T0356Z-intel (2026-12-12) · no signal words
  + EPSS: 1.81.

Gone (HTTP 404 or 410: the publisher removed or moved the page, a dead citation the quality audit repoints, so open one only when its entry's fix or exploitation status rests on it alone): https://watchtowr.com/intelligence/php-cve-2026-115560-faq/ (2026-11-20/php-8-5-13-release-fpm-request-smuggling-session-flaws)

Unreadable this fire (the snapshot keeps the last good read; open one by hand only when its entry's exploitation or fix status rests on it): https://security-advisory.acronis.com/advisories/SEC-12645 (script shell)

Re-rendered (almost no line matches the last read: a new layout or reader, re-seeded, not compared; open one by hand only when its entry's fix or exploitation status rests on it): https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/dsa-2023-08-01/ (2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack)

1 GitHub advisories came back without the API record their snapshot carries: not compared this fire, their last full snapshots stand. Nothing to open.

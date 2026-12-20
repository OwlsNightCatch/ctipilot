# Your mission (S1)

Which vulnerabilities entered *confirmed* in-the-wild exploitation in-window? Which new flaws carry the imminent-exploitation profile (pre-auth RCE on an exposed edge class plus a public PoC plus verified scanning, or mechanics that force the timeline)? A flaw the regular patch cycle handles is a one-line drop. For every scheduled multi-product release in the window (Patch Tuesday, Oracle, SAP, Adobe, Fortinet, Ivanti, Cisco bundles, a CERT's multi-product bundle), which CVEs are exploited, publicly disclosed, or pre-auth network-reachable at CVSS ≥ 9.0? Each returns as an item or with a one-line drop reason, read from the vendor's own structured table (risk matrix, CSAF, update guide: for Microsoft one `msrc triage <YYYY-Mon>` prints every row at this bar, v4.115, and for Oracle one `oracle triage <YYYY-Mon>`, v4.117). Did a vendor or CERT revise an advisory a recent entry cites, or one behind an entry that still marks a CVE no-patch (replaced hotfix, new exploitation status, incomplete fix)? The revision watch at the end of your slice answers it mechanically: every cited advisory that changed since an earlier fire read it, with the lines the publisher added. Each one that moves what a defender does is an `update-of` item. Watchlisted products (the definition's § Organization watchlist duties). Shape: exploitation ground truth first (KEV, EUVD), then advisories and exploit research. Every candidate CVE pivots to the vendor advisory for component, prerequisites, affected and fixed versions, exploitation status with the named cluster, and passages.

# Slice S1 — 26 records (window 26 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row). An item marked `[covered? <term> → <entry>]` names a story that in-window entry carries (its parenthesis: whether the entry cites this publisher, and whether the item is dated after the entry's last update, v4.122): open it only when its title promises a development the entry lacks, which an uncited publisher or a later date makes likely (`coverage_lookup.py check` prints the entry), and when the term is a false match, triage it as new. A mark reading `<CVE> (older entry)` names an entry outside the coverage window that carries the CVE: news on it is most likely a development, an update record on that entry when it clears PD-11.

## advisories-ncsc-nl — NCSC-NL — Security Advisories [essential/active, essential, lookback 26 h, rss, rel A]
url https://advisories.ncsc.nl/rss/advisories
probe: new, 1 unseen in-window item(s)
  - 2026-12-19 NCSC-2026-0594 [1.00] [H/H] Kwetsbaarheden verholpen in Mitel MiCollab <https://advisories.ncsc.nl/advisory?id=NCSC-2026-0594> [covered? mitel micollab → 2026-12-04/mitel-misa-2026-0015-micollab-and-mivb-svi-vulnerabilities (publisher not cited, dated after its last update); mitel micollab → 2026-11-18/mitel-micollab-misa-2026-0012-awv-unauth-command-injection (publisher cited, dated after its last update)]
notes …orking read. | 2026-12-05 v4.67: `extract https://advisories.ncsc.nl/advisory?id=<id>` reads the advisory through its CSAF and caches it under that URL; `ncsc-nl csaf <id>` caches the same text there.

## anssi-fr — ANSSI / CERT-FR [essential/active, essential, lookback 26 h, api, rel A]
url https://www.cert.ssi.gouv.fr/ · feed https://www.cert.ssi.gouv.fr/feed/
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-18

## bsi-de — BSI Germany — CERT-Bund WID [essential/active, essential, lookback 26 h, rss, rel A]
url https://wid.cert-bund.de/content/public/securityAdvisory/rss · recipe `bsi-rss --hours 48 --feed`, probed as `bsi-rss --hours 48 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-18

## cert-eu — CERT-EU [essential/active, essential, lookback 26 h, api, rel A]
url https://cert.europa.eu/publications/security-advisories · feed https://cert.europa.eu/publications/security-advisories-rss
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-17

## cert-pl — CERT Polska / NASK [essential/active, essential, lookback 26 h, rss, rel A]
url https://cert.pl/en/news/ · feed https://cert.pl/en/rss.xml
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-18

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
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-18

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
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-19

## mysites-guru — mySites.guru (Joomla/WordPress fleet security) [standard/active, new, lookback 26 h, rss, rel B]
url https://mysites.guru/blog/ · feed https://mysites.guru/rss.xml
probe: new, 2 unseen in-window item(s)
  - 2026-12-19 Kunena 6.4.20 Stops Guests Editing and Deleting Forum Posts, but an Attachment Flaw Is Open in Every Release <https://mysites.guru/blog/kunena-6-4-20-security-release/>
  - 2026-12-19 mySites.guru Now Backs Up Sites With Eight Different Backup Plugins <https://mysites.guru/blog/eight-backup-plugins/>
notes …udits (2026-07-26, 08-02, 08-24) recovered a miss from this stream. `https://mysites.guru/rss.xml` returns HTTP 200 with dated items over direct transport (verified 2026-08-24). Do NOT re-pin to jina.

## safedep — SafeDep (open-source supply-chain research) [standard/active, new, lookback 26 h, rss, rel B]
url https://safedep.io/blog · feed https://safedep.io/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-19 Fork Pull Requests Stole Gemini CLI's API Key and Ran Code in Supabase, MUI and Six More <https://safedep.io/blog/fork-pull-request-secret-theft-gemini-cli-supabase>
notes … `extract` reads each post. Candidate: promote to active after 3 contributing runs. | 2026-10-30 (2026-10-30T0255Z-intel): promoted to active, cited by published entries from at least 3 distinct runs.

## picus-security-blog — Picus Security Blog [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.picussecurity.com/resource/blog · recipe `sitemap https://www.picussecurity.com/sitemap.xml --prefix https://www.picussecurity.com/resource/blog/`
probe: new, 1 unseen in-window item(s) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-19 comparing autonomous pentesting tools six criteria that actually matter <https://www.picussecurity.com/resource/blog/comparing-autonomous-pentesting-tools-six-criteria-that-actually-matter>
notes …urce` lists the posts. | 2026-12-02 (platform review, v4.40): health_cmd is a sitemap scoped to the publication path, so plan_sweep probes this feedless source and source_health reads the same listing

## euvd-exploited-vendor-watch — ENISA EUVD vendor watch (exploited edge, file-transfer, remote-access, webmail, print, identity, collaboration and AI-serving products without a feed) [standard/active, new, lookback 26 h, api, rel A]
url https://euvd.enisa.europa.eu/search · recipe `enisa-euvd vendor Progress Software SolarWinds Roundcube Fortra Juniper Networks Barracuda Networks BeyondTrust Commvault Cleo CrushFTP Gladinet SimpleHelp RARLAB CyberArk Nextcloud Moodle Jenkins PaperCut Ubiquiti SmarterTools geoserver Ping Identity Omnissa ownCloud ONLYOFFICE TrueConf Sangoma FreePBX Hikvision Ahsay Kentico BerriAI langflow --days 7 --feed`, probed as `enisa-euvd vendor Progress Software SolarWinds Roundcube Fortra Juniper Networks Barracuda Networks BeyondTrust Commvault Cleo CrushFTP Gladinet SimpleHelp RARLAB CyberArk Nextcloud Moodle Jenkins PaperCut Ubiquiti SmarterTools geoserver Ping Identity Omnissa ownCloud ONLYOFFICE TrueConf Sangoma FreePBX Hikvision Ahsay Kentico BerriAI langflow --days 7 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 1 unseen in-window item(s)
  - 2026-12-19 berriai: berriai LiteLLM · 1 CVE(s) CVE-2026-156181 · max 8.7 <https://github.com/BerriAI/litellm/security/advisories/GHSA-mr5r-2ffj-28wp>
notes …ne-security-advisories), so the earlier remark that Zoho is covered through manageengine-metal no longer holds. Thirty-three vendors read in 14 s and listed 15 advisories for the 7 days to 2026-12-07.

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

## samba-security — Samba Team security advisories (samba.org/samba/security) [standard/candidate, rotation, lookback 29 h, bridge, rel A]
url https://www.samba.org/samba/security/
notes …Added 2026-12-19T0355Z-intel: primary for Samba security releases; the 2026-12-17 set fixed a pre-auth AD DC LDAP heap overflow (CVE-2026-135113). Reads with extract.

## vulncheck-advisories — VulnCheck advisories (CNA) [standard/active, rotation, lookback 29 h, bridge, rel B]
url https://www.vulncheck.com/advisories
notes …Added 2026-12-19T0355Z-intel: CNA records for open-source products that vendors publish only as GitHub commits (Nextcloud 2FA bypass CVE-2026-155682 in this fire). Reads with extract. | 2026-12-19 (2026-12-19T0355Z-intel): promoted candidate to active, cited by published entries from 22 distinct runs (latest 2026-12-10T0355Z-intel; sources.promotion_due)

## enisa-euvd window (read by the planner: do not fetch the listings again)
Triage these lines like probe items: drill a record only when its product and mechanics can clear PD-11(b) (exploited, or pre-auth RCE on an exposed edge class with a public PoC and verified scanning, or mechanics that force the timeline, on a product the constituency runs), through the vendor advisory its record references. A CVE already in cves_seen is covered ground: `coverage_lookup.py check` before treating it as new.
critical (9.0+) published 2026-12-19T00:55 to 2026-12-20T03:55 UTC: 15 record(s), 15 with no CVE in cves_seen, 1 of them already triaged by an earlier fire
  - EUVD-2026-161798 CVE-2026-156043 9.3 · WWBN AVideo <29.11.0 · published 2026-12-19T15:22 · ref https://github.com/WWBN/AVideo/security/advisories/GHSA-xmc9-vj2h-rhhm · AVideo before 29.11.0 contains a cross-site scripting vulnerability where socket-callback escaping sanitizers fail to ha
  - EUVD-2026-161797 CVE-2026-156044 9.3 · WWBN AVideo <29.11.0 · published 2026-12-19T15:22 · ref https://github.com/WWBN/AVideo/security/advisories/GHSA-6hmv-7wwx-cgch · AVideo before 29.11.0 contains a cross-site scripting vulnerability where anonymous socket clients relay forged socketLi
  - EUVD-2026-161787 CVE-2026-156054 9.3 · WWBN AVideo <29.11.0 · published 2026-12-19T15:22 · ref https://github.com/WWBN/AVideo/security/advisories/GHSA-g7xq-rcwq-267r · WWBN AVideo before 29.11.0 contains a stored cross-site scripting vulnerability in the Live plugin restream-logs admin v
  - EUVD-2026-161982 CVE-2026-156125 9.3 · Grokability, Inc. snipe-it <8.8.1 · published 2026-12-19T15:21 · ref https://github.com/grokability/snipe-it/security/advisories/GHSA-hr9m-63rg-9v85 · Grokability Snipe-IT before 8.8.1 contains an authentication bypass vulnerability in LoginController::loginViaRemoteUser
  - EUVD-2026-161964 CVE-2026-156144 9.3 · Grokability, Inc. snipe-it <8.8.1 · published 2026-12-19T15:20 · ref https://github.com/grokability/snipe-it/security/advisories/GHSA-m5cw-xqr3-8f8x · Snipe-IT before 8.8.1 contains a CSS sanitizer bypass vulnerability in show_custom_css() that allows authenticated super
  - EUVD-2026-161824 CVE-2026-91974 9.3 · vatesfr xen-orchestra <0.53.0 · published 2026-12-19T15:22 · ref https://github.com/vatesfr/xen-orchestra/security/advisories/GHSA-49m6-wr7w-2vch · xoa-updater before 0.53.0, the Xen Orchestra Appliance update service, lacks authentication on the /api/updater WebSocke
  - EUVD-2026-161822 CVE-2026-91976 9.2 · vatesfr xen-orchestra <0.10.14 · published 2026-12-19T15:22 · ref https://github.com/vatesfr/xen-orchestra/security/advisories/GHSA-639q-f4mp-w69f · Xen Orchestra xo-server-auth-ldap before 0.10.14 contains an authentication bypass vulnerability that allows remote atta
  - EUVD-2026-162019 CVE-2026-152407 9.3 · 8theme XStore <9.7.12 · published 2026-12-19T18:14 · ref https://patchstack.com/database/wordpress/theme/xstore/vulnerability/wordpress-xstore-theme-9-7-12-sql-injection-vulnerability?_s_id=cve · Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') vulnerability in 8theme.com XStore 
  - EUVD-2026-162002 CVE-2026-155441 9.9 · MIT krb5 1.22.4 · published 2026-12-19T16:48 · ref https://web.mit.edu/kerberos/ · In MIT krb5 (aka Kerberos 5) 1.22.4, an authenticated attacker can cause kadmind to free an invalid pointer during a pas
  - EUVD-2026-161947 CVE-2026-156161 9.2 · coder <2.29.30; coder 2.30.0 <2.34.22; coder 2.35.0 <2.37.15 · published 2026-12-19T15:20 · ref https://github.com/coder/coder/security/advisories/GHSA-x9fv-q3m2-9q9h · Coder before 2.29.30, 2.30.0 before 2.34.22, 2.35.0 before 2.37.15, 2.38.0 before 2.38.11, and 2.39.0 before 2.39.5 cont
  - EUVD-2026-161708 CVE-2026-156015 9.3 · ellite Wallos <5.11.3 · published 2026-12-19T13:11 · ref https://github.com/ellite/Wallos/security/advisories/GHSA-845c-f6h3-w5mp · Wallos before 5.11.3 contains an information disclosure vulnerability that allows unauthenticated attackers to download 
  - EUVD-2026-161995 CVE-2026-156111 9.2 · http4k 6.58.0.0 <6.65.0.0-ee · published 2026-12-19T15:21 · ref https://github.com/http4k/http4k/security/advisories/GHSA-96pg-gr7h-87hj · http4k-format-fory from 6.58.0.0 before 6.65.0.0-ee contains an insecure deserialization vulnerability because its stand
  - EUVD-2026-161997 CVE-2026-156109 9.0 · open source OpenTofu 1.13.0 <1.13.11; open source OpenTofu <1.12.13 · published 2026-12-19T15:21 · ref https://github.com/opentofu/opentofu/security/advisories/GHSA-fcgm-g35j-h6rw · OpenTofu before 1.12.13 and 1.13.0 before 1.13.11 does not enforce the configured bastion_host_key in its SSH communicat
  - EUVD-2026-161762 CVE-2026-156080 9.3 · siyuan-note SiYuan <3.9.0 · published 2026-12-19T15:21 · ref https://github.com/siyuan-note/siyuan/security/advisories/GHSA-9h6r-ff98-36hr · SiYuan before 3.9.0 contains a stored cross-site scripting vulnerability that allows attackers to inject HTML through nu
  - triaged and dropped by 2026-12-19T0355Z-intel (1, not covered since): CVE-2026-155756 (ConnectWise R1Soft Server Backup Manager; Continuity Backup). Re-open one only on a new fact (exploitation, a vendor advisory, a PoC).
exploited listing, updated in the window: 8 record(s)
  - EUVD-2026-159863 CVE-2026-152070 8.8 · Acronis · published 2026-12-17T14:59 · exploited since 2026-12-18 · ref https://security-advisory.acronis.com/advisories/SEC-12765 · Local privilege escalation due to improper authorization in system log collection. The following products are affected:  · in cves_seen since 2026-12-19
  - EUVD-2026-161143 CVE-2026-155117 7.8 · Mitel · published 2026-12-18T15:11 · exploited since 2026-12-02 · ref https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015 · A vulnerability in the NuPoint Unified Messaging (NPM) component of Mitel MiCollab through 10.3 (10.3.0.18) could allow  · in cves_seen since 2026-12-18
  - EUVD-2026-161176 CVE-2026-155112 8.8 · Mitel · published 2026-12-18T15:21 · exploited since 2026-12-02 · ref https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015 · A command injection vulnerability in the Audio, Web and Video Conferencing (AWV) component of Mitel MiCollab through 10. · in cves_seen since 2026-12-18
  - EUVD-2026-161178 CVE-2026-155111 8.1 · Mitel · published 2026-12-18T15:23 · exploited since 2026-12-02 · ref https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015 · A vulnerability in the Audio, Web and Video Conferencing (AWV) component of Mitel MiCollab through 10.3 (10.3.0.18) coul · in cves_seen since 2026-12-18
  - EUVD-2026-159858 CVE-2026-152079 8.8 · Acronis · published 2026-12-17T14:56 · exploited since 2026-12-18 · ref https://security-advisory.acronis.com/advisories/SEC-12778 · Local privilege escalation due to OS command injection vulnerability. The following products are affected: Acronis Backu · in cves_seen since 2026-12-19
  - EUVD-2026-161131 CVE-2026-146868 9.9 · Mitel · published 2026-12-18T15:00 · exploited since 2026-12-02 · ref https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015 · An arbitrary file upload vulnerability in the MiCollab Client Service component of Mitel MiCollab and MiVoice Business S · in cves_seen since 2026-12-18
  - EUVD-2026-161184 CVE-2026-146879 6.5 · Mitel · published 2026-12-18T15:34 · exploited since 2026-12-02 · ref https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015 · A use of hard-coded credentials vulnerability in the Audio, Web and Video Conferencing (AWV) component of Mitel MiCollab · in cves_seen since 2026-12-18
  - EUVD-2026-161181 CVE-2026-146859 7.2 · Mitel · published 2026-12-18T15:29 · exploited since 2026-12-02 · ref https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015 · A command injection vulnerability in the Audio, Web, and Video Conferencing (AWV) component of Mitel MiCollab through 10 · in cves_seen since 2026-12-18

# Revised advisories behind covered entries — 11 changed of 300 watched (6 seeded, 0 unreadable, 1 gone, 282 unchanged)

Each page below is cited by the named entry and changed since the fire named read it. The fresh read is in this run's cache: `fetch_source.py --run <run-id> --grep '<term>' cached <URL>` prints its matching passages without a download (for a page shown `read as` a twin, pass the twin URL). Triage each on its added lines first: return an `update-of:<entry-id>` item only when the change moves what a defender does (exploitation status or attribution, a fixed version or its date added or replaced, a product or version moved into or out of the affected list, severity, a workaround withdrawn), after checking the entry does not already carry it, and name the revision as the page prints it. A line marked `!` is the publisher's own revision note, a dated note saying what the revision added or a row moving products or fixes: a clause resting on what it added names that revision and its date, and it is never churn until you have checked every product and version it names against the entry's wording. Navigation, styling and re-dated boilerplate are dropped. Removed lines are counted, never stored (a snapshot keeps line hashes only, so no file holds the old text): compare the added lines with the entry's own wording, and `--grep` the cached page for the rest (`fetch_source.py --run <run-id> --grep '<regex>' cached <URL>`). Record the outcome in one source_ledger row `{ id: revision-watch, attempted: true, in_horizon_items: <changed>, returned: <items>, note: "<host>: <one-word reason>; …" }`.

## https://access.redhat.com/security/cve/CVE-2026-127227
entries 2026-12-19/cve-2026-127227-red-hat-keycloak-external-identity-brokering · +16/−32 lines since 2026-12-19T0355Z-intel (2026-12-19)
  + # CVE-2026-127227 (Red Hat): keycloak: Account takeover via reusable post-broker login completion state in identity brokering
  + Red Hat severity: Critical · CVSS 3 9.6 (CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:C/C:H/I:H/A:N) · CWE-841
  + ## Fixed releases
  + | Product | Advisory | Release date | Fixed packages |
  + Public date: 2026-12-15T14:30:00Z
  + Bugzilla: https://bugzilla.redhat.com/show_bug.cgi?id=2572646
  + | Red Hat build of Keycloak 26.4 | RHSA-2026:115616 | 2026-12-15 | rhbk/keycloak-operator-bundle:26.4.19-2, rhbk/keycloak-rhel9:26.4-33, rhbk/keycloak-rhel9-operator:26.4-34 |
  + | Red Hat build of Keycloak 26.4.19 | RHSA-2026:115617 | 2026-12-15 | keycloak-services, rhbk/keycloak-rhel9 |
  + … 8 more added lines (read the cached page)

## https://access.redhat.com/security/cve/cve-2026-110697
entries 2026-11-14/red-hat-quay-signing-key-takeover-cve-2026-123710 · +17/−44 lines since 2026-12-07T0356Z-intel (2026-12-07)
  + # CVE-2026-110697 (Red Hat): quay: quay: SQL LIKE wildcard injection in robot listing leaks cross-tenant robot tokens
  + Red Hat severity: Critical · CVSS 3 9.9 (CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:C/C:H/I:H/A:H) · CWE-89
  + ## Fixed releases
  + | Product | Advisory | Release date | Fixed packages |
  + Public date: 2026-11-11T14:00:00Z
  + Bugzilla: https://bugzilla.redhat.com/show_bug.cgi?id=2552237
  + | mirror registry for Red Hat OpenShift 2.0 | RHSA-2026:100818 | 2026-11-20 | openshift/mirror-registry-rhel8:1795202873 |
  + | Red Hat Quay 3.10 | RHSA-2026:99025 | 2026-11-11 | quay/quay-rhel8:1793993674 |
  + … 9 more added lines (read the cached page)

## https://access.redhat.com/security/cve/cve-2026-123710
entries 2026-11-14/red-hat-quay-signing-key-takeover-cve-2026-123710 · +18/−33 lines since 2026-12-07T0356Z-intel (2026-12-07)
  + # CVE-2026-123710 (Red Hat): quay: Red Hat Quay: unauthenticated registry signing-key takeover via service key rotation
  + Red Hat severity: Critical · CVSS 3 9.8 (CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H) · CWE-1287
  + Restrict access to the /keys endpoint at the proxy or load balancer so only trusted internal components can reach it. Review audit logs for service_key_rotate and service_key_delete events with a null expiration_date, an
  + ## Fixed releases
  + | Product | Advisory | Release date | Fixed packages |
  + Public date: 2026-11-11T14:00:00Z
  + Bugzilla: https://bugzilla.redhat.com/show_bug.cgi?id=2568072
  + | mirror registry for Red Hat OpenShift 2.0 | RHSA-2026:100818 | 2026-11-20 | openshift/mirror-registry-rhel8:1795202873 |
  + … 10 more added lines (read the cached page)

## https://access.redhat.com/security/cve/cve-2026-99362
entries 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root · +81/−42 lines since 2026-12-02T1823Z-intel (2026-12-02)
  + | Red Hat Enterprise Linux 10.0 Extended Update Support | RHSA-2026:104032 | 2026-11-27 | kernel-0:6.12.0-55.121.1.el10_0 |
  + | Red Hat Enterprise Linux 10.2 Extended Update Support | RHSA-2026:104044 | 2026-11-27 | kernel-0:6.12.0-211.78.1.el10_2 |
  + | Red Hat Enterprise Linux 10.2 Extended Update Support | RHSA-2026:115082 | 2026-12-15 | kpatch-patch |
  + | Red Hat Enterprise Linux 8.4 Advanced Mission Critical Update Support | RHSA-2026:104853 | 2026-11-30 | kernel-0:4.18.0-305.222.1.el8_4 |
  + | Red Hat Enterprise Linux 8.6 Advanced Mission Critical Update Support | RHSA-2026:104030 | 2026-11-27 | kernel-0:4.18.0-372.230.1.el8_6 |
  + | Red Hat Enterprise Linux 8.8 Telecommunications Update Service | RHSA-2026:104958 | 2026-11-30 | kernel-0:4.18.0-477.182.1.el8_8 |
  ! | Red Hat Enterprise Linux 9.6 Extended Update Support | RHSA-2026:104959 | 2026-11-30 | kernel-0:5.14.0-570.161.1.el9_6, kernel-0:5.14.0-570.161.1.el9_6, kernel-0:5.14.0-570.161.1.el9_6 |
  + | Red Hat Enterprise Linux 9.6 Extended Update Support | RHSA-2026:112666 | 2026-12-15 | kpatch-patch |
  + … 73 more added lines (read the cached page)

## https://hol.org/blog/cve-2026-126124-ivanti-itsm-rce
entries 2026-12-13/cve-2026-126124-ivanti-it-service-management-unauthenticated · +1/−1 lines since 2026-12-19T0355Z-intel (2026-12-19)
  + date_modified: "2026-12-20" # JSON-LD dateModified

## https://previdian.com/CVE-2026-145705
entries 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · +14/−14 lines since 2026-12-19T0355Z-intel (2026-12-19)
  + Updated 20 Dec 2026
  + CVE-2026-145705 exploitation attempts over the last 12 days
  + Yes. Previdian sensors have observed 78 exploitation attempts, 11 unique attacker IPs, and 9 countries targeting CVE-2026-145705. First observed Dec 10, 2026; last observed Dec 19, 2026. Listed in CISA KEV. Also reported
  + 78
  + 11
  + 9
  + CH · CN · DE · FI · IN · KN · KR · SG · US
  + 20 Dec
  + … 6 more added lines (read the cached page)

## https://raw.githubusercontent.com/cisagov/vulnrichment/develop/2026/107xxx/CVE-2026-107105.json
entries 2026-12-16/trellix-hx-console-10-0-5-three-unauthenticated-critical · +9/−9 lines since 2026-12-16T0355Z-intel (2026-12-16)
  + "vectorString": "CVSS:4.0/AV:N/AC:L/AT:N/PR:N/UI:N/VC:L/VI:H/VA:N/SC:N/SI:H/SA:N",
  + "dateUpdated": "2026-12-14T19:31:07.098Z",
  + "vulnerabilityResponseEffort": "NOT\_DEFINED"
  + ",
  + "base64": false
  + "type": "CWE",
  + "description": "CWE-288 Authentication bypass using an alternate path or channel"
  + "assignerShortName": "trellix"
  + … 1 more added lines (read the cached page)

## https://security-tracker.debian.org/tracker/CVE-2026-99362
entries 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root · +2/−1 lines since 2026-12-18T0355Z-intel (2026-12-18)
  + | | forky | 7.3.9-1 | fixed |
  + | | sid | 7.3.10-1 | fixed |

## https://ubuntu.com/security/CVE-2026-99362
entries 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root · +23/−1 lines since 2026-12-18T0355Z-intel (2026-12-18)
  + Last updated 19 December 2026
  + | | 24.04 LTS noble | Ignored superseded by linux-hwe-6.17, was needs-triage |
  + | | 24.04 LTS noble | Ignored superseded by linux-aws-6.17, was needs-triage |
  + | | 24.04 LTS noble | Ignored superseded by linux-aws-7.0, was needs-triage |
  + | | 24.04 LTS noble | Ignored superseded by linux-azure-6.17, was needs-triage |
  + | | 24.04 LTS noble | Ignored superseded by linux-azure-7.0, was needs-triage |
  + | | 24.04 LTS noble | Ignored superseded by linux-azure-fde-6.17, was needs-triage |
  + | | 24.04 LTS noble | Ignored superseded by linux-azure-fde-7.0, was needs-triage |
  + … 15 more added lines (read the cached page)

## https://raw.githubusercontent.com/cisagov/vulnrichment/develop/2026/107xxx/CVE-2026-107101.json
entries 2026-12-16/trellix-hx-console-10-0-5-three-unauthenticated-critical · +0/−1 lines since 2026-12-16T0355Z-intel (2026-12-16) · no signal words

## https://raw.githubusercontent.com/cisagov/vulnrichment/develop/2026/13xxx/CVE-2026-13403.json
entries 2026-12-16/trellix-hx-console-10-0-5-three-unauthenticated-critical · +0/−1 lines since 2026-12-16T0355Z-intel (2026-12-16) · no signal words

Gone (HTTP 404 or 410: the publisher removed or moved the page, a dead citation the quality audit repoints, so open one only when its entry's fix or exploitation status rests on it alone): https://watchtowr.com/intelligence/php-cve-2026-115560-faq/ (2026-11-20/php-8-5-13-release-fpm-request-smuggling-session-flaws)

# Your mission (S3)

Which primary technical research in-window changes how a defender reasons about a technique class? Which malware analyses carry detection-relevant behavior? Which new clusters or attribution shifts came from telemetry-holding labs? Did a periodic or annual report land (flag `ANNUAL REPORT — {name}`)? What did the English press report in-window about the names in the organization's threat model (the threat watch closing `slice.S3.md`, where a date beside a name is its lookback), and does any line add a victim, vector, capability, authority statement or attribution the entry lacks? Shape: lab write-ups read in full (never the digest), original investigative reporting. A repackaging of another lab's finding is a lead to that lab.

# Slice S3 — 16 records (window 26 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row). An item marked `[covered? <term> → <entry>]` names a story that in-window entry carries (its parenthesis: whether the entry cites this publisher, and whether the item is dated after the entry's last update, v4.122): open it only when its title promises a development the entry lacks, which an uncited publisher or a later date makes likely (`coverage_lookup.py check` prints the entry), and when the term is a false match, triage it as new. A mark reading `<CVE> (older entry)` names an entry outside the coverage window that carries the CVE: news on it is most likely a development, an update record on that entry when it clears PD-11.

## csa-labs — Cloud Security Alliance — Lab Space (Research Notes) [standard/active, new, lookback 26 h, bridge, rel C]
url https://labs.cloudsecurityalliance.org/research/ · recipe `sitemap https://labs.cloudsecurityalliance.org/news-sitemap.xml --prefix https://labs.cloudsecurityalliance.org/research/`
probe: new, 8 unseen in-window item(s)
  - 2026-12-26 Frontier Ready Daily - 26 December 2026 <https://labs.cloudsecurityalliance.org/research/frontier-ready-daily-20261226/>
  - 2026-12-26 CISO Daily Briefing - 2026-12-26 <https://labs.cloudsecurityalliance.org/research/alt-ciso-briefing-2026-12-26/>
  - 2026-12-26 CISO Daily Briefing - 2026-12-26 <https://labs.cloudsecurityalliance.org/research/ciso-daily-briefing-20261226/>
  - 2026-12-26 When the Help Desk Goes Dark: ITSM Concentration After Ivanti <https://labs.cloudsecurityalliance.org/research/csa-research-note-saas-itsm-concentration-ivanti-suspension/>
  - 2026-12-26 EU Agencies Warn of Elevated Threat: What NIS2 Entities Should Do <https://labs.cloudsecurityalliance.org/research/csa-research-note-enisa-csirts-europol-joint-statement-20261/>
  - 2026-12-26 PaperCut Again: AI Exploit Chains and the Offline-Until-Patched Decision <https://labs.cloudsecurityalliance.org/research/csa-research-note-papercut-second-ai-exploit-wave-20261226-c/> [covered? papercut → 2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing (publisher not cited, dated after its last update)]
  - 2026-12-26 PartyLine: Shared Payment Forms as a Client-Side Blast Radius <https://labs.cloudsecurityalliance.org/research/csa-research-note-partyline-shared-checkout-skimming-2026122/>
  - 2026-12-26 A Year in the Scheduler: The Debian anacron Backdoor <https://labs.cloudsecurityalliance.org/research/csa-research-note-debian-anacron-backdoor-20261226-csa-style/> [covered? debian → 2026-12-25/cve-2026-159651-backdoor-in-debian-anacron-since-december (publisher not cited, dated after its last update)]
notes …e health check reads it inside the container (extract+direct), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## hackernews — The Hacker News [standard/active, new, lookback 26 h, rss, rel C]
url https://feeds.feedburner.com/TheHackersNews · feed https://feeds.feedburner.com/TheHackersNews
probe: new, 2 unseen in-window item(s)
  - 2026-12-26 Nexi Breach Exposes Card Data From About 42,000 Transactions, Including Some CVVs <https://thehackernews.com/2026/12/nexi-breach-exposes-card-data-from.html>
  - 2026-12-26 WebRTC Skimmer May Have Stolen 32,000+ Supré Customers’ Credit Card Data <https://thehackernews.com/2026/12/webrtc-skimmer-may-have-stolen-32000.html>
notes …pped at 50 items (about 3.5 days), shorter than a 148 h lookback; supplement with `url https://thehackernews.com/2026/10/` (monthly archive, not strictly newest-first) and read each post with extract.

## malware-news — malware.news [standard/active, new, lookback 26 h, rss, rel C]
url https://malware.news · feed https://malware.news/latest.rss
probe: new, 30 unseen in-window item(s) · the feed reaches back only to 2026-12-26T10:10Z: read the listing for what the source published between the lookback start and then
  - 2026-12-27 Vantacore Strikes Russian Firm Comandor in Ransomware Attack <https://malware.news/t/vantacore-strikes-russian-firm-comandor-in-ransomware-attack/128721>
  - 2026-12-27 VantaCore Strikes Russian Energy Firm Sngp.com <https://malware.news/t/vantacore-strikes-russian-energy-firm-sngp-com/128720>
  - 2026-12-27 Vantacore Targets Russian Firm Sintek-NN <https://malware.news/t/vantacore-targets-russian-firm-sintek-nn/128719>
  - 2026-12-27 Osiris2026 Targets Dosher Memorial Hospital in Ransomware Attack <https://malware.news/t/osiris2026-targets-dosher-memorial-hospital-in-ransomware-attack/128718>
  - 2026-12-27 Redwire Targets Blue Cross Blue Shield of North Dakota <https://malware.news/t/redwire-targets-blue-cross-blue-shield-of-north-dakota/128717>
  - 2026-12-27 RedWire Targets Blue KC in Ransomware Attack <https://malware.news/t/redwire-targets-blue-kc-in-ransomware-attack/128716>
  - 2026-12-27 Team13 Ransomware Attack on ChemPartner <https://malware.news/t/team13-ransomware-attack-on-chempartner/128715>
  - 2026-12-27 Exfs Team Targets South Korean Law Firm 법무법인(유한) 현 <https://malware.news/t/exfs-team-targets-south-korean-law-firm/128714>
  - 2026-12-27 Vantacore Ransomware Attack on Jodasexpoim in India <https://malware.news/t/vantacore-ransomware-attack-on-jodasexpoim-in-india/128713>
  - 2026-12-27 Team13 Targets Shanghai EZI Information System <https://malware.news/t/team13-targets-shanghai-ezi-information-system/128712>
  - 2026-12-27 Exodus Ransomware Targets CFDI PUEBLA in Mexico <https://malware.news/t/exodus-ransomware-targets-cfdi-puebla-in-mexico/128711>
  - 2026-12-27 RedWire Targets Healthcare Leader Premier Inc <https://malware.news/t/redwire-targets-healthcare-leader-premier-inc/128710>
  - … 18 more: `python3 tools/plan_sweep.py <run-id> --items malware-news`
notes …atest.rss caps at 30 items and /c/news.rss fails; `?page=1..9` on latest.rss reaches back about a week (to 2026-10-02). | 2026-10-19 intel run S3: `feed https://malware.news/latest.rss?page=N 30` for N=1..3 reaches back to 2026-10-14 13:00 UTC; each topic summary carries the originating article link. | 2026-11-06 (S3): `feed ...latest.rss?page=N 30` for N=0..6 reaches back to 2026-10-29 12:35 UTC.

## securityaffairs — Security Affairs [standard/active, new, lookback 26 h, rss, rel C]
url https://securityaffairs.com/ · feed https://securityaffairs.com/feed
probe: new, 4 unseen in-window item(s)
  - 2026-12-27 AI-Powered Cyberattacks Hit More Than 50 Chinese Payment Firms <https://securityaffairs.com/206545/hacking/ai-powered-cyberattacks-hit-more-than-50-chinese-payment-firms.html>
  - 2026-12-26 Linux TCP Exploit Chains Two Old Kernel Bugs to Gain Remote Root Access <https://securityaffairs.com/206516/security/linux-tcp-exploit-chains-two-old-kernel-bugs-to-gain-remote-root-access.html>
  - 2026-12-26 Lazarus Rewrites BLINDINGCAN Backdoor After Intrusion in Japan <https://securityaffairs.com/206492/cyber-warfare-2/lazarus-rewrites-blindingcan-backdoor-after-intrusion-in-japan.html>
  - 2026-12-26 CVE-2026-159651: Google Uncovers Hidden Root Backdoor in Linux Anacron <https://securityaffairs.com/206448/security/cve-2026-159651-google-uncovers-hidden-root-backdoor-in-linux-anacron.html> [covered? CVE-2026-159651 → 2026-12-25/cve-2026-159651-backdoor-in-debian-anacron-since-december (publisher not cited, dated after its last update)]
notes …y outlet; always pivot to the primary advisory it links. Status stays active. | 2026-11-02 intel run (S3): rss_url pinned to https://securityaffairs.com/feed; `?paged=N` pages back ten items per page.

## previdian — Previdian (exploitation intelligence) [standard/active, new, lookback 26 h, bridge, rel C]
url https://previdian.com/CVE-2026-21589 · recipe `sitemap https://previdian.com/ --prefix https://previdian.com/CVE-`
probe: new, 1 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  View CVE-2026-94182 <https://previdian.com/CVE-2026-94182>
notes …(platform review, v4.96): health_cmd set so the planner probes this record mechanically, tested live: the homepage's recent per-CVE pages read as an undated sitemap (its sitemap-kevs.xml answers 403).

## stepsecurity-blog — StepSecurity [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.stepsecurity.io/blog · feed https://www.stepsecurity.io/blog/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-27 Open Mercato CI Incident: A Compromised Maintainer Account Targeted Six Repositories and Exposed 32 Stored CI Secrets, Including npm and Signing Keys <https://www.stepsecurity.io/blog/open-mercato-ci-incident-maintainer-account-ci-secrets-npm>
notes …st 2026-10-28); use it instead of the dateless Webflow listing. | 2026-11-23 run (2026-11-23T0355Z-intel): feed pubDates are batch timestamps; judge an item date from the extracted page, not the feed.

## f6-press-releases — F6 press releases (Russian incident-response vendor) [standard/candidate, rotation, lookback 50 h, webfetch, rel B, health webfetch-only: read it with `WebFetch`]
url https://www.f6.ru/media-center/press-releases/
notes …E-2026-76466 (2026-11-18) with a log marker and stop-gap, which S1 and S3 both reached only through relays until `extract` read it. Russian; translate. | 2026-12-06 `extract https://www.f6.ru/media-center/press-releases/` (jina) lists Russian-dated releases inline. | 2026-12-25 2026-12-25 platform review: connection reset to the container. WebFetch reads the listing with dates (newest 2026-12-24).

## forescout-research — Forescout Research, Vedere Labs [standard/active, rotation, lookback 50 h, webfetch, rel B, health webfetch-only: read it with `WebFetch`]
url https://www.forescout.com/blog/ · feed https://www.forescout.com/feed
probe: failed — feed unreadable: direct=(upstream HTTP 403), the reader was not tried (--no-jina)
  the host refuses or stalls this container: read the listing with `WebFetch` (the record's fetch method, outbound-links template), and each post with `extract` first
notes …the probe reads this record every fire instead of waiting for rotation (10 dated items, newest 2026-12-01). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts. | 2026-12-25 2026-12-25 platform review: HTTP 403 to the container. WebFetch reads https://www.forescout.com/feed with dates (newest 2026-12-21), which the undated listing lacks.

## johnjean — John JEAN (johnjean.io) [standard/candidate, rotation, lookback 50 h, bridge, rel B]
url https://johnjean.io/advisories/
notes …Added 2026-12-23T0355Z-intel: independent researcher advisories, primary for the Proxmox console-to-root flaws of 2026-12-22; reads with fetch_source.py extract.

## nethemba — Nethemba [standard/candidate, rotation, lookback 50 h, bridge, rel B]
url https://nethemba.com · feed https://nethemba.com/feed/
probe: stale-feed — 2026-10-19
notes …osts. | 2026-12-17 2026-12-17T0355Z-intel: every transport failed (direct connection reset by peer, trafilatura no body, jina pool out of credit); feed and article pages unreachable this fire. Re-probe next fire. | 2026-12-19 2026-12-19T0355Z-intel: health sweep read relevant content by direct transport again (previous fire: every transport failed), so fetch_method restored from blocked to bridge.

## nict-cynex-lettice — NICT CYNEX (LETTICE threat-intelligence analysis team) [standard/candidate, rotation, lookback 50 h, bridge, rel A]
url https://cynex.nict.go.jp/library/
notes …(2026-11-01T1312Z-audit): G3 recipe: `extract` and WebFetch return a JS shell; only `jina https://cynex.nict.go.jp/library/` returns the dated item list, so this source spends reader credit. | 2026-11-16 (intel): `python3 tools/fetch_source.py url https://cynex.nict.go.jp/js/data/library-results.json --direct` returns the full dated item list without reader credit; newest item then was 2026-10-13.

## onlinereports — OnlineReports (onlinereports.ch, Basel regional news) [standard/candidate, rotation, lookback 50 h, bridge, rel B]
url https://onlinereports.ch
notes …Added 2026-12-19T0355Z-intel: first outlet with the University of Basel statement and the Basel-Landschaft cantonal-administration incident; regional public-body incidents of Basel-Stadt and Basel-Landschaft. Reads with extract.

## trellix — Trellix Blogs [standard/active, rotation, lookback 50 h, bridge, rel B]
url https://www.trellix.com/blogs/
notes …th sweep filed a needs-content-fix repair order for a known wall. WebFetch reads outside the container, the health check now reports the record as webfetch-only, and extract stays worth a try first. | 2026-12-14 2026-12-14 (S3): extract of the blogs listing reads it (dates_in_text lists the newest post, 2026-12-08) while WebFetch now returns 403, so extract first; the webfetch-only mark was stale.

## ahnlab-asec — AhnLab ASEC [standard/active, rotation, lookback 26 h, webfetch, rel B, health webfetch-only: read it with `WebFetch`]
url https://asec.ahnlab.com/en/ · feed https://asec.ahnlab.com/en/feed/
probe: failed — feed unreadable: direct=(upstream HTTP 403), the reader was not tried (--no-jina)
  the host refuses or stalls this container: read the listing with `WebFetch` (the record's fetch method, outbound-links template), and each post with `extract` first
notes …back for a page that comes back walled. | 2026-12-03 (platform review, v4.64): fetch_method bridge, not rss: the feed reads only through the reader, while extract reads the listing and the posts directly. | 2026-12-25 2026-12-25 platform review: HTTP 403 to the container on page, feed and sitemap, reader out of credit. WebFetch reads https://asec.ahnlab.com/en/feed/ with dates (newest 2026-12-22).

## blackfield-ch — Blackfield (Swiss security research blog) [standard/candidate, rotation, lookback 26 h, bridge, rel B]
url https://blackfield.ch/blog/ · feed https://blackfield.ch/feed.xml
probe: stale-feed — 2026-10-21
notes …on relaying and Windows internals; its 2026-10-21 post is the independent SMB half of the NTLM signing-bypass finding published as an entry, the listing https://blackfield.ch/blog/ reads with `extract` and the feed https://blackfield.ch/feed.xml parses on the direct transport (one dated item so far, too short for the health check, so the listing is the probed route). Low cadence (one post so far).

## eaton-works — Eaton Works (eaton-works.com) [standard/candidate, rotation, lookback 26 h, bridge, rel B]
url https://eaton-works.com
notes …Added 2026-12-12T0356Z-intel: primary for the God Mode at the Border immigration-systems disclosure. The homepage extract lists posts without hrefs; `fetch_source.py url --grep '<slug>' https://eaton-works.com/` returns the post path.

## Active-threat press watch (run by the planner: Google News, US edition)
Headlines naming threats and upcoming events from the organization's threat model (searched: ranked: ARTEX, PHP2Shell, Akira, ShinyHunters, CyberAv3ngers; new or rising: Ven0m, m00nservice, WFX Phantom from 12-20; home, rotating: Qilin from 12-20, Rhysida from 12-20). A name with a date was not searched by the last fire: its headlines reach back to that day, which is its lookback. Each line is a candidate development on a covered story: drill it only for what its entry lacks (a new victim or victim class, a new vector, CVE or capability, an authority statement or attribution), claim it first and pivot to the primary (the authority, the lab, the victim). A line that names a government or critical-infrastructure victim gets a ledger note with its disposition.
7 article(s) an earlier fire's agents already saw are left out.
2026-12-27 02:54Z | The Straits Times | straitstimes.com | Recent data breaches involved use of AI agentic offensive frameworks such as Artex: Police, CSA → https://www.straitstimes.com/singapore/recent-data-breaches-involved-use-of-ai-agentic-offensive-frameworks-such-as-artex-police-csa
2026-12-27 02:28Z | OrcaRouter | orcarouter.ai | Orlando Health ARTEX AI framework cyberattack explained
2026-12-27 02:02Z | SC Media | scworld.com | Orlando Health confirms cyberattack involving ARTEX AI framework
2026-12-24 08:00Z | SOCRadar | socradar.io | Rhysida Ransomware Group: Victims, Leak Site, TTPs & IOCs
2026-12-22 14:14Z | Atos | atos.ai | Rhysida's agentic offensive framework: from OpenCode to ransomware operations
Beyond the newest 3 per name: ARTEX 8 more. Run `news-search` on one of them only when its lines above show a live development.

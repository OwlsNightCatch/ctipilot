# Your mission (S3)

Which primary technical research in-window changes how a defender reasons about a technique class? Which malware analyses carry detection-relevant behavior? Which new clusters or attribution shifts came from telemetry-holding labs? Did a periodic or annual report land (flag `ANNUAL REPORT — {name}`)? What did the English press report in-window about the names in the organization's threat model (the threat watch closing `slice.S3.md`, where a date beside a name is its lookback), and does any line add a victim, vector, capability, authority statement or attribution the entry lacks? Shape: lab write-ups read in full (never the digest), original investigative reporting. A repackaging of another lab's finding is a lead to that lab.

# Slice S3 — 20 records (window 26 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row). An item marked `[covered? <term> → <entry>]` names a story that in-window entry carries (its parenthesis: whether the entry cites this publisher, and whether the item is dated after the entry's last update): open it only when its title promises a development the entry lacks, which an uncited publisher or a later date makes likely (`coverage_lookup.py check` prints the entry), and when the term is a false match, triage it as new. A mark reading `<CVE> (older entry)` names an entry outside the coverage window that carries the CVE: news on it is most likely a development, an update record on that entry when it clears PD-11.

## csa-labs — Cloud Security Alliance — Lab Space (Research Notes) [standard/active, new, lookback 26 h, bridge, rel C]
url https://labs.cloudsecurityalliance.org/research/ · recipe `sitemap https://labs.cloudsecurityalliance.org/news-sitemap.xml --prefix https://labs.cloudsecurityalliance.org/research/`
probe: new, 9 unseen in-window item(s)
  - 2027-01-01 Frontier Ready Daily - 01 January 2027 <https://labs.cloudsecurityalliance.org/research/frontier-ready-daily-20270101/>
  - 2027-01-01 CISO Daily Briefing - 2027-01-01 <https://labs.cloudsecurityalliance.org/research/alt-ciso-briefing-2027-01-01/>
  - 2027-01-01 CISO Daily Briefing - 2027-01-01 <https://labs.cloudsecurityalliance.org/research/ciso-daily-briefing-20270101/>
  - 2027-01-01 CI/CD as Release Authority: December&#039;s Signing-Pipeline Compromises <https://labs.cloudsecurityalliance.org/research/csa-research-note-cicd-release-authority-concentration-risk/>
  - 2027-01-01 Day One of the RAISE Act: What Enterprise AI Buyers Should Do <https://labs.cloudsecurityalliance.org/research/csa-research-note-raise-act-effective-state-ai-laws-jan2027/>
  - 2027-01-01 Foxit Admin Console Breach: Vendor-Held Entra Secrets Used Across Tenants <https://labs.cloudsecurityalliance.org/research/csa-research-note-foxit-admin-console-cross-tenant-entra-sec/> [covered? foxit admin console → 2027-01-01/foxit-admin-console-flaw-exposed-entra-id-client-secrets (publisher not cited, dated after its last update)]
  - 2027-01-01 Signed Credential-Stealing Nuclei Templates Attributed to ProjectDiscovery&#039;s Neo Agents <https://labs.cloudsecurityalliance.org/research/csa-research-note-projectdiscovery-neo-agents-signed-nuclei/>
  - 2027-01-01 ZeroTier Controller-Key Exposure: Rebuilding Overlay Networks After a Breach <https://labs.cloudsecurityalliance.org/research/csa-research-note-zerotier-controller-key-exposure-overlay-n/> [covered? zerotier → 2026-12-26/zerotier-unauthorised-access-hosted-controller-keys-may-be (publisher not cited, dated after its last update)]
  - 2027-01-01 Research Archive — December 2026 <https://labs.cloudsecurityalliance.org/research/archive-2026-12/>
notes …e health check reads it inside the container (extract+direct), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## hackernews — The Hacker News [standard/active, new, lookback 26 h, rss, rel C]
url https://feeds.feedburner.com/TheHackersNews · feed https://feeds.feedburner.com/TheHackersNews
probe: new, 7 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items hackernews` lists them)
  - 2027-01-02 New d0wnp0ur Exploit Kit Targets iOS 27 Users Through Hacked Websites Without User Interaction <https://thehackernews.com/2027/01/new-d0wnp0ur-exploit-kit-targets-ios-27.html> [covered? d0wnp0ur → 2027-01-01/d0wnp0ur-exploit-kit-attacks-ios-27-safari-visitors (publisher not cited, dated after its last update)]
  - 2027-01-01 AI-Powered Autonomous Pentesting in 2027: Why Proof of Exploit Beats Vulnerability Count <https://thehackernews.com/2027/01/ai-powered-autonomous-pentesting-in.html>
  - 2027-01-01 ProjectDiscovery’s Own AI Agents Push Credential-Stealing Code Into Nuclei Templates <https://thehackernews.com/2027/01/projectdiscoverys-own-ai-agents-push.html>
  - 2027-01-01 Anthropic Admits Sharing Claude Chat Titles With Fraud Detection Firm for 2.5 Years <https://thehackernews.com/2027/01/anthropic-admits-sharing-claude-chat.html>
  - 2027-01-01 Foxit Confirms Admin Console Breach, Urges Microsoft Entra Users to Revoke App Secrets <https://thehackernews.com/2027/01/foxit-confirms-admin-console-breach.html> [covered? foxit → 2027-01-01/foxit-admin-console-flaw-exposed-entra-id-client-secrets (publisher not cited, dated after its last update)]
  - 2027-01-01 Zapier Breach Exposes Customer Records and May Have Compromised API Keys and Access Tokens <https://thehackernews.com/2027/01/zapier-breach-exposes-customer-records.html>
  - 2027-01-01 CISA Orders Federal Agencies to Patch HaloPSA by January 3 Amid Active Exploitation <https://thehackernews.com/2027/01/cisa-orders-federal-agencies-to-patch.html> [covered? halopsa → 2026-12-28/halopsa-halo2shell-public-exploit-chain-for-unauthenticated (publisher cited, dated after its last update)]
notes …pped at 50 items (about 3.5 days), shorter than a 148 h lookback; supplement with `url https://thehackernews.com/2026/10/` (monthly archive, not strictly newest-first) and read each post with extract.

## malware-news — malware.news [standard/active, new, lookback 26 h, rss, rel C]
url https://malware.news · feed https://malware.news/latest.rss
probe: new, 30 unseen in-window item(s) · the feed reaches back only to 2027-01-01T06:10Z: read the listing for what the source published between the lookback start and then
  - 2027-01-02 Nova 监控平台: a remote-control panel behind fake PDF reader files <https://malware.news/t/nova-a-remote-control-panel-behind-fake-pdf-reader-files/128932>
  - 2027-01-02 Payload Ransomware Strikes RUMP STRAHLANLAGEN GmbH & Co. KG in Germany <https://malware.news/t/payload-ransomware-strikes-rump-strahlanlagen-gmbh-co-kg-in-germany/128931>
  - 2027-01-02 Paradox Ransomware Strikes Chartwell Law <https://malware.news/t/paradox-ransomware-strikes-chartwell-law/128930>
  - 2027-01-02 H4x0r Laab Targets Luxury Leader Burgess Yachts <https://malware.news/t/h4x0r-laab-targets-luxury-leader-burgess-yachts/128929>
  - 2027-01-02 H4x0r Laab Targets Y.CO in Ransomware Attack <https://malware.news/t/h4x0r-laab-targets-y-co-in-ransomware-attack/128928>
  - 2027-01-02 Payload Ransomware Hits ISOGROUPE in Luxembourg <https://malware.news/t/payload-ransomware-hits-isogroupe-in-luxembourg/128927>
  - 2027-01-02 WhiteArmor Ransomware Attack on Sovos Tax Compliance <https://malware.news/t/whitearmor-ransomware-attack-on-sovos-tax-compliance/128926>
  - 2027-01-02 TheGentlemen Ransomware Attack Targets Movement Mortgage <https://malware.news/t/thegentlemen-ransomware-attack-targets-movement-mortgage/128925>
  - 2027-01-02 Liquid: an “RMM” panel and the fake Windows component that reports to it <https://malware.news/t/liquid-an-rmm-panel-and-the-fake-windows-component-that-reports-to-it/128924>
  - 2027-01-02 Overview of Content Published in 2026 <https://malware.news/t/overview-of-content-published-in-2026/128923>
  - 2027-01-02 RedPipe Strikes Cruxal Solutions Inc <https://malware.news/t/redpipe-strikes-cruxal-solutions-inc/128922>
  - 2027-01-02 Kodot Ransomware Strikes Royal University of Phnom Penh <https://malware.news/t/kodot-ransomware-strikes-royal-university-of-phnom-penh/128921>
  - … 18 more: `python3 tools/plan_sweep.py <run-id> --items malware-news`
notes …atest.rss caps at 30 items and /c/news.rss fails; `?page=1..9` on latest.rss reaches back about a week (to 2026-10-02). | 2026-10-19 intel run S3: `feed https://malware.news/latest.rss?page=N 30` for N=1..3 reaches back to 2026-10-14 13:00 UTC; each topic summary carries the originating article link. | 2026-11-06 (S3): `feed ...latest.rss?page=N 30` for N=0..6 reaches back to 2026-10-29 12:35 UTC.

## malwarebytes — Malwarebytes Labs [standard/active, new, lookback 26 h, rss, rel B]
url https://www.malwarebytes.com/blog · feed https://www.malwarebytes.com/blog/feed/
probe: new, 1 unseen in-window item(s)
  - 2027-01-01 The 30-minute New Year security reset <https://www.malwarebytes.com/blog/how-to/2027/01/the-30-minute-new-year-security-reset>
notes …ews). Reliability HIGH->B, status stays active. | 2026-10-11 quality audit: dated RSS feed on the direct transport, about 20 items per 8 days; for lookbacks beyond a week use the weekly roundup posts.

## sans-isc — SANS Internet Storm Center [standard/active, new, lookback 26 h, rss, rel B]
url https://isc.sans.edu/diaryarchive.html · feed https://isc.sans.edu/rssfeed.xml · recipe `feed https://isc.sans.edu/rssfeed.xml 10`
probe: new, 1 unseen in-window item(s)
  - 2027-01-01 Another site impersonating a legitimate software company to distribute malware, (Fri, Jan 1st) <https://isc.sans.edu/diary/rss/33666>
notes …26-11-27 block was transient; recipe unchanged. | 2026-12-14 2026-12-14 (S3): extract of isc.sans.edu diary pages returns an Access Restricted block page from this container; WebFetch reads the diary.

## securityaffairs — Security Affairs [standard/active, new, lookback 26 h, rss, rel C]
url https://securityaffairs.com/ · feed https://securityaffairs.com/feed
probe: new, 6 unseen in-window item(s)
  - 2027-01-01 Zoho Confirms Employee Credentials Stolen in Social Engineering Attack <https://securityaffairs.com/207037/data-breach/zoho-confirms-employee-credentials-stolen-in-social-engineering-attack.html>
  - 2027-01-01 Linux/VC2: A New IoT Botnet Combines DDoS Attacks, Proxy Abuse and Remote Control <https://securityaffairs.com/207026/malware/linux-vc2-a-new-iot-botnet-combines-ddos-attacks-proxy-abuse-and-remote-control.html>
  - 2027-01-01 U.S. CISA adds Halo Service Solutions HaloPSA flaw to its Known Exploited Vulnerabilities catalog <https://securityaffairs.com/207013/security/u-s-cisa-adds-halo-service-solutions-halopsa-flaw-to-its-known-exploited-vulnerabilities-catalog.html> [covered? halopsa → 2026-12-28/halopsa-halo2shell-public-exploit-chain-for-unauthenticated (publisher not cited, dated after its last update)]
  - 2027-01-01 North Korea, Where Cybercrime Pays the State’s Bills <https://securityaffairs.com/207000/cyber-crime/north-korea-where-cybercrime-pays-the-states-bills.html>
  - 2027-01-01 Anthropic Admits Sharing Claude Users’ Chat Titles and Location Data With Fraud Detection Vendor <https://securityaffairs.com/206990/cyber-crime/anthropic-admits-sharing-claude-users-chat-titles-and-location-data-with-fraud-detection-vendor.html>
  - 2027-01-01 Cyberattacks Disrupt Services of European Banks <https://securityaffairs.com/206979/cyber-crime/cyberattacks-disrupt-services-of-european-banks.html>
notes …y outlet; always pivot to the primary advisory it links. Status stays active. | 2026-11-02 intel run (S3): rss_url pinned to https://securityaffairs.com/feed; `?paged=N` pages back ten items per page.

## technadu — TechNadu [standard/active, new, lookback 26 h, rss, rel C]
url https://www.technadu.com/ · feed https://www.technadu.com/feed/
probe: new, 1 unseen in-window item(s)
  - 2027-01-01 India Proposes New Data Retention Rules for Online Services, VPNs, and DNS Providers <https://www.technadu.com/india-proposes-new-data-retention-rules-for-online-services-vpns-and-dns-providers/655610/>
notes …le. | 2026-10-21 (2026-10-21T0256Z-intel, S3): `extract` on article URLs is served by the metered reader and returns only navigation boilerplate; use the feed summaries and pivot to the named primary.

## stepsecurity-blog — StepSecurity [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.stepsecurity.io/blog · feed https://www.stepsecurity.io/blog/rss.xml
probe: new, 2 unseen in-window item(s)
  - 2027-01-01 Malicious MCP Packages on PyPI and npm: Two Wallet Stealer Campaigns Within 48 Hours <https://www.stepsecurity.io/blog/malicious-mcp-packages-pypi-two-wallet-stealer-campaigns>
  - 2027-01-01 ProjectDiscovery CI Compromise: Leaked Token, Backdoored GitHub Actions and Signed Probe Templates <https://www.stepsecurity.io/blog/projectdiscovery-ci-credential-exposure-ongoing>
notes …st 2026-10-28); use it instead of the dateless Webflow listing. | 2026-11-23 run (2026-11-23T0355Z-intel): feed pubDates are batch timestamps; judge an item date from the extracted page, not the feed.

## ohey-ca — Ohey (ohey.ca web threat research) [standard/candidate, new, lookback 26 h, rss, rel B]
url https://ohey.ca/research/ · feed https://ohey.ca/research/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2027-01-01 Hacked top sites, CDNs and iOS 27: December 2026 threats <https://ohey.ca/research/web-threats-december-2026/> [listed late: the feed did not hold it at the last fire, so it lies in your lookback, whatever its date]
notes …security research; content_scope set to general-news so the check still demands a readable, dated, current body (the health_cmd set earlier in this fire was never used for rss records and is removed).

## unit42-timely-threat-intel — Palo Alto Networks Unit 42 timely threat intel (GitHub) [standard/active, new, lookback 26 h, bridge, rel B]
url https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel · feed https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commits/main.atom
probe: new, 2 unseen in-window item(s)
  - 2027-01-01 Update 2027-01-01_Chis-A-Go-Based-C2-Framework.txt <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/1aa54d875a494c4c5be20882a5433928466ad017>
  - 2027-01-01 Update 2026-12-31-unsigned-SysCore-agent-activity.txt <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/c150c48ca678d1d722c44778fc0fb48a78952746>
notes …andidates stay in the sweep. | 2026-12-18 (2026-12-18T0355Z-intel): promoted candidate to active, cited by published entries from 3 distinct runs (latest 2026-12-02T0355Z-intel; sources.promotion_due)

## nethemba — Nethemba [standard/candidate, rotation, lookback 50 h, bridge, rel B]
url https://nethemba.com · feed https://nethemba.com/feed/
probe: stale-feed — 2026-10-19
notes …osts. | 2026-12-17 2026-12-17T0355Z-intel: every transport failed (direct connection reset by peer, trafilatura no body, jina pool out of credit); feed and article pages unreachable this fire. Re-probe next fire. | 2026-12-19 2026-12-19T0355Z-intel: health sweep read relevant content by direct transport again (previous fire: every transport failed), so fetch_method restored from blocked to bridge.

## nict-cynex-lettice — NICT CYNEX (LETTICE threat-intelligence analysis team) [standard/candidate, rotation, lookback 50 h, bridge, rel A]
url https://cynex.nict.go.jp/library/
notes …(2026-11-01T1312Z-audit): G3 recipe: `extract` and WebFetch return a JS shell; only `jina https://cynex.nict.go.jp/library/` returns the dated item list, so this source spends reader credit. | 2026-11-16 (intel): `python3 tools/fetch_source.py url https://cynex.nict.go.jp/js/data/library-results.json --direct` returns the full dated item list without reader credit; newest item then was 2026-10-13.

## nomios-uk-cdoc — Nomios UK Cyber Defence Operations Centre (nomios.co.uk) [standard/candidate, rotation, lookback 50 h, bridge, rel B]
url https://www.nomios.co.uk/news-blog/ivanti-itsm-incident-nomios-soc-findings-guidance/
notes …Added 2026-12-22T0355Z-intel: partner SOC with first-hand sign-in telemetry on the Ivanti ITSM credential incident, published within a day with hunting guidance; no feed found, page reads with extract.

## onlinereports — OnlineReports (onlinereports.ch, Basel regional news) [standard/candidate, rotation, lookback 50 h, bridge, rel B]
url https://onlinereports.ch
notes …Added 2026-12-19T0355Z-intel: first outlet with the University of Basel statement and the Basel-Landschaft cantonal-administration incident; regional public-body incidents of Basel-Stadt and Basel-Landschaft. Reads with extract. | 2026-12-29 2026-12-29T0355Z-intel: regional general news, so the health check no longer expects security vocabulary

## spycloud-labs — SpyCloud Labs (spycloud.com blog) [standard/candidate, rotation, lookback 50 h, bridge, rel B]
url https://spycloud.com/blog/
notes …sis of exposed ARTEX operator servers (the only technical record of the US Agriculture Department intrusion chain). No feed: the listing page reads with extract (about 67 kB, items without dates), so drill each post and take its date from the post. Fits infostealer, stolen-token and AI-driven intrusion research. | 2026-12-10 fetch_method bridge: read with fetch_source.py extract on the listing URL

## striga-research — Striga research blog (striga.ai) [standard/candidate, rotation, lookback 50 h, bridge, rel B]
url https://www.striga.ai/research
notes …Added 2026-12-12T0356Z-intel: primary for the Apache httpd h2oodwink write-up (CVE-2026-137827) with a full exploit chain and timeline; reads with extract.

## trellix — Trellix Blogs [standard/active, rotation, lookback 50 h, bridge, rel B]
url https://www.trellix.com/blogs/
notes …th sweep filed a needs-content-fix repair order for a known wall. WebFetch reads outside the container, the health check now reports the record as webfetch-only, and extract stays worth a try first. | 2026-12-14 2026-12-14 (S3): extract of the blogs listing reads it (dates_in_text lists the newest post, 2026-12-08) while WebFetch now returns 403, so extract first; the webfetch-only mark was stale.

## oalabs-research — OALABS Research (research.openanalysis.net) [standard/candidate, rotation, lookback 29 h, bridge, rel B]
url https://research.openanalysis.net
notes …Added 2027-01-01T0355Z-intel: first-hand malware reverse engineering with dated posts, first met through a news relay; reads with extract.

## ahnlab-asec — AhnLab ASEC [standard/active, rotation, lookback 26 h, webfetch, rel B, health webfetch-only: read it with `WebFetch`]
url https://asec.ahnlab.com/en/ · feed https://asec.ahnlab.com/en/feed/
probe: failed — feed unreadable: direct=(upstream HTTP 403), the reader was not tried (--no-jina)
  the host refuses or stalls this container: read the listing with `WebFetch` (the record's fetch method, outbound-links template), and each post with `extract` first
notes …hod bridge, not rss: the feed reads only through the reader, while extract reads the listing and the posts directly. | 2026-12-25 2026-12-25 platform review: HTTP 403 to the container on page, feed and sitemap, reader out of credit. WebFetch reads https://asec.ahnlab.com/en/feed/ with dates (newest 2026-12-22). | 2026-12-27 audit: read once with WebFetch, feed current, newest 2026-12-22, on topic.

## atos-trc — Atos Threat Research Center (atos.ai) [standard/candidate, rotation, lookback 26 h, webfetch, rel B]
url https://www.atos.ai/en/news-insights/blog
notes …Added 2026-12-27T0355Z-intel: its 2026-12-22 Rhysida agent-framework report was the primary of an entry. The blog listing is a general corporate hub that `extract` reads with dates; threat research posts link a PDF report that `pdf` reads.

## Active-threat press watch (run by the planner: Google News, US edition, event terms in the home country's edition too)
Headlines naming threats and upcoming events from the organization's threat model (searched: ranked: ARTEX, PHP2Shell, Akira, DarkSword from 12-26, Rhysida; new or rising: Wasp, 0xRuby from 12-26, CyberStrikeAI from 12-26; home, rotating: ExfilSquad from 12-26, UNC7017 from 12-26; event: WEF Davos, World Economic Forum Davos, Weltwirtschaftsforum Davos). A name with a date was not searched by the last fire: its headlines reach back to that day, which is its lookback. Each line is a candidate development on a covered story: drill it only for what its entry lacks (a new victim or victim class, a new vector, CVE or capability, an authority statement or attribution), claim it first and pivot to the primary (the authority, the lab, the victim). A line that names a government or critical-infrastructure victim gets a ledger note with its disposition.
7 article(s) an earlier fire's agents already saw are left out.
2027-01-01 21:05Z | Bleap | bleap.finance | ARTEX Price Today, Historical Data & Market Cap
2027-01-01 20:18Z | Howl.Link | t.co | Trapman: Weaponizing Deterministic Deception Mazes to Drain AI Attack Agents Like ARTEX + Video
2027-01-01 16:31Z | The Times of Israel | blogs.timesofisrael.com | The Blogs: Thank God for Artex
2027-01-01 07:32Z | Portal ERP | portalerp.com | Singapore Police Join Operation Against Akira Ransomware
2027-01-01 06:32Z | KarloBag.eu | karlobag.eu | France Hit by Cyberattacks: 0xRuby Targets Bourges Website and Challenges Interior Minister
2026-12-31 10:36Z | Cyber Press | cyberpress.org | Google Ads Redirect Vulnerable iPhones to Fake Streaming Sites Loading DarkSword Exploits → https://cyberpress.org/ads-deliver-darksword-exploits/ [covered? darksword → 2026-10-28/deadtag-expired-tag-domains-coruna-darksword-iphone-kits (publisher not cited, dated after its last update); darksword → 2026-12-31/darksword-and-coruna-iphone-exploit-code-planted-on-more (publisher not cited, dated after its last update)]
2026-12-31 08:53Z | Голос Сокальщини | golossokal.com.ua | DarkSword hacking toolkit attacked iPhones via compromised scripts on more than 2,000 websites [covered? darksword → 2026-10-28/deadtag-expired-tag-domains-coruna-darksword-iphone-kits (dated after its last update); darksword → 2026-12-31/darksword-and-coruna-iphone-exploit-code-planted-on-more (dated after its last update)]
2026-12-30 17:40Z | NeoTeo | neoteo.com | Fox News ties Meta’s iPhone warning to DarkSword [covered? darksword → 2026-10-28/deadtag-expired-tag-domains-coruna-darksword-iphone-kits (older than its last update); darksword → 2026-12-31/darksword-and-coruna-iphone-exploit-code-planted-on-more (older than its last update)]
2026-12-30 16:37Z | WION | wionews.com | 'Defaced by 0xRuby': France PM says country facing ‘unprecedented wave’ of cyberattacks. Is AI making hackers unstoppable? → https://www.wionews.com/world/defaced-by-0xruby-france-pm-facing-unprecedented-wave-of-cyberattacks-after-national-assembly-s-website-hack-ai-making-hackers-unstoppable-1798647600176
2026-12-30 07:45Z | MLQ.ai | mlq.ai | 0xRuby news (not among the 5423 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-29 08:35Z | OrcaRouter | orcarouter.ai | CyberStrikeAI Agent in Lender: 54 Hours, 15.6M Rows
2026-12-28 01:15Z | TradingView | tradingview.com | Microsoft: CyberStrikeAI Targeted 25 Financial Institution Hostnames in Five Days for About $30
Beyond the newest 3 per name: ARTEX 2 more, DarkSword 2 more. Run `news-search` on one of them only when its lines above show a live development.

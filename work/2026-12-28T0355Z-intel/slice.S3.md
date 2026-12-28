# Your mission (S3)

Which primary technical research in-window changes how a defender reasons about a technique class? Which malware analyses carry detection-relevant behavior? Which new clusters or attribution shifts came from telemetry-holding labs? Did a periodic or annual report land (flag `ANNUAL REPORT — {name}`)? What did the English press report in-window about the names in the organization's threat model (the threat watch closing `slice.S3.md`, where a date beside a name is its lookback), and does any line add a victim, vector, capability, authority statement or attribution the entry lacks? Shape: lab write-ups read in full (never the digest), original investigative reporting. A repackaging of another lab's finding is a lead to that lab.

# Slice S3 — 17 records (window 26 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row). An item marked `[covered? <term> → <entry>]` names a story that in-window entry carries (its parenthesis: whether the entry cites this publisher, and whether the item is dated after the entry's last update): open it only when its title promises a development the entry lacks, which an uncited publisher or a later date makes likely (`coverage_lookup.py check` prints the entry), and when the term is a false match, triage it as new. A mark reading `<CVE> (older entry)` names an entry outside the coverage window that carries the CVE: news on it is most likely a development, an update record on that entry when it clears PD-11.

## csa-labs — Cloud Security Alliance — Lab Space (Research Notes) [standard/active, new, lookback 26 h, bridge, rel C]
url https://labs.cloudsecurityalliance.org/research/ · recipe `sitemap https://labs.cloudsecurityalliance.org/news-sitemap.xml --prefix https://labs.cloudsecurityalliance.org/research/`
probe: new, 8 unseen in-window item(s)
  - 2026-12-27 Frontier Ready Daily - 27 December 2026 <https://labs.cloudsecurityalliance.org/research/frontier-ready-daily-20261227/>
  - 2026-12-27 CISO Daily Briefing - December 27, 2026 <https://labs.cloudsecurityalliance.org/research/alt-ciso-briefing-2026-12-27/>
  - 2026-12-27 CISO Daily Briefing - December 27, 2026 <https://labs.cloudsecurityalliance.org/research/ciso-daily-briefing-20261227/>
  - 2026-12-27 The Dutch Meta Glasses Ruling: Camera Wearables, Bystanders, and AI Training <https://labs.cloudsecurityalliance.org/research/csa-research-note-dutch-meta-glasses-ruling-ai-wearables-gdp/>
  - 2026-12-27 Keep Cash at Home: ECB Advice and Payment-Continuity Risk <https://labs.cloudsecurityalliance.org/research/csa-research-note-ecb-emergency-cash-payment-continuity-risk/>
  - 2026-12-27 SyncJack: Cross-Tenant Root on Shared AI Agent Sandbox Runners <https://labs.cloudsecurityalliance.org/research/csa-research-note-syncjack-sysbox-agent-sandbox-cross-tenant/>
  - 2026-12-27 Adminer Pre-Auth RCE and the Official Docker Image Lag <https://labs.cloudsecurityalliance.org/research/csa-research-note-adminer-preauth-rce-official-image-lag-202/> [covered? adminer → 2026-12-26/adminer-unauthenticated-remote-code-execution-through (publisher not cited, dated after its last update)]
  - 2026-12-27 Attackers Pick the Test Server: AI Agents and Non-Production Estates <https://labs.cloudsecurityalliance.org/research/csa-research-note-ai-agents-non-production-attack-surface-20/>
notes …e health check reads it inside the container (extract+direct), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## hackernews — The Hacker News [standard/active, new, lookback 26 h, rss, rel C]
url https://feeds.feedburner.com/TheHackersNews · feed https://feeds.feedburner.com/TheHackersNews
probe: new, 1 unseen in-window item(s)
  - 2026-12-28 Vim Flaw Can Run Commands When Users Open a Text File Despite Strict Modeline Checks <https://thehackernews.com/2026/12/vim-flaw-can-run-commands-when-users.html>
notes …pped at 50 items (about 3.5 days), shorter than a 148 h lookback; supplement with `url https://thehackernews.com/2026/10/` (monthly archive, not strictly newest-first) and read each post with extract.

## malware-news — malware.news [standard/active, new, lookback 26 h, rss, rel C]
url https://malware.news · feed https://malware.news/latest.rss
probe: new, 27 unseen in-window item(s)
  - 2026-12-28 A Portuguese-language C2 panel with Windows and Linux agents that few engines detect <https://malware.news/t/a-portuguese-language-c2-panel-with-windows-and-linux-agents-that-few-engines-detect/128748>
  - 2026-12-28 TheGentlemen Ransomware Attack on Abaco Systems <https://malware.news/t/thegentlemen-ransomware-attack-on-abaco-systems/128747>
  - 2026-12-28 TheGentlemen Ransomware Attack on Apunto Reformas <https://malware.news/t/thegentlemen-ransomware-attack-on-apunto-reformas/128746>
  - 2026-12-28 TheGentlemen Ransomware Attack Hits AGB Ingeniería <https://malware.news/t/thegentlemen-ransomware-attack-hits-agb-ingenieria/128745>
  - 2026-12-28 TheGentlemen Launches Ransomware Attack on Sagrada Família <https://malware.news/t/thegentlemen-launches-ransomware-attack-on-sagrada-familia/128744>
  - 2026-12-28 TheGentlemen Hack Teadit North America <https://malware.news/t/thegentlemen-hack-teadit-north-america/128743>
  - 2026-12-28 Bravox Ransomware Hits All K Dental Group <https://malware.news/t/bravox-ransomware-hits-all-k-dental-group/128742>
  - 2026-12-28 Mimori Ransomware Attack on Blank Rome LLP <https://malware.news/t/mimori-ransomware-attack-on-blank-rome-llp/128741>
  - 2026-12-28 Rhysida Targets St Cecelia Interparochial Catholic School <https://malware.news/t/rhysida-targets-st-cecelia-interparochial-catholic-school/128740> [covered? rhysida → 2026-12-27/rhysida-affiliate-built-its-intrusion-framework (publisher not cited, dated after its last update)]
  - 2026-12-27 PaperCut NG/MF Targeted by Exploitation of Multiple Zero-Day Vulnerabilities <https://malware.news/t/papercut-ng-mf-targeted-by-exploitation-of-multiple-zero-day-vulnerabilities/128739> [covered? papercut ng → 2026-12-27/cve-2026-94182-papercut-ng-mf-weak-authentication (publisher not cited, dated after its last update); papercut ng → 2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing (publisher not cited, dated after its last update)]
  - 2026-12-27 A C2 panel and a Windows backdoor hidden in fake PDF invoices <https://malware.news/t/a-c2-panel-and-a-windows-backdoor-hidden-in-fake-pdf-invoices/128738>
  - 2026-12-27 Malware and cryptography 52 - Möbius transform and algebraic normal form of S-boxes. Simple C and Python examples <https://malware.news/t/malware-and-cryptography-52-mobius-transform-and-algebraic-normal-form-of-s-boxes-simple-c-and-python-examples/128737>
  - … 15 more: `python3 tools/plan_sweep.py <run-id> --items malware-news`
notes …N=1..3 reaches back to 2026-10-14 13:00 UTC; each topic summary carries the originating article link. | 2026-11-06 (S3): `feed ...latest.rss?page=N 30` for N=0..6 reaches back to 2026-10-29 12:35 UTC.

## sans-isc — SANS Internet Storm Center [standard/active, new, lookback 26 h, rss, rel B]
url https://isc.sans.edu/diaryarchive.html · feed https://isc.sans.edu/rssfeed.xml · recipe `feed https://isc.sans.edu/rssfeed.xml 10`
probe: new, 1 unseen in-window item(s)
  - 2026-12-27 Wireshark 5.0.1 Released, (Sun, Dec 27th) <https://isc.sans.edu/diary/rss/33656>
notes …26-11-27 block was transient; recipe unchanged. | 2026-12-14 2026-12-14 (S3): extract of isc.sans.edu diary pages returns an Access Restricted block page from this container; WebFetch reads the diary.

## securityaffairs — Security Affairs [standard/active, new, lookback 26 h, rss, rel C]
url https://securityaffairs.com/ · feed https://securityaffairs.com/feed
probe: new, 6 unseen in-window item(s)
  - 2026-12-27 Vodafone UK Contacts 25,000 Customers After Cyberattack <https://securityaffairs.com/206666/data-breach/vodafone-uk-contacts-25000-customers-after-cyberattack.html>
  - 2026-12-27 SECURITY AFFAIRS AI-CYBERSECURITY NEWSLETTER ROUND 14 <https://securityaffairs.com/206653/ai/security-affairs-ai-cybersecurity-newsletter-round-14.html>
  - 2026-12-27 Russia Suspected of GPS Spoofing Against Thousands of British Flights <https://securityaffairs.com/206627/cyber-warfare-2/russia-suspected-of-gps-spoofing-against-thousands-of-british-flights.html>
  - 2026-12-27 SECURITY AFFAIRS MALWARE NEWSLETTER ROUND 128 <https://securityaffairs.com/206609/breaking-news/security-affairs-malware-newsletter-round-128.html>
  - 2026-12-27 Security Affairs newsletter Round 610 by Pierluigi Paganini – INTERNATIONAL EDITION <https://securityaffairs.com/206578/breaking-news/security-affairs-newsletter-round-610-by-pierluigi-paganini-international-edition-2.html>
  - 2026-12-27 Orlando Health Confirms Artex AI Cyberattack Behind Hospital IT Outage <https://securityaffairs.com/206556/ai/orlando-health-confirms-artex-ai-cyberattack-behind-hospital-it-outage.html>
notes …y outlet; always pivot to the primary advisory it links. Status stays active. | 2026-11-02 intel run (S3): rss_url pinned to https://securityaffairs.com/feed; `?paged=N` pages back ten items per page.

## theregister-security-feed — The Register, Security (discovery feed) [standard/active, new, lookback 26 h, rss, rel C]
url https://www.theregister.com/security/ · feed https://www.theregister.com/security/headlines.atom
probe: new, 1 unseen in-window item(s)
  - 2026-12-27 Former Microsoft tester recalls the bugs that kept Windows printing on hold <https://www.theregister.com/software/2026/12/27/former-microsoft-tester-recalls-the-bugs-that-kept-windows-printing-on-hold/5309834>
notes …strip tags, or WebFetch. | 2026-12-19 S3 on the 12-19 fire: article pages answer extract with a Tollbit redirect and no body. WebFetch on the tollbit.theregister.com redirect URL returned the article.

## previdian — Previdian (exploitation intelligence) [standard/active, new, lookback 26 h, bridge, rel C]
url https://previdian.com/CVE-2026-21589 · recipe `sitemap https://previdian.com/ --prefix https://previdian.com/CVE-`
probe: new, 1 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  View CVE-2026-110355 <https://previdian.com/CVE-2026-110355>
notes …(platform review, v4.96): health_cmd set so the planner probes this record mechanically, tested live: the homepage's recent per-CVE pages read as an undated sitemap (its sitemap-kevs.xml answers 403).

## kaspersky-securelist — Kaspersky Securelist (GReAT) [standard/active, rotation, lookback 50 h, webfetch, rel B, health webfetch-only: read it with `WebFetch`]
url https://securelist.com/ · feed https://securelist.com/feed/
probe: failed — feed unreadable: direct=(Connection reset by peer), the reader was not tried (--no-jina)
  the host refuses or stalls this container: read the listing with `WebFetch` (the record's fetch method, outbound-links template), and each post with `extract` first
notes …k, a single post needed WebFetch. | 2026-11-23 run (2026-11-23T0355Z-intel): surfaced Operation ShadowCloud (GitDoor, GraphDoor; published as an entry) from the 168 h lookback; the AuditTeam/OpsAgent post of 2026-11-18 was read and dropped as outside the constituency. | 2026-12-25 2026-12-25 platform review: connection reset to the container. WebFetch reads https://securelist.com/feed/ with dates.

## kela-cyber — KELA Cybercrime Threat Intelligence [standard/active, rotation, lookback 50 h, bridge, rel B]
url https://www.kelacyber.com/blog/ · recipe `extract https://www.kelacyber.com/blog/`
notes …ummariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled. | 2026-12-12 2026-12-12 intel run: the sitemap health_cmd now answers HTTP 404 (the academy sitemap path was removed); health_cmd is now the extract of the dated blog listing https://www.kelacyber.com/blog/, which reads with trafilatura-direct and lists each post with its date.

## lava-security — Lava Security (lava.security) [standard/candidate, rotation, lookback 50 h, bridge, rel B]
url https://lava.security/blog
notes …Added 2026-12-18T0355Z-intel: first-hand honeypot account of FortiWeb CVE-2026-142383 exploitation and post-exploitation (2026-12-16). No feed found; extract of the blog listing prints post dates and titles, article pages read cleanly with extract. Low cadence (four posts in December).

## mozilla-ca-compliance-bugzilla — Mozilla CA Certificate Compliance (Bugzilla) [standard/candidate, rotation, lookback 50 h, bridge, rel A]
url https://bugzilla.mozilla.org/rest/bug?product=CA%20Program&component=CA%20Certificate%20Compliance&order=changeddate%20DESC&limit=10&include_fields=id,summary,last_change_time,status
notes …A incident titles) with no security vocabulary the health check recognises; the recipe itself reads (it fed the eMudhra update). Not a dead source. | 2026-11-13 (2026-11-13T0256Z-intel): content_scope general-news: the REST rows are CA incident titles (PKI vocabulary, not the generic security terms the relevance floor counts); the recipe reads dated rows, relevance is judged by the research sweep.

## nomios-uk-cdoc — Nomios UK Cyber Defence Operations Centre (nomios.co.uk) [standard/candidate, rotation, lookback 50 h, bridge, rel B]
url https://www.nomios.co.uk/news-blog/ivanti-itsm-incident-nomios-soc-findings-guidance/
notes …Added 2026-12-22T0355Z-intel: partner SOC with first-hand sign-in telemetry on the Ivanti ITSM credential incident, published within a day with hunting guidance; no feed found, page reads with extract.

## spycloud-labs — SpyCloud Labs (spycloud.com blog) [standard/candidate, rotation, lookback 50 h, bridge, rel B]
url https://spycloud.com/blog/
notes …sis of exposed ARTEX operator servers (the only technical record of the US Agriculture Department intrusion chain). No feed: the listing page reads with extract (about 67 kB, items without dates), so drill each post and take its date from the post. Fits infostealer, stolen-token and AI-driven intrusion research. | 2026-12-10 fetch_method bridge: read with fetch_source.py extract on the listing URL

## striga-research — Striga research blog (striga.ai) [standard/candidate, rotation, lookback 50 h, bridge, rel B]
url https://www.striga.ai/research
notes …Added 2026-12-12T0356Z-intel: primary for the Apache httpd h2oodwink write-up (CVE-2026-137827) with a full exploit chain and timeline; reads with extract.

## atos-trc — Atos Threat Research Center (atos.ai) [standard/candidate, rotation, lookback 29 h, webfetch, rel B]
url https://www.atos.ai/en/news-insights/blog
notes …Added 2026-12-27T0355Z-intel: its 2026-12-22 Rhysida agent-framework report was the primary of an entry. The blog listing is a general corporate hub that `extract` reads with dates; threat research posts link a PDF report that `pdf` reads.

## ahnlab-asec — AhnLab ASEC [standard/active, rotation, lookback 26 h, webfetch, rel B, health webfetch-only: read it with `WebFetch`]
url https://asec.ahnlab.com/en/ · feed https://asec.ahnlab.com/en/feed/
probe: failed — feed unreadable: direct=(upstream HTTP 403), the reader was not tried (--no-jina)
  the host refuses or stalls this container: read the listing with `WebFetch` (the record's fetch method, outbound-links template), and each post with `extract` first
notes …back for a page that comes back walled. | 2026-12-03 (platform review, v4.64): fetch_method bridge, not rss: the feed reads only through the reader, while extract reads the listing and the posts directly. | 2026-12-25 2026-12-25 platform review: HTTP 403 to the container on page, feed and sitemap, reader out of credit. WebFetch reads https://asec.ahnlab.com/en/feed/ with dates (newest 2026-12-22).

## blackfield-ch — Blackfield (Swiss security research blog) [standard/candidate, rotation, lookback 26 h, bridge, rel B]
url https://blackfield.ch/blog/ · feed https://blackfield.ch/feed.xml
probe: stale-feed — 2026-10-21
notes …on relaying and Windows internals; its 2026-10-21 post is the independent SMB half of the NTLM signing-bypass finding published as an entry, the listing https://blackfield.ch/blog/ reads with `extract` and the feed https://blackfield.ch/feed.xml parses on the direct transport (one dated item so far, too short for the health check, so the listing is the probed route). Low cadence (one post so far).

## Active-threat press watch (run by the planner: Google News, US edition, event terms in the home country's edition too)
Headlines naming threats and upcoming events from the organization's threat model (searched: ranked: ARTEX, PHP2Shell, Akira, Rhysida, ShinyHunters; new or rising: Ven0m, m00nservice, AdaptixC2 from 12-21; home, rotating: SafePay from 12-21, INC Ransom from 12-21; event: WEF Davos from 12-21, World Economic Forum Davos from 12-21, Weltwirtschaftsforum Davos from 12-21). A name with a date was not searched by the last fire: its headlines reach back to that day, which is its lookback. Each line is a candidate development on a covered story: drill it only for what its entry lacks (a new victim or victim class, a new vector, CVE or capability, an authority statement or attribution), claim it first and pivot to the primary (the authority, the lab, the victim). A line that names a government or critical-infrastructure victim gets a ledger note with its disposition.
15 article(s) an earlier fire's agents already saw are left out.
2026-12-27 23:12Z | Dimsum Daily | dimsumdaily.hk | ARTEX has made hacking frighteningly simple and Hong Kong businesses are dangerously unprepared
2026-12-27 22:37Z | Dimsum Daily | dimsumdaily.hk | FBI warns hackers are using ARTEX AI tool to automate rapid cyberattacks against organisations worldwide
2026-12-27 19:07Z | Security Boulevard | securityboulevard.com | Best of 2026: ShinyHunters Claims Responsibility for Breach of EdTech Company Instructure
2026-12-27 19:05Z | CASRAI | casrai.org | Singapore says AI hacking tool ARTEX was used in recent data breaches, identifies possible suspects → https://casrai.org/news/singapore-artex-ai-tool-data-breaches-police-2026
2026-12-27 15:47Z | WHEC.com | whec.com | 2 alleged members of ShinyHunters hacking group charged with ransom plot against companies → https://www.whec.com/ap-top-news/2-alleged-members-of-shinyhunters-hacking-group-charged-with-ransom-plot-against-companies/
2026-12-27 08:02Z | Computer Crime Research Center | crime-research.org | Two French Nationals Indicted in US as Alleged ShinyHunters Members and BreachForums Founders → https://www.crime-research.org/news/2026/12/shinyhunters-breachforums-founders-indicted-us/
2026-12-25 06:51Z | Cybersecurity Insiders | cybersecurity-insiders.com | INC Ransom targets City of Omaha and Douglas County through Microsoft NemesIIS security Vulnerability [covered? nemesiis → 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net (dated after its last update)]
2026-12-24 11:17Z | NewsBreak: Local News & Alerts | newsbreak.com | Ransomware Gang SafePay Extorts Apple Over Allegedly Stolen Product Designs
2026-12-24 08:00Z | SOCRadar | socradar.io | SafePay Ransomware Group: Victims, Leak Site, TTPs & IOCs
2026-12-24 02:25Z | Around Prague | aroundprague.cz | SafePay hackers blackmail Apple, threaten to leak device blueprints
Beyond the newest 3 per name: ARTEX 21 more, SafePay 13 more. Run `news-search` on one of them only when its lines above show a live development.

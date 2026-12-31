# Your mission (S3)

Which primary technical research in-window changes how a defender reasons about a technique class? Which malware analyses carry detection-relevant behavior? Which new clusters or attribution shifts came from telemetry-holding labs? Did a periodic or annual report land (flag `ANNUAL REPORT — {name}`)? What did the English press report in-window about the names in the organization's threat model (the threat watch closing `slice.S3.md`, where a date beside a name is its lookback), and does any line add a victim, vector, capability, authority statement or attribution the entry lacks? Shape: lab write-ups read in full (never the digest), original investigative reporting. A repackaging of another lab's finding is a lead to that lab.

# Slice S3 — 24 records (window 168 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row). An item marked `[covered? <term> → <entry>]` names a story that in-window entry carries (its parenthesis: whether the entry cites this publisher, and whether the item is dated after the entry's last update, v4.122): open it only when its title promises a development the entry lacks, which an uncited publisher or a later date makes likely (`coverage_lookup.py check` prints the entry), and when the term is a false match, triage it as new. A mark reading `<CVE> (older entry)` names an entry outside the coverage window that carries the CVE: news on it is most likely a development, an update record on that entry when it clears PD-11.

## acronis-tru — Acronis Threat Research Unit (TRU) [standard/active, new, lookback 168 h, rss, rel B]
url https://www.acronis.com/en/tru/ · feed https://www.acronis.com/en-us/tru/feed.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-21 Cinnabar Starling: An AI-augmented intrusion campaign targeting U.S. policy organizations <https://www.acronis.com/en/tru/posts/cinnabar-starling-an-ai-augmented-intrusion-campaign-targeting-us-policy-organizations/>
notes …r is three. Reached through the generic bridge transport where a direct fetch is refused. | 2026-10-04: S3 verified RSS https://www.acronis.com/en-us/tru/feed.xml (12 dated items); rss_url now pinned.

## crowdstrike — CrowdStrike Threat Research [standard/active, new, lookback 168 h, rss, rel B]
url https://www.crowdstrike.com/en-us/blog/category.counter-adversary-operations/ · feed https://www.crowdstrike.com/en-us/blog/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-23 ARTEX Has Called In Your Access Debt <https://www.crowdstrike.com/en-us/blog/artex-has-called-in-your-access-debt/>
notes …). The probe keeps the dated all-blog feed, which carries product posts too. The health check now judges a titles-only feed by this same-host page, so the standing irrelevant verdict was a false flag.

## csa-labs — Cloud Security Alliance — Lab Space (Research Notes) [standard/active, new, lookback 168 h, bridge, rel C]
url https://labs.cloudsecurityalliance.org/research/ · recipe `sitemap https://labs.cloudsecurityalliance.org/news-sitemap.xml --prefix https://labs.cloudsecurityalliance.org/research/`
probe: new, 7 unseen in-window item(s), 9 triaged and dropped by an earlier fire (`--items csa-labs` lists them)
  - 2026-12-27 CISO Daily Briefing - December 27, 2026 <https://labs.cloudsecurityalliance.org/research/alt-ciso-briefing-2026-12-27/>
  - 2026-12-27 CISO Daily Briefing - December 27, 2026 <https://labs.cloudsecurityalliance.org/research/ciso-daily-briefing-20261227/>
  - 2026-12-27 The Dutch Meta Glasses Ruling: Camera Wearables, Bystanders, and AI Training <https://labs.cloudsecurityalliance.org/research/csa-research-note-dutch-meta-glasses-ruling-ai-wearables-gdp/>
  - 2026-12-27 Keep Cash at Home: ECB Advice and Payment-Continuity Risk <https://labs.cloudsecurityalliance.org/research/csa-research-note-ecb-emergency-cash-payment-continuity-risk/>
  - 2026-12-27 SyncJack: Cross-Tenant Root on Shared AI Agent Sandbox Runners <https://labs.cloudsecurityalliance.org/research/csa-research-note-syncjack-sysbox-agent-sandbox-cross-tenant/>
  - 2026-12-27 Adminer Pre-Auth RCE and the Official Docker Image Lag <https://labs.cloudsecurityalliance.org/research/csa-research-note-adminer-preauth-rce-official-image-lag-202/> [covered? adminer → 2026-12-26/adminer-unauthenticated-remote-code-execution-through (publisher not cited, dated after its last update)]
  - 2026-12-27 Attackers Pick the Test Server: AI Agents and Non-Production Estates <https://labs.cloudsecurityalliance.org/research/csa-research-note-ai-agents-non-production-attack-surface-20/>
notes …e health check reads it inside the container (extract+direct), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## darkreading — Dark Reading [standard/active, new, lookback 168 h, rss, rel C]
url https://www.darkreading.com/rss.xml
probe: new, 4 unseen in-window item(s), 1 already cited, 12 triaged and dropped by an earlier fire (`--items darkreading` lists them)
  - 2026-12-23 F5 Bets Agent Intent Will Become a Critical Security Control <https://www.darkreading.com/identity-access-management-security/f5-ai-agent-intent-critical-cybersecurity-control>
  - 2026-12-23 Healthcare Gets New AI-Focused Playbooks <https://www.darkreading.com/cybersecurity-operations/healthcare-new-ai-playbooks>
  - 2026-12-22 Identity Security 2027: Four Predictions and Recommendations <https://www.darkreading.com/identity-access-management-security/identity-security-2027-four-predictions-and-recommendations>
  - 2026-12-21 AI Auditors Are Training Up to Find Proof of Governance in Action <https://www.darkreading.com/cybersecurity-careers/ai-auditors-trust-issues-job-requirement>
notes …se the feed and pivot to the named primaries instead. | 2026-11-23 run (2026-11-23T0355Z-intel): extract falls through to the metered reader rung; prefer the feed item text where it carries the story.

## hackernews — The Hacker News [standard/active, new, lookback 168 h, rss, rel C]
url https://feeds.feedburner.com/TheHackersNews · feed https://feeds.feedburner.com/TheHackersNews
probe: new, 1 unseen in-window item(s), 5 already cited, 44 triaged and dropped by an earlier fire (`--items hackernews` lists them) · the feed reaches back only to 2026-12-21T17:00Z: read the listing for what the source published between the lookback start and then
  - 2026-12-23 WhatsApp Begins Rolling Out Hybrid Post-Quantum Encryption for One-on-One Chats <https://thehackernews.com/2026/12/whatsapp-begins-rolling-out-hybrid-post.html> [covered? quantum → 2026-12-21/quantum-catdv-server-cve-2026-156441-zero-day-exploited (publisher not cited, older than its last update)]
notes …dit: C — aggregator/general security press, re-reports primary work; live, keep active as discovery. Always trace to primary before citing. | 2026-10-17 (2026-10-17T0256Z-intel): S3: both feeds are capped at 50 items (about 3.5 days), shorter than a 148 h lookback; supplement with `url https://thehackernews.com/2026/10/` (monthly archive, not strictly newest-first) and read each post with extract.

## huntress — Huntress Labs [standard/active, new, lookback 168 h, rss, rel B]
url https://www.huntress.com/blog · feed https://www.huntress.com/blog/rss.xml
probe: new, 3 unseen in-window item(s), 3 triaged and dropped by an earlier fire (`--items huntress` lists them)
  - 2026-12-23 When the Plan Becomes Real: An MSP's Incident Response Playbook <https://www.huntress.com/blog/an-msp-incident-response-playbook>
  - 2026-12-22 Global Kerberos SPN in Server 2028: krbdsvc Explained <https://www.huntress.com/blog/global-kerberos-spn-krbdsvc>
  - 2026-12-22 Adversary Infrastructure New Huntress ITDR Feature <https://www.huntress.com/blog/itdr-adversary-infrastructure>
notes …dates inside; re-read it for later updates. | 2026-11-13 run: the RSS lags the site; after the feed, WebFetch https://www.huntress.com/blog (it showed the 2026-11-12 device-code post the feed lacked).

## malware-news — malware.news [standard/active, new, lookback 168 h, rss, rel C]
url https://malware.news · feed https://malware.news/latest.rss
probe: new, 18 unseen in-window item(s), 12 triaged and dropped by an earlier fire (`--items malware-news` lists them) · the feed reaches back only to 2026-12-27T00:05Z: read the listing for what the source published between the lookback start and then
  - 2026-12-27 Cyberattack disrupts access to Springer Nature publications worldwide <https://malware.news/t/cyberattack-disrupts-access-to-springer-nature-publications-worldwide/128729>
  - 2026-12-27 Rajasthan: More than 120 government websites shut over cyber attack threat <https://malware.news/t/rajasthan-more-than-120-government-websites-shut-over-cyber-attack-threat/128728>
  - 2026-12-27 Orlando Health confirms disruption caused by AI-powered ARTEX cyberattack <https://malware.news/t/orlando-health-confirms-disruption-caused-by-ai-powered-artex-cyberattack/128727>
  - 2026-12-27 Research data at several Chinese universities lost forever to ransomware, emergency campus notice says <https://malware.news/t/research-data-at-several-chinese-universities-lost-forever-to-ransomware-emergency-campus-notice-says/128726>
  - 2026-12-27 Computer Crime Penalties: Maximum Prison Terms for Hacking by Country <https://malware.news/t/computer-crime-penalties-maximum-prison-terms-for-hacking-by-country/128725>
  - 2026-12-27 Wireshark 5.0.1 Released, (Sun, Dec 27th) <https://malware.news/t/wireshark-5-0-1-released-sun-dec-27th/128724>
  - 2026-12-27 A Russian-language C2 panel and its “kit” infostealer <https://malware.news/t/a-russian-language-c2-panel-and-its-kit-infostealer/128723>
  - 2026-12-27 Giant: a live C2 panel behind fake job and streaming apps <https://malware.news/t/giant-a-live-c2-panel-behind-fake-job-and-streaming-apps/128722>
  - 2026-12-27 SafePay Ransomware Attack on Haugland Gruppen <https://malware.news/t/safepay-ransomware-attack-on-haugland-gruppen/128709>
  - 2026-12-27 SafePay Targets Business Services Leader CCK City Network <https://malware.news/t/safepay-targets-business-services-leader-cck-city-network/128708>
  - 2026-12-27 SafePay Strikes Pa-bra GmbH in German Ransomware Attack <https://malware.news/t/safepay-strikes-pa-bra-gmbh-in-german-ransomware-attack/128707>
  - 2026-12-27 SafePay Ransomware Targets Kokensha Co., Ltd <https://malware.news/t/safepay-ransomware-targets-kokensha-co-ltd/128706>
  - … 6 more: `python3 tools/plan_sweep.py <run-id> --items malware-news`
notes …atest.rss caps at 30 items and /c/news.rss fails; `?page=1..9` on latest.rss reaches back about a week (to 2026-10-02). | 2026-10-19 intel run S3: `feed https://malware.news/latest.rss?page=N 30` for N=1..3 reaches back to 2026-10-14 13:00 UTC; each topic summary carries the originating article link. | 2026-11-06 (S3): `feed ...latest.rss?page=N 30` for N=0..6 reaches back to 2026-10-29 12:35 UTC.

## sans-isc — SANS Internet Storm Center [standard/active, new, lookback 168 h, rss, rel B]
url https://isc.sans.edu/diaryarchive.html · feed https://isc.sans.edu/rssfeed.xml · recipe `feed https://isc.sans.edu/rssfeed.xml 10`
probe: new, 1 unseen in-window item(s), 7 triaged and dropped by an earlier fire (`--items sans-isc` lists them)
  - 2026-12-27 Wireshark 5.0.1 Released, (Sun, Dec 27th) <https://isc.sans.edu/diary/rss/33656>
notes …26-11-27 block was transient; recipe unchanged. | 2026-12-14 2026-12-14 (S3): extract of isc.sans.edu diary pages returns an Access Restricted block page from this container; WebFetch reads the diary.

## securityaffairs — Security Affairs [standard/active, new, lookback 168 h, rss, rel C]
url https://securityaffairs.com/ · feed https://securityaffairs.com/feed
probe: new, 2 unseen in-window item(s), 28 triaged and dropped by an earlier fire (`--items securityaffairs` lists them)
  - 2026-12-27 Orlando Health Confirms Artex AI Cyberattack Behind Hospital IT Outage <https://securityaffairs.com/206556/ai/orlando-health-confirms-artex-ai-cyberattack-behind-hospital-it-outage.html>
  - 2026-12-24 KFC Japan Data Breach May Expose Personal Information of 17.45 Million Users <https://securityaffairs.com/206366/data-breach/kfc-japan-data-breach-may-expose-personal-information-of-17-45-million-users.html>
notes …y outlet; always pivot to the primary advisory it links. Status stays active. | 2026-11-02 intel run (S3): rss_url pinned to https://securityaffairs.com/feed; `?paged=N` pages back ten items per page.

## sophos-xops — Sophos X-Ops (incl. former Secureworks CTU) [standard/active, new, lookback 168 h, rss, rel B]
url https://www.sophos.com/en-us/blog · feed https://www.sophos.com/en-us/blog/feed?id=blt6f15f4f7deaf4242
probe: new, 1 unseen in-window item(s), 3 triaged and dropped by an earlier fire (`--items sophos-xops` lists them)
  - 2026-12-21 Sophos named the only Leader in the Omdia Universe for Managed Detection & Response Vendors, 2026–27 <https://www.sophos.com/en-us/blog/sophos-named-the-only-leader-in-the-omdia-universe-for-managed-detection-response-vendors-2026-27>
notes … | 2026-12-05 (2026-12-05T0355Z-intel) every sophos.com read timed out again (sweep and a re-probe); egress problem recorded 2026-12-02/03, not content death; read the feed with WebFetch; no demotion.

## air-security — AIR Security [standard/candidate, new, lookback 168 h, bridge, rel B]
url https://www.air.security/blog · recipe `sitemap https://www.air.security/sitemap.xml --prefix https://www.air.security/blog-posts/`
probe: new, 1 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items air-security` lists them) — an earlier fire's probe listed every unseen page: each lastmod moved on an old page, a revision or a re-save, so open one only where a revision would matter (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-22 poisoned pair <https://www.air.security/blog-posts/poisoned-pair> [listed before: its lastmod moved, not a new post]
notes …: the health check reads it inside the container (health_cmd), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## previdian — Previdian (exploitation intelligence) [standard/active, new, lookback 168 h, bridge, rel C]
url https://previdian.com/CVE-2026-21589 · recipe `sitemap https://previdian.com/ --prefix https://previdian.com/CVE-`
probe: new, 1 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  View CVE-2026-110355 <https://previdian.com/CVE-2026-110355>
notes …(platform review, v4.96): health_cmd set so the planner probes this record mechanically, tested live: the homepage's recent per-CVE pages read as an undated sitemap (its sitemap-kevs.xml answers 403).

## gitguardian — GitGuardian (blog) [standard/candidate, new, lookback 168 h, rss, rel B]
url https://blog.gitguardian.com/ · feed https://blog.gitguardian.com/rss/
probe: new, 1 unseen in-window item(s), 5 triaged and dropped by an earlier fire (`--items gitguardian` lists them)
  - 2026-12-22 Compromised Credentials: How to Find Them Across Your Developer Fleet Before Attackers Do <https://blog.gitguardian.com/compromised-credentials/>
notes …covered the publisher). Feed `feed https://blog.gitguardian.com/rss/` reads directly with dated items; most posts are product content, so judge each item. Candidate: promote after 3 contributing runs.

## reversinglabs-blog — ReversingLabs (RL Blog, threat research) [standard/candidate, new, lookback 168 h, rss, rel B]
url https://www.reversinglabs.com/blog · feed https://www.reversinglabs.com/blog/rss.xml
probe: new, 1 unseen in-window item(s), 1 already cited, 1 triaged and dropped by an earlier fire (`--items reversinglabs-blog` lists them)
  - 2026-12-22 Threat Hunters Notebook: How ‘Stack Strings’ Work <https://www.reversinglabs.com/blog/threat-hunters-notebook-how-stack-strings-work>
notes …a candidate: original malware and supply-chain research with detection guidance (the Turla Cereal follow-up); `feed https://www.reversinglabs.com/blog/rss.xml` returned dated items on 2026-11-20 (S3).

## plc2shell-limes — Limes Security GmbH (plc2shell.com) [standard/candidate, new, lookback 168 h, bridge, rel B]
url https://plc2shell.com/en/plc2shell-vulnerability/ · recipe `sitemap https://plc2shell.com/sitemap.xml`
probe: new, 8 unseen in-window item(s), 4 already cited — an earlier fire's probe listed every unseen page: each lastmod moved on an old page, a revision or a re-save, so open one only where a revision would matter (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-22 vendor tracker <https://plc2shell.com/en/plc2shell-vulnerability/vendor-tracker/> [listed before: its lastmod moved, not a new post]
  - 2026-12-22 vendor tracker <https://plc2shell.com/de/plc2shell-vulnerability/vendor-tracker/> [listed before: its lastmod moved, not a new post]
  - 2026-12-22 internet exposure <https://plc2shell.com/de/plc2shell-vulnerability/internet-exposure/> [listed before: its lastmod moved, not a new post]
  - 2026-12-22 threat intel <https://plc2shell.com/en/plc2shell-vulnerability/threat-intel/> [listed before: its lastmod moved, not a new post]
  - 2026-12-22 threat intel <https://plc2shell.com/de/plc2shell-vulnerability/threat-intel/> [listed before: its lastmod moved, not a new post]
  - 2026-12-22 changelog <https://plc2shell.com/de/plc2shell-vulnerability/changelog/> [listed before: its lastmod moved, not a new post]
  - 2026-12-21 plc2shell vulnerability <https://plc2shell.com/de/plc2shell-vulnerability/> [listed before: its lastmod moved, not a new post]
  - 2026-12-21 detect <https://plc2shell.com/de/plc2shell-vulnerability/detect/> [listed before: its lastmod moved, not a new post]
notes …rgets. | 2026-12-07 (platform review, v4.96): health_cmd set so the planner probes this record mechanically, tested live: the sitemap lists its 8 pages with lastmod (the changelog and vendor tracker).

## netskope-threatlabs — Netskope Threat Labs [standard/candidate, new, lookback 168 h, rss, rel B]
url https://threatlabs.netskope.com/ · feed https://threatlabs.netskope.com/rss.xml
probe: new, 1 unseen in-window item(s), 1 already cited
  - 2026-12-21 Disposable Azure Subdomains Power a Weeks-Long Tech Support Scam <https://threatlabs.netskope.com/blog/2026/12/tech-support-scam-rotates-daily-azure-subdomains/>
notes …Added 2026-12-24T0355Z-intel: primary for the SyncPress WordPress operation, which surfaced only through a Dark Reading relay. Feed /rss.xml reads with the bridge; feed.xml is 404.

## kaspersky-securelist — Kaspersky Securelist (GReAT) [standard/active, rotation, lookback 168 h, webfetch, rel B, health webfetch-only: read it with `WebFetch`]
url https://securelist.com/ · feed https://securelist.com/feed/
probe: failed — feed unreadable: direct=(Connection reset by peer), the reader was not tried (--no-jina)
  the host refuses or stalls this container: read the listing with `WebFetch` (the record's fetch method, outbound-links template), and each post with `extract` first
notes …k, a single post needed WebFetch. | 2026-11-23 run (2026-11-23T0355Z-intel): surfaced Operation ShadowCloud (GitDoor, GraphDoor; published as an entry) from the 168 h lookback; the AuditTeam/OpsAgent post of 2026-11-18 was read and dropped as outside the constituency. | 2026-12-25 2026-12-25 platform review: connection reset to the container. WebFetch reads https://securelist.com/feed/ with dates.

## kela-cyber — KELA Cybercrime Threat Intelligence [standard/active, rotation, lookback 168 h, bridge, rel B]
url https://www.kelacyber.com/blog/ · recipe `extract https://www.kelacyber.com/blog/`
notes …ummariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled. | 2026-12-12 2026-12-12 intel run: the sitemap health_cmd now answers HTTP 404 (the academy sitemap path was removed); health_cmd is now the extract of the dated blog listing https://www.kelacyber.com/blog/, which reads with trafilatura-direct and lists each post with its date.

## lava-security — Lava Security (lava.security) [standard/candidate, rotation, lookback 168 h, bridge, rel B]
url https://lava.security/blog
notes …Added 2026-12-18T0355Z-intel: first-hand honeypot account of FortiWeb CVE-2026-142383 exploitation and post-exploitation (2026-12-16). No feed found; extract of the blog listing prints post dates and titles, article pages read cleanly with extract. Low cadence (four posts in December).

## mozilla-ca-compliance-bugzilla — Mozilla CA Certificate Compliance (Bugzilla) [standard/candidate, rotation, lookback 168 h, bridge, rel A]
url https://bugzilla.mozilla.org/rest/bug?product=CA%20Program&component=CA%20Certificate%20Compliance&order=changeddate%20DESC&limit=10&include_fields=id,summary,last_change_time,status
notes …A incident titles) with no security vocabulary the health check recognises; the recipe itself reads (it fed the eMudhra update). Not a dead source. | 2026-11-13 (2026-11-13T0256Z-intel): content_scope general-news: the REST rows are CA incident titles (PKI vocabulary, not the generic security terms the relevance floor counts); the recipe reads dated rows, relevance is judged by the research sweep.

## nomios-uk-cdoc — Nomios UK Cyber Defence Operations Centre (nomios.co.uk) [standard/candidate, rotation, lookback 168 h, bridge, rel B]
url https://www.nomios.co.uk/news-blog/ivanti-itsm-incident-nomios-soc-findings-guidance/
notes …Added 2026-12-22T0355Z-intel: partner SOC with first-hand sign-in telemetry on the Ivanti ITSM credential incident, published within a day with hunting guidance; no feed found, page reads with extract.

## spycloud-labs — SpyCloud Labs (spycloud.com blog) [standard/candidate, rotation, lookback 168 h, bridge, rel B]
url https://spycloud.com/blog/
notes …sis of exposed ARTEX operator servers (the only technical record of the US Agriculture Department intrusion chain). No feed: the listing page reads with extract (about 67 kB, items without dates), so drill each post and take its date from the post. Fits infostealer, stolen-token and AI-driven intrusion research. | 2026-12-10 fetch_method bridge: read with fetch_source.py extract on the listing URL

## striga-research — Striga research blog (striga.ai) [standard/candidate, rotation, lookback 168 h, bridge, rel B]
url https://www.striga.ai/research
notes …Added 2026-12-12T0356Z-intel: primary for the Apache httpd h2oodwink write-up (CVE-2026-137827) with a full exploit chain and timeline; reads with extract.

## atos-trc — Atos Threat Research Center (atos.ai) [standard/candidate, rotation, lookback 168 h, webfetch, rel B]
url https://www.atos.ai/en/news-insights/blog
notes …Added 2026-12-27T0355Z-intel: its 2026-12-22 Rhysida agent-framework report was the primary of an entry. The blog listing is a general corporate hub that `extract` reads with dates; threat research posts link a PDF report that `pdf` reads.

## Active-threat press watch (run by the planner: Google News, US edition)
Headlines naming threats and upcoming events from the organization's threat model (searched: ranked: ARTEX, PHP2Shell, Akira, Rhysida, ShinyHunters; new or rising: Ven0m, m00nservice, AdaptixC2; home, rotating: SafePay, INC Ransom). A name with a date was not searched by the last fire: its headlines reach back to that day, which is its lookback. Each line is a candidate development on a covered story: drill it only for what its entry lacks (a new victim or victim class, a new vector, CVE or capability, an authority statement or attribution), claim it first and pivot to the primary (the authority, the lab, the victim). A line that names a government or critical-infrastructure victim gets a ledger note with its disposition.
53 article(s) an earlier fire's agents already saw are left out.
2026-12-27 13:31Z | OrcaRouter | orcarouter.ai | Orlando Health ARTEX Attack: The Vortex Listing Dated 19 November
2026-12-27 10:10Z | OrcaRouter | orcarouter.ai | Orlando Health Artex Cyberattack: What the Record Says
2026-12-27 09:01Z | OrcaRouter | orcarouter.ai | Orlando Health Artex: What 'Confirmed' Actually Means
2026-12-25 06:51Z | Cybersecurity Insiders | cybersecurity-insiders.com | INC Ransom targets City of Omaha and Douglas County through Microsoft NemesIIS security Vulnerability [covered? nemesiis → 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net (dated after its last update)]
2026-12-23 09:58Z | Help Net Security | helpnetsecurity.com | Alleged ShinyHunters members accused of hacking over 60 companies, founding BreachForums → https://www.helpnetsecurity.com/2026/12/23/shinyhunters-breachforums-suspects-charged/
2026-12-23 09:10Z | IT Pro | itpro.com | ShinyHunters suspects indicted in US → https://www.itpro.com/cyber-resilience/cyber-crime/shinyhunters-suspects-indicted-in-us
2026-12-22 22:14Z | SiliconANGLE | siliconangle.com | Alleged ShinyHunters leader tried to have former Google security researcher killed, prosecutors say
2026-12-22 18:56Z | Beinsure | beinsure.com | SafePay ransomware gang claims theft of Apple designs and 5,000 internal records
2026-12-22 10:10Z | Cybersecurity Insiders | cybersecurity-insiders.com | SafePay Ransomware Gang claims Apple iCloud Servers Data Breach
Beyond the newest 3 per name: ARTEX 5 more, ShinyHunters 22 more. Run `news-search` on one of them only when its lines above show a live development.

## Quiet feeds that do not reach back over the window
The probe found no title for you in what they hold, and nothing says what they published before it. Read the listing page where the publisher matters here, else name the span in your gaps.
- blick-ch: back to 2026-12-25T14:16Z of 168 h, https://www.blick.ch/wirtschaft/

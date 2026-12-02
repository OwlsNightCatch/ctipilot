# Your mission (S3)

Which primary technical research in-window changes how a defender reasons about a technique class? Which malware analyses carry detection-relevant behavior? Which new clusters or attribution shifts came from telemetry-holding labs? Did a periodic or annual report land (flag `ANNUAL REPORT — {name}`)? Shape: lab write-ups read in full (never the digest), original investigative reporting. A repackaging of another lab's finding is a lead to that lab.

# Slice S3 — 15 records (window 24 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row).

## infosec-magazine — Infosecurity Magazine [standard/active, new, lookback 24 h, rss, rel C]
url https://www.infosecurity-magazine.com/rss/news/
probe: new, 2 unseen in-window item(s), 7 triaged and dropped by an earlier fire
  - 2026-12-02 CyberStrikeAI Used to Compromise ISP and Access Customer Data in Minutes <https://www.infosecurity-magazine.com/news/cyberstrikeai-isp-customer-data/>
  - 2026-12-02 Google Adds New Security Features to Android Advanced Protection <https://www.infosecurity-magazine.com/news/google-updates-android-advanced/>
notes …d — RSS and article WebFetch both work.. | 2026-07-05 admiralty audit: C — reputable trade press, mostly re-reporting with some original interviews; corroborate before acting. MEDIUM->C, stays active.

## malware-news — malware.news [standard/active, new, lookback 24 h, rss, rel C]
url https://malware.news · feed https://malware.news/latest.rss
probe: new, 13 unseen in-window item(s), 12 triaged and dropped by an earlier fire
  - 2026-12-02 Comet users say their private searches went to Perplexity anyway <https://malware.news/t/comet-users-say-their-private-searches-went-to-perplexity-anyway/127824>
  - 2026-12-02 SOCRadar SentinelOne Integration: Automated Threat Intelligence in Hyperautomation <https://malware.news/t/socradar-sentinelone-integration-automated-threat-intelligence-in-hyperautomation/127823>
  - 2026-12-02 Inception Ransomware Targets Costco Wholesale Corporation <https://malware.news/t/inception-ransomware-targets-costco-wholesale-corporation/127810>
  - 2026-12-02 Eclipse Ransomware Strikes Zhangjiagang Yangtze Spinning Co., Ltd <https://malware.news/t/eclipse-ransomware-strikes-zhangjiagang-yangtze-spinning-co-ltd/127809>
  - 2026-12-02 Akira Ransomware Attack Targets Sicoma OMG <https://malware.news/t/akira-ransomware-attack-targets-sicoma-omg/127808>
  - 2026-12-02 Play Ransomware Group Attacks Canadian Music Centre <https://malware.news/t/play-ransomware-group-attacks-canadian-music-centre/127807>
  - 2026-12-02 Akira Ransomware Strikes Master Chemical <https://malware.news/t/akira-ransomware-strikes-master-chemical/127806>
  - 2026-12-02 Incransom Strikes ANGLER Technologies: Major Ransomware Attack in India <https://malware.news/t/incransom-strikes-angler-technologies-major-ransomware-attack-in-india/127805>
  - 2026-12-02 The Gentlemen Ransomware Group Targets J. V******* <https://malware.news/t/the-gentlemen-ransomware-group-targets-j-v/127804>
  - 2026-12-01 The DGA of NeksMiner <https://malware.news/t/the-dga-of-neksminer/127803>
  - 2026-12-01 Aurora Adaptive Threat Protection <https://malware.news/t/aurora-adaptive-threat-protection/127802>
  - 2026-12-01 CrowdStrike Secures AI Agents and the AWS Workloads Behind Them <https://malware.news/t/crowdstrike-secures-ai-agents-and-the-aws-workloads-behind-them/127801>
  - … 1 more in work/<run-id>/probe.json
notes …N=1..3 reaches back to 2026-10-14 13:00 UTC; each topic summary carries the originating article link. | 2026-11-06 (S3): `feed ...latest.rss?page=N 30` for N=0..6 reaches back to 2026-10-29 12:35 UTC.

## malwarebytes — Malwarebytes Labs [standard/active, new, lookback 24 h, rss, rel B]
url https://www.malwarebytes.com/blog · feed https://www.malwarebytes.com/blog/feed/
probe: new, 2 unseen in-window item(s), 2 triaged and dropped by an earlier fire
  - 2026-12-02 WhatsApp will block vulnerable iPhones unless you update iOS <https://www.malwarebytes.com/blog/mobile/2026/12/whatsapp-will-block-vulnerable-iphones-unless-you-update-ios>
  - 2026-12-02 Comet users say their private searches went to Perplexity anyway <https://www.malwarebytes.com/blog/privacy/2026/12/comet-users-say-their-private-searches-went-to-perplexity-anyway>
notes …ews). Reliability HIGH->B, status stays active. | 2026-10-11 quality audit: dated RSS feed on the direct transport, about 20 items per 8 days; for lookbacks beyond a week use the weekly roundup posts.

## securityaffairs — Security Affairs [standard/active, new, lookback 24 h, rss, rel C]
url https://securityaffairs.com/ · feed https://securityaffairs.com/feed
probe: new, 1 unseen in-window item(s), 5 triaged and dropped by an earlier fire
  - 2026-12-02 TZRat Bypasses Android Protections to Spy on Users <https://securityaffairs.com/204523/malware/tzrat-bypasses-android-protections-to-spy-on-users.html>
notes …y outlet; always pivot to the primary advisory it links. Status stays active. | 2026-11-02 intel run (S3): rss_url pinned to https://securityaffairs.com/feed; `?paged=N` pages back ten items per page.

## securityweek — SecurityWeek [standard/active, new, lookback 24 h, rss, rel B]
url https://www.securityweek.com/ · feed https://www.securityweek.com/feed/
probe: new, 3 unseen in-window item(s), 5 triaged and dropped by an earlier fire
  - 2026-12-02 Proliance Surgeons, Omni Insurance Data Breaches Each Affect Over 1 Million <https://www.securityweek.com/proliance-surgeons-omni-insurance-data-breaches-each-affect-over-1-million/>
  - 2026-12-02 Telegram, WhatsApp Urge Users to Immediately Update Older iPhones <https://www.securityweek.com/telegram-whatsapp-urge-users-to-immediately-update-older-iphones/>
  - 2026-12-02 Canada Confirms Government Data Stolen in Cyberattack as Carney Warns of AI Threat <https://www.securityweek.com/canada-confirms-government-data-stolen-in-cyberattack-as-carney-warns-of-ai-threat/>
notes …d is now rss with that feed; WebFetch stays the fallback for article bodies extract cannot read. | 2026-11-11 run note: the feed is only 10 items deep; a 146 h lookback needs WebFetch of the homepage.

## push-security — Push Security Blog [standard/active, rotation, lookback 168 h, webfetch, rel B]
url https://pushsecurity.com/blog
notes …Live, active retained; low publish cadence (latest ~2 months old), do not expect freshness. | 2026-10-18 (S3): the blog now carries buyer's guides and marketing; nothing returnable in the lookback. Review at the next audit for demotion. | 2026-10-23 (S3): recipe: `extract` returns an undated title list; WebFetch with a title, date and href prompt returns dates; the blog is now mostly buyer guides.

## air-security — AIR Security [standard/candidate, rotation, lookback 155 h, webfetch, rel B]
url https://www.air.security/blog
notes …r.security/blog` gives the /blog-posts/<slug> links, then extract each post for its date. | 2026-10-19 intel run S3: `url https://www.air.security/blog` raw HTML carries the date next to each /blog-posts/<slug> anchor; `extract` of a post returns a reliable date field. | 2026-10-23 (S3): only marketing posts inside the lookback (PHP2Shell in agent skills); candidate for demotion at the next audit.

## binarly-blog — Binarly (firmware security research) [standard/candidate, rotation, lookback 155 h, bridge, rel B]
url https://www.binarly.io/blog
notes …dded payload or through the reader (`jina <URL>`). Candidate: promote to active after 3 contributing runs. | 2026-11-12 (S3): `extract` returns the full payload with publishDate fields; the reader is not needed. | 2026-11-24 intel fire (v4.25): the free direct transports read the page (extract returns the Next.js HTML), so fetch_method switched from jina to bridge; no metered reader credit needed.

## blackpoint-cyber — Blackpoint Cyber (Adversary Pursuit Group) [standard/active, rotation, lookback 155 h, bridge, rel B]
url https://blackpointcyber.com/blog/
notes …Independent reverse engineering of the ScreenConnect SCKit toolkit and a test of its exploit chain against a current release; read cleanly with extract. | Fetch: `extract <URL>` for listing and posts. | Added 2026-11-13 as a candidate (promote to active after 3 contributing runs). | 2026-11-14: promoted to active (cited by published entries from 3 distinct runs).

## blick-ch — Blick [standard/active, rotation, lookback 155 h, rss, rel C]
url https://www.blick.ch/wirtschaft/ · feed https://www.blick.ch/schweiz/rss.xml
probe: failed — TP 403 for https://www.blick.ch/schweiz/rss.xml (Akamai refuses this container's egress, as on cisa.gov: read the page or feed with WebFetch, the reader outside
notes …review): from about 11:00Z every blick.ch path answered 403 to the container (all four feeds and news.xml), while the 04:52Z health sweep read the feed. WebFetch of https://www.blick.ch/schweiz/rss.xml returned the ten newest items with pubDate and link verbatim, so read the feed through WebFetch while the container is refused. Switch fetch_method to webfetch only if the 403 persists across fires.

## cyderes-howler-cell — Cyderes Howler Cell (threat research) [standard/candidate, rotation, lookback 155 h, bridge, rel B]
url https://www.cyderes.com/howler-cell
notes …Primary reproduction and ranked detection tables for each Nightmare-Eclipse unpatched Windows drop (SignDrop, ninth report of the series); articles read cleanly with extract; the store's earlier Nightmare-Eclipse entries rested on weaker secondary sources. | Fetch: `extract <URL>` for listing and posts. | Added 2026-11-13 as a candidate (promote to active after 3 contributing runs).

## dream-research — Dream Research [standard/active, rotation, lookback 155 h, bridge, rel B]
url https://dreamgroup.com/blog
notes …osed attacker infrastructure; its 2026-10-27 post on the PHP2Shell plus Fragnesia chain against firewall appliances is cited by the PHP2Shell and Fragnesia entries. No feed found; `extract` reads the blog listing and each post. Candidate: promote to active after 3 contributing runs. | 2026-10-30 (2026-10-30T0255Z-intel): promoted to active, cited by published entries from at least 3 distinct runs.

## swarmcha-se — Rowan Howard-Jones (swarmcha.se) [standard/candidate, rotation, lookback 155 h, webfetch, rel B]
url https://swarmcha.se/ · recipe `url --direct https://swarmcha.se/`
notes …irrelevant (one security term in three titles). health_cmd url --direct https://swarmcha.se/ reads the page's own HTML (three dated posts, newest 2026-09-26), which the small-index rule accepts, and spends no reader credit. The research recipe is unchanged. (2026-09-30T0634Z-audit) | 2026-10-10: use `url --direct https://swarmcha.se/` for the listing; `extract` of the listing spends reader credit.

## trellix — Trellix Blogs [standard/active, rotation, lookback 155 h, bridge, rel B]
url https://www.trellix.com/blogs/
notes …ocated September SecondSight report via WebSearch instead (2026-09-08, outside window). | 2026-10-02 (2026-10-02T0404Z-intel): `extract https://www.trellix.com/blogs/` now returns a dated listing (posts with dates and per-post URLs, newest 2026-09-24), no longer the JS shell. | 2026-11-05 (S3): reports sit at /advanced-research-center/threat-reports/<month>-<year>/ and `extract` reads them in full

## accenture-apex-labs — Accenture APEX Labs (cyber-intelligence reports) [standard/candidate, rotation, lookback 135 h, bridge, rel B]
url https://accenture.github.io/cyber-intelligence/micollab-exploitation/
notes …Added 2026-11-27 as a candidate (promote to active after 3 contributing runs): first-party incident-response and network-telemetry report with an intrusion timeline, primary for the 2026-11-26 report that Mitel MiCollab MISA-2026-0012 was exploited before its advisory; reads cleanly with `extract <URL>`; the site listing was not read.

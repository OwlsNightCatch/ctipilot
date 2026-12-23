# Your mission (S3)

Which primary technical research in-window changes how a defender reasons about a technique class? Which malware analyses carry detection-relevant behavior? Which new clusters or attribution shifts came from telemetry-holding labs? Did a periodic or annual report land (flag `ANNUAL REPORT — {name}`)? What did the English press report in-window about the actors, campaigns, malware and tools the brief carries most (the planner's active-threat press watch closing `slice.S3.md`, v4.114), and does any line add a victim, vector, capability, authority statement or attribution the entry lacks? Shape: lab write-ups read in full (never the digest), original investigative reporting. A repackaging of another lab's finding is a lead to that lab.

# Slice S3 — 49 records (window 26 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row). An item marked `[covered? <term> → <entry>]` names a story that in-window entry carries (its parenthesis: whether the entry cites this publisher, and whether the item is dated after the entry's last update, v4.122): open it only when its title promises a development the entry lacks, which an uncited publisher or a later date makes likely (`coverage_lookup.py check` prints the entry), and when the term is a false match, triage it as new. A mark reading `<CVE> (older entry)` names an entry outside the coverage window that carries the CVE: news on it is most likely a development, an update record on that entry when it clears PD-11.

## akamai-sirt — Akamai Security Intelligence Group [standard/active, new, lookback 26 h, rss, rel B]
url https://feeds.feedburner.com/akamai/blog
probe: new, 2 unseen in-window item(s)
  - 2026-12-22 Everyone Measured the GTAVI Spike. Akamai Helped Deliver the Game. <https://www.akamai.com/blog/edge/2026/dec/akamai-delivered-gtavi-launch>
  - 2026-12-22 NSPM-19 and Beyond: The PQC Clock Is Ticking for Public Sector <https://www.akamai.com/blog/security/2026/dec/nspm-19-pqc-clock-ticking-public-sector>
notes …only a 1.7 KB fragment of a post body; use WebFetch for full Akamai post bodies. | 2026-10-17 (2026-10-17T0256Z-intel): S3: extract returned a full 10 KB post body; try extract first, WebFetch second.

## citizen-lab — Citizen Lab [standard/active, new, lookback 26 h, rss, rel B]
url https://citizenlab.ca/category/research/ · feed https://citizenlab.ca/feed/
probe: new, 2 unseen in-window item(s)
  - 2026-12-22 Submissions to Canada’s House of Commons Standing Committee on the Status of Women: Study on the Impacts of AI on Women, Girls, and 2SLGBTQIA+ Individuals <https://citizenlab.ca/submissions-to-standing-committee-on-the-status-of-women-study-on-the-impacts-of-ai-on-women/>
  - 2026-12-22 EU Plenary Debate on AdFection <https://citizenlab.ca/eu-plenary-debate-on-adfection/>
notes …a/research/ for the newest report. | 2026-12-12 2026-12-12 intel run: content_scope general-news, the feed titles are digital-rights and policy research (journalism, surveillance), few security terms.

## cloudflare-cf1 — Cloudflare Cloudforce One [standard/active, new, lookback 26 h, rss, rel B]
url https://blog.cloudflare.com/tag/cloudforce-one/ · feed https://blog.cloudflare.com/tag/cloudforce-one/rss/
probe: new, 1 unseen in-window item(s)
  - 2026-12-22 Lessons from the front lines: Defending against AI-powered cyber attacks <https://blog.cloudflare.com/defending-against-ai-powered-cyber-attacks/>
notes …ified): the Cloudforce One tag feed https://blog.cloudflare.com/tag/cloudforce-one/rss/ parses with dated items on the direct transport (newest 2026-10-07), so fetch_method moved from webfetch to rss.

## csa-labs — Cloud Security Alliance — Lab Space (Research Notes) [standard/active, new, lookback 26 h, bridge, rel C]
url https://labs.cloudsecurityalliance.org/research/ · recipe `sitemap https://labs.cloudsecurityalliance.org/news-sitemap.xml --prefix https://labs.cloudsecurityalliance.org/research/`
probe: new, 8 unseen in-window item(s)
  - 2026-12-22 Frontier Ready Daily - 22 December 2026 <https://labs.cloudsecurityalliance.org/research/frontier-ready-daily-20261222/>
  - 2026-12-22 CISO Daily Briefing - 2026-12-22 <https://labs.cloudsecurityalliance.org/research/alt-ciso-briefing-2026-12-22/>
  - 2026-12-22 CISO Daily Briefing - December 22, 2026 <https://labs.cloudsecurityalliance.org/research/ciso-daily-briefing-20261222/>
  - 2026-12-22 Colorado&#039;s Final ADMT and Chatbot Rules: What Deployers Face in 2027 <https://labs.cloudsecurityalliance.org/research/csa-research-note-colorado-admt-chatbot-final-rules-20261222/>
  - 2026-12-22 The Fix-Supply Shortfall: AI Discovery Outruns Upstream Remediation <https://labs.cloudsecurityalliance.org/research/csa-research-note-fix-supply-shortfall-ai-vulnerability-volu/>
  - 2026-12-22 Apache Traffic Server&#039;s 39-Flaw Release: Smuggling and ACL Bypass at the Edge <https://labs.cloudsecurityalliance.org/research/csa-research-note-apache-traffic-server-39-flaws-smuggling-2/>
  - 2026-12-22 LeaderboardCoup: Fake Agent Skills Game skills.sh Rankings <https://labs.cloudsecurityalliance.org/research/csa-research-note-leaderboardcoup-skills-sh-fake-agent-skill/> [covered? leaderboardcoup → 2026-12-22/leaderboardcoup-about-9-100-malicious-ai-agent-skills (publisher not cited, dated after its last update)]
  - 2026-12-22 Unmerged but Executed: Fork Pull Requests Ran Attacker Code in CI <https://labs.cloudsecurityalliance.org/research/csa-research-note-unmerged-pull-request-ci-execution-gemini/>
notes …e health check reads it inside the container (extract+direct), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## cyberscoop — CyberScoop [standard/active, new, lookback 26 h, rss, rel B]
url https://cyberscoop.com/ · feed https://cyberscoop.com/feed/
probe: new, 5 unseen in-window item(s)
  - 2026-12-22 AI agents are accelerating cyberattacks against states. Can they keep up? <https://statescoop.com/ai-agents-are-accelerating-cyberattacks-against-states-can-they-keep-up/>
  - 2026-12-22 USPS confirms cyberattack after extortion group claims theft of customer, employee data <https://cyberscoop.com/usps-confirms-cyberattack-the-cabal-extortion-group-data-theft/>
  - 2026-12-22 Apple patches iPhone flaws, including one suspected in targeted attacks <https://cyberscoop.com/apple-patches-ios-27-3-1-zero-day-cve-2026-145459-mobilebackup/> [covered? CVE-2026-145459 → 2026-12-22/cve-2026-145459-apple-ios-and-ipados-27-3-1-mobilebackup (publisher not cited, dated after its last update)]
  - 2026-12-22 Ivanti takes ITSM cloud offline after automated attack using AI tools <https://cyberscoop.com/ivanti-itsm-cloud-offline-artex-ai-attack-storm-3429/>
  - 2026-12-22 Beijing is recruiting the engineers behind American AI <https://cyberscoop.com/china-recruiting-american-ai-engineers-miracleplus-sanctions-opinion-op-ed/>
notes …26-09-29: rss_url pinned to https://cyberscoop.com/feed/ (fetch_method is rss but the feed lived only in the notes, so it never reached the research slice). (2026-09-29 operator-directed setup review)

## darkreading — Dark Reading [standard/active, new, lookback 26 h, rss, rel C]
url https://www.darkreading.com/rss.xml
probe: new, 2 unseen in-window item(s)
  - 2026-12-22 Alleged ShinyHunters Members, BreachForums Founders Indicted <https://www.darkreading.com/cyberattacks-data-breaches/alleged-shinyhunters-hackers-breachforums-founders-indicted>
  - 2026-12-22 Zero-Click RCE Chain Opens Devices to Takeover via Google Messages <https://www.darkreading.com/mobile-security/zero-click-rce-chain-devices-takeover-google-messages>
notes …se the feed and pivot to the named primaries instead. | 2026-11-23 run (2026-11-23T0355Z-intel): extract falls through to the metered reader rung; prefer the feed item text where it carries the story.

## elastic-seclabs — Elastic Security Labs [standard/active, new, lookback 26 h, rss, rel B]
url https://www.elastic.co/security-labs · feed https://www.elastic.co/security-labs/rss/feed.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-22 Hunting AI agent abuse with NVIDIA OpenShell and Elastic Security <https://www.elastic.co/security-labs/threat-command/nvidia-openshell-ai-agent-abuse>
notes …urity-report) that links the full PDF; read the PDF with `fetch_source.py pdf`. Fires of 2026-11-0x dropped the November threats, etc. report as landing-page-only; the audit recovered it from the PDF.

## hackernews — The Hacker News [standard/active, new, lookback 26 h, rss, rel C]
url https://feeds.feedburner.com/TheHackersNews · feed https://feeds.feedburner.com/TheHackersNews
probe: new, 7 unseen in-window item(s), 3 already cited
  - 2026-12-22 Hacker Breaches W3C via Critical HTML Validator Flaw, Steals Account Password Hashes <https://thehackernews.com/2026/12/hacker-breaches-w3c-via-critical-html.html>
  - 2026-12-22 New Demon Cookies Phishing Kit Enables Microsoft 365 Account Takeover Despite MFA <https://thehackernews.com/2026/12/new-demon-cookies-phishing-kit-enables.html>
  - 2026-12-22 Hackers Abuse PyMilvus Release Pipeline to Target Cloud and AI Developer Credentials <https://thehackernews.com/2026/12/hackers-abuse-pymilvus-release-pipeline.html>
  - 2026-12-22 Anthropic and OpenAI Launch New AI Models With Stronger Offensive Cyber Capabilities <https://thehackernews.com/2026/12/anthropic-and-openai-launch-new-ai.html>
  - 2026-12-22 Tophant's MopMonk Security LLM Lifts DeepSeek Score by 58% on ExploitGym <https://thehackernews.com/2026/12/tophants-mopmonk-security-llm-lifts.html>
  - 2026-12-22 OpenWrt Patches 13-Year-Old Router Web Interface Flaw That Can Give Attackers Root Access <https://thehackernews.com/2026/12/openwrt-patches-13-year-old-router-web.html>
  - 2026-12-22 U.S. Unseals ShinyHunters Indictment Over Alleged Hacks of More Than 60 Companies <https://thehackernews.com/2026/12/us-unseals-shinyhunters-indictment-over.html>
notes …pped at 50 items (about 3.5 days), shorter than a 148 h lookback; supplement with `url https://thehackernews.com/2026/10/` (monthly archive, not strictly newest-first) and read each post with extract.

## helpnetsecurity — Help Net Security [standard/active, new, lookback 26 h, rss, rel C]
url https://www.helpnetsecurity.com/ · feed https://www.helpnetsecurity.com/feed/ · recipe `sitemap https://www.helpnetsecurity.com/news-sitemap.xml`
probe: new, 15 unseen in-window item(s) · the 8 with a security word in the title lead, newest first within each group
  - 2026-12-22 Archetyp dark web drug market founder sentenced to nine years in prison <https://www.helpnetsecurity.com/2026/12/22/archetyp-market-founder-sentenced-nine-years-prison/>
  - 2026-12-22 Attackers breach Yodeck cloud, push malware to devices running customers’ screens <https://www.helpnetsecurity.com/2026/12/22/yodeck-breach-customer-data-exposed/>
  - 2026-12-22 Anthropic puts limits on Claude Opus 5.6’s hacking skills <https://www.helpnetsecurity.com/2026/12/22/anthropic-introduces-claude-opus-5-6-and-sonnet-5-6/>
  - 2026-12-22 Hackers use espionage-grade iPhone exploit kits to steal crypto, hijack social media accounts <https://www.helpnetsecurity.com/2026/12/22/iphone-exploit-kits-coruna-darksword-crypto-theft/>
  - 2026-12-22 OpenAI’s GPT-6.2 Cyber finds and fixes vulnerabilities without source code <https://www.helpnetsecurity.com/2026/12/22/openai-gpt-6-2-cyber/>
  - 2026-12-22 Open-weight AI models are just a few months behind the best closed ones at hacking <https://www.helpnetsecurity.com/2026/12/22/ai-models-offensive-cyber-capabilities/>
  - 2026-12-22 Product showcase: Certo AntiSpy checks for spyware and security slip-ups <https://www.helpnetsecurity.com/2026/12/22/product-showcase-certo-antispy/>
  - 2026-12-22 Cybersecurity jobs available right now: December 22, 2026 <https://www.helpnetsecurity.com/2026/12/22/cybersecurity-jobs-available-right-now-december-22-2026/>
  - 2026-12-22 Abstract introduces real-time detection and response for AI-driven threats <https://www.helpnetsecurity.com/2026/12/22/abstract-agentic-detection-and-response/>
  - 2026-12-22 Airia expands AI control plane with agent identity and delegation controls <https://www.helpnetsecurity.com/2026/12/22/airia-ai-agent-identity/>
  - 2026-12-22 Brava Voyage brings real-world SecOps to the CTF arena <https://www.helpnetsecurity.com/2026/12/22/brava-security-voyage/>
  - 2026-12-22 Microsoft CEO warns AI could drive up the price of staying safe <https://www.helpnetsecurity.com/2026/12/22/microsoft-ceo-satya-nadella-ai-cyberattack-defense-costs/>
  - … 3 more: `python3 tools/plan_sweep.py <run-id> --items helpnetsecurity`
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## huntress — Huntress Labs [standard/active, new, lookback 26 h, rss, rel B]
url https://www.huntress.com/blog · feed https://www.huntress.com/blog/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-22 Where Cybercrime Scam Money Goes: From Fake Ads to Spy Ring <https://www.huntress.com/blog/declassified-apac-follow-the-money>
notes …dates inside; re-read it for later updates. | 2026-11-13 run: the RSS lags the site; after the feed, WebFetch https://www.huntress.com/blog (it showed the 2026-11-12 device-code post the feed lacked).

## infosec-magazine — Infosecurity Magazine [standard/active, new, lookback 26 h, rss, rel C]
url https://www.infosecurity-magazine.com/rss/news/
probe: new, 4 unseen in-window item(s)
  - 2026-12-22 Card Skimmer Hides Stolen Data in WebRTC Channels, Evading Logs <https://www.infosecurity-magazine.com/news/jscrambler-webrtc-card-skimmer/>
  - 2026-12-22 Thousands of Fake AI Agent Skills Push Windows Infostealer <https://www.infosecurity-magazine.com/news/jfrog-fake-ai-agent-skills/>
  - 2026-12-22 Windows Updates Left Unpatched Weeks After Release <https://www.infosecurity-magazine.com/news/windows-updates-left-unpatched/>
  - 2026-12-22 ICO Reprimands HMRC for Six-Year-Old Unpatched Flaw <https://www.infosecurity-magazine.com/news/ico-reprimands-hmrc-sixyearold/>
notes …d — RSS and article WebFetch both work.. | 2026-07-05 admiralty audit: C — reputable trade press, mostly re-reporting with some original interviews; corroborate before acting. MEDIUM->C, stays active.

## kaspersky-securelist — Kaspersky Securelist (GReAT) [standard/active, new, lookback 26 h, rss, rel B]
url https://securelist.com/ · feed https://securelist.com/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-22 How I taught a fly to detect vishing emails <https://securelist.com/fruit-fly-connectome-versus-vishing-emails/122441/>
notes …-intel): surfaced Operation ShadowCloud (GitDoor, GraphDoor; published as an entry) from the 168 h lookback; the AuditTeam/OpsAgent post of 2026-11-18 was read and dropped as outside the constituency.

## malware-news — malware.news [standard/active, new, lookback 26 h, rss, rel C]
url https://malware.news · feed https://malware.news/latest.rss
probe: new, 30 unseen in-window item(s) · the feed reaches back only to 2026-12-22T18:21Z: read the listing for what the source published between the lookback start and then
  - 2026-12-23 ISC Stormcast For Wednesday, December 23rd, 2026 https://isc.sans.edu/podcastdetail/10230, (Wed, Dec 23rd) <https://malware.news/t/isc-stormcast-for-wednesday-december-23rd-2026-https-isc-sans-edu-podcastdetail-10230-wed-dec-23rd/128592>
  - 2026-12-23 The Gentlemen Ransomware Targets Shabra Group in Ireland <https://malware.news/t/the-gentlemen-ransomware-targets-shabra-group-in-ireland/128591>
  - 2026-12-23 The Gentlemen Hit Budapest District in Ransomware Attack <https://malware.news/t/the-gentlemen-hit-budapest-district-in-ransomware-attack/128590>
  - 2026-12-23 TheGentlemen Ransomware Attack on Zones, LLC <https://malware.news/t/thegentlemen-ransomware-attack-on-zones-llc/128589>
  - 2026-12-23 TheGentlemen Ransomware Attack on REACH4 Communications <https://malware.news/t/thegentlemen-ransomware-attack-on-reach4-communications/128588>
  - 2026-12-23 The Gentlemen Ransomware Group Strikes NORR Group in UAE <https://malware.news/t/the-gentlemen-ransomware-group-strikes-norr-group-in-uae/128587>
  - 2026-12-23 TheGentlemen Targets Zipps Sports Grill in Recent Ransomware Attack <https://malware.news/t/thegentlemen-targets-zipps-sports-grill-in-recent-ransomware-attack/128586>
  - 2026-12-23 TheGentlemen Ransomware Attack on Kaufman Music Center <https://malware.news/t/thegentlemen-ransomware-attack-on-kaufman-music-center/128585>
  - 2026-12-23 TheGentlemen Ransomware Attack on Macefield Ventures Ltd <https://malware.news/t/thegentlemen-ransomware-attack-on-macefield-ventures-ltd/128584>
  - 2026-12-23 TheGentlemen Targets Lackas Rhein-Ruhr GmbH in Ransomware Attack <https://malware.news/t/thegentlemen-targets-lackas-rhein-ruhr-gmbh-in-ransomware-attack/128583>
  - 2026-12-23 The Gentlemen Ransomware Targets Associated Medical Professionals <https://malware.news/t/the-gentlemen-ransomware-targets-associated-medical-professionals/128582>
  - 2026-12-23 TheGentlemen Ransomware Attack on Opus Technologies <https://malware.news/t/thegentlemen-ransomware-attack-on-opus-technologies/128581>
  - … 18 more: `python3 tools/plan_sweep.py <run-id> --items malware-news`
notes …atest.rss caps at 30 items and /c/news.rss fails; `?page=1..9` on latest.rss reaches back about a week (to 2026-10-02). | 2026-10-19 intel run S3: `feed https://malware.news/latest.rss?page=N 30` for N=1..3 reaches back to 2026-10-14 13:00 UTC; each topic summary carries the originating article link. | 2026-11-06 (S3): `feed ...latest.rss?page=N 30` for N=0..6 reaches back to 2026-10-29 12:35 UTC.

## malwarebytes — Malwarebytes Labs [standard/active, new, lookback 26 h, rss, rel B]
url https://www.malwarebytes.com/blog · feed https://www.malwarebytes.com/blog/feed/
probe: new, 3 unseen in-window item(s)
  - 2026-12-22 Coinbase customers’ stolen ID details could fuel identity fraud <https://www.malwarebytes.com/blog/data-breaches/2026/12/coinbase-customers-stolen-id-details-could-fuel-identity-fraud>
  - 2026-12-22 Yazio breach exposes deeply personal data of millions of users <https://www.malwarebytes.com/blog/data-breaches/2026/12/yazio-breach-exposes-deeply-personal-data-of-millions-of-users>
  - 2026-12-22 How we learned to ship Android updates every two weeks <https://www.malwarebytes.com/blog/inside-malwarebytes/2026/12/how-we-learned-to-ship-android-updates-every-two-weeks>
notes …ews). Reliability HIGH->B, status stays active. | 2026-10-11 quality audit: dated RSS feed on the direct transport, about 20 items per 8 days; for lookbacks beyond a week use the weekly roundup posts.

## msft-ti — Microsoft Threat Intelligence [standard/active, new, lookback 26 h, rss, rel B]
url https://www.microsoft.com/en-us/security/blog/topic/threat-intelligence/ · feed https://www.microsoft.com/en-us/security/blog/topic/threat-intelligence/feed/
probe: new, 2 unseen in-window item(s)
  - 2026-12-23 Storm-3429 uses AOFs and targets Ivanti integration credentials for Microsoft Graph reconnaissance and mailbox access <https://www.microsoft.com/en-us/security/blog/2026/12/22/storm-3429-aofs-targets-ivanti-integration-credentials-microsoft-graph-reconnaissance-mailbox-access/>
  - 2026-12-23 Defending against a critical JSON.parse vulnerability in Node.js <https://www.microsoft.com/en-us/security/blog/2026/12/22/defending-against-critical-json-parse-vulnerability-node-js/>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## netcraft — Netcraft [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.netcraft.com/blog/ · recipe `sitemap https://www.netcraft.com/sitemap.xml 800 --prefix https://www.netcraft.com/blog/`
probe: new, 1 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  ceo fraud beyond business email compromise <https://www.netcraft.com/blog/ceo-fraud-beyond-business-email-compromise>
notes …: the health check reads it inside the container (health_cmd), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## ox-security — OX Security Blog [standard/active, new, lookback 26 h, rss, rel C]
url https://www.ox.security/feed/ · feed https://www.ox.security/feed/ · recipe `url --direct https://www.ox.security/feed/`
probe: new, 2 unseen in-window item(s)
  - 2026-12-22 New at OX: Shadow AI discovery, automated MCP blocking and Agent Identity <https://www.ox.security/blog/new-at-ox-shadow-ai-discovery-automated-mcp-blocking-and-agent-identity/>
  - 2026-12-22 3.3M Monthly Downloads: Official Milvus Python SDK Ships a Credential Stealer <https://www.ox.security/blog/pymilvus-hijacked-official-milvus-python-sdk-ships-a-credential-stealer-via-github-pypi-3-3m-monthly-downloads-affected/>
notes …he feed. | 2026-12-19 S3 on the 12-19 fire: blog posts are a script shell to extract. The feed's item summaries are the readable text, so cite a post only for what its summary or another reader shows.

## reliaquest — ReliaQuest Threat Research [standard/active, new, lookback 26 h, bridge, rel B]
url https://reliaquest.com/blog/ · feed https://reliaquest.com/rss.xml
probe: new, 3 unseen in-window item(s)
  - 2026-12-22 How to Defend Against GitHub and GitLab AI-Accelerated Intrusions <https://reliaquest.com/blog/how-to-defend-against-github-and-gitlab-ai-accelerated-intrusions/>
  - 2026-12-22 Incident Response Retainers Are Backlogged. Here’s Why. <https://reliaquest.com/blog/incident-response-retainers-are-backlogged-heres-why/>
  - 2026-12-22 NemesIIS (CVE-2026-142748): How to Detect and Contain IIS Attacks <https://reliaquest.com/blog/nemesiis-cve-2026-142748-how-to-detect-and-contain-iis-attacks/> [covered? CVE-2026-142748 → 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net (publisher not cited, dated after its last update)]
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-11-23). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## sans-isc — SANS Internet Storm Center [standard/active, new, lookback 26 h, rss, rel B]
url https://isc.sans.edu/diaryarchive.html · feed https://isc.sans.edu/rssfeed.xml · recipe `feed https://isc.sans.edu/rssfeed.xml 10`
probe: new, 2 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items sans-isc` lists them)
  - 2026-12-23 ISC Stormcast For Wednesday, December 23rd, 2026 https://isc.sans.edu/podcastdetail/10230, (Wed, Dec 23rd) <https://isc.sans.edu/diary/rss/33652>
  - 2026-12-22 1.1.1.1 Leaves Belgium: What About Your IoT Devices&#x3f;, (Tue, Dec 22nd) <https://isc.sans.edu/diary/rss/33648>
notes …26-11-27 block was transient; recipe unchanged. | 2026-12-14 2026-12-14 (S3): extract of isc.sans.edu diary pages returns an Access Restricted block page from this container; WebFetch reads the diary.

## sans-newsbites — SANS NewsBites [standard/active, new, lookback 26 h, bridge, rel C]
url https://www.sans.org/newsletters/newsbites/ · recipe `sitemap https://www.sans.org/newsletters/newsbites/ --prefix https://www.sans.org/newsletters/newsbites/`
probe: new, 1 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  Barracuda Email Security Gateway Flaw Exploited; PBS Station Recovers Archive Stored by Defunct Cloud Provider; G7 Working Group on SME Cyber Capabilities Newsletter Newsbites 22 Dec 2026 Volume #XXVI <https://www.sans.org/newsletters/newsbites/xxviii-94> [covered? barracuda email security gateway → 2026-12-17/cve-2026-151754-barracuda-email-security-gateway (publisher not cited)]
notes … listing page read as an undated sitemap (v4.68, 12 issue links titled by their headlines, compared with the last fire's read). Prompted by the platform review of 2026-12-06 (unprobed active records).

## securityaffairs — Security Affairs [standard/active, new, lookback 26 h, rss, rel C]
url https://securityaffairs.com/ · feed https://securityaffairs.com/feed
probe: new, 6 unseen in-window item(s)
  - 2026-12-22 Yazio Data Breach Impacts 26.5 Million Users <https://securityaffairs.com/206212/data-breach/yazio-data-breach-impacts-26-5-million-users.html>
  - 2026-12-22 ShinyHunters: US Unmasks Two Suspects Behind Major Data Theft Campaigns <https://securityaffairs.com/206197/cyber-crime/shinyhunters-us-unmasks-two-suspects-behind-major-data-theft-campaigns.html>
  - 2026-12-22 My New Book is out! THE CYBERCRIME FACTORY: The New Illegal Industry at the Crossroads of Cybercrime, Geopolitics and Artificial Intelligence <https://securityaffairs.com/206181/cyber-crime/my-new-book-is-out-the-cybercrime-factory-the-new-illegal-industry-at-the-crossroads-of-cybercrime-geopolitics-and-artificial-intelligence.html>
  - 2026-12-22 AI Agents Target Over 130 Defense and Aerospace Organizations in Hacking Campaign <https://securityaffairs.com/206169/hacking/ai-agents-target-over-130-defense-and-aerospace-organizations-in-hacking-campaign.html>
  - 2026-12-22 Apple Fixes Exploited iPhone Zero-Day and Serious TLS Security Flaw <https://securityaffairs.com/206148/hacking/apple-fixes-exploited-iphone-zero-day-and-serious-tls-security-flaw.html>
  - 2026-12-22 Konami Warns of Data Breach Affecting Up to 2.24 Million Customers <https://securityaffairs.com/206134/data-breach/konami-warns-of-data-breach-affecting-up-to-2-24-million-customers.html>
notes …y outlet; always pivot to the primary advisory it links. Status stays active. | 2026-11-02 intel run (S3): rss_url pinned to https://securityaffairs.com/feed; `?paged=N` pages back ten items per page.

## securityweek — SecurityWeek [standard/active, new, lookback 26 h, rss, rel B]
url https://www.securityweek.com/ · feed https://www.securityweek.com/feed/
probe: new, 10 unseen in-window item(s)
  - 2026-12-22 Hackers Accessed Data of 26.5 Million Yazio Users <https://www.securityweek.com/hackers-accessed-data-of-26-5-million-yazio-users/>
  - 2026-12-22 Game Over: Continue? <https://www.securityweek.com/game-over-continue/>
  - 2026-12-22 OpenAI’s New GPT-6.2 Cyber Finds and Patches Flaws Without Source Code <https://www.securityweek.com/openais-new-gpt-6-2-cyber-finds-and-patches-flaws-without-source-code/>
  - 2026-12-22 Australia Says Criminal Groups, Not State Actors, Are Behind a Wave of Cyberattacks <https://www.securityweek.com/australia-says-criminal-groups-not-state-actors-are-behind-a-wave-of-cyberattacks/>
  - 2026-12-22 1 Million Email Addresses Exposed in Nestle Data Breach <https://www.securityweek.com/1-million-email-addresses-exposed-in-nestle-data-breach/>
  - 2026-12-22 Cyberattack Disrupts Healthcare Platform Used by 65,000 US Practitioners <https://www.securityweek.com/cyberattack-disrupts-healthcare-platform-used-by-65000-us-practitioners/>
  - 2026-12-22 US Charges Two Suspected ShinyHunters Hackers Held in France <https://www.securityweek.com/us-charges-two-suspected-shinyhunters-hackers-held-in-france/>
  - 2026-12-22 Microsoft CEO Satya Nadella Takes Aim at AI Labs’ Pricing for Cyber Defense <https://www.securityweek.com/microsoft-ceo-satya-nadella-takes-aim-at-ai-labs-pricing-for-cyber-defense/>
  - 2026-12-22 Ivanti Halts ITSM Cloud in Response to AI-Assisted Cyberattack <https://www.securityweek.com/ivanti-halts-itsm-cloud-in-response-to-ai-assisted-cyberattack/>
  - 2026-12-22 Apple Resolves iOS Zero-Day Linked to Highly Targeted Attack <https://www.securityweek.com/apple-resolves-ios-zero-day-linked-to-highly-targeted-attack/>
notes …d is now rss with that feed; WebFetch stays the fallback for article bodies extract cannot read. | 2026-11-11 run note: the feed is only 10 items deep; a 146 h lookback needs WebFetch of the homepage.

## socradar — SOCRadar (Threat Research Unit) [standard/active, new, lookback 26 h, bridge, rel C]
url https://socradar.io/blog/ · feed https://socradar.io/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-22 Ivanti ITSM Breach: Storm-3429 Hits Microsoft 365 Tenants <https://socradar.io/blog/ivanti-itsm-breach-storm-3429-microsoft-365/>
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## sophos-xops — Sophos X-Ops (incl. former Secureworks CTU) [standard/active, new, lookback 26 h, rss, rel B]
url https://www.sophos.com/en-us/blog · feed https://www.sophos.com/en-us/blog/feed?id=blt6f15f4f7deaf4242
probe: new, 2 unseen in-window item(s)
  - 2026-12-22 Moving up the gradient of autonomy: An update to the Sophos AI Threats Taxonomy <https://www.sophos.com/en-us/blog/moving-up-the-gradient-of-autonomy-an-update-to-the-sophos-ai-threats-taxonomy>
  - 2026-12-22 How Zero Trust, MFA, Conditional Access and ITDR Stop Identity Attacks <https://www.sophos.com/en-us/blog/how-zero-trust-mfa-conditional-access-and-itdr-stop-identity-attacks>
notes … | 2026-12-05 (2026-12-05T0355Z-intel) every sophos.com read timed out again (sweep and a re-probe); egress problem recorded 2026-12-02/03, not content death; read the feed with WebFetch; no demotion.

## therecord — The Record (Recorded Future News) [standard/active, new, lookback 26 h, rss, rel B]
url https://therecord.media/ · feed https://therecord.media/feed · recipe `sitemap https://therecord.media/sitemaps/page-1.xml --prefix https://therecord.media/`
probe: new, 8 unseen in-window item(s) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-22 guitar center says credit cards stolen data breach <https://therecord.media/guitar-center-says-credit-cards-stolen-data-breach>
  - 2026-12-22 ftc sues roblox arguing it failed to protect children <https://therecord.media/ftc-sues-roblox-arguing-it-failed-to-protect-children>
  - 2026-12-22 uk labor party data breach <https://therecord.media/uk-labor-party-data-breach>
  - 2026-12-22 uk prime minister urges faster ai cyberdefense development <https://therecord.media/uk-prime-minister-urges-faster-ai-cyberdefense-development>
  - 2026-12-22 usps contained cyberattack after suspicious activity <https://therecord.media/usps-contained-cyberattack-after-suspicious-activity>
  - 2026-12-22 russia pharmacies cyberattack outage <https://therecord.media/russia-pharmacies-cyberattack-outage>
  - 2026-12-22 ai agents in hacking campaign targeting defense companies <https://therecord.media/ai-agents-in-hacking-campaign-targeting-defense-companies>
  - 2026-12-22 hmrc denies cover up amid breach criticism <https://therecord.media/hmrc-denies-cover-up-amid-breach-criticism>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## unit42 — Palo Alto Networks Unit 42 [standard/active, new, lookback 26 h, rss, rel B]
url https://unit42.paloaltonetworks.com/ · feed https://unit42.paloaltonetworks.com/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-22 A Valid Signature in the Wrong Zone: DNSSEC Insights From ACM CCS 2026, DNS-OARC 47 and IETF 127 <https://unit42.paloaltonetworks.com/dnssec-insights-acm-ccs-2026/>
notes …-12-01: the CyberAv3ngers OT staging analysis (2026-11-30) reads in full with `extract` and is the primary of the published entry 2026-12-01/unit42-cyberav3ngers-tgr-sta-1128-vps-staging-exposed-plcs.

## expel — Expel [standard/active, new, lookback 26 h, rss, rel B]
url https://expel.com/blog/ · feed https://expel.com/blog/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-22 Ivanti ITSM cloud incident: Entra app access via shared secrets <https://expel.com/blog/ivanti-itsm-incident-entra-app-access/>
notes …og/rss.xml (verified direct, dated items with full links); AVOID https://expel.com/feed/ and https://expel.com/blog/feed/, both return non-XML. Candidate - promote to active after 3 contributing runs.

## symantec-security-com — Symantec / Broadcom (Threat Hunter Team) [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.security.com/threat-intelligence · feed https://www.security.com/rss/v1/blogs/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-22 The Cybersecurity MVPs That Had Your Back in 2026 <https://www.security.com/product-insights/cybersecurity-mvps-had-your-back-2026>
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## theregister-security-feed — The Register, Security (discovery feed) [standard/active, new, lookback 26 h, rss, rel C]
url https://www.theregister.com/security/ · feed https://www.theregister.com/security/headlines.atom
probe: new, 3 unseen in-window item(s)
  - 2026-12-22 If someone you love is freaking out about AI, have them read this article <https://www.theregister.com/ai-and-ml/2026/12/22/if-someone-you-love-is-freaking-out-about-ai-have-them-read-this-article/5318208>
  - 2026-12-22 Apple wraps up another iPhone zero-day just in time for Christmas <https://www.theregister.com/security/2026/12/22/apple-wraps-up-another-iphone-zero-day-just-in-time-for-christmas/5318126>
  - 2026-12-22 Ivanti down and out: Pulls IT service management cloud offline after AI-powered attack <https://www.theregister.com/security/2026/12/22/ivanti-down-and-out-pulls-it-service-management-cloud-offline-after-ai-powered-attack/5318108>
notes …strip tags, or WebFetch. | 2026-12-19 S3 on the 12-19 fire: article pages answer extract with a Tollbit redirect and no body. WebFetch on the tollbit.theregister.com redirect URL returned the article.

## cloudsek-triad — CloudSEK TRIAD (adversary intelligence) [standard/active, new, lookback 26 h, rss, rel B]
url https://www.cloudsek.com/blog · feed https://www.cloudsek.com/blog/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-22 MOTT.ADB Botnet: Inside a Multi-Architecture Android Botnet Leveraging Exposed ADB Services for Mass Device Compromise and DDoS Operations <https://www.cloudsek.com/blog/mott-adb-botnet-android-devices-ddos-attacks>
notes …inct runs, sources.promotion_due); the React2Keys write-up is full length, reads with `extract` and is the primary of the published entry 2026-12-01/react2keys-react2shell-credential-harvest-cloudsek.

## previdian — Previdian (exploitation intelligence) [standard/active, new, lookback 26 h, bridge, rel C]
url https://previdian.com/CVE-2026-21589 · recipe `sitemap https://previdian.com/ --prefix https://previdian.com/CVE-`
probe: new, 1 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  View CVE-2023-54357 <https://previdian.com/CVE-2023-54357>
notes …(platform review, v4.96): health_cmd set so the planner probes this record mechanically, tested live: the homepage's recent per-CVE pages read as an undated sitemap (its sitemap-kevs.xml answers 403).

## stepsecurity-blog — StepSecurity [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.stepsecurity.io/blog · feed https://www.stepsecurity.io/blog/rss.xml
probe: new, 2 unseen in-window item(s)
  - 2026-12-22 Fake AI Agent Skills Topped skills.sh and Dropped a Windows Infostealer <https://www.stepsecurity.io/blog/fake-ai-agent-skills-topped-skills-sh-and-dropped-a-windows-infostealer>
  - 2026-12-22 pymilvus Compromised on PyPI: Version 3.0.6 Ships a Credential Stealer Through the Project's Own Release Pipeline <https://www.stepsecurity.io/blog/pymilvus-compromised-pypi-3-0-6-credential-stealer>
notes …st 2026-10-28); use it instead of the dateless Webflow listing. | 2026-11-23 run (2026-11-23T0355Z-intel): feed pubDates are batch timestamps; judge an item date from the extracted page, not the feed.

## todyl — Todyl MXDR (threat intelligence blog) [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.todyl.com/blog · feed https://www.todyl.com/blog/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-22 FTC Safeguards Rule: What MSPs need to know in 2026 | Todyl <https://www.todyl.com/blog/ftc-safeguards-rule-msp>
notes …record every fire instead of waiting for rotation (60 dated items, newest 2026-11-30). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## opensourcemalware — OpenSourceMalware [standard/active, new, lookback 26 h, rss, rel B]
url https://opensourcemalware.com/blog · feed https://opensourcemalware.com/rss.xml
probe: new, 1 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items opensourcemalware` lists them)
  - 2026-12-22 Skills.sh Registry Manipulated By Threat Actors To Push Malware <https://opensourcemalware.com/blog/skills-sh-pushing-malware>
notes …tHub data (the OVHcloud CLI release-asset replacement of 2026-10-19 rests on its analysis); feed https://opensourcemalware.com/rss.xml verified. Candidate: promote to active after 3 contributing runs.

## nau-ch — nau.ch (Keystone-SDA relay, carries cantonal communiqués verbatim) [standard/active, new, lookback 26 h, bridge, rel C]
url https://www.nau.ch/ · recipe `sitemap https://www.nau.ch/news/digital --prefix https://www.nau.ch/news/digital/`
probe: new, 1 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  Apple veröffentlicht macOS 27.3.1 – Warnung vor Exploit <https://www.nau.ch/news/digital/apple-veroffentlicht-macos-2731-warnung-vor-exploit-67218416>
notes …ine carries a security word. | 2026-12-12 (2026-12-12T0356Z-intel): promoted candidate to active, cited by published entries from 3 distinct runs (latest 2026-12-12T0356Z-intel; sources.promotion_due)

## gitguardian — GitGuardian (blog) [standard/candidate, new, lookback 26 h, rss, rel B]
url https://blog.gitguardian.com/ · feed https://blog.gitguardian.com/rss/
probe: new, 1 unseen in-window item(s)
  - 2026-12-22 How to Vibe Code Securely: A Practical Guide to Vibe Coding Security <https://blog.gitguardian.com/vibe-coding-security/>
notes …covered the publisher). Feed `feed https://blog.gitguardian.com/rss/` reads directly with dated items; most posts are product content, so judge each item. Candidate: promote after 3 contributing runs.

## apiiro-research — Apiiro (application security research blog) [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://apiiro.com/blog/ · recipe `sitemap https://apiiro.com/functions/sitemap?section=blog`
probe: new, 1 unseen in-window item(s) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-22 pymilvus pypi release compromise credential stealer <https://apiiro.com/blog/pymilvus-pypi-release-compromise-credential-stealer>
notes …ecret exposure (the Claude Code settings.local.json study of 2026-11-05); reads with `extract`; no feed found. | 2026-12-03 (platform review): the probe reads the blog section sitemap (lastmod dated).

## aws-security-blog — Amazon Threat Intelligence (AWS Security Blog) [standard/active, new, lookback 26 h, rss, rel B]
url https://aws.amazon.com/blogs/security/ · feed https://aws.amazon.com/blogs/security/feed/
probe: new, 2 unseen in-window item(s)
  - 2026-12-22 Inside the new architecture behind AWS Continuum for Penetration Testing <https://aws.amazon.com/blogs/security/inside-the-new-architecture-behind-aws-continuum-for-penetration-testing/>
  - 2026-12-22 Fall 2026 SOC 1, 2, and 3 reports are now available with 188 services in scope <https://aws.amazon.com/blogs/security/fall-2026-soc-1-2-and-3-reports-are-now-available-with-188-services-in-scope/>
notes …11-17. Added as a candidate; promote after three contributing runs. | 2026-11-24 intel fire (v4.25): promoted candidate to active: cited by 3 or more distinct runs (state digest sources.promotion_due)

## unit42-timely-threat-intel — Palo Alto Networks Unit 42 timely threat intel (GitHub) [standard/active, new, lookback 26 h, bridge, rel B]
url https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel · feed https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commits/main.atom
probe: new, 9 unseen in-window item(s)
  - 2026-12-22 Delete 2026-12-22-REMUS-STEALER.txt <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/8c2a70954bf1d68dce4a3a3912308fd808cea486>
  - 2026-12-22 Add files via upload <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/7b840553b7b03efaac50931f4eea88e83d3bcb76>
  - 2026-12-22 Add files via upload <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/80a21b98456d87009b8b3d29777f34abe6fb4b18>
  - 2026-12-22 Update 2026-12-22-phishing-campaign-delivers-RMM-tool.txt <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/a1663b85ec9d4344ffd8a7753f1809ceec49b0c1>
  - 2026-12-22 Update 2026-12-22-CVE-2026-128050-in-the-wild-exploitation.txt <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/ff1a76fd6ad907deae6f4e690a465f5b9efd817e>
  - 2026-12-22 Update 2026-12-22-phishing-campaign-delivers-RMM-tool.txt <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/c98a068337de6e4aeba9b58cc09af75d86db97f6>
  - 2026-12-22 Add files via upload <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/f60ca4d617345430c9d21c18b3abfbc73923656b>
  - 2026-12-22 Update 2026-12-22-CVE-2026-128050-in-the-wild-exploitation.txt <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/7366ba83fc3ee5a9d9a7e3149900b52c0c2ddbcd>
  - 2026-12-22 Add files via upload <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/76077746767c85901cdbf515e9c0c6ff1a6394c6>
notes …andidates stay in the sweep. | 2026-12-18 (2026-12-18T0355Z-intel): promoted candidate to active, cited by published entries from 3 distinct runs (latest 2026-12-02T0355Z-intel; sources.promotion_due)

## onlinereports — OnlineReports (onlinereports.ch, Basel regional news) [standard/candidate, rotation, lookback 49 h, bridge, rel B]
url https://onlinereports.ch
notes …Added 2026-12-19T0355Z-intel: first outlet with the University of Basel statement and the Basel-Landschaft cantonal-administration incident; regional public-body incidents of Basel-Stadt and Basel-Landschaft. Reads with extract.

## trellix — Trellix Blogs [standard/active, rotation, lookback 49 h, bridge, rel B]
url https://www.trellix.com/blogs/
notes …th sweep filed a needs-content-fix repair order for a known wall. WebFetch reads outside the container, the health check now reports the record as webfetch-only, and extract stays worth a try first. | 2026-12-14 2026-12-14 (S3): extract of the blogs listing reads it (dates_in_text lists the newest post, 2026-12-08) while WebFetch now returns 403, so extract first; the webfetch-only mark was stale.

## blackfield-ch — Blackfield (Swiss security research blog) [standard/candidate, rotation, lookback 26 h, bridge, rel B]
url https://blackfield.ch/blog/ · feed https://blackfield.ch/feed.xml
probe: stale-feed — 2026-10-21
notes …on relaying and Windows internals; its 2026-10-21 post is the independent SMB half of the NTLM signing-bypass finding published as an entry, the listing https://blackfield.ch/blog/ reads with `extract` and the feed https://blackfield.ch/feed.xml parses on the direct transport (one dated item so far, too short for the health check, so the listing is the probed route). Low cadence (one post so far).

## eaton-works — Eaton Works (eaton-works.com) [standard/candidate, rotation, lookback 26 h, bridge, rel B]
url https://eaton-works.com
notes …Added 2026-12-12T0356Z-intel: primary for the God Mode at the Border immigration-systems disclosure. The homepage extract lists posts without hrefs; `fetch_source.py url --grep '<slug>' https://eaton-works.com/` returns the post path.

## f6-press-releases — F6 press releases (Russian incident-response vendor) [standard/candidate, rotation, lookback 26 h, bridge, rel B]
url https://www.f6.ru/media-center/press-releases/
notes …2026-11-21 added as a candidate: Original incident-response report of the first exploitation of Cisco Expressway CVE-2026-76466 (2026-11-18) with a log marker and stop-gap, which S1 and S3 both reached only through relays until `extract` read it. Russian; translate. | 2026-12-06 `extract https://www.f6.ru/media-center/press-releases/` (jina) lists Russian-dated releases inline.

## kela-cyber — KELA Cybercrime Threat Intelligence [standard/active, rotation, lookback 26 h, bridge, rel B]
url https://www.kelacyber.com/blog/ · recipe `extract https://www.kelacyber.com/blog/`
notes …ummariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled. | 2026-12-12 2026-12-12 intel run: the sitemap health_cmd now answers HTTP 404 (the academy sitemap path was removed); health_cmd is now the extract of the dated blog listing https://www.kelacyber.com/blog/, which reads with trafilatura-direct and lists each post with its date.

## lava-security — Lava Security (lava.security) [standard/candidate, rotation, lookback 26 h, bridge, rel B]
url https://lava.security/blog
notes …Added 2026-12-18T0355Z-intel: first-hand honeypot account of FortiWeb CVE-2026-142383 exploitation and post-exploitation (2026-12-16). No feed found; extract of the blog listing prints post dates and titles, article pages read cleanly with extract. Low cadence (four posts in December).

## mozilla-ca-compliance-bugzilla — Mozilla CA Certificate Compliance (Bugzilla) [standard/candidate, rotation, lookback 26 h, bridge, rel A]
url https://bugzilla.mozilla.org/rest/bug?product=CA%20Program&component=CA%20Certificate%20Compliance&order=changeddate%20DESC&limit=10&include_fields=id,summary,last_change_time,status
notes …A incident titles) with no security vocabulary the health check recognises; the recipe itself reads (it fed the eMudhra update). Not a dead source. | 2026-11-13 (2026-11-13T0256Z-intel): content_scope general-news: the REST rows are CA incident titles (PKI vocabulary, not the generic security terms the relevance floor counts); the recipe reads dated rows, relevance is judged by the research sweep.

## nethemba — Nethemba [standard/candidate, rotation, lookback 26 h, bridge, rel B]
url https://nethemba.com · feed https://nethemba.com/feed/
probe: stale-feed — 2026-10-19
notes …osts. | 2026-12-17 2026-12-17T0355Z-intel: every transport failed (direct connection reset by peer, trafilatura no body, jina pool out of credit); feed and article pages unreachable this fire. Re-probe next fire. | 2026-12-19 2026-12-19T0355Z-intel: health sweep read relevant content by direct transport again (previous fire: every transport failed), so fetch_method restored from blocked to bridge.

## nict-cynex-lettice — NICT CYNEX (LETTICE threat-intelligence analysis team) [standard/candidate, rotation, lookback 26 h, bridge, rel A]
url https://cynex.nict.go.jp/library/
notes …(2026-11-01T1312Z-audit): G3 recipe: `extract` and WebFetch return a JS shell; only `jina https://cynex.nict.go.jp/library/` returns the dated item list, so this source spends reader credit. | 2026-11-16 (intel): `python3 tools/fetch_source.py url https://cynex.nict.go.jp/js/data/library-results.json --direct` returns the full dated item list without reader credit; newest item then was 2026-10-13.

## Active-threat press watch (run by the planner: Google News US edition, en, the window only)
English headlines naming the actors, campaigns, malware and tools the window's threat, incident and research entries carry most (searched: Akira, Storm-3429, Shahid Kaveh, CyberAv3ngers, PLUME CASTLE, FLASHHILL, COLDSTART, ARTEX, Storm-0940, UNC7228). Each is a candidate development on a covered story: drill a line only for what its entry lacks (a new victim or victim class, a new vector, CVE or capability, an authority statement or attribution), claim it first and pivot to the primary (the authority, the lab, the victim). A line that names a government or critical-infrastructure victim gets a ledger note with its disposition.
46 article(s) an earlier fire's agents already saw are left out.
2026-12-23 03:35Z | Microsoft | microsoft.com | Storm-3429 uses AOFs and targets Ivanti integration credentials for Microsoft Graph reconnaissance and mailbox access
2026-12-23 02:16Z | ABC News & Headlines – Australian Broadcasting Corporation | abc.net.au | Cyber attacks have put Chinese-developed ARTEX in the spotlight
2026-12-23 01:20Z | TechGig | techgig.com | Okta tracks O-UNC-103 campaign using ARTEX offensive framework → https://techgig.com/news/cybersecurity/okta-tracks-o-unc-103-campaign-using-artex-offensive-framework/136966335
2026-12-22 21:20Z | TechTarget | techtarget.com | Beyond Artex: AI attack tools are fast, but not always stealthy
2026-12-22 18:00Z | SecNews.gr | secnews.gr | Microsoft Perception: 12,551 hosts in 71 countries – The defense against ARTEX → https://www.secnews.gr/761421/microsoft-perception-12551-hosts-artex/
2026-12-22 17:00Z | SecurityBrief Australia | securitybrief.com.au | Google links PLUME CASTLE espionage to cyber intrusions → https://securitybrief.com.au/story/google-links-plume-castle-espionage-to-cyber-intrusions [covered? plume castle → 2026-12-11/plume-castle-flashhill-bootkit-on-netscaler-and-coldstart (publisher not cited, dated after its last update)]
2026-12-22 16:12Z | Security Boulevard | securityboulevard.com | ARTEX and the New Clock Speed of Cyber Risk
2026-12-22 15:10Z | TMCnet | tmcnet.com | ThreatBook Launches Hong Kong Edition of RedAgents, With up to 3 Times the Capability of ARTEX
2026-12-22 12:55Z | SOCRadar | socradar.io | Ivanti ITSM Breach: Storm-3429 Hits Microsoft 365 Tenants → https://socradar.io/blog/ivanti-itsm-breach-storm-3429-microsoft-365/
2026-12-22 12:32Z | NewsBreak: Local News & Alerts | newsbreak.com | Microsoft Links Ivanti Credential Abuse to Suspected AI-Assisted Storm-3429 Campaign
2026-12-22 12:17Z | GBHackers News | gbhackers.com | ARTEX and Hermes AI Agents Target Over 130 US and European Aerospace and Defense Suppliers → https://gbhackers.com/artex-and-hermes-ai-agents/
2026-12-22 08:59Z | www.marketscreener.com | marketscreener.com | Artex Industrial Investment Receives Enforcement Order Over SAR101 Million Al-Reef Sugar Loan Guarantee
2026-12-22 08:50Z | SecNews.gr | secnews.gr | Storm-3429: Microsoft links Ivanti attack to AI tools → https://www.secnews.gr/761119/storm-3429-ivanti-microsoft-ai-epithesi/
2026-12-22 06:08Z | Rescana | rescana.com | Ivanti Cloud ITSM Security Incident and Storm-3429 Entra ID Credential Abuse: Rotate Secrets Now

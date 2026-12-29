# Your mission (S3)

Which primary technical research in-window changes how a defender reasons about a technique class? Which malware analyses carry detection-relevant behavior? Which new clusters or attribution shifts came from telemetry-holding labs? Did a periodic or annual report land (flag `ANNUAL REPORT — {name}`)? What did the English press report in-window about the names in the organization's threat model (the threat watch closing `slice.S3.md`, where a date beside a name is its lookback), and does any line add a victim, vector, capability, authority statement or attribution the entry lacks? Shape: lab write-ups read in full (never the digest), original investigative reporting. A repackaging of another lab's finding is a lead to that lab.

# Slice S3 — 37 records (window 26 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row). An item marked `[covered? <term> → <entry>]` names a story that in-window entry carries (its parenthesis: whether the entry cites this publisher, and whether the item is dated after the entry's last update): open it only when its title promises a development the entry lacks, which an uncited publisher or a later date makes likely (`coverage_lookup.py check` prints the entry), and when the term is a false match, triage it as new. A mark reading `<CVE> (older entry)` names an entry outside the coverage window that carries the CVE: news on it is most likely a development, an update record on that entry when it clears PD-11.

## akamai-sirt — Akamai Security Intelligence Group [standard/active, new, lookback 26 h, rss, rel B]
url https://feeds.feedburner.com/akamai/blog
probe: new, 1 unseen in-window item(s)
  - 2026-12-28 Web Skimming Is an Old Threat with New Economics <https://www.akamai.com/blog/security/2026/dec/web-skimming-old-threat-new-economics>
notes …only a 1.7 KB fragment of a post body; use WebFetch for full Akamai post bodies. | 2026-10-17 (2026-10-17T0256Z-intel): S3: extract returned a full 10 KB post body; try extract first, WebFetch second.

## checkpoint-research — Check Point Research [standard/active, new, lookback 26 h, rss, rel B]
url https://research.checkpoint.com/ · feed https://research.checkpoint.com/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-28 28th December– Threat Intelligence Report <https://research.checkpoint.com/2026/28th-december-threat-intelligence-report-2/>
notes … rss_url pinned to https://research.checkpoint.com/feed/ (fetch_method is rss but the feed lived only in the notes, so it never reached the research slice). (2026-09-29 operator-directed setup review)

## crowdstrike — CrowdStrike Threat Research [standard/active, new, lookback 26 h, rss, rel B]
url https://www.crowdstrike.com/en-us/blog/category.counter-adversary-operations/ · feed https://www.crowdstrike.com/en-us/blog/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-28 CrowdStrike Named a Visionary Leader in Two 2026 Frost Radar&trade; Reports for Exposure Management <https://www.crowdstrike.com/en-us/blog/crowdstrike-leader-frost-radar-exposure-management/>
notes …). The probe keeps the dated all-blog feed, which carries product posts too. The health check now judges a titles-only feed by this same-host page, so the standing irrelevant verdict was a false flag.

## csa-labs — Cloud Security Alliance — Lab Space (Research Notes) [standard/active, new, lookback 26 h, bridge, rel C]
url https://labs.cloudsecurityalliance.org/research/ · recipe `sitemap https://labs.cloudsecurityalliance.org/news-sitemap.xml --prefix https://labs.cloudsecurityalliance.org/research/`
probe: new, 9 unseen in-window item(s)
  - 2026-12-28 Frontier Ready Digest - 28 December 2026 <https://labs.cloudsecurityalliance.org/research/frontier-ready-digest-20261228/>
  - 2026-12-28 Frontier Ready Daily - 28 December 2026 <https://labs.cloudsecurityalliance.org/research/frontier-ready-daily-20261228/>
  - 2026-12-28 CISO Daily Briefing - December 28, 2026 <https://labs.cloudsecurityalliance.org/research/alt-ciso-briefing-2026-12-28/>
  - 2026-12-28 CISO Daily Briefing - December 28, 2026 <https://labs.cloudsecurityalliance.org/research/ciso-daily-briefing-20261228/>
  - 2026-12-28 Assistant Memory as Ad Signal: Meta Muse Interests and Agentic Privacy <https://labs.cloudsecurityalliance.org/research/csa-research-note-ai-assistant-memory-cross-product-sharing/>
  - 2026-12-28 Correlated Misbehavior: Model Monoculture and Agent Control Limits <https://labs.cloudsecurityalliance.org/research/csa-research-note-model-monoculture-correlated-agent-misbeha/>
  - 2026-12-28 Signed but Redirected: The Adoptium CI Secret Leak and Listing Forgery <https://labs.cloudsecurityalliance.org/research/csa-research-note-adoptium-temurin-ci-secret-leak-signed-lis/>
  - 2026-12-28 When Contacts Only Isn&#039;t a Boundary: Zero-Click AirDrop Impersonation (CVE-2026-114015) <https://labs.cloudsecurityalliance.org/research/csa-research-note-airdrop-zero-click-certificate-impersonati/> [covered? CVE-2026-114015 → 2026-12-25/cve-2026-114015-apple-tls-certificate-flaw-turned (publisher not cited, dated after its last update)]
  - 2026-12-28 Silent Fixes in the Trust Layer: wolfSSL mTLS Bypasses Without CVEs <https://labs.cloudsecurityalliance.org/research/csa-research-note-wolfssl-mtls-bypass-no-cve-20261228-csa-st/>
notes …e health check reads it inside the container (extract+direct), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## cyberscoop — CyberScoop [standard/active, new, lookback 26 h, rss, rel B]
url https://cyberscoop.com/ · feed https://cyberscoop.com/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-28 Google is putting crypto-cracking guardrails on Gemini <https://cyberscoop.com/google-gemini-carbon-neon-cryptography-guardrails-pqc/>
notes …26-09-29: rss_url pinned to https://cyberscoop.com/feed/ (fetch_method is rss but the feed lived only in the notes, so it never reached the research slice). (2026-09-29 operator-directed setup review)

## darkreading — Dark Reading [standard/active, new, lookback 26 h, rss, rel C]
url https://www.darkreading.com/rss.xml
probe: new, 2 unseen in-window item(s)
  - 2026-12-28 A Tour of Hacktivism in the United States <https://www.darkreading.com/cyber-risk/tour-of-hacktivism-united-states>
  - 2026-12-28 Re-Evaluating the Cyber Crystal Ball: Did 2026 Live Up to Expectations? <https://www.darkreading.com/threat-intelligence/cyber-crystal-ball-2026-expectation>
notes …se the feed and pivot to the named primaries instead. | 2026-11-23 run (2026-11-23T0355Z-intel): extract falls through to the metered reader rung; prefer the feed item text where it carries the story.

## elastic-seclabs — Elastic Security Labs [standard/active, new, lookback 26 h, rss, rel B]
url https://www.elastic.co/security-labs · feed https://www.elastic.co/security-labs/rss/feed.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-28 How we traced an AWS intrusion to three CyberStrikeAI hosts <https://www.elastic.co/security-labs/threat-command/cyberstrikeai-aws-intrusion-infrastructure>
notes …urity-report) that links the full PDF; read the PDF with `fetch_source.py pdf`. Fires of 2026-11-0x dropped the November threats, etc. report as landing-page-only; the audit recovered it from the PDF.

## group-ib — Group-IB [standard/active, new, lookback 26 h, rss, rel B]
url https://www.group-ib.com/blog/ · feed https://www.group-ib.com/blog/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-28 CaravanCrawler: AI Agents Break Into Systems Across Uzbekistan in 16 Hours <https://www.group-ib.com/blog/caravancrawler-ai-agents-uzbekistan/>
notes …relay research this run; blog RSS at https://www.group-ib.com/blog/rss.xml parsed cleanly and the article body was reachable via `fetch_source.py url`. | 2026-09-30 intel run: RSS confirmed (8 items).

## hackernews — The Hacker News [standard/active, new, lookback 26 h, rss, rel C]
url https://feeds.feedburner.com/TheHackersNews · feed https://feeds.feedburner.com/TheHackersNews
probe: new, 9 unseen in-window item(s), 1 already cited, 1 triaged and dropped by an earlier fire (`--items hackernews` lists them)
  - 2026-12-29 mailcow Warns of Attacks Targeting SOGo Flaw That Can Expose Every Mailbox on a Server <https://thehackernews.com/2026/12/mailcow-warns-of-attacks-targeting-sogo.html>
  - 2026-12-28 ⚡ Recap: iPhone 0-Day, Halo2Shell, Uncensored AI Models, W3C Breach, Coinbase Hack and More <https://thehackernews.com/2026/12/recap-iphone-0-day-halo2shell.html>
  - 2026-12-28 React2Shell Attacker Steals LiteLLM Master Key, Creates Virtual Key With $1 Million Budget <https://thehackernews.com/2026/12/react2shell-attacker-steals-litellm.html>
  - 2026-12-28 Hackers Backdoor 9 AdalFlow Releases on PyPI With Stealer That Can Survive Uninstallation <https://thehackernews.com/2026/12/nine-backdoored-adalflow-releases-on.html>
  - 2026-12-28 CryRaster Hides 64 MB Windows Installer for CryBound RAT in npm Package's SVG Logo <https://thehackernews.com/2026/12/cryraster-hides-64-mb-windows-installer.html>
  - 2026-12-28 Google Bans Use of Gemini to Crack Encryption Following OpenAI and Anthropic <https://thehackernews.com/2026/12/google-bans-use-of-gemini-to-crack.html>
  - 2026-12-28 Critical Cacti Flaw Lets Attackers Create Admin Accounts Without Logging In on Some Nginx Setups <https://thehackernews.com/2026/12/critical-cacti-flaw-lets-attackers.html>
  - 2026-12-28 Intruder Breached Mistral AI's Vibe Sandboxes, Exposure of Customer Code and Secrets Unresolved <https://thehackernews.com/2026/12/intruder-breached-mistral-ais-vibe.html>
  - 2026-12-28 Critical Apache ActiveMQ Flaw Allows Unauthenticated RCE on Brokers with WebSockets Enabled <https://thehackernews.com/2026/12/critical-apache-activemq-flaw-allows.html>
notes …pped at 50 items (about 3.5 days), shorter than a 148 h lookback; supplement with `url https://thehackernews.com/2026/10/` (monthly archive, not strictly newest-first) and read each post with extract.

## helpnetsecurity — Help Net Security [standard/active, new, lookback 26 h, rss, rel C]
url https://www.helpnetsecurity.com/ · feed https://www.helpnetsecurity.com/feed/ · recipe `sitemap https://www.helpnetsecurity.com/news-sitemap.xml`
probe: new, 4 unseen in-window item(s)
  - 2026-12-28 Free open-source scanner finds AWS roles that can make themselves admin <https://www.helpnetsecurity.com/2026/12/28/pathbreak-audit-aws-privilege-escalation/>
  - 2026-12-28 Companies give AI agents human-level access, often without a key security control <https://www.helpnetsecurity.com/2026/12/28/ory-report-firms-ai-agent-permissions/>
  - 2026-12-28 CISOs on when to trust AI, which flaws need fixing first and where money should go <https://www.helpnetsecurity.com/2026/12/28/ciso-cybersecurity-insights-interviews/>
  - 2026-12-28 The old data you delete today could be what AI needs tomorrow <https://www.helpnetsecurity.com/2026/12/28/storage-data-retention/>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## kaspersky-securelist — Kaspersky Securelist (GReAT) [standard/active, new, lookback 26 h, webfetch, rel B, health webfetch-only: read it with `WebFetch`]
url https://securelist.com/ · feed https://securelist.com/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-28 What happens after infection? A look at common C2 communication methods <https://securelist.com/tr/how-malware-communicates-with-c2-servers/122579/>
notes …post of 2026-11-18 was read and dropped as outside the constituency. | 2026-12-25 2026-12-25 platform review: connection reset to the container. WebFetch reads https://securelist.com/feed/ with dates.

## malware-news — malware.news [standard/active, new, lookback 26 h, rss, rel C]
url https://malware.news · feed https://malware.news/latest.rss
probe: new, 30 unseen in-window item(s) · the feed reaches back only to 2026-12-28T10:50Z: read the listing for what the source published between the lookback start and then
  - 2026-12-29 Atom Stealer: a live stealer panel posing as a telecom customer page <https://malware.news/t/atom-stealer-a-live-stealer-panel-posing-as-a-telecom-customer-page/128782>
  - 2026-12-29 MedusaLocker Targets Zebu Share And Wealth Managements Pvt Ltd <https://malware.news/t/medusalocker-targets-zebu-share-and-wealth-managements-pvt-ltd/128781>
  - 2026-12-29 Wasp Ransomware Strikes iTalk Global Communications <https://malware.news/t/wasp-ransomware-strikes-italk-global-communications/128780>
  - 2026-12-29 Wasp Ransomware Strikes Standard Insurance in the Philippines <https://malware.news/t/wasp-ransomware-strikes-standard-insurance-in-the-philippines/128779>
  - 2026-12-29 Wasp Ransomware Strikes Krka Pharma India <https://malware.news/t/wasp-ransomware-strikes-krka-pharma-india/128778>
  - 2026-12-29 TheGentlemen Ransomware Strikes Amkor Technology <https://malware.news/t/thegentlemen-ransomware-strikes-amkor-technology/128777>
  - 2026-12-29 Play Ransomware Strikes Advision Development <https://malware.news/t/play-ransomware-strikes-advision-development/128776>
  - 2026-12-29 Wasp Ransomware Strikes Planned Parenthood of Indiana and Kentucky <https://malware.news/t/wasp-ransomware-strikes-planned-parenthood-of-indiana-and-kentucky/128775>
  - 2026-12-29 Wasp Ransomware Strikes Franklin County Municipal Court Clerk <https://malware.news/t/wasp-ransomware-strikes-franklin-county-municipal-court-clerk/128774>
  - 2026-12-28 QtrStealer: a live “Qatar” stealer panel fed by fake game cheats <https://malware.news/t/qtrstealer-a-live-qatar-stealer-panel-fed-by-fake-game-cheats/128773>
  - 2026-12-28 “I live!” A Christmas Miracle at OpenAI? <https://malware.news/t/i-live-a-christmas-miracle-at-openai/128772>
  - 2026-12-28 Red Console: a new control panel for a stealer called SteamRAT, delivered with XWorm and VenomRAT <https://malware.news/t/red-console-a-new-control-panel-for-a-stealer-called-steamrat-delivered-with-xworm-and-venomrat/128771>
  - … 18 more: `python3 tools/plan_sweep.py <run-id> --items malware-news`
notes …atest.rss caps at 30 items and /c/news.rss fails; `?page=1..9` on latest.rss reaches back about a week (to 2026-10-02). | 2026-10-19 intel run S3: `feed https://malware.news/latest.rss?page=N 30` for N=1..3 reaches back to 2026-10-14 13:00 UTC; each topic summary carries the originating article link. | 2026-11-06 (S3): `feed ...latest.rss?page=N 30` for N=0..6 reaches back to 2026-10-29 12:35 UTC.

## malwarebytes — Malwarebytes Labs [standard/active, new, lookback 26 h, rss, rel B]
url https://www.malwarebytes.com/blog · feed https://www.malwarebytes.com/blog/feed/
probe: new, 2 unseen in-window item(s)
  - 2026-12-28 2026: The year cybercriminals hired an AI workforce <https://www.malwarebytes.com/blog/ai/2026/12/2026-the-year-cybercriminals-hired-an-ai-workforce>
  - 2026-12-28 A week in security (December 21 – December 27) <https://www.malwarebytes.com/blog/news/2026/12/a-week-in-security-december-21-december-27-2>
notes …ews). Reliability HIGH->B, status stays active. | 2026-10-11 quality audit: dated RSS feed on the direct transport, about 20 items per 8 days; for lookbacks beyond a week use the weekly roundup posts.

## securityaffairs — Security Affairs [standard/active, new, lookback 26 h, rss, rel C]
url https://securityaffairs.com/ · feed https://securityaffairs.com/feed
probe: new, 5 unseen in-window item(s)
  - 2026-12-28 Claude Desktop Secretly Collected 136 Device Data Fields, Researchers Find <https://securityaffairs.com/206760/ai/claude-desktop-secretly-collected-136-device-data-fields-researchers-find.html>
  - 2026-12-28 The Hidden Links Between Dataflow Security, Mossad Veterans and Israel’s Cyber Industry <https://securityaffairs.com/206739/intelligence/the-hidden-links-between-dataflow-mossad-veterans-and-israels-cyber-industry.html>
  - 2026-12-28 INTERPOL ‘s Operation HAECHI VII Seizes USD 142 Million, Identifies 5,760 Suspects <https://securityaffairs.com/206725/security/interpol-operation-haechi-vii-seizes-usd-142-million-identifies-5760-suspects.html>
  - 2026-12-28 Cyberattacks Put Banks on Alert as AI Accelerates Threats Against Financial Institutions <https://securityaffairs.com/206713/cyber-crime/cyberattacks-put-banks-on-alert-as-ai-accelerates-threats-against-financial-institutions.html>
  - 2026-12-28 EZTV Hacked: Hundreds of TV Downloads Swapped for Windows Malware <https://securityaffairs.com/206695/hacking/eztv-hacked-hundreds-of-tv-downloads-swapped-for-windows-malware.html>
notes …y outlet; always pivot to the primary advisory it links. Status stays active. | 2026-11-02 intel run (S3): rss_url pinned to https://securityaffairs.com/feed; `?paged=N` pages back ten items per page.

## securityweek — SecurityWeek [standard/active, new, lookback 26 h, rss, rel B]
url https://www.securityweek.com/ · feed https://www.securityweek.com/feed/
probe: new, 6 unseen in-window item(s)
  - 2026-12-28 Mistral AI Discloses Security Breach Affecting Vibe Users <https://www.securityweek.com/mistral-ai-discloses-security-breach-affecting-vibe-users/>
  - 2026-12-28 UK Telecommunications Company Vodafone Says Digital Business Hit by a Cyberattack <https://www.securityweek.com/uk-telecommunications-company-vodafone-says-digital-business-hit-by-a-cyberattack/>
  - 2026-12-28 Blackboard Breach Triggers Global Learning Platform Outage <https://www.securityweek.com/blackboard-breach-triggers-global-learning-platform-outage/> [covered? blackboard → 2026-12-28/blackboard-lms-unauthorised-access-to-some-customer (publisher not cited, dated after its last update)]
  - 2026-12-28 Dutch Court Bans Sales of Meta Glasses in the Netherlands Over Privacy Concerns <https://www.securityweek.com/dutch-court-bans-sales-of-meta-glasses-in-the-netherlands-over-privacy-concerns/>
  - 2026-12-28 PaperCut NG/MF Zero-Days Exploited in AI-Assisted Attacks <https://www.securityweek.com/papercut-ng-mf-zero-days-exploited-in-ai-assisted-attacks/> [covered? papercut ng → 2026-12-27/cve-2026-94182-papercut-ng-mf-weak-authentication (publisher not cited, dated after its last update); papercut ng → 2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing (publisher not cited, dated after its last update)]
  - 2026-12-28 Canadian Telecom Giant Rogers Discloses Second Data Breach of 2026 <https://www.securityweek.com/canadian-telecom-giant-rogers-discloses-second-data-breach-of-2026/>
notes …d is now rss with that feed; WebFetch stays the fallback for article bodies extract cannot read. | 2026-11-11 run note: the feed is only 10 items deep; a 146 h lookback needs WebFetch of the homepage.

## socradar — SOCRadar (Threat Research Unit) [standard/active, new, lookback 26 h, bridge, rel C]
url https://socradar.io/blog/ · feed https://socradar.io/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-28 Ecuador Registry, eBay, US Sanctions Files, iBUYPOWER, Mouser, Shopify Stores, and Zero-Day Broker <https://socradar.io/blog/ecuador-civil-registry-ebay-ibuypower-mouser/>
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## sophos-xops — Sophos X-Ops (incl. former Secureworks CTU) [standard/active, new, lookback 26 h, rss, rel B]
url https://www.sophos.com/en-us/blog · feed https://www.sophos.com/en-us/blog/feed?id=blt6f15f4f7deaf4242
probe: new, 1 unseen in-window item(s)
  - 2026-12-28 Deepfake Voice Cloning: How the Sophos Red Team Built a Tool to Perform Whaling <https://www.sophos.com/en-us/blog/deepfake-voice-cloning-how-the-sophos-red-team-built-a-tool-to-perform-whaling>
notes … | 2026-12-05 (2026-12-05T0355Z-intel) every sophos.com read timed out again (sweep and a re-probe); egress problem recorded 2026-12-02/03, not content death; read the feed with WebFetch; no demotion.

## therecord — The Record (Recorded Future News) [standard/active, new, lookback 26 h, rss, rel B]
url https://therecord.media/ · feed https://therecord.media/feed · recipe `sitemap https://therecord.media/sitemaps/page-1.xml --prefix https://therecord.media/`
probe: new, 6 unseen in-window item(s) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-28 arizona cyberattack university ai <https://therecord.media/arizona-cyberattack-university-ai>
  - 2026-12-28 cyberattack disrupts access to science journals <https://therecord.media/cyberattack-disrupts-access-to-science-journals>
  - 2026-12-28 cyberattack targets hamburg hacker conference <https://therecord.media/cyberattack-targets-hamburg-hacker-conference>
  - 2026-12-28 krakow poland cyberattack outages <https://therecord.media/krakow-poland-cyberattack-outages>
  - 2026-12-28 coinbase crypto theft cyberattack <https://therecord.media/coinbase-crypto-theft-cyberattack>
  - 2026-12-28 france cyberattack ransomware anubis <https://therecord.media/france-cyberattack-ransomware-anubis>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## unit42 — Palo Alto Networks Unit 42 [standard/active, new, lookback 26 h, rss, rel B]
url https://unit42.paloaltonetworks.com/ · feed https://unit42.paloaltonetworks.com/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-28 Abuse With RMMs: The Needle in a Haystack <https://unit42.paloaltonetworks.com/rmm-abuse-threat-hunting/>
notes …-12-01: the CyberAv3ngers OT staging analysis (2026-11-30) reads in full with `extract` and is the primary of the published entry 2026-12-01/unit42-cyberav3ngers-tgr-sta-1128-vps-staging-exposed-plcs.

## symantec-security-com — Symantec / Broadcom (Threat Hunter Team) [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.security.com/threat-intelligence · feed https://www.security.com/rss/v1/blogs/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-28 2027, Year of the Defender <https://www.security.com/expert-perspectives/2027-year-defender>
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## theregister-security-feed — The Register, Security (discovery feed) [standard/active, new, lookback 26 h, rss, rel C]
url https://www.theregister.com/security/ · feed https://www.theregister.com/security/headlines.atom
probe: new, 3 unseen in-window item(s)
  - 2026-12-28 Anthropic under fire for hoovering up metadata on Claude users <https://www.theregister.com/security/2026/12/28/anthropic-under-fire-for-hoovering-up-metadata-on-claude-users/5318502>
  - 2026-12-28 Starlink praised for quick patch of RCE vuln in Dishy terminal <https://www.theregister.com/security/2026/12/28/starlink-praised-for-quick-patch-of-rce-vuln-in-dishy-terminal/5318495>
  - 2026-12-28 Hollywood-style cyberattacks became a reality in 2026, thanks to AI <https://www.theregister.com/security/2026/12/28/hollywood-style-cyberattacks-became-a-reality-in-2026-thanks-to-ai/5318335>
notes …strip tags, or WebFetch. | 2026-12-19 S3 on the 12-19 fire: article pages answer extract with a Tollbit redirect and no body. WebFetch on the tollbit.theregister.com redirect URL returned the article.

## previdian — Previdian (exploitation intelligence) [standard/active, new, lookback 26 h, bridge, rel C]
url https://previdian.com/CVE-2026-21589 · recipe `sitemap https://previdian.com/ --prefix https://previdian.com/CVE-`
probe: new, 2 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  CVE-2026-139968 Six Apart Movable Type, Movable Type Advanced, Movable Type Premium, Movable Type Premium Advanced Edition · CISA 2026-12-28 Recorded 2 days before CISA KEV <https://previdian.com/CVE-2026-139968> [covered? CVE-2026-139968 → 2026-12-24/cve-2026-125615-and-cve-2026-144980-movable-type-os-command (publisher not cited)]
  -  CVE-2026-152654 SonicWall SMA1000 · CISA 2026-12-28 Recorded 10 days before CISA KEV <https://previdian.com/CVE-2026-152654> [covered? CVE-2026-152654 → 2026-12-18/cve-2026-152654-sonicwall-sma-1000-management-api (publisher not cited)]
notes …(platform review, v4.96): health_cmd set so the planner probes this record mechanically, tested live: the homepage's recent per-CVE pages read as an undated sitemap (its sitemap-kevs.xml answers 403).

## stepsecurity-blog — StepSecurity [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.stepsecurity.io/blog · feed https://www.stepsecurity.io/blog/rss.xml
probe: new, 2 unseen in-window item(s)
  - 2026-12-28 Ansible Galaxy Compromise: What We Verified Across 1,026 Collection Versions, and How to Check Your Exposure <https://www.stepsecurity.io/blog/ansible-galaxy-compromise-what-we-verified-how-to-check-exposure>
  - 2026-12-28 0chain CI Incident: Secret Dumping Workflows Targeted Self Hosted Runners Across 13 Repositories <https://www.stepsecurity.io/blog/0chain-ci-incident-self-hosted-runner-secrets>
notes …st 2026-10-28); use it instead of the dateless Webflow listing. | 2026-11-23 run (2026-11-23T0355Z-intel): feed pubDates are batch timestamps; judge an item date from the extracted page, not the feed.

## blick-ch — Blick [standard/active, new, lookback 26 h, rss, rel C]
url https://www.blick.ch/wirtschaft/ · feed https://www.blick.ch/schweiz/rss.xml
probe: new, 13 unseen in-window item(s)
  - 2026-12-28 Video zeigt die Demo gegen die USA in Zürich <https://www.blick.ch/schweiz/zuerich/nach-us-militaerschlaegen-zahlreiche-demonstrationen/lrd1qyx>
  - 2026-12-28 Solidaritäts-Kundgebung für Kuba <https://www.blick.ch/schweiz/bern/proteste-gegen-us-angriff-auf-kuba-in-bern/drqtbw1>
  - 2026-12-28 Teenie aus der Schweiz begeht in Lörrach (D) Fahrerflucht <https://www.blick.ch/schweiz/basel/loerrach-fahrer-aus-der-schweiz-nach-unfallflucht-gefasst/6z3w6sf>
  - … 10 more: `python3 tools/plan_sweep.py <run-id> --items blick-ch`
notes …l returned the ten newest items with pubDate and link verbatim, so read the feed through WebFetch while the container is refused. Switch fetch_method to webfetch only if the 403 persists across fires.

## gitguardian — GitGuardian (blog) [standard/candidate, new, lookback 26 h, rss, rel B]
url https://blog.gitguardian.com/ · feed https://blog.gitguardian.com/rss/
probe: new, 2 unseen in-window item(s)
  - 2026-12-28 Why Not Just Use an LLM to Detect Secrets? <https://blog.gitguardian.com/llm-detect-secrets/>
  - 2026-12-28 Docker Security Best Practices: A Cheat Sheet for Secure Containers <https://blog.gitguardian.com/how-to-improve-your-docker-containers-security-cheat-sheet/>
notes …covered the publisher). Feed `feed https://blog.gitguardian.com/rss/` reads directly with dated items; most posts are product content, so judge each item. Candidate: promote after 3 contributing runs.

## blackpoint-cyber — Blackpoint Cyber (Adversary Pursuit Group) [standard/active, new, lookback 26 h, bridge, rel B]
url https://blackpointcyber.com/blog/ · recipe `sitemap https://blackpointcyber.com/bp_resources-sitemap.xml --prefix https://blackpointcyber.com/blog/`
probe: new, 3 unseen in-window item(s) — 8 pages carry the lastmod 2026-12-28, a site-wide re-save rather than 8 new posts (5 listed by an earlier fire's probe and left out): take each post's date from the listing page before triaging (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-28 packaging your pricing for simplified selling the msps guide <https://blackpointcyber.com/blog/packaging-your-pricing-for-simplified-selling-the-msps-guide/>
  - 2026-12-28 what is business email compromise <https://blackpointcyber.com/blog/what-is-business-email-compromise/>
  - 2026-12-28 what is lateral movement <https://blackpointcyber.com/blog/what-is-lateral-movement/>
notes …so the planner probes the lastmod dates of /blog/ URLs and skips the record when nothing changed in its lookback (1325Z retro R2). Titles are slugs and lastmod is a change date, never a citation date.

## unit42-timely-threat-intel — Palo Alto Networks Unit 42 timely threat intel (GitHub) [standard/active, new, lookback 26 h, bridge, rel B]
url https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel · feed https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commits/main.atom
probe: new, 8 unseen in-window item(s)
  - 2026-12-28 Update 2026-12-28-Tracking-Shared-Infrastructure-Across-TRON-Wallet-L… <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/74d3d02b7cd258ecff9ac8a7d050958c1995d617>
  - 2026-12-28 Add files via upload <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/1b942aaf6ed28e8242ed2447a4bb8b0436c2ec2f>
  - 2026-12-28 Update 2026-12-28-Trojanized-gaming-console-emulators.txt <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/a2145a646e64899a65c20fdfc017c4f494b0ecc4>
  - 2026-12-28 Update 2026-12-28-Trojanized-gaming-console-emulators.txt <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/dd9ee6da185a1516c9a10e4c55df789377894278>
  - 2026-12-28 Update 2026-12-28-Trojanized-gaming-console-emulators.txt <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/307bb2cab828676e17ba3ab75df68d80d5719849>
  - 2026-12-28 Add files via upload <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/6040b38579f382754da3a92e99f6fcdba76e0ba5>
  - 2026-12-28 Update 2026-12-22-(Tuesday)-Remus-Stealer-Activity.txt <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/3ffe5714ce3bf01870f0299fdbc479254a747aa8>
  - 2026-12-28 Update 2026-12-23-ClickFix-wave-uses-dual-loaders.txt <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/55cf342aabc9eabbf514f54ddb65ec229d14dfc6>
notes …andidates stay in the sweep. | 2026-12-18 (2026-12-18T0355Z-intel): promoted candidate to active, cited by published entries from 3 distinct runs (latest 2026-12-02T0355Z-intel; sources.promotion_due)

## eaton-works — Eaton Works (eaton-works.com) [standard/candidate, rotation, lookback 49 h, bridge, rel B]
url https://eaton-works.com
notes …Added 2026-12-12T0356Z-intel: primary for the God Mode at the Border immigration-systems disclosure. The homepage extract lists posts without hrefs; `fetch_source.py url --grep '<slug>' https://eaton-works.com/` returns the post path.

## f6-press-releases — F6 press releases (Russian incident-response vendor) [standard/candidate, rotation, lookback 49 h, webfetch, rel B, health webfetch-only: read it with `WebFetch`]
url https://www.f6.ru/media-center/press-releases/
notes …E-2026-76466 (2026-11-18) with a log marker and stop-gap, which S1 and S3 both reached only through relays until `extract` read it. Russian; translate. | 2026-12-06 `extract https://www.f6.ru/media-center/press-releases/` (jina) lists Russian-dated releases inline. | 2026-12-25 2026-12-25 platform review: connection reset to the container. WebFetch reads the listing with dates (newest 2026-12-24).

## forescout-research — Forescout Research, Vedere Labs [standard/active, rotation, lookback 49 h, webfetch, rel B, health webfetch-only: read it with `WebFetch`]
url https://www.forescout.com/blog/ · feed https://www.forescout.com/feed
probe: failed — feed unreadable: direct=(upstream HTTP 403), the reader was not tried (--no-jina)
  the host refuses or stalls this container: read the listing with `WebFetch` (the record's fetch method, outbound-links template), and each post with `extract` first
notes …the probe reads this record every fire instead of waiting for rotation (10 dated items, newest 2026-12-01). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts. | 2026-12-25 2026-12-25 platform review: HTTP 403 to the container. WebFetch reads https://www.forescout.com/feed with dates (newest 2026-12-21), which the undated listing lacks.

## johnjean — John JEAN (johnjean.io) [standard/candidate, rotation, lookback 49 h, bridge, rel B]
url https://johnjean.io/advisories/
notes …Added 2026-12-23T0355Z-intel: independent researcher advisories, primary for the Proxmox console-to-root flaws of 2026-12-22; reads with fetch_source.py extract.

## nethemba — Nethemba [standard/candidate, rotation, lookback 49 h, bridge, rel B]
url https://nethemba.com · feed https://nethemba.com/feed/
probe: stale-feed — 2026-10-19
notes …osts. | 2026-12-17 2026-12-17T0355Z-intel: every transport failed (direct connection reset by peer, trafilatura no body, jina pool out of credit); feed and article pages unreachable this fire. Re-probe next fire. | 2026-12-19 2026-12-19T0355Z-intel: health sweep read relevant content by direct transport again (previous fire: every transport failed), so fetch_method restored from blocked to bridge.

## nict-cynex-lettice — NICT CYNEX (LETTICE threat-intelligence analysis team) [standard/candidate, rotation, lookback 49 h, bridge, rel A]
url https://cynex.nict.go.jp/library/
notes …(2026-11-01T1312Z-audit): G3 recipe: `extract` and WebFetch return a JS shell; only `jina https://cynex.nict.go.jp/library/` returns the dated item list, so this source spends reader credit. | 2026-11-16 (intel): `python3 tools/fetch_source.py url https://cynex.nict.go.jp/js/data/library-results.json --direct` returns the full dated item list without reader credit; newest item then was 2026-10-13.

## onlinereports — OnlineReports (onlinereports.ch, Basel regional news) [standard/candidate, rotation, lookback 49 h, bridge, rel B]
url https://onlinereports.ch
notes …Added 2026-12-19T0355Z-intel: first outlet with the University of Basel statement and the Basel-Landschaft cantonal-administration incident; regional public-body incidents of Basel-Stadt and Basel-Landschaft. Reads with extract.

## trellix — Trellix Blogs [standard/active, rotation, lookback 49 h, bridge, rel B]
url https://www.trellix.com/blogs/
notes …th sweep filed a needs-content-fix repair order for a known wall. WebFetch reads outside the container, the health check now reports the record as webfetch-only, and extract stays worth a try first. | 2026-12-14 2026-12-14 (S3): extract of the blogs listing reads it (dates_in_text lists the newest post, 2026-12-08) while WebFetch now returns 403, so extract first; the webfetch-only mark was stale.

## ahnlab-asec — AhnLab ASEC [standard/active, rotation, lookback 26 h, webfetch, rel B, health webfetch-only: read it with `WebFetch`]
url https://asec.ahnlab.com/en/ · feed https://asec.ahnlab.com/en/feed/
probe: failed — feed unreadable: direct=(upstream HTTP 403), the reader was not tried (--no-jina)
  the host refuses or stalls this container: read the listing with `WebFetch` (the record's fetch method, outbound-links template), and each post with `extract` first
notes …back for a page that comes back walled. | 2026-12-03 (platform review, v4.64): fetch_method bridge, not rss: the feed reads only through the reader, while extract reads the listing and the posts directly. | 2026-12-25 2026-12-25 platform review: HTTP 403 to the container on page, feed and sitemap, reader out of credit. WebFetch reads https://asec.ahnlab.com/en/feed/ with dates (newest 2026-12-22).

## atos-trc — Atos Threat Research Center (atos.ai) [standard/candidate, rotation, lookback 26 h, webfetch, rel B]
url https://www.atos.ai/en/news-insights/blog
notes …Added 2026-12-27T0355Z-intel: its 2026-12-22 Rhysida agent-framework report was the primary of an entry. The blog listing is a general corporate hub that `extract` reads with dates; threat research posts link a PDF report that `pdf` reads.

## Active-threat press watch (run by the planner: Google News, US edition, event terms in the home country's edition too)
Headlines naming threats and upcoming events from the organization's threat model (searched: ranked: ARTEX, PHP2Shell, Akira, Rhysida, ShinyHunters; new or rising: Ven0m, m00nservice, LeaderboardCoup from 12-22; home, rotating: Dire Wolf from 12-22, Secret Blizzard from 12-22; event: WEF Davos, World Economic Forum Davos, Weltwirtschaftsforum Davos). A name with a date was not searched by the last fire: its headlines reach back to that day, which is its lookback. Each line is a candidate development on a covered story: drill it only for what its entry lacks (a new victim or victim class, a new vector, CVE or capability, an authority statement or attribution), claim it first and pivot to the primary (the authority, the lab, the victim). A line that names a government or critical-infrastructure victim gets a ledger note with its disposition.
22 article(s) an earlier fire's agents already saw are left out.
2026-12-29 03:36Z | CyberSecurityNews | cybersecuritynews.com | Orlando Health Confirms ARTEX AI Cyberattack Disrupted Hospital IT and Patient Records → https://cybersecuritynews.com/orlando-health-artex-cyberattack/
2026-12-29 01:50Z | Breitbart | breitbart.com | Florida Healthcare System Battles Cyberattack Powered by China’s ‘Artex’ AI Hacking Tool → https://www.breitbart.com/tech/2026/12/28/florida-healthcare-system-battles-cyberattack-powered-by-chinas-artex-ai-hacking-tool/
2026-12-28 20:30Z | HackerNoon | hackernoon.com | ARTEX and the Rise of Attacks That Remember
2026-12-23 23:17Z | TOKENPOST | tokenpost.com | LeaderboardCoup Campaign Adds Windows Backdoor to 17 AI Coding Skills [covered? leaderboardcoup → 2026-12-22/leaderboardcoup-about-9-100-malicious-ai-agent-skills (dated after its last update)]
2026-12-23 23:11Z | SiliconANGLE | siliconangle.com | LeaderboardCoup floods skills.sh with about 10,000 fake AI coding agent skills [covered? leaderboardcoup → 2026-12-22/leaderboardcoup-about-9-100-malicious-ai-agent-skills (dated after its last update)]
2026-12-23 14:02Z | Vietnam.vn | vietnam.vn | LeaderboardCoup: 10,000 fake AI skills on skills.sh contain malware to steal user data. [covered? leaderboardcoup → 2026-12-22/leaderboardcoup-about-9-100-malicious-ai-agent-skills (dated after its last update)]
Beyond the newest 3 per name: ARTEX 6 more, LeaderboardCoup 3 more. Run `news-search` on one of them only when its lines above show a live development.

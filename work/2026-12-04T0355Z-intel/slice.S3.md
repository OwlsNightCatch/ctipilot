# Your mission (S3)

Which primary technical research in-window changes how a defender reasons about a technique class? Which malware analyses carry detection-relevant behavior? Which new clusters or attribution shifts came from telemetry-holding labs? Did a periodic or annual report land (flag `ANNUAL REPORT — {name}`)? Shape: lab write-ups read in full (never the digest), original investigative reporting. A repackaging of another lab's finding is a lead to that lab.

# Slice S3 — 54 records (window 26 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row).

## akamai-sirt — Akamai Security Intelligence Group [standard/active, new, lookback 33 h, rss, rel B]
url https://feeds.feedburner.com/akamai/blog
probe: new, 5 unseen in-window item(s)
  - 2026-12-03 Post-Quantum Cryptography: Move Calmly, with Urgency <https://www.akamai.com/blog/security/2026/dec/post-quantum-cryptography-move-calmly-with-urgency>
  - 2026-12-03 Akamai Finds Bito Flaw That Exposes 950K Installs to Command Execution <https://www.akamai.com/blog/security-research/2026/dec/akamai-bito-flaw-950k-installs-command-execution>
  - 2026-12-03 Signed vs. Signaled: What an AI Agent’s Identity Proves <https://www.akamai.com/blog/security/2026/dec/signed-vs-signaled-what-ai-agent-identity-proves>
  - 2026-12-03 Cyber Monday 2026: The Biggest Shopping Day Was Not the Busiest <https://www.akamai.com/blog/trends/2026/dec/cyber-monday-2026-biggest-day-not-busiest>
  - 2026-12-03 Post-Quantum Readiness: What Akamai Has Deployed and Where to Start <https://www.akamai.com/blog/security/2026/dec/post-quantum-readiness-akamai-deployment>
notes …only a 1.7 KB fragment of a post body; use WebFetch for full Akamai post bodies. | 2026-10-17 (2026-10-17T0256Z-intel): S3: extract returned a full 10 KB post body; try extract first, WebFetch second.

## crowdstrike — CrowdStrike Threat Research [standard/active, new, lookback 35 h, rss, rel B]
url https://www.crowdstrike.com/blog/category/counter-adversary-operations/ · feed https://www.crowdstrike.com/en-us/blog/feed/
probe: new, 3 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items crowdstrike` lists them)
  - 2026-12-03 Preparing for Post-Quantum Cryptography: What Enterprises Can Do Today <https://www.crowdstrike.com/en-us/blog/preparing-for-post-quantum-cryptography/>
  - 2026-12-03 CrowdStrike Named a Leader in the 2026 Frost Radar&trade; for Endpoint Security <https://www.crowdstrike.com/en-us/blog/crowdstrike-leader-in-2026-frost-radar-endpoint-security/>
  - 2026-12-03 Beyond the Container: Securing Kubernetes from Audit Logs to Runtime <https://www.crowdstrike.com/en-us/blog/securing-kubernetes-falcon-runtime-protection/>
notes …9Z-audit): The feed is only about 10 items deep (about 3 days); check an article's JSON-LD datePublished with `url --direct`, because trafilatura's date on the category page is the last-modified date.

## csa-labs — Cloud Security Alliance — Lab Space (Research Notes) [standard/active, new, lookback 37 h, bridge, rel C]
url https://labs.cloudsecurityalliance.org/research/ · recipe `sitemap https://labs.cloudsecurityalliance.org/news-sitemap.xml --prefix https://labs.cloudsecurityalliance.org/research/`
probe: new, 9 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items csa-labs` lists them) — 9 pages carry the lastmod 2026-12-03, a site-wide re-save rather than 9 new posts: take each post's date from the listing page before triaging
  - 2026-12-03 Frontier Ready Digest - 03 December 2026 <https://labs.cloudsecurityalliance.org/research/frontier-ready-digest-20261203/>
  - 2026-12-03 Frontier Ready Daily - 03 December 2026 <https://labs.cloudsecurityalliance.org/research/frontier-ready-daily-20261203/>
  - 2026-12-03 CISO Daily Briefing - December 3, 2026 <https://labs.cloudsecurityalliance.org/research/alt-ciso-briefing-2026-12-03/>
  - … 6 more: `python3 tools/plan_sweep.py <run-id> --items csa-labs`
notes …e health check reads it inside the container (extract+direct), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## cyberscoop — CyberScoop [standard/active, new, lookback 30 h, rss, rel B]
url https://cyberscoop.com/ · feed https://cyberscoop.com/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-03 Polish prime minister Donald Tusk alleges NSO Group access to eavesdropping <https://cyberscoop.com/poland-tusk-nso-group-pegasus-spyware-access/>
notes …26-09-29: rss_url pinned to https://cyberscoop.com/feed/ (fetch_method is rss but the feed lived only in the notes, so it never reached the research slice). (2026-09-29 operator-directed setup review)

## darkreading — Dark Reading [standard/active, new, lookback 30 h, rss, rel C]
url https://www.darkreading.com/rss.xml
probe: new, 5 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items darkreading` lists them)
  - 2026-12-03 Water Utilities Face Expertise, Funding Drought While Regulators Debate Fixes <https://www.darkreading.com/ics-ot-security/water-utilities-face-expertise-funding-drought>
  - 2026-12-03 Game Consoles, Smartwatches Lurk on Critical Networks <https://www.darkreading.com/ics-ot-security/game-consoles-smartwatches-critical-networks>
  - 2026-12-03 UK to Ban Ransom Payments &amp; Mandate Incident Reporting <https://www.darkreading.com/cybersecurity-operations/uk-ban-ransom-payments-mandate-incident-reporting>
  - 2026-12-03 What We Missed: 1Password Breached Via GitHub Account <https://www.darkreading.com/cyberattacks-data-breaches/what-we-missed-1password-breached-via-github-account>
  - 2026-12-03 Cyberattacks on Ghanaian Banks Spark Fears of 'AI Swarms' <https://www.darkreading.com/cyberattacks-data-breaches/cyberattacks-ghanaian-bank-ai-swarms>
notes …se the feed and pivot to the named primaries instead. | 2026-11-23 run (2026-11-23T0355Z-intel): extract falls through to the metered reader rung; prefer the feed item text where it carries the story.

## elastic-seclabs — Elastic Security Labs [standard/active, new, lookback 35 h, rss, rel B]
url https://www.elastic.co/security-labs · feed https://www.elastic.co/security-labs/rss/feed.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-03 How Elastic’s SOC decided to let AI close 12% of cases on its own <https://www.elastic.co/security-labs/blog/ai-alert-triage-auto-close-soc-cases>
notes …urity-report) that links the full PDF; read the PDF with `fetch_source.py pdf`. Fires of 2026-11-0x dropped the November threats, etc. report as landing-page-only; the audit recovered it from the PDF.

## group-ib — Group-IB [standard/active, new, lookback 42 h, rss, rel B]
url https://www.group-ib.com/blog/ · feed https://www.group-ib.com/blog/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-03 Patchwork Exposed: Revealing the Tradecraft and Operations <https://www.group-ib.com/blog/patchwork-exposed/>
notes …relay research this run; blog RSS at https://www.group-ib.com/blog/rss.xml parsed cleanly and the article body was reachable via `fetch_source.py url`. | 2026-09-30 intel run: RSS confirmed (8 items).

## hackernews — The Hacker News [standard/active, new, lookback 35 h, rss, rel C]
url https://feeds.feedburner.com/TheHackersNews · feed https://feeds.feedburner.com/TheHackersNews
probe: new, 13 unseen in-window item(s) · the 10 with a security word in the title lead, newest first within each group
  - 2026-12-03 Critical 21-Year-Old Linux Kernel Flaw Lets Attackers Bypass Firewalls with Crafted IPv6 Packets <https://thehackernews.com/2026/12/critical-21-year-old-linux-kernel-flaw.html>
  - 2026-12-03 ThreatsDay: AI Attacks Hit 100+ Firms, GPU Root Exploit, Hackers Hack Hackers + 17 More Stories <https://thehackernews.com/2026/12/threatsday-ai-attacks-hit-100-firms-gpu.html>
  - 2026-12-03 Critical CODESYS Flaw Lets Hackers Take Over Industrial Controllers Without a Password <https://thehackernews.com/2026/12/critical-codesys-flaw-lets-hackers-take.html>
  - 2026-12-03 8 Malicious PyPI Packages Use Python Dependencies as Keys to Unlock Hidden Malware <https://thehackernews.com/2026/12/8-malicious-pypi-packages-use-python.html>
  - 2026-12-03 Fake MCP Servers on GitHub Target Claude and Cursor Users with Crypto-Stealing Malware <https://thehackernews.com/2026/12/fake-mcp-servers-on-github-target.html>
  - 2026-12-03 How Hackers Exploit MFA: Webinar Reveals Lessons From 6,000 Real-World Attacks <https://thehackernews.com/2026/12/how-hackers-exploit-mfa-webinar-reveals.html>
  - 2026-12-03 Critical vBulletin Flaw Gets Public Exploit for Unauthenticated Remote Code Execution <https://thehackernews.com/2026/12/critical-vbulletin-flaw-gets-public.html>
  - 2026-12-03 Autonomous AI Hacker Targets Perplexity, Reportedly Breaches Two Other Companies <https://thehackernews.com/2026/12/perplexity-uncovers-autonomous-ai.html>
  - 2026-12-03 Critical JetBrains TeamCity Flaw Lets Attackers Hijack Build Agents Without Authentication <https://thehackernews.com/2026/12/critical-jetbrains-teamcity-flaw-lets.html>
  - 2026-12-03 Iran-Linked Hackers Escalate Campaign Targeting U.S. and U.K. Water and Energy Systems <https://thehackernews.com/2026/12/iran-linked-hackers-escalate-campaign.html>
  - 2026-12-03 Lunex Stealer Targets European Hospitality Firms With Fake Google Translate Extension <https://thehackernews.com/2026/12/lunex-stealer-targets-european.html>
  - 2026-12-03 Patches Take Weeks, Here's What to Do Until Then <https://thehackernews.com/2026/12/patches-take-weeks-heres-what-to-do.html>
  - … 1 more: `python3 tools/plan_sweep.py <run-id> --items hackernews`
notes …pped at 50 items (about 3.5 days), shorter than a 148 h lookback; supplement with `url https://thehackernews.com/2026/10/` (monthly archive, not strictly newest-first) and read each post with extract.

## helpnetsecurity — Help Net Security [standard/active, new, lookback 26 h, rss, rel C]
url https://www.helpnetsecurity.com/ · feed https://www.helpnetsecurity.com/feed/ · recipe `sitemap https://www.helpnetsecurity.com/news-sitemap.xml`
probe: new, 16 unseen in-window item(s) — 16 pages carry the lastmod 2026-12-03, a site-wide re-save rather than 16 new posts: take each post's date from the listing page before triaging
  - 2026-12-03 Critical TeamCity flaw lets unauthenticated attackers pose as build agents, grab secrets (CVE-2026-136858) <https://www.helpnetsecurity.com/2026/12/03/teamcity-vulnerability-cve-2026-136858-fixed/>
  - 2026-12-03 UK to ban ransomware payments for public sector, critical infrastructure orgs <https://www.helpnetsecurity.com/2026/12/03/uk-ransomware-payments-ban/>
  - 2026-12-03 pCloud Pass breach reached deeper than first disclosed <https://www.helpnetsecurity.com/2026/12/03/pcloud-pass-breach-encrypted-vault-data/>
  - … 13 more: `python3 tools/plan_sweep.py <run-id> --items helpnetsecurity`
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## huntress — Huntress Labs [standard/active, new, lookback 30 h, rss, rel B]
url https://www.huntress.com/blog · feed https://www.huntress.com/blog/rss.xml
probe: new, 2 unseen in-window item(s)
  - 2026-12-03 Operation Broken Ledger: Scrambaiters Take on Cybercrime <https://www.huntress.com/blog/operation-broken-ledger>
  - 2026-12-03 M365 Device Code Phishing Campaign Leads to Hundreds of Rogue Entra ID Registrations <https://www.huntress.com/blog/device-code-phishing-m365-registrations>
notes …dates inside; re-read it for later updates. | 2026-11-13 run: the RSS lags the site; after the feed, WebFetch https://www.huntress.com/blog (it showed the 2026-11-12 device-code post the feed lacked).

## infosec-magazine — Infosecurity Magazine [standard/active, new, lookback 37 h, rss, rel C]
url https://www.infosecurity-magazine.com/rss/news/
probe: new, 6 unseen in-window item(s), 2 triaged and dropped by an earlier fire (`--items infosec-magazine` lists them)
  - 2026-12-03 Lunex Stealer Targets European Hospitality With New Script Chain <https://www.infosecurity-magazine.com/news/lunex-stealer-hospitality-script/>
  - 2026-12-03 Ransomware Attacks Hit Record Monthly High in November <https://www.infosecurity-magazine.com/news/ransomware-attacks-record-november/>
  - 2026-12-03 UK Plans Ransomware Payment Ban and Mandatory Reporting For Firms <https://www.infosecurity-magazine.com/news/uk-ransomware-payment-ban-1/>
  - 2026-12-03 AI-Powered Attacker Bombards Perplexity with 48,000 Requests in Just 13 Minutes <https://www.infosecurity-magazine.com/news/attacker-bombards-perplexity-ai/>
  - 2026-12-03 UK Government Backs Ofcom Crackdown on Social Media Fraud <https://www.infosecurity-magazine.com/news/government-ofcom-crackdown-social/>
  - 2026-12-03 NSA Calls for “Immediate” Transition to Post-Quantum Cryptography <https://www.infosecurity-magazine.com/news/nsa-immediate-postquantum/>
notes …d — RSS and article WebFetch both work.. | 2026-07-05 admiralty audit: C — reputable trade press, mostly re-reporting with some original interviews; corroborate before acting. MEDIUM->C, stays active.

## jamf-threat-labs — Jamf Threat Labs [standard/active, new, lookback 50 h, rss, rel B]
url https://www.jamf.com/blog/category/jamf-threat-labs/ · feed https://www.jamf.com/blog/rss/
probe: new, 1 unseen in-window item(s)
  - 2026-12-02 Legislation limits screen time. But is “time” the best measure? <https://www.jamf.com/blog/screen-time-legislation-for-schools/>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## kaspersky-securelist — Kaspersky Securelist (GReAT) [standard/active, new, lookback 42 h, rss, rel B]
url https://securelist.com/ · feed https://securelist.com/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-03 From EAGERBEE to PhantomNet 2026: tracing the links between backdoors and the HelloNet campaign in attacks on Russia <https://securelist.com/eagerbee-phantomnet-2026-backdoors-hellonet/122145/>
notes …-intel): surfaced Operation ShadowCloud (GitDoor, GraphDoor; published as an entry) from the 168 h lookback; the AuditTeam/OpsAgent post of 2026-11-18 was read and dropped as outside the constituency.

## kela-cyber — KELA Cybercrime Threat Intelligence [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.kelacyber.com/blog/ · recipe `sitemap https://www.kelacyber.com/resources/academy/sitemaps/sitemap-blog.xml --prefix https://www.kelacyber.com/blog/`
probe: new, 9 unseen in-window item(s), 12 triaged and dropped by an earlier fire (`--items kela-cyber` lists them) — 91 pages carry the lastmod 2026-12-03, a site-wide re-save rather than 91 new posts (88 listed by an earlier fire's probe and left out): take each post's date from the listing page before triaging (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-04 new russian speaking forum a new place for raas <https://www.kelacyber.com/blog/new-russian-speaking-forum-a-new-place-for-raas/>
  - 2026-12-04 understanding the infostealer epidemic <https://www.kelacyber.com/blog/understanding-the-infostealer-epidemic/>
  - 2026-12-04 one attackers trash is another attackers treasure 2 <https://www.kelacyber.com/blog/one-attackers-trash-is-another-attackers-treasure-2/>
  - … 6 more: `python3 tools/plan_sweep.py <run-id> --items kela-cyber`
notes …e health check reads it inside the container (extract+direct), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## malware-news — malware.news [standard/active, new, lookback 26 h, rss, rel C]
url https://malware.news · feed https://malware.news/latest.rss
probe: new, 30 unseen in-window item(s) · the feed reaches back only to 2026-12-03T16:30Z: read the listing for what the source published between the lookback start and then
  - 2026-12-04 ISC Stormcast For Friday, December 4th, 2026 https://isc.sans.edu/podcastdetail/10204, (Fri, Dec 4th) <https://malware.news/t/isc-stormcast-for-friday-december-4th-2026-https-isc-sans-edu-podcastdetail-10204-fri-dec-4th/127930>
  - 2026-12-04 Akira Ransomware Targets Phoenix Business Solutions <https://malware.news/t/akira-ransomware-targets-phoenix-business-solutions/127929>
  - 2026-12-04 Qilin Ransomware Attack on Newcon Builders <https://malware.news/t/qilin-ransomware-attack-on-newcon-builders/127928>
  - 2026-12-04 Qilin Ransomware Group Targets Effico Servicios in Spain <https://malware.news/t/qilin-ransomware-group-targets-effico-servicios-in-spain/127927>
  - 2026-12-04 Booba Team Targets St Francis Borgia Catholic in Ransomware Attack <https://malware.news/t/booba-team-targets-st-francis-borgia-catholic-in-ransomware-attack/127926>
  - 2026-12-04 Booba Team Strikes City of Robinson in Ransomware Attack <https://malware.news/t/booba-team-strikes-city-of-robinson-in-ransomware-attack/127925>
  - 2026-12-04 Booba Team Strikes Lincoln Pediatric Dentistry in Ransomware Attack <https://malware.news/t/booba-team-strikes-lincoln-pediatric-dentistry-in-ransomware-attack/127924>
  - 2026-12-04 Booba Team Strikes Dover Township in Ransomware Attack <https://malware.news/t/booba-team-strikes-dover-township-in-ransomware-attack/127923>
  - 2026-12-04 Everest Ransomware Attack on Cobo Group <https://malware.news/t/everest-ransomware-attack-on-cobo-group/127922>
  - 2026-12-04 Qilin Ransomware Attack on Di Gennaro <https://malware.news/t/qilin-ransomware-attack-on-di-gennaro/127921>
  - 2026-12-04 Bravox Targets CsBe Bern in Ransomware Attack <https://malware.news/t/bravox-targets-csbe-bern-in-ransomware-attack/127920>
  - 2026-12-04 Everest Ransomware Strikes Roosevelt & Cross <https://malware.news/t/everest-ransomware-strikes-roosevelt-cross/127919>
  - … 18 more: `python3 tools/plan_sweep.py <run-id> --items malware-news`
notes …atest.rss caps at 30 items and /c/news.rss fails; `?page=1..9` on latest.rss reaches back about a week (to 2026-10-02). | 2026-10-19 intel run S3: `feed https://malware.news/latest.rss?page=N 30` for N=1..3 reaches back to 2026-10-14 13:00 UTC; each topic summary carries the originating article link. | 2026-11-06 (S3): `feed ...latest.rss?page=N 30` for N=0..6 reaches back to 2026-10-29 12:35 UTC.

## malwarebytes — Malwarebytes Labs [standard/active, new, lookback 38 h, rss, rel B]
url https://www.malwarebytes.com/blog · feed https://www.malwarebytes.com/blog/feed/
probe: new, 3 unseen in-window item(s)
  - 2026-12-03 Android 17 update fixes flaws that require no user interaction <https://www.malwarebytes.com/blog/bugs/2026/12/android-17-update-fixes-flaws-that-require-no-user-interaction>
  - 2026-12-03 Tech giants and the NSA urge faster encryption upgrades <https://www.malwarebytes.com/blog/ai/2026/12/tech-giants-and-the-nsa-urge-faster-encryption-upgrades>
  - 2026-12-03 Private chats could be part of this AI company’s bankruptcy sale <https://www.malwarebytes.com/blog/privacy/2026/12/character-ai-has-a-buyer-and-your-private-chats-could-go-with-it>
notes …ews). Reliability HIGH->B, status stays active. | 2026-10-11 quality audit: dated RSS feed on the direct transport, about 20 items per 8 days; for lookbacks beyond a week use the weekly roundup posts.

## recordedfuture-insikt — Recorded Future Insikt Group [standard/active, new, lookback 33 h, rss, rel B]
url https://www.recordedfuture.com/research/insikt-group · feed https://www.recordedfuture.com/feed
probe: new, 1 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items recordedfuture-insikt` lists them)
  - 2026-12-03 Quantum Risk: What Security Leaders Need to Know <https://www.recordedfuture.com/research/post-quantum-cryptography-migration>
notes … with that rss_url; the /research/insikt-group landing page remains a mission page with no dated listing and should not be used for discovery. Contributed the crypting-services market survey this run.

## risky-biz-news — Risky Biz News (Newsletter / Catalin Cimpanu) [standard/active, new, lookback 26 h, rss, rel B]
url https://news.risky.biz/rss/
probe: new, 1 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items risky-biz-news` lists them)
  - 2026-12-04 Risky Bulletin: NSA urges immediate PQC transition <https://news.risky.biz/risky-bulletin-nsa-urges-immediate-pqc-transition/>
notes …ies in-feed are short; drill the link for the full bulletin.. | 2026-07-05 admiralty audit: B — established original security journalism (Cimpanu), daily, high signal. Live and fresh; active retained.

## sans-isc — SANS Internet Storm Center [standard/active, new, lookback 26 h, rss, rel B]
url https://isc.sans.edu/diaryarchive.html · feed https://isc.sans.edu/rssfeed.xml · recipe `feed https://isc.sans.edu/rssfeed.xml 10`
probe: new, 2 unseen in-window item(s), 2 triaged and dropped by an earlier fire (`--items sans-isc` lists them)
  - 2026-12-04 ISC Stormcast For Friday, December 4th, 2026 https://isc.sans.edu/podcastdetail/10204, (Fri, Dec 4th) <https://isc.sans.edu/diary/rss/33574>
  - 2026-12-03 'Yes&#x21;': A Look, a Nod, and a Nudge to Dig Deeper, (Thu, Dec 3rd) <https://isc.sans.edu/diary/rss/33568>
notes …ect feed (`feed https://isc.sans.edu/rssfeed.xml`) with 10 dated items to 2026-11-29 and the health snapshot of the same day reads it relevant, so the 2026-11-27 block was transient; recipe unchanged.

## schneier — Schneier on Security [standard/active, new, lookback 37 h, rss, rel C]
url https://www.schneier.com/blog/ · feed https://www.schneier.com/feed/atom/ · recipe `extract https://www.schneier.com/`
probe: new, 2 unseen in-window item(s)
  - 2026-12-03 NSA Urging Rapid Transition to Post-Quantum Cryptography <https://www.schneier.com/blog/archives/2026/12/nsa-urging-transition-to-post-quantum-cryptography.html>
  - 2026-12-03 UK Forced to Admit it Served Apple with a Secret Decryption Order <https://www.schneier.com/blog/archives/2026/12/uk-forced-to-admit-it-served-apple-with-a-secret-decryption-order.html>
notes …ainer, and the reader passes the feed through as raw XML, which the probe and `feed` now parse with dates (before, the reader fallback found no items). Where the reader is out too, read with WebFetch.

## securityaffairs — Security Affairs [standard/active, new, lookback 38 h, rss, rel C]
url https://securityaffairs.com/ · feed https://securityaffairs.com/feed
probe: new, 5 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items securityaffairs` lists them)
  - 2026-12-03 EU Commission IT Outage Leaves Thousands Unable to Work <https://securityaffairs.com/204621/security/eu-commission-it-outage-leaves-thousands-unable-to-work.html>
  - 2026-12-03 Critical vBulletin Flaw Allows Remote Code Execution Without Login <https://securityaffairs.com/204603/hacking/critical-vbulletin-flaw-allows-remote-code-execution-without-login.html>
  - 2026-12-03 NSA Urges Immediate Move to Post-Quantum Cryptography <https://securityaffairs.com/204594/security/nsa-urges-immediate-move-to-post-quantum-cryptography.html>
  - 2026-12-03 Android 17 Update Fixes RCE Flaws That Require No User Interaction <https://securityaffairs.com/204563/security/android-17-update-fixes-rce-flaws-that-require-no-user-interaction.html>
  - 2026-12-03 Update Your iPhone Now: WhatsApp Will Log Out Vulnerable Users <https://securityaffairs.com/204574/uncategorized/update-your-iphone-now-whatsapp-will-log-out-vulnerable-users.html>
notes …y outlet; always pivot to the primary advisory it links. Status stays active. | 2026-11-02 intel run (S3): rss_url pinned to https://securityaffairs.com/feed; `?paged=N` pages back ten items per page.

## securityweek — SecurityWeek [standard/active, new, lookback 30 h, rss, rel B]
url https://www.securityweek.com/ · feed https://www.securityweek.com/feed/
probe: new, 9 unseen in-window item(s)
  - 2026-12-03 Foxconn Confirms Server Hack Amid $15 Million Extortion Attempt <https://www.securityweek.com/foxconn-confirms-server-hack-amid-15-million-extortion-attempt/>
  - 2026-12-03 GitHub History Exposes Two Years of Chinese Espionage Orders <https://www.securityweek.com/github-history-exposes-two-years-of-chinese-espionage-orders/>
  - 2026-12-03 Governments, Tech Giants Urge Faster Transition to Post-Quantum Cryptography <https://www.securityweek.com/governments-tech-giants-urge-faster-transition-to-post-quantum-cryptography/>
  - 2026-12-03 CISO Conversations: Pascal Andrei – Why Airbus Has a CSO and Not a CISO <https://www.securityweek.com/ciso-conversations-pascal-andrei-why-airbus-has-a-cso-and-not-a-ciso/>
  - 2026-12-03 Django Patches ‘Django4Shell’ Flaw Leading to RCE <https://www.securityweek.com/django-patches-django4shell-flaw-leading-to-rce/>
  - 2026-12-03 Accenture Responds to INC Ransomware Group’s Data Theft Claims <https://www.securityweek.com/accenture-responds-to-inc-ransomware-groups-data-theft-claims/>
  - 2026-12-03 HPE Patches Critical Flaws in Central On-Premises Platform <https://www.securityweek.com/hpe-patches-critical-flaws-in-central-on-premises-platform/>
  - 2026-12-03 Android’s December 2026 Updates Patch Vulnerabilities, Improve Protections <https://www.securityweek.com/androids-december-2026-updates-patch-vulnerabilities-improve-protections/>
  - 2026-12-03 Aikido Security’s Valuation Climbs to $4B With $370M Funding Round <https://www.securityweek.com/aikido-securitys-valuation-climbs-to-4b-with-370m-funding-round/>
notes …d is now rss with that feed; WebFetch stays the fallback for article bodies extract cannot read. | 2026-11-11 run note: the feed is only 10 items deep; a 146 h lookback needs WebFetch of the homepage.

## socradar — SOCRadar (Threat Research Unit) [standard/active, new, lookback 37 h, bridge, rel C]
url https://socradar.io/blog/ · feed https://socradar.io/feed/
probe: new, 3 unseen in-window item(s)
  - 2026-12-03 KmeX Operation: IMSS Breach Exposes 280M+ Mexican Records <https://socradar.io/blog/kmex-operation-imss-breach-280m-mexican-record/>
  - 2026-12-03 CVE-2026-137285 and CVE-2026-137286 Expose HPE Central On-Premises <https://socradar.io/blog/cve-2026-137285-cve-2026-137286-hpe-central-on-premises/>
  - 2026-12-03 NSA Post-Quantum Cryptography Warning: Is RSA Still Safe? <https://socradar.io/blog/nsa-post-quantum-cryptography-warning-ai-discoveries/>
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## sophos-xops — Sophos X-Ops (incl. former Secureworks CTU) [standard/active, new, lookback 26 h, rss, rel B]
url https://www.sophos.com/en-us/blog · feed https://www.sophos.com/en-us/blog/feed?id=blt6f15f4f7deaf4242
probe: new, 4 unseen in-window item(s)
  - 2026-12-03 AI and cryptography: What we know, what we don't, and what to do next <https://www.sophos.com/en-us/blog/ai-and-cryptography-what-we-know-what-to-do>
  - 2026-12-03 Sophos named a Visionary in the 2026 Gartner® Magic Quadrant™ for Email Security <https://www.sophos.com/en-us/blog/sophos-named-a-visionary-in-the-2026-gartner-magic-quadrant-for-email-security>
  - 2026-12-03 The State of Ransomware in Healthcare 2026 <https://www.sophos.com/en-us/blog/the-state-of-ransomware-in-healthcare-2026>
  - 2026-12-03 Valid Requests, Malicious Intent: Investigating API Abuse from Reconnaissance to Exfiltration <https://www.sophos.com/en-us/blog/valid-requests-malicious-intent-investigating-api-abuse-from-reconnaissance-to-exfiltration>
notes …credit. When that fails too, read the listing with WebFetch (cti-research rung 4). The threat-research category feed news.sophos.com/en-us/category/threat-research/feed/ also reads through the reader.

## sysdig — Sysdig Threat Research Team [standard/active, new, lookback 122 h, rss, rel B]
url https://www.sysdig.com/blog · feed https://www.sysdig.com/blog/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-03 Kubernetes 1.38 - New security features <https://webflow.sysdig.com/blog/kubernetes-1-38-new-security-features>
notes …sysdig.com/blog, so fetch the canonical page before citing. | 2026-11-21 (2026-11-21T0355Z-intel): S3: RSS links point at webflow.sysdig.com; the canonical www.sysdig.com/blog/<slug> extracts cleanly.

## talos — Cisco Talos [standard/active, new, lookback 42 h, rss, rel B]
url https://blog.talosintelligence.com/ · feed https://blog.talosintelligence.com/rss/
probe: new, 2 unseen in-window item(s)
  - 2026-12-03 The Good Chocolate <https://blog.talosintelligence.com/the-good-chocolate/>
  - 2026-12-03 Countering AI with AI: Reconstructing UAT-10147’s observed operational attack chain <https://blog.talosintelligence.com/countering-ai-with-ai-reconstructing-uat-10147s-observed-operational-attack-chain/>
notes … rather than retrying the same UA.. | 2026-07-05 admiralty audit: B — original Cisco threat-research lab; live. Keep active. | 2026-09-30 intel run: RSS returns 15 dated items on the direct transport.

## team-cymru — Team Cymru S2 Research [standard/active, new, lookback 42 h, bridge, rel B]
url https://www.team-cymru.com/blog · recipe `sitemap https://www.team-cymru.com/sitemap.xml --prefix https://www.team-cymru.com/post/`
probe: new, 119 unseen in-window item(s), 1 already cited — 119 pages carry the lastmod 2026-12-03, a site-wide re-save rather than 119 new posts: take each post's date from the listing page before triaging (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-03 2026 dbir external threat visibility gap <https://www.team-cymru.com/post/2026-dbir-external-threat-visibility-gap>
  - 2026-12-03 a blog with noname <https://www.team-cymru.com/post/a-blog-with-noname>
  - 2026-12-03 a primer on ja4 empowering threat analysts with better traffic analysis <https://www.team-cymru.com/post/a-primer-on-ja4-empowering-threat-analysts-with-better-traffic-analysis>
  - … 116 more: `python3 tools/plan_sweep.py <run-id> --items team-cymru`
notes …: the health check reads it inside the container (health_cmd), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## therecord — The Record (Recorded Future News) [standard/active, new, lookback 30 h, rss, rel B]
url https://therecord.media/ · feed https://therecord.media/feed · recipe `sitemap https://therecord.media/sitemaps/page-1.xml --prefix https://therecord.media/`
probe: new, 5 unseen in-window item(s) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-03 ec says meta likely broke law scam ads <https://therecord.media/ec-says-meta-likely-broke-law-scam-ads>
  - 2026-12-03 rotterdam port cyberattack data <https://therecord.media/rotterdam-port-cyberattack-data>
  - 2026-12-03 france cyberattack bred breach <https://therecord.media/france-cyberattack-bred-breach>
  - 2026-12-03 uk cryptography cyber encryption <https://therecord.media/uk-cryptography-cyber-encryption>
  - 2026-12-03 ransomware united kingdom ban <https://therecord.media/ransomware-united-kingdom-ban>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## unit42 — Palo Alto Networks Unit 42 [standard/active, new, lookback 30 h, rss, rel B]
url https://unit42.paloaltonetworks.com/ · feed https://unit42.paloaltonetworks.com/feed/
probe: new, 1 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items unit42` lists them)
  - 2026-12-03 The Risk of Consumer-to-Corporate Re-Sent Emails <https://unit42.paloaltonetworks.com/resent-email-phishing-bypass/>
notes …-12-01: the CyberAv3ngers OT staging analysis (2026-11-30) reads in full with `extract` and is the primary of the published entry 2026-12-01/unit42-cyberav3ngers-tgr-sta-1128-vps-staging-exposed-plcs.

## zimperium-zlabs — Zimperium zLabs [standard/active, new, lookback 42 h, rss, rel B]
url https://zimperium.com/blog · feed https://zimperium.com/blog/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-03 Zero-Click SMS Vulnerability Raises Android Security Concerns <https://zimperium.com/blog/mobile-threat-watch/zero-click-sms-vulnerability-raises-android-security-concerns>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## expel — Expel [standard/active, new, lookback 168 h, rss, rel B]
url https://expel.com/blog/ · feed https://expel.com/blog/rss.xml
probe: new, 2 unseen in-window item(s)
  - 2026-12-03 The board math on AI attackers is changing <https://expel.com/blog/the-board-math-on-ai-attackers-is-changing/>
  - 2026-12-03 What we built: November 2026 <https://expel.com/blog/what-we-built-november-2026/>
notes …og/rss.xml (verified direct, dated items with full links); AVOID https://expel.com/feed/ and https://expel.com/blog/feed/, both return non-XML. Candidate - promote to active after 3 contributing runs.

## symantec-security-com — Symantec / Broadcom (Threat Hunter Team) [standard/active, new, lookback 37 h, bridge, rel B]
url https://www.security.com/threat-intelligence · feed https://www.security.com/rss/v1/blogs/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-03 On the AI Speedway, Proven Compliance Drives Resilience <https://www.security.com/expert-perspectives/ai-speedway-proven-compliance-drives-resilience>
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## air-security — AIR Security [standard/candidate, new, lookback 40 h, bridge, rel B]
url https://www.air.security/blog · recipe `sitemap https://www.air.security/sitemap.xml --prefix https://www.air.security/blog-posts/`
probe: new, 2 unseen in-window item(s) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-03 office party <https://www.air.security/blog-posts/office-party>
  - 2026-12-03 trojanpony <https://www.air.security/blog-posts/trojanpony>
notes …: the health check reads it inside the container (health_cmd), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## theregister-security-feed — The Register, Security (discovery feed) [standard/active, new, lookback 30 h, rss, rel C]
url https://www.theregister.com/security/ · feed https://www.theregister.com/security/headlines.atom
probe: new, 8 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items theregister-security-feed` lists them)
  - 2026-12-03 Upgrading encryption is Y2K without a deadline – but even more painful <https://www.theregister.com/ai-and-ml/2026/12/03/upgrading-encryption-is-y2k-without-a-deadline-but-even-more-painful/5314456>
  - 2026-12-03 Nvidia ransomed again, crew claims execs didn’t care <https://www.theregister.com/cyber-crime/2026/12/03/nvidia-ransomed-again-crew-claims-execs-didnt-care/5314398>
  - 2026-12-03 Socket polishes RubyGems to make packages nearly flawless <https://www.theregister.com/security/2026/12/03/socket-polishes-rubygems-to-make-packages-nearly-flawless/5314385>
  - 2026-12-03 CTO at UK cyber-agency: There IS an undisclosed issue with current cryptography, but no immediate threat <https://www.theregister.com/security/2026/12/03/cto-at-uk-cyber-agency-there-is-an-undisclosed-issue-with-current-cryptography-but-no-immediate-threat/5314346>
  - 2026-12-03 Amazon watched AI agent complete a 94-action intrusion attempt in 12.7 minutes <https://www.theregister.com/security/2026/12/03/amazon-watched-ai-agent-complete-a-94-action-intrusion-attempt-in-127-minutes/5314115>
  - 2026-12-03 UK tells public services to stop paying the ransomware racket <https://www.theregister.com/security/2026/12/03/uk-tells-public-services-to-stop-paying-the-ransomware-racket/5314266>
  - 2026-12-03 Foxconn confirms cyberattack as extortion crew demands $15M <https://www.theregister.com/cyber-crime/2026/12/03/foxconn-confirms-cyberattack-as-extortion-crew-demands-15m/5314238>
  - 2026-12-03 IT guy emailed passwords to his wife, who promptly lost them in a phishing attack <https://www.theregister.com/security/2026/12/03/it-guy-emailed-passwords-to-his-wife-who-promptly-lost-them-in-a-phishing-attack/5314101>
notes …s the article body (confirmed on four articles). | 2026-11-24 intel fire (v4.25): `extract` of article pages returns navigation chrome only; read articles with `url <URL>` and strip tags, or WebFetch.

## cloudsek-triad — CloudSEK TRIAD (adversary intelligence) [standard/active, new, lookback 42 h, rss, rel B]
url https://www.cloudsek.com/blog · feed https://www.cloudsek.com/blog/rss.xml
probe: new, 2 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items cloudsek-triad` lists them)
  - 2026-12-03 Beyond the Perimeter: How a Compromised Third Party Support Portal Can Put 1000+ Enterprises At Risk <https://www.cloudsek.com/blog/third-party-support-portal-exposure-1000-enterprises-at-risk>
  - 2026-12-03 Fake Card-Service Apps: How a GitHub- and Firebase-Controlled Android Trojan Targets Indian Bank Customers <https://www.cloudsek.com/blog/fake-card-service-android-apps-target-indian-bank-customers>
notes …inct runs, sources.promotion_due); the React2Keys write-up is full length, reads with `extract` and is the primary of the published entry 2026-12-01/react2keys-react2shell-credential-harvest-cloudsek.

## stepsecurity-blog — StepSecurity [standard/active, new, lookback 33 h, bridge, rel B]
url https://www.stepsecurity.io/blog · feed https://www.stepsecurity.io/blog/rss.xml
probe: new, 1 unseen in-window item(s), 3 already cited, 2 triaged and dropped by an earlier fire (`--items stepsecurity-blog` lists them)
  - 2026-12-03 CVE-2026-85259: Gemini CLI Triage Flaw Lets Issue Authors Run Code in GitHub Actions <https://www.stepsecurity.io/blog/cve-2026-85259-gemini-cli-triage-flaw-lets-issue-authors-run-code-in-github-actions>
notes …st 2026-10-28); use it instead of the dateless Webflow listing. | 2026-11-23 run (2026-11-23T0355Z-intel): feed pubDates are batch timestamps; judge an item date from the extracted page, not the feed.

## blick-ch — Blick [standard/active, new, lookback 26 h, rss, rel C]
url https://www.blick.ch/wirtschaft/ · feed https://www.blick.ch/schweiz/rss.xml
probe: new, 23 unseen in-window item(s)
  - 2026-12-03 Drei Millionen Datensätze von Roche bei Cyberangriff geklaut <https://www.blick.ch/schweiz/roche-hacker-wollen-3-millionen-datensaetze-erbeutet-haben/ndqcqjg>
  - 2026-12-03 Feuerteufel von Merenschwand AG erklärt seine Taten <https://www.blick.ch/schweiz/feuerteufel-von-merenschwand-ag-entschuldigt-sich/b1mqv68>
  - 2026-12-03 Feuerteufel von Merenschwand AG spricht erstmals über seine Taten <https://www.blick.ch/schweiz/mittelland/aargau/feuerteufel-von-merenschwand-ag-entschuldigt-sich/m1j1mr1>
  - 2026-12-03 Limitierte Sammlerbox löst riesigen Ansturm aus <https://www.blick.ch/schweiz/30-jahre-pokemon-riesen-ansturm-auf-smyths-toys-wegen-aktion/zpnmwg6>
  - 2026-12-03 «Diese Solidarität gibt uns Kraft» – Dorf rettet Familie vor dem Ruin <https://www.blick.ch/schweiz/ostschweiz/thurgau/heimkosten-thurgau-dorf-erlaesst-familie-333000-franken/z6xcx0k>
  - 2026-12-03 Der «König der Schweiz» will sein Reich erweitern <https://www.blick.ch/schweiz/jonas-lauwiner-koenig-der-schweiz-nimmt-tessin-ins-visier/b071e5f>
  - 2026-12-03 Viktor (15) auf Zebrastreifen angefahren – Fahrerflucht! <https://www.blick.ch/schweiz/mittelland/solothurn/viktor-15-auf-zebrastreifen-angefahren-fahrerflucht/jlbpb24>
  - 2026-12-03 «Ich war ganz schockiert» <https://www.blick.ch/schweiz/mittelland/solothurn/oberstufenschueler-in-trimbach-so-angefahren/nw1pb26>
  - 2026-12-03 Zürcher Marktbesucher hässig wegen hoher Bratwurst-Preise <https://www.blick.ch/schweiz/zuerich/weihnachtsmarkt-zuerich-bratwurst-preise-veraergern-besucher/qrb104r>
  - 2026-12-03 Lufthansa schnappt Swiss lukrative Flugverbindung weg <https://www.blick.ch/schweiz/westschweiz/genf/lufthansa-schnappt-swiss-lukrative-flugverbindung-weg/xf5y8tr>
  - 2026-12-03 Diese Frontscheibe ist nicht gut genug freigekratzt <https://www.blick.ch/schweiz/zuerich/winterthur-fuenf-anzeigen-wegen-vereister-autoscheiben/4k9061n>
  - 2026-12-03 Fahrplan 2027 – das ändert sich für die Pendler <https://www.blick.ch/schweiz/fahrplanwechsel-2027-das-aendert-sich-fuer-pendler-in-der-schweiz/ctn7s30>
  - … 11 more: `python3 tools/plan_sweep.py <run-id> --items blick-ch`
notes …l returned the ten newest items with pubDate and link verbatim, so read the feed through WebFetch while the container is refused. Switch fetch_method to webfetch only if the 403 persists across fires.

## todyl — Todyl MXDR (threat intelligence blog) [standard/candidate, new, lookback 122 h, bridge, rel B]
url https://www.todyl.com/blog · feed https://www.todyl.com/blog/rss.xml
probe: new, 2 unseen in-window item(s), 2 already cited
  - 2026-12-03 HIPAA Compliance Checklist for MSPs | Todyl <https://www.todyl.com/blog/hipaa-compliance-checklist-for-msps>
  - 2026-12-03 PHP2Shell: Client Data, Breach Scope and Reporting | Todyl <https://www.todyl.com/blog/php2shell-client-data-breach-reporting>
notes …record every fire instead of waiting for rotation (60 dated items, newest 2026-11-30). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## forescout-research — Forescout Research, Vedere Labs [standard/active, new, lookback 37 h, bridge, rel B]
url https://www.forescout.com/blog/ · feed https://www.forescout.com/feed
probe: new, 1 unseen in-window item(s)
  - 2026-12-03 The Time to Plan, Not Panic, for PQC Transition Has Arrived <https://www.forescout.com/blog/the-time-to-plan-not-panic-for-pqc-transition-has-arrived/>
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-12-01). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## imperva-threat-research — Imperva Threat Research (Red Team validation write-ups) [standard/active, new, lookback 37 h, bridge, rel B]
url https://www.imperva.com/blog/ · feed https://www.imperva.com/blog/feed
probe: new, 1 unseen in-window item(s)
  - 2026-12-03 A New Way to Work with Imperva <https://www.imperva.com/blog/a-new-way-to-work-with-imperva/>
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-12-01). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## semperis-research — Semperis (research blog) [standard/candidate, new, lookback 42 h, bridge, rel B]
url https://www.semperis.com/blog/ · recipe `sitemap https://www.semperis.com/post-sitemap.xml --prefix https://www.semperis.com/blog/`
probe: new, 5 unseen in-window item(s) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-03 11 real world risks hidden in active directory migrations <https://www.semperis.com/blog/11-real-world-risks-hidden-in-active-directory-migrations/>
  - 2026-12-03 how cisos can reduce ransomware risk in 2027 <https://www.semperis.com/blog/how-cisos-can-reduce-ransomware-risk-in-2027/>
  - 2026-12-03 rc4 and ad migration uncover the break scenarios hiding in your source domain <https://www.semperis.com/blog/rc4-and-ad-migration-uncover-the-break-scenarios-hiding-in-your-source-domain/>
  - 2026-12-03 why ad modernization is critical to your cybersecurity program <https://www.semperis.com/blog/why-ad-modernization-is-critical-to-your-cybersecurity-program/>
  - 2026-12-03 active directory migration 15 steps to success <https://www.semperis.com/blog/active-directory-migration-15-steps-to-success/>
notes …h post with `extract`. | 2026-12-02 (platform review, v4.40): health_cmd is a sitemap scoped to the publication path, so plan_sweep probes this feedless source and source_health reads the same listing

## gitguardian — GitGuardian (blog) [standard/candidate, new, lookback 37 h, rss, rel B]
url https://blog.gitguardian.com/ · feed https://blog.gitguardian.com/rss/
probe: new, 2 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items gitguardian` lists them)
  - 2026-12-03 Post-Quantum Cryptography After Anthropic and the NSA <https://blog.gitguardian.com/post-quantum-cryptography-anthropic-nsa/>
  - 2026-12-03 OWASP Top 10 for Agentic Applications 2026 Explained Through Credential Risk <https://blog.gitguardian.com/owasp-top-10-agentic-applications/>
notes …covered the publisher). Feed `feed https://blog.gitguardian.com/rss/` reads directly with dated items; most posts are product content, so judge each item. Candidate: promote after 3 contributing runs.

## unit42-timely-threat-intel — Palo Alto Networks Unit 42 timely threat intel (GitHub) [standard/active, new, lookback 26 h, bridge, rel B]
url https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel · feed https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commits/main.atom
probe: new, 2 unseen in-window item(s)
  - 2026-12-03 Updated 2026-12-03-ClickFix-Activity-for-Olympic-RAT.txt <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/a19a52b632a6c3655187c1062882280cada53628>
  - 2026-12-03 Add files via upload <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/49d2dbad1416f9004953680292e43620b998cf08>
notes …. Read the note at raw.githubusercontent.com/PaloAltoNetworks/Unit42-timely-threat-intel/main/<file> with url. A note's own analysis date can precede its commit by days: cite the date the note states.

## threatdown-blog — ThreatDown (Malwarebytes managed detection and response blog) [standard/candidate, new, lookback 42 h, rss, rel B]
url https://www.threatdown.com/blog/ · feed https://www.threatdown.com/blog/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-03 Lunex Stealer adds a new delivery route: a multi-stage JavaScript and PowerShell chain <https://www.threatdown.com/blog/lunex-stealer/>
notes …ps://www.threatdown.com/blog/feed/ parses on the direct transport with dated items and `extract` reads the article bodies with no reader credit. Candidate: promote to active after 3 contributing runs.

## lumen-black-lotus-labs — Lumen Black Lotus Labs [standard/active, rotation, lookback 37 h, bridge, rel B]
url https://www.lumen.com/en-us/security/black-lotus-labs.html · recipe `url --direct https://www.lumen.com/blog/query-index.json`
notes …'s url is a landing page. | 2026-11-02 intel run (S3): in query-index.json `lastModified` is bulk-rewritten and is not the publication date; use `blogPublishedDate`. | 2026-11-22 run 2026-11-22T0355Z-intel: health_cmd set to `url --direct https://www.lumen.com/blog/query-index.json` (the landing page shows no dated posts, which made the check call the source stale; S3 saw a post dated 2026-10-28).

## mozilla-ca-compliance-bugzilla — Mozilla CA Certificate Compliance (Bugzilla) [standard/candidate, rotation, lookback 38 h, bridge, rel A]
url https://bugzilla.mozilla.org/rest/bug?product=CA%20Program&component=CA%20Certificate%20Compliance&order=changeddate%20DESC&limit=10&include_fields=id,summary,last_change_time,status
notes …A incident titles) with no security vocabulary the health check recognises; the recipe itself reads (it fed the eMudhra update). Not a dead source. | 2026-11-13 (2026-11-13T0256Z-intel): content_scope general-news: the REST rows are CA incident titles (PKI vocabulary, not the generic security terms the relevance floor counts); the recipe reads dated rows, relevance is judged by the research sweep.

## nau-ch — nau.ch (Keystone-SDA relay, carries cantonal communiqués verbatim) [standard/candidate, rotation, lookback 42 h, bridge, rel C]
url https://www.nau.ch/
notes …s (the Basel-Stadt PHP shutdown notice); /rss is 404, so discover through the homepage href scan and read articles with `extract`. Candidate: promote to active after 3 contributing runs. | 2026-11-04 (intel run 2026-11-04T0256Z): `url https://www.nau.ch/news/digital` is the productive listing (the homepage returns about 180 article links and few cyber items); `extract` of an article reads in full.

## netcraft — Netcraft [standard/candidate, rotation, lookback 38 h, bridge, rel B]
url https://www.netcraft.com/blog/ · recipe `sitemap https://www.netcraft.com/sitemap.xml 800 --prefix https://www.netcraft.com/blog/`
probe: baseline — first read of a sitemap without dates: its 546 pages are recorded, and the next fire's probe lists the pages added since
notes …tles, take each page's date from the page). The first read only records the pages. About 550 blog pages, category pages included. | 2026-12-03 (platform review, v4.64): fetch_method webfetch -> bridge: the health check reads it inside the container (health_cmd), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## nict-cynex-lettice — NICT CYNEX (LETTICE threat-intelligence analysis team) [standard/candidate, rotation, lookback 42 h, bridge, rel A]
url https://cynex.nict.go.jp/library/
notes …(2026-11-01T1312Z-audit): G3 recipe: `extract` and WebFetch return a JS shell; only `jina https://cynex.nict.go.jp/library/` returns the dated item list, so this source spends reader credit. | 2026-11-16 (intel): `python3 tools/fetch_source.py url https://cynex.nict.go.jp/js/data/library-results.json --direct` returns the full dated item list without reader credit; newest item then was 2026-10-13.

## previdian — Previdian (exploitation intelligence) [standard/active, rotation, lookback 42 h, bridge, rel C]
url https://previdian.com/CVE-2026-21589
notes … extract, jina and WebFetch, so the exploited-vulnerability list cannot be swept. | 2026-11-07 run 2026-11-07T0256Z-intel: per-CVE telemetry pages read with `extract https://previdian.com/CVE-<id>` (CVE-2026-123158 read with counts and timeline). | 2026-11-24 intel fire (v4.25): per-CVE pages (https://previdian.com/CVE-<id>) carry the honeypot-attempt telemetry; the homepage links the recent ones.

## sans-newsbites — SANS NewsBites [standard/active, rotation, lookback 37 h, bridge, rel C]
url https://www.sans.org/newsletters/newsbites/
notes … is hyphenated, e.g. https://www.sans.org/newsletters/newsbites/xxviii-76, and `extract` reads it fully; the slash form 404s. | 2026-12-03 (platform review, v4.64): fetch_method webfetch -> bridge: the health check reads it inside the container (extract+direct), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## swarmcha-se — Rowan Howard-Jones (swarmcha.se) [standard/candidate, rotation, lookback 40 h, bridge, rel B]
url https://swarmcha.se/ · recipe `url --direct https://swarmcha.se/`
notes …634Z-audit) | 2026-10-10: use `url --direct https://swarmcha.se/` for the listing; `extract` of the listing spends reader credit. | 2026-12-03 (platform review, v4.64): fetch_method webfetch -> bridge: the health check reads it inside the container (health_cmd), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## trellix — Trellix Blogs [standard/active, rotation, lookback 40 h, bridge, rel B]
url https://www.trellix.com/blogs/
notes …in full | 2026-12-03 Direct reads from the fire container time out (listing, sitemap.xml, robots.txt), and `extract` reads the listing through its keyless reader rung. Not dead, quiet: /blogs/research/ newest post 2026-10-13. The monthly CyberThreat Report lives at /advanced-research-center/threat-reports/<month>-<year>/ and the listing links the newest edition, so check that link for a new month.

## accenture-apex-labs — Accenture APEX Labs (cyber-intelligence reports) [standard/candidate, rotation, lookback 26 h, bridge, rel B]
url https://accenture.github.io/cyber-intelligence/micollab-exploitation/
notes …timeline, primary for the 2026-11-26 report that Mitel MiCollab MISA-2026-0012 was exploited before its advisory; reads cleanly with `extract <URL>`; the site listing was not read. | 2026-12-02 2026-12-02 run: the ARTEX-style financial-sector intrusion report is the primary of a new incident entry (second contributing run); the listing has no dates, so take the date from extract of the report URL.

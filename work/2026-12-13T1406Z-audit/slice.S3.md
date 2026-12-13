# Your mission (S3)

Which primary technical research in-window changes how a defender reasons about a technique class? Which malware analyses carry detection-relevant behavior? Which new clusters or attribution shifts came from telemetry-holding labs? Did a periodic or annual report land (flag `ANNUAL REPORT — {name}`)? What did the English press report in-window about the actors, campaigns, malware and tools the brief carries most (the planner's active-threat press watch closing `slice.S3.md`, v4.114), and does any line add a victim, vector, capability, authority statement or attribution the entry lacks? Shape: lab write-ups read in full (never the digest), original investigative reporting. A repackaging of another lab's finding is a lead to that lab.

# Slice S3 — 28 records (window 170 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row). An item marked `[covered? <term> → <entry>]` names a story that in-window entry carries: open it only when its title promises a development the entry lacks (`coverage_lookup.py check` prints the entry), and when the term is a false match, triage it as new. A mark reading `<CVE> (older entry)` names an entry outside the coverage window that carries the CVE: news on it is most likely a development, an update record on that entry when it clears PD-11.

## acronis-tru — Acronis Threat Research Unit (TRU) [standard/active, new, lookback 170 h, rss, rel B]
url https://www.acronis.com/en/tru/ · feed https://www.acronis.com/en-us/tru/feed.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-10 NemesIIS, 48 hours in: Who is exploiting CVE-2026-142748 and what do they want? <https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/> [covered? CVE-2026-142748 → 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net]
notes …r is three. Reached through the generic bridge transport where a direct fetch is refused. | 2026-10-04: S3 verified RSS https://www.acronis.com/en-us/tru/feed.xml (12 dated items); rss_url now pinned.

## ahnlab-asec — AhnLab ASEC [standard/active, new, lookback 170 h, bridge, rel B]
url https://asec.ahnlab.com/en/ · feed https://asec.ahnlab.com/en/feed/
probe: new, 1 unseen in-window item(s), 2 triaged and dropped by an earlier fire (`--items ahnlab-asec` lists them)
  - 2026-12-06 Analysis of the nginx2root Vulnerability and Attack Traces <https://asec.ahnlab.com/en/96989/>
notes … for a page that comes back walled. | 2026-12-03 (platform review, v4.64): fetch_method bridge, not rss: the feed reads only through the reader, while extract reads the listing and the posts directly.

## csa-labs — Cloud Security Alliance — Lab Space (Research Notes) [standard/active, new, lookback 170 h, bridge, rel C]
url https://labs.cloudsecurityalliance.org/research/ · recipe `sitemap https://labs.cloudsecurityalliance.org/news-sitemap.xml --prefix https://labs.cloudsecurityalliance.org/research/`
probe: new, 7 unseen in-window item(s), 9 triaged and dropped by an earlier fire (`--items csa-labs` lists them)
  - 2026-12-13 CISO Daily Briefing - December 13, 2026 <https://labs.cloudsecurityalliance.org/research/alt-ciso-briefing-2026-12-13/>
  - 2026-12-13 CISO Daily Briefing - 2026-12-13 <https://labs.cloudsecurityalliance.org/research/ciso-daily-briefing-20261213/>
  - 2026-12-13 The Vendor&#039;s Shadow Copy: Customer Data in Provider Internal Systems <https://labs.cloudsecurityalliance.org/research/csa-research-note-vendor-internal-systems-customer-data-expo/>
  - 2026-12-13 When an Agent Reads, It Discloses: Lessons from Airbnb v. Tillman <https://labs.cloudsecurityalliance.org/research/csa-research-note-agent-file-access-as-disclosure-airbnb-til/>
  - 2026-12-13 Vite Dev Server RCE: Exposed Build Tooling as Initial Access <https://labs.cloudsecurityalliance.org/research/csa-research-note-vite-cve-2026-140097-dev-server-exploitati/> [covered? CVE-2026-140097 → 2026-12-12/cve-2026-140097-vite-dev-server-request-injection-reads]
  - 2026-12-13 Mops Stealer and the AI Coding Agent Folder as Credential Prize <https://labs.cloudsecurityalliance.org/research/csa-research-note-mops-stealer-ai-agent-config-theft-2026121/>
  - 2026-12-13 Correct but Unsafe: Memory-Safety Gaps in AI-Generated CUDA Kernels <https://labs.cloudsecurityalliance.org/research/csa-research-note-ai-generated-cuda-kernel-memory-safety-202/>
notes …e health check reads it inside the container (extract+direct), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## cyberscoop — CyberScoop [standard/active, new, lookback 170 h, rss, rel B]
url https://cyberscoop.com/ · feed https://cyberscoop.com/feed/
probe: new, 1 unseen in-window item(s), 22 triaged and dropped by an earlier fire (`--items cyberscoop` lists them)
  - 2026-12-07 The FBI wants machine-speed defense. Can you trust the machine? <https://cyberscoop.com/ai-cyber-defense-machine-speed-trust-fbi-countershift/>
notes …26-09-29: rss_url pinned to https://cyberscoop.com/feed/ (fetch_method is rss but the feed lived only in the notes, so it never reached the research slice). (2026-09-29 operator-directed setup review)

## darkreading — Dark Reading [standard/active, new, lookback 170 h, rss, rel C]
url https://www.darkreading.com/rss.xml
probe: new, 2 unseen in-window item(s), 20 triaged and dropped by an earlier fire (`--items darkreading` lists them)
  - 2026-12-07 FBI: Artex Won't Wait for Human-Speed Containment Measures <https://www.darkreading.com/identity-access-management-security/fbi-artex-human-speed-containment-measures> [covered? artex → 2026-10-30/vapor-panda-artex-agentic-campaign-foreign-ministries; artex → 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse]
  - 2026-12-07 Access Reviews Are Compliance Theater; Here's What Actually Reduces Risk <https://www.darkreading.com/cybersecurity-operations/access-reviews-are-compliance-theater-what-reduces-risk>
notes …se the feed and pivot to the named primaries instead. | 2026-11-23 run (2026-11-23T0355Z-intel): extract falls through to the metered reader rung; prefer the feed item text where it carries the story.

## fortinet-fortiguard-blog — FortiGuard Labs (Fortinet) — Threat Research [standard/active, new, lookback 170 h, bridge, rel B]
url https://www.fortinet.com/blog/threat-research · recipe `sitemap https://www.fortinet.com/blog/sitemap.xml --prefix https://www.fortinet.com/blog/threat-research/`
probe: new, 1 unseen in-window item(s) — an earlier fire's probe listed every unseen page: each lastmod moved on an old page, a revision or a re-save, so open one only where a revision would matter (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-09 malicious customer complaints deliver a new rmm tool and purehvnc rat <https://www.fortinet.com/blog/threat-research/malicious-customer-complaints-deliver-a-new-rmm-tool-and-purehvnc-rat> [listed before: its lastmod moved, not a new post]
notes …m on the article page. | 2026-12-02 (platform review, v4.40): health_cmd is a sitemap scoped to the publication path, so plan_sweep probes this feedless source and source_health reads the same listing

## hackernews — The Hacker News [standard/active, new, lookback 170 h, rss, rel C]
url https://feeds.feedburner.com/TheHackersNews · feed https://feeds.feedburner.com/TheHackersNews
probe: new, 14 unseen in-window item(s), 1 already cited, 35 triaged and dropped by an earlier fire (`--items hackernews` lists them) · the feed reaches back only to 2026-12-07T21:42Z: read the listing for what the source published between the lookback start and then
  - 2026-12-13 China-Linked Hackers Use Nepal-Tibet Flood Lures in Sliver Phishing Campaign Targeting Over 200 <https://thehackernews.com/2026/12/china-linked-hackers-use-nepal-tibet.html>
  - 2026-12-09 Researchers Chain Four gVisor Flaws to Escape Container Sandbox and Gain Host Root <https://thehackernews.com/2026/12/researchers-chain-four-gvisor-flaws-to.html>
  - 2026-12-09 The Top 5 Predictions for AI Penetration Testing in 2027 <https://thehackernews.com/2026/12/the-top-5-predictions-for-ai.html>
  - 2026-12-09 IIS2Bleed: Researchers Turn 7.5-Rated Windows Flaw Into Unauthenticated RCE on IIS Servers <https://thehackernews.com/2026/12/iis2bleed-researchers-turn-75-rated.html>
  - … 10 more: `python3 tools/plan_sweep.py <run-id> --items hackernews`
notes …dit: C — aggregator/general security press, re-reports primary work; live, keep active as discovery. Always trace to primary before citing. | 2026-10-17 (2026-10-17T0256Z-intel): S3: both feeds are capped at 50 items (about 3.5 days), shorter than a 148 h lookback; supplement with `url https://thehackernews.com/2026/10/` (monthly archive, not strictly newest-first) and read each post with extract.

## helpnetsecurity — Help Net Security [standard/active, new, lookback 170 h, rss, rel C]
url https://www.helpnetsecurity.com/ · feed https://www.helpnetsecurity.com/feed/ · recipe `sitemap https://www.helpnetsecurity.com/news-sitemap.xml`
probe: new, 1 unseen in-window item(s)
  - 2026-12-13 Week in review: Microsoft rushes fix for new IIS flaw under attack, HCP Terraform breached <https://www.helpnetsecurity.com/2026/12/13/week-in-review-microsoft-rushes-fix-for-new-iis-flaw-under-attack-hcp-terraform-breached/>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## infosec-magazine — Infosecurity Magazine [standard/active, new, lookback 170 h, rss, rel C]
url https://www.infosecurity-magazine.com/rss/news/
probe: new, 4 unseen in-window item(s), 21 triaged and dropped by an earlier fire (`--items infosec-magazine` lists them)
  - 2026-12-09 StormStealer Infostealer Hides Payload Inside Playable MP4 Video <https://www.infosecurity-magazine.com/news/stormstealer-malware-mp4/>
  - 2026-12-07 OpenAI and Anthropic Find Weaknesses in Internet Cryptography <https://www.infosecurity-magazine.com/news/openai-anthropic-crypto-weaknesses/>
  - 2026-12-07 Reddit Withdraws Appeal Over £14.5m Data Privacy Fine <https://www.infosecurity-magazine.com/news/reddit-withdraws-appeal-145m-data/>
  - 2026-12-07 MI6 Boss Warns of “Complex Cyber Disruption Ahead” <https://www.infosecurity-magazine.com/news/mi6-boss-warns-complex-cyber/>
notes …d — RSS and article WebFetch both work.. | 2026-07-05 admiralty audit: C — reputable trade press, mostly re-reporting with some original interviews; corroborate before acting. MEDIUM->C, stays active.

## jamf-threat-labs — Jamf Threat Labs [standard/active, new, lookback 170 h, rss, rel B]
url https://www.jamf.com/blog/category/jamf-threat-labs/ · feed https://www.jamf.com/blog/rss/
probe: new, 1 unseen in-window item(s)
  - 2026-12-07 Mac onboarding: where the digital employee experience begins <https://www.jamf.com/blog/mac-onboarding-digital-employee-experience/>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## malware-news — malware.news [standard/active, new, lookback 170 h, rss, rel C]
url https://malware.news · feed https://malware.news/latest.rss
probe: new, 11 unseen in-window item(s), 19 triaged and dropped by an earlier fire (`--items malware-news` lists them) · the feed reaches back only to 2026-12-11T13:15Z: read the listing for what the source published between the lookback start and then
  - 2026-12-13 The DGA of Caphaw / Shylock <https://malware.news/t/the-dga-of-caphaw-shylock/128238>
  - 2026-12-13 Baiting a worm with fake USB drives for dynamic analysis [Beginner Friendly] <https://malware.news/t/baiting-a-worm-with-fake-usb-drives-for-dynamic-analysis-beginner-friendly/128237>
  - 2026-12-11 Stop the STOP CSAM Act <https://malware.news/t/stop-the-stop-csam-act/128217>
  - 2026-12-11 Sintesi riepilogativa delle campagne malevole nella settimana del 5 – 11 Dicembre <https://malware.news/t/sintesi-riepilogativa-delle-campagne-malevole-nella-settimana-del-5-11-dicembre/128216>
  - 2026-12-11 Hackers reportedly breached two Pentagon networks <https://malware.news/t/hackers-reportedly-breached-two-pentagon-networks/128215>
  - 2026-12-11 Government immigration systems around the world exposed millions of people’s passports and travel data <https://malware.news/t/government-immigration-systems-around-the-world-exposed-millions-of-people-s-passports-and-travel-data/128214>
  - 2026-12-11 CISO AI Bootcamp: Applications Open for the February 2027 Cohort <https://malware.news/t/ciso-ai-bootcamp-applications-open-for-the-february-2027-cohort/128213>
  - 2026-12-11 MongoDB security advisory (AV26-1261) <https://malware.news/t/mongodb-security-advisory-av26-1261/128212>
  - 2026-12-11 SOCRadar Halo Integration: Turn Alarms Into HaloPSA and HaloITSM Tickets <https://malware.news/t/socradar-halo-integration-turn-alarms-into-halopsa-and-haloitsm-tickets/128211>
  - 2026-12-11 U.S. Government Hit by NemesIIS (CVE-2026-142748) Hours After PoC <https://malware.news/t/u-s-government-hit-by-nemesiis-cve-2026-142748-hours-after-poc/128210> [covered? CVE-2026-142748 → 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net]
  - 2026-12-11 Sanctioned Exchange Cryptomus Rebrands, Embraces Botnet Model <https://malware.news/t/sanctioned-exchange-cryptomus-rebrands-embraces-botnet-model/128209>
notes …atest.rss caps at 30 items and /c/news.rss fails; `?page=1..9` on latest.rss reaches back about a week (to 2026-10-02). | 2026-10-19 intel run S3: `feed https://malware.news/latest.rss?page=N 30` for N=1..3 reaches back to 2026-10-14 13:00 UTC; each topic summary carries the originating article link. | 2026-11-06 (S3): `feed ...latest.rss?page=N 30` for N=0..6 reaches back to 2026-10-29 12:35 UTC.

## securityaffairs — Security Affairs [standard/active, new, lookback 170 h, rss, rel C]
url https://securityaffairs.com/ · feed https://securityaffairs.com/feed
probe: new, 3 unseen in-window item(s), 29 triaged and dropped by an earlier fire (`--items securityaffairs` lists them)
  - 2026-12-13 U.S. CISA adds Vite flaw to its Known Exploited Vulnerabilities catalog <https://securityaffairs.com/205403/security/u-s-cisa-adds-vite-flaw-to-its-known-exploited-vulnerabilities-catalog.html>
  - 2026-12-13 Security Affairs newsletter Round 608 by Pierluigi Paganini – INTERNATIONAL EDITION <https://securityaffairs.com/205392/security/security-affairs-newsletter-round-608-by-pierluigi-paganini-international-edition.html>
  - 2026-12-07 AI and hybrid warfare: MI6 warns of growing threats to democracies <https://securityaffairs.com/204790/intelligence/ai-and-hybrid-warfare-mi6-warns-of-growing-threats-to-democracies.html>
notes …y outlet; always pivot to the primary advisory it links. Status stays active. | 2026-11-02 intel run (S3): rss_url pinned to https://securityaffairs.com/feed; `?paged=N` pages back ten items per page.

## securityweek — SecurityWeek [standard/active, new, lookback 170 h, rss, rel B]
url https://www.securityweek.com/ · feed https://www.securityweek.com/feed/
probe: new, 7 unseen in-window item(s), 33 triaged and dropped by an earlier fire (`--items securityweek` lists them) · the feed reaches back only to 2026-12-08T10:30Z: read the listing for what the source published between the lookback start and then
  - 2026-12-09 ICS Patch Tuesday: Siemens, Schneider Close Out the Year <https://www.securityweek.com/ics-patch-tuesday-siemens-schneider-close-out-the-year/>
  - 2026-12-09 Cobalt Strike Licenses Revoked After Mysterious Fortra Security Incident <https://www.securityweek.com/cobalt-strike-licenses-revoked-after-mysterious-fortra-security-incident/>
  - 2026-12-08 Kora Security Emerges From Stealth Mode With $20 Million in Funding <https://www.securityweek.com/kora-security-emerges-from-stealth-mode-with-20-million-in-funding/>
  - 2026-12-08 SAP Patches Critical Flaws on December 2026 Patch Day <https://www.securityweek.com/sap-patches-critical-flaws-on-december-2026-patch-day/>
  - 2026-12-08 South Korean Battery Maker LG Energy Solution Resumes Production Following Cyberattack <https://www.securityweek.com/south-korean-battery-maker-lg-energy-solution-resumes-production-following-cyberattack/>
  - 2026-12-08 Researcher Earns $75,000 for Google.com Vulnerability <https://www.securityweek.com/researcher-earns-75000-for-google-com-vulnerability/>
  - 2026-12-08 Nestle Investigating Potential Cyberattack as Hackers Claim Data Theft <https://www.securityweek.com/nestle-investigating-potential-cyberattack-as-hackers-claim-data-theft/>
notes …0-25T1308Z-audit): source_health needs-content-fix (extract of the homepage returns widget text only); the WordPress feed https://www.securityweek.com/feed/ reads direct with dated items, so the record is now rss with that feed; WebFetch stays the fallback for article bodies extract cannot read. | 2026-11-11 run note: the feed is only 10 items deep; a 146 h lookback needs WebFetch of the homepage.

## sygnia — Sygnia [standard/active, new, lookback 170 h, rss, rel B]
url https://www.sygnia.co/blog/ · feed https://www.sygnia.co/feed
probe: new, 1 unseen in-window item(s)
  - 2026-12-06 Detecting Silent Ransom Group: Warning Signs Law Firms Should Monitor <https://www.sygnia.co/blog/detecting-silent-ransom-group-warning-signs-law-firms-should-monitor/>
notes …12-03), so the record reads through its feed and the health check judges it from inside the container. The listing and sitemap still answer 403; read posts with extract or, where that fails, WebFetch.

## offseq — OffSeq Cybersecurity [standard/active, new, lookback 170 h, rss, rel B]
url https://offseq.com/en/research/ · feed https://offseq.com/en/research/rss.xml
probe: new, 1 unseen in-window item(s), 2 triaged and dropped by an earlier fire (`--items offseq` lists them)
  - 2026-12-13 Latvia's leaked logins: 2.5 million stolen credentials, and the school diary at the top <https://offseq.com/en/research/latvia-leaked-logins-2026/>
notes …ting runs, bar met, per Phase 0 allocation rule 4). | 2026-10-05 S3: `feed https://offseq.com/en/research/rss.xml` returns dated items directly (re-verified by the main agent); newest post 2026-09-06.

## symantec-security-com — Symantec / Broadcom (Threat Hunter Team) [standard/active, new, lookback 170 h, bridge, rel B]
url https://www.security.com/threat-intelligence · feed https://www.security.com/rss/v1/blogs/rss.xml
probe: new, 1 unseen in-window item(s), 5 triaged and dropped by an earlier fire (`--items symantec-security-com` lists them)
  - 2026-12-11 Securing the Agentic AI Enterprise Without Slowing Down Production <https://www.security.com/product-insights/securing-agentic-ai-enterprise-without-slowing-down-production>
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## theregister-security-feed — The Register, Security (discovery feed) [standard/active, new, lookback 170 h, rss, rel C]
url https://www.theregister.com/security/ · feed https://www.theregister.com/security/headlines.atom
probe: new, 11 unseen in-window item(s), 21 triaged and dropped by an earlier fire (`--items theregister-security-feed` lists them)
  - 2026-12-08 Korea’s national AI datacenter cracked through an insecure Nvidia driver <https://www.theregister.com/security/2026/12/08/koreas-national-ai-datacenter-cracked-through-an-insecure-nvidia-driver/5315179>
  - 2026-12-07 Now we’re starting to see AI bots fake sign-in credentials after learning from past attacks <https://www.theregister.com/security/2026/12/07/now-were-starting-to-see-ai-bots-fake-sign-in-credentials-after-learning-from-past-attacks/5315159>
  - 2026-12-07 Google pays $75K bounty for executing code in feedback forms <https://www.theregister.com/security/2026/12/07/google-pays-75k-bounty-for-executing-code-in-feedback-forms/5315091>
  - 2026-12-07 OpenText offloads Webroot, Carbonite and Zix to private equity-backed Securonix <https://www.theregister.com/security/2026/12/07/opentext-offloads-webroot-carbonite-and-zix-to-private-equity-backed-securonix/5315073>
  - 2026-12-07 Max-severity TeamViewer bug chain gives attackers RCE: patch now <https://www.theregister.com/security/2026/12/07/max-severity-teamviewer-bug-chain-gives-attackers-rce-patch-now/5315077> [covered? teamviewer → 2026-12-10/cve-2026-125690-teamviewer-clients-network-code-execution]
  - 2026-12-07 DoorDash data haul tops 273M email addresses <https://www.theregister.com/security/2026/12/07/doordash-data-haul-tops-273m-email-addresses/5314992>
  - 2026-12-07 Ethereum Foundation flags BN254 as insecure and urges Tornado Cash withdrawals <https://www.theregister.com/security/2026/12/07/ethereum-foundation-flags-bn254-as-insecure-and-urges-tornado-cash-withdrawals/5314941>
  - 2026-12-07 Raising the stakes: Why trusted, action-grade data is non-negotiable for AI agents <https://www.theregister.com/security/2026/12/07/sponsored-raising-the-stakes-why-trusted-action-grade-data-is-non-negotiable-for-ai-agents/5314650>
  - 2026-12-07 HashiCorp's keys to the kingdom allegedly nicked in GitHub raid <https://www.theregister.com/security/2026/12/07/hashicorps-keys-to-the-kingdom-allegedly-nicked-in-github-raid/5314969> [covered? hashicorp → 2026-12-10/hashicorp-ci-compromise-secret-stealing-workflows-pushed]
  - 2026-12-07 LG battery biz pulls plug on factories worldwide after cyberattack <https://www.theregister.com/cyber-crime/2026/12/07/lg-battery-biz-pulls-plug-on-factories-worldwide-after-cyberattack/5314932>
  - 2026-12-07 Remember that week when the sky was falling because encryption was almost broken, only except it wasn't at all? <https://www.theregister.com/security/2026/12/07/remember-that-week-when-the-sky-was-falling-because-encryption-was-almost-broken-only-except-it-wasnt-at-all/5314769>
notes …s the article body (confirmed on four articles). | 2026-11-24 intel fire (v4.25): `extract` of article pages returns navigation chrome only; read articles with `url <URL>` and strip tags, or WebFetch.

## ohey-ca — Ohey (ohey.ca web threat research) [standard/candidate, new, lookback 170 h, rss, rel B]
url https://ohey.ca/research/ · feed https://ohey.ca/research/rss.xml
probe: new, 1 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items ohey-ca` lists them)
  - 2026-12-13 We scanned the top 100k websites and found a telecom breach <https://ohey.ca/research/top-100k-web-threats-december-2026/>
notes …security research; content_scope set to general-news so the check still demands a readable, dated, current body (the health_cmd set earlier in this fire was never used for rss records and is removed).

## unit42-timely-threat-intel — Palo Alto Networks Unit 42 timely threat intel (GitHub) [standard/candidate, new, lookback 170 h, bridge, rel B]
url https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel · feed https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commits/main.atom
probe: partial, 0 unseen in-window item(s), 20 triaged and dropped by an earlier fire (`--items unit42-timely-threat-intel` lists them) — every item the feed holds is cited or triaged, but it reaches back only to 2026-12-08T21:13Z · the feed reaches back only to 2026-12-08T21:13Z: read the listing for what the source published between the lookback start and then
notes …orm review: returned to candidate. The 2026-11-20 promotion counted citations of unrelated github.com repositories as this source's runs (two own-account runs, 2026-11-19T0355Z-intel and 2026-12-02T0355Z-intel). Promotion now counts only the source's own account, raw.githubusercontent.com included (content_model.cites_source), so one more contributing run promotes it. Candidates stay in the sweep.

## plc2shell-limes — Limes Security GmbH (plc2shell.com) [standard/candidate, new, lookback 170 h, bridge, rel B]
url https://plc2shell.com/en/plc2shell-vulnerability/ · recipe `sitemap https://plc2shell.com/sitemap.xml`
probe: new, 4 unseen in-window item(s), 3 already cited, 3 triaged and dropped by an earlier fire (`--items plc2shell-limes` lists them) — an earlier fire's probe listed every unseen page: each lastmod moved on an old page, a revision or a re-save, so open one only where a revision would matter (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-10 internet exposure <https://plc2shell.com/de/plc2shell-vulnerability/internet-exposure/> [listed before: its lastmod moved, not a new post]
  - 2026-12-10 threat intel <https://plc2shell.com/en/plc2shell-vulnerability/threat-intel/> [listed before: its lastmod moved, not a new post]
  - 2026-12-10 threat intel <https://plc2shell.com/de/plc2shell-vulnerability/threat-intel/> [listed before: its lastmod moved, not a new post]
  - 2026-12-09 changelog <https://plc2shell.com/de/plc2shell-vulnerability/changelog/> [listed before: its lastmod moved, not a new post]
notes …rgets. | 2026-12-07 (platform review, v4.96): health_cmd set so the planner probes this record mechanically, tested live: the sitemap lists its 8 pages with lastmod (the changelog and vendor tracker).

## eaton-works — Eaton Works (eaton-works.com) [standard/candidate, rotation, lookback 170 h, bridge, rel B]
url https://eaton-works.com
notes …Added 2026-12-12T0356Z-intel: primary for the God Mode at the Border immigration-systems disclosure. The homepage extract lists posts without hrefs; `fetch_source.py url --grep '<slug>' https://eaton-works.com/` returns the post path.

## f6-press-releases — F6 press releases (Russian incident-response vendor) [standard/candidate, rotation, lookback 170 h, bridge, rel B]
url https://www.f6.ru/media-center/press-releases/
notes …2026-11-21 added as a candidate: Original incident-response report of the first exploitation of Cisco Expressway CVE-2026-76466 (2026-11-18) with a log marker and stop-gap, which S1 and S3 both reached only through relays until `extract` read it. Russian; translate. | 2026-12-06 `extract https://www.f6.ru/media-center/press-releases/` (jina) lists Russian-dated releases inline.

## kela-cyber — KELA Cybercrime Threat Intelligence [standard/active, rotation, lookback 170 h, bridge, rel B]
url https://www.kelacyber.com/blog/ · recipe `extract https://www.kelacyber.com/blog/`
notes …ummariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled. | 2026-12-12 2026-12-12 intel run: the sitemap health_cmd now answers HTTP 404 (the academy sitemap path was removed); health_cmd is now the extract of the dated blog listing https://www.kelacyber.com/blog/, which reads with trafilatura-direct and lists each post with its date.

## mozilla-ca-compliance-bugzilla — Mozilla CA Certificate Compliance (Bugzilla) [standard/candidate, rotation, lookback 170 h, bridge, rel A]
url https://bugzilla.mozilla.org/rest/bug?product=CA%20Program&component=CA%20Certificate%20Compliance&order=changeddate%20DESC&limit=10&include_fields=id,summary,last_change_time,status
notes …A incident titles) with no security vocabulary the health check recognises; the recipe itself reads (it fed the eMudhra update). Not a dead source. | 2026-11-13 (2026-11-13T0256Z-intel): content_scope general-news: the REST rows are CA incident titles (PKI vocabulary, not the generic security terms the relevance floor counts); the recipe reads dated rows, relevance is judged by the research sweep.

## nict-cynex-lettice — NICT CYNEX (LETTICE threat-intelligence analysis team) [standard/candidate, rotation, lookback 170 h, bridge, rel A]
url https://cynex.nict.go.jp/library/
notes …(2026-11-01T1312Z-audit): G3 recipe: `extract` and WebFetch return a JS shell; only `jina https://cynex.nict.go.jp/library/` returns the dated item list, so this source spends reader credit. | 2026-11-16 (intel): `python3 tools/fetch_source.py url https://cynex.nict.go.jp/js/data/library-results.json --direct` returns the full dated item list without reader credit; newest item then was 2026-10-13.

## spycloud-labs — SpyCloud Labs (spycloud.com blog) [standard/candidate, rotation, lookback 170 h, bridge, rel B]
url https://spycloud.com/blog/
notes …sis of exposed ARTEX operator servers (the only technical record of the US Agriculture Department intrusion chain). No feed: the listing page reads with extract (about 67 kB, items without dates), so drill each post and take its date from the post. Fits infostealer, stolen-token and AI-driven intrusion research. | 2026-12-10 fetch_method bridge: read with fetch_source.py extract on the listing URL

## striga-research — Striga research blog (striga.ai) [standard/candidate, rotation, lookback 170 h, bridge, rel B]
url https://www.striga.ai/research
notes …Added 2026-12-12T0356Z-intel: primary for the Apache httpd h2oodwink write-up (CVE-2026-137827) with a full exploit chain and timeline; reads with extract.

## trellix — Trellix Blogs [standard/active, rotation, lookback 170 h, webfetch, rel B]
url https://www.trellix.com/blogs/
notes …ate. | 2026-12-06 platform review: fetch_method bridge to webfetch. Direct reads time out from the container (2026-12-03, 2026-12-05) and extract reads the listing only through the reader, so every health sweep filed a needs-content-fix repair order for a known wall. WebFetch reads outside the container, the health check now reports the record as webfetch-only, and extract stays worth a try first.

## Active-threat press watch (run by the planner: Google News US edition, en, the window only)
English headlines naming the actors, campaigns, malware and tools the window's threat, incident and research entries carry most (searched: ARTEX, CyberAv3ngers, Coruna, DarkSword, Shahid Kaveh, PLUME CASTLE, FLASHHILL, COLDSTART, Cairn, Akira). Each is a candidate development on a covered story: drill a line only for what its entry lacks (a new victim or victim class, a new vector, CVE or capability, an authority statement or attribution), claim it first and pivot to the primary (the authority, the lab, the victim). A line that names a government or critical-infrastructure victim gets a ledger note with its disposition.
53 article(s) an earlier fire's agents already saw are left out.
2026-12-09 15:35Z | OrcaRouter | orcarouter.ai | Triple Whale breach: ARTEX AI agents and 74,000 merchants [covered? artex → 2026-10-30/vapor-panda-artex-agentic-campaign-foreign-ministries; artex → 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse]
2026-12-09 13:44Z | CrowdStrike | crowdstrike.com | ARTEX and the Rise of Agentic Cyberattacks: Ten Steps Security Leaders Must Take Now [covered? artex → 2026-10-30/vapor-panda-artex-agentic-campaign-foreign-ministries; artex → 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse]
2026-12-09 09:44Z | Unite.AI | unite.ai | FBI Says ARTEX Attacks Can Exfiltrate Data in Under Three Hours [covered? artex → 2026-10-30/vapor-panda-artex-agentic-campaign-foreign-ministries; artex → 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse]
2026-12-09 07:42Z | OrcaRouter | orcarouter.ai | How to Install ARTEX: Installer, Compose, Local [covered? artex → 2026-10-30/vapor-panda-artex-agentic-campaign-foreign-ministries; artex → 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse]
2026-12-09 07:42Z | OrcaRouter | orcarouter.ai | What Is ARTEX? A Planner With a Recording Proxy [covered? artex → 2026-10-30/vapor-panda-artex-agentic-campaign-foreign-ministries; artex → 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse]
2026-12-08 21:31Z | Fast Company | fastcompany.com | What is ARTEX, the AI hacking tool believed to be behind the U.K. government cyberattack? (not among the 33 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first) [covered? artex → 2026-10-30/vapor-panda-artex-agentic-campaign-foreign-ministries; artex → 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse]
2026-12-08 19:42Z | Yahoo Finance | finance.yahoo.com | Miggo Security First to Launch Solution for ARTEX and Similar AI Attackers: Run Them Safely, Then Mitigate What They Find [covered? artex → 2026-10-30/vapor-panda-artex-agentic-campaign-foreign-ministries; artex → 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse]
2026-12-08 18:08Z | Beinsure | beinsure.com | FBI warns of super intelligence cyberattacks using ARTEX framework [covered? artex → 2026-10-30/vapor-panda-artex-agentic-campaign-foreign-ministries; artex → 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse]
2026-12-07 16:33Z | OrcaRouter | orcarouter.ai | Perplexity fends off a Cairn agent, then finds two breaches [covered? cairn → 2026-09-23/gambit-ai-agent-retail-skimmer-campaign-strix-cairn-hermes]

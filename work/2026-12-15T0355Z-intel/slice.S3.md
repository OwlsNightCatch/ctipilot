# Your mission (S3)

Which primary technical research in-window changes how a defender reasons about a technique class? Which malware analyses carry detection-relevant behavior? Which new clusters or attribution shifts came from telemetry-holding labs? Did a periodic or annual report land (flag `ANNUAL REPORT — {name}`)? What did the English press report in-window about the actors, campaigns, malware and tools the brief carries most (the planner's active-threat press watch closing `slice.S3.md`, v4.114), and does any line add a victim, vector, capability, authority statement or attribution the entry lacks? Shape: lab write-ups read in full (never the digest), original investigative reporting. A repackaging of another lab's finding is a lead to that lab.

# Slice S3 — 51 records (window 26 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row). An item marked `[covered? <term> → <entry>]` names a story that in-window entry carries (its parenthesis: whether the entry cites this publisher, and whether the item is dated after the entry's last update, v4.122): open it only when its title promises a development the entry lacks, which an uncited publisher or a later date makes likely (`coverage_lookup.py check` prints the entry), and when the term is a false match, triage it as new. A mark reading `<CVE> (older entry)` names an entry outside the coverage window that carries the CVE: news on it is most likely a development, an update record on that entry when it clears PD-11.

## akamai-sirt — Akamai Security Intelligence Group [standard/active, new, lookback 26 h, rss, rel B]
url https://feeds.feedburner.com/akamai/blog
probe: new, 1 unseen in-window item(s)
  - 2026-12-14 How to Evaluate an AI Usage Control Solution <https://www.akamai.com/blog/security/2026/dec/how-to-evaluate-ai-usage-control-solution>
notes …only a 1.7 KB fragment of a post body; use WebFetch for full Akamai post bodies. | 2026-10-17 (2026-10-17T0256Z-intel): S3: extract returned a full 10 KB post body; try extract first, WebFetch second.

## checkpoint-research — Check Point Research [standard/active, new, lookback 26 h, rss, rel B]
url https://research.checkpoint.com/ · feed https://research.checkpoint.com/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-14 14th December– Threat Intelligence Report <https://research.checkpoint.com/2026/14th-december-threat-intelligence-report/>
notes … rss_url pinned to https://research.checkpoint.com/feed/ (fetch_method is rss but the feed lived only in the notes, so it never reached the research slice). (2026-09-29 operator-directed setup review)

## citizen-lab — Citizen Lab [standard/active, new, lookback 26 h, rss, rel B]
url https://citizenlab.ca/category/research/ · feed https://citizenlab.ca/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-14 John Scott-Railton Testifies Before the European Parliament <https://citizenlab.ca/john-scott-railton-testifies-before-the-european-parliament/>
notes …a/research/ for the newest report. | 2026-12-12 2026-12-12 intel run: content_scope general-news, the feed titles are digital-rights and policy research (journalism, surveillance), few security terms.

## crowdstrike — CrowdStrike Threat Research [standard/active, new, lookback 26 h, rss, rel B]
url https://www.crowdstrike.com/en-us/blog/category.counter-adversary-operations/ · feed https://www.crowdstrike.com/en-us/blog/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-14 How the Falcon Platform Defends Against CVE-2026-142748 (NemesIIS) <https://www.crowdstrike.com/en-us/blog/crowdstrike-falcon-platform-defends-against-nemesiis/> [covered? CVE-2026-142748 → 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net (publisher not cited, older than its last update)]
notes …). The probe keeps the dated all-blog feed, which carries product posts too. The health check now judges a titles-only feed by this same-host page, so the standing irrelevant verdict was a false flag.

## csa-labs — Cloud Security Alliance — Lab Space (Research Notes) [standard/active, new, lookback 26 h, bridge, rel C]
url https://labs.cloudsecurityalliance.org/research/ · recipe `sitemap https://labs.cloudsecurityalliance.org/news-sitemap.xml --prefix https://labs.cloudsecurityalliance.org/research/`
probe: new, 9 unseen in-window item(s)
  - 2026-12-14 Frontier Ready Digest - 14 December 2026 <https://labs.cloudsecurityalliance.org/research/frontier-ready-digest-20261214/>
  - 2026-12-14 Frontier Ready Daily - 14 December 2026 <https://labs.cloudsecurityalliance.org/research/frontier-ready-daily-20261214/>
  - 2026-12-14 CISO Daily Briefing - 2026-12-14 <https://labs.cloudsecurityalliance.org/research/alt-ciso-briefing-2026-12-14/>
  - 2026-12-14 CISO Daily Briefing - December 14, 2026 <https://labs.cloudsecurityalliance.org/research/ciso-daily-briefing-20261214/>
  - 2026-12-14 Payment Orchestration as a Hidden Concentration Point: Lessons from APEXX <https://labs.cloudsecurityalliance.org/research/csa-research-note-payment-orchestration-concentration-apexx/>
  - 2026-12-14 UK AISI Frontier AI Best Practices: Security Implications and Guidance <https://labs.cloudsecurityalliance.org/research/csa-research-note-aisi-frontier-technical-best-practices-v1/>
  - 2026-12-14 Patched but Still Owned: ARTEX-Driven ASP.NET Machine Key Theft <https://labs.cloudsecurityalliance.org/research/csa-research-note-nemesiis-machine-key-persistence-20261214/> [covered? artex → 2026-10-30/vapor-panda-artex-agentic-campaign-foreign-ministries (publisher not cited, dated after its last update); artex → 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse (publisher not cited, dated after its last update)]
  - 2026-12-14 FortiManager CVE-2026-147577: Unauthenticated Takeover of the Management Plane <https://labs.cloudsecurityalliance.org/research/csa-research-note-fortimanager-cve-2026-147577-20261214-csa/> [covered? CVE-2026-147577 → 2026-12-10/cve-2026-147577-fortinet-fortimanager-and-fortianalyzer (publisher not cited, dated after its last update)]
  - 2026-12-14 TeamViewer CVE-2026-125690: A CVSS 10 Chain in the AI Patch-Diffing Era <https://labs.cloudsecurityalliance.org/research/csa-research-note-teamviewer-cve-2026-125690-20261214-csa-st/> [covered? CVE-2026-125690 → 2026-12-10/cve-2026-125690-teamviewer-clients-network-code-execution (publisher not cited, dated after its last update)]
notes …e health check reads it inside the container (extract+direct), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## cyberscoop — CyberScoop [standard/active, new, lookback 26 h, rss, rel B]
url https://cyberscoop.com/ · feed https://cyberscoop.com/feed/
probe: new, 4 unseen in-window item(s)
  - 2026-12-14 House Rules tees up full vote on NDAA, FISA renewal <https://cyberscoop.com/house-rules-committee-advances-ndaa-fisa-section-702-reauthorization/>
  - 2026-12-14 Researchers baited AI agents with retro video games. It worked. <https://cyberscoop.com/tracebit-research-retro-video-games-distract-ai-hacking-agents/>
  - 2026-12-14 Akira ransomware gang’s infrastructure seized in 12-country crackdown <https://cyberscoop.com/akira-ransomware-gangs-infrastructure-seized-in-12-country-crackdown/>
  - 2026-12-14 The FCC must secure the nervous system of the AI age <https://cyberscoop.com/fcc-chinese-optical-transceivers-ai-data-center-security-op-ed/>
notes …26-09-29: rss_url pinned to https://cyberscoop.com/feed/ (fetch_method is rss but the feed lived only in the notes, so it never reached the research slice). (2026-09-29 operator-directed setup review)

## darkreading — Dark Reading [standard/active, new, lookback 26 h, rss, rel C]
url https://www.darkreading.com/rss.xml
probe: new, 3 unseen in-window item(s)
  - 2026-12-14 US Government Agencies Hit by AI-Driven NemesIIS Attacks <https://www.darkreading.com/cyberattacks-data-breaches/us-government-agencies-hit-nemesiis-attacks>
  - 2026-12-14 StormBamboo Uses Nepali Disaster to Phish Tibetans <https://www.darkreading.com/cyberattacks-data-breaches/stormbamboo-nepali-disaster-phish-tibetans>
  - 2026-12-14 Shai-Hulud Returns, This Time Targeting AI Agents <https://www.darkreading.com/cyberattacks-data-breaches/shai-hulud-returns-targeting-ai-agents>
notes …se the feed and pivot to the named primaries instead. | 2026-11-23 run (2026-11-23T0355Z-intel): extract falls through to the metered reader rung; prefer the feed item text where it carries the story.

## elastic-seclabs — Elastic Security Labs [standard/active, new, lookback 26 h, rss, rel B]
url https://www.elastic.co/security-labs · feed https://www.elastic.co/security-labs/rss/feed.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-14 One extra file turns AWS HealthOmics MCP linting into code execution <https://www.elastic.co/security-labs/threat-command/aws-healthomics-mcp-code-execution-cve-2026-142134>
notes …urity-report) that links the full PDF; read the PDF with `fetch_source.py pdf`. Fires of 2026-11-0x dropped the November threats, etc. report as landing-page-only; the audit recovered it from the PDF.

## hackernews — The Hacker News [standard/active, new, lookback 26 h, rss, rel C]
url https://feeds.feedburner.com/TheHackersNews · feed https://feeds.feedburner.com/TheHackersNews
probe: new, 11 unseen in-window item(s)
  - 2026-12-14 Microsoft 365 Flaw Let Attackers Spoof Over 100 Brands and Bypass Email Authentication <https://thehackernews.com/2026/12/microsoft-365-flaw-let-attackers-spoof.html>
  - 2026-12-14 Police Seize Over 300 Servers and Domains, €3 Million in Akira Ransomware Takedown <https://thehackernews.com/2026/12/police-seize-over-300-servers-and.html>
  - 2026-12-14 ⚡ Recap: Microsoft IIS 0-Day, iPhone Spyware, Crypto Wallet Implants, Fake AI Tools and More <https://thehackernews.com/2026/12/recap-microsoft-iis-0-day-iphone.html> [covered? microsoft iis → 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw (publisher not cited, dated after its last update)]
  - 2026-12-14 Researchers Identify Kryptos Logic as Supplier of Zero-Days Used in Predator Spyware Attacks <https://thehackernews.com/2026/12/researchers-identify-kryptos-logic-as.html>
  - 2026-12-14 Official Zotero MCP Server Release Hijacked to Deliver Malware for Windows and macOS <https://thehackernews.com/2026/12/official-zotero-mcp-server-release.html>
  - 2026-12-14 Your CI/CD Pipeline Has Production Access. Who Controls It? <https://thehackernews.com/2026/12/your-cicd-pipeline-has-production.html>
  - 2026-12-14 Malware Found in Official Mailbird Email Client Installers and In-App Updates for Windows <https://thehackernews.com/2026/12/malware-found-in-official-mailbird.html>
  - 2026-12-14 Etherscan Says Attackers Exploited ASP.NET and IIS Flaws to Breach Some Servers <https://thehackernews.com/2026/12/etherscan-says-attackers-exploited.html>
  - 2026-12-14 India Orders WhatsApp, Telegram, and Signal to Bind Accounts to SIMs From January 2027 <https://thehackernews.com/2026/12/india-orders-whatsapp-telegram-and.html>
  - 2026-12-14 Attackers Exploit Critical Vite Bug to Plant Backdoor Targeting Claude Code and Codex <https://thehackernews.com/2026/12/attackers-exploit-critical-vite-bug-to.html>
  - 2026-12-14 Mitel Issues Revised MiCollab Hardening Script for Actively Exploited Flaws Ahead of Patches <https://thehackernews.com/2026/12/mitel-issues-revised-micollab-hardening.html> [covered? micollab → 2026-12-04/mitel-misa-2026-0015-micollab-and-mivb-svi-vulnerabilities (publisher not cited, dated after its last update); micollab → 2026-11-18/mitel-micollab-misa-2026-0012-awv-unauth-command-injection (publisher not cited, dated after its last update)]
notes …pped at 50 items (about 3.5 days), shorter than a 148 h lookback; supplement with `url https://thehackernews.com/2026/10/` (monthly archive, not strictly newest-first) and read each post with extract.

## helpnetsecurity — Help Net Security [standard/active, new, lookback 26 h, rss, rel C]
url https://www.helpnetsecurity.com/ · feed https://www.helpnetsecurity.com/feed/ · recipe `sitemap https://www.helpnetsecurity.com/news-sitemap.xml`
probe: new, 13 unseen in-window item(s) · the 8 with a security word in the title lead, newest first within each group
  - 2026-12-14 Police disrupt over 300 servers and domains used by Akira ransomware <https://www.helpnetsecurity.com/2026/12/14/akira-ransomware-takedown-europol/>
  - 2026-12-14 RSA ID Plus Sovereign brings passwordless authentication to air-gapped networks <https://www.helpnetsecurity.com/2026/12/14/rsa-id-plus-sovereign/>
  - 2026-12-14 PRE Security’s FORENSEEK uses AI agents to reconstruct data breaches <https://www.helpnetsecurity.com/2026/12/14/pre-security-forenseek/>
  - 2026-12-14 Deloitte breach exposes employees’ bank account numbers, compensation details <https://www.helpnetsecurity.com/2026/12/14/deloitte-breach-exposes-employees-bank-account-numbers-compensation-details/>
  - 2026-12-14 EVE Online players warned their secret identities are no longer safe after data breach <https://www.helpnetsecurity.com/2026/12/14/eve-online-data-breach-player-identities/>
  - 2026-12-14 NemesIIS attacks escalate to ransomware, AI-driven intrusions at US government servers <https://www.helpnetsecurity.com/2026/12/14/nemesiis-attacks-escalate-to-ransomware/>
  - 2026-12-14 Cyber incident disrupts Microsoft services at UK’s nuclear fusion research agency <https://www.helpnetsecurity.com/2026/12/14/uk-atomic-energy-authority-cyber-incident-microsoft-services/>
  - 2026-12-14 Healthcare’s median ransom payment hits $1.5 million <https://www.helpnetsecurity.com/2026/12/14/sophos-healthcare-ransomware-attacks-report/>
  - 2026-12-14 LiteLLM raises $24.7 million to expand its enterprise AI platform <https://www.helpnetsecurity.com/2026/12/14/litellm-24-7-million-funding/>
  - 2026-12-14 AiSOC: Open-source AI security operations center <https://www.helpnetsecurity.com/2026/12/14/aisoc-open-source-ai-soc/>
  - 2026-12-14 Digital identity bribery is possible with EU wallet credentials, researchers show <https://www.helpnetsecurity.com/2026/12/14/digital-identity-bribery-eu-wallet-credentials/>
  - 2026-12-14 Job seekers hesitate to ask the questions that could protect them from scams <https://www.helpnetsecurity.com/2026/12/14/job-seekers-scams-linkedin-survey/>
  - … 1 more: `python3 tools/plan_sweep.py <run-id> --items helpnetsecurity`
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## huntress — Huntress Labs [standard/active, new, lookback 26 h, rss, rel B]
url https://www.huntress.com/blog · feed https://www.huntress.com/blog/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-14 Hostile Harbor Phishing Kit: Scripted Account Takeover | Huntress <https://www.huntress.com/blog/hostile-harbor-phishing-kit>
notes …dates inside; re-read it for later updates. | 2026-11-13 run: the RSS lags the site; after the feed, WebFetch https://www.huntress.com/blog (it showed the 2026-11-12 device-code post the feed lacked).

## infosec-magazine — Infosecurity Magazine [standard/active, new, lookback 26 h, rss, rel C]
url https://www.infosecurity-magazine.com/rss/news/
probe: new, 7 unseen in-window item(s)
  - 2026-12-14 Vite Flaw Exploited to Steal AI Coding Tool Logins <https://www.infosecurity-magazine.com/news/vite-flaw-ai-coding-tool-logins/>
  - 2026-12-14 Global Law Enforcement Operation Targets Akira Ransomware Gang <https://www.infosecurity-magazine.com/news/law-enforcement-operation-akira/>
  - 2026-12-14 UK Blames Russia's FSB For June Cyber-Attack on Energy Sector <https://www.infosecurity-magazine.com/news/uk-fsb-centre-16-energy-cyber/>
  - 2026-12-14 Monash IVF Patient Data Published Online Following Cyber-Attack <https://www.infosecurity-magazine.com/news/monash-ivf-data-published/>
  - 2026-12-14 International Law Enforcement Dismantles Kazu Ransomware Operation <https://www.infosecurity-magazine.com/news/law-enforcement-dismantles-kazu/>
  - 2026-12-14 UK Holds Largest Ever Cyber-Attack Exercise <https://www.infosecurity-magazine.com/news/uk-holds-largest-ever-cyberattack/>
  - 2026-12-14 Scores of US Government Sites Compromised by NemesIIS and ARTEX <https://www.infosecurity-magazine.com/news/us-govt-sites-compromised-nemesiis/> [covered? artex → 2026-10-30/vapor-panda-artex-agentic-campaign-foreign-ministries (publisher not cited, dated after its last update); artex → 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse (publisher not cited, dated after its last update)]
notes …d — RSS and article WebFetch both work.. | 2026-07-05 admiralty audit: C — reputable trade press, mostly re-reporting with some original interviews; corroborate before acting. MEDIUM->C, stays active.

## kaspersky-securelist — Kaspersky Securelist (GReAT) [standard/active, new, lookback 26 h, rss, rel B]
url https://securelist.com/ · feed https://securelist.com/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-14 The cloud’s External layer: how pentesters cross the first trust boundary <https://securelist.com/how-pentesters-cross-the-first-trust-boundary/122280/>
notes …-intel): surfaced Operation ShadowCloud (GitDoor, GraphDoor; published as an entry) from the 168 h lookback; the AuditTeam/OpsAgent post of 2026-11-18 was read and dropped as outside the constituency.

## malware-news — malware.news [standard/active, new, lookback 26 h, rss, rel C]
url https://malware.news · feed https://malware.news/latest.rss
probe: new, 30 unseen in-window item(s) · the feed reaches back only to 2026-12-14T13:56Z: read the listing for what the source published between the lookback start and then
  - 2026-12-15 ISC Stormcast For Tuesday, December 15th, 2026 https://isc.sans.edu/podcastdetail/10218, (Tue, Dec 15th) <https://malware.news/t/isc-stormcast-for-tuesday-december-15th-2026-https-isc-sans-edu-podcastdetail-10218-tue-dec-15th/128289>
  - 2026-12-15 How the Falcon Platform Defends Against CVE-2026-142748 (NemesIIS) <https://malware.news/t/how-the-falcon-platform-defends-against-cve-2026-142748-nemesiis/128288> [covered? CVE-2026-142748 → 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net (publisher not cited, dated after its last update)]
  - 2026-12-15 Barnes & Noble warns customers of data breach <https://malware.news/t/barnes-noble-warns-customers-of-data-breach/128287>
  - 2026-12-15 RU: Moscow film school suspends instructor after hackers expose sexual harassment allegations <https://malware.news/t/ru-moscow-film-school-suspends-instructor-after-hackers-expose-sexual-harassment-allegations/128286>
  - 2026-12-15 FTC Rescinds Policy Statement On Breaches Suffered By Health Apps <https://malware.news/t/ftc-rescinds-policy-statement-on-breaches-suffered-by-health-apps/128285>
  - 2026-12-15 A Practical Playbook for BigQuery Cost Forensics — Part 1 : What’s in Your Project? <https://malware.news/t/a-practical-playbook-for-bigquery-cost-forensics-part-1-what-s-in-your-project/128284>
  - 2026-12-14 Maryland declares state of emergency after unemployment systems hack <https://malware.news/t/maryland-declares-state-of-emergency-after-unemployment-systems-hack/128283>
  - 2026-12-14 From NemesIIS exploit to Weaxor ransomware in 57 seconds <https://malware.news/t/from-nemesiis-exploit-to-weaxor-ransomware-in-57-seconds/128282>
  - 2026-12-14 What the National Cyber Action Plan Means for UK Organisations <https://malware.news/t/what-the-national-cyber-action-plan-means-for-uk-organisations/128281>
  - 2026-12-14 IOFA Feeds Flag 100 New Google Impersonation Domains as They Are Set Up <https://malware.news/t/iofa-feeds-flag-100-new-google-impersonation-domains-as-they-are-set-up/128280>
  - 2026-12-14 Matching Machine Speed: The Arctic Wolf Agentic SOC Response to NemesIIS <https://malware.news/t/matching-machine-speed-the-arctic-wolf-agentic-soc-response-to-nemesiis/128279>
  - 2026-12-14 Progress security advisory (AV26-1265) <https://malware.news/t/progress-security-advisory-av26-1265/128278>
  - … 18 more: `python3 tools/plan_sweep.py <run-id> --items malware-news`
notes …atest.rss caps at 30 items and /c/news.rss fails; `?page=1..9` on latest.rss reaches back about a week (to 2026-10-02). | 2026-10-19 intel run S3: `feed https://malware.news/latest.rss?page=N 30` for N=1..3 reaches back to 2026-10-14 13:00 UTC; each topic summary carries the originating article link. | 2026-11-06 (S3): `feed ...latest.rss?page=N 30` for N=0..6 reaches back to 2026-10-29 12:35 UTC.

## malwarebytes — Malwarebytes Labs [standard/active, new, lookback 26 h, rss, rel B]
url https://www.malwarebytes.com/blog · feed https://www.malwarebytes.com/blog/feed/
probe: new, 3 unseen in-window item(s)
  - 2026-12-14 Gift card outages leave some families unable to pay for groceries <https://www.malwarebytes.com/blog/news/2026/12/gift-card-outages-leave-some-families-unable-to-pay-for-groceries>
  - 2026-12-14 Ledger flaw could let attackers spend your bitcoin remotely <https://www.malwarebytes.com/blog/bugs/2026/12/ledger-flaw-could-let-attackers-spend-your-bitcoin-remotely>
  - 2026-12-14 A week in security (December 7 – December 13) <https://www.malwarebytes.com/blog/news/2026/12/a-week-in-security-december-7-december-13-2>
notes …ews). Reliability HIGH->B, status stays active. | 2026-10-11 quality audit: dated RSS feed on the direct transport, about 20 items per 8 days; for lookbacks beyond a week use the weekly roundup posts.

## msft-ti — Microsoft Threat Intelligence [standard/active, new, lookback 26 h, rss, rel B]
url https://www.microsoft.com/en-us/security/blog/topic/threat-intelligence/ · feed https://www.microsoft.com/en-us/security/blog/topic/threat-intelligence/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-14 Agentic offensive framework used in software supply chain attack affecting hundreds <https://www.microsoft.com/en-us/security/blog/2026/12/14/agentic-offensive-framework-used-software-supply-chain-attack-affecting-hundreds/>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## netcraft — Netcraft [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.netcraft.com/blog/ · recipe `sitemap https://www.netcraft.com/sitemap.xml 800 --prefix https://www.netcraft.com/blog/`
probe: new, 2 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  udrp complaint vs phishing takedown <https://www.netcraft.com/blog/udrp-complaint-vs-phishing-takedown>
  -  netcraft 2027 cybersecurity predictions <https://www.netcraft.com/blog/netcraft-2027-cybersecurity-predictions>
notes …: the health check reads it inside the container (health_cmd), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## reliaquest — ReliaQuest Threat Research [standard/active, new, lookback 26 h, bridge, rel B]
url https://reliaquest.com/blog/ · feed https://reliaquest.com/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-14 Brian Murphy: AI Has Made Hacking Cheaper, Faster, and Easier Than Ever <https://reliaquest.com/blog/brian-murphy-ai-has-made-hacking-cheaper-faster-and-easier-than-ever/>
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-11-23). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## sans-isc — SANS Internet Storm Center [standard/active, new, lookback 26 h, rss, rel B]
url https://isc.sans.edu/diaryarchive.html · feed https://isc.sans.edu/rssfeed.xml · recipe `feed https://isc.sans.edu/rssfeed.xml 10`
probe: new, 2 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items sans-isc` lists them)
  - 2026-12-15 ISC Stormcast For Tuesday, December 15th, 2026 https://isc.sans.edu/podcastdetail/10218, (Tue, Dec 15th) <https://isc.sans.edu/diary/rss/33624>
  - 2026-12-14 Multiple Stages Phishing with Lure Stored in an HTML <div>, (Mon, Dec 14th) <https://isc.sans.edu/diary/rss/33622>
notes …26-11-27 block was transient; recipe unchanged. | 2026-12-14 2026-12-14 (S3): extract of isc.sans.edu diary pages returns an Access Restricted block page from this container; WebFetch reads the diary.

## schneier — Schneier on Security [standard/active, new, lookback 26 h, rss, rel C]
url https://www.schneier.com/blog/ · feed https://www.schneier.com/feed/atom/ · recipe `extract https://www.schneier.com/`
probe: new, 2 unseen in-window item(s)
  - 2026-12-14 Upcoming Speaking Engagements <https://www.schneier.com/blog/archives/2026/12/upcoming-speaking-engagements-63.html>
  - 2026-12-14 AI Solves J.O. Mauborgone’s 1915 Cipher <https://www.schneier.com/blog/archives/2026/12/ai-solves-j-o-mauborgones-1915-cipher.html>
notes …ainer, and the reader passes the feed through as raw XML, which the probe and `feed` now parse with dates (before, the reader fallback found no items). Where the reader is out too, read with WebFetch.

## securityaffairs — Security Affairs [standard/active, new, lookback 26 h, rss, rel C]
url https://securityaffairs.com/ · feed https://securityaffairs.com/feed
probe: new, 6 unseen in-window item(s)
  - 2026-12-14 Akira Ransomware Gang Disrupted: One Arrest and EUR 3 Million Seized <https://securityaffairs.com/205549/cyber-crime/akira-ransomware-gang-disrupted-one-arrest-and-eur-3-million-seized.html>
  - 2026-12-14 Hackers Exploit Microsoft IIS Flaw to Target Hundreds of Government Agencies, including NASA and Energy Department <https://securityaffairs.com/205495/security/hackers-exploit-microsoft-iis-flaw-to-target-hundreds-of-government-agencies-including-nasa-and-energy-department.html> [covered? microsoft iis → 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw (publisher not cited, dated after its last update)]
  - 2026-12-14 UK Accuses Russian FSB Unit of Targeting Energy Infrastructure <https://securityaffairs.com/205512/security/uk-accuses-russian-fsb-unit-of-targeting-energy-infrastructure.html>
  - 2026-12-14 Reserve Bank Goes Offline as New Zealand Faces Rising Cyber Threats <https://securityaffairs.com/205496/cyber-crime/reserve-bank-goes-offline-as-new-zealand-faces-rising-cyber-threats.html>
  - 2026-12-14 Woolworths Puts a A$180 Million Price on a Week of Cyber Attacks <https://securityaffairs.com/205481/hacking/woolworths-puts-a-a180-million-price-on-a-week-of-cyber-attacks.html>
  - 2026-12-14 NemesIIS Exploitation Hits 96 Organizations, Including US Government <https://securityaffairs.com/205454/hacking/nemesiis-exploitation-hits-96-organizations-including-us-government.html>
notes …y outlet; always pivot to the primary advisory it links. Status stays active. | 2026-11-02 intel run (S3): rss_url pinned to https://securityaffairs.com/feed; `?paged=N` pages back ten items per page.

## securityweek — SecurityWeek [standard/active, new, lookback 26 h, rss, rel B]
url https://www.securityweek.com/ · feed https://www.securityweek.com/feed/
probe: new, 10 unseen in-window item(s)
  - 2026-12-14 Suspected Kazu Ransomware Operator Arrested in Morocco <https://www.securityweek.com/suspected-kazu-ransomware-operator-arrested-in-morocco/>
  - 2026-12-14 Medical Imaging Giant RadNet Discloses Multiple Cybersecurity Incidents <https://www.securityweek.com/medical-imaging-giant-radnet-discloses-multiple-cybersecurity-incidents/>
  - 2026-12-14 Critical Vite Vulnerability Exploited Before CVE Publication <https://www.securityweek.com/critical-vite-vulnerability-exploited-before-cve-publication/>
  - 2026-12-14 Social Security Administration Cuts Off Some Computer Connections From States Amid Cyberattacks <https://www.securityweek.com/social-security-administration-cuts-off-some-computer-connections-from-states-amid-cyberattacks/>
  - 2026-12-14 MedCom Solutions Data Breach Affects 500,000 People <https://www.securityweek.com/medcom-solutions-data-breach-affects-500000-people/>
  - 2026-12-14 Deloitte Notifies US Employees of Payroll Data Breach <https://www.securityweek.com/deloitte-notifies-us-employees-of-payroll-data-breach/>
  - 2026-12-14 US Government Servers Hacked via NemesIIS Flaw in AI-Driven Attacks <https://www.securityweek.com/us-government-servers-hacked-via-nemesiis-flaw-in-ai-driven-attacks/>
  - 2026-12-14 British Leader Says Russia was Behind a Cyberattack on the UK Energy Sector in June <https://www.securityweek.com/british-leader-says-russia-was-behind-a-cyberattack-on-the-uk-energy-sector-in-june/>
  - 2026-12-14 Trump Orders Federal Cybersecurity Review as AI-Fueled Attacks Hit States <https://www.securityweek.com/trump-orders-federal-cybersecurity-review-as-ai-fueled-attacks-hit-states/>
  - 2026-12-14 Five European Airlines Disclose Customer Data Breaches <https://www.securityweek.com/five-european-airlines-disclose-customer-data-breaches/>
notes …d is now rss with that feed; WebFetch stays the fallback for article bodies extract cannot read. | 2026-11-11 run note: the feed is only 10 items deep; a 146 h lookback needs WebFetch of the homepage.

## seqrite-labs — Seqrite Labs (Quick Heal Technologies research arm) [standard/active, new, lookback 26 h, rss, rel B]
url https://www.seqrite.com/blog/ · feed https://www.seqrite.com/blog/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-14 “SORRY” Ransomware Campaign Exploits Unpatched IIS Servers via NemesIIS Flaw <https://www.seqrite.com/blog/sorry-ransomware-campaign-exploits-unpatched-iis-servers-via-nemesiis-flaw/>
notes …29: rss_url pinned to https://www.seqrite.com/blog/feed/ (fetch_method is rss but the feed lived only in the notes, so it never reached the research slice). (2026-09-29 operator-directed setup review)

## socradar — SOCRadar (Threat Research Unit) [standard/active, new, lookback 26 h, bridge, rel C]
url https://socradar.io/blog/ · feed https://socradar.io/feed/
probe: new, 3 unseen in-window item(s)
  - 2026-12-14 ShadowWraith: Microsoft Unpacks Secret Blizzard’s .NET Backdoor <https://socradar.io/blog/shadowwraith-secret-blizzard-net-backdoor/> [covered? secret blizzard → 2026-12-12/secret-blizzard-microsoft-reverse-engineers-shadowwraith (publisher not cited, dated after its last update)]
  - 2026-12-14 Top 10 Cybersecurity Services MSSPs Offer <https://socradar.io/blog/top-cybersecurity-services-mssps-offer/>
  - 2026-12-14 Adobe, IHG, Israeli Air Defense, Vexy RaaS, Houston ISD, Taiwan SCADA, and Drone Spoofing Tool <https://socradar.io/blog/adobe-ihg-israeli-air-defense-vexy-raas/>
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## sophos-xops — Sophos X-Ops (incl. former Secureworks CTU) [standard/active, new, lookback 26 h, rss, rel B]
url https://www.sophos.com/en-us/blog · feed https://www.sophos.com/en-us/blog/feed?id=blt6f15f4f7deaf4242
probe: new, 1 unseen in-window item(s)
  - 2026-12-14 Getting ready for post-quantum cryptography: what Sophos Firewall customers can do today <https://www.sophos.com/en-us/blog/getting-ready-for-post-quantum-cryptography-what-sophos-firewall-customers-can-do-today>
notes … | 2026-12-05 (2026-12-05T0355Z-intel) every sophos.com read timed out again (sweep and a re-probe); egress problem recorded 2026-12-02/03, not content death; read the feed with WebFetch; no demotion.

## sygnia — Sygnia [standard/active, new, lookback 26 h, rss, rel B]
url https://www.sygnia.co/blog/ · feed https://www.sygnia.co/feed
probe: new, 1 unseen in-window item(s)
  - 2026-12-14 Cyber Resilience Best Practices: Strategy, Framework & Tools <https://www.sygnia.co/blog/cyber-resilience-best-practices/>
notes …12-03), so the record reads through its feed and the health check judges it from inside the container. The listing and sitemap still answer 403; read posts with extract or, where that fails, WebFetch.

## therecord — The Record (Recorded Future News) [standard/active, new, lookback 26 h, rss, rel B]
url https://therecord.media/ · feed https://therecord.media/feed · recipe `sitemap https://therecord.media/sitemaps/page-1.xml --prefix https://therecord.media/`
probe: new, 7 unseen in-window item(s) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-14 ransomware kazu morocco arrest <https://therecord.media/ransomware-kazu-morocco-arrest>
  - 2026-12-14 akira ransomware takedown <https://therecord.media/akira-ransomware-takedown>
  - 2026-12-14 moscow film school suspens instructor hack sexual harassment <https://therecord.media/moscow-film-school-suspens-instructor-hack-sexual-harassment>
  - 2026-12-14 social security cuts links to state systems unemployment <https://therecord.media/social-security-cuts-links-to-state-systems-unemployment>
  - 2026-12-14 iran cyberattacks france eu <https://therecord.media/iran-cyberattacks-france-eu>
  - 2026-12-14 poland airline cyberattack europe <https://therecord.media/poland-airline-cyberattack-europe>
  - 2026-12-14 uk blames fsb for energy cyberattack <https://therecord.media/uk-blames-fsb-for-energy-cyberattack>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## unit42 — Palo Alto Networks Unit 42 [standard/active, new, lookback 26 h, rss, rel B]
url https://unit42.paloaltonetworks.com/ · feed https://unit42.paloaltonetworks.com/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-14 Booba Project: A New Extortion Group Targeting Healthcare <https://unit42.paloaltonetworks.com/booba-project-extortion/>
notes …-12-01: the CyberAv3ngers OT staging analysis (2026-11-30) reads in full with `extract` and is the primary of the published entry 2026-12-01/unit42-cyberav3ngers-tgr-sta-1128-vps-staging-exposed-plcs.

## symantec-security-com — Symantec / Broadcom (Threat Hunter Team) [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.security.com/threat-intelligence · feed https://www.security.com/rss/v1/blogs/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-14 Keep Your Agentic SDLC in Check <https://www.security.com/expert-perspectives/keep-your-agentic-sdlc-check>
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## theregister-security-feed — The Register, Security (discovery feed) [standard/active, new, lookback 26 h, rss, rel C]
url https://www.theregister.com/security/ · feed https://www.theregister.com/security/headlines.atom
probe: new, 9 unseen in-window item(s)
  - 2026-12-14 Chinese-speaking cyberattackers targeted NASA, DOE, other agencies using ARTEX kit and NemesIIS flaw <https://www.theregister.com/cyber-crime/2026/12/14/chinese-speaking-cyberattackers-targeted-nasa-doe-other-agencies-using-artex-kit-and-nemesiis-flaw/5316528> [covered? artex → 2026-10-30/vapor-panda-artex-agentic-campaign-foreign-ministries (publisher not cited, dated after its last update); artex → 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse (publisher not cited, dated after its last update)]
  - 2026-12-14 Hostile AI agents are like teenage boys – easily distracted by a video game <https://www.theregister.com/research/2026/12/14/hostile-ai-agents-are-like-teenage-boys-easily-distracted-by-a-video-game/5316535>
  - 2026-12-14 Cops seize $3M in ransoms, disrupt 300+ servers and domains in Akira crackdown dubbed 'Operation Dystopia' <https://www.theregister.com/cyber-crime/2026/12/14/cops-seize-3m-in-ransoms-disrupt-300-servers-and-domains-in-akira-crackdown-dubbed-operation-dystopia/5316494>
  - 2026-12-14 'Without them, Predator was useless': Researchers finger US vendor as spyware strain's 0-day source <https://www.theregister.com/security/2026/12/14/without-them-predator-was-useless-researchers-finger-us-vendor-as-spyware-strains-0-day-source/5316424>
  - 2026-12-14 Microsoft's NemesIIS nightmare deepens as ransomware crews pile in <https://www.theregister.com/cyber-crime/2026/12/14/microsofts-nemesiis-nightmare-deepens-as-ransomware-crews-pile-in/5316408>
  - 2026-12-14 UK nuclear fusion agency pulls plug on Microsoft services after cyberattack <https://www.theregister.com/cyber-crime/2026/12/14/uk-nuclear-fusion-agency-pulls-plug-on-microsoft-services-after-cyberattack/5316366>
  - 2026-12-14 Remember Gumtree? Time to change that password <https://www.theregister.com/security/2026/12/14/remember-gumtree-time-to-change-that-password/5316351>
  - 2026-12-14 Travelodge checks in with customers after booking system breach <https://www.theregister.com/cyber-crime/2026/12/14/travelodge-checks-in-with-customers-after-booking-system-breach/5316320>
  - 2026-12-14 Consultant replaced flying toasters screensaver with flying password humiliation <https://www.theregister.com/software/2026/12/14/consultant-replaced-flying-toasters-screensaver-with-flying-password-humiliation/5316010>
notes …s the article body (confirmed on four articles). | 2026-11-24 intel fire (v4.25): `extract` of article pages returns navigation chrome only; read articles with `url <URL>` and strip tags, or WebFetch.

## cloudsek-triad — CloudSEK TRIAD (adversary intelligence) [standard/active, new, lookback 26 h, rss, rel B]
url https://www.cloudsek.com/blog · feed https://www.cloudsek.com/blog/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-14 NAMESAKE: 3,852 claimable npm names, and the one class no scanner can see <https://www.cloudsek.com/blog/namesake-npm-3852-unclaimed-package-names-supply-chain-risk>
notes …inct runs, sources.promotion_due); the React2Keys write-up is full length, reads with `extract` and is the primary of the published entry 2026-12-01/react2keys-react2shell-credential-harvest-cloudsek.

## iverify-blog — iVerify (mobile threat research) [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.iverify.com/blog · feed https://rss.iverify.com/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-14 CVE-2026-132546 - Tailgating Through BlastDoor <https://www.iverify.com/blog/cve-2026-132546-tailgating-through-blastdoor>
notes …record every fire instead of waiting for rotation (50 dated items, newest 2026-11-23). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## blick-ch — Blick [standard/active, new, lookback 26 h, rss, rel C]
url https://www.blick.ch/wirtschaft/ · feed https://www.blick.ch/schweiz/rss.xml
probe: new, 17 unseen in-window item(s) · the 2 with a security word in the title lead, newest first within each group
  - 2026-12-14 Ermittlern gelingt Schlag gegen Hackergruppe – Ukrainer festgenommen <https://www.blick.ch/schweiz/mit-schweizer-hilfe-ermittlern-gelingt-schlag-gegen-hackergruppe/bgwbqrk>
  - 2026-12-14 Jetzt haben Hacker auch Feldschlösschen angegriffen <https://www.blick.ch/schweiz/mittelland/aargau/cyberangriff-auf-feldschloesschen-4850-kunden-betroffen/gnv5zyt>
  - 2026-12-14 Wieso hat Milchbäuerin Franziska K. (†48) ihre Tochter (†11) und sich selbst getötet? <https://www.blick.ch/schweiz/ostschweiz/st-gallen/landwirtin-48-erdrosselt-ihre-tochter-11-und-sich-selbst/0fzke7s>
  - 2026-12-14 So soll das neue Olma-Areal aussehen <https://www.blick.ch/schweiz/umgestaltung-des-st-galler-olma-areals-mit-85-meter-hochhaeusern/g3xfqpm>
  - 2026-12-14 Haftet jetzt das Skigebiet? <https://www.blick.ch/schweiz/lawine-in-samnaun-wer-haftet-fuer-den-toedlichen-unfall/0ndlhnr>
  - … 12 more: `python3 tools/plan_sweep.py <run-id> --items blick-ch`
notes …l returned the ten newest items with pubDate and link verbatim, so read the feed through WebFetch while the container is refused. Switch fetch_method to webfetch only if the 403 persists across fires.

## opensourcemalware — OpenSourceMalware [standard/active, new, lookback 26 h, rss, rel B]
url https://opensourcemalware.com/blog · feed https://opensourcemalware.com/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-14 Xiaoxin Spider Pool Operators Abuse 54,000 Repos for Gambling SEO <https://opensourcemalware.com/blog/xiaoxin-spider-pool>
notes …tHub data (the OVHcloud CLI release-asset replacement of 2026-10-19 rests on its analysis); feed https://opensourcemalware.com/rss.xml verified. Candidate: promote to active after 3 contributing runs.

## jpcert-eyes — JPCERT/CC Eyes (blogs.jpcert.or.jp/en) [standard/candidate, new, lookback 26 h, rss, rel A]
url https://blogs.jpcert.or.jp/en/ · feed https://blogs.jpcert.or.jp/en/atom.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-14 Challenges in Developing a Long-Term Response to AI-Assisted Cyber Attacks: Lessons from Tracking Attack Infrastructure <https://blogs.jpcert.or.jp/en/2026/12/midterm_report_aof_attacks_en.html>
notes …stigations, APT tradecraft, sensor reports), distinct from the existing 'jpcert' advisory record; its Atom feed reads directly with dated items. Candidate: promote to active after 3 contributing runs.

## datadog-security-labs — Datadog Security Labs [standard/active, new, lookback 26 h, rss, rel B]
url https://securitylabs.datadoghq.com/ · feed https://securitylabs.datadoghq.com/rss/feed.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-14 Introducing Kangal: Open source macOS forensics for incident response and threat hunting <https://securitylabs.datadoghq.com/articles/introducing-kangal-open-source-macos-forensics/>
notes …ntity research gap in the slices. Candidate: promote to active after 3 contributing runs. | 2026-11-10 (v4.24 run): promoted candidate to active after 3 contributing runs (state digest promotion_due).

## gitguardian — GitGuardian (blog) [standard/candidate, new, lookback 26 h, rss, rel B]
url https://blog.gitguardian.com/ · feed https://blog.gitguardian.com/rss/
probe: new, 2 unseen in-window item(s)
  - 2026-12-14 AI Hulud Reused GitHub Accounts Already Abused in wfx-loot <https://blog.gitguardian.com/ai-hulud-reused-github-accounts/>
  - 2026-12-14 Scoped Down and Short-Lived: Why AWS GetScopedCredentials Is a Big Step Away From Standing Access <https://blog.gitguardian.com/aws-sts-getscopedcredentials/>
notes …covered the publisher). Feed `feed https://blog.gitguardian.com/rss/` reads directly with dated items; most posts are product content, so judge each item. Candidate: promote after 3 contributing runs.

## blackpoint-cyber — Blackpoint Cyber (Adversary Pursuit Group) [standard/active, new, lookback 26 h, bridge, rel B]
url https://blackpointcyber.com/blog/ · recipe `sitemap https://blackpointcyber.com/bp_resources-sitemap.xml --prefix https://blackpointcyber.com/blog/`
probe: new, 1 unseen in-window item(s) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-14 chatpanel rat modular javascript discord lure <https://blackpointcyber.com/blog/chatpanel-rat-modular-javascript-discord-lure/>
notes …so the planner probes the lastmod dates of /blog/ URLs and skips the record when nothing changed in its lookback (1325Z retro R2). Titles are slugs and lastmod is a change date, never a citation date.

## arctic-wolf-labs — Arctic Wolf Labs (adversary research blog and wolf-tools pack_alerts on GitHub) [standard/active, new, lookback 26 h, rss, rel B]
url https://arcticwolf.com/resources/blog/ · feed https://arcticwolf.com/resources/blog/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-14 Matching Machine Speed: The Arctic Wolf Agentic SOC Response to NemesIIS <https://arcticwolf.com/resources/blog/matching-machine-speed-the-arctic-wolf-agentic-soc-response-to-nemesiis/>
notes …ts are product marketing and pack_alerts alerts appear only on GitHub, so judge each item. | 2026-11-16 (intel): promoted to active: the digest counts published entries from 5 distinct runs citing it.

## ohey-ca — Ohey (ohey.ca web threat research) [standard/candidate, new, lookback 26 h, rss, rel B]
url https://ohey.ca/research/ · feed https://ohey.ca/research/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-15 Popup Maker hack: we found 1,676 backdoored WordPress sites <https://ohey.ca/research/popup-maker-cronhealth-backdoor-prediction/>
notes …security research; content_scope set to general-news so the check still demands a readable, dated, current body (the health_cmd set earlier in this fire was never used for rss records and is removed).

## aws-security-blog — Amazon Threat Intelligence (AWS Security Blog) [standard/active, new, lookback 26 h, rss, rel B]
url https://aws.amazon.com/blogs/security/ · feed https://aws.amazon.com/blogs/security/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-14 Extend AWS sign-in duration up to 90 days for AWS CLI, SDK, and MCP <https://aws.amazon.com/blogs/security/extend-aws-sign-in-duration-up-to-90-days-for-aws-cli-sdk-and-mcp/>
notes …11-17. Added as a candidate; promote after three contributing runs. | 2026-11-24 intel fire (v4.25): promoted candidate to active: cited by 3 or more distinct runs (state digest sources.promotion_due)

## unit42-timely-threat-intel — Palo Alto Networks Unit 42 timely threat intel (GitHub) [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel · feed https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commits/main.atom
probe: new, 4 unseen in-window item(s)
  - 2026-12-14 Update 2026-12-14-Async-RAT-activity.txt <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/eba82bc5788c7de01092198e9545acae7b1ebfdc>
  - 2026-12-14 Add files via upload <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/2f86cae8e2ded74ebc67885b170b6574dcd21120>
  - 2026-12-14 Update 2026-12-14-Evolution-of-LLM-driven-agent-named-Spectral.txt <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/9e30c8c3bba876e40eb39857c7a9f35d25abbaef>
  - 2026-12-14 Add files via upload <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/ccb2f09fddd3c751da7d4fe26f67b24bc8a3f448>
notes …55Z-intel). Promotion now counts only the source's own account, raw.githubusercontent.com included (content_model.cites_source), so one more contributing run promotes it. Candidates stay in the sweep.

## threatdown-blog — ThreatDown (Malwarebytes managed detection and response blog) [standard/candidate, new, lookback 26 h, rss, rel B]
url https://www.threatdown.com/blog/ · feed https://www.threatdown.com/blog/feed/
probe: new, 2 unseen in-window item(s)
  - 2026-12-14 From NemesIIS exploit to Weaxor ransomware in 57 seconds <https://www.threatdown.com/blog/from-nemesiis-exploit-to-weaxor-ransomware-in-57-seconds/>
  - 2026-12-14 Meeting NemesIIS on the front line <https://www.threatdown.com/blog/meeting-nemesiis-on-the-front-line/>
notes …ps://www.threatdown.com/blog/feed/ parses on the direct transport with dated items and `extract` reads the article bodies with no reader credit. Candidate: promote to active after 3 contributing runs.

## eaton-works — Eaton Works (eaton-works.com) [standard/candidate, rotation, lookback 26 h, bridge, rel B]
url https://eaton-works.com
notes …Added 2026-12-12T0356Z-intel: primary for the God Mode at the Border immigration-systems disclosure. The homepage extract lists posts without hrefs; `fetch_source.py url --grep '<slug>' https://eaton-works.com/` returns the post path.

## f6-press-releases — F6 press releases (Russian incident-response vendor) [standard/candidate, rotation, lookback 26 h, bridge, rel B]
url https://www.f6.ru/media-center/press-releases/
notes …2026-11-21 added as a candidate: Original incident-response report of the first exploitation of Cisco Expressway CVE-2026-76466 (2026-11-18) with a log marker and stop-gap, which S1 and S3 both reached only through relays until `extract` read it. Russian; translate. | 2026-12-06 `extract https://www.f6.ru/media-center/press-releases/` (jina) lists Russian-dated releases inline.

## kela-cyber — KELA Cybercrime Threat Intelligence [standard/active, rotation, lookback 26 h, bridge, rel B]
url https://www.kelacyber.com/blog/ · recipe `extract https://www.kelacyber.com/blog/`
notes …ummariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled. | 2026-12-12 2026-12-12 intel run: the sitemap health_cmd now answers HTTP 404 (the academy sitemap path was removed); health_cmd is now the extract of the dated blog listing https://www.kelacyber.com/blog/, which reads with trafilatura-direct and lists each post with its date.

## mozilla-ca-compliance-bugzilla — Mozilla CA Certificate Compliance (Bugzilla) [standard/candidate, rotation, lookback 26 h, bridge, rel A]
url https://bugzilla.mozilla.org/rest/bug?product=CA%20Program&component=CA%20Certificate%20Compliance&order=changeddate%20DESC&limit=10&include_fields=id,summary,last_change_time,status
notes …A incident titles) with no security vocabulary the health check recognises; the recipe itself reads (it fed the eMudhra update). Not a dead source. | 2026-11-13 (2026-11-13T0256Z-intel): content_scope general-news: the REST rows are CA incident titles (PKI vocabulary, not the generic security terms the relevance floor counts); the recipe reads dated rows, relevance is judged by the research sweep.

## nict-cynex-lettice — NICT CYNEX (LETTICE threat-intelligence analysis team) [standard/candidate, rotation, lookback 26 h, bridge, rel A]
url https://cynex.nict.go.jp/library/
notes …(2026-11-01T1312Z-audit): G3 recipe: `extract` and WebFetch return a JS shell; only `jina https://cynex.nict.go.jp/library/` returns the dated item list, so this source spends reader credit. | 2026-11-16 (intel): `python3 tools/fetch_source.py url https://cynex.nict.go.jp/js/data/library-results.json --direct` returns the full dated item list without reader credit; newest item then was 2026-10-13.

## spycloud-labs — SpyCloud Labs (spycloud.com blog) [standard/candidate, rotation, lookback 26 h, bridge, rel B]
url https://spycloud.com/blog/
notes …sis of exposed ARTEX operator servers (the only technical record of the US Agriculture Department intrusion chain). No feed: the listing page reads with extract (about 67 kB, items without dates), so drill each post and take its date from the post. Fits infostealer, stolen-token and AI-driven intrusion research. | 2026-12-10 fetch_method bridge: read with fetch_source.py extract on the listing URL

## striga-research — Striga research blog (striga.ai) [standard/candidate, rotation, lookback 26 h, bridge, rel B]
url https://www.striga.ai/research
notes …Added 2026-12-12T0356Z-intel: primary for the Apache httpd h2oodwink write-up (CVE-2026-137827) with a full exploit chain and timeline; reads with extract.

## trellix — Trellix Blogs [standard/active, rotation, lookback 26 h, bridge, rel B]
url https://www.trellix.com/blogs/
notes …th sweep filed a needs-content-fix repair order for a known wall. WebFetch reads outside the container, the health check now reports the record as webfetch-only, and extract stays worth a try first. | 2026-12-14 2026-12-14 (S3): extract of the blogs listing reads it (dates_in_text lists the newest post, 2026-12-08) while WebFetch now returns 403, so extract first; the webfetch-only mark was stale.

## Active-threat press watch (run by the planner: Google News US edition, en, the window only)
English headlines naming the actors, campaigns, malware and tools the window's threat, incident and research entries carry most (searched: ARTEX, CyberAv3ngers, Akira, Shahid Kaveh, PLUME CASTLE, FLASHHILL, COLDSTART, Cairn, BabidiGhost, BlackHatSect0r). Each is a candidate development on a covered story: drill a line only for what its entry lacks (a new victim or victim class, a new vector, CVE or capability, an authority statement or attribution), claim it first and pivot to the primary (the authority, the lab, the victim). A line that names a government or critical-infrastructure victim gets a ledger note with its disposition.
3 article(s) an earlier fire's agents already saw are left out.
2026-12-15 03:09Z | Howl.Link | t.co | Operation Dystopia Disrupts Akira Ransomware Infrastructure · cyber.hendryadrian.com
2026-12-15 02:36Z | Security Affairs | securityaffairs.com | Akira ransomware → https://securityaffairs.com/205549/cyber-crime/akira-ransomware-gang-disrupted-one-arrest-and-eur-3-million-seized.html
2026-12-15 02:17Z | NHKニュース | www3.nhk.or.jp | One detained in int'l probe into hacker group 'Akira'
2026-12-15 02:04Z | qz.com | qz.com | FBI, Europol disrupt Akira ransomware group, arrest 1 suspect
2026-12-15 00:52Z | SC Media | scworld.com | International law enforcement disrupts Akira ransomware infrastructure
2026-12-15 00:08Z | www.thelec.net | thelec.net | ARTEX AI Hacking Tool Spawns Over 1,000 Derivatives → https://www.thelec.net/news/articleView.html?idxno=16430 [covered? artex → 2026-10-30/vapor-panda-artex-agentic-campaign-foreign-ministries (publisher not cited, dated after its last update); artex → 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse (publisher not cited, dated after its last update)]
2026-12-15 00:08Z | Cybersecurity Dive | cybersecuritydive.com | Akira ransomware group disrupted in global sweeping crackdown → https://www.cybersecuritydive.com/news/akira-ransomware-disruption/877323/
2026-12-14 23:05Z | BankInfoSecurity | bankinfosecurity.com | Global Crackdown Disrupts Akira Ransomware Group
2026-12-14 22:49Z | Security Boulevard | securityboulevard.com | Attackers are Mixing NemesIIS Vulnerability with ARTEX, Ransomware [covered? artex → 2026-10-30/vapor-panda-artex-agentic-campaign-foreign-ministries (dated after its last update); artex → 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse (dated after its last update)]
2026-12-14 22:27Z | News 5 Cleveland WEWS | news5cleveland.com | FBI shuts down $400 million Akira ransomware operation
2026-12-14 21:15Z | The Register | theregister.com | Chinese-speaking cyberattackers targeted NASA, DOE, other agencies using ARTEX kit and NemesIIS flaw → https://www.theregister.com/cyber-crime/2026/12/14/chinese-speaking-cyberattackers-targeted-nasa-doe-other-agencies-using-artex-kit-and-nemesiis-flaw/5316528 [covered? artex → 2026-10-30/vapor-panda-artex-agentic-campaign-foreign-ministries (publisher not cited, dated after its last update); artex → 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse (publisher not cited, dated after its last update)]
2026-12-14 19:03Z | Howl.Link | t.co | Trust Under Siege: NemesIIS, BIG-IP APM, FortiManager, HashiCorp CI Bots, Artex AI, and TURNTAG ICS Malware + Video [covered? fortimanager → 2026-12-10/cve-2026-147577-fortinet-fortimanager-and-fortianalyzer (dated after its last update); hashicorp → 2026-12-10/hashicorp-ci-compromise-secret-stealing-workflows-pushed (dated after its last update)]
2026-12-14 16:55Z | Peradaban.id | peradaban.id | AI Tool Artex Helps Hackers Breach 80 US Government Websites [covered? artex → 2026-10-30/vapor-panda-artex-agentic-campaign-foreign-ministries (dated after its last update); artex → 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse (dated after its last update)]
2026-12-14 16:55Z | Limapagi | limapagi.id | AI Tool Artex Fuels Cyberattacks on 80 US Government Systems [covered? artex → 2026-10-30/vapor-panda-artex-agentic-campaign-foreign-ministries (dated after its last update); artex → 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse (dated after its last update)]

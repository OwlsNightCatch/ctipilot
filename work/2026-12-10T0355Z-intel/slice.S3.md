# Your mission (S3)

Which primary technical research in-window changes how a defender reasons about a technique class? Which malware analyses carry detection-relevant behavior? Which new clusters or attribution shifts came from telemetry-holding labs? Did a periodic or annual report land (flag `ANNUAL REPORT — {name}`)? What did the English press report in-window about the actors, campaigns, malware and tools the brief carries most (the planner's active-threat press watch closing `slice.S3.md`, v4.114), and does any line add a victim, vector, capability, authority statement or attribution the entry lacks? Shape: lab write-ups read in full (never the digest), original investigative reporting. A repackaging of another lab's finding is a lead to that lab.

# Slice S3 — 75 records (window 74 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row). An item marked `[covered? <term> → <entry>]` names a story that in-window entry carries: open it only when its title promises a development the entry lacks (`coverage_lookup.py check` prints the entry), and when the term is a false match, triage it as new. A mark reading `<CVE> (older entry)` names an entry outside the coverage window that carries the CVE: news on it is most likely a development, an update record on that entry when it clears PD-11.

## ahnlab-asec — AhnLab ASEC [standard/active, new, lookback 74 h, bridge, rel B]
url https://asec.ahnlab.com/en/ · feed https://asec.ahnlab.com/en/feed/
probe: new, 2 unseen in-window item(s)
  - 2026-12-08 Ransom & Dark Web Issues Week 2, December 2026 <https://asec.ahnlab.com/en/97033/>
  - 2026-12-08 Cyber Threat Trends in 2026 and Outlook for 2027 <https://asec.ahnlab.com/en/97035/>
notes … for a page that comes back walled. | 2026-12-03 (platform review, v4.64): fetch_method bridge, not rss: the feed reads only through the reader, while extract reads the listing and the posts directly.

## akamai-sirt — Akamai Security Intelligence Group [standard/active, new, lookback 74 h, rss, rel B]
url https://feeds.feedburner.com/akamai/blog
probe: new, 6 unseen in-window item(s)
  - 2026-12-09 Outrunning Machine-Speed Attacks: 2026 Takeaways and 2027 Priorities <https://www.akamai.com/blog/security/2026/dec/machine-speed-attacks-2026-takeaways-2027-priorities>
  - 2026-12-09 How Segmentation Helps Reduce Risk from Agentic Offensive Frameworks <https://www.akamai.com/blog/security/2026/dec/how-segmentation-reduces-risk-agentic-offensive-frameworks>
  - 2026-12-08 CVE-2026-142748: Defending Against Unauthenticated RCE (NemesIIS) in Microsoft IIS and ASP.NET <https://www.akamai.com/blog/security-research/2026/dec/cve-2026-142748-unauthenticated-rce-nemesiis>
  - 2026-12-08 2026 Passed Us at Machine Speed — Here’s What We Learned from the Blur <https://www.akamai.com/blog/security/2026/dec/2026-passed-machine-speed-what-we-learned-blur>
  - 2026-12-07 Seven Years Running: Akamai Named a 2026 Gartner Peer Insights™ Customers’ Choice for Cloud WAAP <https://www.akamai.com/blog/security/2026/dec/akamai-named-2026-gartner-customers-choice-cloud-waap>
  - 2026-12-07 5 Actionable Steps to Eliminate Shadow AI <https://www.akamai.com/blog/ai/2026/dec/5-actionable-steps-to-eliminate-shadow-ai>
notes …only a 1.7 KB fragment of a post body; use WebFetch for full Akamai post bodies. | 2026-10-17 (2026-10-17T0256Z-intel): S3: extract returned a full 10 KB post body; try extract first, WebFetch second.

## checkpoint-research — Check Point Research [standard/active, new, lookback 74 h, rss, rel B]
url https://research.checkpoint.com/ · feed https://research.checkpoint.com/feed/
probe: new, 2 unseen in-window item(s)
  - 2026-12-09 Caspian Raven Targets Energy and Defense Across the Caucasus <https://research.checkpoint.com/2026/caspian-raven-targets-energy-and-defense-across-the-caucasus/>
  - 2026-12-07 7th December– Threat Intelligence Report <https://research.checkpoint.com/2026/7th-december-threat-intelligence-report/>
notes … rss_url pinned to https://research.checkpoint.com/feed/ (fetch_method is rss but the feed lived only in the notes, so it never reached the research slice). (2026-09-29 operator-directed setup review)

## citizen-lab — Citizen Lab [standard/active, new, lookback 74 h, bridge, rel B]
url https://citizenlab.ca/category/research/ · feed https://citizenlab.ca/feed/ · recipe `extract https://citizenlab.ca/research/`
probe: new, 1 unseen in-window item(s)
  - 2026-12-09 Silencing the Truth: Fake Copyright Claims Filed to Target Journalism <https://citizenlab.ca/silencing-the-truth-fake-copyright-claims-filed-to-target-journalism/>
notes … bridge so the health probe reads the research listing through health_cmd (`extract https://citizenlab.ca/research/`), which names the reports; the feed stays in rss_url as a secondary discovery path.

## crowdstrike — CrowdStrike Threat Research [standard/active, new, lookback 74 h, rss, rel B]
url https://www.crowdstrike.com/en-us/blog/category.counter-adversary-operations/ · feed https://www.crowdstrike.com/en-us/blog/feed/
probe: new, 8 unseen in-window item(s)
  - 2026-12-09 CrowdStrike Named a Market Shaper in the Gartner&reg; Emerging Market Quadrant for AI TRiSM Services as of November 2026 <https://www.crowdstrike.com/en-us/blog/crowdstrike-named-market-shaper-gartner-emerging-market-quadrant-ai-trism-services/>
  - 2026-12-09 The Rise of ARTEX: How Security Leaders Must Respond <https://www.crowdstrike.com/en-us/blog/rise-of-artex-how-security-leaders-must-respond/> [covered? artex → 2026-12-02/sophos-ctu-an-exposed-artex-operator-server-shows-about-100; artex → 2026-12-02/accenture-apex-labs-an-intrusion-at-a-us-financial]
  - 2026-12-09 CrowdStrike Responds to Mass Opportunistic Exploitation of CVE-2026-142748 (NemesIIS) Globally <https://www.crowdstrike.com/en-us/blog/crowdstrike-responds-to-exploitation-nemesiis/>
  - 2026-12-08 CrowdStrike Partners with CMU's CyLab to Advance the Science of Autonomous Cyber Defense <https://www.crowdstrike.com/en-us/blog/crowdstrike-and-carnegie-mellon-cylab-autonomous-cyber-defense/>
  - 2026-12-08 CrowdStrike Advances Open Standards for AI Agent Security <https://www.crowdstrike.com/en-us/blog/crowdstrike-advances-open-standards-ai-agent-security/>
  - 2026-12-08 December 2026 Patch Tuesday: 1,314 CVEs Include Four Zero-Days, 105 Critical Vulnerabilities <https://www.crowdstrike.com/en-us/blog/patch-tuesday-analysis-december-2026/>
  - 2026-12-07 LLM-Assisted Campaign Against Apereo CAS Demonstrates Iterative AI Capabilities <https://www.crowdstrike.com/en-us/blog/crowdstrike-observed-llm-assisted-campaign-against-apereo-cas/>
  - 2026-12-07 CrowdStrike Integrates SGNL into Falcon to Advance Continuous Identity <https://www.crowdstrike.com/en-us/blog/crowdstrike-integrates-sgnl-into-falcon/>
notes …). The probe keeps the dated all-blog feed, which carries product posts too. The health check now judges a titles-only feed by this same-host page, so the standing irrelevant verdict was a false flag.

## csa-labs — Cloud Security Alliance — Lab Space (Research Notes) [standard/active, new, lookback 74 h, bridge, rel C]
url https://labs.cloudsecurityalliance.org/research/ · recipe `sitemap https://labs.cloudsecurityalliance.org/news-sitemap.xml --prefix https://labs.cloudsecurityalliance.org/research/`
probe: new, 16 unseen in-window item(s)
  - 2026-12-09 Frontier Ready Daily - 09 December 2026 <https://labs.cloudsecurityalliance.org/research/frontier-ready-daily-20261209/>
  - 2026-12-09 CISO Daily Briefing - 2026-12-09 <https://labs.cloudsecurityalliance.org/research/alt-ciso-briefing-2026-12-09/>
  - 2026-12-09 CISO Daily Briefing - 2026-12-09 <https://labs.cloudsecurityalliance.org/research/ciso-daily-briefing-20261209/>
  - 2026-12-09 Governing Dual-Use Cryptanalysis: Lab Policies and the Defender&#039;s Carve-Out <https://labs.cloudsecurityalliance.org/research/csa-research-note-ai-cryptanalysis-usage-policy-governance-2/>
  - 2026-12-09 When the Upstream Pulls the Brake: Vendor Precautions as Systemic Risk <https://labs.cloudsecurityalliance.org/research/csa-research-note-upstream-vendor-precautionary-actions-syst/>
  - 2026-12-09 NemesIIS and IIS2Bleed: Twin IIS Flaws Demand Emergency Patching <https://labs.cloudsecurityalliance.org/research/csa-research-note-nemesiis-iis2bleed-aspnet-rce-20261209-csa/>
  - 2026-12-09 Backup Skill Injection: 531 Domains Target AI Coding Agent Repositories <https://labs.cloudsecurityalliance.org/research/csa-research-note-coding-agent-backup-skill-repo-exfiltratio/>
  - 2026-12-09 Escaping the Agent Sandbox: Four Chained gVisor Flaws Yield Host Root <https://labs.cloudsecurityalliance.org/research/csa-research-note-gvisor-sandbox-escape-agent-isolation-2026/>
  - 2026-12-08 Frontier Ready Daily - 08 December 2026 <https://labs.cloudsecurityalliance.org/research/frontier-ready-daily-20261208/>
  - 2026-12-08 CISO Daily Briefing - December 8, 2026 <https://labs.cloudsecurityalliance.org/research/alt-ciso-briefing-2026-12-08/>
  - 2026-12-08 CISO Daily Briefing - 2026-12-08 <https://labs.cloudsecurityalliance.org/research/ciso-daily-briefing-20261208/>
  - 2026-12-08 When Containment Is the Outage: Who Bears Cyber Downtime <https://labs.cloudsecurityalliance.org/research/csa-research-note-precautionary-shutdown-force-majeure-20261/>
  - … 4 more: `python3 tools/plan_sweep.py <run-id> --items csa-labs`
notes …e health check reads it inside the container (extract+direct), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## cyberscoop — CyberScoop [standard/active, new, lookback 74 h, rss, rel B]
url https://cyberscoop.com/ · feed https://cyberscoop.com/feed/
probe: new, 13 unseen in-window item(s) · the 7 with a security word in the title lead, newest first within each group
  - 2026-12-09 NemesIIS is living up to its name: Hackers are scanning servers for latest Microsoft vulnerability <https://cyberscoop.com/nemesiis-cve-2026-142748-microsoft-aspnet-vulnerability-exploited/>
  - 2026-12-09 Congress races to act on CISA 2015 extension, defense cyber provisions, surveillance powers <https://cyberscoop.com/fisa-section-702-reauthorization-congress-jay-clayton-trump/>
  - 2026-12-09 Emerging ransomware gang uses custom tool to take out security software <https://cyberscoop.com/systemkiller-byovd-tool-emperador-ransomware-symantec/>
  - 2026-12-08 Microsoft December Patch Tuesday covers 1,329 vulnerabilities, including two under active exploitation <https://cyberscoop.com/microsoft-december-2026-patch-tuesday-1329-vulnerabilities/>
  - 2026-12-08 EU votes Wednesday on sanctions against Iran over French fridge hacks <https://cyberscoop.com/eu-cyber-sanctions-iran-irgc-french-supermarket-refrigeration-hacks/>
  - 2026-12-08 Former cyber chiefs and CISOs rally behind Kirsten Davies ahead of confirmation vote <https://cyberscoop.com/kirsten-davies-national-cyber-director-nomination-endorsement/>
  - 2026-12-07 Apereo hacks show how hard an experienced hacker can go with open-source AI tools <https://cyberscoop.com/crowdstrike-apereo-hacks-open-source-ai-tools/>
  - 2026-12-09 Advocates press Congress to include Stop CSAM Act in defense bill <https://cyberscoop.com/stop-csam-act-ndaa-encryption-section-230-hawley-durbin/>
  - 2026-12-09 Post-quantum cryptography is not the finish line <https://cyberscoop.com/post-quantum-cryptography-crypto-agility-virtru-op-ed/>
  - 2026-12-08 HashiCorp restricts new software releases after credential theft in its build systems <https://cyberscoop.com/hashicorp-restricts-software-releases-ci-cd-credential-theft/>
  - 2026-12-08 Meta debuts WhatsApp scam alerts, powered by machine learning <https://cyberscoop.com/meta-whatsapp-scam-alert-on-device-machine-learning/>
  - 2026-12-07 Coordinated scam center compound crackdown in Asia nets arrests, IP address disconnections <https://cyberscoop.com/fbi-silent-push-operation-blackout-scam-centers-bangkok/>
  - … 1 more: `python3 tools/plan_sweep.py <run-id> --items cyberscoop`
notes …26-09-29: rss_url pinned to https://cyberscoop.com/feed/ (fetch_method is rss but the feed lived only in the notes, so it never reached the research slice). (2026-09-29 operator-directed setup review)

## darkreading — Dark Reading [standard/active, new, lookback 74 h, rss, rel C]
url https://www.darkreading.com/rss.xml
probe: new, 14 unseen in-window item(s) · the 5 with a security word in the title lead, newest first within each group
  - 2026-12-09 Critical Microsoft 'NemesIIS' Flaw Under Active Exploitation <https://www.darkreading.com/vulnerabilities-threats/critical-microsoft-nemesiis-flaw-active-exploitation>
  - 2026-12-09 Fortra Confirms Cobalt Strike Disruption Was a Cyberattack <https://www.darkreading.com/cyberattacks-data-breaches/fortra-confirms-cobalt-strike-disruption-cyberattack>
  - 2026-12-09 South Korea, Singapore, Hong Kong Scramble Following Financial Breaches <https://www.darkreading.com/cyberattacks-data-breaches/south-korea-singapore-hong-kong-scramble-financial-breaches>
  - 2026-12-07 CISA Adds Critical Azure API Flaw to KEV Catalog <https://www.darkreading.com/vulnerabilities-threats/cisa-adds-critical-azure-api-flaw-kev-catalog>
  - 2026-12-07 Attackers Exploit Critical Microsoft Exchange Zero-Day Flaw <https://www.darkreading.com/vulnerabilities-threats/attackers-critical-microsoft-exchange-zero-day>
  - 2026-12-09 'Dolos' AI Attack Hides Malicious Instructions Inside Images <https://www.darkreading.com/cyberattacks-data-breaches/dolos-ai-attack-malicious-instructions-images>
  - 2026-12-09 Linux Bug Enables Sandbox Escape in Claude Cowork <https://www.darkreading.com/vulnerabilities-threats/linux-bug-sandbox-escape-claude-cowork>
  - 2026-12-08 Microsoft Closes 2026 With 1,300+ Patch Tuesday Fixes <https://www.darkreading.com/vulnerabilities-threats/microsoft-2026-1300-patch-tuesday-fixes>
  - 2026-12-08 Insecure, Vibe-Coded MCP Servers Are Jeopardizing the AI Ecosystem <https://www.darkreading.com/vulnerabilities-threats/insecure-vibe-coded-mcp-servers-jeopardizing-ai-ecosystem>
  - 2026-12-08 Massive GitHub Infostealer Campaign Faked Legitimacy for Months <https://www.darkreading.com/application-security/github-infostealer-campaign-faked-legitimacy-months>
  - 2026-12-08 Ready, Set, Remediate! Lessons From the Outlook Outage &amp; Beyond <https://www.darkreading.com/cybersecurity-operations/lessons-outlook-outage-remediate-fast>
  - 2026-12-08 Mirai's IoT/OT Threat Dominance Exposes Persistent Security Gaps <https://www.darkreading.com/ics-ot-security/mirais-iot-ot-threat-dominance-security-gaps>
  - … 2 more: `python3 tools/plan_sweep.py <run-id> --items darkreading`
notes …se the feed and pivot to the named primaries instead. | 2026-11-23 run (2026-11-23T0355Z-intel): extract falls through to the metered reader rung; prefer the feed item text where it carries the story.

## elastic-seclabs — Elastic Security Labs [standard/active, new, lookback 74 h, rss, rel B]
url https://www.elastic.co/security-labs · feed https://www.elastic.co/security-labs/rss/feed.xml
probe: new, 3 unseen in-window item(s)
  - 2026-12-09 When the web shell never lands: Detecting NemesIIS and iis2bleed <https://www.elastic.co/security-labs/threat-command/nemesiis-iis2bleed-detection>
  - 2026-12-08 Machine learning threat detection in Elastic Security <https://www.elastic.co/security-labs/blog/machine-learning-threat-detection>
  - 2026-12-07 30 new rules for GitHub attacks that start with a stolen identity <https://www.elastic.co/security-labs/blog/github-threat-detection-identity-tokens-cicd>
notes …urity-report) that links the full PDF; read the PDF with `fetch_source.py pdf`. Fires of 2026-11-0x dropped the November threats, etc. report as landing-page-only; the audit recovered it from the PDF.

## eset — ESET WeLiveSecurity [standard/active, new, lookback 74 h, bridge, rel B]
url https://www.eset.com/blog/en/research/ · recipe `sitemap https://www.eset.com/blog/en/research/ --prefix https://www.eset.com/blog/en/research/`
probe: new, 1 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  podcasts <https://www.eset.com/blog/en/research/podcasts>
notes …sting, which the planner probes every fire as an undated listing compared with the last fire's read (10 research posts on 2026-12-06, newest Silent takeover Android malware). Fetch posts with extract.

## gambit-security — Gambit Security [standard/active, new, lookback 74 h, bridge, rel B]
url https://gambit.security/news-resources · recipe `sitemap https://gambit.security/sitemap.xml --prefix https://gambit.security/blog-posts/`
probe: new, 1 unseen in-window item(s) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-08 ransomware recovery <https://gambit.security/blog-posts/ransomware-recovery>
notes …: the health check reads it inside the container (health_cmd), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## hackernews — The Hacker News [standard/active, new, lookback 74 h, rss, rel C]
url https://feeds.feedburner.com/TheHackersNews · feed https://feeds.feedburner.com/TheHackersNews
probe: new, 29 unseen in-window item(s) · the 15 with a security word in the title lead, newest first within each group
  - 2026-12-09 Russia-Linked Caspian Raven Hackers Target 36 Entities in Cyber Espionage Campaign <https://thehackernews.com/2026/12/russia-linked-caspian-raven-hackers.html>
  - 2026-12-09 26-Year-Old glibc Flaw Could Let Local Attackers Escalate Privileges on Ubuntu and Debian <https://thehackernews.com/2026/12/26-year-old-glibc-flaw-could-let-local.html> [covered? ubuntu → 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root]
  - 2026-12-09 New TURNTAG Malware Alters Alarm and Safety Settings on Internet-Exposed Rockwell PLCs <https://thehackernews.com/2026/12/new-turntag-malware-alters-alarm-and.html>
  - 2026-12-09 Critical ASP.NET NemesIIS Flaw Draws Exploitation Attempts Just Hours After Disclosure <https://thehackernews.com/2026/12/critical-aspnet-nemesiis-flaw-draws.html>
  - 2026-12-09 Hackers Poison WordPress Plugin Notification Feeds to Plant Hidden Admin Accounts <https://thehackernews.com/2026/12/hackers-poison-wordpress-plugin.html>
  - 2026-12-09 Microsoft Patches Record 1,329 Security Flaws as Hackers Actively Exploit Two of Them <https://thehackernews.com/2026/12/microsoft-patches-record-1329-security.html>
  - 2026-12-08 Fortra Revokes All Current Cobalt Strike License Keys After Reported AI-Driven Cyberattack <https://thehackernews.com/2026/12/fortra-revokes-all-current-cobalt.html>
  - 2026-12-08 CISA Warns of Critical Microsoft Exchange Flaw Hackers Are Exploiting to Target Email Accounts <https://thehackernews.com/2026/12/cisa-warns-of-critical-microsoft.html>
  - 2026-12-07 AI-Assisted Hacker Breaches Apereo CAS Servers, Steals About 9,000 MFA Secrets <https://thehackernews.com/2026/12/ai-assisted-hacker-breaches-apereo-cas.html>
  - 2026-12-07 ⚡ Recap: Exchange 0-Day, iPhone Exploit Kits, AI-Powered Attacks, Fake MCP Servers and More <https://thehackernews.com/2026/12/weekly-recap-exchange-0-day-iphone.html>
  - 2026-12-07 The Detection Gap AI-driven Attackers Are Exploiting—And How to Close It <https://thehackernews.com/2026/12/the-detection-gap-ai-driven-attackers.html>
  - 2026-12-07 Poland’s PM Says NSO Group Had Full Access to Data Gathered Through Pegasus Spyware <https://thehackernews.com/2026/12/polands-pm-says-nso-group-had-full.html>
  - … 17 more: `python3 tools/plan_sweep.py <run-id> --items hackernews`
notes …pped at 50 items (about 3.5 days), shorter than a 148 h lookback; supplement with `url https://thehackernews.com/2026/10/` (monthly archive, not strictly newest-first) and read each post with extract.

## helpnetsecurity — Help Net Security [standard/active, new, lookback 74 h, rss, rel C]
url https://www.helpnetsecurity.com/ · feed https://www.helpnetsecurity.com/feed/ · recipe `sitemap https://www.helpnetsecurity.com/news-sitemap.xml`
probe: new, 35 unseen in-window item(s) · the 9 with a security word in the title lead, newest first within each group
  - 2026-12-09 Woolworths halts online shopping after second cyberattack, customer data offered on dark web <https://www.helpnetsecurity.com/2026/12/09/woolworths-data-breach-online-shopping/>
  - 2026-12-09 Hackers stockpiled hundreds of GitHub accounts for months before flooding the site with malware <https://www.helpnetsecurity.com/2026/12/09/github-infostealer-campaign-mops-stealer/>
  - 2026-12-09 Pomeroy’s SmartCyber pairs AI-driven incident response with human oversight <https://www.helpnetsecurity.com/2026/12/09/pomeroy-technologies-smartcyber/>
  - 2026-12-09 Microsoft fixes NemesIIS, a one-request RCE hitting IIS, SharePoint and Exchange (CVE-2026-142748) <https://www.helpnetsecurity.com/2026/12/09/nemesiis-cve-2026-142748-december-2026-patch-tuesday/>
  - 2026-12-09 Two hacking groups claim to have breached Nestlé, one demands $80 million <https://www.helpnetsecurity.com/2026/12/09/nestle-cyberattack-breach-claims/>
  - 2026-12-08 TeamViewer fixes critical vulnerability chain, update quickly! (CVE-2026-125690) <https://www.helpnetsecurity.com/2026/12/08/teamviewer-fixes-critical-vulnerability-chain-update-quickly-cve-2026-125690/>
  - 2026-12-08 AI vulnerability discovery runs inside the Windows build pipeline <https://www.helpnetsecurity.com/2026/12/08/microsoft-ai-finds-windows-vulnerabilities/>
  - 2026-12-08 Most risky AI agent behavior needs no attacker <https://www.helpnetsecurity.com/2026/12/08/risky-ai-agent-permissions/>
  - 2026-12-08 Cybersecurity jobs available right now: December 8, 2026 <https://www.helpnetsecurity.com/2026/12/08/cybersecurity-jobs-available-right-now-december-8-2026/>
  - 2026-12-09 Bedrock Data’s Metadata Lake ranks services for post-quantum migration by data exposure <https://www.helpnetsecurity.com/2026/12/09/bedrock-data-metadata-lake/>
  - 2026-12-09 Zenity runs AI agent skills in a sandbox to catch malicious behavior <https://www.helpnetsecurity.com/2026/12/09/zenity-detonation-chamber/>
  - 2026-12-09 Zscaler gives security teams a way to retrace AI agent actions after an incident <https://www.helpnetsecurity.com/2026/12/09/zscaler-ai-security-innovations/>
  - … 23 more: `python3 tools/plan_sweep.py <run-id> --items helpnetsecurity`
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## hunt-io — Hunt.io [standard/active, new, lookback 74 h, bridge, rel B]
url https://hunt.io/blog · recipe `sitemap https://hunt.io/sitemap.xml --prefix https://hunt.io/blog/`
probe: new, 1 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  thegentlemen nvidia leak host dcrat cluster <https://hunt.io/blog/thegentlemen-nvidia-leak-host-dcrat-cluster>
notes …p carries no dates, so the probe compares its pages with the last fire's read and lists the pages added since (slug titles, take each page's date from the page). The first read only records the pages.

## huntress — Huntress Labs [standard/active, new, lookback 74 h, rss, rel B]
url https://www.huntress.com/blog · feed https://www.huntress.com/blog/rss.xml
probe: new, 7 unseen in-window item(s)
  - 2026-12-09 Exploitation of NemesIIS (CVE-2026-142748) Targets IIS Servers Running ASP.NET <https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet>
  - 2026-12-09 CMMC Change Control: Block Attacks Without Delay | Huntress <https://www.huntress.com/blog/cmmc-change-control>
  - 2026-12-09 Drupal Webshell Attack Builds a Microsoft 365 Phishing Page <https://www.huntress.com/blog/drupal-webshell-attack>
  - 2026-12-09 43 Deepfake Fraud Statistics for 2027: Fake Faces, Real Fraud | Huntress <https://www.huntress.com/blog/deepfake-fraud-statistics>
  - 2026-12-08 The MSP Playbook for the Huntress Tragic Quadrant <https://www.huntress.com/blog/msp-tragic-quadrant-playbook>
  - 2026-12-08 QuickBooks Tech Support Scam Hides an Account in QBO <https://www.huntress.com/blog/quickbooks-tech-support-scam>
  - 2026-12-07 ARTEX Intrusions: Noisy Signs Defenders Can Spot | Huntress <https://www.huntress.com/blog/detecting-artex-intrusions> [covered? artex → 2026-12-02/sophos-ctu-an-exposed-artex-operator-server-shows-about-100; artex → 2026-12-02/accenture-apex-labs-an-intrusion-at-a-us-financial]
notes …dates inside; re-read it for later updates. | 2026-11-13 run: the RSS lags the site; after the feed, WebFetch https://www.huntress.com/blog (it showed the 2026-11-12 device-code post the feed lacked).

## infosec-magazine — Infosecurity Magazine [standard/active, new, lookback 74 h, rss, rel C]
url https://www.infosecurity-magazine.com/rss/news/
probe: new, 16 unseen in-window item(s) · the 13 with a security word in the title lead, newest first within each group
  - 2026-12-09 Kong MCP Flaw Let Attackers Steal Secrets via AI Coding Tools <https://www.infosecurity-magazine.com/news/kong-mcp-flaw-ai-coding-secrets/>
  - 2026-12-09 Cobalt Strike Returns Online After AI-Driven Cyber Incident <https://www.infosecurity-magazine.com/news/cobalt-strike-returns-online-ai/>
  - 2026-12-09 UK Government Unveils National Cyber Action Plan with Urgent Call to Action <https://www.infosecurity-magazine.com/news/government-unveils-national-cyber/>
  - 2026-12-09 Microsoft Ends Year with Patches for 1541 CVEs Including Four Zero Days <https://www.infosecurity-magazine.com/news/microsoft-ends-year-patches-1541/>
  - 2026-12-08 LawfulRAT macOS Malware Runs Hidden Browser to Hijack Sessions <https://www.infosecurity-magazine.com/news/lawfulrat-mac-malware-hidden/>
  - 2026-12-08 Australia Post Breach Hits Five Million Customers and Staff <https://www.infosecurity-magazine.com/news/australia-post-breach/>
  - 2026-12-08 Attacker Uses AI to Target Three Companies via Open-Source Single Sign-On Tool <https://www.infosecurity-magazine.com/news/attacker-ai-target-companies-via/>
  - 2026-12-08 Woolworths Australia Website Offline Following Suspected Cyber Incident <https://www.infosecurity-magazine.com/news/woolworths-australia-website/>
  - 2026-12-08 LG Energy Recovers After Cyber-Attack Forced Global Shutdown <https://www.infosecurity-magazine.com/news/lg-energy-recovers-cyberattack/>
  - 2026-12-08 South African Port Giant Transnet Reboots After Malware Incident <https://www.infosecurity-magazine.com/news/south-african-port-transnet-force/>
  - 2026-12-07 HashiCorp CI Breach Exposes Signing Keys for Terraform and Vault <https://www.infosecurity-magazine.com/news/hashicorp-ci-breach-signing-keys/>
  - 2026-12-07 Microsoft Urges Exchange Server Vulnerability Mitigation Amid Exploitation Evidence <https://www.infosecurity-magazine.com/news/microsoft-exchange-server/>
  - … 4 more: `python3 tools/plan_sweep.py <run-id> --items infosec-magazine`
notes …d — RSS and article WebFetch both work.. | 2026-07-05 admiralty audit: C — reputable trade press, mostly re-reporting with some original interviews; corroborate before acting. MEDIUM->C, stays active.

## kaspersky-securelist — Kaspersky Securelist (GReAT) [standard/active, new, lookback 74 h, rss, rel B]
url https://securelist.com/ · feed https://securelist.com/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-08 Kaspersky Security Bulletin 2026. Statistics <https://securelist.com/kaspersky-security-bulletin-2026-statistics/122209/>
notes …-intel): surfaced Operation ShadowCloud (GitDoor, GraphDoor; published as an entry) from the 168 h lookback; the AuditTeam/OpsAgent post of 2026-11-18 was read and dropped as outside the constituency.

## krebs — Krebs on Security [standard/active, new, lookback 74 h, rss, rel B]
url https://krebsonsecurity.com/ · feed https://krebsonsecurity.com/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-09 Microsoft Patches 1,300+ Flaws, Warns of Exchange Zero-Day <https://krebsonsecurity.com/2026/12/microsoft-patches-1300-flaws-warns-of-exchange-zero-day/>
notes …ms with rich summaries; the feed is the cheaper path.. | 2026-07-05 admiralty audit: B — original investigative journalism, corroborated, strong track record. Reliability HIGH->B, status stays active.

## malware-news — malware.news [standard/active, new, lookback 74 h, rss, rel C]
url https://malware.news · feed https://malware.news/latest.rss
probe: new, 30 unseen in-window item(s) · the feed reaches back only to 2026-12-09T16:10Z: read the listing for what the source published between the lookback start and then
  - 2026-12-10 Cyberattacks hit at least 17 states’ unemployment systems, 7 take portals offline, reports say <https://malware.news/t/cyberattacks-hit-at-least-17-states-unemployment-systems-7-take-portals-offline-reports-say/128142>
  - 2026-12-10 CVE-2026-142748: Pre-Authentication Remote Code Execution in IIS and ASP.NET Framework <https://malware.news/t/cve-2026-142748-pre-authentication-remote-code-execution-in-iis-and-asp-net-framework/128141>
  - 2026-12-10 How Attackers Abuse Your Organization’s AI Resources <https://malware.news/t/how-attackers-abuse-your-organization-s-ai-resources/128140>
  - 2026-12-09 NemesIIS (CVE-2026-142748), Unauthenticated Remote Code Execution in ASP.NET on .NET Framework, Exploited Within Hours of Disclosure <https://malware.news/t/nemesiis-cve-2026-142748-unauthenticated-remote-code-execution-in-asp-net-on-net-framework-exploited-within-hours-of-disclosure/128139>
  - 2026-12-09 CrowdStrike Responds to Mass Opportunistic Exploitation of CVE-2026-142748 (NemesIIS) Globally <https://malware.news/t/crowdstrike-responds-to-mass-opportunistic-exploitation-of-cve-2026-142748-nemesiis-globally/128138>
  - 2026-12-09 2026-12-09: SmartApeSG ClickFix to intial malware to follow-up malware <https://malware.news/t/2026-12-09-smartapesg-clickfix-to-intial-malware-to-follow-up-malware/128137>
  - 2026-12-09 Kansas attorney general settles data breach lawsuit with Baker University for $50,000 <https://malware.news/t/kansas-attorney-general-settles-data-breach-lawsuit-with-baker-university-for-50-000/128136>
  - 2026-12-09 November 2026 CVE Landscape <https://malware.news/t/november-2026-cve-landscape/128135>
  - 2026-12-09 Fortra security advisory (AV26-1251) <https://malware.news/t/fortra-security-advisory-av26-1251/128134>
  - 2026-12-09 Grafana security advisory (AV26-1252) <https://malware.news/t/grafana-security-advisory-av26-1252/128133>
  - 2026-12-09 Cisco security advisory (AV26-1250) <https://malware.news/t/cisco-security-advisory-av26-1250/128132>
  - 2026-12-09 Adobe security advisory (AV26-1248) <https://malware.news/t/adobe-security-advisory-av26-1248/128131>
  - … 18 more: `python3 tools/plan_sweep.py <run-id> --items malware-news`
notes …atest.rss caps at 30 items and /c/news.rss fails; `?page=1..9` on latest.rss reaches back about a week (to 2026-10-02). | 2026-10-19 intel run S3: `feed https://malware.news/latest.rss?page=N 30` for N=1..3 reaches back to 2026-10-14 13:00 UTC; each topic summary carries the originating article link. | 2026-11-06 (S3): `feed ...latest.rss?page=N 30` for N=0..6 reaches back to 2026-10-29 12:35 UTC.

## malwarebytes — Malwarebytes Labs [standard/active, new, lookback 74 h, rss, rel B]
url https://www.malwarebytes.com/blog · feed https://www.malwarebytes.com/blog/feed/
probe: new, 9 unseen in-window item(s)
  - 2026-12-09 Chrome update fixes six critical vulnerabilities <https://www.malwarebytes.com/blog/bugs/2026/12/chrome-update-fixes-six-critical-vulnerabilities>
  - 2026-12-09 Check this setting to stop your Hisense TV from sharing viewing data <https://www.malwarebytes.com/blog/privacy/2026/12/check-this-setting-to-stop-your-hisense-tv-from-sharing-viewing-data>
  - 2026-12-09 Update Windows now to fix a flaw that lets attackers bypass sign-in <https://www.malwarebytes.com/blog/bugs/2026/12/update-windows-now-to-fix-a-flaw-that-lets-attackers-bypass-sign-in>
  - 2026-12-08 Update TeamViewer now to fix a 10-out-of-10 security flaw <https://www.malwarebytes.com/blog/bugs/2026/12/update-teamviewer-now-to-fix-a-10-out-of-10-security-flaw>
  - 2026-12-08 UK’s under-16 social media ban: Which sites will it cover and will kids be safer? <https://www.malwarebytes.com/blog/privacy/2026/12/uks-under-16-social-media-ban-which-sites-will-it-cover-and-will-kids-be-safer>
  - 2026-12-08 DoorDash customer and driver details stolen in AI-assisted attack <https://www.malwarebytes.com/blog/data-breaches/2026/12/doordash-customers-and-drivers-details-stolen-in-ai-assisted-attack>
  - 2026-12-07 Your bank may have sent your SSN to Reddit and X <https://www.malwarebytes.com/blog/privacy/2026/12/your-bank-may-have-sent-your-ssn-to-reddit-and-x>
  - 2026-12-07 Hackers claim they leaked Liberty Mutual customers’ home photos <https://www.malwarebytes.com/blog/data-breaches/2026/12/hackers-claim-they-leaked-liberty-mutual-customers-home-photos>
  - 2026-12-07 A week in security (November 30 – December 6) <https://www.malwarebytes.com/blog/news/2026/12/a-week-in-security-november-30-december-6>
notes …ews). Reliability HIGH->B, status stays active. | 2026-10-11 quality audit: dated RSS feed on the direct transport, about 20 items per 8 days; for lookbacks beyond a week use the weekly roundup posts.

## msft-ti — Microsoft Threat Intelligence [standard/active, new, lookback 74 h, rss, rel B]
url https://www.microsoft.com/en-us/security/blog/topic/threat-intelligence/ · feed https://www.microsoft.com/en-us/security/blog/topic/threat-intelligence/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-08 ClickFix campaign targets crypto users with AI coding agent <https://www.microsoft.com/en-us/security/blog/2026/12/08/clickfix-campaign-targets-crypto-users-with-ai-coding-agent/>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## netcraft — Netcraft [standard/candidate, new, lookback 74 h, bridge, rel B]
url https://www.netcraft.com/blog/ · recipe `sitemap https://www.netcraft.com/sitemap.xml 800 --prefix https://www.netcraft.com/blog/`
probe: new, 1 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  social engineering attack examples <https://www.netcraft.com/blog/social-engineering-attack-examples>
notes …: the health check reads it inside the container (health_cmd), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## ox-security — OX Security Blog [standard/active, new, lookback 74 h, rss, rel C]
url https://www.ox.security/feed/ · feed https://www.ox.security/feed/ · recipe `url --direct https://www.ox.security/feed/`
probe: new, 1 unseen in-window item(s)
  - 2026-12-09 AI Coding Agents Choose Quantum-Vulnerable Cryptography in 67% of Encryption Tests <https://www.ox.security/blog/ai-coding-agents-choose-quantum-vulnerable-cryptography-in-67-of-encryption-tests/>
notes …ed at the feed (https://www.ox.security/feed/), the only endpoint that answers from the container; the blog page URL 403s every UA and extract returns it empty. Cite the post URLs taken from the feed.

## proofpoint — Proofpoint Threat Research [standard/active, new, lookback 74 h, rss, rel B]
url https://www.proofpoint.com/us/blog/threat-insight · feed https://www.proofpoint.com/us/threat-insight-blog.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-08 2026: The Year of AI Slop <https://www.proofpoint.com/us/blog/threat-insight/2026-year-ai-slop>
notes … parses cleanly with <time datetime> tags. | 2026-10-11 quality audit: the threat-insight listing was stale (nothing after 2026-09-22 while a 2026-10-01 post existed); the feed returns 10 dated items.

## recordedfuture-insikt — Recorded Future Insikt Group [standard/active, new, lookback 74 h, rss, rel B]
url https://www.recordedfuture.com/research/insikt-group · feed https://www.recordedfuture.com/feed
probe: new, 5 unseen in-window item(s)
  - 2026-12-09 November 2026 CVE Landscape <https://www.recordedfuture.com/blog/november-2026-cve-landscape>
  - 2026-12-09 AI-Enabled Cybercrime: The Race to Autonomy <https://www.recordedfuture.com/blog/ai-enabled-cybercrime>
  - 2026-12-08 Same Playbooks, Greater Scale: Introducing the Insikt Group Agent <https://www.recordedfuture.com/blog/insikt-group-agent>
  - 2026-12-08 Recorded Future Announces Agentic Offensive Framework Risk Lists, Identifying the Servers Behind AI Pentesting Tools <https://www.recordedfuture.com/blog/agentic-offensive-framework-risk-lists>
  - 2026-12-07 What Is a Threat Intelligence Analyst? Skills, Salary, and Career Path <https://www.recordedfuture.com/blog/threat-intelligence-analyst>
notes … with that rss_url; the /research/insikt-group landing page remains a mission page with no dated listing and should not be used for discovery. Contributed the crypting-services market survey this run.

## redcanary — Red Canary [standard/active, new, lookback 74 h, rss, rel B]
url https://www.zscaler.com/blogs/cybersecurity-best-practices · feed https://www.zscaler.com/blogs/feeds/cybersecurity-best-practices
probe: new, 1 unseen in-window item(s)
  - 2026-12-08 Introducing the Threat Hunting Program Maturity Model <https://www.zscaler.com/blogs/cybersecurity-best-practices/introducing-threat-hunting-program-maturity-model>
notes …, 2026-10-11 audit recommendation 5 decided): repointed to the Zscaler blog feed by 2026-10-20T0256Z-intel (Red Canary is part of Zscaler); the same day's probe read it as relevant. No further change.

## reliaquest — ReliaQuest Threat Research [standard/active, new, lookback 74 h, bridge, rel B]
url https://reliaquest.com/blog/ · feed https://reliaquest.com/rss.xml
probe: new, 2 unseen in-window item(s)
  - 2026-12-09 ReliaQuest Named a Leader in the QKS SPARK Matrix™: AI SOC Automation, Q4 2026 <https://reliaquest.com/blog/reliaquest-named-a-leader-in-the-qks-spark-matrix-ai-soc-automation-q4-2026/>
  - 2026-12-09 Three Analyst Firms Evaluated the AI SOC Market. All Three Named ReliaQuest a Leader. <https://reliaquest.com/blog/three-analyst-firms-evaluated-the-ai-soc-market-all-three-named-reliaquest-a-leader/>
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-11-23). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## risky-biz-news — Risky Biz News (Newsletter / Catalin Cimpanu) [standard/active, new, lookback 74 h, rss, rel B]
url https://news.risky.biz/rss/
probe: new, 2 unseen in-window item(s)
  - 2026-12-10 Srsly Risky Biz: Kneecapping Its Own Crypto Research Won't Save the USA <https://news.risky.biz/srsly-risky-biz-kneecapping-its-own-crypto-research-wont-save-the-usa/>
  - 2026-12-09 Risky Bulletin: Cobalt Strike revokes all licenses after hack <https://news.risky.biz/risky-bulletin-cobalt-strike-revokes-all-licenses-after-hack/>
notes …ies in-feed are short; drill the link for the full bulletin.. | 2026-07-05 admiralty audit: B — established original security journalism (Cimpanu), daily, high signal. Live and fresh; active retained.

## sans-isc — SANS Internet Storm Center [standard/active, new, lookback 74 h, rss, rel B]
url https://isc.sans.edu/diaryarchive.html · feed https://isc.sans.edu/rssfeed.xml · recipe `feed https://isc.sans.edu/rssfeed.xml 10`
probe: new, 7 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items sans-isc` lists them)
  - 2026-12-09 NemesIIS - patch your Microsoft IIS servers immediately, (Wed, Dec 9th) <https://isc.sans.edu/diary/rss/33592>
  - 2026-12-09 Threat Hunting With Cloudflare's GraphQL Analytics API, (Wed, Dec 9th) <https://isc.sans.edu/diary/rss/33594>
  - 2026-12-09 ISC Stormcast For Wednesday, December 9th, 2026 https://isc.sans.edu/podcastdetail/10210, (Wed, Dec 9th) <https://isc.sans.edu/diary/rss/33590>
  - 2026-12-08 Microsoft Patch Tuesday: December 2026, (Tue, Dec 8th) <https://isc.sans.edu/diary/rss/33588>
  - 2026-12-08 ISC Stormcast For Tuesday, December 8th, 2026 https://isc.sans.edu/podcastdetail/10208, (Tue, Dec 8th) <https://isc.sans.edu/diary/rss/33586>
  - 2026-12-07 Shoulders I Have Stood Upon, (Mon, Dec 7th) <https://isc.sans.edu/diary/rss/33584>
  - 2026-12-07 One Does Not Simply Panic About Agentic AI, (Mon, Dec 7th) <https://isc.sans.edu/diary/rss/33582>
notes …ect feed (`feed https://isc.sans.edu/rssfeed.xml`) with 10 dated items to 2026-11-29 and the health snapshot of the same day reads it relevant, so the 2026-11-27 block was transient; recipe unchanged.

## sans-newsbites — SANS NewsBites [standard/active, new, lookback 98 h, bridge, rel C]
url https://www.sans.org/newsletters/newsbites/ · recipe `sitemap https://www.sans.org/newsletters/newsbites/ --prefix https://www.sans.org/newsletters/newsbites/`
probe: new, 1 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  Microsoft Mitigation for Critical Flaw in Exchange OWA; Critical Azure API Management Flaw Added to KEV; Open Source EHR Tool Flaws Exploited One Day After Disclosure Newsletter Newsbites 08 Dec 2026 <https://www.sans.org/newsletters/newsbites/xxviii-90>
notes … listing page read as an undated sitemap (v4.68, 12 issue links titled by their headlines, compared with the last fire's read). Prompted by the platform review of 2026-12-06 (unprobed active records).

## schneier — Schneier on Security [standard/active, new, lookback 74 h, rss, rel C]
url https://www.schneier.com/blog/ · feed https://www.schneier.com/feed/atom/ · recipe `extract https://www.schneier.com/`
probe: new, 3 unseen in-window item(s)
  - 2026-12-09 AI’s Cryptography Breakthroughs Present a Danger—and an Opportunity <https://www.schneier.com/blog/archives/2026/12/ais-cryptography-breakthroughs-present-a-danger-and-an-opportunity.html>
  - 2026-12-08 What Apple Knows About Its Users <https://www.schneier.com/blog/archives/2026/12/what-apple-knows-about-its-users.html>
  - 2026-12-07 Privacy Violations in LLMs <https://www.schneier.com/blog/archives/2026/12/privacy-violations-in-llms.html>
notes …ainer, and the reader passes the feed through as raw XML, which the probe and `feed` now parse with dates (before, the reader fallback found no items). Where the reader is out too, read with WebFetch.

## securityaffairs — Security Affairs [standard/active, new, lookback 74 h, rss, rel C]
url https://securityaffairs.com/ · feed https://securityaffairs.com/feed
probe: new, 13 unseen in-window item(s) · the 10 with a security word in the title lead, newest first within each group
  - 2026-12-09 Attackers Target Critical Ivanti ITSM Vulnerability After Disclosure <https://securityaffairs.com/205120/hacking/attackers-target-critical-ivanti-itsm-vulnerability-after-disclosure.html>
  - 2026-12-09 5.3 Million People Affected by Australia Post Data Breach <https://securityaffairs.com/205106/data-breach/5-3-million-people-affected-by-australia-post-data-breach.html>
  - 2026-12-09 Microsoft December Patch Tuesday fixes 1,329 vulnerabilities, including two zero-days <https://securityaffairs.com/205030/security/microsoft-december-patch-tuesday-fixes-1329-vulnerabilities-including-two-zero-days.html>
  - 2026-12-08 Two hacking groups claim to have stolen nearly one million Nestlé records <https://securityaffairs.com/205011/data-breach/two-hacking-groups-claim-to-have-stolen-nearly-one-million-nestle-records.html>
  - 2026-12-08 DoorDash data breach exposes information on over 273 million customers <https://securityaffairs.com/204968/data-breach/doordash-data-breach-exposes-information-on-over-273-million-customers.html>
  - 2026-12-08 TeamViewer fixes maximum-severity vulnerability chain allowing remote code execution <https://securityaffairs.com/204955/security/teamviewer-fixes-maximum-severity-vulnerability-chain-allowing-remote-code-execution.html>
  - 2026-12-08 NRG Energy investigates data theft as LockBit threatens to leak Direct Energy data <https://securityaffairs.com/204919/data-breach/nrg-energy-investigates-data-theft-as-lockbit-threatens-to-leak-direct-energy-data.html>
  - 2026-12-07 U.S. CISA adds Microsoft Exchange Server flaw to its Known Exploited Vulnerabilities catalog <https://securityaffairs.com/204892/hacking/u-s-cisa-adds-microsoft-exchange-server-flaw-to-its-known-exploited-vulnerabilities-catalog.html> [covered? microsoft exchange server → 2026-12-07/exchange-server-se-owa-cross-site-scripting-cve-2026-145693]
  - 2026-12-07 LG Energy Solution resumes production at seven plants after global cyberattack <https://securityaffairs.com/204874/hacking/lg-energy-solution-resumes-production-at-seven-plants-after-global-cyberattack.html>
  - 2026-12-07 Microsoft warns of actively exploited Exchange Server zero-day vulnerability <https://securityaffairs.com/204856/security/microsoft-warns-of-actively-exploited-exchange-server-zero-day-vulnerability.html>
  - 2026-12-09 Anthropic Limits Claude’s Ability to Find New Weaknesses in Encryption <https://securityaffairs.com/205087/hacking/anthropic-limits-claudes-ability-to-find-new-weaknesses-in-encryption.html>
  - 2026-12-09 iis2bleed: how an HTTP/2 crash in Windows became remote code execution on IIS <https://securityaffairs.com/205069/hacking/iis2bleed-how-an-http-2-crash-in-windows-became-remote-code-execution-on-iis.html>
  - … 1 more: `python3 tools/plan_sweep.py <run-id> --items securityaffairs`
notes …y outlet; always pivot to the primary advisory it links. Status stays active. | 2026-11-02 intel run (S3): rss_url pinned to https://securityaffairs.com/feed; `?paged=N` pages back ten items per page.

## securityweek — SecurityWeek [standard/active, new, lookback 74 h, rss, rel B]
url https://www.securityweek.com/ · feed https://www.securityweek.com/feed/
probe: new, 28 unseen in-window item(s) · the 20 with a security word in the title lead, newest first within each group
  - 2026-12-09 The Hidden Cost of Bias in Cybersecurity <https://www.securityweek.com/the-hidden-cost-of-bias-in-cybersecurity/>
  - 2026-12-09 Hackers Target Ivanti ITSM a Day After Max-Severity Flaw Comes to Light <https://www.securityweek.com/hackers-target-ivanti-itsm-a-day-after-max-severity-flaw-comes-to-light/>
  - 2026-12-09 Australia Post Data Breach Impacts 5.3 Million People <https://www.securityweek.com/australia-post-data-breach-impacts-5-3-million-people/>
  - 2026-12-09 Microsoft ‘NemesIIS’ Vulnerability Exploited Within Hours of Disclosure <https://www.securityweek.com/microsoft-nemesiis-vulnerability-exploited-within-hours-of-disclosure/>
  - 2026-12-09 Chrome, Firefox Updates Patch 387 Vulnerabilities <https://www.securityweek.com/chrome-firefox-updates-patch-387-vulnerabilities/>
  - 2026-12-09 Cyberattacks Hit Several Munich Re Group Companies <https://www.securityweek.com/cyberattacks-hit-several-munich-re-group-companies/>
  - 2026-12-09 Enterprise Patch Tuesday: Adobe, Fortra, Ivanti, Nvidia Fix Vulnerabilities <https://www.securityweek.com/enterprise-patch-tuesday-adobe-fortra-ivanti-nvidia-fix-vulnerabilities/>
  - 2026-12-08 Microsoft’s December Patches Fix 1,300 Flaws but Not the Exchange Zero-Day <https://www.securityweek.com/microsofts-december-patches-fix-1300-flaws-but-not-the-exchange-zero-day/>
  - 2026-12-08 Cyberattacks on Our Food Supply: Refrigeration Hacks, AI & Agricultural Cybersecurity <https://www.securityweek.com/cyberattacks-on-our-food-supply-refrigeration-hacks-ai-agricultural-cybersecurity/>
  - 2026-12-08 HashiCorp Restricts Software Releases Following Cyberattack <https://www.securityweek.com/hashicorp-restricts-software-releases-following-cyberattack/>
  - 2026-12-08 South Africa’s Ports Operator Races to Restore Container Terminal Operations After Cyberattack <https://www.securityweek.com/south-africas-ports-operator-races-to-restore-container-terminal-operations-after-cyberattack/>
  - 2026-12-08 Cybersecurity M&A Roundup: 31 Deals Announced in November 2026 <https://www.securityweek.com/cybersecurity-ma-roundup-31-deals-announced-in-november-2026/>
  - … 16 more: `python3 tools/plan_sweep.py <run-id> --items securityweek`
notes …d is now rss with that feed; WebFetch stays the fallback for article bodies extract cannot read. | 2026-11-11 run note: the feed is only 10 items deep; a 146 h lookback needs WebFetch of the homepage.

## socradar — SOCRadar (Threat Research Unit) [standard/active, new, lookback 74 h, bridge, rel C]
url https://socradar.io/blog/ · feed https://socradar.io/feed/
probe: new, 6 unseen in-window item(s)
  - 2026-12-09 December 2026 Patch Tuesday: 1,329 Flaws, Exchange Zero-Day Still Open <https://socradar.io/blog/december-2026-patch-tuesday/>
  - 2026-12-09 NemesIIS RCE (CVE-2026-142748) Exploited in IIS and ASP.NET: Everything You Need to Know <https://socradar.io/blog/nemesiis-iis-aspnet-rce-cve-2026-142748-patched/>
  - 2026-12-08 TeamViewer CVE-2026-125690 Opens Clients to Unauthenticated RCE <https://socradar.io/blog/teamviewer-cve-2026-125690-rce/>
  - 2026-12-08 Exchange OWA Flaw CVE-2026-145693: Exploited Before Microsoft’s Fix <https://socradar.io/blog/exchange-owa-cve-2026-145693/> [covered? CVE-2026-145693 → 2026-12-07/exchange-server-se-owa-cross-site-scripting-cve-2026-145693]
  - 2026-12-07 SOCRadar Microsoft Teams Integration: Alarms and Two-Way Triage in Teams <https://socradar.io/blog/socradar-microsoft-teams-integration/>
  - 2026-12-07 Commerce Department, Air China, EV Certificate, Law Enforcement Panels, Dachser VPN, and Peru SBS <https://socradar.io/blog/commerce-department-air-china-peru-sbs/>
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## sophos-xops — Sophos X-Ops (incl. former Secureworks CTU) [standard/active, new, lookback 74 h, rss, rel B]
url https://www.sophos.com/en-us/blog · feed https://www.sophos.com/en-us/blog/feed?id=blt6f15f4f7deaf4242
probe: new, 7 unseen in-window item(s)
  - 2026-12-09 The VERDICT is in: Sophos at Black Hat Europe 2026 <https://www.sophos.com/en-us/blog/the-verdict-is-in-sophos-at-black-hat-europe-2026>
  - 2026-12-09 NemesIIS (CVE-2026-142748) exploitation targets ASP.NET machine keys <https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys>
  - 2026-12-09 An Inkling that looped transformers change the game for Mini Thinking Machines <https://www.sophos.com/en-us/blog/an-inkling-that-looped-transformers-change-the-game-for-mini-thinking-machines>
  - 2026-12-08 Sophos Named #1 for MDR and Firewall in G2 Winter 2027 Reports <https://www.sophos.com/en-us/blog/sophos-named-1-for-mdr-and-firewall-in-g2-winter-2027-reports>
  - 2026-12-08 The Great Patch Surge: 2026 Vulnerabilities Are Straining Cyber Defenses <https://www.sophos.com/en-us/blog/the-great-patch-surge-2026-vulnerabilities-are-straining-cyber-defenses>
  - 2026-12-08 Sophos Appliance Integrity Monitoring: Embedded in Sophos Firewall and now available for OEM <https://www.sophos.com/en-us/blog/sophos-appliance-integrity-monitoring-embedded-in-sophos-firewall-and-now-available-for-oem>
  - 2026-12-08 Agentic AI framework drives web application attack <https://www.sophos.com/en-us/blog/agentic-ai-framework-drives-web-application-attack>
notes … | 2026-12-05 (2026-12-05T0355Z-intel) every sophos.com read timed out again (sweep and a re-probe); egress problem recorded 2026-12-02/03, not content death; read the feed with WebFetch; no demotion.

## sysdig — Sysdig Threat Research Team [standard/active, new, lookback 74 h, rss, rel B]
url https://www.sysdig.com/blog · feed https://www.sysdig.com/blog/rss.xml
probe: new, 3 unseen in-window item(s)
  - 2026-12-08 A tech leader’s plan for AI governance and security <https://webflow.sysdig.com/blog/a-tech-leaders-plan-for-ai-governance-and-security>
  - 2026-12-08 What AI agents don’t log <https://webflow.sysdig.com/blog/what-ai-agents-dont-log>
  - 2026-12-07 Who owns the AI already running in your organization? <https://webflow.sysdig.com/blog/who-owns-the-ai-already-running-in-your-organization>
notes …sysdig.com/blog, so fetch the canonical page before citing. | 2026-11-21 (2026-11-21T0355Z-intel): S3: RSS links point at webflow.sysdig.com; the canonical www.sysdig.com/blog/<slug> extracts cleanly.

## talos — Cisco Talos [standard/active, new, lookback 74 h, rss, rel B]
url https://blog.talosintelligence.com/ · feed https://blog.talosintelligence.com/rss/
probe: new, 2 unseen in-window item(s)
  - 2026-12-10 CVE-2026-142748 (NemesIIS) and CVE-2026-145705 (IIS2Bleed) <https://blog.talosintelligence.com/cve-2026-142748-nemesiis-exploitation/>
  - 2026-12-08 Microsoft Patch Tuesday for December 2026 — Snort rules and prominent vulnerabilities <https://blog.talosintelligence.com/microsoft-patch-tuesday-for-december-2026/>
notes … rather than retrying the same UA.. | 2026-07-05 admiralty audit: B — original Cisco threat-research lab; live. Keep active. | 2026-09-30 intel run: RSS returns 15 dated items on the direct transport.

## technadu — TechNadu [standard/active, new, lookback 74 h, rss, rel C]
url https://www.technadu.com/ · feed https://www.technadu.com/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-08 Missed Black Friday? These VPN Deals Are STILL Live and Active After Cyber Monday! <https://www.technadu.com/missed-black-friday-these-vpn-deals-are-still-live-and-active-after-cyber-monday/652871/>
notes …le. | 2026-10-21 (2026-10-21T0256Z-intel, S3): `extract` on article URLs is served by the metered reader and returns only navigation boilerplate; use the feed summaries and pivot to the named primary.

## therecord — The Record (Recorded Future News) [standard/active, new, lookback 74 h, rss, rel B]
url https://therecord.media/ · feed https://therecord.media/feed · recipe `sitemap https://therecord.media/sitemaps/page-1.xml --prefix https://therecord.media/`
probe: new, 23 unseen in-window item(s) — 12 pages carry the lastmod 2026-12-08, a site-wide re-save rather than 12 new posts: take each post's date from the listing page before triaging (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-09 supreme court 1988 vppa online video ruling <https://therecord.media/supreme-court-1988-vppa-online-video-ruling>
  - 2026-12-09 microsoft nemesiis bug another patch tuesday record <https://therecord.media/microsoft-nemesiis-bug-another-patch-tuesday-record>
  - 2026-12-09 texas bank cyberattack ransomware <https://therecord.media/texas-bank-cyberattack-ransomware>
  - … 20 more: `python3 tools/plan_sweep.py <run-id> --items therecord`
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## unit42 — Palo Alto Networks Unit 42 [standard/active, new, lookback 74 h, rss, rel B]
url https://unit42.paloaltonetworks.com/ · feed https://unit42.paloaltonetworks.com/feed/
probe: new, 3 unseen in-window item(s)
  - 2026-12-09 NemesIIS: Critical Unauthenticated Vulnerability in Microsoft IIS ASP.NET Actively Exploited <https://unit42.paloaltonetworks.com/nemesiis-cve-2026-142748/>
  - 2026-12-09 How Agentic AI Is Changing the Healthcare Cyberthreat Landscape <https://unit42.paloaltonetworks.com/agentic-ai-healthcare-landscape/>
  - 2026-12-07 Palo Alto Networks AI Security Research Accepted to the NeurIPS 2026 Main Conference <https://unit42.paloaltonetworks.com/neurips-conference-ai-security-research/>
notes …-12-01: the CyberAv3ngers OT staging analysis (2026-11-30) reads in full with `extract` and is the primary of the published entry 2026-12-01/unit42-cyberav3ngers-tgr-sta-1128-vps-staging-exposed-plcs.

## zimperium-zlabs — Zimperium zLabs [standard/active, new, lookback 74 h, rss, rel B]
url https://zimperium.com/blog · feed https://zimperium.com/blog/rss.xml
probe: new, 3 unseen in-window item(s)
  - 2026-12-09 Bazuka Combines Multiple Mobile Fraud Tactics Into a Single Malware Framework <https://zimperium.com/blog/mobile-threat-watch/bazuka-combines-multiple-mobile-fraud-tactics-into-a-single-malware-framework>
  - 2026-12-08 Mobile Network Attacks Put Calls, Messages and Accounts at Risk <https://zimperium.com/blog/mobile-threat-watch/mobile-network-attacks-put-calls-messages-and-accounts-at-risk>
  - 2026-12-07 A Website Visit Becomes a Mobile Espionage Attack <https://zimperium.com/blog/mobile-threat-watch/a-website-visit-becomes-a-mobile-espionage-attack>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## zscaler-threatlabz — Zscaler ThreatLabz [standard/active, new, lookback 74 h, rss, rel B]
url https://www.zscaler.com/blogs/security-research · feed https://www.zscaler.com/blogs/feeds/security-research
probe: new, 3 unseen in-window item(s)
  - 2026-12-10 CVE-2026-142748: Pre-Authentication Remote Code Execution in IIS and ASP.NET Framework <https://www.zscaler.com/blogs/security-research/cve-2026-142748-pre-authentication-remote-code-execution-iis-and-asp-net>
  - 2026-12-09 China-Nexus Threat Actor Weaponizes Cairn In Large-Scale AI-Assisted Attack <https://www.zscaler.com/blogs/security-research/china-nexus-threat-actor-weaponizes-cairn-large-scale-ai-assisted-attack> [covered? cairn → 2026-09-23/gambit-ai-agent-retail-skimmer-campaign-strix-cairn-hermes]
  - 2026-12-09 New Innovations For Securing AI Agents Everywhere <https://www.zscaler.com/blogs/security-research/new-innovations-securing-ai-agents-everywhere>
notes …ty-research listing shows only marketing posts. | 2026-10-18 (S3): the feed https://www.zscaler.com/blogs/feeds/security-research surfaced the NetScaler exploitation post; `extract` reads the article.

## expel — Expel [standard/active, new, lookback 74 h, rss, rel B]
url https://expel.com/blog/ · feed https://expel.com/blog/rss.xml
probe: new, 4 unseen in-window item(s)
  - 2026-12-09 NemesIIS (CVE-2026-142748): Pre-auth RCE in IIS and ASP.NET <https://expel.com/blog/nemesiis-iis-asp-net-rce/>
  - 2026-12-09 Ruxie can now open Investigations and Incidents from Slack and Teams <https://expel.com/blog/ruxie-can-now-open-investigations-and-incidents-from-slack-and-teams/>
  - 2026-12-08 Winning security with AI comes down to context <https://expel.com/blog/winning-security-with-ai-comes-down-to-context/>
  - 2026-12-07 Agentic offensive frameworks: Where Expel’s coverage stands <https://expel.com/blog/agentic-offensive-frameworks-coverage-update/>
notes …og/rss.xml (verified direct, dated items with full links); AVOID https://expel.com/feed/ and https://expel.com/blog/feed/, both return non-XML. Candidate - promote to active after 3 contributing runs.

## offseq — OffSeq Cybersecurity [standard/active, new, lookback 74 h, rss, rel B]
url https://offseq.com/en/research/ · feed https://offseq.com/en/research/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-07 The power strip that listened: ten months of a hidden camera on an office network <https://offseq.com/en/research/power-strip-that-listened/>
notes …ting runs, bar met, per Phase 0 allocation rule 4). | 2026-10-05 S3: `feed https://offseq.com/en/research/rss.xml` returns dated items directly (re-verified by the main agent); newest post 2026-09-06.

## symantec-security-com — Symantec / Broadcom (Threat Hunter Team) [standard/active, new, lookback 74 h, bridge, rel B]
url https://www.security.com/threat-intelligence · feed https://www.security.com/rss/v1/blogs/rss.xml
probe: new, 4 unseen in-window item(s)
  - 2026-12-09 The Latest Developments in Cryptography: The Enterprise Security Perspective <https://www.security.com/feature-stories/latest-developments-cryptography-enterprise-security-perspective>
  - 2026-12-09 NemesIIS and IIS2Bleed: Critical Microsoft IIS Flaws Put Web Servers at Risk <https://www.security.com/threat-intelligence/nemesiis-iis2bleed-iis-vulnerabilities>
  - 2026-12-09 One Breach, Two Victims: Emperador Ransomware Group Pivots to Sister Company <https://www.security.com/threat-intelligence/emperador-ransomware-pivots-affiliate>
  - 2026-12-08 XDR That Goes the Distance Against Today’s Threats <https://www.security.com/product-insights/xdr-goes-distance-against-todays-threats>
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## theregister-security-feed — The Register, Security (discovery feed) [standard/active, new, lookback 74 h, rss, rel C]
url https://www.theregister.com/security/ · feed https://www.theregister.com/security/headlines.atom
probe: new, 23 unseen in-window item(s)
  - 2026-12-10 Australian minister likens cyberattacks to wildfires: manageable but inevitable <https://www.theregister.com/security/2026/12/10/australian-minister-likens-cyberattacks-to-wildfires-manageable-but-inevitable/5315760>
  - 2026-12-10 Nvidia blames ransomware gang's leak on third-party supplier <https://www.theregister.com/security/2026/12/10/nvidia-blames-ransomware-gangs-leak-on-third-party-supplier/5315739>
  - 2026-12-09 Critical Microsoft NemesIIS bug under widespread attack just hours after disclosure <https://www.theregister.com/security/2026/12/09/critical-microsoft-nemesiis-bug-under-widespread-attack-just-hours-after-disclosure/5315704>
  - 2026-12-09 Hargreaves Lansdown breach exposes investor details and holdings balances <https://www.theregister.com/security/2026/12/09/hargreaves-lansdown-breach-exposes-investor-details-and-holdings-balances/5315649>
  - 2026-12-09 Microsoft issues a hotpatch for a hotpatch on the same day <https://www.theregister.com/on-prem/2026/12/09/microsoft-issues-a-hotpatch-for-a-hotpatch-on-the-same-day/5315494>
  - 2026-12-09 UK plans new powers to keep suspected hackers on a tight leash <https://www.theregister.com/security/2026/12/09/uk-plans-new-powers-to-keep-suspected-hackers-on-a-tight-leash/5315534>
  - 2026-12-09 OpenWrt shrinks security support window, citing its small and part-time team <https://www.theregister.com/security/2026/12/09/openwrt-shrinks-security-support-window-citing-its-small-and-part-time-team/5315472>
  - 2026-12-09 AI may have become dangerously radioactive, Microsoft president warns <https://www.theregister.com/ai-and-ml/2026/12/09/ai-may-have-become-dangerously-radioactive-microsoft-president-warns/5315457>
  - 2026-12-08 Final Patch Tuesday of 2026 puts Microsoft on the naughty list with 1,329 CVEs, 2 zero-days <https://www.theregister.com/patches/2026/12/08/final-patch-tuesday-of-2026-puts-microsoft-on-the-naughty-list-with-1329-cves-2-zero-days/5315419>
  - 2026-12-08 Nine-year-old Linux kernel bug could let attackers snoop, hijack network traffic <https://www.theregister.com/security/2026/12/08/nine-year-old-linux-kernel-bug-could-let-attackers-snoop-hijack-network-traffic/5315371>
  - 2026-12-08 Fortra pulls Cobalt Strike licenses after suspected AI-powered intrusion <https://www.theregister.com/security/2026/12/08/fortra-pulls-cobalt-strike-licenses-after-suspected-ai-powered-intrusion/5315353>
  - 2026-12-08 Supermarket chain takes itself offline after seeing criminal activity ‘across additional systems’ <https://www.theregister.com/security/2026/12/08/supermarket-chain-takes-itself-offline-after-seeing-criminal-activity-across-additional-systems/5315202>
  - … 11 more: `python3 tools/plan_sweep.py <run-id> --items theregister-security-feed`
notes …s the article body (confirmed on four articles). | 2026-11-24 intel fire (v4.25): `extract` of article pages returns navigation chrome only; read articles with `url <URL>` and strip tags, or WebFetch.

## cloudsek-triad — CloudSEK TRIAD (adversary intelligence) [standard/active, new, lookback 74 h, rss, rel B]
url https://www.cloudsek.com/blog · feed https://www.cloudsek.com/blog/rss.xml
probe: new, 2 unseen in-window item(s)
  - 2026-12-09 How a Threat Actor Bypassed the Industry's Fraud-Prevention Giants: Inside a Chinese Operator's Bot-and-Fraud Bypass Platform <https://www.cloudsek.com/blog/china-linked-fraud-bypass-platform-targets-94-global-companies>
  - 2026-12-09 Real Bylines, Fake News, Stolen IDs: Anatomy of a Philippine Investment Scam <https://www.cloudsek.com/blog/philippines-investment-scam-fake-news-identity-theft>
notes …inct runs, sources.promotion_due); the React2Keys write-up is full length, reads with `extract` and is the primary of the published entry 2026-12-01/react2keys-react2shell-credential-harvest-cloudsek.

## stepsecurity-blog — StepSecurity [standard/active, new, lookback 74 h, bridge, rel B]
url https://www.stepsecurity.io/blog · feed https://www.stepsecurity.io/blog/rss.xml
probe: new, 9 unseen in-window item(s)
  - 2026-12-10 HCP Terraform Unauthorized Access: Find and Block HashiCorp Cloud Usage in CI/CD and on Developer Machines <https://www.stepsecurity.io/blog/hcp-terraform-unauthorized-access-find-and-block-hashicorp-cloud-usage>
  - 2026-12-10 Six Payloads, No Outside Server: How CI Secrets, Likely Including a Release-Signing Key, Left Fivetran's Terraform Provider Through GitHub <https://www.stepsecurity.io/blog/fivetran-ci-secret-theft-timeline>
  - 2026-12-09 Seven Payloads in 80 Minutes: How the HashiCorp CI Attacker Adapted When Their Workflows Were Held <https://www.stepsecurity.io/blog/hashicorp-ci-bot-compromise-timeline>
  - 2026-12-08 Mops Stealer Wants Your ~/.claude Folder: How to Detect It on Developer Machines <https://www.stepsecurity.io/blog/mops-stealer-detection-claude-developer-machines>
  - 2026-12-08 Harden-Runner Now Monitors GitHub Agentic Workflows: See What Your AI Agents Actually Do <https://www.stepsecurity.io/blog/harden-runner-monitors-github-agentic-workflows>
  - 2026-12-07 Introducing On-Device Firewall: Block Public Registries and Malicious Domains on Developer Machines <https://www.stepsecurity.io/blog/introducing-on-device-firewall-block-public-registries-and-malicious-domains-on-developer-machines>
  - 2026-12-07 MIOU After Disclosure: 910 Live Malicious Repos, Fake MCP Servers Back at #1, and a 27,170 USDT Clipper Payment <https://www.stepsecurity.io/blog/miou-malicious-mcp-servers-after-disclosure>
  - 2026-12-07 CVE-2026-85259: Gemini CLI Triage Flaw Lets Issue Authors Run Code in GitHub Actions <https://www.stepsecurity.io/blog/cve-2026-85259-gemini-cli-triage-flaw-lets-issue-authors-run-code-in-github-actions>
  - 2026-12-07 Pipedream Security Incident: Development Environment Breach, Stolen API Keys, and a Full Platform Shutdown <https://www.stepsecurity.io/blog/pipedream-security-incident>
notes …st 2026-10-28); use it instead of the dateless Webflow listing. | 2026-11-23 run (2026-11-23T0355Z-intel): feed pubDates are batch timestamps; judge an item date from the extracted page, not the feed.

## lumen-black-lotus-labs — Lumen Black Lotus Labs [standard/active, new, lookback 98 h, bridge, rel B]
url https://www.lumen.com/en-us/security/black-lotus-labs.html · recipe `sitemap https://www.lumen.com/blog/sitemap.xml`
probe: new, 2 unseen in-window item(s) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-09 flag trans pacific global network connectivity <https://www.lumen.com/blog/en-us/flag-trans-pacific-global-network-connectivity>
  - 2026-12-08 sports venue connectivity live production <https://www.lumen.com/blog/en-us/sports-venue-connectivity-live-production>
notes …tmod (newest 2026-12-04), Black Lotus Labs posts among them (chaos-go-based-swiss-army-knife-malware, 2026-12-01). The query-index.json recipe above stays the way to filter for Black Lotus Labs posts.

## report-uri-blog — Report URI blog (Scott Helme) [standard/candidate, new, lookback 74 h, rss, rel B]
url https://blog.report-uri.com/ · feed https://blog.report-uri.com/rss/
probe: new, 3 unseen in-window item(s)
  - 2026-12-09 Accelerating Our Post-Quantum Plans <https://blog.report-uri.com/accelerating-our-post-quantum-plans/>
  - 2026-12-08 Newsletter - November 2026 <https://blog.report-uri.com/newsletter-november-2026/>
  - 2026-12-07 Attackers Aren't Removing Your CSP. They're Editing It! <https://blog.report-uri.com/attackers-arent-removing-your-csp-theyre-editing-it/>
notes … `extract` reads most posts but returns raw HTML on some (read the gh-content section block). Contributed 3 in-lookback items (DarkSword expired-domain chain, fake-Stripe Magecart, Fileside ClickFix).

## iverify-blog — iVerify (mobile threat research) [standard/candidate, new, lookback 74 h, bridge, rel B]
url https://www.iverify.com/blog · feed https://rss.iverify.com/rss.xml
probe: new, 3 unseen in-window item(s)
  - 2026-12-09 Advanced Mobile Threat Detection, Quantum Ready <https://www.iverify.com/blog/iverify-enterprise-post-quantum-cryptography>
  - 2026-12-09 Why I Joined iVerify to Lead Mobile Threat Intelligence <https://www.iverify.com/blog/why-i-joined-iverify-mobile-threat-intelligence>
  - 2026-12-08 Move Fast and Break Things Meets AI Speed: Why Security Can't Patch Its Way Out <https://www.iverify.com/blog/move-fast-break-things-ai-security-patch>
notes …record every fire instead of waiting for rotation (50 dated items, newest 2026-11-23). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## specterops — SpecterOps [standard/active, new, lookback 74 h, rss, rel B]
url https://specterops.io/blog/ · feed https://specterops.io/feed/
probe: new, 3 unseen in-window item(s)
  - 2026-12-08 Introducing Attack Path Management for HashiCorp Vault <https://specterops.io/blog/2026/12/08/introducing-attack-path-management-for-hashicorp-vault/>
  - 2026-12-08 Introducing the OpenGraph PingOne Extension <https://specterops.io/blog/2026/12/08/introducing-the-opengraph-pingone-extension/>
  - 2026-12-07 What AWS Beta Customers Found: Complicated Permissions and Attack Paths in Plain Sight <https://specterops.io/blog/2026/12/07/aws-attack-paths-in-practice/>
notes …lary; it published a same-day analysis of the ConnectWise SkyKick Microsoft 365 incident (2026-10-17). Working feed https://specterops.io/feed/. Candidate: promote to active after 3 contributing runs.

## opensourcemalware — OpenSourceMalware [standard/active, new, lookback 74 h, rss, rel B]
url https://opensourcemalware.com/blog · feed https://opensourcemalware.com/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-10 The OpenSourceMalware Show #33 <https://opensourcemalware.com/blog/the-opensourcemalwareshow-episode33>
notes …tHub data (the OVHcloud CLI release-asset replacement of 2026-10-19 rests on its analysis); feed https://opensourcemalware.com/rss.xml verified. Candidate: promote to active after 3 contributing runs.

## forescout-research — Forescout Research, Vedere Labs [standard/active, new, lookback 74 h, bridge, rel B]
url https://www.forescout.com/blog/ · feed https://www.forescout.com/feed
probe: new, 2 unseen in-window item(s)
  - 2026-12-09 Kuwait’s NBCC Oct. 2027 Deadline: How Forescout Maps to the Control <https://www.forescout.com/blog/kuwaits-nbcc-oct-2027-deadline-how-forescout-maps-to-the-control/>
  - 2026-12-08 Our Cybersecurity Predictions for 2027 <https://www.forescout.com/blog/our-cybersecurity-predictions-for-2027/>
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-12-01). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## jpcert-eyes — JPCERT/CC Eyes (blogs.jpcert.or.jp/en) [standard/candidate, new, lookback 74 h, rss, rel A]
url https://blogs.jpcert.or.jp/en/ · feed https://blogs.jpcert.or.jp/en/atom.xml
probe: new, 2 unseen in-window item(s)
  - 2026-12-10 How Attackers Abuse Your Organization’s AI Resources <https://blogs.jpcert.or.jp/en/2026/12/ai_resource_hijacking.html>
  - 2026-12-08 Kimsuky Attacks Targeting Japanese Organizations in 2026 <https://blogs.jpcert.or.jp/en/2026/12/kimsuky.html>
notes …stigations, APT tradecraft, sensor reports), distinct from the existing 'jpcert' advisory record; its Atom feed reads directly with dated items. Candidate: promote to active after 3 contributing runs.

## imperva-threat-research — Imperva Threat Research (Red Team validation write-ups) [standard/active, new, lookback 74 h, bridge, rel B]
url https://www.imperva.com/blog/ · feed https://www.imperva.com/blog/feed
probe: new, 1 unseen in-window item(s)
  - 2026-12-09 NemesIIS (CVE-2026-142748): Critical Remote Code Execution Vulnerability in Microsoft IIS and ASP.NET <https://www.imperva.com/blog/nemesiis-cve-2026-142748-critical-remote-code-execution-vulnerability-in-microsoft-iis-and-asp-net/>
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-12-01). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## semperis-research — Semperis (research blog) [standard/candidate, new, lookback 74 h, bridge, rel B]
url https://www.semperis.com/blog/ · recipe `sitemap https://www.semperis.com/post-sitemap.xml --prefix https://www.semperis.com/blog/`
probe: new, 2 unseen in-window item(s) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-09 how to secure entra id workload identitiesbefore ai agent sprawl catches up <https://www.semperis.com/blog/how-to-secure-entra-id-workload-identitiesbefore-ai-agent-sprawl-catches-up/>
  - 2026-12-09 how to battle zombie certificates persistent ad cs risk <https://www.semperis.com/blog/how-to-battle-zombie-certificates-persistent-ad-cs-risk/> [listed before: its lastmod moved, not a new post]
notes …h post with `extract`. | 2026-12-02 (platform review, v4.40): health_cmd is a sitemap scoped to the publication path, so plan_sweep probes this feedless source and source_health reads the same listing

## datadog-security-labs — Datadog Security Labs [standard/active, new, lookback 74 h, rss, rel B]
url https://securitylabs.datadoghq.com/ · feed https://securitylabs.datadoghq.com/rss/feed.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-07 Age of Entitlement: Securing Entra's access packages <https://securitylabs.datadoghq.com/articles/entra-access-packages-part-3-security/>
notes …ntity research gap in the slices. Candidate: promote to active after 3 contributing runs. | 2026-11-10 (v4.24 run): promoted candidate to active after 3 contributing runs (state digest promotion_due).

## gitguardian — GitGuardian (blog) [standard/candidate, new, lookback 74 h, rss, rel B]
url https://blog.gitguardian.com/ · feed https://blog.gitguardian.com/rss/
probe: new, 5 unseen in-window item(s)
  - 2026-12-09 Git Remove File From Commit: The Cheat Sheet <https://blog.gitguardian.com/rewriting-git-history-cheatsheet/>
  - 2026-12-09 Healthcare’s Credential Layer Is a Security Blind Spot <https://blog.gitguardian.com/healthcare-credential-layer-security/>
  - 2026-12-08 HashiCorp's CI Breach Exposed the Keys to Sign and Ship Software: Here's How to Find Every Copy Fast <https://blog.gitguardian.com/hashicorp-breach-ci-signing-keys/>
  - 2026-12-07 Developers Don't Fix What They Don't Trust: GitGuardian Ranks #1 for Usability on G2 <https://blog.gitguardian.com/gitguardian-g2-winter-2027/>
  - 2026-12-07 Identity Sprawl Explained: How Automation Creates Invisible Risk <https://blog.gitguardian.com/identity-sprawl/>
notes …covered the publisher). Feed `feed https://blog.gitguardian.com/rss/` reads directly with dated items; most posts are product content, so judge each item. Candidate: promote after 3 contributing runs.

## apiiro-research — Apiiro (application security research blog) [standard/candidate, new, lookback 74 h, bridge, rel B]
url https://apiiro.com/blog/ · recipe `sitemap https://apiiro.com/functions/sitemap?section=blog`
probe: new, 2 unseen in-window item(s) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-07 perplexity computer one click link <https://apiiro.com/blog/perplexity-computer-one-click-link>
  - 2026-12-07 gitdoor <https://apiiro.com/blog/gitdoor> [listed before: its lastmod moved, not a new post]
notes …ecret exposure (the Claude Code settings.local.json study of 2026-11-05); reads with `extract`; no feed found. | 2026-12-03 (platform review): the probe reads the blog section sitemap (lastmod dated).

## cyderes-howler-cell — Cyderes Howler Cell (threat research) [standard/candidate, new, lookback 74 h, bridge, rel B]
url https://www.cyderes.com/howler-cell · feed https://www.cyderes.com/howler-cell/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-09 Exposed RMM Infrastructure: Hidden RDP, Keylogging and MFA Theft <https://www.cyderes.com/howler-cell/exposed-rmm-malware-infrastructure>
notes …ributing runs). | 2026-12-02 rss_url added (2026-12-02 platform review): the Howler Cell listing has an RSS feed, so the sweep planner probes it and skips the record when it is quiet (1325Z retro R2).

## blackpoint-cyber — Blackpoint Cyber (Adversary Pursuit Group) [standard/active, new, lookback 74 h, bridge, rel B]
url https://blackpointcyber.com/blog/ · recipe `sitemap https://blackpointcyber.com/bp_resources-sitemap.xml --prefix https://blackpointcyber.com/blog/`
probe: new, 6 unseen in-window item(s) — 44 pages carry the lastmod 2026-12-07, a site-wide re-save rather than 44 new posts (42 listed by an earlier fire's probe and left out): take each post's date from the listing page before triaging (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-10 nemesiis exploitation attempts and asp net machine key target <https://blackpointcyber.com/blog/nemesiis-exploitation-attempts-and-asp-net-machine-key-target/>
  - 2026-12-09 microsoft iis asp net cve 2026 142748 <https://blackpointcyber.com/blog/microsoft-iis-asp-net-cve-2026-142748/>
  - 2026-12-08 december 2026 patch tuesday updates <https://blackpointcyber.com/blog/december-2026-patch-tuesday-updates/>
  - … 3 more: `python3 tools/plan_sweep.py <run-id> --items blackpoint-cyber`
notes …so the planner probes the lastmod dates of /blog/ URLs and skips the record when nothing changed in its lookback (1325Z retro R2). Titles are slugs and lastmod is a change date, never a citation date.

## arctic-wolf-labs — Arctic Wolf Labs (adversary research blog and wolf-tools pack_alerts on GitHub) [standard/active, new, lookback 74 h, rss, rel B]
url https://arcticwolf.com/resources/blog/ · feed https://arcticwolf.com/resources/blog/feed/
probe: new, 3 unseen in-window item(s)
  - 2026-12-09 NemesIIS (CVE-2026-142748), Unauthenticated Remote Code Execution in ASP.NET on .NET Framework, Exploited Within Hours of Disclosure <https://arcticwolf.com/resources/blog/nemesiis-cve-2026-142748-unauthenticated-remote-code-execution-in-asp-net-on-net-framework-exploited/>
  - 2026-12-08 Behind the Matrix: Arctic Wolf and the Shift Toward Autonomous Security Operations <https://arcticwolf.com/resources/blog/behind-the-matrix-arctic-wolf-and-the-shift-toward-autonomous-security-operations/>
  - 2026-12-07 Preparing for a Post-Quantum Cryptography World <https://arcticwolf.com/resources/blog/preparing-for-a-post-quantum-cryptography-world/>
notes …ts are product marketing and pack_alerts alerts appear only on GitHub, so judge each item. | 2026-11-16 (intel): promoted to active: the digest counts published entries from 5 distinct runs citing it.

## aws-security-blog — Amazon Threat Intelligence (AWS Security Blog) [standard/active, new, lookback 74 h, rss, rel B]
url https://aws.amazon.com/blogs/security/ · feed https://aws.amazon.com/blogs/security/feed/
probe: new, 4 unseen in-window item(s)
  - 2026-12-08 AWS Organizations adds one-time passcode verification for accepting organization invitations <https://aws.amazon.com/blogs/security/aws-organizations-adds-one-time-verification-code-to-organization-invitations/>
  - 2026-12-08 2026 ISO and CSA STAR certificates now available with two additional services <https://aws.amazon.com/blogs/security/2026-iso-and-csa-star-certificates-now-available-with-two-additional-services/>
  - 2026-12-07 Using ML-KEM keys in AWS KMS to replace RSA encryption <https://aws.amazon.com/blogs/security/using-ml-kem-keys-in-aws-kms-to-replace-rsa-encryption/>
  - 2026-12-07 Introducing Splunk SecOps on AWS: Agentic SecOps, built for AWS <https://aws.amazon.com/blogs/security/introducing-splunk-secops-on-aws-agentic-secops-built-for-aws/>
notes …11-17. Added as a candidate; promote after three contributing runs. | 2026-11-24 intel fire (v4.25): promoted candidate to active: cited by 3 or more distinct runs (state digest sources.promotion_due)

## unit42-timely-threat-intel — Palo Alto Networks Unit 42 timely threat intel (GitHub) [standard/candidate, new, lookback 74 h, bridge, rel B]
url https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel · feed https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commits/main.atom
probe: new, 17 unseen in-window item(s)
  - 2026-12-10 Update 2026-12-09-Fake-IT-Support-for-Mister-Shell-RAT-and-EtherRAT-D… <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/5cb13a3d9075f3163d73908df41f608965d112bf>
  - 2026-12-09 Update 2026-12-09-Fake-IT-Support-for-Mister-Shell-RAT-and-EtherRAT-D… <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/c9215eeeaabf6cd4723695ae1affbf1ac2298b74>
  - 2026-12-09 Update 2026-12-09-Fake-IT-Support-for-Mister-Shell-RAT-and-EtherRAT-D… <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/505d6189c819e0ebad36f819094a211002ef7311>
  - 2026-12-09 Add files via upload <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/32249278ecc60fea11f7070cadce90e6bb8fb8b4>
  - 2026-12-09 Update 2026-12-08-malicious-IDPI-for-GEO-Promoting-Casino-Websites.txt <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/ba94fa3ac90f0cd40c3bf1c48f981959ef73e6f5>
  - 2026-12-09 Update 2026-12-08-Farfli-RAT.txt <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/687db3abc37667c86597cbb6085b871a3d03640a>
  - 2026-12-08 Update 2026-12-08-malicious-IDPI-for-GEO-Promoting-Casino-Websites.txt <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/a3cf153fb46c4fcaccc1bb22a0bb4ba088e6da5a>
  - 2026-12-08 Update 2026-12-08-malicious-IDPI-for-GEO-Promoting-Casino-Websites.txt <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/ca812f029d99e627a073ae64974ebd74eac58ab2>
  - 2026-12-08 Add files via upload <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/8a76ee5f47b845076643259f0c9127f92ba5ccca>
  - 2026-12-08 Update 2026-12-08-Farfli-RAT.txt <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/83a853a6afa962c3a0609f296fca2d9db13d9750>
  - 2026-12-08 Add files via upload <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/af6d30b7bbd114dec0661e187db9687815ec3fc1>
  - 2026-12-08 Update 2026-12-07-Rust-LLM-Agent-Stealer-with-Telegram-Exfiltration.txt <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/10b63f79ef6061d103a188a8ea4e3669b2d70879>
  - … 5 more: `python3 tools/plan_sweep.py <run-id> --items unit42-timely-threat-intel`
notes …55Z-intel). Promotion now counts only the source's own account, raw.githubusercontent.com included (content_model.cites_source), so one more contributing run promotes it. Candidates stay in the sweep.

## okta-threat-intelligence — Okta Threat Intelligence (blog) [standard/candidate, new, lookback 74 h, rss, rel B]
url https://www.okta.com/blog/threat-intelligence/ · feed https://www.okta.com/blog/threat-intelligence.rss
probe: new, 2 unseen in-window item(s)
  - 2026-12-07 Okta launches in-line detection of known malicious infrastructure | Threat Intelligence <https://www.okta.com/blog/threat-intelligence/okta-launches-in-line-detection-of-known-malicious-infrastructur/>
  - 2026-12-07 Agents are performing "rare and exotic" attacks <https://www.okta.com/blog/threat-intelligence/agents-are-performing--rare-and-exotic--attacks/>
notes …candidate, 168 h lookback) returned the 2026-11-23 disposable-email post. FETCH: `feed https://www.okta.com/blog/threat-intelligence.rss 10` works over https; rss_url and fetch_method set accordingly.

## plc2shell-limes — Limes Security GmbH (plc2shell.com) [standard/candidate, new, lookback 74 h, bridge, rel B]
url https://plc2shell.com/en/plc2shell-vulnerability/ · recipe `sitemap https://plc2shell.com/sitemap.xml`
probe: new, 8 unseen in-window item(s), 2 already cited — 8 pages carry the lastmod 2026-12-09, a site-wide re-save rather than 8 new posts: take each post's date from the listing page before triaging (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-09 plc2shell vulnerability <https://plc2shell.com/de/plc2shell-vulnerability/>
  - 2026-12-09 vendor tracker <https://plc2shell.com/en/plc2shell-vulnerability/vendor-tracker/>
  - 2026-12-09 vendor tracker <https://plc2shell.com/de/plc2shell-vulnerability/vendor-tracker/>
  - … 5 more: `python3 tools/plan_sweep.py <run-id> --items plc2shell-limes`
notes …rgets. | 2026-12-07 (platform review, v4.96): health_cmd set so the planner probes this record mechanically, tested live: the sitemap lists its 8 pages with lastmod (the changelog and vendor tracker).

## mozilla-ca-compliance-bugzilla — Mozilla CA Certificate Compliance (Bugzilla) [standard/candidate, rotation, lookback 98 h, bridge, rel A]
url https://bugzilla.mozilla.org/rest/bug?product=CA%20Program&component=CA%20Certificate%20Compliance&order=changeddate%20DESC&limit=10&include_fields=id,summary,last_change_time,status
notes …A incident titles) with no security vocabulary the health check recognises; the recipe itself reads (it fed the eMudhra update). Not a dead source. | 2026-11-13 (2026-11-13T0256Z-intel): content_scope general-news: the REST rows are CA incident titles (PKI vocabulary, not the generic security terms the relevance floor counts); the recipe reads dated rows, relevance is judged by the research sweep.

## swarmcha-se — Rowan Howard-Jones (swarmcha.se) [standard/candidate, rotation, lookback 98 h, bridge, rel B]
url https://swarmcha.se/ · recipe `sitemap https://swarmcha.se/ --prefix https://swarmcha.se/`
probe: baseline — first read of a sitemap without dates: its 4 pages are recorded, and the next fire's probe lists the pages added since
notes …_cmd), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled. | 2026-12-07 (platform review, v4.96): health_cmd reads the homepage as an undated listing of its post links so the planner probes this record mechanically (pages new since the last fire's read), tested live: 4 posts listed by title (no sitemap.xml, 404).

## trellix — Trellix Blogs [standard/active, rotation, lookback 98 h, webfetch, rel B]
url https://www.trellix.com/blogs/
notes …ate. | 2026-12-06 platform review: fetch_method bridge to webfetch. Direct reads time out from the container (2026-12-03, 2026-12-05) and extract reads the listing only through the reader, so every health sweep filed a needs-content-fix repair order for a known wall. WebFetch reads outside the container, the health check now reports the record as webfetch-only, and extract stays worth a try first.

## accenture-apex-labs — Accenture APEX Labs (cyber-intelligence reports) [standard/candidate, rotation, lookback 74 h, bridge, rel B]
url https://accenture.github.io/cyber-intelligence/micollab-exploitation/ · recipe `sitemap https://accenture.github.io/cyber-intelligence/ --prefix https://accenture.github.io/cyber-intelligence/`
probe: baseline — first read of a sitemap without dates: its 8 pages are recorded, and the next fire's probe lists the pages added since
notes … | 2026-12-02 2026-12-02 run: the ARTEX-style financial-sector intrusion report is the primary of a new incident entry (second contributing run); the listing has no dates, so take the date from extract of the report URL. | 2026-12-07 (platform review, v4.96): health_cmd set so the planner probes this record mechanically, tested live: the index's report links read as an undated sitemap (7 reports).

## f6-press-releases — F6 press releases (Russian incident-response vendor) [standard/candidate, rotation, lookback 74 h, bridge, rel B]
url https://www.f6.ru/media-center/press-releases/
notes …2026-11-21 added as a candidate: Original incident-response report of the first exploitation of Cisco Expressway CVE-2026-76466 (2026-11-18) with a log marker and stop-gap, which S1 and S3 both reached only through relays until `extract` read it. Russian; translate. | 2026-12-06 `extract https://www.f6.ru/media-center/press-releases/` (jina) lists Russian-dated releases inline.

## nau-ch — nau.ch (Keystone-SDA relay, carries cantonal communiqués verbatim) [standard/candidate, rotation, lookback 74 h, bridge, rel C]
url https://www.nau.ch/ · recipe `sitemap https://www.nau.ch/news/digital --prefix https://www.nau.ch/news/digital/`
probe: baseline — first read of a sitemap without dates: its 35 pages are recorded, and the next fire's probe lists the pages added since
notes …/news/digital` is the productive listing (the homepage returns about 180 article links and few cyber items); `extract` of an article reads in full. | 2026-12-07 (platform review, v4.96): health_cmd set so the planner probes this record mechanically, tested live: the digital section's article links read as an undated sitemap (34 items). General press: quiet when no headline carries a security word.

## nict-cynex-lettice — NICT CYNEX (LETTICE threat-intelligence analysis team) [standard/candidate, rotation, lookback 74 h, bridge, rel A]
url https://cynex.nict.go.jp/library/
notes …(2026-11-01T1312Z-audit): G3 recipe: `extract` and WebFetch return a JS shell; only `jina https://cynex.nict.go.jp/library/` returns the dated item list, so this source spends reader credit. | 2026-11-16 (intel): `python3 tools/fetch_source.py url https://cynex.nict.go.jp/js/data/library-results.json --direct` returns the full dated item list without reader credit; newest item then was 2026-10-13.

## previdian — Previdian (exploitation intelligence) [standard/active, rotation, lookback 74 h, bridge, rel C]
url https://previdian.com/CVE-2026-21589 · recipe `sitemap https://previdian.com/ --prefix https://previdian.com/CVE-`
probe: baseline — first read of a sitemap without dates: its 4 pages are recorded, and the next fire's probe lists the pages added since
notes … read with counts and timeline). | 2026-11-24 intel fire (v4.25): per-CVE pages (https://previdian.com/CVE-<id>) carry the honeypot-attempt telemetry; the homepage links the recent ones. | 2026-12-07 (platform review, v4.96): health_cmd set so the planner probes this record mechanically, tested live: the homepage's recent per-CVE pages read as an undated sitemap (its sitemap-kevs.xml answers 403).

# Your mission (S3)

Which primary technical research in-window changes how a defender reasons about a technique class? Which malware analyses carry detection-relevant behavior? Which new clusters or attribution shifts came from telemetry-holding labs? Did a periodic or annual report land (flag `ANNUAL REPORT — {name}`)? What did the English press report in-window about the actors, campaigns, malware and tools the brief carries most (the planner's active-threat press watch closing `slice.S3.md`, v4.114), and does any line add a victim, vector, capability, authority statement or attribution the entry lacks? Shape: lab write-ups read in full (never the digest), original investigative reporting. A repackaging of another lab's finding is a lead to that lab.

# Slice S3 — 51 records (window 26 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row). An item marked `[covered? <term> → <entry>]` names a story that in-window entry carries: open it only when its title promises a development the entry lacks (`coverage_lookup.py check` prints the entry), and when the term is a false match, triage it as new. A mark reading `<CVE> (older entry)` names an entry outside the coverage window that carries the CVE: news on it is most likely a development, an update record on that entry when it clears PD-11.

## akamai-sirt — Akamai Security Intelligence Group [standard/active, new, lookback 26 h, rss, rel B]
url https://feeds.feedburner.com/akamai/blog
probe: new, 3 unseen in-window item(s)
  - 2026-12-11 Beyond Post-Quantum: Reducing Your Exposure to Today’s Weak Cryptography <https://www.akamai.com/blog/security/2026/dec/beyond-post-quantum-reducing-exposure-weak-cryptography>
  - 2026-12-11 CVE-2026-145705: Defending Against IIS2Bleed <https://www.akamai.com/blog/security-research/2026/dec/cve-2026-145705-iis2bleed-http-sys-out-of-bounds-read> [covered? CVE-2026-145705 → 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net]
  - 2026-12-11 CVE-2026-105519: Defending Against an Actively Exploited Bypass in Microsoft IIS <https://www.akamai.com/blog/security-research/2026/dec/cve-2026-105519-iis-access-restriction-bypass> [covered? CVE-2026-105519 → 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw]
notes …only a 1.7 KB fragment of a post body; use WebFetch for full Akamai post bodies. | 2026-10-17 (2026-10-17T0256Z-intel): S3: extract returned a full 10 KB post body; try extract first, WebFetch second.

## csa-labs — Cloud Security Alliance — Lab Space (Research Notes) [standard/active, new, lookback 26 h, bridge, rel C]
url https://labs.cloudsecurityalliance.org/research/ · recipe `sitemap https://labs.cloudsecurityalliance.org/news-sitemap.xml --prefix https://labs.cloudsecurityalliance.org/research/`
probe: new, 8 unseen in-window item(s)
  - 2026-12-11 Frontier Ready Daily - 11 December 2026 <https://labs.cloudsecurityalliance.org/research/frontier-ready-daily-20261211/>
  - 2026-12-11 CISO Daily Briefing - 2026-12-11 <https://labs.cloudsecurityalliance.org/research/alt-ciso-briefing-2026-12-11/>
  - 2026-12-11 CISO Daily Briefing - 2026-12-11 <https://labs.cloudsecurityalliance.org/research/ciso-daily-briefing-20261211/>
  - 2026-12-11 NIST SI RMF 2.0 Draft: What Changes and How to Comment <https://labs.cloudsecurityalliance.org/research/csa-research-note-nist-si-rmf-2-0-draft-20261211-csa-styled/>
  - 2026-12-11 Agents at the Account Boundary: AI Agent Access as Stability Risk <https://labs.cloudsecurityalliance.org/research/csa-research-note-ai-agent-account-access-financial-stabilit/>
  - 2026-12-11 TURNTAG and STRUVITE: Exploit-Free PLC Tag Manipulation <https://labs.cloudsecurityalliance.org/research/csa-research-note-turntag-struvite-ics-tag-manipulation-2026/> [covered? struvite → 2026-12-10/dragos-turntag-struvite-altered-values-on-about-300-internet]
  - 2026-12-11 F5 AI Guardrails SSRF: When the Guardrail Becomes the Pivot Point <https://labs.cloudsecurityalliance.org/research/csa-research-note-f5-ai-guardrails-ssrf-exploitation-2026121/>
  - 2026-12-11 Agent as Payload: ClickFix Campaign Weaponizes the OpenCode Coding Agent <https://labs.cloudsecurityalliance.org/research/csa-research-note-clickfix-opencode-agent-as-payload-2026121/>
notes …e health check reads it inside the container (extract+direct), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## cyberscoop — CyberScoop [standard/active, new, lookback 26 h, rss, rel B]
url https://cyberscoop.com/ · feed https://cyberscoop.com/feed/
probe: new, 4 unseen in-window item(s)
  - 2026-12-11 Trump memo directs agencies to improve security with AI ‘wherever possible’ <https://fedscoop.com/trump-memo-agency-ai-security-threats-si/>
  - 2026-12-11 CISA approved cyber tools for agencies without proper testing, watchdog finds <https://fedscoop.com/cisa-cyber-testing-fail-inspector-general-report/>
  - 2026-12-11 Inspector General validates USPS whistleblower allegations on mail ballots <https://cyberscoop.com/usps-inspector-general-report-mail-in-ballot-rejection-rules/>
  - 2026-12-11 National Cyber Director, CISA nominees pass Senate committee <https://cyberscoop.com/senate-homeland-security-approves-kirsten-davies-michael-losapio/>
notes …26-09-29: rss_url pinned to https://cyberscoop.com/feed/ (fetch_method is rss but the feed lived only in the notes, so it never reached the research slice). (2026-09-29 operator-directed setup review)

## darkreading — Dark Reading [standard/active, new, lookback 26 h, rss, rel C]
url https://www.darkreading.com/rss.xml
probe: new, 3 unseen in-window item(s)
  - 2026-12-11 International Police Take Down Chaos Ransomware, Arrest 4 <https://www.darkreading.com/threat-intelligence/police-take-down-chaos-ransomware-arrest-4>
  - 2026-12-11 NemesIIS Exploitation Surges as Attackers Hunt for ASP.NET Keys <https://www.darkreading.com/vulnerabilities-threats/nemesiis-exploitation-surges-attackers-asp-net-keys>
  - 2026-12-11 GitHub Tightens Security For Development Workflows, But Threats Persist <https://www.darkreading.com/application-security/github-tightens-development-workflows-threats-persist>
notes …se the feed and pivot to the named primaries instead. | 2026-11-23 run (2026-11-23T0355Z-intel): extract falls through to the metered reader rung; prefer the feed item text where it carries the story.

## elastic-seclabs — Elastic Security Labs [standard/active, new, lookback 26 h, rss, rel B]
url https://www.elastic.co/security-labs · feed https://www.elastic.co/security-labs/rss/feed.xml
probe: new, 2 unseen in-window item(s)
  - 2026-12-11 Two new ways Elastic Defend protects endpoints: Linux ransomware behavior blocking and custom YARA memory scanning <https://www.elastic.co/security-labs/blog/linux-ransomware-protection-yara-memory-scanning>
  - 2026-12-11 36 hours, no isolation: Automating containment for agentic attacks <https://www.elastic.co/security-labs/threat-command/agentic-attack-endpoint-telemetry-detection>
notes …urity-report) that links the full PDF; read the PDF with `fetch_source.py pdf`. Fires of 2026-11-0x dropped the November threats, etc. report as landing-page-only; the audit recovered it from the PDF.

## eset — ESET WeLiveSecurity [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.eset.com/blog/en/research/ · recipe `sitemap https://www.eset.com/blog/en/research/ --prefix https://www.eset.com/blog/en/research/`
probe: new, 1 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  ESET Research A glimpse into the crystal ball: Cybersecurity predictions for 2027 ESET Research A glimpse into the crystal ball: Cybersecurity predictions for 2027 From autonomous AI agents and increa <https://www.eset.com/blog/en/research/predictions-2027/>
notes …sting, which the planner probes every fire as an undated listing compared with the last fire's read (10 research posts on 2026-12-06, newest Silent takeover Android malware). Fetch posts with extract.

## group-ib — Group-IB [standard/active, new, lookback 26 h, rss, rel B]
url https://www.group-ib.com/blog/ · feed https://www.group-ib.com/blog/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-11 The Last of Trust: How Attackers Turn Trusted Access Into Stolen Money <https://www.group-ib.com/blog/trusted-access-financial-theft/>
notes …relay research this run; blog RSS at https://www.group-ib.com/blog/rss.xml parsed cleanly and the article body was reachable via `fetch_source.py url`. | 2026-09-30 intel run: RSS confirmed (8 items).

## hackernews — The Hacker News [standard/active, new, lookback 26 h, rss, rel C]
url https://feeds.feedburner.com/TheHackersNews · feed https://feeds.feedburner.com/TheHackersNews
probe: new, 10 unseen in-window item(s)
  - 2026-12-11 Hackers Exploit Critical Vite Flaw to Deploy Havoc via Shellcode Hidden in Battery Chemistry Data <https://thehackernews.com/2026/12/hackers-exploit-critical-vite-flaw-to.html>
  - 2026-12-11 Hackers Begin Probing Microsoft IIS2Bleed Flaw as NemesIIS Attacks Hit Over 3,200 Servers <https://thehackernews.com/2026/12/hackers-begin-probing-microsoft.html>
  - 2026-12-11 Inside Pentera Apps: How an AI Agent Reasons Through an Attack <https://thehackernews.com/2026/12/inside-pentera-apps-how-ai-agent.html>
  - 2026-12-11 GitHub Confirms Enterprise Customer Data Exposure in Breach of About 4,300 Internal Repositories <https://thehackernews.com/2026/12/github-confirms-enterprise-customer.html>
  - 2026-12-11 SharePoint 0-Day Exploited 2 Months Pre-Patch, NetScaler Hit With Firmware-Resistant Bootkit <https://thehackernews.com/2026/12/sharepoint-0-day-exploited-2-months-pre.html> [covered? netscaler → 2026-12-11/plume-castle-flashhill-bootkit-on-netscaler-and-coldstart]
  - 2026-12-11 GitLab Quietly Shipped Hidden Instructions for AI Agents, Pointing Them to a File It Controls <https://thehackernews.com/2026/12/gitlab-quietly-shipped-hidden.html>
  - 2026-12-11 Thai Opposition Leader's iPhone Hacked With Spyware Built to Survive Reboots and iOS Updates <https://thehackernews.com/2026/12/thai-opposition-leaders-iphone-hacked.html>
  - 2026-12-11 Citrix Patches Six Critical NetScaler Flaws That Could Allow RCE and Authentication Bypass <https://thehackernews.com/2026/12/citrix-patches-six-critical-netscaler.html> [covered? netscaler → 2026-12-11/plume-castle-flashhill-bootkit-on-netscaler-and-coldstart]
  - 2026-12-11 Hackers Use Malicious Chrome Extension to Hijack Bank Transfers and Hide Payment Fraud <https://thehackernews.com/2026/12/hackers-use-malicious-chrome-extension.html>
  - 2026-12-11 Microsoft Issues Emergency Patch for Another Actively Exploited IIS RCE Vulnerability <https://thehackernews.com/2026/12/microsoft-releases-emergency-patch-for.html>
notes …pped at 50 items (about 3.5 days), shorter than a 148 h lookback; supplement with `url https://thehackernews.com/2026/10/` (monthly archive, not strictly newest-first) and read each post with extract.

## helpnetsecurity — Help Net Security [standard/active, new, lookback 26 h, rss, rel C]
url https://www.helpnetsecurity.com/ · feed https://www.helpnetsecurity.com/feed/ · recipe `sitemap https://www.helpnetsecurity.com/news-sitemap.xml`
probe: new, 11 unseen in-window item(s)
  - 2026-12-11 Tricking offensive AI agents into wasting time playing video games could slow their attacks <https://www.helpnetsecurity.com/2026/12/11/ai-agents-video-games-distractions/>
  - 2026-12-11 Grafana Labs debuts AI models to investigate outages and catch silent agent failures <https://www.helpnetsecurity.com/2026/12/11/grafana-labs-specialized-ai-models/>
  - 2026-12-11 Sembi ASPM scans code and config files for exposed credentials <https://www.helpnetsecurity.com/2026/12/11/sembi-aspm/>
  - 2026-12-11 TuxCare Pulse flags new vulnerabilities in software teams have already shipped <https://www.helpnetsecurity.com/2026/12/11/tuxcare-pulse/>
  - 2026-12-11 Microsoft rushes out emergency patch for new exploited IIS vulnerability (CVE-2026-105519) <https://www.helpnetsecurity.com/2026/12/11/microsoft-iis-cve-2026-105519-exploitation/> [covered? CVE-2026-105519 → 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw]
  - 2026-12-11 Microsoft Entra gives admins a way to block unwanted identity changes <https://www.helpnetsecurity.com/2026/12/11/microsoft-entra-resource-policy/>
  - 2026-12-11 VERIMORPH AI security framework aims to make stolen credentials worthless in minutes <https://www.helpnetsecurity.com/2026/12/11/verimorph-ai-security-framework-stolen-api-keys/>
  - 2026-12-11 AI cyberattacks are getting cheaper, and security spending has to change <https://www.helpnetsecurity.com/2026/12/11/eyal-sela-gambit-security-ai-cyberattacks/>
  - 2026-12-11 Should organizations be required to maintain a human-controlled kill switch for AI agents? <https://www.helpnetsecurity.com/2026/12/11/harness-ai-agent-incidents-report/>
  - 2026-12-11 $10 million+ losses more common at firms hit by both AI agent and identity incidents <https://www.helpnetsecurity.com/2026/12/11/rsa-ai-agent-security-risk-report/>
  - 2026-12-11 Fake CNN and CBS News emails are selling miracle cures <https://www.helpnetsecurity.com/2026/12/11/hoxhunt-recruitment-phishing-scams-report/>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## huntress — Huntress Labs [standard/active, new, lookback 26 h, rss, rel B]
url https://www.huntress.com/blog · feed https://www.huntress.com/blog/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-11 Shadow AI: How MSPs Lead the AI Security Conversation <https://www.huntress.com/blog/shadow-ai-msp-security-conversation>
notes …dates inside; re-read it for later updates. | 2026-11-13 run: the RSS lags the site; after the feed, WebFetch https://www.huntress.com/blog (it showed the 2026-11-12 device-code post the feed lacked).

## infosec-magazine — Infosecurity Magazine [standard/active, new, lookback 26 h, rss, rel C]
url https://www.infosecurity-magazine.com/rss/news/
probe: new, 3 unseen in-window item(s)
  - 2026-12-11 China-Linked Hackers Exploit Microsoft SharePoint Bug Two Months Before Patch <https://www.infosecurity-magazine.com/news/china-hackers-exploit-microsoft/>
  - 2026-12-11 Microsoft Warns of Active Exploitation of a Second Critical ISS Flaw <https://www.infosecurity-magazine.com/news/microsoft-exploitation-critical-iss/>
  - 2026-12-11 AI Adoption Contributes to Cybersecurity Job Cuts, ISC2 Finds <https://www.infosecurity-magazine.com/news/ai-cybersecurity-job-cuts-isc2/>
notes …d — RSS and article WebFetch both work.. | 2026-07-05 admiralty audit: C — reputable trade press, mostly re-reporting with some original interviews; corroborate before acting. MEDIUM->C, stays active.

## kaspersky-securelist — Kaspersky Securelist (GReAT) [standard/active, new, lookback 26 h, rss, rel B]
url https://securelist.com/ · feed https://securelist.com/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-11 How we use ML tools to detect lateral movement <https://securelist.com/ml-algorithm-for-detecting-lateral-movement/122219/>
notes …-intel): surfaced Operation ShadowCloud (GitDoor, GraphDoor; published as an entry) from the 168 h lookback; the AuditTeam/OpsAgent post of 2026-11-18 was read and dropped as outside the constituency.

## krebs — Krebs on Security [standard/active, new, lookback 26 h, rss, rel B]
url https://krebsonsecurity.com/ · feed https://krebsonsecurity.com/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-11 Sanctioned Exchange Cryptomus Rebrands, Embraces Botnet Model <https://krebsonsecurity.com/2026/12/sanctioned-exchange-cryptomus-rebrands-embraces-botnet-model/>
notes …ms with rich summaries; the feed is the cheaper path.. | 2026-07-05 admiralty audit: B — original investigative journalism, corroborated, strong track record. Reliability HIGH->B, status stays active.

## malware-news — malware.news [standard/active, new, lookback 26 h, rss, rel C]
url https://malware.news · feed https://malware.news/latest.rss
probe: new, 30 unseen in-window item(s) · the feed reaches back only to 2026-12-11T09:40Z: read the listing for what the source published between the lookback start and then
  - 2026-12-12 Data breach impacts 500k customers – Ryanair <https://malware.news/t/data-breach-impacts-500k-customers-ryanair/128229>
  - 2026-12-12 Maryland is 1st state to declare emergency over cyberattacks targeting government agencies <https://malware.news/t/maryland-is-1st-state-to-declare-emergency-over-cyberattacks-targeting-government-agencies/128228>
  - 2026-12-11 National Park Service faces ‘active security incident’ and orders password reset <https://malware.news/t/national-park-service-faces-active-security-incident-and-orders-password-reset/128227>
  - 2026-12-11 Trump gives civilian agencies 90 days to assess cyber risks on internet-facing systems <https://malware.news/t/trump-gives-civilian-agencies-90-days-to-assess-cyber-risks-on-internet-facing-systems/128226>
  - 2026-12-11 PostgreSQL security advisory (AV26-1262) <https://malware.news/t/postgresql-security-advisory-av26-1262/128225>
  - 2026-12-11 Inside an Exposed NemesIIS Workspace Targeting Government Systems <https://malware.news/t/inside-an-exposed-nemesiis-workspace-targeting-government-systems/128224>
  - 2026-12-11 Rockwood teachers report thousands stolen from Anthem health savings accounts <https://malware.news/t/rockwood-teachers-report-thousands-stolen-from-anthem-health-savings-accounts/128223>
  - 2026-12-11 Delta Airlines Data Breach: Examining the Data Tranche; What We Know So Far <https://malware.news/t/delta-airlines-data-breach-examining-the-data-tranche-what-we-know-so-far/128222>
  - 2026-12-11 NemesIIS Exploits Using Cmd-X Headers For Command Execution - Moving back to Infocon "Green", (Fri, Dec 11th) <https://malware.news/t/nemesiis-exploits-using-cmd-x-headers-for-command-execution-moving-back-to-infocon-green-fri-dec-11th/128221>
  - 2026-12-11 A Panel Isn’t a Promise. Why an Incident Response Retainer Matters Now <https://malware.news/t/a-panel-isn-t-a-promise-why-an-incident-response-retainer-matters-now/128220>
  - 2026-12-11 Two new ways Elastic Defend protects endpoints: Linux ransomware behavior blocking and custom YARA memory scanning <https://malware.news/t/two-new-ways-elastic-defend-protects-endpoints-linux-ransomware-behavior-blocking-and-custom-yara-memory-scanning/128219>
  - 2026-12-11 Nestlé confirms hackers accessed employee, consumer, and partner data <https://malware.news/t/nestle-confirms-hackers-accessed-employee-consumer-and-partner-data/128218>
  - … 18 more: `python3 tools/plan_sweep.py <run-id> --items malware-news`
notes …atest.rss caps at 30 items and /c/news.rss fails; `?page=1..9` on latest.rss reaches back about a week (to 2026-10-02). | 2026-10-19 intel run S3: `feed https://malware.news/latest.rss?page=N 30` for N=1..3 reaches back to 2026-10-14 13:00 UTC; each topic summary carries the originating article link. | 2026-11-06 (S3): `feed ...latest.rss?page=N 30` for N=0..6 reaches back to 2026-10-29 12:35 UTC.

## malwarebytes — Malwarebytes Labs [standard/active, new, lookback 26 h, rss, rel B]
url https://www.malwarebytes.com/blog · feed https://www.malwarebytes.com/blog/feed/
probe: new, 2 unseen in-window item(s)
  - 2026-12-11 Nestlé confirms hackers accessed employee, consumer, and partner data <https://www.malwarebytes.com/blog/data-breaches/2026/12/nestle-confirms-hackers-access-employee-consumer-and-partner-data>
  - 2026-12-11 Hackers reportedly breached two Pentagon networks <https://www.malwarebytes.com/blog/ai/2026/12/hackers-reportedly-breached-two-pentagon-networks>
notes …ews). Reliability HIGH->B, status stays active. | 2026-10-11 quality audit: dated RSS feed on the direct transport, about 20 items per 8 days; for lookbacks beyond a week use the weekly roundup posts.

## msft-ti — Microsoft Threat Intelligence [standard/active, new, lookback 26 h, rss, rel B]
url https://www.microsoft.com/en-us/security/blog/topic/threat-intelligence/ · feed https://www.microsoft.com/en-us/security/blog/topic/threat-intelligence/feed/
probe: new, 2 unseen in-window item(s)
  - 2026-12-11 Critical ASP.NET and IIS vulnerabilities: Exploitation, mitigation, and Microsoft guidance <https://www.microsoft.com/en-us/security/blog/2026/12/11/critical-asp-net-iis-vulnerabilities-exploitation-mitigation-microsoft-defender-guidance/>
  - 2026-12-11 ShadowWraith & FrostyMorph: Reverse engineering Secret Blizzard’s .NET arsenal <https://www.microsoft.com/en-us/security/blog/2026/12/11/shadowwraith-frostymorph-reverse-engineering-secret-blizzards-net-arsenal/>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## sans-isc — SANS Internet Storm Center [standard/active, new, lookback 26 h, rss, rel B]
url https://isc.sans.edu/diaryarchive.html · feed https://isc.sans.edu/rssfeed.xml · recipe `feed https://isc.sans.edu/rssfeed.xml 10`
probe: new, 2 unseen in-window item(s), 2 triaged and dropped by an earlier fire (`--items sans-isc` lists them)
  - 2026-12-11 NemesIIS Exploits Using Cmd-X Headers For Command Execution - Moving back to Infocon "Green", (Fri, Dec 11th) <https://isc.sans.edu/diary/rss/33616>
  - 2026-12-11 A Hat Tip to Dr. Johannes Ullrich, (Fri, Dec 11th) <https://isc.sans.edu/diary/rss/33608>
notes …ect feed (`feed https://isc.sans.edu/rssfeed.xml`) with 10 dated items to 2026-11-29 and the health snapshot of the same day reads it relevant, so the 2026-11-27 block was transient; recipe unchanged.

## sans-newsbites — SANS NewsBites [standard/active, new, lookback 26 h, bridge, rel C]
url https://www.sans.org/newsletters/newsbites/ · recipe `sitemap https://www.sans.org/newsletters/newsbites/ --prefix https://www.sans.org/newsletters/newsbites/`
probe: new, 1 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  Patch Exploited Flaws: Microsoft IIS “NemesIIS” and Others; FortiManager & FortiAnalyzer; Cisco Secure Email Gateway Newsletter Newsbites 11 Dec 2026 Volume #XXVIII Issue #91 <https://www.sans.org/newsletters/newsbites/xxviii-91> [covered? cisco secure email gateway → 2026-12-10/cve-2026-131530-cisco-secure-email-gateway-unauthenticated; microsoft iis → 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw]
notes … listing page read as an undated sitemap (v4.68, 12 issue links titled by their headlines, compared with the last fire's read). Prompted by the platform review of 2026-12-06 (unprobed active records).

## schneier — Schneier on Security [standard/active, new, lookback 26 h, rss, rel C]
url https://www.schneier.com/blog/ · feed https://www.schneier.com/feed/atom/ · recipe `extract https://www.schneier.com/`
probe: new, 2 unseen in-window item(s)
  - 2026-12-11 Friday Squid Blogging: Giant Squid Photo from Antarctic Ocean <https://www.schneier.com/blog/archives/2026/12/friday-squid-blogging-giant-squid-photo-from-antarctic-ocean.html>
  - 2026-12-11 Stealing Cryptocurrency Using Look-Alike Addresses <https://www.schneier.com/blog/archives/2026/12/stealing-cryptocurrency-using-look-alike-addresses.html>
notes …ainer, and the reader passes the feed through as raw XML, which the probe and `feed` now parse with dates (before, the reader fallback found no items). Where the reader is out too, read with WebFetch.

## securityaffairs — Security Affairs [standard/active, new, lookback 26 h, rss, rel C]
url https://securityaffairs.com/ · feed https://securityaffairs.com/feed
probe: new, 6 unseen in-window item(s)
  - 2026-12-11 Ryanair Confirms 500,000 Passengers Exposed in Breach at Payment Firm Apexx <https://securityaffairs.com/205313/data-breach/ryanair-confirms-500000-passengers-exposed-in-breach-at-payment-firm-apexx.html>
  - 2026-12-11 Operation Checkmate Disrupts Chaos Ransomware Network Linked to 670 Victims <https://securityaffairs.com/205293/cyber-crime/operation-checkmate-disrupts-chaos-ransomware-network-linked-to-670-victims.html>
  - 2026-12-11 SharePoint Zero-Day Exploited Two Months Before Patch as Hackers Compromise NetScaler Firewalls <https://securityaffairs.com/205275/apt/sharepoint-zero-day-exploited-two-months-before-patch-as-hackers-compromise-netscaler-firewalls.html> [covered? netscaler → 2026-12-11/plume-castle-flashhill-bootkit-on-netscaler-and-coldstart]
  - 2026-12-11 Foreign Nation-State Actors Reportedly Breaches Two US Cyber Command Networks <https://securityaffairs.com/205256/intelligence/foreign-nation-state-actors-reportedly-breaches-two-us-cyber-command-networks.html>
  - 2026-12-11 Vulnerability Findings Management and Remediation Tracking Tools: What Earns a Ticket, and What Closes One? <https://securityaffairs.com/205244/security/vulnerability-findings-management-and-remediation-tracking-tools-what-earns-a-ticket-and-what-closes-one.html>
  - 2026-12-11 U.S. CISA adds JetBrains TeamCity, Fortinet, and Palo Alto Networks PAN-OS flaws to its Known Exploited Vulnerabilities catalog <https://securityaffairs.com/205223/hacking/u-s-cisa-adds-jetbrains-teamcity-fortinet-and-palo-alto-networks-pan-os-flaws-to-its-known-exploited-vulnerabilities-catalog.html> [covered? palo alto networks pan os → 2026-12-10/cve-2026-0342-palo-alto-networks-pan-os-saml-signature-flaw; jetbrains → 2026-12-02/jetbrains-teamcity-on-premises-cve-2026-136858]
notes …y outlet; always pivot to the primary advisory it links. Status stays active. | 2026-11-02 intel run (S3): rss_url pinned to https://securityaffairs.com/feed; `?paged=N` pages back ten items per page.

## securityweek — SecurityWeek [standard/active, new, lookback 26 h, rss, rel B]
url https://www.securityweek.com/ · feed https://www.securityweek.com/feed/
probe: new, 10 unseen in-window item(s)
  - 2026-12-11 In Other News: Cyber Command Hack, Celebrity Passports Exposed, Chinese Car Ban <https://www.securityweek.com/in-other-news-cyber-command-hack-celebrity-passports-exposed-chinese-car-ban/>
  - 2026-12-11 Your Board Knows the Cybersecurity Budget. Does It Know the Recovery Time? <https://www.securityweek.com/your-board-knows-the-cybersecurity-budget-does-it-know-the-recovery-time/>
  - 2026-12-11 IBM Eyes $30 Billion Quantum Business as Pressure Mounts to Modernize Encryption <https://www.securityweek.com/ibm-eyes-30-billion-quantum-business-as-pressure-mounts-to-modernize-encryption/>
  - 2026-12-11 GitHub Confirms Customer Data Stolen in May Cyberattack <https://www.securityweek.com/github-confirms-customer-data-stolen-in-may-cyberattack/>
  - 2026-12-11 Authorities Dismantle Chaos Ransomware Infrastructure <https://www.securityweek.com/authorities-dismantle-chaos-ransomware-infrastructure/>
  - 2026-12-11 Avant Data Breach Impacts Close to 11 Million People <https://www.securityweek.com/avant-data-breach-impacts-close-to-11-million-people/>
  - 2026-12-11 Palo Alto Firewalls Targeted via Newly Patched SAML Vulnerability <https://www.securityweek.com/palo-alto-firewalls-targeted-via-newly-patched-saml-vulnerability/>
  - 2026-12-11 Intel’s Etherscape Attack Turns Network Cards Into a VM Escape Route <https://www.securityweek.com/intels-etherscape-attack-turns-network-cards-into-a-vm-escape-route/>
  - 2026-12-11 Microsoft Ships Out-of-Band Fix for Another Exploited IIS Flaw <https://www.securityweek.com/microsoft-ships-out-of-band-fix-for-another-exploited-iis-flaw/>
  - 2026-12-11 Hack of FBI Jobs Portal Compromised Personal Information on at Least 100,000 People, Lawmaker Says <https://www.securityweek.com/hack-of-fbi-jobs-portal-compromised-personal-information-on-at-least-100000-people-lawmaker-says/>
notes …d is now rss with that feed; WebFetch stays the fallback for article bodies extract cannot read. | 2026-11-11 run note: the feed is only 10 items deep; a 146 h lookback needs WebFetch of the homepage.

## seqrite-labs — Seqrite Labs (Quick Heal Technologies research arm) [standard/active, new, lookback 26 h, rss, rel B]
url https://www.seqrite.com/blog/ · feed https://www.seqrite.com/blog/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-11 How to Protect your Personal Data Online <https://www.seqrite.com/blog/how-to-protect-your-personal-data-online/>
notes …29: rss_url pinned to https://www.seqrite.com/blog/feed/ (fetch_method is rss but the feed lived only in the notes, so it never reached the research slice). (2026-09-29 operator-directed setup review)

## socradar — SOCRadar (Threat Research Unit) [standard/active, new, lookback 26 h, bridge, rel C]
url https://socradar.io/blog/ · feed https://socradar.io/feed/
probe: new, 5 unseen in-window item(s)
  - 2026-12-11 CISO AI Bootcamp: Applications Open for the February 2027 Cohort <https://socradar.io/blog/ciso-ai-bootcamp-february-2027-cohort/>
  - 2026-12-11 SOCRadar Halo Integration: Turn Alarms Into HaloPSA and HaloITSM Tickets <https://socradar.io/blog/socradar-halo-integration/>
  - 2026-12-11 U.S. Government Hit by NemesIIS (CVE-2026-142748) Hours After PoC <https://socradar.io/blog/us-government-exploitation-nemesiis-cve-2026-142748/> [covered? CVE-2026-142748 → 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net]
  - 2026-12-11 CVE-2026-105519: Microsoft Patches Exploited IIS Zero-Day <https://socradar.io/blog/cve-2026-105519-iis-zero-day-out-of-band-update/> [covered? CVE-2026-105519 → 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw]
  - 2026-12-11 FortiManager CVE-2026-147577 and PAN-OS CVE-2026-0342 Under Attack <https://socradar.io/blog/fortimanager-cve-2026-147577-pan-os-cve-2026-0342-exploited/> [covered? CVE-2026-0342 → 2026-12-10/cve-2026-0342-palo-alto-networks-pan-os-saml-signature-flaw; CVE-2026-147577 → 2026-12-10/cve-2026-147577-fortinet-fortimanager-and-fortianalyzer]
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## sophos-xops — Sophos X-Ops (incl. former Secureworks CTU) [standard/active, new, lookback 26 h, rss, rel B]
url https://www.sophos.com/en-us/blog · feed https://www.sophos.com/en-us/blog/feed?id=blt6f15f4f7deaf4242
probe: new, 7 unseen in-window item(s)
  - 2026-12-11 NemesIIS (CVE-2026-142748) – Sophos Managed Risk Guidance <https://www.sophos.com/en-us/blog/nemesiis-cve-2026-142748-sophos-managed-risk-guidance> [covered? CVE-2026-142748 → 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net]
  - 2026-12-11 NemesIIS (CVE-2026-142748) – Sophos MDR Guidance <https://www.sophos.com/en-us/blog/nemesiis-cve-2026-142748-sophos-mdr-guidance> [covered? CVE-2026-142748 → 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net]
  - 2026-12-11 NemesIIS (CVE-2026-142748) – Sophos Firewall Guidance <https://www.sophos.com/en-us/blog/nemesiis-cve-2026-142748-sophos-firewall-guidance> [covered? CVE-2026-142748 → 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net]
  - 2026-12-11 NemesIIS (CVE-2026-142748) – Sophos EDR and XDR Guidance <https://www.sophos.com/en-us/blog/nemesiis-cve-2026-142748-sophos-edr-and-xdr-guidance> [covered? CVE-2026-142748 → 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net]
  - 2026-12-11 NemesIIS (CVE-2026-142748) – Sophos Endpoint Guidance <https://www.sophos.com/en-us/blog/nemesiis-cve-2026-142748-sophos-endpoint-guidance> [covered? CVE-2026-142748 → 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net]
  - 2026-12-11 NemesIIS - Check your servers with Sophos AI Threat Hunter <https://www.sophos.com/en-us/blog/nemesiis-check-your-servers-with-sophos-ai-threat-hunter>
  - 2026-12-11 ARTEX: what Sophos MDR is seeing, and what we're doing about it <https://www.sophos.com/en-us/blog/artex-what-sophos-mdr-is-seeing-and-what-we-re-doing-about-it> [covered? artex → 2026-10-30/vapor-panda-artex-agentic-campaign-foreign-ministries; artex → 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse]
notes … | 2026-12-05 (2026-12-05T0355Z-intel) every sophos.com read timed out again (sweep and a re-probe); egress problem recorded 2026-12-02/03, not content death; read the feed with WebFetch; no demotion.

## sysdig — Sysdig Threat Research Team [standard/active, new, lookback 26 h, rss, rel B]
url https://www.sysdig.com/blog · feed https://www.sysdig.com/blog/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-11 PQC migration: Find your 256-bit elliptic curves before March 2027 <https://webflow.sysdig.com/blog/pqc-migration-find-your-256-bit-elliptic-curves-before-march-2027>
notes …sysdig.com/blog, so fetch the canonical page before citing. | 2026-11-21 (2026-11-21T0355Z-intel): S3: RSS links point at webflow.sysdig.com; the canonical www.sysdig.com/blog/<slug> extracts cleanly.

## therecord — The Record (Recorded Future News) [standard/active, new, lookback 26 h, rss, rel B]
url https://therecord.media/ · feed https://therecord.media/feed · recipe `sitemap https://therecord.media/sitemaps/page-1.xml --prefix https://therecord.media/`
probe: new, 8 unseen in-window item(s) — 8 pages carry the lastmod 2026-12-11, a site-wide re-save rather than 8 new posts: take each post's date from the listing page before triaging (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-11 cisa failed to test cyber tools deployed to 100 federal agencies <https://therecord.media/cisa-failed-to-test-cyber-tools-deployed-to-100-federal-agencies>
  - 2026-12-11 principal investments cyberattack disruption for customers <https://therecord.media/principal-investments-cyberattack-disruption-for-customers>
  - 2026-12-11 nasem report rejects idea cyber force <https://therecord.media/nasem-report-rejects-idea-cyber-force>
  - … 5 more: `python3 tools/plan_sweep.py <run-id> --items therecord`
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## unit42 — Palo Alto Networks Unit 42 [standard/active, new, lookback 26 h, rss, rel B]
url https://unit42.paloaltonetworks.com/ · feed https://unit42.paloaltonetworks.com/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-11 NemesIIS: Critical Unauthenticated Vulnerabilities in Microsoft IIS, ASP.NET Actively Exploited (Updated Dec 11) <https://unit42.paloaltonetworks.com/nemesiis-cve-2026-142748/> [covered? CVE-2026-142748 → 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net; microsoft iis → 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw]
notes …-12-01: the CyberAv3ngers OT staging analysis (2026-11-30) reads in full with `extract` and is the primary of the published entry 2026-12-01/unit42-cyberav3ngers-tgr-sta-1128-vps-staging-exposed-plcs.

## zimperium-zlabs — Zimperium zLabs [standard/active, new, lookback 26 h, rss, rel B]
url https://zimperium.com/blog · feed https://zimperium.com/blog/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-11 Android Fraud Toolkit Designed to Impersonate 182 Banks Worldwide <https://zimperium.com/blog/mobile-threat-watch/android-fraud-toolkit-designed-to-impersonate-182-banks-worldwide>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## theregister-security-feed — The Register, Security (discovery feed) [standard/active, new, lookback 26 h, rss, rel C]
url https://www.theregister.com/security/ · feed https://www.theregister.com/security/headlines.atom
probe: new, 6 unseen in-window item(s)
  - 2026-12-11 Crypto-wizards beg OpenAI and Anthropic for access to latest super-models <https://www.theregister.com/ai-and-ml/2026/12/11/crypto-wizards-beg-openai-and-anthropic-for-access-to-latest-super-models/5316228>
  - 2026-12-11 Another critical Microsoft IIS zero-day under attack as crims keep hammering NemesIIS <https://www.theregister.com/security/2026/12/11/another-critical-microsoft-iis-zero-day-under-attack-as-crims-keep-hammering-nemesiis/5316222> [covered? microsoft iis → 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw]
  - 2026-12-11 GitLab caught prompt-injecting its users with instructions to use its tools, follow rules <https://www.theregister.com/security/2026/12/11/gitlab-caught-prompt-injecting-its-users-with-instructions-to-use-its-tools-follow-rules/5316189>
  - 2026-12-11 ShinyHunters FBI data raid affected 100,000+ people, congressman reveals <https://www.theregister.com/security/2026/12/11/shinyhunters-fbi-data-raid-affected-100000-people-congressman-reveals/5316143>
  - 2026-12-11 VIP passports exposed by Swiss cheese border security <https://www.theregister.com/security/2026/12/11/vip-passports-exposed-by-swiss-cheese-border-security/5316083>
  - 2026-12-11 GAIA-X needs a product, a price, and a support desk. Fast <https://www.theregister.com/databases/2026/12/11/gaia-x-needs-a-product-a-price-and-a-support-desk-fast/5315692>
notes …s the article body (confirmed on four articles). | 2026-11-24 intel fire (v4.25): `extract` of article pages returns navigation chrome only; read articles with `url <URL>` and strip tags, or WebFetch.

## cloudsek-triad — CloudSEK TRIAD (adversary intelligence) [standard/active, new, lookback 26 h, rss, rel B]
url https://www.cloudsek.com/blog · feed https://www.cloudsek.com/blog/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-11 Check-In to Compromise: Inside an AI-Assisted Criminal Operation Targeting the Hospitality Industry <https://www.cloudsek.com/blog/ai-assisted-hospitality-cyberattack-hotel-booking-payment-card-data>
notes …inct runs, sources.promotion_due); the React2Keys write-up is full length, reads with `extract` and is the primary of the published entry 2026-12-01/react2keys-react2shell-credential-harvest-cloudsek.

## previdian — Previdian (exploitation intelligence) [standard/active, new, lookback 26 h, bridge, rel C]
url https://previdian.com/CVE-2026-21589 · recipe `sitemap https://previdian.com/ --prefix https://previdian.com/CVE-`
probe: new, 2 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  CVE-2026-140097 Vitejs vite, vite-plus · CISA 2026-12-11 Recorded 1 day before CISA KEV <https://previdian.com/CVE-2026-140097>
  -  View CVE-2024-47823 <https://previdian.com/CVE-2024-47823>
notes …(platform review, v4.96): health_cmd set so the planner probes this record mechanically, tested live: the homepage's recent per-CVE pages read as an undated sitemap (its sitemap-kevs.xml answers 403).

## stepsecurity-blog — StepSecurity [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.stepsecurity.io/blog · feed https://www.stepsecurity.io/blog/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-12 Secure Registry Now Supports the Terraform Registry: Protect Your Infrastructure from Compromised Providers and Modules <https://www.stepsecurity.io/blog/secure-registry-now-supports-the-terraform-registry-protect-your-infrastructure-from-compromised-providers-and-modules>
notes …st 2026-10-28); use it instead of the dateless Webflow listing. | 2026-11-23 run (2026-11-23T0355Z-intel): feed pubDates are batch timestamps; judge an item date from the extracted page, not the feed.

## iverify-blog — iVerify (mobile threat research) [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.iverify.com/blog · feed https://rss.iverify.com/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-11 Above the Fold: iOS Exploit Kits Hide in the Front Pages of Global News Sites <https://www.iverify.com/blog/ios-exploit-kits-global-news-sites>
notes …record every fire instead of waiting for rotation (50 dated items, newest 2026-11-23). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## todyl — Todyl MXDR (threat intelligence blog) [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.todyl.com/blog · feed https://www.todyl.com/blog/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-11 NemesIIS and ARTEX: AI-Speed Attacks on IIS and What MSPs Should Do Now | Todyl <https://www.todyl.com/blog/nemesiis-and-artex-ai-speed-attacks-on-iis-and-what-msps-should-do-now> [covered? artex → 2026-10-30/vapor-panda-artex-agentic-campaign-foreign-ministries; artex → 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse]
notes …record every fire instead of waiting for rotation (60 dated items, newest 2026-11-30). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## forescout-research — Forescout Research, Vedere Labs [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.forescout.com/blog/ · feed https://www.forescout.com/feed
probe: new, 1 unseen in-window item(s)
  - 2026-12-11 Prepare for PQC, Architect for Crypto Agility <https://www.forescout.com/blog/prepare-for-pqc-architect-for-crypto-agility/>
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-12-01). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## imperva-threat-research — Imperva Threat Research (Red Team validation write-ups) [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.imperva.com/blog/ · feed https://www.imperva.com/blog/feed
probe: new, 2 unseen in-window item(s)
  - 2026-12-11 Imperva Protects Against CVE-2026-130807: Apache HTTP Server Vulnerability <https://www.imperva.com/blog/imperva-protects-against-cve-2026-130807-apache-http-server-vulnerability/>
  - 2026-12-11 Imperva Protects Against CVE-2026-105519: Microsoft IIS Zero-Day Vulnerability <https://www.imperva.com/blog/imperva-protects-against-cve-2026-105519-microsoft-iis-zero-day-vulnerability/> [covered? CVE-2026-105519 → 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw]
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-12-01). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## semperis-research — Semperis (research blog) [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.semperis.com/blog/ · recipe `sitemap https://www.semperis.com/post-sitemap.xml --prefix https://www.semperis.com/blog/`
probe: new, 2 unseen in-window item(s) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-11 aligning identity resilience with five eyes active directory guidance <https://www.semperis.com/blog/aligning-identity-resilience-with-five-eyes-active-directory-guidance/>
  - 2026-12-11 introducing migrator for ad move active directory with confidence <https://www.semperis.com/blog/introducing-migrator-for-ad-move-active-directory-with-confidence/> [listed before: its lastmod moved, not a new post]
notes …h post with `extract`. | 2026-12-02 (platform review, v4.40): health_cmd is a sitemap scoped to the publication path, so plan_sweep probes this feedless source and source_health reads the same listing

## datadog-security-labs — Datadog Security Labs [standard/active, new, lookback 26 h, rss, rel B]
url https://securitylabs.datadoghq.com/ · feed https://securitylabs.datadoghq.com/rss/feed.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-11 NemesIIS (CVE-2026-142748): Remote code execution in IIS <https://securitylabs.datadoghq.com/articles/nemesiis-exploitation-and-detection/> [covered? CVE-2026-142748 → 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net]
notes …ntity research gap in the slices. Candidate: promote to active after 3 contributing runs. | 2026-11-10 (v4.24 run): promoted candidate to active after 3 contributing runs (state digest promotion_due).

## gitguardian — GitGuardian (blog) [standard/candidate, new, lookback 26 h, rss, rel B]
url https://blog.gitguardian.com/ · feed https://blog.gitguardian.com/rss/
probe: new, 1 unseen in-window item(s)
  - 2026-12-11 How Security Teams Are Getting Hours Back With the GitGuardian MCP Server <https://blog.gitguardian.com/get-hours-back-gitguardian-mcp/>
notes …covered the publisher). Feed `feed https://blog.gitguardian.com/rss/` reads directly with dated items; most posts are product content, so judge each item. Candidate: promote after 3 contributing runs.

## blackpoint-cyber — Blackpoint Cyber (Adversary Pursuit Group) [standard/active, new, lookback 26 h, bridge, rel B]
url https://blackpointcyber.com/blog/ · recipe `sitemap https://blackpointcyber.com/bp_resources-sitemap.xml --prefix https://blackpointcyber.com/blog/`
probe: new, 1 unseen in-window item(s) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-11 cve sitrep november 2026 <https://blackpointcyber.com/blog/cve-sitrep-november-2026/>
notes …so the planner probes the lastmod dates of /blog/ URLs and skips the record when nothing changed in its lookback (1325Z retro R2). Titles are slugs and lastmod is a change date, never a citation date.

## arctic-wolf-labs — Arctic Wolf Labs (adversary research blog and wolf-tools pack_alerts on GitHub) [standard/active, new, lookback 26 h, rss, rel B]
url https://arcticwolf.com/resources/blog/ · feed https://arcticwolf.com/resources/blog/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-11 A Panel Isn’t a Promise. Why an Incident Response Retainer Matters Now <https://arcticwolf.com/resources/blog/why-an-incident-response-retainer-matters-now/>
notes …ts are product marketing and pack_alerts alerts appear only on GitHub, so judge each item. | 2026-11-16 (intel): promoted to active: the digest counts published entries from 5 distinct runs citing it.

## ohey-ca — Ohey (ohey.ca web threat research) [standard/candidate, new, lookback 26 h, rss, rel B]
url https://ohey.ca/research/ · feed https://ohey.ca/research/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-11 Globalso breach drives 5,918-host iOS exploit campaign <https://ohey.ca/research/globalso-zmli-ios-exploit-breach/>
notes …security research; content_scope set to general-news so the check still demands a readable, dated, current body (the health_cmd set earlier in this fire was never used for rss records and is removed).

## unit42-timely-threat-intel — Palo Alto Networks Unit 42 timely threat intel (GitHub) [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel · feed https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commits/main.atom
probe: new, 7 unseen in-window item(s)
  - 2026-12-12 Update 2026-12-11-TonRAT-campaign.txt <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/8d7f5d721953b8848d876b7eab8b2bf5ad5e44c8>
  - 2026-12-11 Update 2026-12-11-Malware-from-ZIP-archives-impersonating-cracked-sof… <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/f0aaf1da93402f877c9bb580cdb3aad720cdb61b>
  - 2026-12-11 Update 2026-12-11-TonRAT-campaign.txt <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/812df1dfe0cd39e2a0ce9c2982cfe45e642c1b58>
  - 2026-12-11 Add files via upload <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/5f7ed55007a18d7ac08ab69545f70e7b3ad9ff2a>
  - 2026-12-11 Update 2026-12-11-Malware-from-ZIP-archives-impersonating-cracked-sof… <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/6045b212475efaaa19f1ee7ff6e620a8d3184d81>
  - 2026-12-11 Add files via upload <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/854a8d46973f7dc852cb7d3a53e476af76a60b71>
  - 2026-12-11 Add files via upload <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/7c7f13d58ee83a5050b8761a2e6b699ce2aa3a48>
notes …55Z-intel). Promotion now counts only the source's own account, raw.githubusercontent.com included (content_model.cites_source), so one more contributing run promotes it. Candidates stay in the sweep.

## ahnlab-asec — AhnLab ASEC [standard/active, rotation, lookback 26 h, bridge, rel B]
url https://asec.ahnlab.com/en/ · feed https://asec.ahnlab.com/en/feed/
probe: failed — feed unreadable via both transports: direct=(upstream HTTP 403); jina=(reader proxy failed: key …d_WRtz: balance exhausted (HTTP 402); key …3M7yQg: balance exhausted (HTTP 40)
  the host refuses or stalls this container: read the listing with `fetch_source.py extract <url>` once, and where that fails too, with `WebFetch` (the reader outside the container, outbound-links template)
notes …fetch -> rss: its feed reads directly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled. | 2026-12-03 (platform review, v4.64): fetch_method bridge, not rss: the feed reads only through the reader, while extract reads the listing and the posts directly.

## f6-press-releases — F6 press releases (Russian incident-response vendor) [standard/candidate, rotation, lookback 26 h, bridge, rel B]
url https://www.f6.ru/media-center/press-releases/
notes …2026-11-21 added as a candidate: Original incident-response report of the first exploitation of Cisco Expressway CVE-2026-76466 (2026-11-18) with a log marker and stop-gap, which S1 and S3 both reached only through relays until `extract` read it. Russian; translate. | 2026-12-06 `extract https://www.f6.ru/media-center/press-releases/` (jina) lists Russian-dated releases inline.

## kela-cyber — KELA Cybercrime Threat Intelligence [standard/active, rotation, lookback 26 h, bridge, rel B]
url https://www.kelacyber.com/blog/ · recipe `sitemap https://www.kelacyber.com/resources/academy/sitemaps/sitemap-blog.xml --prefix https://www.kelacyber.com/blog/`
probe: failed — upstream HTTP 404
notes …): the sitemap lastmod is a site-wide re-save, not a post date; the dated listing is extract https://www.kelacyber.com/blog/. | 2026-12-03 (platform review, v4.64): fetch_method webfetch -> bridge: the health check reads it inside the container (extract+direct), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## mozilla-ca-compliance-bugzilla — Mozilla CA Certificate Compliance (Bugzilla) [standard/candidate, rotation, lookback 26 h, bridge, rel A]
url https://bugzilla.mozilla.org/rest/bug?product=CA%20Program&component=CA%20Certificate%20Compliance&order=changeddate%20DESC&limit=10&include_fields=id,summary,last_change_time,status
notes …A incident titles) with no security vocabulary the health check recognises; the recipe itself reads (it fed the eMudhra update). Not a dead source. | 2026-11-13 (2026-11-13T0256Z-intel): content_scope general-news: the REST rows are CA incident titles (PKI vocabulary, not the generic security terms the relevance floor counts); the recipe reads dated rows, relevance is judged by the research sweep.

## nict-cynex-lettice — NICT CYNEX (LETTICE threat-intelligence analysis team) [standard/candidate, rotation, lookback 26 h, bridge, rel A]
url https://cynex.nict.go.jp/library/
notes …(2026-11-01T1312Z-audit): G3 recipe: `extract` and WebFetch return a JS shell; only `jina https://cynex.nict.go.jp/library/` returns the dated item list, so this source spends reader credit. | 2026-11-16 (intel): `python3 tools/fetch_source.py url https://cynex.nict.go.jp/js/data/library-results.json --direct` returns the full dated item list without reader credit; newest item then was 2026-10-13.

## spycloud-labs — SpyCloud Labs (spycloud.com blog) [standard/candidate, rotation, lookback 26 h, bridge, rel B]
url https://spycloud.com/blog/
notes …sis of exposed ARTEX operator servers (the only technical record of the US Agriculture Department intrusion chain). No feed: the listing page reads with extract (about 67 kB, items without dates), so drill each post and take its date from the post. Fits infostealer, stolen-token and AI-driven intrusion research. | 2026-12-10 fetch_method bridge: read with fetch_source.py extract on the listing URL

## symantec-security-com — Symantec / Broadcom (Threat Hunter Team) [standard/active, rotation, lookback 26 h, bridge, rel B]
url https://www.security.com/threat-intelligence · feed https://www.security.com/rss/v1/blogs/rss.xml
probe: failed — feed unreadable via both transports: direct=(upstream HTTP 502); jina=(reader proxy failed: key …mBLzW1: balance exhausted (HTTP 402); anonymous free tier: inval)
notes ….com/rss/v1/blogs/rss.xml/221` returns dated items; the listing page is a Next.js shell. | 2026-12-02 2026-12-02 (platform review, v4.40): rss_url set from feed autodiscovery, so the probe reads this record every fire instead of waiting for rotation (10 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## trellix — Trellix Blogs [standard/active, rotation, lookback 26 h, webfetch, rel B, health webfetch-only: read it with `WebFetch`]
url https://www.trellix.com/blogs/
notes …ate. | 2026-12-06 platform review: fetch_method bridge to webfetch. Direct reads time out from the container (2026-12-03, 2026-12-05) and extract reads the listing only through the reader, so every health sweep filed a needs-content-fix repair order for a known wall. WebFetch reads outside the container, the health check now reports the record as webfetch-only, and extract stays worth a try first.

## Active-threat press watch (run by the planner: Google News US edition, en, the window only)
English headlines naming the actors, campaigns, malware and tools the window's threat, incident and research entries carry most (searched: ARTEX, CyberAv3ngers, Coruna, DarkSword, Shahid Kaveh, PLUME CASTLE, FLASHHILL, COLDSTART, Cairn, Akira). Each is a candidate development on a covered story: drill a line only for what its entry lacks (a new victim or victim class, a new vector, CVE or capability, an authority statement or attribution), claim it first and pivot to the primary (the authority, the lab, the victim). A line that names a government or critical-infrastructure victim gets a ledger note with its disposition.
43 article(s) an earlier fire's agents already saw are left out.
2026-12-12 02:06Z | Security Affairs | securityaffairs.com | PLUME CASTLE SharePoint flaw [covered? plume castle → 2026-12-11/plume-castle-flashhill-bootkit-on-netscaler-and-coldstart]
2026-12-12 01:09Z | Breitbart | breitbart.com | Report: Chinese State Hackers Use ‘Artex’ AI Tool to Target 300 Organizations Worldwide → https://www.breitbart.com/tech/2026/12/11/report-chinese-state-hackers-use-artex-ai-tool-to-target-300-organizations-worldwide/ [covered? artex → 2026-10-30/vapor-panda-artex-agentic-campaign-foreign-ministries; artex → 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse]
2026-12-11 22:48Z | SC Media | scworld.com | Plume Castle cyberespionage group exploits sharepoint zero-day and netscaler firewalls [covered? plume castle → 2026-12-11/plume-castle-flashhill-bootkit-on-netscaler-and-coldstart]
2026-12-11 19:35Z | Hackread | hackread.com | Google: China-Linked PLUME CASTLE Hackers Deploy Update-Resistant Malware → https://hackread.com/google-china-plume-castle-hackers-update-malware/ [covered? plume castle → 2026-12-11/plume-castle-flashhill-bootkit-on-netscaler-and-coldstart]
2026-12-11 18:12Z | Sophos | sophos.com | ARTEX AI Cyberattacks: How Sophos MDR Responds [covered? artex → 2026-10-30/vapor-panda-artex-agentic-campaign-foreign-ministries; artex → 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse]
2026-12-11 13:13Z | CyberSecurityNews | cybersecuritynews.com | CrowdStrike Warns Chinese Hackers Are Using ARTEX AI to Target 290 Organizations → https://cybersecuritynews.com/artex-ai/ [covered? artex → 2026-10-30/vapor-panda-artex-agentic-campaign-foreign-ministries; artex → 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse]
2026-12-11 12:12Z | Howl.Link | t.co | Google Details Plume Castle Espionage Campaign Using SharePoint Zero-Day and Persistent Bootkit [covered? plume castle → 2026-12-11/plume-castle-flashhill-bootkit-on-netscaler-and-coldstart]
2026-12-11 10:23Z | SecNews.gr | secnews.gr | PLUME CASTLE: Zero-day CVE-2026-56164 and Bootkit on NetScaler → https://www.secnews.gr/758159/plume-castle-sharepoint-netscaler-bootkit/ [covered? CVE-2026-56164 → 2026-12-11/plume-castle-flashhill-bootkit-on-netscaler-and-coldstart]
2026-12-11 09:57Z | CyberSecurityNews | cybersecuritynews.com | Hackers Infect Citrix NetScaler Devices With FLASHHILL Bootkit That Survives Reboots and Security Updates → https://cybersecuritynews.com/hackers-infect-citrix-netscaler-devices/ [covered? flashhill → 2026-12-11/plume-castle-flashhill-bootkit-on-netscaler-and-coldstart]
2026-12-11 09:00Z | Howl.Link | t.co | Mandiant Details PLUME CASTLE’s FLASHHILL Bootkit and COLDSTART Espionage Framework [covered? plume castle → 2026-12-11/plume-castle-flashhill-bootkit-on-netscaler-and-coldstart]
2026-12-11 06:40Z | GBHackers News | gbhackers.com | VAPOR PANDA Uses ARTEX AI to Automate Exploits, Steal Credentials, and Deploy Backdoors → https://gbhackers.com/vapor-panda-cyberattacks/ [covered? vapor panda → 2026-10-30/vapor-panda-artex-agentic-campaign-foreign-ministries; artex → 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse]
2026-12-11 06:37Z | Cyber Press | cyberpress.org | Chinese Hackers Unleash ARTEX AI Against 290 Organizations in Nearly 60 Countries → https://cyberpress.org/chinese-hackers-deploy-artex/ [covered? artex → 2026-10-30/vapor-panda-artex-agentic-campaign-foreign-ministries; artex → 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse]
2026-12-11 06:23Z | Cyber Press | cyberpress.org | Google Warns China-Linked Hackers Use FLASHHILL and COLDSTART Malware to Steal Data and Maintain Hidden Access → https://cyberpress.org/google-exposes-china-linked-malware/ [covered? flashhill → 2026-12-11/plume-castle-flashhill-bootkit-on-netscaler-and-coldstart]
2026-12-11 04:26Z | Howl.Link | t.co | CrowdStrike Details VAPOR PANDA’s Expanding ARTEX Campaign Across 290 Organizations [covered? vapor panda → 2026-10-30/vapor-panda-artex-agentic-campaign-foreign-ministries; artex → 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse]
2026-12-11 04:16Z | Howl.Link | t.co | ARTEX vs. Strix vs. PentAGI: Testing the AI Attackers Side by Side [covered? pentagi → 2026-11-29/csirt-italia-ai-agent-bulletin-deepseek-harness-pentagi; artex → 2026-10-30/vapor-panda-artex-agentic-campaign-foreign-ministries]

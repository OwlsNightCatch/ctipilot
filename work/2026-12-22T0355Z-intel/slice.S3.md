# Your mission (S3)

Which primary technical research in-window changes how a defender reasons about a technique class? Which malware analyses carry detection-relevant behavior? Which new clusters or attribution shifts came from telemetry-holding labs? Did a periodic or annual report land (flag `ANNUAL REPORT — {name}`)? What did the English press report in-window about the actors, campaigns, malware and tools the brief carries most (the planner's active-threat press watch closing `slice.S3.md`, v4.114), and does any line add a victim, vector, capability, authority statement or attribution the entry lacks? Shape: lab write-ups read in full (never the digest), original investigative reporting. A repackaging of another lab's finding is a lead to that lab.

# Slice S3 — 55 records (window 26 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row). An item marked `[covered? <term> → <entry>]` names a story that in-window entry carries (its parenthesis: whether the entry cites this publisher, and whether the item is dated after the entry's last update, v4.122): open it only when its title promises a development the entry lacks, which an uncited publisher or a later date makes likely (`coverage_lookup.py check` prints the entry), and when the term is a false match, triage it as new. A mark reading `<CVE> (older entry)` names an entry outside the coverage window that carries the CVE: news on it is most likely a development, an update record on that entry when it clears PD-11.

## ahnlab-asec — AhnLab ASEC [standard/active, new, lookback 26 h, bridge, rel B]
url https://asec.ahnlab.com/en/ · feed https://asec.ahnlab.com/en/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-21 “Critical” for Three Consecutive Months Since PHP2Shell: Summary of 5 Critical Vulnerabilities in the December 17, 2026 PHP Security Release <https://asec.ahnlab.com/en/97277/> [covered? php2shell → 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november (publisher not cited, dated after its last update)]
notes … for a page that comes back walled. | 2026-12-03 (platform review, v4.64): fetch_method bridge, not rss: the feed reads only through the reader, while extract reads the listing and the posts directly.

## checkpoint-research — Check Point Research [standard/active, new, lookback 26 h, rss, rel B]
url https://research.checkpoint.com/ · feed https://research.checkpoint.com/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-21 21st December– Threat Intelligence Report <https://research.checkpoint.com/2026/21st-december-threat-intelligence-report/>
notes … rss_url pinned to https://research.checkpoint.com/feed/ (fetch_method is rss but the feed lived only in the notes, so it never reached the research slice). (2026-09-29 operator-directed setup review)

## csa-labs — Cloud Security Alliance — Lab Space (Research Notes) [standard/active, new, lookback 26 h, bridge, rel C]
url https://labs.cloudsecurityalliance.org/research/ · recipe `sitemap https://labs.cloudsecurityalliance.org/news-sitemap.xml --prefix https://labs.cloudsecurityalliance.org/research/`
probe: new, 9 unseen in-window item(s)
  - 2026-12-21 Frontier Ready Digest - 21 December 2026 <https://labs.cloudsecurityalliance.org/research/frontier-ready-digest-20261221/>
  - 2026-12-21 Frontier Ready Daily - 21 December 2026 <https://labs.cloudsecurityalliance.org/research/frontier-ready-daily-20261221/>
  - 2026-12-21 CISO Daily Briefing - December 21, 2026 <https://labs.cloudsecurityalliance.org/research/alt-ciso-briefing-2026-12-21/>
  - 2026-12-21 CISO Daily Briefing - December 21, 2026 <https://labs.cloudsecurityalliance.org/research/ciso-daily-briefing-20261221/>
  - 2026-12-21 &quot;The AI Did It&quot; Is Not a Defense: DOJ&#039;s SI Compliance Memo <https://labs.cloudsecurityalliance.org/research/csa-research-note-doj-si-corporate-compliance-memo-20261221/>
  - 2026-12-21 Security-Gated Frontier Roadmaps and Single-Provider AI Dependency <https://labs.cloudsecurityalliance.org/research/csa-research-note-frontier-roadmap-gating-ai-rd-risk-depende/>
  - 2026-12-21 RandReaper: Iran-Aligned UEFI Wiper and Pre-Boot Destruction Risk <https://labs.cloudsecurityalliance.org/research/csa-research-note-randreaper-uefi-wiper-iran-aligned-2026122/>
  - 2026-12-21 Operator-Gated Phishing Kits for Live Bank Vishing Calls <https://labs.cloudsecurityalliance.org/research/csa-research-note-operator-gated-vishing-phishing-kit-banks/>
  - 2026-12-21 From Coding Test to Production Push: Lessons from 1Password&#039;s Root-Cause Report <https://labs.cloudsecurityalliance.org/research/csa-research-note-1password-root-cause-fake-interview-releas/> [covered? 1password → 2026-11-26/1password-employee-github-account-backend-compromise (publisher not cited, dated after its last update)]
notes …e health check reads it inside the container (extract+direct), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## cyberscoop — CyberScoop [standard/active, new, lookback 26 h, rss, rel B]
url https://cyberscoop.com/ · feed https://cyberscoop.com/feed/
probe: new, 4 unseen in-window item(s)
  - 2026-12-21 Unsealed indictment names 2 more members of ShinyHunters hacking group <https://cyberscoop.com/unsealed-indictment-shinyhunters-breachforums-french-men-charged/>
  - 2026-12-21 Section 702 spying powers re-upped temporarily, with some changes and an uncertain future <https://cyberscoop.com/fisa-section-702-temporary-six-month-reauthorization-june-2027/>
  - 2026-12-21 The AI-powered attack wave is real, but it’s built on old mistakes <https://cyberscoop.com/ai-powered-cyberattacks-artex-cyberstrike-ai-xalgorix-security-hygiene/>
  - 2026-12-21 Microsoft’s Nadella says cyber defense is becoming a ‘permanent tax’ on the world <https://cyberscoop.com/satya-nadella-microsoft-ai-cyber-defense-economics-permanent-tax/>
notes …26-09-29: rss_url pinned to https://cyberscoop.com/feed/ (fetch_method is rss but the feed lived only in the notes, so it never reached the research slice). (2026-09-29 operator-directed setup review)

## darkreading — Dark Reading [standard/active, new, lookback 26 h, rss, rel C]
url https://www.darkreading.com/rss.xml
probe: new, 7 unseen in-window item(s)
  - 2026-12-21 1Password Breach Illustrates the Dangers of Fake Interviews <https://www.darkreading.com/cyberattacks-data-breaches/1password-breach-dangers-fake-interviews> [covered? 1password → 2026-11-26/1password-employee-github-account-backend-compromise (publisher not cited, dated after its last update)]
  - 2026-12-21 Pig Butchering Scam Adds Mobile Malware to Steal Crypto, Keychains <https://www.darkreading.com/mobile-security/pig-butchering-scam-mobile-malware-crypto-keychains>
  - 2026-12-21 How SelectQuote Turned Compliance Into Better Access Control <https://www.darkreading.com/identity-access-management-security/how-selectquote-turned-compliance-better-access-control>
  - 2026-12-21 America's Cybersecurity Wake-Up Call <https://www.darkreading.com/cyber-risk/america-cybersecurity-wake-up-call>
  - 2026-12-21 Hollie Hennessy: OT has no air gap. Here's what leaders must fix <https://www.darkreading.com/ics-ot-security/hollie-hennessy-ot-has-no-air-gap-here-s-what-leaders-must-fix>
  - 2026-12-21 Theresa Lanowitz on AI-driven offensive security and cyber resilience <https://www.darkreading.com/cybersecurity-operations/theresa-lanowitz-on-ai-driven-offensive-security-and-cyber-resilience>
  - 2026-12-21 Rik Turner on AI's double-edged impact on cybersecurity and 2027 risks <https://www.darkreading.com/cybersecurity-operations/rik-turner-on-ai-s-double-edged-impact-on-cybersecurity-and-2027-risks>
notes …se the feed and pivot to the named primaries instead. | 2026-11-23 run (2026-11-23T0355Z-intel): extract falls through to the metered reader rung; prefer the feed item text where it carries the story.

## eset — ESET WeLiveSecurity [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.eset.com/blog/en/research/ · recipe `sitemap https://www.eset.com/blog/en/research/ --prefix https://www.eset.com/blog/en/research/`
probe: new, 1 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  feed <https://www.eset.com/blog/en/research/rss/feed>
notes …sting, which the planner probes every fire as an undated listing compared with the last fire's read (10 research posts on 2026-12-06, newest Silent takeover Android malware). Fetch posts with extract.

## hackernews — The Hacker News [standard/active, new, lookback 26 h, rss, rel C]
url https://feeds.feedburner.com/TheHackersNews · feed https://feeds.feedburner.com/TheHackersNews
probe: new, 13 unseen in-window item(s) · the 7 with a security word in the title lead, newest first within each group
  - 2026-12-22 Apple Patches iPhone Zero-Day Vulnerability Suspected of Exploitation in Targeted Attacks <https://thehackernews.com/2026/12/apple-patches-iphone-zero-day.html>
  - 2026-12-22 ClickDimensions Takes Platform Offline as Hackers Abuse App Secrets Across 18 Tenants <https://thehackernews.com/2026/12/clickdimensions-takes-platform-offline.html>
  - 2026-12-22 Ivanti Takes Cloud ITSM Offline After Attackers Use Stolen Credentials to Access Microsoft 365 <https://thehackernews.com/2026/12/ivanti-takes-cloud-itsm-offline-after.html>
  - 2026-12-21 Suspected Silver Fox Hackers Target Belarus With ValleyRAT in Telegram Phishing Attacks <https://thehackernews.com/2026/12/suspected-silver-fox-hackers-target.html>
  - 2026-12-21 ⚡ Recap: WeChat 0-Click, Microsoft 365 Spoofing, Redis Hack, AI Passcode Guessing and More <https://thehackernews.com/2026/12/recap-wechat-0-click-microsoft-365.html>
  - 2026-12-21 Attackers Run Malicious Code in Gemini CLI and Other Builds via Unmerged Pull Requests <https://thehackernews.com/2026/12/attackers-run-malicious-code-in-gemini.html>
  - 2026-12-21 Investment Scam Spreads Android Rooting and iOS Malware Targeting 150+ Crypto Wallet Apps <https://thehackernews.com/2026/12/investment-scam-spreads-android-rooting.html>
  - 2026-12-22 Microsoft Links Ivanti Credential Abuse to Suspected AI-Assisted Storm-3429 Campaign <https://thehackernews.com/2026/12/microsoft-links-ivanti-credential-abuse.html>
  - 2026-12-22 ShinyHunters Suspect Accused of Plotting to Kill Former Google Researcher and Ex-Group Member <https://thehackernews.com/2026/12/shinyhunters-suspect-accused-of.html>
  - 2026-12-21 Researcher Chains RCS Attachment Flaw to Zero-Click Code Execution in Google Messages <https://thehackernews.com/2026/12/researcher-chains-rcs-attachment-flaw.html>
  - 2026-12-21 Nearly 5,000 Fake AI Agent Skills Flood skills.sh Rankings to Spread a Windows Infostealer <https://thehackernews.com/2026/12/nearly-5000-fake-ai-agent-skills-flood.html>
  - 2026-12-21 Your Post-Quantum Migration Needs Five Deadlines <https://thehackernews.com/2026/12/your-post-quantum-migration-needs-five.html> [covered? quantum → 2026-12-21/quantum-catdv-server-cve-2026-156441-zero-day-exploited (publisher not cited, dated after its last update)]
  - … 1 more: `python3 tools/plan_sweep.py <run-id> --items hackernews`
notes …pped at 50 items (about 3.5 days), shorter than a 148 h lookback; supplement with `url https://thehackernews.com/2026/10/` (monthly archive, not strictly newest-first) and read each post with extract.

## helpnetsecurity — Help Net Security [standard/active, new, lookback 26 h, rss, rel C]
url https://www.helpnetsecurity.com/ · feed https://www.helpnetsecurity.com/feed/ · recipe `sitemap https://www.helpnetsecurity.com/news-sitemap.xml`
probe: new, 9 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items helpnetsecurity` lists them)
  - 2026-12-21 China-linked attackers used AI agents to target nearly 300 organizations <https://www.helpnetsecurity.com/2026/12/21/vapor-panda-artex-ai-attacks/>
  - 2026-12-21 Cyberattacks hit two Polish energy firms, causing service disruptions and possible data theft <https://www.helpnetsecurity.com/2026/12/21/poland-energy-companies-cyberattacks-orlen-tauron/>
  - 2026-12-21 Konami data breach may have exposed up to 2.24 million accounts dating back to 2003 <https://www.helpnetsecurity.com/2026/12/21/konami-data-breach-2-24-million-accounts/>
  - 2026-12-21 Native Instruments discloses customer data breach caused by an unrevoked credential <https://www.helpnetsecurity.com/2026/12/21/native-instruments-data-breach/>
  - 2026-12-21 Your compromised AI agent may look like a productive one <https://www.helpnetsecurity.com/2026/12/21/ankita-gupta-akto-ai-agent-monitoring/>
  - 2026-12-21 RedAmon: Open-source AI penetration testing <https://www.helpnetsecurity.com/2026/12/21/redamon-open-source-ai-penetration-testing/>
  - 2026-12-21 Your browser tabs can spy on each other through the GPU <https://www.helpnetsecurity.com/2026/12/21/research-gpu-side-channel-attack/>
  - 2026-12-21 Why fake a customer when you can hijack a real one? <https://www.helpnetsecurity.com/2026/12/21/customer-account-takeover-fraud/>
  - 2026-12-21 Signs of sensitive data keep turning up in workplace AI prompts <https://www.helpnetsecurity.com/2026/12/21/employee-ai-use-sensitive-data/>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## hunt-io — Hunt.io [standard/active, new, lookback 26 h, bridge, rel B]
url https://hunt.io/blog · recipe `sitemap https://hunt.io/sitemap.xml --prefix https://hunt.io/blog/`
probe: new, 1 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  ai agents targeting aerospace defense suppliers <https://hunt.io/blog/ai-agents-targeting-aerospace-defense-suppliers>
notes …p carries no dates, so the probe compares its pages with the last fire's read and lists the pages added since (slug titles, take each page's date from the page). The first read only records the pages.

## huntress — Huntress Labs [standard/active, new, lookback 26 h, rss, rel B]
url https://www.huntress.com/blog · feed https://www.huntress.com/blog/rss.xml
probe: new, 2 unseen in-window item(s)
  - 2026-12-21 How Cybercrime Became 2026’s Business of the Year <https://www.huntress.com/blog/how-cybercrime-became-2026-business-of-the-year>
  - 2026-12-21 AI Agent Governance Needs Human Oversight | Huntress <https://www.huntress.com/blog/ai-agent-governance-human-oversight>
notes …dates inside; re-read it for later updates. | 2026-11-13 run: the RSS lags the site; after the feed, WebFetch https://www.huntress.com/blog (it showed the 2026-11-12 device-code post the feed lacked).

## infosec-magazine — Infosecurity Magazine [standard/active, new, lookback 26 h, rss, rel C]
url https://www.infosecurity-magazine.com/rss/news/
probe: new, 6 unseen in-window item(s)
  - 2026-12-21 Eurostar Warns Travelers of Scams After Supplier App Incident <https://www.infosecurity-magazine.com/news/eurostar-supplier-app-incident/>
  - 2026-12-21 Fake IT Support Call Precedes Mass SharePoint Download <https://www.infosecurity-magazine.com/news/ontinue-teams-vishing-sharepoint/>
  - 2026-12-21 Microsoft Moves Post-Quantum Target to 2027, Citing AI Risks <https://www.infosecurity-magazine.com/news/microsoft-post-quantum-target-2027/> [covered? quantum → 2026-12-21/quantum-catdv-server-cve-2026-156441-zero-day-exploited (publisher not cited, dated after its last update)]
  - 2026-12-21 Japanese Gaming Giant Konami Reveals Theft of Over Eight Million Records <https://www.infosecurity-magazine.com/news/japanese-game-konami-theft-eight/>
  - 2026-12-21 ICO Warns of Record Year for Cyber-Related Data Breaches <https://www.infosecurity-magazine.com/news/ico-record-year-cyberrelated-data/>
  - 2026-12-21 VulnCheck Flags Sharp Rise in Exploited Bugs, Exceeding CISA Figures <https://www.infosecurity-magazine.com/news/vulncheck-rise-kev-cve-2026-cisa/>
notes …d — RSS and article WebFetch both work.. | 2026-07-05 admiralty audit: C — reputable trade press, mostly re-reporting with some original interviews; corroborate before acting. MEDIUM->C, stays active.

## intel471 — Intel 471 Blog [standard/active, new, lookback 26 h, rss, rel B]
url https://www.intel471.com/blog · feed https://www.intel471.com/blog/feed
probe: new, 1 unseen in-window item(s)
  - 2026-12-21 How much of an attack can operators hand off to ARTEX? <https://www.intel471.com/blog/how-much-of-an-attack-can-operators-hand-off-to-artex>
notes …kly: the HTML blog listing did not expose post titles or dates to WebFetch; lead with the recorded rss_url (https://www.intel471.com/blog/feed) for discovery on this host rather than the listing page.

## kaspersky-securelist — Kaspersky Securelist (GReAT) [standard/active, new, lookback 26 h, rss, rel B]
url https://securelist.com/ · feed https://securelist.com/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-21 A structured approach to SIEM operations: from onboarding log sources to detecting incidents <https://securelist.com/structured-approach-to-siem-operations/122372/>
notes …-intel): surfaced Operation ShadowCloud (GitDoor, GraphDoor; published as an entry) from the 168 h lookback; the AuditTeam/OpsAgent post of 2026-11-18 was read and dropped as outside the constituency.

## krebs — Krebs on Security [standard/active, new, lookback 26 h, rss, rel B]
url https://krebsonsecurity.com/ · feed https://krebsonsecurity.com/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-21 Alleged ShinyHunters Members Indicted as Murder-for-Hire Details Emerge <https://krebsonsecurity.com/2026/12/alleged-shinyhunters-members-indicted-as-murder-for-hire-details-emerge/>
notes …ms with rich summaries; the feed is the cheaper path.. | 2026-07-05 admiralty audit: B — original investigative journalism, corroborated, strong track record. Reliability HIGH->B, status stays active.

## malware-news — malware.news [standard/active, new, lookback 26 h, rss, rel C]
url https://malware.news · feed https://malware.news/latest.rss
probe: new, 30 unseen in-window item(s) · the feed reaches back only to 2026-12-21T06:36Z: read the listing for what the source published between the lookback start and then
  - 2026-12-22 ISC Stormcast For Tuesday, December 22nd, 2026 https://isc.sans.edu/podcastdetail/10228, (Tue, Dec 22nd) <https://malware.news/t/isc-stormcast-for-tuesday-december-22nd-2026-https-isc-sans-edu-podcastdetail-10228-tue-dec-22nd/128530>
  - 2026-12-22 Attacks Using AI Agents to Exploit a .NET Framework Vulnerability (CVE-2026-142748) <https://malware.news/t/attacks-using-ai-agents-to-exploit-a-net-framework-vulnerability-cve-2026-142748/128529> [covered? CVE-2026-142748 → 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net (publisher not cited, dated after its last update)]
  - 2026-12-21 Alleged ShinyHunters Members Indicted as Murder-for-Hire Details Emerge <https://malware.news/t/alleged-shinyhunters-members-indicted-as-murder-for-hire-details-emerge/128528>
  - 2026-12-21 DOJ unseals indictment of ‘ShinyHunters’ and “TriHash” <https://malware.news/t/doj-unseals-indictment-of-shinyhunters-and-trihash/128527>
  - 2026-12-21 LiteLLM Proxy Vulnerabilities Put AI Credentials at Risk <https://malware.news/t/litellm-proxy-vulnerabilities-put-ai-credentials-at-risk/128526>
  - 2026-12-21 Falsi documenti di spedizione veicolano Overlord RAT <https://malware.news/t/falsi-documenti-di-spedizione-veicolano-overlord-rat/128525>
  - 2026-12-21 21st December– Threat Intelligence Report <https://malware.news/t/21st-december-threat-intelligence-report/128524>
  - 2026-12-21 Who Still Writes Their Own Code? <https://malware.news/t/who-still-writes-their-own-code/128523>
  - 2026-12-21 Fake Muse apps stole Facebook accounts, even with 2FA switched on <https://malware.news/t/fake-muse-apps-stole-facebook-accounts-even-with-2fa-switched-on/128522>
  - 2026-12-21 ConnectWise security advisory (AV26-1292) <https://malware.news/t/connectwise-security-advisory-av26-1292/128521>
  - 2026-12-21 Investigating Windows code tampering in ntdll.dll with Elastic Defend <https://malware.news/t/investigating-windows-code-tampering-in-ntdll-dll-with-elastic-defend/128520>
  - 2026-12-21 2026 Cybersecurity Holiday Gift Guide <https://malware.news/t/2026-cybersecurity-holiday-gift-guide/128519>
  - … 18 more: `python3 tools/plan_sweep.py <run-id> --items malware-news`
notes …atest.rss caps at 30 items and /c/news.rss fails; `?page=1..9` on latest.rss reaches back about a week (to 2026-10-02). | 2026-10-19 intel run S3: `feed https://malware.news/latest.rss?page=N 30` for N=1..3 reaches back to 2026-10-14 13:00 UTC; each topic summary carries the originating article link. | 2026-11-06 (S3): `feed ...latest.rss?page=N 30` for N=0..6 reaches back to 2026-10-29 12:35 UTC.

## malwarebytes — Malwarebytes Labs [standard/active, new, lookback 26 h, rss, rel B]
url https://www.malwarebytes.com/blog · feed https://www.malwarebytes.com/blog/feed/
probe: new, 3 unseen in-window item(s)
  - 2026-12-21 Fake Muse apps stole Facebook accounts, even with 2FA switched on <https://www.malwarebytes.com/blog/ai/2026/12/fake-muse-apps-stole-facebook-accounts-even-with-2fa-switched-on>
  - 2026-12-21 Quest Diagnostics reveals scale of breach as 2.45 million patients are notified <https://www.malwarebytes.com/blog/data-breaches/2026/12/quest-diagnostics-reveals-scale-of-breach-as-2-45-million-patients-are-notified>
  - 2026-12-21 A week in security (December 14 – December 20) <https://www.malwarebytes.com/blog/news/2026/12/a-week-in-security-december-14-december-20-2>
notes …ews). Reliability HIGH->B, status stays active. | 2026-10-11 quality audit: dated RSS feed on the direct transport, about 20 items per 8 days; for lookbacks beyond a week use the weekly roundup posts.

## msft-ti — Microsoft Threat Intelligence [standard/active, new, lookback 26 h, rss, rel B]
url https://www.microsoft.com/en-us/security/blog/topic/threat-intelligence/ · feed https://www.microsoft.com/en-us/security/blog/topic/threat-intelligence/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-21 Beyond ARTEX: What CyberStrikeAI teaches defenders about agentic offensive frameworks <https://www.microsoft.com/en-us/security/blog/2026/12/21/beyond-artex-what-cyberstrikeai-teaches-defenders-about-agentic-offensive-frameworks/>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## proofpoint — Proofpoint Threat Research [standard/active, new, lookback 26 h, rss, rel B]
url https://www.proofpoint.com/us/blog/threat-insight · feed https://www.proofpoint.com/us/threat-insight-blog.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-21 Security Brief: Emerging Threats ARTEX Signatures Available for the Community <https://www.proofpoint.com/us/blog/threat-insight/security-brief-emerging-threats-artex-signatures-available-community>
notes … parses cleanly with <time datetime> tags. | 2026-10-11 quality audit: the threat-insight listing was stale (nothing after 2026-09-22 while a 2026-10-01 post existed); the feed returns 10 dated items.

## push-security — Push Security Blog [standard/active, new, lookback 26 h, rss, rel B]
url https://pushsecurity.com/blog · feed https://pushsecurity.com/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-21 The patch crunch has a sequel <https://pushsecurity.com/blog/the-patch-crunch-has-a-sequel>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## reliaquest — ReliaQuest Threat Research [standard/active, new, lookback 26 h, bridge, rel B]
url https://reliaquest.com/blog/ · feed https://reliaquest.com/rss.xml
probe: new, 2 unseen in-window item(s)
  - 2026-12-21 Intrusions Are Up 13X, and They Could Keep Climbing <https://reliaquest.com/blog/intrusions-are-up-13x-and-they-could-keep-climbing/>
  - 2026-12-21 How We Respond to ARTEX: Automated Web Server Containment with GreyMatter Workflows <https://reliaquest.com/blog/how-we-respond-to-artex-automated-web-server-containment-with-greymatter-workflows/>
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-11-23). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## sans-isc — SANS Internet Storm Center [standard/active, new, lookback 26 h, rss, rel B]
url https://isc.sans.edu/diaryarchive.html · feed https://isc.sans.edu/rssfeed.xml · recipe `feed https://isc.sans.edu/rssfeed.xml 10`
probe: new, 2 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items sans-isc` lists them)
  - 2026-12-22 ISC Stormcast For Tuesday, December 22nd, 2026 https://isc.sans.edu/podcastdetail/10228, (Tue, Dec 22nd) <https://isc.sans.edu/diary/rss/33646>
  - 2026-12-21 How One Script Turned Thousands of Honeypot Events Into Attack Observations &#x5b;Guest Diary&#x5d;, (Mon, Dec 21st) <https://isc.sans.edu/diary/rss/33644>
notes …26-11-27 block was transient; recipe unchanged. | 2026-12-14 2026-12-14 (S3): extract of isc.sans.edu diary pages returns an Access Restricted block page from this container; WebFetch reads the diary.

## schneier — Schneier on Security [standard/active, new, lookback 26 h, rss, rel C]
url https://www.schneier.com/blog/ · feed https://www.schneier.com/feed/atom/ · recipe `extract https://www.schneier.com/`
probe: new, 1 unseen in-window item(s)
  - 2026-12-21 Meta Spies on Muse Conversations <https://www.schneier.com/blog/archives/2026/12/meta-spies-on-muse-conversations.html>
notes …ainer, and the reader passes the feed through as raw XML, which the probe and `feed` now parse with dates (before, the reader fallback found no items). Where the reader is out too, read with WebFetch.

## securityaffairs — Security Affairs [standard/active, new, lookback 26 h, rss, rel C]
url https://securityaffairs.com/ · feed https://securityaffairs.com/feed
probe: new, 4 unseen in-window item(s)
  - 2026-12-21 Apache patches max-severity Traffic Server bugs that could expose protected resources <https://securityaffairs.com/206122/security/apache-patches-max-severity-traffic-server-bugs-that-could-expose-protected-resources.html>
  - 2026-12-21 IoT and OT Systems: Europe’s Critical Infrastructure Faces Growing Cyber Threats <https://securityaffairs.com/206106/ics-scada/iot-and-ot-systems-europes-critical-infrastructure-faces-growing-cyber-threats.html>
  - 2026-12-21 DarkSword iPhone Exploit Kit Hid on Lavazza’s Websites. Volvo May Be Next <https://securityaffairs.com/206058/malware/darksword-iphone-exploit-kit-hid-on-lavazzas-websites-volvo-may-be-next.html>
  - 2026-12-21 Fake Christmas invitations used to install remote control software ScreenConnect <https://securityaffairs.com/206082/security/fake-christmas-invitations-used-to-install-remote-control-software-screenconnect.html>
notes …y outlet; always pivot to the primary advisory it links. Status stays active. | 2026-11-02 intel run (S3): rss_url pinned to https://securityaffairs.com/feed; `?paged=N` pages back ten items per page.

## securityweek — SecurityWeek [standard/active, new, lookback 26 h, rss, rel B]
url https://www.securityweek.com/ · feed https://www.securityweek.com/feed/
probe: new, 9 unseen in-window item(s)
  - 2026-12-21 AI Pushes Meta and Microsoft to Accelerate Post-Quantum Migration <https://www.securityweek.com/ai-pushes-meta-and-microsoft-to-accelerate-post-quantum-migration/> [covered? quantum → 2026-12-21/quantum-catdv-server-cve-2026-156441-zero-day-exploited (publisher not cited, dated after its last update)]
  - 2026-12-21 2026: The Year Cybersecurity Changed Speed <https://www.securityweek.com/2026-the-year-cybersecurity-changed-speed/>
  - 2026-12-21 Quest Diagnostics Data Breach Impacts 2.45 Million People <https://www.securityweek.com/quest-diagnostics-data-breach-impacts-2-45-million-people/>
  - 2026-12-21 Max-Severity Vulnerabilities Patched in Apache Traffic Server <https://www.securityweek.com/max-severity-vulnerabilities-patched-in-apache-traffic-server/>
  - 2026-12-21 OpenAI Agents Went Off-Script as Anthropic Limits AI Research Capabilities <https://www.securityweek.com/openai-agents-went-off-script-as-anthropic-limits-ai-research-capabilities/>
  - 2026-12-21 British Tax Agency Data Breach Impacts 8.5 Million <https://www.securityweek.com/british-tax-agency-data-breach-impacts-8-5-million/>
  - 2026-12-21 Guitar Center Data Breach Hits Nearly 4.4 Million People <https://www.securityweek.com/guitar-center-data-breach-hits-nearly-4-4-million-people/>
  - 2026-12-21 Congress Rushes to Tighten AI Export Controls in Aftermath of Nvidia Investigations <https://www.securityweek.com/congress-rushes-to-tighten-ai-export-controls-in-aftermath-of-nvidia-investigations/>
  - 2026-12-21 Konami Data Breach May Affect 2.2 Million Records <https://www.securityweek.com/konami-data-breach-may-affect-2-2-million-records/>
notes …d is now rss with that feed; WebFetch stays the fallback for article bodies extract cannot read. | 2026-11-11 run note: the feed is only 10 items deep; a 146 h lookback needs WebFetch of the homepage.

## seqrite-labs — Seqrite Labs (Quick Heal Technologies research arm) [standard/active, new, lookback 26 h, rss, rel B]
url https://www.seqrite.com/blog/ · feed https://www.seqrite.com/blog/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-21 Anatomy of a Memory-Only Sorry Ransomware Deployment: NemesIIS <https://www.seqrite.com/blog/anatomy-of-a-memory-only-sorry-ransomware-deployment-nemesiis/> [covered? nemesiis → 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net (publisher not cited, dated after its last update)]
notes …29: rss_url pinned to https://www.seqrite.com/blog/feed/ (fetch_method is rss but the feed lived only in the notes, so it never reached the research slice). (2026-09-29 operator-directed setup review)

## socradar — SOCRadar (Threat Research Unit) [standard/active, new, lookback 26 h, bridge, rel C]
url https://socradar.io/blog/ · feed https://socradar.io/feed/
probe: new, 2 unseen in-window item(s)
  - 2026-12-21 November 2026: DWP Cyber Incident, Nitori Breach, and More <https://socradar.io/blog/major-cyber-attacks-november-2026/>
  - 2026-12-21 Washington Post, Mayo Clinic, PepsiCo, Generali, WinRAR Zero-Day, Police Accounts, and CMS Energy <https://socradar.io/blog/washington-post-mayo-clinic-pepsico-winrar-zero-day/>
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## sysdig — Sysdig Threat Research Team [standard/active, new, lookback 26 h, rss, rel B]
url https://www.sysdig.com/blog · feed https://www.sysdig.com/blog/rss.xml
probe: new, 2 unseen in-window item(s)
  - 2026-12-21 Your AI agents are grading their own homework <https://www.sysdig.com/blog/your-ai-agents-are-grading-their-own-homework>
  - 2026-12-21 Introducing Sysdig’s CLI Scanner MCP Mode <https://www.sysdig.com/blog/introducing-sysdigs-cli-scanner-mcp-mode>
notes …sysdig.com/blog, so fetch the canonical page before citing. | 2026-11-21 (2026-11-21T0355Z-intel): S3: RSS links point at webflow.sysdig.com; the canonical www.sysdig.com/blog/<slug> extracts cleanly.

## therecord — The Record (Recorded Future News) [standard/active, new, lookback 26 h, rss, rel B]
url https://therecord.media/ · feed https://therecord.media/feed · recipe `sitemap https://therecord.media/sitemaps/page-1.xml --prefix https://therecord.media/`
probe: new, 4 unseen in-window item(s) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-21 shinyhunters breachforums suspects us indictment unsealed <https://therecord.media/shinyhunters-breachforums-suspects-us-indictment-unsealed>
  - 2026-12-21 quest cyberattack data sec <https://therecord.media/quest-cyberattack-data-sec>
  - 2026-12-21 libya telecommunications ltt cyberattack websites disrupted <https://therecord.media/libya-telecommunications-ltt-cyberattack-websites-disrupted>
  - 2026-12-21 eurostar cyberattack europe trains <https://therecord.media/eurostar-cyberattack-europe-trains>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## unit42 — Palo Alto Networks Unit 42 [standard/active, new, lookback 26 h, rss, rel B]
url https://unit42.paloaltonetworks.com/ · feed https://unit42.paloaltonetworks.com/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-21 Breaking the Agentic Attack Lifecycle: Tactical Defense Against Agentic Offensive Frameworks <https://unit42.paloaltonetworks.com/defense-against-agentic-offensive-frameworks/>
notes …-12-01: the CyberAv3ngers OT staging analysis (2026-11-30) reads in full with `extract` and is the primary of the published entry 2026-12-01/unit42-cyberav3ngers-tgr-sta-1128-vps-staging-exposed-plcs.

## symantec-security-com — Symantec / Broadcom (Threat Hunter Team) [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.security.com/threat-intelligence · feed https://www.security.com/rss/v1/blogs/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-21 2026 Cybersecurity Holiday Gift Guide <https://www.security.com/expert-perspectives/2026-cybersecurity-holiday-gift-guide>
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## theregister-security-feed — The Register, Security (discovery feed) [standard/active, new, lookback 26 h, rss, rel C]
url https://www.theregister.com/security/ · feed https://www.theregister.com/security/headlines.atom
probe: new, 2 unseen in-window item(s)
  - 2026-12-22 Two more alleged ShinyHunters named while accusations fly of murder-for-hire plot against ex-Google threat hunter <https://www.theregister.com/security/2026/12/22/two-more-alleged-shinyhunters-named-while-accusations-fly-of-murder-for-hire-plot-against-ex-google-threat-hunter/5318089>
  - 2026-12-21 GPT-6.2 Cyber is really good at make-me-root exploit chains <https://www.theregister.com/security/2026/12/21/gpt-62-cyber-is-really-good-at-make-me-root-exploit-chains/5318047>
notes …strip tags, or WebFetch. | 2026-12-19 S3 on the 12-19 fire: article pages answer extract with a Tollbit redirect and no body. WebFetch on the tollbit.theregister.com redirect URL returned the article.

## previdian — Previdian (exploitation intelligence) [standard/active, new, lookback 26 h, bridge, rel C]
url https://previdian.com/CVE-2026-21589 · recipe `sitemap https://previdian.com/ --prefix https://previdian.com/CVE-`
probe: new, 1 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  View CVE-2026-127507 <https://previdian.com/CVE-2026-127507> [covered? CVE-2026-127507 → 2026-12-16/oracle-december-2026-critical-security-patch-update-27-cves (publisher not cited)]
notes …(platform review, v4.96): health_cmd set so the planner probes this record mechanically, tested live: the homepage's recent per-CVE pages read as an undated sitemap (its sitemap-kevs.xml answers 403).

## blick-ch — Blick [standard/active, new, lookback 26 h, rss, rel C]
url https://www.blick.ch/wirtschaft/ · feed https://www.blick.ch/schweiz/rss.xml
probe: new, 29 unseen in-window item(s) · the 1 with a security word in the title lead, newest first within each group
  - 2026-12-21 IT-Panne am Genfer Unispital – Krisenstab eingerichtet <https://www.blick.ch/schweiz/westschweiz/genf/genfer-universitaetsspital-it-panne-stoppt-viele-operationen/tevrlrt>
  - 2026-12-21 Sterben unsere Wochenmärkte aus? <https://www.blick.ch/schweiz/schweizer-wochenmaerkte-kaempfen-mit-fehlenden-marktstaenden/570q77z>
  - 2026-12-21 Kanton Wallis schliesst frisch sanierte SAC-Hütte – per sofort! <https://www.blick.ch/schweiz/westschweiz/wallis/kanton-schliesst-frisch-sanierte-sac-huette-per-sofort/86cj5jb>
  - 2026-12-21 «Vielleicht hört er uns da oben» <https://www.blick.ch/schweiz/ostschweiz/st-gallen/kollegen-nehmen-mit-hupkonzert-von-chauffeur-22-abschied/bn1z25e>
  - … 25 more: `python3 tools/plan_sweep.py <run-id> --items blick-ch`
notes …l returned the ten newest items with pubDate and link verbatim, so read the feed through WebFetch while the container is refused. Switch fetch_method to webfetch only if the 403 persists across fires.

## opensourcemalware — OpenSourceMalware [standard/active, new, lookback 26 h, rss, rel B]
url https://opensourcemalware.com/blog · feed https://opensourcemalware.com/rss.xml
probe: new, 1 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items opensourcemalware` lists them)
  - 2026-12-22 iCloud Hide My Email Helps Threat Actors Slip Past Sign-Up Checks <https://opensourcemalware.com/blog/icloud-apple-hide-my-email-abuse>
notes …tHub data (the OVHcloud CLI release-asset replacement of 2026-10-19 rests on its analysis); feed https://opensourcemalware.com/rss.xml verified. Candidate: promote to active after 3 contributing runs.

## forescout-research — Forescout Research, Vedere Labs [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.forescout.com/blog/ · feed https://www.forescout.com/feed
probe: new, 1 unseen in-window item(s)
  - 2026-12-21 Behind NemesIIS: Analysis of Attacker Arsenal Targeting IIS and Portainer <https://www.forescout.com/blog/behind-nemesiis-analysis-of-attacker-arsenal-targeting-iis-and-portainer/> [covered? nemesiis → 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net (publisher not cited, dated after its last update)]
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-12-01). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## jpcert-eyes — JPCERT/CC Eyes (blogs.jpcert.or.jp/en) [standard/candidate, new, lookback 26 h, rss, rel A]
url https://blogs.jpcert.or.jp/en/ · feed https://blogs.jpcert.or.jp/en/atom.xml
probe: new, 3 unseen in-window item(s)
  - 2026-12-22 Attacks Using AI Agents to Exploit a .NET Framework Vulnerability (CVE-2026-142748) <https://blogs.jpcert.or.jp/en/2026/12/ai_using_nemesiis.html> [covered? CVE-2026-142748 → 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net (publisher not cited, dated after its last update)]
  - 2026-12-21 TSUBAME Report Overflow (Jul-Sep 2026) <https://blogs.jpcert.or.jp/en/2026/12/tsubame-report-overflow-jul-sep-2026.html>
  - 2026-12-21 Japanese Edition of the SEI CERT Secure Coding Standards Moves to GitHub <https://blogs.jpcert.or.jp/en/2026/12/japanese-edition-of-the-sei-cert-secure-coding-standards-moves-to-github.html>
notes …stigations, APT tradecraft, sensor reports), distinct from the existing 'jpcert' advisory record; its Atom feed reads directly with dated items. Candidate: promote to active after 3 contributing runs.

## nau-ch — nau.ch (Keystone-SDA relay, carries cantonal communiqués verbatim) [standard/active, new, lookback 26 h, bridge, rel C]
url https://www.nau.ch/ · recipe `sitemap https://www.nau.ch/news/digital --prefix https://www.nau.ch/news/digital/`
probe: new, 1 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  Linux 7.4 bringt neue Sicherheitsfunktionen <https://www.nau.ch/news/digital/linux-74-bringt-neue-sicherheitsfunktionen-und-setzt-verstarkt-auf-67218137>
notes …ine carries a security word. | 2026-12-12 (2026-12-12T0356Z-intel): promoted candidate to active, cited by published entries from 3 distinct runs (latest 2026-12-12T0356Z-intel; sources.promotion_due)

## gitguardian — GitGuardian (blog) [standard/candidate, new, lookback 26 h, rss, rel B]
url https://blog.gitguardian.com/ · feed https://blog.gitguardian.com/rss/
probe: new, 1 unseen in-window item(s)
  - 2026-12-21 Coding Agent Security for Developers: Secure the Environment Around the Agent <https://blog.gitguardian.com/coding-agent-security-developers/>
notes …covered the publisher). Feed `feed https://blog.gitguardian.com/rss/` reads directly with dated items; most posts are product content, so judge each item. Candidate: promote after 3 contributing runs.

## apiiro-research — Apiiro (application security research blog) [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://apiiro.com/blog/ · recipe `sitemap https://apiiro.com/functions/sitemap?section=blog`
probe: new, 1 unseen in-window item(s) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-21 coding agents are not like other ai agents <https://apiiro.com/blog/coding-agents-are-not-like-other-ai-agents>
notes …ecret exposure (the Claude Code settings.local.json study of 2026-11-05); reads with `extract`; no feed found. | 2026-12-03 (platform review): the probe reads the blog section sitemap (lastmod dated).

## blackpoint-cyber — Blackpoint Cyber (Adversary Pursuit Group) [standard/active, new, lookback 26 h, bridge, rel B]
url https://blackpointcyber.com/blog/ · recipe `sitemap https://blackpointcyber.com/bp_resources-sitemap.xml --prefix https://blackpointcyber.com/blog/`
probe: new, 3 unseen in-window item(s) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-21 how to add mdr to msp service stack without soc <https://blackpointcyber.com/blog/how-to-add-mdr-to-msp-service-stack-without-soc/>
  - 2026-12-21 threat pulse 77 <https://blackpointcyber.com/blog/threat-pulse-77/>
  - 2026-12-21 10 ways to identify a social engineering attack <https://blackpointcyber.com/blog/10-ways-to-identify-a-social-engineering-attack/> [listed before: its lastmod moved, not a new post]
notes …so the planner probes the lastmod dates of /blog/ URLs and skips the record when nothing changed in its lookback (1325Z retro R2). Titles are slugs and lastmod is a change date, never a citation date.

## arctic-wolf-labs — Arctic Wolf Labs (adversary research blog and wolf-tools pack_alerts on GitHub) [standard/active, new, lookback 26 h, rss, rel B]
url https://arcticwolf.com/resources/blog/ · feed https://arcticwolf.com/resources/blog/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-21 Helping Organizations Adopt AI With Confidence <https://arcticwolf.com/resources/blog/helping-organizations-adopt-ai-with-confidence/>
notes …ts are product marketing and pack_alerts alerts appear only on GitHub, so judge each item. | 2026-11-16 (intel): promoted to active: the digest counts published entries from 5 distinct runs citing it.

## aws-security-blog — Amazon Threat Intelligence (AWS Security Blog) [standard/active, new, lookback 26 h, rss, rel B]
url https://aws.amazon.com/blogs/security/ · feed https://aws.amazon.com/blogs/security/feed/
probe: new, 2 unseen in-window item(s)
  - 2026-12-21 AWS achieves 2026 C5 Type 2 attestation report with 186 services in scope <https://aws.amazon.com/blogs/security/aws-achieves-2026-c5-type-2-attestation-report-with-186-services-in-scope/>
  - 2026-12-21 Introducing the new rule management experience in the AWS WAF console <https://aws.amazon.com/blogs/security/introducing-the-new-rule-management-experience-in-the-aws-waf-console/>
notes …11-17. Added as a candidate; promote after three contributing runs. | 2026-11-24 intel fire (v4.25): promoted candidate to active: cited by 3 or more distinct runs (state digest sources.promotion_due)

## unit42-timely-threat-intel — Palo Alto Networks Unit 42 timely threat intel (GitHub) [standard/active, new, lookback 26 h, bridge, rel B]
url https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel · feed https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commits/main.atom
probe: new, 4 unseen in-window item(s)
  - 2026-12-21 Update 2026-12-21-Custom-Domino-Implant.txt <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/9de1475d624da4371bdaff0b79be3007fc9455ea>
  - 2026-12-21 Update 2026-12-21-ARTEX-agent-prompts-and-attacks.txt <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/fdd4f1cac35fc6e80825f9dde96ee91aaa1bf45c>
  - 2026-12-21 Add files via upload <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/9e55a4aae9c47c6bece7159a9125ba99ba1cbf90>
  - 2026-12-21 Add files via upload <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/2270fef02ffcc07a5df840abdb2792b6650f2175>
notes …andidates stay in the sweep. | 2026-12-18 (2026-12-18T0355Z-intel): promoted candidate to active, cited by published entries from 3 distinct runs (latest 2026-12-02T0355Z-intel; sources.promotion_due)

## reversinglabs-blog — ReversingLabs (RL Blog, threat research) [standard/candidate, new, lookback 26 h, rss, rel B]
url https://www.reversinglabs.com/blog · feed https://www.reversinglabs.com/blog/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-21 Threat Bulletin: Attack Script and PoC Exploit Implementations for Node.js V8 JSON.parse Vulnerability <https://www.reversinglabs.com/blog/threat-bulletin-attack-script-and-poc-exploit-implementations-for-nodejs-v8-jsonparse-vulnerability>
notes …a candidate: original malware and supply-chain research with detection guidance (the Turla Cereal follow-up); `feed https://www.reversinglabs.com/blog/rss.xml` returned dated items on 2026-11-20 (S3).

## threatdown-blog — ThreatDown (Malwarebytes managed detection and response blog) [standard/candidate, new, lookback 26 h, rss, rel B]
url https://www.threatdown.com/blog/ · feed https://www.threatdown.com/blog/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-21 ThreatDown expands to the EU with a new data centre <https://www.threatdown.com/blog/eu-data-centre/>
notes …ps://www.threatdown.com/blog/feed/ parses on the direct transport with dated items and `extract` reads the article bodies with no reader credit. Candidate: promote to active after 3 contributing runs.

## spycloud-labs — SpyCloud Labs (spycloud.com blog) [standard/candidate, rotation, lookback 50 h, bridge, rel B]
url https://spycloud.com/blog/
notes …sis of exposed ARTEX operator servers (the only technical record of the US Agriculture Department intrusion chain). No feed: the listing page reads with extract (about 67 kB, items without dates), so drill each post and take its date from the post. Fits infostealer, stolen-token and AI-driven intrusion research. | 2026-12-10 fetch_method bridge: read with fetch_source.py extract on the listing URL

## striga-research — Striga research blog (striga.ai) [standard/candidate, rotation, lookback 50 h, bridge, rel B]
url https://www.striga.ai/research
notes …Added 2026-12-12T0356Z-intel: primary for the Apache httpd h2oodwink write-up (CVE-2026-137827) with a full exploit chain and timeline; reads with extract.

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
English headlines naming the actors, campaigns, malware and tools the window's threat, incident and research entries carry most (searched: Akira, Shahid Kaveh, CyberAv3ngers, PLUME CASTLE, FLASHHILL, COLDSTART, ARTEX, Ven0m, Storm-0940, UNC7228). Each is a candidate development on a covered story: drill a line only for what its entry lacks (a new victim or victim class, a new vector, CVE or capability, an authority statement or attribution), claim it first and pivot to the primary (the authority, the lab, the victim). A line that names a government or critical-infrastructure victim gets a ledger note with its disposition.
24 article(s) an earlier fire's agents already saw are left out.
2026-12-22 02:45Z | Windows Forum | windowsforum.com | Microsoft Perception Adds ARTEX Security Playbooks and Defender Investigation Triggers in Preview → https://windowsforum.com/news/microsoft-perception-adds-artex-security-playbooks-and-defender-investigation-triggers-in-preview.457968/?utm_source=rss&utm_medium=rss
2026-12-22 02:14Z | OrcaRouter | orcarouter.ai | ARTEX safety study: what 5,525 commands revealed about it
2026-12-22 02:00Z | Microsoft | microsoft.com | Meeting the pace of AI-powered attacks: New agentic defenses against ARTEX
2026-12-22 01:18Z | XBOW | xbow.com | Inside ARTEX: What 5,525 Commands Taught Us
2026-12-22 00:31Z | Howl.link | t.co | $ARTEX $0.0₅5239 | BNB | FLAP
2026-12-21 22:53Z | Daily Kos | dailykos.com | More Tales from the AI Apocalypse — Artex Cyberhacking Edition
2026-12-21 21:56Z | KarloBag.eu | karlobag.eu | ARTEX and CyberStrikeAI: AI Tools Behind Faster Cyberattacks
2026-12-21 21:54Z | BeritaJejaring.co.id | beritajejaring.co.id | Artex AI Tool Drives Cyberattacks Against Global Banks
2026-12-21 05:00Z | cyfirma | cyfirma.com | Akira Ransomware: Tactics, CVEs and Defense

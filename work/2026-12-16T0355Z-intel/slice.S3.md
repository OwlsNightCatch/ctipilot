# Your mission (S3)

Which primary technical research in-window changes how a defender reasons about a technique class? Which malware analyses carry detection-relevant behavior? Which new clusters or attribution shifts came from telemetry-holding labs? Did a periodic or annual report land (flag `ANNUAL REPORT — {name}`)? What did the English press report in-window about the actors, campaigns, malware and tools the brief carries most (the planner's active-threat press watch closing `slice.S3.md`, v4.114), and does any line add a victim, vector, capability, authority statement or attribution the entry lacks? Shape: lab write-ups read in full (never the digest), original investigative reporting. A repackaging of another lab's finding is a lead to that lab.

# Slice S3 — 57 records (window 26 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row). An item marked `[covered? <term> → <entry>]` names a story that in-window entry carries (its parenthesis: whether the entry cites this publisher, and whether the item is dated after the entry's last update, v4.122): open it only when its title promises a development the entry lacks, which an uncited publisher or a later date makes likely (`coverage_lookup.py check` prints the entry), and when the term is a false match, triage it as new. A mark reading `<CVE> (older entry)` names an entry outside the coverage window that carries the CVE: news on it is most likely a development, an update record on that entry when it clears PD-11.

## akamai-sirt — Akamai Security Intelligence Group [standard/active, new, lookback 26 h, rss, rel B]
url https://feeds.feedburner.com/akamai/blog
probe: new, 3 unseen in-window item(s)
  - 2026-12-15 4 Types of Shadow AI and How to Govern Them <https://www.akamai.com/blog/ai/2026/dec/4-types-shadow-ai-how-to-govern-them>
  - 2026-12-15 Introducing Akamai DDoS Posture Management <https://www.akamai.com/blog/security/2026/dec/introducing-akamai-ddos-posture-management>
  - 2026-12-15 How CLIMATE-2026 Bridges Accounting Rules and Real-World Impact <https://www.akamai.com/blog/sustainability/2026/dec/climate-2026-bridges-accounting-rules-real-world-impact>
notes …only a 1.7 KB fragment of a post body; use WebFetch for full Akamai post bodies. | 2026-10-17 (2026-10-17T0256Z-intel): S3: extract returned a full 10 KB post body; try extract first, WebFetch second.

## csa-labs — Cloud Security Alliance — Lab Space (Research Notes) [standard/active, new, lookback 26 h, bridge, rel C]
url https://labs.cloudsecurityalliance.org/research/ · recipe `sitemap https://labs.cloudsecurityalliance.org/news-sitemap.xml --prefix https://labs.cloudsecurityalliance.org/research/`
probe: new, 9 unseen in-window item(s)
  - 2026-12-15 NSPM-19 and Machine-Speed Defense <https://labs.cloudsecurityalliance.org/research/csa-whitepaper-nspm19-machine-speed-defense-20261215/>
  - 2026-12-15 Frontier Ready Daily - 15 December 2026 <https://labs.cloudsecurityalliance.org/research/frontier-ready-daily-20261215/>
  - 2026-12-15 CISO Daily Briefing - December 15, 2026 <https://labs.cloudsecurityalliance.org/research/alt-ciso-briefing-2026-12-15/>
  - 2026-12-15 CISO Daily Briefing - December 15, 2026 <https://labs.cloudsecurityalliance.org/research/ciso-daily-briefing-20261215/>
  - 2026-12-15 The Tasman Cyber Wave: Correlated Compromise and the Second-Account Doctrine <https://labs.cloudsecurityalliance.org/research/csa-research-note-tasman-cyber-wave-correlated-risk-20261215/>
  - 2026-12-15 EUDI Wallet Day One: Uneven Readiness and Credential Bribery Risk <https://labs.cloudsecurityalliance.org/research/csa-research-note-eudi-wallet-deadline-credential-bribery-20/>
  - 2026-12-15 Provenance Isn&#039;t Integrity: The zotero-mcp-server Release Hijack <https://labs.cloudsecurityalliance.org/research/csa-research-note-zotero-mcp-server-release-hijack-20261215/>
  - 2026-12-15 Critical orjson Flaws with No Upstream Fix in Python AI Serving Stacks <https://labs.cloudsecurityalliance.org/research/csa-research-note-orjson-unpatched-ai-serving-stacks-2026121/>
  - 2026-12-15 The Third IIS Flaw: CVE-2026-105519 and the NemesIIS Gap <https://labs.cloudsecurityalliance.org/research/csa-research-note-iis-cve-2026-105519-path-equivalence-20261/> [covered? CVE-2026-105519 → 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw (publisher not cited, dated after its last update)]
notes …e health check reads it inside the container (extract+direct), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## cyberscoop — CyberScoop [standard/active, new, lookback 26 h, rss, rel B]
url https://cyberscoop.com/ · feed https://cyberscoop.com/feed/
probe: new, 2 unseen in-window item(s)
  - 2026-12-15 Financial regulators confident on bank security, mostly mum on technical details <https://fedscoop.com/ai-agents-banking-system-cybersecurity-risks-occ-fed-fdic/>
  - 2026-12-15 Justice, Treasury strike out at Southeast Asia scam compound abetters <https://cyberscoop.com/doj-treasury-sanctions-charges-southeast-asia-scam-compounds-laos-mobile/>
notes …26-09-29: rss_url pinned to https://cyberscoop.com/feed/ (fetch_method is rss but the feed lived only in the notes, so it never reached the research slice). (2026-09-29 operator-directed setup review)

## darkreading — Dark Reading [standard/active, new, lookback 26 h, rss, rel C]
url https://www.darkreading.com/rss.xml
probe: new, 5 unseen in-window item(s)
  - 2026-12-15 Kryptos Logic's Ties to Intellexa Reveals Scope of Spyware Ecosystem <https://www.darkreading.com/threat-intelligence/kryptos-logics-ties-intellexa-reveals-scope-spyware-ecosystem>
  - 2026-12-15 Agentic Attack on German Engine Diagnostics Rapidly Infects Supply Chain <https://www.darkreading.com/cyber-risk/agentic-attack-german-engine-diagnostics-supply-chain>
  - 2026-12-15 'SoftSeal' Flaw Let Hackers Spoof 100+ Brands via Microsoft 365 <https://www.darkreading.com/perimeter/softseal-flaw-hackers-spoof-100-brands-microsoft-365>
  - 2026-12-15 Self-Spreading NemesIIS Worm Targeting Vulnerable Servers <https://www.darkreading.com/vulnerabilities-threats/self-spreading-nemesiis-worm-vulnerable-servers>
  - 2026-12-15 LG Probe Puts South Korea's Industrial Cyber Defenses Under Scrutiny <https://www.darkreading.com/cyberattacks-data-breaches/lg-probe-south-korea-industrial-cyber-defenses>
notes …se the feed and pivot to the named primaries instead. | 2026-11-23 run (2026-11-23T0355Z-intel): extract falls through to the metered reader rung; prefer the feed item text where it carries the story.

## hackernews — The Hacker News [standard/active, new, lookback 26 h, rss, rel C]
url https://feeds.feedburner.com/TheHackersNews · feed https://feeds.feedburner.com/TheHackersNews
probe: new, 8 unseen in-window item(s)
  - 2026-12-15 Bex Supply Chain Attack Dumps Production Secrets Into Public GitHub Actions Logs <https://thehackernews.com/2026/12/bex-supply-chain-attack-dumps.html>
  - 2026-12-15 Flawed Signatures Let Researchers Recover 678 Bitcoin Taproot Private Keys That Held 103 BTC <https://thehackernews.com/2026/12/flawed-signatures-let-researchers.html>
  - 2026-12-15 Apple iOS 27.3 Brings Back iCloud Private Relay Bug Exposing Real IP Addresses <https://thehackernews.com/2026/12/apple-ios-273-brings-back-icloud.html>
  - 2026-12-15 2026 Cyber Threat Trends No SOC Can Afford to Ignore in 2027 <https://thehackernews.com/2026/12/2026-cyber-threat-trends-no-soc-can.html>
  - 2026-12-15 Suspected AI Agent Exploits Critical Citrix NetScaler Flaw, Steals Configs in Six-Hour Attack <https://thehackernews.com/2026/12/suspected-ai-agent-exploits-critical.html> [covered? netscaler → 2026-12-12/netscaler-adc-and-gateway-bulletin-ctx697390-four-critical (publisher not cited, dated after its last update); netscaler → 2026-12-11/plume-castle-flashhill-bootkit-on-netscaler-and-coldstart (publisher not cited, dated after its last update)]
  - 2026-12-15 Citizen Developer Security: Why Every Developer Needs Guardrails as the Credential Layer Expands <https://thehackernews.com/2026/12/citizen-developer-security-why-every.html>
  - 2026-12-15 Self-Spreading Worm Exploits Critical ASP.NET RCE Flaw to Infect Microsoft IIS Servers <https://thehackernews.com/2026/12/self-spreading-worm-exploits-critical.html> [covered? microsoft iis → 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw (publisher not cited, dated after its last update)]
  - 2026-12-15 19 Malicious Firefox Extensions Target Corporate Banking Passwords, Cookies, and One-Time Codes <https://thehackernews.com/2026/12/19-malicious-firefox-extensions-target.html>
notes …pped at 50 items (about 3.5 days), shorter than a 148 h lookback; supplement with `url https://thehackernews.com/2026/10/` (monthly archive, not strictly newest-first) and read each post with extract.

## helpnetsecurity — Help Net Security [standard/active, new, lookback 26 h, rss, rel C]
url https://www.helpnetsecurity.com/ · feed https://www.helpnetsecurity.com/feed/ · recipe `sitemap https://www.helpnetsecurity.com/news-sitemap.xml`
probe: new, 17 unseen in-window item(s) · the 9 with a security word in the title lead, newest first within each group
  - 2026-12-15 Exploited: Vite dev server vulnerability used to plant backdoors, grab AI and cloud credentials (CVE-2026-140097) <https://www.helpnetsecurity.com/2026/12/15/cve-2026-140097-vite-dev-server-vulnerability-exploited/> [covered? CVE-2026-140097 → 2026-12-12/cve-2026-140097-vite-dev-server-request-injection-reads (publisher not cited, dated after its last update)]
  - 2026-12-15 Attackers got Microsoft’s own servers to vouch for phishing emails spoofing over 100 brands <https://www.helpnetsecurity.com/2026/12/15/microsoft-365-softseal-spoofing-phishing/>
  - 2026-12-15 Malware slipped into official Mailbird installers and updates for Windows <https://www.helpnetsecurity.com/2026/12/15/mailbird-next-windows-4-38-2-malware/>
  - 2026-12-15 Fig wants to make SecOps as Code the new standard for cybersecurity engineering <https://www.helpnetsecurity.com/2026/12/15/fig-security-secops-as-code/>
  - 2026-12-15 Microsoft’s MSRC VP admits he didn’t see this year’s vulnerability surge coming <https://www.helpnetsecurity.com/2026/12/15/tom-gallagher-microsoft-scaling-vulnerability-response/>
  - 2026-12-15 Vigilo: CERT-EU’s open-source AI agents pentest your apps and prove what they find <https://www.helpnetsecurity.com/2026/12/15/vigilo-open-source-ai-penetration-testing/>
  - 2026-12-15 AI’s benefits in cybersecurity depend on your rank <https://www.helpnetsecurity.com/2026/12/15/isc2-cybersecurity-job-outlook-report/>
  - 2026-12-15 Half of GitHub’s popular new hacking tools are built to use or break AI <https://www.helpnetsecurity.com/2026/12/15/hack-the-box-offensive-security-research-trends-report/>
  - 2026-12-15 Cybersecurity jobs available right now: December 15, 2026 <https://www.helpnetsecurity.com/2026/12/15/cybersecurity-jobs-available-right-now-december-15-2026/>
  - 2026-12-15 RADCOM Neura automates network troubleshooting with packet-level analysis <https://www.helpnetsecurity.com/2026/12/15/radcom-neura-rca/>
  - 2026-12-15 PKWARE offers free data exposure map to guide post-quantum migration <https://www.helpnetsecurity.com/2026/12/15/pkware-data-exposure-map/>
  - 2026-12-15 Aviatrix makes post-quantum encryption the default for cloud connections <https://www.helpnetsecurity.com/2026/12/15/viatrix-cloud-native-security-fabric-10-2/>
  - … 5 more: `python3 tools/plan_sweep.py <run-id> --items helpnetsecurity`
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## hunt-io — Hunt.io [standard/active, new, lookback 26 h, bridge, rel B]
url https://hunt.io/blog · recipe `sitemap https://hunt.io/sitemap.xml --prefix https://hunt.io/blog/`
probe: new, 1 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  nemesiis cve 2026 142748 exploitation open directories <https://hunt.io/blog/nemesiis-cve-2026-142748-exploitation-open-directories> [covered? CVE-2026-142748 → 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net (publisher not cited)]
notes …p carries no dates, so the probe compares its pages with the last fire's read and lists the pages added since (slug titles, take each page's date from the page). The first read only records the pages.

## huntress — Huntress Labs [standard/active, new, lookback 26 h, rss, rel B]
url https://www.huntress.com/blog · feed https://www.huntress.com/blog/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-15 A TerminalFix Lure to Hands-on-Keyboard Intrusion <https://www.huntress.com/blog/terminalfix-lure-hands-on-keyboard-intrusion>
notes …dates inside; re-read it for later updates. | 2026-11-13 run: the RSS lags the site; after the feed, WebFetch https://www.huntress.com/blog (it showed the 2026-11-12 device-code post the feed lacked).

## infosec-magazine — Infosecurity Magazine [standard/active, new, lookback 26 h, rss, rel C]
url https://www.infosecurity-magazine.com/rss/news/
probe: new, 6 unseen in-window item(s)
  - 2026-12-15 Pendlock Backdoor Waits for Attacker Sign-Off Before Deploying <https://www.infosecurity-magazine.com/news/pendlock-rust-backdoor-attacker/>
  - 2026-12-15 NemesIIS Attacks Escalate as Worm Hunts Vulnerable IIS Servers <https://www.infosecurity-magazine.com/news/nemesiis-worm-ransomware-iis/>
  - 2026-12-15 EU Sanctions Iranian Hacking Group Over Fridge Cyber-Attacks in France and Europe <https://www.infosecurity-magazine.com/news/eu-sanctions-iranian-fridge/>
  - 2026-12-15 Attackers Ramp Up Exploit Attempts of Legacy Vulnerabilities <https://www.infosecurity-magazine.com/news/attackers-exploit-legacy/>
  - 2026-12-15 G7 Issues New Advice to Boost SME Cybersecurity <https://www.infosecurity-magazine.com/news/g7-new-advice-boost-sme/>
  - 2026-12-15 Top Cryptographers Call for Loosening of AI Research Restrictions <https://www.infosecurity-magazine.com/news/top-cryptographers-call-loosening/>
notes …d — RSS and article WebFetch both work.. | 2026-07-05 admiralty audit: C — reputable trade press, mostly re-reporting with some original interviews; corroborate before acting. MEDIUM->C, stays active.

## jamf-threat-labs — Jamf Threat Labs [standard/active, new, lookback 26 h, rss, rel B]
url https://www.jamf.com/blog/category/jamf-threat-labs/ · feed https://www.jamf.com/blog/rss/
probe: new, 1 unseen in-window item(s)
  - 2026-12-15 Beyond the CVE Count: What “in-the-wild” Exploits Reveal About 0-day Mobile Attacks <https://www.jamf.com/blog/mobile-zero-day-attacks-in-the-wild-cves/>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## kaspersky-securelist — Kaspersky Securelist (GReAT) [standard/active, new, lookback 26 h, rss, rel B]
url https://securelist.com/ · feed https://securelist.com/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-15 Tracking Silver Fox in Belarus: from messenger phishing to ValleyRAT <https://securelist.com/tr/valleyrat-targets-belarus/122281/>
notes …-intel): surfaced Operation ShadowCloud (GitDoor, GraphDoor; published as an entry) from the 168 h lookback; the AuditTeam/OpsAgent post of 2026-11-18 was read and dropped as outside the constituency.

## krebs — Krebs on Security [standard/active, new, lookback 26 h, rss, rel B]
url https://krebsonsecurity.com/ · feed https://krebsonsecurity.com/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-16 AI Attack Tools are Making Margin Calls on Tech Debt <https://krebsonsecurity.com/2026/12/ai-attack-tools-are-making-margin-calls-on-tech-debt/>
notes …ms with rich summaries; the feed is the cheaper path.. | 2026-07-05 admiralty audit: B — original investigative journalism, corroborated, strong track record. Reliability HIGH->B, status stays active.

## malware-news — malware.news [standard/active, new, lookback 26 h, rss, rel C]
url https://malware.news · feed https://malware.news/latest.rss
probe: new, 30 unseen in-window item(s) · the feed reaches back only to 2026-12-15T13:40Z: read the listing for what the source published between the lookback start and then
  - 2026-12-16 AI Attack Tools are Making Margin Calls on Tech Debt <https://malware.news/t/ai-attack-tools-are-making-margin-calls-on-tech-debt/128336>
  - 2026-12-16 Beware of phishing emails being circulated to disguise themselves as requests to verify shipping documents related to maritime transport <https://malware.news/t/beware-of-phishing-emails-being-circulated-to-disguise-themselves-as-requests-to-verify-shipping-documents-related-to-maritime-transport/128335>
  - 2026-12-16 Who Can Pull the Plug on December 24?, (Wed, Dec 16th) <https://malware.news/t/who-can-pull-the-plug-on-december-24-wed-dec-16th/128334>
  - 2026-12-16 How to Build a Threat Actor Profile for Your Organization <https://malware.news/t/how-to-build-a-threat-actor-profile-for-your-organization/128333>
  - 2026-12-15 The Apple Security Update Review for December 2026 <https://malware.news/t/the-apple-security-update-review-for-december-2026/128332>
  - 2026-12-15 CrowdStrike Capabilities Aligned to the CISA Logging Reference Architecture <https://malware.news/t/crowdstrike-capabilities-aligned-to-the-cisa-logging-reference-architecture/128331>
  - 2026-12-15 Surviving NemesIIS Is Only Phase One <https://malware.news/t/surviving-nemesiis-is-only-phase-one/128330>
  - 2026-12-15 Mozilla security advisory (AV26-1268) <https://malware.news/t/mozilla-security-advisory-av26-1268/128329>
  - 2026-12-15 Why Valid KQL Fails in Production <https://malware.news/t/why-valid-kql-fails-in-production/128328>
  - 2026-12-15 Praxis EMR Listed by Three Threat Groups <https://malware.news/t/praxis-emr-listed-by-three-threat-groups/128327>
  - 2026-12-15 How Aurora Endpoint Defense Discovers, Defends, and Remediates NemesIIS <https://malware.news/t/how-aurora-endpoint-defense-discovers-defends-and-remediates-nemesiis/128326>
  - 2026-12-15 GitLab security advisory (AV26-1267) <https://malware.news/t/gitlab-security-advisory-av26-1267/128325>
  - … 18 more: `python3 tools/plan_sweep.py <run-id> --items malware-news`
notes …atest.rss caps at 30 items and /c/news.rss fails; `?page=1..9` on latest.rss reaches back about a week (to 2026-10-02). | 2026-10-19 intel run S3: `feed https://malware.news/latest.rss?page=N 30` for N=1..3 reaches back to 2026-10-14 13:00 UTC; each topic summary carries the originating article link. | 2026-11-06 (S3): `feed ...latest.rss?page=N 30` for N=0..6 reaches back to 2026-10-29 12:35 UTC.

## malwarebytes — Malwarebytes Labs [standard/active, new, lookback 26 h, rss, rel B]
url https://www.malwarebytes.com/blog · feed https://www.malwarebytes.com/blog/feed/
probe: new, 4 unseen in-window item(s)
  - 2026-12-15 Why you shouldn’t leave kids alone with AI chatbots <https://www.malwarebytes.com/blog/ai/2026/12/why-you-shouldnt-leave-kids-alone-with-ai-chatbots>
  - 2026-12-15 Out There: See what a scammer can do with your exposed information <https://www.malwarebytes.com/blog/product/2026/12/out-there-see-what-a-scammer-can-do-with-your-exposed-information>
  - 2026-12-15 Apple fixes flaw that could expose passwords as you type <https://www.malwarebytes.com/blog/bugs/2026/12/apple-fixes-flaw-that-could-expose-passwords-as-you-type>
  - 2026-12-15 EVE Online breach exposes players’ real names <https://www.malwarebytes.com/blog/privacy/2026/12/eve-online-breach-exposes-players-real-names>
notes …ews). Reliability HIGH->B, status stays active. | 2026-10-11 quality audit: dated RSS feed on the direct transport, about 20 items per 8 days; for lookbacks beyond a week use the weekly roundup posts.

## netcraft — Netcraft [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.netcraft.com/blog/ · recipe `sitemap https://www.netcraft.com/sitemap.xml 800 --prefix https://www.netcraft.com/blog/`
probe: new, 1 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  holiday giveaway phishing leads to fake surveys <https://www.netcraft.com/blog/holiday-giveaway-phishing-leads-to-fake-surveys>
notes …: the health check reads it inside the container (health_cmd), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## ox-security — OX Security Blog [standard/active, new, lookback 26 h, rss, rel C]
url https://www.ox.security/feed/ · feed https://www.ox.security/feed/ · recipe `url --direct https://www.ox.security/feed/`
probe: new, 1 unseen in-window item(s)
  - 2026-12-15 Does Developer Security Training Still Matter in the Age of AI? <https://www.ox.security/blog/does-developer-security-training-still-matter-in-the-age-of-ai/>
notes …ed at the feed (https://www.ox.security/feed/), the only endpoint that answers from the container; the blog page URL 403s every UA and extract returns it empty. Cite the post URLs taken from the feed.

## recordedfuture-insikt — Recorded Future Insikt Group [standard/active, new, lookback 26 h, rss, rel B]
url https://www.recordedfuture.com/research/insikt-group · feed https://www.recordedfuture.com/feed
probe: new, 2 unseen in-window item(s)
  - 2026-12-16 How to Build a Threat Actor Profile for Your Organization <https://www.recordedfuture.com/blog/threat-actor-profiling-guide-recorded-future>
  - 2026-12-15 How AI Complicates Pattern-Based Detection <https://www.recordedfuture.com/blog/ai-attack-tools-pattern-based-detection>
notes … with that rss_url; the /research/insikt-group landing page remains a mission page with no dated listing and should not be used for discovery. Contributed the crypting-services market survey this run.

## sans-isc — SANS Internet Storm Center [standard/active, new, lookback 26 h, rss, rel B]
url https://isc.sans.edu/diaryarchive.html · feed https://isc.sans.edu/rssfeed.xml · recipe `feed https://isc.sans.edu/rssfeed.xml 10`
probe: new, 2 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items sans-isc` lists them)
  - 2026-12-16 Who Can Pull the Plug on December 24&#x3f;, (Wed, Dec 16th) <https://isc.sans.edu/diary/rss/33628>
  - 2026-12-15 Apple Patches December 2026, (Tue, Dec 15th) <https://isc.sans.edu/diary/rss/33626>
notes …26-11-27 block was transient; recipe unchanged. | 2026-12-14 2026-12-14 (S3): extract of isc.sans.edu diary pages returns an Access Restricted block page from this container; WebFetch reads the diary.

## sans-newsbites — SANS NewsBites [standard/active, new, lookback 26 h, bridge, rel C]
url https://www.sans.org/newsletters/newsbites/ · recipe `sitemap https://www.sans.org/newsletters/newsbites/ --prefix https://www.sans.org/newsletters/newsbites/`
probe: new, 1 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  NemesIIS Exploitation Targets US Gov’t; Akira, Chaos, and KAZU Ransomware Disrupted; CISA Deployed Untested Cyber Tools Newsletter Newsbites 15 Dec 2026 Volume #XXVIII Issue #92 <https://www.sans.org/newsletters/newsbites/xxviii-92>
notes … listing page read as an undated sitemap (v4.68, 12 issue links titled by their headlines, compared with the last fire's read). Prompted by the platform review of 2026-12-06 (unprobed active records).

## securityaffairs — Security Affairs [standard/active, new, lookback 26 h, rss, rel C]
url https://securityaffairs.com/ · feed https://securityaffairs.com/feed
probe: new, 5 unseen in-window item(s)
  - 2026-12-15 Trend Micro Confirms Partner Portal Leak After NemesIIS Attack <https://securityaffairs.com/205642/cyber-crime/trend-micro-confirms-partner-portal-leak-after-nemesiis-attack.html>
  - 2026-12-15 EU Targets IRGC Cyber Unit Over Attacks on Supermarkets and Hydro Plants <https://securityaffairs.com/205629/cyber-warfare-2/eu-targets-irgc-cyber-unit-over-attacks-on-supermarkets-and-hydro-plants.html>
  - 2026-12-15 ESET identified a self-spreading worm that exploits the NemesIIS vulnerability <https://securityaffairs.com/205607/hacking/eset-identified-a-self-spreading-worm-that-exploits-the-nemesiis-vulnerability.html>
  - 2026-12-15 New Zealand Police Seize Infrastructure in KAZU Ransomware Investigation <https://securityaffairs.com/205588/cyber-crime/new-zealand-police-seize-infrastructure-in-kazu-ransomware-investigation.html>
  - 2026-12-15 AI-Assisted Supply Chain Attack Hits Hundreds of Organizations Through DEUTZ Software <https://securityaffairs.com/205569/ai/ai-assisted-supply-chain-attack-hits-hundreds-of-organizations-through-deutz-software.html>
notes …y outlet; always pivot to the primary advisory it links. Status stays active. | 2026-11-02 intel run (S3): rss_url pinned to https://securityaffairs.com/feed; `?paged=N` pages back ten items per page.

## securityweek — SecurityWeek [standard/active, new, lookback 26 h, rss, rel B]
url https://www.securityweek.com/ · feed https://www.securityweek.com/feed/
probe: new, 10 unseen in-window item(s)
  - 2026-12-15 Doppel Hits $1.25 Billion Valuation With $150 Million Series D Round <https://www.securityweek.com/doppel-hits-1-25-billion-valuation-with-150-million-series-d-round/>
  - 2026-12-15 Aurascape Raises $55 Million in Series B Funding <https://www.securityweek.com/aurascape-raises-55-million-in-series-b-funding/>
  - 2026-12-15 Cyberattack Leaves Shelves Empty and Halts Online Shopping at Australia’s Woolworths Grocery Stores <https://www.securityweek.com/cyberattack-leaves-shelves-empty-and-halts-online-shopping-at-australias-woolworths-grocery-stores/>
  - 2026-12-15 EU Sanctions Iranian Hackers Over Supermarket Refrigerator Attacks <https://www.securityweek.com/eu-sanctions-iranian-hackers-over-supermarket-refrigerator-attacks/>
  - 2026-12-15 Supply Chain Attack on Engine Manufacturer Impacts Hundreds of Organizations <https://www.securityweek.com/supply-chain-attack-on-engine-manufacturer-impacts-hundreds-of-organizations/>
  - 2026-12-15 Vulnerability Exploited in Chrome Among 347 Fixed by Apple <https://www.securityweek.com/vulnerability-exploited-in-chrome-among-347-fixed-by-apple/>
  - 2026-12-15 Webinar Today: Testing and Verifying AI Agents <https://www.securityweek.com/webinar-today-testing-and-verifying-ai-agents/>
  - 2026-12-15 US Security Firm Accused of Arming Predator Spyware Maker With Zero-Days <https://www.securityweek.com/us-security-firm-accused-of-arming-predator-spyware-maker-with-zero-days/>
  - 2026-12-15 Akira Ransomware Disrupted, Bulletproof Hosting Provider Arrested <https://www.securityweek.com/akira-ransomware-disrupted-bulletproof-hosting-provider-arrested/>
  - 2026-12-15 Hacker Conversations: Alon Noy – Growing Generations of Hackers for Israel <https://www.securityweek.com/hacker-conversations-alon-noy-growing-generations-of-hackers-for-israel/>
notes …d is now rss with that feed; WebFetch stays the fallback for article bodies extract cannot read. | 2026-11-11 run note: the feed is only 10 items deep; a 146 h lookback needs WebFetch of the homepage.

## socradar — SOCRadar (Threat Research Unit) [standard/active, new, lookback 26 h, bridge, rel C]
url https://socradar.io/blog/ · feed https://socradar.io/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-15 Operation Dystopia: Akira Takedown Hits 300+ Servers and Domains <https://socradar.io/blog/operation-dystopia-akira-ransomware-takedown/> [covered? operation dystopia → 2026-12-15/operation-dystopia-akira-takedown-arrest-in-romania (publisher not cited, dated after its last update)]
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## sophos-xops — Sophos X-Ops (incl. former Secureworks CTU) [standard/active, new, lookback 26 h, rss, rel B]
url https://www.sophos.com/en-us/blog · feed https://www.sophos.com/en-us/blog/feed?id=blt6f15f4f7deaf4242
probe: new, 2 unseen in-window item(s)
  - 2026-12-15 Outrunning AI-Enabled Attacks: Closing the Speed Gap in Patching and Incident Response <https://www.sophos.com/en-us/blog/outrunning-ai-enabled-attacks-closing-the-speed-gap-in-patching-and-incident-response>
  - 2026-12-15 Additional details on Cisco FMC attacks delivering Cyclops Blink <https://www.sophos.com/en-us/blog/additional-details-on-cisco-fmc-attacks-delivering-cyclops-blink>
notes … | 2026-12-05 (2026-12-05T0355Z-intel) every sophos.com read timed out again (sweep and a re-probe); egress problem recorded 2026-12-02/03, not content death; read the feed with WebFetch; no demotion.

## technadu — TechNadu [standard/active, new, lookback 26 h, rss, rel C]
url https://www.technadu.com/ · feed https://www.technadu.com/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-15 From Cloud Security to AI Security: How Enterprise Risk is Changing <https://www.technadu.com/from-cloud-security-to-ai-security-how-enterprise-risk-is-changing/646807/>
notes …le. | 2026-10-21 (2026-10-21T0256Z-intel, S3): `extract` on article URLs is served by the metered reader and returns only navigation boilerplate; use the feed summaries and pivot to the named primary.

## therecord — The Record (Recorded Future News) [standard/active, new, lookback 26 h, rss, rel B]
url https://therecord.media/ · feed https://therecord.media/feed · recipe `sitemap https://therecord.media/sitemaps/page-1.xml --prefix https://therecord.media/`
probe: new, 4 unseen in-window item(s) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-15 myanmar scam centers chinese national charged internet services <https://therecord.media/myanmar-scam-centers-chinese-national-charged-internet-services>
  - 2026-12-15 metlife confirms cyberattack that exposed data on employee benefits portals <https://therecord.media/metlife-confirms-cyberattack-that-exposed-data-on-employee-benefits-portals>
  - 2026-12-15 radnet radiology company reports cyberattacks <https://therecord.media/radnet-radiology-company-reports-cyberattacks>
  - 2026-12-15 ukraine sbu operation against scam centers <https://therecord.media/ukraine-sbu-operation-against-scam-centers>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## unit42 — Palo Alto Networks Unit 42 [standard/active, new, lookback 26 h, rss, rel B]
url https://unit42.paloaltonetworks.com/ · feed https://unit42.paloaltonetworks.com/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-15 Blockchain-Powered Malware: How 16 Open VSX Extensions Turned Ethereum into C2 <https://unit42.paloaltonetworks.com/open-vsx-solidity-malware-ethereum/>
notes …-12-01: the CyberAv3ngers OT staging analysis (2026-11-30) reads in full with `extract` and is the primary of the published entry 2026-12-01/unit42-cyberav3ngers-tgr-sta-1128-vps-staging-exposed-plcs.

## expel — Expel [standard/active, new, lookback 26 h, rss, rel B]
url https://expel.com/blog/ · feed https://expel.com/blog/rss.xml
probe: new, 2 unseen in-window item(s)
  - 2026-12-15 VZLoader malware: How a fake FTK Imager download hides a backdoor <https://expel.com/blog/vzloader-backdoor-fake-ftk-imager/>
  - 2026-12-15 Security vendor consolidation: Protect your options <https://expel.com/blog/security-vendor-consolidation-protect-your-options/>
notes …og/rss.xml (verified direct, dated items with full links); AVOID https://expel.com/feed/ and https://expel.com/blog/feed/, both return non-XML. Candidate - promote to active after 3 contributing runs.

## offseq — OffSeq Cybersecurity [standard/active, new, lookback 26 h, rss, rel B]
url https://offseq.com/en/research/ · feed https://offseq.com/en/research/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-15 NemesIIS, week one: 16,897 exploit attempts on our honeypots, and the IIS decoy that was picked out <https://offseq.com/en/research/nemesiis-first-week/>
notes …ting runs, bar met, per Phase 0 allocation rule 4). | 2026-10-05 S3: `feed https://offseq.com/en/research/rss.xml` returns dated items directly (re-verified by the main agent); newest post 2026-09-06.

## symantec-security-com — Symantec / Broadcom (Threat Hunter Team) [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.security.com/threat-intelligence · feed https://www.security.com/rss/v1/blogs/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-15 Machine Speed: AI-Assisted Attacks in the Wild <https://www.security.com/threat-intelligence/ai-assisted-attacks-machine-speed>
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## theregister-security-feed — The Register, Security (discovery feed) [standard/active, new, lookback 26 h, rss, rel C]
url https://www.theregister.com/security/ · feed https://www.theregister.com/security/headlines.atom
probe: new, 10 unseen in-window item(s)
  - 2026-12-16 Security vendor Trend Micro’s Japanese operation succumbs to NemesIIS attack <https://www.theregister.com/security/2026/12/16/security-vendor-trend-micros-japanese-operation-succumbs-to-nemesiis-attack/5316920>
  - 2026-12-16 OpenAI floats a technique that makes exploits become more effective as they run <https://www.theregister.com/ai-and-ml/2026/12/16/openai-floats-a-technique-that-makes-exploits-become-more-effective-as-they-run/5316880>
  - 2026-12-15 Critical VMware vCenter auth-bypass bug exploited to hijack SSO directory and steal secrets <https://www.theregister.com/security/2026/12/15/critical-vmware-vcenter-auth-bypass-bug-exploited-to-hijack-sso-directory-and-steal-secrets/5316858>
  - 2026-12-15 Researcher forfeits bug bounty, publishes iOS sandbox escape zero day <https://www.theregister.com/security/2026/12/15/researcher-forfeits-bug-bounty-publishes-ios-sandbox-escape-zero-day/5316850>
  - 2026-12-15 NemesIIS worm comes alive, hunts and infects unpatched Microsoft IIS servers <https://www.theregister.com/security/2026/12/15/nemesiis-worm-comes-alive-hunts-and-infects-unpatched-microsoft-iis-servers/5316807> [covered? microsoft iis → 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw (publisher not cited, dated after its last update)]
  - 2026-12-15 MacBook jiggles caught on sensors let researchers log keystrokes <https://www.theregister.com/security/2026/12/15/macbook-jiggles-caught-on-sensors-let-researchers-log-keystrokes/5316780>
  - 2026-12-15 Mailbird tells Windows users to reinstall OS after malware found in official downloads <https://www.theregister.com/security/2026/12/15/mailbird-tells-windows-users-to-reinstall-os-after-malware-found-in-official-downloads/5316702>
  - 2026-12-15 Apple delays Watch features that overheard more than wearers bargained for <https://www.theregister.com/security/2026/12/15/apple-delays-watch-features-that-overheard-more-than-wearers-bargained-for/5316696>
  - 2026-12-15 Data-grabbing grinches target Sainsbury's Christmas food orders <https://www.theregister.com/security/2026/12/15/data-grabbing-grinches-target-sainsburys-christmas-food-orders/5316723>
  - 2026-12-15 AJ Bell admits intruder accessed customer account information <https://www.theregister.com/cyber-crime/2026/12/15/aj-bell-admits-intruder-accessed-customer-account-information/5316432>
notes …s the article body (confirmed on four articles). | 2026-11-24 intel fire (v4.25): `extract` of article pages returns navigation chrome only; read articles with `url <URL>` and strip tags, or WebFetch.

## cloudsek-triad — CloudSEK TRIAD (adversary intelligence) [standard/active, new, lookback 26 h, rss, rel B]
url https://www.cloudsek.com/blog · feed https://www.cloudsek.com/blog/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-15 Payroll in the Open: A Compliance Vendor's Public S3 Bucket Exposed Employee Records of 45+ Indian Organisations <https://www.cloudsek.com/blog/indian-payroll-data-exposure-45-organisations-compliance-vendor>
notes …inct runs, sources.promotion_due); the React2Keys write-up is full length, reads with `extract` and is the primary of the published entry 2026-12-01/react2keys-react2shell-credential-harvest-cloudsek.

## stepsecurity-blog — StepSecurity [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.stepsecurity.io/blog · feed https://www.stepsecurity.io/blog/rss.xml
probe: new, 2 unseen in-window item(s)
  - 2026-12-15 Vite CVE-2026-140097: Dev Server Flaw Lets Attackers Run Code and Steal Developer Credentials <https://www.stepsecurity.io/blog/vite-cve-2026-140097-dev-server-rce> [covered? CVE-2026-140097 → 2026-12-12/cve-2026-140097-vite-dev-server-request-injection-reads (publisher not cited, dated after its last update)]
  - 2026-12-15 bex-co/bex Compromised: CI Secrets Exfiltrated Through Public GitHub Actions Logs <https://www.stepsecurity.io/blog/bex-co-bex-compromise>
notes …st 2026-10-28); use it instead of the dateless Webflow listing. | 2026-11-23 run (2026-11-23T0355Z-intel): feed pubDates are batch timestamps; judge an item date from the extracted page, not the feed.

## lumen-black-lotus-labs — Lumen Black Lotus Labs [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.lumen.com/en-us/security/black-lotus-labs.html · recipe `sitemap https://www.lumen.com/blog/sitemap.xml`
probe: new, 2 unseen in-window item(s) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-15 brivo cloud security infrastructure <https://www.lumen.com/blog/en-us/brivo-cloud-security-infrastructure>
  - 2026-12-15 what to expect from network as a service <https://www.lumen.com/blog/en-us/what-to-expect-from-network-as-a-service>
notes …tmod (newest 2026-12-04), Black Lotus Labs posts among them (chaos-go-based-swiss-army-knife-malware, 2026-12-01). The query-index.json recipe above stays the way to filter for Black Lotus Labs posts.

## iverify-blog — iVerify (mobile threat research) [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.iverify.com/blog · feed https://rss.iverify.com/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-15 Gaming the Snapshot: How Attackers Beat App Store Review <https://www.iverify.com/blog/gaming-the-snapshot-app-store-review>
notes …record every fire instead of waiting for rotation (50 dated items, newest 2026-11-23). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## blick-ch — Blick [standard/active, new, lookback 26 h, rss, rel C]
url https://www.blick.ch/wirtschaft/ · feed https://www.blick.ch/schweiz/rss.xml
probe: new, 11 unseen in-window item(s)
  - 2026-12-15 Verlieren wir zunehmend unsere Corona-Immunität? <https://www.blick.ch/schweiz/corona-und-grippe-welle-2026-aussergewoehnlich/yy5rfcd>
  - 2026-12-15 «Ich wollte Letterdata klarmachen, dass das nicht geht» <https://www.blick.ch/schweiz/westschweiz/wallis/inkasso-falle-letterdata-ein-betroffener-schlaegt-zurueck/75fc1e2>
  - 2026-12-15 «So einen heftigen Fall habe ich noch nie gesehen» <https://www.blick.ch/schweiz/ostschweiz/st-gallen/nach-mutter-tochter-toetung-steinach-sg-im-schockzustand/ppj20z0>
  - … 8 more: `python3 tools/plan_sweep.py <run-id> --items blick-ch`
notes …l returned the ten newest items with pubDate and link verbatim, so read the feed through WebFetch while the container is refused. Switch fetch_method to webfetch only if the 403 persists across fires.

## todyl — Todyl MXDR (threat intelligence blog) [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.todyl.com/blog · feed https://www.todyl.com/blog/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-15 NemesIIS and ARTEX: AI-Speed Attacks on IIS and What MSPs Should Do Now | Todyl <https://www.todyl.com/blog/nemesiis-and-artex-ai-speed-attacks-on-iis-and-what-msps-should-do-now> [covered? artex → 2026-10-30/vapor-panda-artex-agentic-campaign-foreign-ministries (publisher not cited, dated after its last update); artex → 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse (publisher not cited, dated after its last update)]
notes …record every fire instead of waiting for rotation (60 dated items, newest 2026-11-30). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## specterops — SpecterOps [standard/active, new, lookback 26 h, rss, rel B]
url https://specterops.io/blog/ · feed https://specterops.io/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-15 Introducing macOS Offensive Security Tradecraft <https://specterops.io/blog/2026/12/15/macos-offensive-security-tradecraft-course/>
notes …lary; it published a same-day analysis of the ConnectWise SkyKick Microsoft 365 incident (2026-10-17). Working feed https://specterops.io/feed/. Candidate: promote to active after 3 contributing runs.

## opensourcemalware — OpenSourceMalware [standard/active, new, lookback 26 h, rss, rel B]
url https://opensourcemalware.com/blog · feed https://opensourcemalware.com/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-15 MIOU Malware Hides in Fake Crypto Tools and MCP Servers <https://opensourcemalware.com/blog/miou-malware-fake-tools>
notes …tHub data (the OVHcloud CLI release-asset replacement of 2026-10-19 rests on its analysis); feed https://opensourcemalware.com/rss.xml verified. Candidate: promote to active after 3 contributing runs.

## forescout-research — Forescout Research, Vedere Labs [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.forescout.com/blog/ · feed https://www.forescout.com/feed
probe: new, 1 unseen in-window item(s)
  - 2026-12-15 Behind the Holiday Lure: Tracking Digital Fraud Infrastructure <https://www.forescout.com/blog/behind-the-holiday-lure-tracking-digital-fraud-infrastructure/>
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-12-01). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## nau-ch — nau.ch (Keystone-SDA relay, carries cantonal communiqués verbatim) [standard/active, new, lookback 26 h, bridge, rel C]
url https://www.nau.ch/ · recipe `sitemap https://www.nau.ch/news/digital --prefix https://www.nau.ch/news/digital/`
probe: new, 2 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  Windows-Update verfälscht CPU-Anzeige in vier Versionen <https://www.nau.ch/news/digital/windows-update-verfalscht-cpu-anzeige-in-vier-versionen-67215628>
  -  iPhone Duo vs. Samsung Fold 8 – Falthandys im Test <https://www.nau.ch/news/digital/iphone-duo-vs-samsung-fold-8-falthandys-im-test-67215480>
notes …ine carries a security word. | 2026-12-12 (2026-12-12T0356Z-intel): promoted candidate to active, cited by published entries from 3 distinct runs (latest 2026-12-12T0356Z-intel; sources.promotion_due)

## gitguardian — GitGuardian (blog) [standard/candidate, new, lookback 26 h, rss, rel B]
url https://blog.gitguardian.com/ · feed https://blog.gitguardian.com/rss/
probe: new, 2 unseen in-window item(s)
  - 2026-12-15 Revoke First: Kill Leaked Secrets at AI Attack Speed <https://blog.gitguardian.com/revoke-first-kill-leaked-secrets-at-ai-attack-speed/>
  - 2026-12-15 Citizen Developer Governance: Securing the Credentials Behind AI-Built Apps and Automations <https://blog.gitguardian.com/citizen-developer-governance/>
notes …covered the publisher). Feed `feed https://blog.gitguardian.com/rss/` reads directly with dated items; most posts are product content, so judge each item. Candidate: promote after 3 contributing runs.

## cyderes-howler-cell — Cyderes Howler Cell (threat research) [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.cyderes.com/howler-cell · feed https://www.cyderes.com/howler-cell/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-15 ARTEX Unpacked: When an AI Pentest Agent Becomes the Attacker <https://www.cyderes.com/howler-cell/artex> [covered? artex → 2026-10-30/vapor-panda-artex-agentic-campaign-foreign-ministries (publisher not cited, dated after its last update); artex → 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse (publisher not cited, dated after its last update)]
notes …ributing runs). | 2026-12-02 rss_url added (2026-12-02 platform review): the Howler Cell listing has an RSS feed, so the sweep planner probes it and skips the record when it is quiet (1325Z retro R2).

## blackpoint-cyber — Blackpoint Cyber (Adversary Pursuit Group) [standard/active, new, lookback 26 h, bridge, rel B]
url https://blackpointcyber.com/blog/ · recipe `sitemap https://blackpointcyber.com/bp_resources-sitemap.xml --prefix https://blackpointcyber.com/blog/`
probe: new, 5 unseen in-window item(s) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-15 ai acceptable use policy <https://blackpointcyber.com/blog/ai-acceptable-use-policy/>
  - 2026-12-15 threat pulse 76 <https://blackpointcyber.com/blog/threat-pulse-76/>
  - 2026-12-15 zero day exploit found in kaseya vsa <https://blackpointcyber.com/blog/zero-day-exploit-found-in-kaseya-vsa/> [listed before: its lastmod moved, not a new post]
  - 2026-12-15 siem vs blackpoint <https://blackpointcyber.com/blog/siem-vs-blackpoint/> [listed before: its lastmod moved, not a new post]
  - 2026-12-15 blackpoint edr agent beyond traditional edr <https://blackpointcyber.com/blog/blackpoint-edr-agent-beyond-traditional-edr/> [listed before: its lastmod moved, not a new post]
notes …so the planner probes the lastmod dates of /blog/ URLs and skips the record when nothing changed in its lookback (1325Z retro R2). Titles are slugs and lastmod is a change date, never a citation date.

## arctic-wolf-labs — Arctic Wolf Labs (adversary research blog and wolf-tools pack_alerts on GitHub) [standard/active, new, lookback 26 h, rss, rel B]
url https://arcticwolf.com/resources/blog/ · feed https://arcticwolf.com/resources/blog/feed/
probe: new, 2 unseen in-window item(s)
  - 2026-12-15 Anticipate Your Adversary With a Threat-Informed Exposure Strategy <https://arcticwolf.com/resources/blog/anticipate-your-adversary-with-a-threat-informed-exposure-strategy/>
  - 2026-12-15 Patch Me if You Can: How to Prioritize and Defend when a CVE becomes a Celebrity <https://arcticwolf.com/resources/blog/how-to-prioritize-and-defend-when-a-cve-becomes-a-celebrity/>
notes …ts are product marketing and pack_alerts alerts appear only on GitHub, so judge each item. | 2026-11-16 (intel): promoted to active: the digest counts published entries from 5 distinct runs citing it.

## aws-security-blog — Amazon Threat Intelligence (AWS Security Blog) [standard/active, new, lookback 26 h, rss, rel B]
url https://aws.amazon.com/blogs/security/ · feed https://aws.amazon.com/blogs/security/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-15 Introducing the Landing Zone Accelerator on AWS Universal Configuration and LZA Compliance Workbook <https://aws.amazon.com/blogs/security/introducing-the-landing-zone-accelerator-on-aws-universal-configuration-and-lza-compliance-workbook/>
notes …11-17. Added as a candidate; promote after three contributing runs. | 2026-11-24 intel fire (v4.25): promoted candidate to active: cited by 3 or more distinct runs (state digest sources.promotion_due)

## unit42-timely-threat-intel — Palo Alto Networks Unit 42 timely threat intel (GitHub) [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel · feed https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commits/main.atom
probe: new, 7 unseen in-window item(s)
  - 2026-12-15 Update 2026-12-15-Side-loading-activity-for-blockchain-staged-loader.txt <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/1ec500f8153bc94a6598064eaf2b552a3a432d8d>
  - 2026-12-15 Update 2026-12-15-Side-loading-activity-for-blockchain-staged-loader.txt <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/00efe901a2614c5e8b2dd56bdcd5aa96bb571da7>
  - 2026-12-15 Add files via upload <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/2bfd069ac24dae31a9db2ff0fec676b2e4c114f4>
  - 2026-12-15 Updated 2026-12-15-ARTEX-use-in-CL-CRI-1331-activity.txt <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/8af701485cac7fe05e324da68cb44bef57441338> [covered? artex → 2026-10-30/vapor-panda-artex-agentic-campaign-foreign-ministries (publisher not cited, dated after its last update); artex → 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse (publisher not cited, dated after its last update)]
  - 2026-12-15 Update 2026-12-15-ARTEX-use-in-CL-CRI-1331-activity.txt <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/b9dac866cacecd59a41e4cc32a11fb101811bbf8> [covered? artex → 2026-10-30/vapor-panda-artex-agentic-campaign-foreign-ministries (publisher not cited, dated after its last update); artex → 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse (publisher not cited, dated after its last update)]
  - 2026-12-15 Add files via upload <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/8f7af6b4cacaad24e3baf4b9b7f5856d48fcba18>
  - 2026-12-15 Update 2025-09-19-phishing-activity-targeting-Japanese-speakers.txt <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/42238bbefb9aeb4841e929801b0c76407fa3f7c5>
notes …55Z-intel). Promotion now counts only the source's own account, raw.githubusercontent.com included (content_model.cites_source), so one more contributing run promotes it. Candidates stay in the sweep.

## reversinglabs-blog — ReversingLabs (RL Blog, threat research) [standard/candidate, new, lookback 26 h, rss, rel B]
url https://www.reversinglabs.com/blog · feed https://www.reversinglabs.com/blog/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-15 Threat Bulletin: Additional NemesIIS Detection Signals <https://www.reversinglabs.com/blog/threat-bulletin-additional-nemesiis-detection-signals>
notes …a candidate: original malware and supply-chain research with detection guidance (the Turla Cereal follow-up); `feed https://www.reversinglabs.com/blog/rss.xml` returned dated items on 2026-11-20 (S3).

## ahnlab-asec — AhnLab ASEC [standard/active, rotation, lookback 26 h, bridge, rel B]
url https://asec.ahnlab.com/en/ · feed https://asec.ahnlab.com/en/feed/
probe: failed — feed unreadable via both transports: direct=(upstream HTTP 403); jina=(reader proxy failed: key …d_WRtz: balance exhausted (HTTP 402); key …3M7yQg: balance exhausted (HTTP 40)
  the host refuses or stalls this container: read the listing with `fetch_source.py extract <url>` once, and where that fails too, with `WebFetch` (the reader outside the container, outbound-links template)
notes …fetch -> rss: its feed reads directly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled. | 2026-12-03 (platform review, v4.64): fetch_method bridge, not rss: the feed reads only through the reader, while extract reads the listing and the posts directly.

## eaton-works — Eaton Works (eaton-works.com) [standard/candidate, rotation, lookback 26 h, bridge, rel B]
url https://eaton-works.com
notes …Added 2026-12-12T0356Z-intel: primary for the God Mode at the Border immigration-systems disclosure. The homepage extract lists posts without hrefs; `fetch_source.py url --grep '<slug>' https://eaton-works.com/` returns the post path.

## f6-press-releases — F6 press releases (Russian incident-response vendor) [standard/candidate, rotation, lookback 26 h, bridge, rel B]
url https://www.f6.ru/media-center/press-releases/
notes …2026-11-21 added as a candidate: Original incident-response report of the first exploitation of Cisco Expressway CVE-2026-76466 (2026-11-18) with a log marker and stop-gap, which S1 and S3 both reached only through relays until `extract` read it. Russian; translate. | 2026-12-06 `extract https://www.f6.ru/media-center/press-releases/` (jina) lists Russian-dated releases inline.

## kela-cyber — KELA Cybercrime Threat Intelligence [standard/active, rotation, lookback 26 h, bridge, rel B]
url https://www.kelacyber.com/blog/ · recipe `extract https://www.kelacyber.com/blog/`
notes …ummariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled. | 2026-12-12 2026-12-12 intel run: the sitemap health_cmd now answers HTTP 404 (the academy sitemap path was removed); health_cmd is now the extract of the dated blog listing https://www.kelacyber.com/blog/, which reads with trafilatura-direct and lists each post with its date.

## manageengine-metal — ManageEngine Threat Analysis Lab (METAL) [standard/candidate, rotation, lookback 26 h, bridge, rel B]
url https://www.manageengine.com/threat-analysis-lab/ · recipe `sitemap https://www.manageengine.com/en-sitemap.xml --prefix https://www.manageengine.com/threat-analysis-lab/`
probe: stale-feed — 2026-10-16
notes …`extract`. Candidate: promote to active after 3 contributing runs. | 2026-10-26 (S3): `extract` of the lab page returns only the mission text; `url` (raw) gives the report hrefs and `extract` of each report gives its date. | 2026-12-02 (platform review, v4.40): health_cmd is a sitemap scoped to the publication path, so plan_sweep probes this feedless source and source_health reads the same listing

## mozilla-ca-compliance-bugzilla — Mozilla CA Certificate Compliance (Bugzilla) [standard/candidate, rotation, lookback 26 h, bridge, rel A]
url https://bugzilla.mozilla.org/rest/bug?product=CA%20Program&component=CA%20Certificate%20Compliance&order=changeddate%20DESC&limit=10&include_fields=id,summary,last_change_time,status
notes …A incident titles) with no security vocabulary the health check recognises; the recipe itself reads (it fed the eMudhra update). Not a dead source. | 2026-11-13 (2026-11-13T0256Z-intel): content_scope general-news: the REST rows are CA incident titles (PKI vocabulary, not the generic security terms the relevance floor counts); the recipe reads dated rows, relevance is judged by the research sweep.

## nict-cynex-lettice — NICT CYNEX (LETTICE threat-intelligence analysis team) [standard/candidate, rotation, lookback 26 h, bridge, rel A]
url https://cynex.nict.go.jp/library/
notes …(2026-11-01T1312Z-audit): G3 recipe: `extract` and WebFetch return a JS shell; only `jina https://cynex.nict.go.jp/library/` returns the dated item list, so this source spends reader credit. | 2026-11-16 (intel): `python3 tools/fetch_source.py url https://cynex.nict.go.jp/js/data/library-results.json --direct` returns the full dated item list without reader credit; newest item then was 2026-10-13.

## schneier — Schneier on Security [standard/active, rotation, lookback 26 h, rss, rel C]
url https://www.schneier.com/blog/ · feed https://www.schneier.com/feed/atom/ · recipe `extract https://www.schneier.com/`
probe: failed — feed unreadable via both transports: direct=(upstream HTTP 403); jina=(reader proxy failed: key …mBLzW1: balance exhausted (HTTP 402); anonymous free tier: invalid/revoked)
  the host refuses or stalls this container: read the listing with `fetch_source.py extract <url>` once, and where that fails too, with `WebFetch` (the reader outside the container, outbound-links template)
notes …-02 probes) and the health check reads the feed or page free; where this container is refused, read with WebFetch | 2026-12-03 2026-12-03 (platform review, v4.64): the host refuses or stalls this container, and the reader passes the feed through as raw XML, which the probe and `feed` now parse with dates (before, the reader fallback found no items). Where the reader is out too, read with WebFetch.

## spycloud-labs — SpyCloud Labs (spycloud.com blog) [standard/candidate, rotation, lookback 26 h, bridge, rel B]
url https://spycloud.com/blog/
notes …sis of exposed ARTEX operator servers (the only technical record of the US Agriculture Department intrusion chain). No feed: the listing page reads with extract (about 67 kB, items without dates), so drill each post and take its date from the post. Fits infostealer, stolen-token and AI-driven intrusion research. | 2026-12-10 fetch_method bridge: read with fetch_source.py extract on the listing URL

## striga-research — Striga research blog (striga.ai) [standard/candidate, rotation, lookback 26 h, bridge, rel B]
url https://www.striga.ai/research
notes …Added 2026-12-12T0356Z-intel: primary for the Apache httpd h2oodwink write-up (CVE-2026-137827) with a full exploit chain and timeline; reads with extract.

## Active-threat press watch (run by the planner: Google News US edition, en, the window only)
English headlines naming the actors, campaigns, malware and tools the window's threat, incident and research entries carry most (searched: ARTEX, Akira, Shahid Kaveh, CyberAv3ngers, PLUME CASTLE, FLASHHILL, COLDSTART, Cairn, BabidiGhost, BlackHatSect0r). Each is a candidate development on a covered story: drill a line only for what its entry lacks (a new victim or victim class, a new vector, CVE or capability, an authority statement or attribution), claim it first and pivot to the primary (the authority, the lab, the victim). A line that names a government or critical-infrastructure victim gets a ledger note with its disposition.
32 article(s) an earlier fire's agents already saw are left out.
2026-12-16 02:21Z | The Malaysian Reserve | themalaysianreserve.com | Singapore police seize infrastructure linked to Akira ransomware group
2026-12-15 22:35Z | VOA - Voice of America English News | voanews.com | US, 12 countries disrupt Akira ransomware network → https://www.voanews.com/a/us-12-countries-disrupt-akira-ransomware-network/8235428.html
2026-12-15 22:09Z | Security Boulevard | securityboulevard.com | ARTEX and Microsoft IIS: 81 Government Servers Backdoored in 13 Hours [covered? microsoft iis → 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw (dated after its last update); artex → 2026-10-30/vapor-panda-artex-agentic-campaign-foreign-ministries (dated after its last update)]
2026-12-15 21:48Z | American Hospital Association | aha.org | Akira ransomware group disrupted, DOJ says
2026-12-15 20:56Z | CSO Online | csoonline.com | Akira ransomware infrastructure crippled by global law enforcement → https://www.csoonline.com/article/4261275/akira-ransomware-infrastructure-crippled-by-global-law-enforcement.html
2026-12-15 20:43Z | Interest.co.nz | interest.co.nz | What is ARTEX? [covered? artex → 2026-10-30/vapor-panda-artex-agentic-campaign-foreign-ministries (dated after its last update); artex → 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse (dated after its last update)]
2026-12-15 20:09Z | Howl.Link | t.co | EU Sanctions Shahid Kaveh and Iranian Officials Over Supermarket Attacks · cyber.hendryadrian.com
2026-12-15 19:14Z | The HIPAA Journal | hipaajournal.com | International Law Enforcement Operation Disrupts Akira Ransomware Group → https://www.hipaajournal.com/akira-ransomware-group-disruption/
2026-12-15 19:13Z | BetaNews | betanews.com | Akira ransomware hit by Operation Dystopia takedown [covered? operation dystopia → 2026-12-15/operation-dystopia-akira-takedown-arrest-in-romania (dated after its last update)]
2026-12-15 19:08Z | CyberSecurityNews | cybersecuritynews.com | Exposed 122GB ARTEX Backup Reveals Hidden AI Hacking Campaign Targeting Digital Asset → https://cybersecuritynews.com/exposed-122gb-artex-backup/ [covered? artex → 2026-10-30/vapor-panda-artex-agentic-campaign-foreign-ministries (publisher not cited, dated after its last update); artex → 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse (publisher cited, dated after its last update)]
2026-12-15 19:03Z | N2K CyberWire | thecyberwire.com | Law enforcement disrupts Akira ransomware operation.
2026-12-15 16:52Z | 23ABC News Bakersfield | turnto23.com | FBI shuts down $400 million Akira ransomware operation
2026-12-15 15:07Z | Digg | digg.com | FBI warns hackers are using ARTEX to fast-track cyberattacks (not among the 1000 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first) [covered? artex → 2026-10-30/vapor-panda-artex-agentic-campaign-foreign-ministries (dated after its last update); artex → 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse (dated after its last update)]
2026-12-15 13:34Z | Atos | atos.ai | ARTEX encrypted PHP webshells (phpenc) [covered? artex → 2026-10-30/vapor-panda-artex-agentic-campaign-foreign-ministries (dated after its last update); artex → 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse (dated after its last update)]
2026-12-15 11:23Z | Digital Watch Observatory | dig.watch | Google Threat Intelligence Group and Mandiant report on a cyber-espionage campaign conducted by PLUME CASTLE [covered? plume castle → 2026-12-11/plume-castle-flashhill-bootkit-on-netscaler-and-coldstart (dated after its last update)]
2026-12-15 09:32Z | AI Weekly | aiweekly.co | Artex AI Tool Hits 80+ US Gov Systems via NemesIIS Flaw → https://aiweekly.co/alerts/artex-ai-tool-hits-80-us-gov-systems-via-nemesiis-flaw [covered? artex → 2026-10-30/vapor-panda-artex-agentic-campaign-foreign-ministries (publisher not cited, dated after its last update); artex → 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse (publisher not cited, dated after its last update)]
2026-12-15 04:56Z | Meteora Web | meteoraweb.com | NemesIIS CVE-2026-142748, ARTEX attacks hit NASA and US agencies → https://meteoraweb.com/en/news/nemesiis-cve-2026-142748-artex-attacks-nasa-us-agencies [covered? CVE-2026-142748 → 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net (publisher not cited, dated after its last update); artex → 2026-10-30/vapor-panda-artex-agentic-campaign-foreign-ministries (publisher not cited, dated after its last update)]

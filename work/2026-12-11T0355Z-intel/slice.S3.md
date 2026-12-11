# Your mission (S3)

Which primary technical research in-window changes how a defender reasons about a technique class? Which malware analyses carry detection-relevant behavior? Which new clusters or attribution shifts came from telemetry-holding labs? Did a periodic or annual report land (flag `ANNUAL REPORT — {name}`)? What did the English press report in-window about the actors, campaigns, malware and tools the brief carries most (the planner's active-threat press watch closing `slice.S3.md`, v4.114), and does any line add a victim, vector, capability, authority statement or attribution the entry lacks? Shape: lab write-ups read in full (never the digest), original investigative reporting. A repackaging of another lab's finding is a lead to that lab.

# Slice S3 — 56 records (window 26 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row). An item marked `[covered? <term> → <entry>]` names a story that in-window entry carries: open it only when its title promises a development the entry lacks (`coverage_lookup.py check` prints the entry), and when the term is a false match, triage it as new. A mark reading `<CVE> (older entry)` names an entry outside the coverage window that carries the CVE: news on it is most likely a development, an update record on that entry when it clears PD-11.

## akamai-sirt — Akamai Security Intelligence Group [standard/active, new, lookback 26 h, rss, rel B]
url https://feeds.feedburner.com/akamai/blog
probe: new, 2 unseen in-window item(s)
  - 2026-12-10 The Same Weaknesses at Machine Speed: What 2026 Taught Us About AI Security <https://www.akamai.com/blog/ai/2026/dec/same-weaknesses-machine-speed-2026-ai-security>
  - 2026-12-10 Akamai Named a Leader in the 2026 Gartner® Magic Quadrant™ for Edge Distribution Platforms <https://www.akamai.com/blog/edge/2026/dec/akamai-leader-2026-gartner-magic-quadrant-edge-distribution>
notes …only a 1.7 KB fragment of a post body; use WebFetch for full Akamai post bodies. | 2026-10-17 (2026-10-17T0256Z-intel): S3: extract returned a full 10 KB post body; try extract first, WebFetch second.

## checkpoint-research — Check Point Research [standard/active, new, lookback 26 h, rss, rel B]
url https://research.checkpoint.com/ · feed https://research.checkpoint.com/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-10 Zero Trust Is Not Enough for AI Security: How Agents Fail Together <https://research.checkpoint.com/2026/zero-trust-is-not-enough-for-ai-security-how-agents-fail-together/>
notes … rss_url pinned to https://research.checkpoint.com/feed/ (fetch_method is rss but the feed lived only in the notes, so it never reached the research slice). (2026-09-29 operator-directed setup review)

## crowdstrike — CrowdStrike Threat Research [standard/active, new, lookback 26 h, rss, rel B]
url https://www.crowdstrike.com/en-us/blog/category.counter-adversary-operations/ · feed https://www.crowdstrike.com/en-us/blog/feed/
probe: new, 2 unseen in-window item(s)
  - 2026-12-10 CrowdStrike&rsquo;s OpenClaw Research Exposes the Limits of LLM Self-Enforced Security <https://www.crowdstrike.com/en-us/blog/crowdstrike-openclaw-research-exposes-llm-self-enforced-security-limitations/>
  - 2026-12-10 New Details Emerge on VAPOR PANDA&rsquo;s Ongoing Global ARTEX Campaign <https://www.crowdstrike.com/en-us/blog/new-details-vapor-panda-global-artex-campaign/> [covered? artex → 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse; artex → 2026-12-02/sophos-ctu-an-exposed-artex-operator-server-shows-about-100]
notes …). The probe keeps the dated all-blog feed, which carries product posts too. The health check now judges a titles-only feed by this same-host page, so the standing irrelevant verdict was a false flag.

## csa-labs — Cloud Security Alliance — Lab Space (Research Notes) [standard/active, new, lookback 26 h, bridge, rel C]
url https://labs.cloudsecurityalliance.org/research/ · recipe `sitemap https://labs.cloudsecurityalliance.org/news-sitemap.xml --prefix https://labs.cloudsecurityalliance.org/research/`
probe: new, 9 unseen in-window item(s)
  - 2026-12-10 Frontier Ready Digest - 10 December 2026 <https://labs.cloudsecurityalliance.org/research/frontier-ready-digest-20261210/>
  - 2026-12-10 Frontier Ready Daily - 10 December 2026 <https://labs.cloudsecurityalliance.org/research/frontier-ready-daily-20261210/>
  - 2026-12-10 CISO Daily Briefing - 2026-12-10 <https://labs.cloudsecurityalliance.org/research/alt-ciso-briefing-2026-12-10/>
  - 2026-12-10 CISO Daily Briefing - 2026-12-10 <https://labs.cloudsecurityalliance.org/research/ciso-daily-briefing-20261210/>
  - 2026-12-10 NIST Privacy Framework 1.1: Operationalizing AI Inference Risk <https://labs.cloudsecurityalliance.org/research/csa-research-note-nist-privacy-framework-1-1-ai-20261210-csa/>
  - 2026-12-10 Kimi K3.1 Pro and the Limits of Lab-Side Cyber Containment <https://labs.cloudsecurityalliance.org/research/csa-research-note-open-weight-cyber-parity-kimi-k31-20261210/>
  - 2026-12-10 Poisoned Notice Feeds: The ExtendThemes/Kubio WordPress Supply-Chain Attack <https://labs.cloudsecurityalliance.org/research/csa-research-note-extendthemes-notice-feed-supply-chain-2026/>
  - 2026-12-10 Exposed Release Credentials: HashiCorp CI Bot Compromise and Signature Trust <https://labs.cloudsecurityalliance.org/research/csa-research-note-hashicorp-ci-bot-signing-key-theft-2026121/> [covered? hashicorp → 2026-12-10/hashicorp-ci-compromise-secret-stealing-workflows-pushed]
  - 2026-12-10 When the Scanner Leaks the Secret: Credential Validation as Exfiltration <https://labs.cloudsecurityalliance.org/research/csa-research-note-secret-scanner-validation-leak-20261210-cs/>
notes …e health check reads it inside the container (extract+direct), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## cyberscoop — CyberScoop [standard/active, new, lookback 26 h, rss, rel B]
url https://cyberscoop.com/ · feed https://cyberscoop.com/feed/
probe: new, 5 unseen in-window item(s)
  - 2026-12-10 Cyber experts, Democrats accuse feds of being asleep at the wheel on AI hacks <https://cyberscoop.com/house-homeland-security-hearing-ai-enabled-hacking-cisa-critical-infrastructure/>
  - 2026-12-10 Microsoft issues an emergency IIS patch two days after Patch Tuesday <https://cyberscoop.com/microsoft-emergency-out-of-band-iis-patch-cve-2026-105519/>
  - 2026-12-10 Senators grill national cyber director nominee on post-quantum cryptography, conflicts of interest, federal staffing levels <https://cyberscoop.com/kirsten-davies-confirmation-hearing-stock-trades-cmmc-pause/>
  - 2026-12-10 At least 7 state unemployment systems remain offline after cyberattacks leveraged by AI <https://statescoop.com/at-least-7-state-unemployment-systems-remain-offline-after-cyberattacks-leveraged-by-ai/>
  - 2026-12-10 Top House Dem accuses FBI director of cover-up in NCIC breach, demands testimony <https://cyberscoop.com/jamie-raskin-accuses-kash-patel-fbi-ncic-breach-cover-up/>
notes …26-09-29: rss_url pinned to https://cyberscoop.com/feed/ (fetch_method is rss but the feed lived only in the notes, so it never reached the research slice). (2026-09-29 operator-directed setup review)

## darkreading — Dark Reading [standard/active, new, lookback 26 h, rss, rel C]
url https://www.darkreading.com/rss.xml
probe: new, 5 unseen in-window item(s)
  - 2026-12-10 Researchers Trick Offensive AI Agents Into Playing Video Games <https://www.darkreading.com/cybersecurity-operations/researchers-trick-offensive-ai-agents-video-games>
  - 2026-12-10 Who Knew DNA Could Secure Data Storage? <https://www.darkreading.com/endpoint-security/who-knew-dna-good-secure-data-storage>
  - 2026-12-10 Sharing Isn't Caring: Break One System, Chill a Whole Industry <https://www.darkreading.com/cyber-risk/sector-shared-systems-driving-risk>
  - 2026-12-10 Emperador Ransomware Attack Spills From One Company to Another <https://www.darkreading.com/cyberattacks-data-breaches/emperador-ransomware-attack-one-company-another> [covered? emperador → 2026-12-10/nestle-investigates-an-incident-claimed-by-emperador]
  - 2026-12-10 Glucose Monitor Bugs Could Open Door to Fatal Overdoses <https://www.darkreading.com/vulnerabilities-threats/glucose-monitor-bugs-fatal-overdoses>
notes …se the feed and pivot to the named primaries instead. | 2026-11-23 run (2026-11-23T0355Z-intel): extract falls through to the metered reader rung; prefer the feed item text where it carries the story.

## elastic-seclabs — Elastic Security Labs [standard/active, new, lookback 26 h, rss, rel B]
url https://www.elastic.co/security-labs · feed https://www.elastic.co/security-labs/rss/feed.xml
probe: new, 2 unseen in-window item(s)
  - 2026-12-10 Beyond the exploit: Hunting NemesIIS post-exploitation in the wild <https://www.elastic.co/security-labs/threat-command/nemesiis-post-exploitation-hunting-iis>
  - 2026-12-10 PHANTOMPULSE revisited: a new resolver and persistent PowerShell <https://www.elastic.co/security-labs/threat-command/phantompulse-blockchain-c2-powershell>
notes …urity-report) that links the full PDF; read the PDF with `fetch_source.py pdf`. Fires of 2026-11-0x dropped the November threats, etc. report as landing-page-only; the audit recovered it from the PDF.

## group-ib — Group-IB [standard/active, new, lookback 26 h, rss, rel B]
url https://www.group-ib.com/blog/ · feed https://www.group-ib.com/blog/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-10 CyberSuperMan’s Intrusion: How an AI Agent Targeted Micro-Lending Platforms <https://www.group-ib.com/blog/cybersuperman-ai-agent/>
notes …relay research this run; blog RSS at https://www.group-ib.com/blog/rss.xml parsed cleanly and the article body was reachable via `fetch_source.py url`. | 2026-09-30 intel run: RSS confirmed (8 items).

## hackernews — The Hacker News [standard/active, new, lookback 26 h, rss, rel C]
url https://feeds.feedburner.com/TheHackersNews · feed https://feeds.feedburner.com/TheHackersNews
probe: new, 12 unseen in-window item(s)
  - 2026-12-11 Critical Fortinet Flaw Allowing Unauthenticated Code Execution Under Active Exploitation <https://thehackernews.com/2026/12/critical-fortinet-flaw-allowing.html>
  - 2026-12-10 Palo Alto Networks Warns of Exploited PAN-OS SAML Flaw That Can Disrupt Firewalls <https://thehackernews.com/2026/12/palo-alto-networks-warns-of-exploited.html>
  - 2026-12-10 ThreatsDay: NVIDIA Zero-Click RCE, Linux Backdoor Returns, Antivirus-Killing Driver + 18 More Stories <https://thehackernews.com/2026/12/threatsday-nvidia-zero-click-rce-linux.html>
  - 2026-12-10 Python Library With 238 Million Monthly Downloads Has Unpatched Code Execution Flaws <https://thehackernews.com/2026/12/python-library-with-238-million-monthly.html>
  - 2026-12-10 Two New Linux TCP/IP Bugs Give a Low-Privilege Account Root Without a User Namespace <https://thehackernews.com/2026/12/two-new-linux-tcpip-bugs-give-low.html>
  - 2026-12-10 Critical ASP.NET NemesIIS Flaw Under Mass Exploitation, Impacting Over 2,200 Hosts <https://thehackernews.com/2026/12/critical-aspnet-nemesiis-flaw-under.html>
  - 2026-12-10 The Hacker's Toolkit Is Already on Your Endpoints — This Webinar Shows How to Spot It <https://thehackernews.com/2026/12/the-hackers-toolkit-is-already-on-your.html>
  - 2026-12-10 Hackers Turn OpenCode AI Coding Agent Into an Attack Tool Using Fake CAPTCHAs <https://thehackernews.com/2026/12/hackers-turn-opencode-ai-coding-agent.html>
  - 2026-12-10 Apache Patches Critical HTTP/2 Flaw That Could Allow RCE on Servers Using Reverse DNS Lookups <https://thehackernews.com/2026/12/apache-patches-critical-http2-flaw-that.html>
  - 2026-12-10 Attackers Target Ivanti ITSM Just One Day After Patch Released for CVSS 10.0 RCE Flaw <https://thehackernews.com/2026/12/attackers-target-ivanti-itsm-just-one.html>
  - 2026-12-10 F5 Warns of Two Actively Exploited Flaws, Including Critical BIG-IP RCE Vulnerability <https://thehackernews.com/2026/12/f5-warns-of-two-actively-exploited.html>
  - 2026-12-10 Hackers Exploit Cisco Secure Email Gateway Flaw That Can Grant Full Root Access <https://thehackernews.com/2026/12/hackers-exploit-cisco-secure-email.html> [covered? cisco secure email gateway → 2026-12-10/cve-2026-131530-cisco-secure-email-gateway-unauthenticated]
notes …pped at 50 items (about 3.5 days), shorter than a 148 h lookback; supplement with `url https://thehackernews.com/2026/10/` (monthly archive, not strictly newest-first) and read each post with extract.

## helpnetsecurity — Help Net Security [standard/active, new, lookback 26 h, rss, rel C]
url https://www.helpnetsecurity.com/ · feed https://www.helpnetsecurity.com/feed/ · recipe `sitemap https://www.helpnetsecurity.com/news-sitemap.xml`
probe: new, 15 unseen in-window item(s) · the 4 with a security word in the title lead, newest first within each group
  - 2026-12-10 HCP Terraform breached, HashiCorp suspends service to contain intrusion <https://www.helpnetsecurity.com/2026/12/10/hashicorp-hcp-terraform-breach-service-suspended/> [covered? hashicorp → 2026-12-10/hashicorp-ci-compromise-secret-stealing-workflows-pushed]
  - 2026-12-10 Attackers hit IIS servers via NemesIIS, steal keys that outlast the patch (CVE-2026-142748) <https://www.helpnetsecurity.com/2026/12/10/nemesiis-cve-2026-142748-exploitation/> [covered? CVE-2026-142748 → 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net]
  - 2026-12-10 Attackers exploit Cisco Secure Email Gateway flaw that enables root access (CVE-2026-131530) <https://www.helpnetsecurity.com/2026/12/10/cve-2026-131530-cisco-email-gateway-exploitation/> [covered? CVE-2026-131530 → 2026-12-10/cve-2026-131530-cisco-secure-email-gateway-unauthenticated]
  - 2026-12-10 Hirundo’s ActivationGuard detects prompt injection and cyber misuse in open models <https://www.helpnetsecurity.com/2026/12/10/hirundo-activationguard/>
  - 2026-12-10 Fortinet, F5 and Palo Alto Networks confirm attacks on their products <https://www.helpnetsecurity.com/2026/12/10/fortinet-f5-palo-alto-attacks-confirmed/>
  - 2026-12-10 BitGo brings digital asset security expertise to code reviews and penetration testing <https://www.helpnetsecurity.com/2026/12/10/bitgo-managed-security/>
  - 2026-12-10 ITRS adds conversational incident investigation to Agentic SRE <https://www.helpnetsecurity.com/2026/12/10/itrs-agentic-sre-insights/>
  - 2026-12-10 HP Wolf for AI isolates rogue AI agents and exposes shadow AI on PCs <https://www.helpnetsecurity.com/2026/12/10/hp-wolf-for-ai/>
  - 2026-12-10 Netskope Skylight blocks risky AI agent actions on endpoints <https://www.helpnetsecurity.com/2026/12/10/netskope-skylight-agent-action-control/>
  - 2026-12-10 Product showcase: Tenzir gives analysts and AI agents clean, complete security data <https://www.helpnetsecurity.com/2026/12/10/product-showcase-tenzir-security-data-pipeline-platform/>
  - 2026-12-10 AI-written CUDA kernels can pass their tests and still be unsafe <https://www.helpnetsecurity.com/2026/12/10/nvidia-ai-generated-cuda-kernels/>
  - 2026-12-10 Third-party risk doesn’t stand still. Your vendor review process shouldn’t either <https://www.helpnetsecurity.com/2026/12/10/nudge-security-adaptive-risk-management/>
  - … 3 more: `python3 tools/plan_sweep.py <run-id> --items helpnetsecurity`
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## huntress — Huntress Labs [standard/active, new, lookback 26 h, rss, rel B]
url https://www.huntress.com/blog · feed https://www.huntress.com/blog/rss.xml
probe: new, 2 unseen in-window item(s), 1 already cited
  - 2026-12-10 Deepfake Awareness Training | Managed SAT Episode Generator for Employees <https://www.huntress.com/blog/deepfake-awareness-training-episode-generator>
  - 2026-12-10 GTA VI Release Sparks a New Wave of Malware <https://www.huntress.com/blog/gta-vi-malware>
notes …dates inside; re-read it for later updates. | 2026-11-13 run: the RSS lags the site; after the feed, WebFetch https://www.huntress.com/blog (it showed the 2026-11-12 device-code post the feed lacked).

## infosec-magazine — Infosecurity Magazine [standard/active, new, lookback 26 h, rss, rel C]
url https://www.infosecurity-magazine.com/rss/news/
probe: new, 6 unseen in-window item(s)
  - 2026-12-10 Phishing Campaign Uses New Nvalt Tool to Drop PureHVNC Malware <https://www.infosecurity-magazine.com/news/nvalt-rmm-tool-purehvnc-phishing/>
  - 2026-12-10 Data Breaches Drive Price Hikes at 44% of Small Businesses <https://www.infosecurity-magazine.com/news/twofifths-smbs-pass-breach-costs/>
  - 2026-12-10 HashiCorp Halts HCP Terraform Over Unauthorized Access <https://www.infosecurity-magazine.com/news/hashicorp-hcp-terraform-suspended/> [covered? hashicorp → 2026-12-10/hashicorp-ci-compromise-secret-stealing-workflows-pushed]
  - 2026-12-10 Ransomware Attacks Up 60%, Despite Sharp Drop in Payments <https://www.infosecurity-magazine.com/news/ransomware-attacks-up-sharp-drop/>
  - 2026-12-10 Nestlé Confirms Cyber Incident Affecting Employee and Consumer Information <https://www.infosecurity-magazine.com/news/nestl-confirms-cyber-incident/>
  - 2026-12-10 NCSC Issues Warning as Critical NemesIIS Flaw Exploited En Masse <https://www.infosecurity-magazine.com/news/ncsc-warning-critical-nemesiis/>
notes …d — RSS and article WebFetch both work.. | 2026-07-05 admiralty audit: C — reputable trade press, mostly re-reporting with some original interviews; corroborate before acting. MEDIUM->C, stays active.

## intel471 — Intel 471 Blog [standard/active, new, lookback 26 h, rss, rel B]
url https://www.intel471.com/blog · feed https://www.intel471.com/blog/feed
probe: new, 1 unseen in-window item(s)
  - 2026-12-10 Spend less time collecting and more time assessing the evidence <https://www.intel471.com/blog/spend-less-time-collecting-and-more-time-assessing-the-evidence>
notes …kly: the HTML blog listing did not expose post titles or dates to WebFetch; lead with the recorded rss_url (https://www.intel471.com/blog/feed) for discovery on this host rather than the listing page.

## kaspersky-securelist — Kaspersky Securelist (GReAT) [standard/active, new, lookback 26 h, rss, rel B]
url https://securelist.com/ · feed https://securelist.com/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-10 Critical RCE vulnerability in Microsoft IIS ASP.NET (CVE-2026-142748) <https://securelist.com/tr/cve-2026-142748-nemesiis/122238/> [covered? CVE-2026-142748 → 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net]
notes …-intel): surfaced Operation ShadowCloud (GitDoor, GraphDoor; published as an entry) from the 168 h lookback; the AuditTeam/OpsAgent post of 2026-11-18 was read and dropped as outside the constituency.

## malware-news — malware.news [standard/active, new, lookback 26 h, rss, rel C]
url https://malware.news · feed https://malware.news/latest.rss
probe: new, 30 unseen in-window item(s) · the feed reaches back only to 2026-12-10T15:30Z: read the listing for what the source published between the lookback start and then
  - 2026-12-11 Microsoft Releases Update to Address CVE-2026-105519 <https://malware.news/t/microsoft-releases-update-to-address-cve-2026-105519/128197>
  - 2026-12-11 ISC Stormcast For Friday, December 11th, 2026 https://isc.sans.edu/podcastdetail/10214, (Fri, Dec 11th) <https://malware.news/t/isc-stormcast-for-friday-december-11th-2026-https-isc-sans-edu-podcastdetail-10214-fri-dec-11th/128196>
  - 2026-12-11 2026-12-10: DowntheDRAIN infostealer infection from Macfinger ClickFix Campaign <https://malware.news/t/2026-12-10-downthedrain-infostealer-infection-from-macfinger-clickfix-campaign/128195>
  - 2026-12-11 AL26-031 - Vulnerability impacting Microsoft Internet Information Services (IIS) - CVE-2026-105519 <https://malware.news/t/al26-031-vulnerability-impacting-microsoft-internet-information-services-iis-cve-2026-105519/128194>
  - 2026-12-11 NemesiIIS Malware Upload, (Thu, Dec 10th) <https://malware.news/t/nemesiiis-malware-upload-thu-dec-10th/128193>
  - 2026-12-11 The Best Gift You Can Give This Holiday Season: A Secure Network, (Thu, Dec 10th) <https://malware.news/t/the-best-gift-you-can-give-this-holiday-season-a-secure-network-thu-dec-10th/128192>
  - 2026-12-11 N0n Targets Advertising Tech Firm Company #373 <https://malware.news/t/n0n-targets-advertising-tech-firm-company-373/128191>
  - 2026-12-11 N0n Ransomware Strikes Canadian Retailer Company #379 <https://malware.news/t/n0n-ransomware-strikes-canadian-retailer-company-379/128190>
  - 2026-12-11 Rhysida Targets Brazilian Tech Consultancy Intmed <https://malware.news/t/rhysida-targets-brazilian-tech-consultancy-intmed/128189> [covered? rhysida → 2026-11-28/hunt-io-open-directories-swiss-tax-office-ntds-ifm]
  - 2026-12-10 Cyber Command, other Defense Department systems targeted by foreign hackers, people familiar say <https://malware.news/t/cyber-command-other-defense-department-systems-targeted-by-foreign-hackers-people-familiar-say/128188>
  - 2026-12-10 NemesIIS: Which of your IIS assets are exposed to CVE-2026-142748? <https://malware.news/t/nemesiis-which-of-your-iis-assets-are-exposed-to-cve-2026-142748/128187> [covered? CVE-2026-142748 → 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net]
  - 2026-12-10 Breaking HDCP 2.x – Part 1: Keys in the Firmware <https://malware.news/t/breaking-hdcp-2-x-part-1-keys-in-the-firmware/128186>
  - … 18 more: `python3 tools/plan_sweep.py <run-id> --items malware-news`
notes …atest.rss caps at 30 items and /c/news.rss fails; `?page=1..9` on latest.rss reaches back about a week (to 2026-10-02). | 2026-10-19 intel run S3: `feed https://malware.news/latest.rss?page=N 30` for N=1..3 reaches back to 2026-10-14 13:00 UTC; each topic summary carries the originating article link. | 2026-11-06 (S3): `feed ...latest.rss?page=N 30` for N=0..6 reaches back to 2026-10-29 12:35 UTC.

## malwarebytes — Malwarebytes Labs [standard/active, new, lookback 26 h, rss, rel B]
url https://www.malwarebytes.com/blog · feed https://www.malwarebytes.com/blog/feed/
probe: new, 6 unseen in-window item(s)
  - 2026-12-10 Cyberattacks hit unemployment systems in at least 17 US states <https://www.malwarebytes.com/blog/news/2026/12/cyberattacks-hit-unemployment-systems-in-at-least-17-us-states>
  - 2026-12-10 Malicious Chrome extension secretly redirects your bank transfer <https://www.malwarebytes.com/blog/threat-intel/2026/12/malicious-chrome-extension-secretly-redirects-your-bank-transfer-to-attackers>
  - 2026-12-10 Anthropic reins in Claude as Microsoft urges Congress to head off AI doomsday <https://www.malwarebytes.com/blog/ai/2026/12/anthropic-reins-in-claude-as-microsoft-urges-congress-to-head-off-ai-doomsday>
  - 2026-12-10 Lattice loader uses Deno to deliver RATs to Windows PCs <https://www.malwarebytes.com/blog/threat-intel/2026/12/lattice-loader-uses-deno-to-deliver-rats-to-windows-pcs>
  - 2026-12-10 Malwarebytes earns PCMag Editors’ Choice, five Readers’ Choice wins, and a perfect AV-TEST score <https://www.malwarebytes.com/blog/product/2026/12/malwarebytes-earns-pcmag-editors-choice-five-readers-choice-wins-and-a-perfect-av-test-score>
  - 2026-12-10 New Mac malware hides your browser from you while hackers use it <https://www.malwarebytes.com/blog/threat-intel/2026/12/new-mac-malware-hides-your-browser-from-you-while-hackers-use-it>
notes …ews). Reliability HIGH->B, status stays active. | 2026-10-11 quality audit: dated RSS feed on the direct transport, about 20 items per 8 days; for lookbacks beyond a week use the weekly roundup posts.

## mandiant-gtig — Google Cloud / Mandiant (GTIG) [standard/active, new, lookback 26 h, rss, rel B]
url https://cloud.google.com/blog/topics/threat-intelligence · feed https://feeds.feedburner.com/threatintelligence/pvexyqv7v0v
probe: new, 1 unseen in-window item(s)
  - 2026-12-10 From Edge Appliances to Fileless Windows Residency: PLUME CASTLE Deploys FLASHHILL Bootkit and COLDSTART Memory-Only Framework <https://cloud.google.com/blog/topics/threat-intelligence/from-edge-appliances-to-fileless-windows-residency-plume-castle-deploys-flashhill-bootkit-and-coldstart-memory-only-framework/>
notes …iew): the feedburner feed is current again (newest item 2026-11-19, ARMORY CASTLE) and reads directly while the reader pool is exhausted, so the 2026-11-11 gap was a publishing pause, not a dead feed.

## netcraft — Netcraft [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.netcraft.com/blog/ · recipe `sitemap https://www.netcraft.com/sitemap.xml 800 --prefix https://www.netcraft.com/blog/`
probe: new, 2 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  your ceo is being impersonated. what should you do next <https://www.netcraft.com/blog/your-ceo-is-being-impersonated.-what-should-you-do-next>
  -  how telegram is changing and why it matters <https://www.netcraft.com/blog/how-telegram-is-changing-and-why-it-matters>
notes …: the health check reads it inside the container (health_cmd), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## ox-security — OX Security Blog [standard/active, new, lookback 26 h, rss, rel C]
url https://www.ox.security/feed/ · feed https://www.ox.security/feed/ · recipe `url --direct https://www.ox.security/feed/`
probe: new, 1 unseen in-window item(s)
  - 2026-12-10 Quantum-Ready, Not Quantum-Panicked: How OX Is Preparing Your Code, Cloud, and AI Agents <https://www.ox.security/blog/quantum-ready-not-quantum-panicked-how-ox-is-preparing-your-code-cloud-and-ai-agents/>
notes …ed at the feed (https://www.ox.security/feed/), the only endpoint that answers from the container; the blog page URL 403s every UA and extract returns it empty. Cite the post URLs taken from the feed.

## reliaquest — ReliaQuest Threat Research [standard/active, new, lookback 26 h, bridge, rel B]
url https://reliaquest.com/blog/ · feed https://reliaquest.com/rss.xml
probe: new, 2 unseen in-window item(s)
  - 2026-12-10 ReliaQuest Named an Overall Leader in the 2026 KuppingerCole Analyst Leadership Compass for Attack Surface Management Platforms <https://reliaquest.com/blog/reliaquest-named-an-overall-leader-in-the-2026-kuppingercole-leadership-compass-for-attack-surface-management/>
  - 2026-12-10 Agentic Red Teaming: ARTEX vs. GreyMatter Attack <https://reliaquest.com/blog/agentic-red-teaming-artex-vs-greymatter-attack/> [covered? artex → 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse; artex → 2026-12-02/sophos-ctu-an-exposed-artex-operator-server-shows-about-100]
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-11-23). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## risky-biz-news — Risky Biz News (Newsletter / Catalin Cimpanu) [standard/active, new, lookback 26 h, rss, rel B]
url https://news.risky.biz/rss/
probe: new, 1 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items risky-biz-news` lists them)
  - 2026-12-11 Risky Bulletin: Three bugs bring the IIS cyberpocalypse <https://news.risky.biz/risky-bulletin-three-bugs-bring-the-iis-cyberpocalypse/>
notes …ies in-feed are short; drill the link for the full bulletin.. | 2026-07-05 admiralty audit: B — established original security journalism (Cimpanu), daily, high signal. Live and fresh; active retained.

## sans-isc — SANS Internet Storm Center [standard/active, new, lookback 26 h, rss, rel B]
url https://isc.sans.edu/diaryarchive.html · feed https://isc.sans.edu/rssfeed.xml · recipe `feed https://isc.sans.edu/rssfeed.xml 10`
probe: new, 5 unseen in-window item(s)
  - 2026-12-11 ISC Stormcast For Friday, December 11th, 2026 https://isc.sans.edu/podcastdetail/10214, (Fri, Dec 11th) <https://isc.sans.edu/diary/rss/33606>
  - 2026-12-11 The Best Gift You Can Give This Holiday Season: A Secure Network, (Thu, Dec 10th) <https://isc.sans.edu/diary/rss/33604>
  - 2026-12-11 NemesiIIS Malware Upload, (Thu, Dec 10th) <https://isc.sans.edu/diary/rss/33602>
  - 2026-12-10 NemesIIS Update: What are our honeypots seeing so far (CVE-2026-142748), (Thu, Dec 10th) <https://isc.sans.edu/diary/rss/33600> [covered? CVE-2026-142748 → 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net]
  - 2026-12-10 ISC Stormcast For Thursday, December 10th, 2026 https://isc.sans.edu/podcastdetail/10212, (Thu, Dec 10th) <https://isc.sans.edu/diary/rss/33598>
notes …ect feed (`feed https://isc.sans.edu/rssfeed.xml`) with 10 dated items to 2026-11-29 and the health snapshot of the same day reads it relevant, so the 2026-11-27 block was transient; recipe unchanged.

## schneier — Schneier on Security [standard/active, new, lookback 26 h, rss, rel C]
url https://www.schneier.com/blog/ · feed https://www.schneier.com/feed/atom/ · recipe `extract https://www.schneier.com/`
probe: new, 1 unseen in-window item(s)
  - 2026-12-10 Character.ai Wants to Sell Its Personal Data <https://www.schneier.com/blog/archives/2026/12/character-ai-wants-to-sell-its-personal-data.html>
notes …ainer, and the reader passes the feed through as raw XML, which the probe and `feed` now parse with dates (before, the reader fallback found no items). Where the reader is out too, read with WebFetch.

## securityaffairs — Security Affairs [standard/active, new, lookback 26 h, rss, rel C]
url https://securityaffairs.com/ · feed https://securityaffairs.com/feed
probe: new, 5 unseen in-window item(s)
  - 2026-12-10 Nestlé confirms data breach after two hacking groups claim to have stolen nearly one million records <https://securityaffairs.com/205204/data-breach/nestle-confirms-data-breach-after-two-hacking-groups-claim-to-have-stolen-nearly-one-million-records.html>
  - 2026-12-10 Fortinet Fixes Critical FortiManager Flaw Exploited in the Wild <https://securityaffairs.com/205197/hacking/fortinet-fixes-critical-fortimanager-flaw-exploited-in-the-wild.html> [covered? fortimanager → 2026-12-10/cve-2026-147577-fortinet-fortimanager-and-fortianalyzer]
  - 2026-12-10 Apache HTTP Server 2.4.72 Fixes Critical Flaw and 13 Additional Vulnerabilities <https://securityaffairs.com/205175/hacking/apache-http-server-2-4-72-fixes-critical-flaw-and-13-additional-vulnerabilities.html>
  - 2026-12-10 TURNTAG Malware Targets US Water Utilities Through Exposed Industrial Controllers <https://securityaffairs.com/205155/malware/turntag-malware-targets-us-water-utilities-through-exposed-industrial-controllers.html> [covered? turntag → 2026-12-10/dragos-turntag-struvite-altered-values-on-about-300-internet]
  - 2026-12-10 U.S. CISA adds WhatsApp, Linux Kernel, Microsoft .NET Framework, F5, and Cisco Secure Email Gateway flaws to its Known Exploited Vulnerabilities catalog <https://securityaffairs.com/205132/security/u-s-cisa-adds-whatsapp-linux-kernel-microsoft-net-framework-f5-and-cisco-secure-email-gateway-flaws-to-its-known-exploited-vulnerabilities-catalog.html> [covered? cisco secure email gateway → 2026-12-10/cve-2026-131530-cisco-secure-email-gateway-unauthenticated; microsoft net framework → 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net]
notes …y outlet; always pivot to the primary advisory it links. Status stays active. | 2026-11-02 intel run (S3): rss_url pinned to https://securityaffairs.com/feed; `?paged=N` pages back ten items per page.

## securityweek — SecurityWeek [standard/active, new, lookback 26 h, rss, rel B]
url https://www.securityweek.com/ · feed https://www.securityweek.com/feed/
probe: new, 10 unseen in-window item(s)
  - 2026-12-10 Exploitation of NemesIIS .NET Framework Flaw Surges <https://www.securityweek.com/exploitation-of-nemesiis-net-framework-flaw-surges/>
  - 2026-12-10 Linux Kernel Flaw Targeted in LLM-Assisted Attacks Added to CISA KEV <https://www.securityweek.com/linux-kernel-flaw-targeted-in-llm-assisted-attacks-added-to-cisa-kev/>
  - 2026-12-10 Nestle Confirms Hackers Accessed Employee and Consumer Data <https://www.securityweek.com/nestle-confirms-hackers-accessed-employee-and-consumer-data/>
  - 2026-12-10 AI Attacks Hit at Least 17 States’ Unemployment Systems and 7 Take Portals Offline, AP Source Says <https://www.securityweek.com/ai-attacks-hit-at-least-17-states-unemployment-systems-and-7-take-portals-offline-ap-source-says/>
  - 2026-12-10 10th Known ICS Malware ‘Turntag’ Hit Hundreds of PLCs <https://www.securityweek.com/10th-known-ics-malware-turntag-hit-hundreds-of-plcs/> [covered? turntag → 2026-12-10/dragos-turntag-struvite-altered-values-on-about-300-internet]
  - 2026-12-10 Fortinet Warns of Exploited FortiManager Vulnerability <https://www.securityweek.com/fortinet-warns-of-exploited-fortimanager-vulnerability/> [covered? fortimanager → 2026-12-10/cve-2026-147577-fortinet-fortimanager-and-fortianalyzer]
  - 2026-12-10 2027 Prediction: The Agentic AI Pendulum Swings Back Toward Human Control <https://www.securityweek.com/2027-prediction-the-agentic-ai-pendulum-swings-back-toward-human-control/>
  - 2026-12-10 F5 Patches Exploited BIG-IP APM, AI Security Vulnerabilities <https://www.securityweek.com/f5-patches-exploited-big-ip-apm-ai-security-vulnerabilities/>
  - 2026-12-10 Xage Security Raises $65 Million to Expand Zero Trust Platform <https://www.securityweek.com/xage-security-raises-65-million-to-expand-zero-trust-platform/>
  - 2026-12-10 Cisco Warns of Another Exploited Secure Email Gateway Vulnerability <https://www.securityweek.com/cisco-warns-of-another-exploited-secure-email-gateway-vulnerability/>
notes …d is now rss with that feed; WebFetch stays the fallback for article bodies extract cannot read. | 2026-11-11 run note: the feed is only 10 items deep; a 146 h lookback needs WebFetch of the homepage.

## seqrite-labs — Seqrite Labs (Quick Heal Technologies research arm) [standard/active, new, lookback 26 h, rss, rel B]
url https://www.seqrite.com/blog/ · feed https://www.seqrite.com/blog/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-10 DPDP Compliance for Insurance Companies: Managing Policyholder Data and Privacy Risks <https://www.seqrite.com/blog/policyholder-data-privacy-dpdp-insurers/>
notes …29: rss_url pinned to https://www.seqrite.com/blog/feed/ (fetch_method is rss but the feed lived only in the notes, so it never reached the research slice). (2026-09-29 operator-directed setup review)

## socradar — SOCRadar (Threat Research Unit) [standard/active, new, lookback 26 h, bridge, rel C]
url https://socradar.io/blog/ · feed https://socradar.io/feed/
probe: new, 5 unseen in-window item(s)
  - 2026-12-10 Contracon Ransomware Exposed: Affiliate Server Reveals Ties to The Gentlemen and Krybit <https://socradar.io/blog/contracon-ransomware-the-gentlemen-krybit/>
  - 2026-12-10 IIS2Bleed (CVE-2026-145705) Leaks IIS machineKeys, Opens Path to RCE <https://socradar.io/blog/iis2bleed-cve-2026-145705-http-sys-iis-machinekey-leak/> [covered? CVE-2026-145705 → 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net]
  - 2026-12-10 Cisco Secure Email Gateway CVE-2026-131530 Exploited for Root <https://socradar.io/blog/cisco-secure-email-gateway-cve-2026-131530-exploited/> [covered? CVE-2026-131530 → 2026-12-10/cve-2026-131530-cisco-secure-email-gateway-unauthenticated]
  - 2026-12-10 F5 Confirms Exploitation of BIG-IP APM RCE and AI Guardrails Flaw <https://socradar.io/blog/f5-big-ip-apm-cve-2026-145717-ai-guardrails-exploited/> [covered? CVE-2026-145717 → 2026-12-10/cve-2026-145717-f5-big-ip-apm-unauthenticated-code-execution]
  - 2026-12-10 Operation Kleptoparasite: 1.35M Cards Stolen From a Checker <https://socradar.io/blog/operation-kleptoparasite-card-checker-breach/>
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## sophos-xops — Sophos X-Ops (incl. former Secureworks CTU) [standard/active, new, lookback 26 h, rss, rel B]
url https://www.sophos.com/en-us/blog · feed https://www.sophos.com/en-us/blog/feed?id=blt6f15f4f7deaf4242
probe: new, 2 unseen in-window item(s)
  - 2026-12-10 Two days to domain admin: An ARTEX experiment <https://www.sophos.com/en-us/blog/two-days-to-domain-admin-an-artex-experiment> [covered? artex → 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse; artex → 2026-12-02/sophos-ctu-an-exposed-artex-operator-server-shows-about-100]
  - 2026-12-10 The State of Ransomware in Manufacturing and Production 2026 <https://www.sophos.com/en-us/blog/the-state-of-ransomware-in-manufacturing-and-production-2026>
notes … | 2026-12-05 (2026-12-05T0355Z-intel) every sophos.com read timed out again (sweep and a re-probe); egress problem recorded 2026-12-02/03, not content death; read the feed with WebFetch; no demotion.

## talos — Cisco Talos [standard/active, new, lookback 26 h, rss, rel B]
url https://blog.talosintelligence.com/ · feed https://blog.talosintelligence.com/rss/
probe: new, 2 unseen in-window item(s)
  - 2026-12-11 Microsoft Releases Update to Address CVE-2026-105519 <https://blog.talosintelligence.com/microsoft-oob-cve-2026-105519/>
  - 2026-12-10 Planning for the holidays, and your next cybersecurity event <https://blog.talosintelligence.com/planning-for-the-holidays-and-your-next-cybersecurity-event/>
notes … rather than retrying the same UA.. | 2026-07-05 admiralty audit: B — original Cisco threat-research lab; live. Keep active. | 2026-09-30 intel run: RSS returns 15 dated items on the direct transport.

## team-cymru — Team Cymru S2 Research [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.team-cymru.com/blog · recipe `sitemap https://www.team-cymru.com/sitemap.xml --prefix https://www.team-cymru.com/post/`
probe: new, 1 unseen in-window item(s) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-10 c2 tracking changing fingerprints <https://www.team-cymru.com/post/c2-tracking-changing-fingerprints>
notes …: the health check reads it inside the container (health_cmd), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## technadu — TechNadu [standard/active, new, lookback 26 h, rss, rel C]
url https://www.technadu.com/ · feed https://www.technadu.com/feed/
probe: new, 2 unseen in-window item(s)
  - 2026-12-10 NordVPN December Holiday Campaign Offers Up to 83% Off and Three Extra Months <https://www.technadu.com/nordvpn-holiday-sale-up-to-83-off-plans-from-2-99/653211/>
  - 2026-12-10 Proton Rejects EU Data-Sharing Permit, Says Swiss Law Still Protects User Privacy <https://www.technadu.com/proton-rejects-eu-data-requests-permit-under-swiss-law/653208/>
notes …le. | 2026-10-21 (2026-10-21T0256Z-intel, S3): `extract` on article URLs is served by the metered reader and returns only navigation boilerplate; use the feed summaries and pivot to the named primary.

## therecord — The Record (Recorded Future News) [standard/active, new, lookback 26 h, rss, rel B]
url https://therecord.media/ · feed https://therecord.media/feed · recipe `sitemap https://therecord.media/sitemaps/page-1.xml --prefix https://therecord.media/`
probe: new, 9 unseen in-window item(s) — 9 pages carry the lastmod 2026-12-10, a site-wide re-save rather than 9 new posts: take each post's date from the listing page before triaging (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-10 researchers find novel paragon spyware persistent snooping thailand <https://therecord.media/researchers-find-novel-paragon-spyware-persistent-snooping-thailand>
  - 2026-12-10 national cyber director trump <https://therecord.media/national-cyber-director-trump>
  - 2026-12-10 raskin demands answers from fbi patel over data breaches <https://therecord.media/raskin-demands-answers-from-fbi-patel-over-data-breaches>
  - … 6 more: `python3 tools/plan_sweep.py <run-id> --items therecord`
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## volexity — Volexity [standard/active, new, lookback 26 h, rss, rel B]
url https://www.volexity.com/blog/ · feed https://www.volexity.com/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-10 StormBamboo Exploits a Disaster in Nepal for Targeted Spear Phishing <https://www.volexity.com/blog/2026/12/10/stormbamboo-exploits-a-disaster-in-nepal-for-targeted-spear-phishing/>
notes …tch -> bridge (the `extract` subcommand). Do NOT look for an RSS feed here. | 2026-09-30 intel run: dated feed works (newest item 2026-09-21); supersedes the 2026-09-13 note that the host has no feed.

## zimperium-zlabs — Zimperium zLabs [standard/active, new, lookback 26 h, rss, rel B]
url https://zimperium.com/blog · feed https://zimperium.com/blog/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-10 New Android Malware Lets Attackers Secretly Watch and Control Mobile Devices <https://zimperium.com/blog/mobile-threat-watch/new-android-malware-lets-attackers-secretly-watch-and-control-mobile-devices>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## expel — Expel [standard/active, new, lookback 26 h, rss, rel B]
url https://expel.com/blog/ · feed https://expel.com/blog/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-10 New Ruxie power-up: Cut attacks off on contact with remediation at detection <https://expel.com/blog/new-ruxie-power-up-cut-attacks-off-on-contact-with-remediation-at-detection/>
notes …og/rss.xml (verified direct, dated items with full links); AVOID https://expel.com/feed/ and https://expel.com/blog/feed/, both return non-XML. Candidate - promote to active after 3 contributing runs.

## symantec-security-com — Symantec / Broadcom (Threat Hunter Team) [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.security.com/threat-intelligence · feed https://www.security.com/rss/v1/blogs/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-10 The Detection Gap: MITRE ATT&CK T1570 and T1021.002 <https://www.security.com/expert-perspectives/detection-gap-mitre-attck-t1570-and-t1021002>
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## theregister-security-feed — The Register, Security (discovery feed) [standard/active, new, lookback 26 h, rss, rel C]
url https://www.theregister.com/security/ · feed https://www.theregister.com/security/headlines.atom
probe: new, 3 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items theregister-security-feed` lists them)
  - 2026-12-10 Cisco Secure Email Gateway remote code execution vuln under active exploit, says CISA <https://www.theregister.com/patches/2026/12/10/cisco-secure-email-gateway-remote-code-execution-vuln-under-active-exploit-says-cisa/5315861> [covered? cisco secure email gateway → 2026-12-10/cve-2026-131530-cisco-secure-email-gateway-unauthenticated]
  - 2026-12-10 Frontier AI agents keep mum about past indiscretions <https://www.theregister.com/ai-and-ml/2026/12/10/frontier-ai-agents-keep-mum-about-past-indiscretions/5315839>
  - 2026-12-10 E-tailer tied 2FA to an employee’s phone - then lost access to accounts after they quit <https://www.theregister.com/security/2026/12/10/e-tailer-tied-2fa-to-an-employees-phone-then-lost-access-to-accounts-after-they-quit/5315752>
notes …s the article body (confirmed on four articles). | 2026-11-24 intel fire (v4.25): `extract` of article pages returns navigation chrome only; read articles with `url <URL>` and strip tags, or WebFetch.

## cloudsek-triad — CloudSEK TRIAD (adversary intelligence) [standard/active, new, lookback 26 h, rss, rel B]
url https://www.cloudsek.com/blog · feed https://www.cloudsek.com/blog/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-10 Fake high-yield investment app runs a UPI Ponzi scheme and harvests Aadhaar data from Indian users <https://www.cloudsek.com/blog/fake-investment-app-upi-ponzi-scheme-aadhaar-data-theft>
notes …inct runs, sources.promotion_due); the React2Keys write-up is full length, reads with `extract` and is the primary of the published entry 2026-12-01/react2keys-react2shell-credential-harvest-cloudsek.

## previdian — Previdian (exploitation intelligence) [standard/active, new, lookback 26 h, bridge, rel C]
url https://previdian.com/CVE-2026-21589 · recipe `sitemap https://previdian.com/ --prefix https://previdian.com/CVE-`
probe: new, 4 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  CVE-2026-105519 Microsoft Windows 10 Version 1607, Windows 10 Version 1809, Windows 10 Version 21H2, Windows 10 Version 22H2, Windows 11 Version 24H2, Windows 11 Version 25H2, Windows 11 version 26H1, <https://previdian.com/CVE-2026-105519>
  -  CVE-2026-0342 Palo Alto Networks Cloud NGFW, PAN-OS, Prisma Access · CISA 2026-12-10 Recorded 6 hours before CISA KEV <https://previdian.com/CVE-2026-0342> [covered? CVE-2026-0342 → 2026-12-10/cve-2026-0342-palo-alto-networks-pan-os-saml-signature-flaw]
  -  CVE-2026-147577 Fortinet FortiAnalyzer, FortiAnalyzer Cloud, FortiManager, FortiManager Cloud · CISA 2026-12-10 Recorded 6 hours before CISA KEV <https://previdian.com/CVE-2026-147577> [covered? CVE-2026-147577 → 2026-12-10/cve-2026-147577-fortinet-fortimanager-and-fortianalyzer]
  -  View CVE-2026-145705 <https://previdian.com/CVE-2026-145705> [covered? CVE-2026-145705 → 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net]
notes …(platform review, v4.96): health_cmd set so the planner probes this record mechanically, tested live: the homepage's recent per-CVE pages read as an undated sitemap (its sitemap-kevs.xml answers 403).

## stepsecurity-blog — StepSecurity [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.stepsecurity.io/blog · feed https://www.stepsecurity.io/blog/rss.xml
probe: new, 1 unseen in-window item(s), 1 already cited, 1 triaged and dropped by an earlier fire (`--items stepsecurity-blog` lists them)
  - 2026-12-10 zotero-mcp-server Compromised: Malicious 0.18.1 and 0.18.2 Releases Target macOS and Windows MCP Users <https://www.stepsecurity.io/blog/zotero-mcp-server-pypi-compromised>
notes …st 2026-10-28); use it instead of the dateless Webflow listing. | 2026-11-23 run (2026-11-23T0355Z-intel): feed pubDates are batch timestamps; judge an item date from the extracted page, not the feed.

## blick-ch — Blick [standard/active, new, lookback 26 h, rss, rel C]
url https://www.blick.ch/wirtschaft/ · feed https://www.blick.ch/schweiz/rss.xml
probe: new, 17 unseen in-window item(s) · the 1 with a security word in the title lead, newest first within each group
  - 2026-12-10 Hacker klauen Daten von 36'500 Läderach-Kunden <https://www.blick.ch/schweiz/hackerangriff-auf-laederach-36500-kunden-betroffen/l51v9wk>
  - 2026-12-10 SVP Aargau entzieht Nationalrat Alois Huber das Vertrauen <https://www.blick.ch/schweiz/mittelland/aargau/svp-aargau-fordert-ruecktritt-von-nationalrat-alois-huber/fzzt6rb>
  - 2026-12-10 Stadler Rail bringt erste Zahnradbahn ohne Lokführer <https://www.blick.ch/schweiz/ostschweiz/appenzell-ausserrhoden/stadler-rail-bringt-erste-zahnradbahn-ohne-lokfuehrer/1ds0vvc>
  - 2026-12-10 Hotel-Chefin muss plötzlich ihren Posten räumen – trotz voller Kassen! <https://www.blick.ch/schweiz/bern/the-alpina-gstaad-ploetzlicher-rauswurf-von-nadine-friedli/jcvcx5d>
  - … 13 more: `python3 tools/plan_sweep.py <run-id> --items blick-ch`
notes …l returned the ten newest items with pubDate and link verbatim, so read the feed through WebFetch while the container is refused. Switch fetch_method to webfetch only if the 403 persists across fires.

## todyl — Todyl MXDR (threat intelligence blog) [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.todyl.com/blog · feed https://www.todyl.com/blog/rss.xml
probe: new, 2 unseen in-window item(s)
  - 2026-12-10 ARTEX and Storm-0940: How an AI Attack Framework Became a Growing Threat to Cloud Tenants | Todyl <https://www.todyl.com/blog/artex-and-storm-0940-how-an-ai-attack-framework-became-a-growing-threat-to-cloud-tenants> [covered? storm 0940 → 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse; artex → 2026-12-02/sophos-ctu-an-exposed-artex-operator-server-shows-about-100]
  - 2026-12-10 Defending Against AI-Accelerated Attacks: What ARTEX Shows Defenders | Todyl <https://www.todyl.com/blog/defending-against-ai-accelerated-attacks-what-artex-shows-defenders> [covered? artex → 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse; artex → 2026-12-02/sophos-ctu-an-exposed-artex-operator-server-shows-about-100]
notes …record every fire instead of waiting for rotation (60 dated items, newest 2026-11-30). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## opensourcemalware — OpenSourceMalware [standard/active, new, lookback 26 h, rss, rel B]
url https://opensourcemalware.com/blog · feed https://opensourcemalware.com/rss.xml
probe: new, 1 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items opensourcemalware` lists them)
  - 2026-12-10 Two Hacks in Four Days: HashiCorp's CI Security Debt Comes Due <https://opensourcemalware.com/blog/hashicorp-suffers-multiple-hacks> [covered? hashicorp → 2026-12-10/hashicorp-ci-compromise-secret-stealing-workflows-pushed]
notes …tHub data (the OVHcloud CLI release-asset replacement of 2026-10-19 rests on its analysis); feed https://opensourcemalware.com/rss.xml verified. Candidate: promote to active after 3 contributing runs.

## nau-ch — nau.ch (Keystone-SDA relay, carries cantonal communiqués verbatim) [standard/candidate, new, lookback 26 h, bridge, rel C]
url https://www.nau.ch/ · recipe `sitemap https://www.nau.ch/news/digital --prefix https://www.nau.ch/news/digital/`
probe: new, 1 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  iPhone Duo – Apple liefert wieder vor Weihnachten <https://www.nau.ch/news/digital/iphone-duo-apple-liefert-wieder-vor-weihnachten-67214085>
notes …t so the planner probes this record mechanically, tested live: the digital section's article links read as an undated sitemap (34 items). General press: quiet when no headline carries a security word.

## imperva-threat-research — Imperva Threat Research (Red Team validation write-ups) [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.imperva.com/blog/ · feed https://www.imperva.com/blog/feed
probe: new, 1 unseen in-window item(s)
  - 2026-12-10 Application Security at Machine Speed: How WAAP Can Keep Up <https://www.imperva.com/blog/application-security-at-machine-speed-how-waap-can-keep-up/>
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-12-01). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## gitguardian — GitGuardian (blog) [standard/candidate, new, lookback 26 h, rss, rel B]
url https://blog.gitguardian.com/ · feed https://blog.gitguardian.com/rss/
probe: new, 1 unseen in-window item(s)
  - 2026-12-10 Identity-Based Attacks Explained: From Leaked Credentials to Privilege Escalation <https://blog.gitguardian.com/identity-based-attacks/>
notes …covered the publisher). Feed `feed https://blog.gitguardian.com/rss/` reads directly with dated items; most posts are product content, so judge each item. Candidate: promote after 3 contributing runs.

## apiiro-research — Apiiro (application security research blog) [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://apiiro.com/blog/ · recipe `sitemap https://apiiro.com/functions/sitemap?section=blog`
probe: new, 1 unseen in-window item(s) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-10 north korean hackers keylogger database <https://apiiro.com/blog/north-korean-hackers-keylogger-database>
notes …ecret exposure (the Claude Code settings.local.json study of 2026-11-05); reads with `extract`; no feed found. | 2026-12-03 (platform review): the probe reads the blog section sitemap (lastmod dated).

## cyderes-howler-cell — Cyderes Howler Cell (threat research) [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.cyderes.com/howler-cell · feed https://www.cyderes.com/howler-cell/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-10 NemesIIS: Chaining Three Gadgets to Pre-Authentication RCE in IIS <https://www.cyderes.com/howler-cell/nemesiis>
notes …ributing runs). | 2026-12-02 rss_url added (2026-12-02 platform review): the Howler Cell listing has an RSS feed, so the sweep planner probes it and skips the record when it is quiet (1325Z retro R2).

## aws-security-blog — Amazon Threat Intelligence (AWS Security Blog) [standard/active, new, lookback 26 h, rss, rel B]
url https://aws.amazon.com/blogs/security/ · feed https://aws.amazon.com/blogs/security/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-10 Introducing Security Architect Agent for AWS: An MCP server for AWS SRA alignment <https://aws.amazon.com/blogs/security/introducing-security-architect-agent-for-aws-an-mcp-server-for-aws-sra-alignment/>
notes …11-17. Added as a candidate; promote after three contributing runs. | 2026-11-24 intel fire (v4.25): promoted candidate to active: cited by 3 or more distinct runs (state digest sources.promotion_due)

## unit42-timely-threat-intel — Palo Alto Networks Unit 42 timely threat intel (GitHub) [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel · feed https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commits/main.atom
probe: new, 3 unseen in-window item(s)
  - 2026-12-10 Update 2026-12-10-in-the-wild-exploitation-of-CVE-2026-140097.txt <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/3bab44a3a7a44664e697dc78b181ec4211568a03>
  - 2026-12-10 Update 2026-12-10-in-the-wild-exploitation-of-CVE-2026-140097.txt <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/316553d1323eec6ec6fb30478d8012331973b871>
  - 2026-12-10 Add files via upload <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/9f11bdd6a9098376fe7eb27d46ef35648bc52f22>
notes …55Z-intel). Promotion now counts only the source's own account, raw.githubusercontent.com included (content_model.cites_source), so one more contributing run promotes it. Candidates stay in the sweep.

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

## spycloud-labs — SpyCloud Labs (spycloud.com blog) [standard/candidate, rotation, lookback 29 h, bridge, rel B]
url https://spycloud.com/blog/
notes …sis of exposed ARTEX operator servers (the only technical record of the US Agriculture Department intrusion chain). No feed: the listing page reads with extract (about 67 kB, items without dates), so drill each post and take its date from the post. Fits infostealer, stolen-token and AI-driven intrusion research. | 2026-12-10 fetch_method bridge: read with fetch_source.py extract on the listing URL

## trellix — Trellix Blogs [standard/active, rotation, lookback 26 h, webfetch, rel B, health webfetch-only: read it with `WebFetch`]
url https://www.trellix.com/blogs/
notes …ate. | 2026-12-06 platform review: fetch_method bridge to webfetch. Direct reads time out from the container (2026-12-03, 2026-12-05) and extract reads the listing only through the reader, so every health sweep filed a needs-content-fix repair order for a known wall. WebFetch reads outside the container, the health check now reports the record as webfetch-only, and extract stays worth a try first.

## Active-threat press watch (run by the planner: Google News US edition, en, the window only)
English headlines naming the actors, campaigns, malware and tools the window's threat, incident and research entries carry most (searched: ARTEX, Coruna, DarkSword, CyberAv3ngers, Cairn, Akira, CyberStrikeAI, BabidiGhost, BlackHatSect0r, Shahid Kaveh). Each is a candidate development on a covered story: drill a line only for what its entry lacks (a new victim or victim class, a new vector, CVE or capability, an authority statement or attribution), claim it first and pivot to the primary (the authority, the lab, the victim). A line that names a government or critical-infrastructure victim gets a ledger note with its disposition.
2026-12-10 23:22Z | MLQ.ai | mlq.ai | CrowdStrike says China-linked hackers used Artex AI on 290 targets → https://mlq.ai/news/crowdstrike-says-china-linked-hackers-used-artex-ai-on-290-targets/ [covered? artex → 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse; artex → 2026-12-02/sophos-ctu-an-exposed-artex-operator-server-shows-about-100]
2026-12-10 23:04Z | Cryptonews.net | cryptonews.net | CrowdStrike says China-linked Vapor Panda used Artex AI framework to target about 290 organizations [covered? artex → 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse; artex → 2026-12-02/sophos-ctu-an-exposed-artex-operator-server-shows-about-100]
2026-12-10 22:35Z | qz.com | qz.com | Perplexity's Cairn attack is one of 10 AI-run hacking incidents so far [covered? cairn → 2026-09-23/gambit-ai-agent-retail-skimmer-campaign-strix-cairn-hermes]
2026-12-10 21:53Z | qz.com | qz.com | ARTEX shows how AI speeds up hacking, per FBI and NSA warnings [covered? artex → 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse; artex → 2026-12-02/sophos-ctu-an-exposed-artex-operator-server-shows-about-100]
2026-12-10 21:22Z | Wisevoter | wisevoter.com | FBI Warns Attackers Using ARTEX Framework and AI Can Steal Data in Under Three Hours → https://wisevoter.com/world/2026/12/10/fbi-warns-artex-attacks-steal-data-hours [covered? artex → 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse; artex → 2026-12-02/sophos-ctu-an-exposed-artex-operator-server-shows-about-100]
2026-12-10 21:05Z | www.tokenpost.com | tokenpost.com | FBI Warns AI-Enabled ARTEX Attacks Can Steal Data in Under Three Hours [covered? artex → 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse; artex → 2026-12-02/sophos-ctu-an-exposed-artex-operator-server-shows-about-100]
2026-12-10 20:00Z | qz.com | qz.com | ARTEX and AI-powered attacks drive a surge in 2026 cyber breaches [covered? artex → 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse; artex → 2026-12-02/sophos-ctu-an-exposed-artex-operator-server-shows-about-100]
2026-12-10 17:36Z | Sophos | sophos.com | Two days to domain admin: An ARTEX experiment [covered? artex → 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse; artex → 2026-12-02/sophos-ctu-an-exposed-artex-operator-server-shows-about-100]
2026-12-10 11:07Z | CUInsight | cuinsight.com | The three-hour breach: What ARTEX teaches credit unions about AI-enabled hacking [covered? artex → 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse; artex → 2026-12-02/sophos-ctu-an-exposed-artex-operator-server-shows-about-100]
2026-12-10 10:37Z | GBHackers News | gbhackers.com | Hackers Use Cairn AI to Breach Government Systems and Exploit Zero-Day Vulnerability → https://gbhackers.com/cairn-ai-cyberattacks/ [covered? cairn → 2026-09-23/gambit-ai-agent-retail-skimmer-campaign-strix-cairn-hermes]
2026-12-10 09:28Z | Cyber Press | cyberpress.org | Zscaler Warns Cairn AI Hackers Exploited Zero-Day in Campaign Targeting Over 50 Organizations → https://cyberpress.org/cairn-ai-hackers-exploit-zero-day/ [covered? cairn → 2026-09-23/gambit-ai-agent-retail-skimmer-campaign-strix-cairn-hermes]

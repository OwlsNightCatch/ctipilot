# Your mission (S3)

Which primary technical research in-window changes how a defender reasons about a technique class? Which malware analyses carry detection-relevant behavior? Which new clusters or attribution shifts came from telemetry-holding labs? Did a periodic or annual report land (flag `ANNUAL REPORT — {name}`)? What did the English press report in-window about the names in the organization's threat model (the threat watch closing `slice.S3.md`, where a date beside a name is its lookback), and does any line add a victim, vector, capability, authority statement or attribution the entry lacks? Shape: lab write-ups read in full (never the digest), original investigative reporting. A repackaging of another lab's finding is a lead to that lab.

# Slice S3 — 41 records (window 26 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row). An item marked `[covered? <term> → <entry>]` names a story that in-window entry carries (its parenthesis: whether the entry cites this publisher, and whether the item is dated after the entry's last update): open it only when its title promises a development the entry lacks, which an uncited publisher or a later date makes likely (`coverage_lookup.py check` prints the entry), and when the term is a false match, triage it as new. A mark reading `<CVE> (older entry)` names an entry outside the coverage window that carries the CVE: news on it is most likely a development, an update record on that entry when it clears PD-11.

## acronis-tru — Acronis Threat Research Unit (TRU) [standard/active, new, lookback 26 h, rss, rel B]
url https://www.acronis.com/en/tru/ · feed https://www.acronis.com/en-us/tru/feed.xml
probe: new, 1 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items acronis-tru` lists them)
  - 2026-12-31 Resolving EDR incidents: What 4.6 million Q3 2026 incidents reveal <https://www.acronis.com/en/tru/posts/resolving-edr-incidents-what-46-million-q3-2026-incidents-reveal/>
notes …r is three. Reached through the generic bridge transport where a direct fetch is refused. | 2026-10-04: S3 verified RSS https://www.acronis.com/en-us/tru/feed.xml (12 dated items); rss_url now pinned.

## crowdstrike — CrowdStrike Threat Research [standard/active, new, lookback 26 h, rss, rel B]
url https://www.crowdstrike.com/en-us/blog/category.counter-adversary-operations/ · feed https://www.crowdstrike.com/en-us/blog/feed/
probe: new, 1 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items crowdstrike` lists them)
  - 2026-12-28 CrowdStrike Named a Visionary Leader in Two 2026 Frost Radar&trade; Reports for Exposure Management <https://www.crowdstrike.com/en-us/blog/crowdstrike-leader-frost-radar-exposure-management/> [listed late: the feed did not hold it at the last fire, so it lies in your lookback, whatever its date]
notes …). The probe keeps the dated all-blog feed, which carries product posts too. The health check now judges a titles-only feed by this same-host page, so the standing irrelevant verdict was a false flag.

## csa-labs — Cloud Security Alliance — Lab Space (Research Notes) [standard/active, new, lookback 26 h, bridge, rel C]
url https://labs.cloudsecurityalliance.org/research/ · recipe `sitemap https://labs.cloudsecurityalliance.org/news-sitemap.xml --prefix https://labs.cloudsecurityalliance.org/research/`
probe: new, 9 unseen in-window item(s)
  - 2026-12-31 Frontier Ready Digest - 31 December 2026 <https://labs.cloudsecurityalliance.org/research/frontier-ready-digest-20261231/>
  - 2026-12-31 Frontier Ready Daily - 31 December 2026 <https://labs.cloudsecurityalliance.org/research/frontier-ready-daily-20261231/>
  - 2026-12-31 CISO Daily Briefing - December 31, 2026 <https://labs.cloudsecurityalliance.org/research/alt-ciso-briefing-2026-12-31/>
  - 2026-12-31 CISO Daily Briefing - 2026-12-31 <https://labs.cloudsecurityalliance.org/research/ciso-daily-briefing-20261231/>
  - 2026-12-31 Frontier Labs as a Target Class: Correlated Provider Intrusion Risk <https://labs.cloudsecurityalliance.org/research/csa-research-note-frontier-lab-target-class-correlated-provi/>
  - 2026-12-31 From &quot;Accelerate&quot; to Algorithm Lists: The USG PQC Follow-Up <https://labs.cloudsecurityalliance.org/research/csa-research-note-usg-pqc-follow-up-ecc-deprecation-schedule/>
  - 2026-12-31 QEMU VM Escape: Why Rebooting the Guest Isn&#039;t Enough <https://labs.cloudsecurityalliance.org/research/csa-research-note-qemu-vhost-net-vm-escape-forced-power-cycl/>
  - 2026-12-31 CVE-2026-19490: NetScaler SAML Bypass Exploited at Scale <https://labs.cloudsecurityalliance.org/research/csa-research-note-netscaler-cve-2026-19490-mass-session-thef/> [covered? CVE-2026-19490 → 2026-08-20/cve-2026-19490-netscaler-gateway-aaa-auth-bypass (publisher not cited, dated after its last update)]
  - 2026-12-31 Numa: Inside an AI Agent Attack Crew That Calls Every Job &#039;Authorized&#039; <https://labs.cloudsecurityalliance.org/research/csa-research-note-numa-ai-agent-attack-crew-authorized-frami/>
notes …e health check reads it inside the container (extract+direct), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## cyberscoop — CyberScoop [standard/active, new, lookback 26 h, rss, rel B]
url https://cyberscoop.com/ · feed https://cyberscoop.com/feed/
probe: new, 4 unseen in-window item(s), 6 triaged and dropped by an earlier fire (`--items cyberscoop` lists them)
  - 2026-12-31 First-known exploit chain against Apple’s iOS 27 has some unusual features <https://cyberscoop.com/d0wnp0ur-ios-27-safari-exploit-kit-active-attacks-iverify/>
  - 2026-12-31 How to decide what to patch in a same-day exploitation era <https://cyberscoop.com/how-to-prioritize-vulnerability-patching-same-day-exploitation-2027/>
  - 2026-12-31 The velocity gap: AI’s cybersecurity risk is hiding in plain sight <https://cyberscoop.com/ai-velocity-gap-legacy-tech-post-quantum-cryptography-cisco-op-ed/>
  - 2026-12-28 Google is putting crypto-cracking guardrails on Gemini <https://cyberscoop.com/google-gemini-carbon-neon-cryptography-guardrails-pqc/> [listed late: the feed did not hold it at the last fire, so it lies in your lookback, whatever its date]
notes …26-09-29: rss_url pinned to https://cyberscoop.com/feed/ (fetch_method is rss but the feed lived only in the notes, so it never reached the research slice). (2026-09-29 operator-directed setup review)

## darkreading — Dark Reading [standard/active, new, lookback 26 h, rss, rel C]
url https://www.darkreading.com/rss.xml
probe: new, 2 unseen in-window item(s)
  - 2026-12-31 Your Quote-to-Cash System Is the Worst Place to Learn Agentic AI Security <https://www.darkreading.com/cybersecurity-operations/quote-to-cash-system-worst-place-learn-agentic-ai-security>
  - 2026-12-31 The Good News: Cybersecurity's Bright Spots in 2026 <https://www.darkreading.com/cybersecurity-operations/good-news-cybersecurity-bright-spots-2026>
notes …se the feed and pivot to the named primaries instead. | 2026-11-23 run (2026-11-23T0355Z-intel): extract falls through to the metered reader rung; prefer the feed item text where it carries the story.

## group-ib — Group-IB [standard/active, new, lookback 26 h, rss, rel B]
url https://www.group-ib.com/blog/ · feed https://www.group-ib.com/blog/rss.xml
probe: new, 1 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items group-ib` lists them)
  - 2026-12-28 CaravanCrawler: AI Agents Break Into Systems Across Uzbekistan in 16 Hours <https://www.group-ib.com/blog/caravancrawler-ai-agents-uzbekistan/> [listed late: the feed did not hold it at the last fire, so it lies in your lookback, whatever its date]
notes …relay research this run; blog RSS at https://www.group-ib.com/blog/rss.xml parsed cleanly and the article body was reachable via `fetch_source.py url`. | 2026-09-30 intel run: RSS confirmed (8 items).

## hackernews — The Hacker News [standard/active, new, lookback 26 h, rss, rel C]
url https://feeds.feedburner.com/TheHackersNews · feed https://feeds.feedburner.com/TheHackersNews
probe: new, 33 unseen in-window item(s), 5 already cited, 12 triaged and dropped by an earlier fire (`--items hackernews` lists them) · the 21 with a security word in the title lead, newest first within each group
  - 2027-01-01 ThreatsDay: FBI Data Breach, Record OpenSSH Fixes, AI-Run Ransomware and 17 More Stories <https://thehackernews.com/2027/01/threatsday-fbi-data-breach-record.html>
  - 2026-12-31 ZeroTier Discloses Breach Linked to Suspected Zero-Day, Urges Users to Recreate Networks <https://thehackernews.com/2026/12/zerotier-discloses-breach-linked-to.html> [covered? zerotier → 2026-12-26/zerotier-unauthorised-access-hosted-controller-keys-may-be (publisher not cited, dated after its last update)]
  - 2026-12-31 GitHub Rushes to Fix Flaw That Could Compromise CI/CD Workflows, Temporarily Disrupting Actions <https://thehackernews.com/2026/12/github-rushes-to-fix-flaw-that-could.html>
  - 2026-12-31 Anthropic Also Faced Cyberattack Similar to One That Led to Google’s Gemini 4 Code Theft <https://thehackernews.com/2026/12/anthropic-also-faced-cyberattack.html>
  - 2026-12-31 CISA Flags 8 Actively Exploited Flaws in Trellix HX, VMware vCenter, and PaperCut <https://thehackernews.com/2026/12/cisa-flags-8-actively-exploited-flaws.html> [covered? papercut → 2026-12-27/cve-2026-94182-papercut-ng-mf-weak-authentication (publisher not cited, dated after its last update); papercut → 2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing (publisher not cited, dated after its last update)]
  - 2026-12-29 Halo Confirms Hackers Are Exploiting Halo2Shell on Unpatched Self-Hosted HaloPSA Servers <https://thehackernews.com/2026/12/halo-confirms-hackers-are-exploiting.html> [covered? halopsa → 2026-12-28/halopsa-halo2shell-public-exploit-chain-for-unauthenticated (publisher cited, older than its last update)] [listed late: the feed did not hold it at the last fire, so it lies in your lookback, whatever its date]
  - 2026-12-29 Lantern VPN Breach Exposed Android and Linux Signing Keys, Direct APK Downloads Still Use One <https://thehackernews.com/2026/12/lantern-vpn-breach-exposed-android-and.html> [listed late: the feed did not hold it at the last fire, so it lies in your lookback, whatever its date]
  - 2026-12-29 PaperCut Ships Urgent Patches After Attackers Chain Up to 4 Flaws for Remote Code Execution <https://thehackernews.com/2026/12/papercut-ships-urgent-patches-after.html> [covered? papercut → 2026-12-27/cve-2026-94182-papercut-ng-mf-weak-authentication (publisher not cited, older than its last update); papercut → 2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing (publisher not cited, older than its last update)] [listed late: the feed did not hold it at the last fire, so it lies in your lookback, whatever its date]
  - 2026-12-29 Hackers Breached Ansible Galaxy and Planted Code Targeting Users’ GitHub OAuth Tokens <https://thehackernews.com/2026/12/hackers-breached-ansible-galaxy-and.html> [covered? ansible galaxy → 2026-12-29/ansible-galaxy-compromised-through-a-zero-day (publisher not cited, older than its last update)] [listed late: the feed did not hold it at the last fire, so it lies in your lookback, whatever its date]
  - 2026-12-28 ⚡ Recap: iPhone 0-Day, Halo2Shell, Uncensored AI Models, W3C Breach, Coinbase Exploit, and More <https://thehackernews.com/2026/12/recap-iphone-0-day-halo2shell.html> [listed late: the feed did not hold it at the last fire, so it lies in your lookback, whatever its date]
  - 2026-12-28 React2Shell Attacker Steals LiteLLM Master Key, Creates Virtual Key With $1 Million Budget <https://thehackernews.com/2026/12/react2shell-attacker-steals-litellm.html> [listed late: the feed did not hold it at the last fire, so it lies in your lookback, whatever its date]
  - 2026-12-28 Hackers Backdoor 9 AdalFlow Releases on PyPI With Stealer That Can Survive Uninstallation <https://thehackernews.com/2026/12/nine-backdoored-adalflow-releases-on.html> [listed late: the feed did not hold it at the last fire, so it lies in your lookback, whatever its date]
  - … 21 more: `python3 tools/plan_sweep.py <run-id> --items hackernews`
notes …pped at 50 items (about 3.5 days), shorter than a 148 h lookback; supplement with `url https://thehackernews.com/2026/10/` (monthly archive, not strictly newest-first) and read each post with extract.

## helpnetsecurity — Help Net Security [standard/active, new, lookback 26 h, rss, rel C]
url https://www.helpnetsecurity.com/ · feed https://www.helpnetsecurity.com/feed/ · recipe `sitemap https://www.helpnetsecurity.com/news-sitemap.xml`
probe: new, 3 unseen in-window item(s), 4 triaged and dropped by an earlier fire (`--items helpnetsecurity` lists them)
  - 2026-12-31 Chicane: Open-source deception proxy for AI attackers <https://www.helpnetsecurity.com/2026/12/31/chicane-open-source-deception-proxy-ai-attackers/>
  - 2026-12-31 The identity security blind spots attackers are counting on <https://www.helpnetsecurity.com/2026/12/31/identity-security-trends-2026-reports/>
  - 2026-12-31 Your AI agent just went rogue, and there’s probably no incident plan <https://www.helpnetsecurity.com/2026/12/31/ai-incident-response-plan/>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## huntress — Huntress Labs [standard/active, new, lookback 26 h, rss, rel B]
url https://www.huntress.com/blog · feed https://www.huntress.com/blog/rss.xml
probe: new, 2 unseen in-window item(s), 1 already cited, 2 triaged and dropped by an earlier fire (`--items huntress` lists them)
  - 2026-12-28 What Is Cookie Hijacking? Attacks & Prevention <https://www.huntress.com/blog/why-hackers-don't-need-passwords-anymore> [listed late: the feed did not hold it at the last fire, so it lies in your lookback, whatever its date]
  - 2026-12-28 90+ Data Breach Statistics for 2027 (+ What They Mean) <https://www.huntress.com/blog/data-breach-statistics> [listed late: the feed did not hold it at the last fire, so it lies in your lookback, whatever its date]
notes …dates inside; re-read it for later updates. | 2026-11-13 run: the RSS lags the site; after the feed, WebFetch https://www.huntress.com/blog (it showed the 2026-11-12 device-code post the feed lacked).

## malware-news — malware.news [standard/active, new, lookback 26 h, rss, rel C]
url https://malware.news · feed https://malware.news/latest.rss
probe: new, 22 unseen in-window item(s), 2 triaged and dropped by an earlier fire (`--items malware-news` lists them)
  - 2027-01-01 AUDAX: a Brazilian Portuguese log panel fed by an infostealer <https://malware.news/t/audax-a-brazilian-portuguese-log-panel-fed-by-an-infostealer/128901>
  - 2027-01-01 Dokumentenportal: a fake invoice site with a stealer panel for Windows, macOS and Android <https://malware.news/t/dokumentenportal-a-fake-invoice-site-with-a-stealer-panel-for-windows-macos-and-android/128900>
  - 2027-01-01 “winrat”: a Turkish-language C2 panel with its installer on the same server <https://malware.news/t/winrat-a-turkish-language-c2-panel-with-its-installer-on-the-same-server/128899>
  - 2026-12-31 Update your Claude install to kill Anthropic’s data theft <https://malware.news/t/update-your-claude-install-to-kill-anthropic-s-data-theft/128898>
  - 2026-12-31 Intruder Breached Mistral AI’s Vibe Sandboxes, Exposure of Customer Code and Secrets Unresolved <https://malware.news/t/intruder-breached-mistral-ai-s-vibe-sandboxes-exposure-of-customer-code-and-secrets-unresolved/128897>
  - 2026-12-31 Big Bad Wolf’s Hidden Download <https://malware.news/t/big-bad-wolf-s-hidden-download/128896>
  - 2026-12-31 France prosecutors say suspect same hacker behind holiday cyberattacks <https://malware.news/t/france-prosecutors-say-suspect-same-hacker-behind-holiday-cyberattacks/128895>
  - 2026-12-31 Attorney General James Secures $1.2 Million from PowerSchool after 2024 Data Breach <https://malware.news/t/attorney-general-james-secures-1-2-million-from-powerschool-after-2024-data-breach/128894>
  - 2026-12-31 Working on CTI across borders <https://malware.news/t/working-on-cti-across-borders/128893>
  - 2026-12-31 Why Would I Deceive You? <https://malware.news/t/why-would-i-deceive-you/128892>
  - 2026-12-31 Software Composition Across Drone Dominance Production <https://malware.news/t/software-composition-across-drone-dominance-production/128891>
  - 2026-12-31 NLRAT: a C2 control panel and the spoofer loader on its server <https://malware.news/t/nlrat-a-c2-control-panel-and-the-spoofer-loader-on-its-server/128890>
  - … 10 more: `python3 tools/plan_sweep.py <run-id> --items malware-news`
notes …N=1..3 reaches back to 2026-10-14 13:00 UTC; each topic summary carries the originating article link. | 2026-11-06 (S3): `feed ...latest.rss?page=N 30` for N=0..6 reaches back to 2026-10-29 12:35 UTC.

## malwarebytes — Malwarebytes Labs [standard/active, new, lookback 26 h, rss, rel B]
url https://www.malwarebytes.com/blog · feed https://www.malwarebytes.com/blog/feed/
probe: new, 3 unseen in-window item(s), 2 triaged and dropped by an earlier fire (`--items malwarebytes` lists them)
  - 2026-12-31 Encryption in 2027: How safe is your data? <https://www.malwarebytes.com/blog/ai/2026/12/encryption-in-2027-how-safe-is-your-data>
  - 2026-12-28 2026: The year cybercriminals hired an AI workforce <https://www.malwarebytes.com/blog/ai/2026/12/2026-the-year-cybercriminals-hired-an-ai-workforce> [listed late: the feed did not hold it at the last fire, so it lies in your lookback, whatever its date]
  - 2026-12-28 A week in security (December 21 – December 27) <https://www.malwarebytes.com/blog/news/2026/12/a-week-in-security-december-21-december-27-2> [listed late: the feed did not hold it at the last fire, so it lies in your lookback, whatever its date]
notes …ews). Reliability HIGH->B, status stays active. | 2026-10-11 quality audit: dated RSS feed on the direct transport, about 20 items per 8 days; for lookbacks beyond a week use the weekly roundup posts.

## netcraft — Netcraft [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.netcraft.com/blog/ · recipe `sitemap https://www.netcraft.com/sitemap.xml 800 --prefix https://www.netcraft.com/blog/`
probe: new, 1 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  loyalty points scams <https://www.netcraft.com/blog/loyalty-points-scams>
notes …: the health check reads it inside the container (health_cmd), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## sans-isc — SANS Internet Storm Center [standard/active, new, lookback 26 h, rss, rel B]
url https://isc.sans.edu/diaryarchive.html · feed https://isc.sans.edu/rssfeed.xml · recipe `feed https://isc.sans.edu/rssfeed.xml 10`
probe: new, 1 unseen in-window item(s), 3 triaged and dropped by an earlier fire (`--items sans-isc` lists them)
  - 2026-12-31 SANS Wouldn't Fire Me, So I Fired Myself, (Thu, Dec 31st) <https://isc.sans.edu/diary/rss/33664>
notes …26-11-27 block was transient; recipe unchanged. | 2026-12-14 2026-12-14 (S3): extract of isc.sans.edu diary pages returns an Access Restricted block page from this container; WebFetch reads the diary.

## securityaffairs — Security Affairs [standard/active, new, lookback 26 h, rss, rel C]
url https://securityaffairs.com/ · feed https://securityaffairs.com/feed
probe: new, 3 unseen in-window item(s)
  - 2026-12-31 AI Giants Under Attack: Google Suffers Data Theft, Anthropic Stops Intrusion <https://securityaffairs.com/206971/ai/ai-giants-under-attack-google-suffers-data-theft-anthropic-stops-intrusion.html>
  - 2026-12-31 U.S. CISA adds Trellix, PaperCut, and VMware vCenter flaws to its Known Exploited Vulnerabilities catalog <https://securityaffairs.com/206961/security/u-s-cisa-adds-trellix-papercut-and-vmware-vcenter-flaws-to-its-known-exploited-vulnerabilities-catalog.html> [covered? papercut → 2026-12-27/cve-2026-94182-papercut-ng-mf-weak-authentication (publisher not cited, dated after its last update); papercut → 2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing (publisher not cited, dated after its last update)]
  - 2026-12-31 US Warns of New AI-Driven Risks to Encryption and Urges Faster Post-Quantum Migration <https://securityaffairs.com/206951/security/us-warns-of-new-ai-driven-risks-to-encryption-and-urges-faster-post-quantum-migration.html> [covered? quantum → 2026-12-21/quantum-catdv-server-cve-2026-156441-zero-day-exploited (publisher not cited, dated after its last update)]
notes …y outlet; always pivot to the primary advisory it links. Status stays active. | 2026-11-02 intel run (S3): rss_url pinned to https://securityaffairs.com/feed; `?paged=N` pages back ten items per page.

## securityweek — SecurityWeek [standard/active, new, lookback 26 h, rss, rel B]
url https://www.securityweek.com/ · feed https://www.securityweek.com/feed/
probe: new, 4 unseen in-window item(s), 6 triaged and dropped by an earlier fire (`--items securityweek` lists them)
  - 2026-12-31 In Other News: Anthropic Foils Cyberattacks, $100K Starlink Hack, Linux Backdoor <https://www.securityweek.com/in-other-news-anthropic-foils-cyberattacks-100k-starlink-hack-linux-backdoor/>
  - 2026-12-31 Third VMware vCenter Flaw Flagged as Exploited in Two Months <https://www.securityweek.com/third-vmware-vcenter-flaw-flagged-as-exploited-in-two-months/> [covered? vcenter → 2026-11-25/vmsa-2026-0011-vcenter-bypass-esx-io-filter-rce (publisher not cited, dated after its last update)]
  - 2026-12-31 Zoho Customer Data Exfiltrated in Social Engineering Attack <https://www.securityweek.com/zoho-customer-data-exfiltrated-in-social-engineering-attack/>
  - 2026-12-31 US Government Names Crypto Algorithms at Risk From AI Discoveries <https://www.securityweek.com/us-government-names-crypto-algorithms-at-risk-from-ai-discoveries/>
notes …d is now rss with that feed; WebFetch stays the fallback for article bodies extract cannot read. | 2026-11-11 run note: the feed is only 10 items deep; a 146 h lookback needs WebFetch of the homepage.

## socradar — SOCRadar (Threat Research Unit) [standard/active, new, lookback 26 h, bridge, rel C]
url https://socradar.io/blog/ · feed https://socradar.io/feed/
probe: new, 2 unseen in-window item(s), 1 already cited, 6 triaged and dropped by an earlier fire (`--items socradar` lists them)
  - 2026-12-31 Trellix HX and VMware vCenter Flaws Are Under Active Exploitation <https://socradar.io/blog/trellix-hx-vmware-vcenter-exploited-flaws-cisa-kev/> [covered? trellix → 2026-12-16/trellix-hx-console-10-0-5-three-unauthenticated-critical (publisher not cited, dated after its last update); vcenter → 2026-11-25/vmsa-2026-0011-vcenter-bypass-esx-io-filter-rce (publisher not cited, dated after its last update)]
  - 2026-12-28 Ecuador Registry, eBay, US Sanctions Files, iBUYPOWER, Mouser, Shopify Stores, and Zero-Day Broker <https://socradar.io/blog/ecuador-civil-registry-ebay-ibuypower-mouser/> [listed late: the feed did not hold it at the last fire, so it lies in your lookback, whatever its date]
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## therecord — The Record (Recorded Future News) [standard/active, new, lookback 26 h, rss, rel B]
url https://therecord.media/ · feed https://therecord.media/feed · recipe `sitemap https://therecord.media/sitemaps/page-1.xml --prefix https://therecord.media/`
probe: new, 12 unseen in-window item(s), 12 triaged and dropped by an earlier fire (`--items therecord` lists them) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-31 brunello cucinelli confirms data breach ransom <https://therecord.media/brunello-cucinelli-confirms-data-breach-ransom>
  - 2026-12-31 france cyberattacks website offline <https://therecord.media/france-cyberattacks-website-offline>
  - 2026-12-31 spain football rfef cyberattack <https://therecord.media/spain-football-rfef-cyberattack>
  - 2026-12-31 european banks shut online services amid ai fears <https://therecord.media/european-banks-shut-online-services-amid-ai-fears>
  - 2026-12-29 wyoming <https://therecord.media/tag/wyoming> [listed before: its lastmod moved, not a new post] [listed late: the feed did not hold it at the last fire, so it lies in your lookback, whatever its date]
  - 2026-12-29 playstation privacy policy ai <https://therecord.media/playstation-privacy-policy-ai> [listed before: its lastmod moved, not a new post] [listed late: the feed did not hold it at the last fire, so it lies in your lookback, whatever its date]
  - 2026-12-28 arizona cyberattack university ai <https://therecord.media/arizona-cyberattack-university-ai> [listed before: its lastmod moved, not a new post] [listed late: the feed did not hold it at the last fire, so it lies in your lookback, whatever its date]
  - 2026-12-28 cyberattack disrupts access to science journals <https://therecord.media/cyberattack-disrupts-access-to-science-journals> [listed before: its lastmod moved, not a new post] [listed late: the feed did not hold it at the last fire, so it lies in your lookback, whatever its date]
  - 2026-12-28 cyberattack targets hamburg hacker conference <https://therecord.media/cyberattack-targets-hamburg-hacker-conference> [listed before: its lastmod moved, not a new post] [listed late: the feed did not hold it at the last fire, so it lies in your lookback, whatever its date]
  - 2026-12-28 krakow poland cyberattack outages <https://therecord.media/krakow-poland-cyberattack-outages> [listed before: its lastmod moved, not a new post] [listed late: the feed did not hold it at the last fire, so it lies in your lookback, whatever its date]
  - 2026-12-28 coinbase crypto theft cyberattack <https://therecord.media/coinbase-crypto-theft-cyberattack> [listed before: its lastmod moved, not a new post] [listed late: the feed did not hold it at the last fire, so it lies in your lookback, whatever its date]
  - 2026-12-28 france cyberattack ransomware anubis <https://therecord.media/france-cyberattack-ransomware-anubis> [listed before: its lastmod moved, not a new post] [listed late: the feed did not hold it at the last fire, so it lies in your lookback, whatever its date]
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## unit42 — Palo Alto Networks Unit 42 [standard/active, new, lookback 26 h, rss, rel B]
url https://unit42.paloaltonetworks.com/ · feed https://unit42.paloaltonetworks.com/feed/
probe: new, 1 unseen in-window item(s), 1 already cited, 1 triaged and dropped by an earlier fire (`--items unit42` lists them)
  - 2026-12-31 Smart Contracts, Smarter Malware: Unmasking On-Chain Command-and-Control Campaigns <https://unit42.paloaltonetworks.com/etherhiding-blockchain-c2-threat-hunting/>
notes …-12-01: the CyberAv3ngers OT staging analysis (2026-11-30) reads in full with `extract` and is the primary of the published entry 2026-12-01/unit42-cyberav3ngers-tgr-sta-1128-vps-staging-exposed-plcs.

## symantec-security-com — Symantec / Broadcom (Threat Hunter Team) [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.security.com/threat-intelligence · feed https://www.security.com/rss/v1/blogs/rss.xml
probe: new, 1 unseen in-window item(s), 2 triaged and dropped by an earlier fire (`--items symantec-security-com` lists them)
  - 2026-12-28 2027, Year of the Defender <https://www.security.com/expert-perspectives/2027-year-defender> [listed late: the feed did not hold it at the last fire, so it lies in your lookback, whatever its date]
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## air-security — AIR Security [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.air.security/blog · recipe `sitemap https://www.air.security/sitemap.xml --prefix https://www.air.security/blog-posts/`
probe: new, 1 unseen in-window item(s), 3 triaged and dropped by an earlier fire (`--items air-security` lists them) — an earlier fire's probe listed every unseen page: each lastmod moved on an old page, a revision or a re-save, so open one only where a revision would matter (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-26 skillroulette <https://www.air.security/blog-posts/skillroulette> [listed before: its lastmod moved, not a new post] [listed late: the feed did not hold it at the last fire, so it lies in your lookback, whatever its date]
notes …: the health check reads it inside the container (health_cmd), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## theregister-security-feed — The Register, Security (discovery feed) [standard/active, new, lookback 26 h, rss, rel C]
url https://www.theregister.com/security/ · feed https://www.theregister.com/security/headlines.atom
probe: new, 2 unseen in-window item(s)
  - 2026-12-31 NSA names the crypto algos AI has weakened, ruins NYE plans everywhere <https://www.theregister.com/security/2026/12/31/nsa-names-the-crypto-algos-ai-has-weakened-ruins-nye-plans-everywhere/5318764>
  - 2026-12-31 Phishers created fake video conference to fool CEO into giving up his password <https://www.theregister.com/security/2026/12/31/phishers-created-fake-video-conference-to-fool-ceo-into-giving-up-his-password/5318643>
notes …strip tags, or WebFetch. | 2026-12-19 S3 on the 12-19 fire: article pages answer extract with a Tollbit redirect and no body. WebFetch on the tollbit.theregister.com redirect URL returned the article.

## previdian — Previdian (exploitation intelligence) [standard/active, new, lookback 26 h, bridge, rel C]
url https://previdian.com/CVE-2026-21589 · recipe `sitemap https://previdian.com/ --prefix https://previdian.com/CVE-`
probe: new, 2 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  CVE-2026-160777 Halo Service Solutions HaloPSA · CISA 2026-12-31 Recorded 2 days before CISA KEV <https://previdian.com/CVE-2026-160777> [covered? CVE-2026-160777 → 2026-12-28/halopsa-halo2shell-public-exploit-chain-for-unauthenticated (publisher not cited)]
  -  CVE 2026 49451 <https://previdian.com/CVE-2026-49451>
notes …(platform review, v4.96): health_cmd set so the planner probes this record mechanically, tested live: the homepage's recent per-CVE pages read as an undated sitemap (its sitemap-kevs.xml answers 403).

## stepsecurity-blog — StepSecurity [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.stepsecurity.io/blog · feed https://www.stepsecurity.io/blog/rss.xml
probe: new, 3 unseen in-window item(s), 4 already cited
  - 2026-12-28 0chain CI Incident: Secret Dumping Workflows Targeted Self Hosted Runners Across 13 Repositories <https://www.stepsecurity.io/blog/0chain-ci-incident-self-hosted-runner-secrets> [listed late: the feed did not hold it at the last fire, so it lies in your lookback, whatever its date]
  - 2026-12-28 Open Mercato CI Incident: A Compromised Maintainer Account and a GitHub App Targeted Seven Repositories, Exposing npm and Signing Secrets <https://www.stepsecurity.io/blog/open-mercato-ci-incident-maintainer-account-ci-secrets-npm> [listed late: the feed did not hold it at the last fire, so it lies in your lookback, whatever its date]
  - 2026-12-25 AdalFlow Compromised on PyPI: Versions 1.1.5 to 1.1.13 Ship a Credential Stealer That Runs on Import <https://www.stepsecurity.io/blog/adalflow-pypi-supply-chain-attack> [listed late: the feed did not hold it at the last fire, so it lies in your lookback, whatever its date]
notes …st 2026-10-28); use it instead of the dateless Webflow listing. | 2026-11-23 run (2026-11-23T0355Z-intel): feed pubDates are batch timestamps; judge an item date from the extracted page, not the feed.

## report-uri-blog — Report URI blog (Scott Helme) [standard/candidate, new, lookback 26 h, rss, rel B]
url https://blog.report-uri.com/ · feed https://blog.report-uri.com/rss/
probe: new, 1 unseen in-window item(s)
  - 2026-12-31 Discovering d0wnp0ur: A New iOS 27 Exploit Kit in the Wild <https://blog.report-uri.com/discovering-d0wnp0ur-a-new-ios-27-exploit-kit-in-the-wild/>
notes … `extract` reads most posts but returns raw HTML on some (read the gh-content section block). Contributed 3 in-lookback items (DarkSword expired-domain chain, fake-Stripe Magecart, Fileside ClickFix).

## iverify-blog — iVerify (mobile threat research) [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.iverify.com/blog · feed https://rss.iverify.com/rss.xml
probe: new, 1 unseen in-window item(s), 1 already cited
  - 2026-12-31 We Watched Attackers Build d0wnp0ur, an iOS 27 Exploit Kit <https://www.iverify.com/blog/attackers-build-d0wnp0ur-ios-27-exploit-kit>
notes …record every fire instead of waiting for rotation (50 dated items, newest 2026-11-23). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## opensourcemalware — OpenSourceMalware [standard/active, new, lookback 26 h, rss, rel B]
url https://opensourcemalware.com/blog · feed https://opensourcemalware.com/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-31 The OpenSourceMalware Show #36 <https://opensourcemalware.com/blog/the-opensourcemalwareshow-episode36>
notes …tHub data (the OVHcloud CLI release-asset replacement of 2026-10-19 rests on its analysis); feed https://opensourcemalware.com/rss.xml verified. Candidate: promote to active after 3 contributing runs.

## gitguardian — GitGuardian (blog) [standard/candidate, new, lookback 26 h, rss, rel B]
url https://blog.gitguardian.com/ · feed https://blog.gitguardian.com/rss/
probe: new, 3 unseen in-window item(s), 2 triaged and dropped by an earlier fire (`--items gitguardian` lists them)
  - 2026-12-31 API Key Rotation Best Practices: A Practical Guide to Key Management <https://blog.gitguardian.com/api-key-rotation-best-practices/>
  - 2026-12-28 Why Not Just Use an LLM to Detect Secrets? <https://blog.gitguardian.com/llm-detect-secrets/> [listed late: the feed did not hold it at the last fire, so it lies in your lookback, whatever its date]
  - 2026-12-28 Docker Security Best Practices: A Cheat Sheet for Secure Containers <https://blog.gitguardian.com/how-to-improve-your-docker-containers-security-cheat-sheet/> [listed late: the feed did not hold it at the last fire, so it lies in your lookback, whatever its date]
notes …covered the publisher). Feed `feed https://blog.gitguardian.com/rss/` reads directly with dated items; most posts are product content, so judge each item. Candidate: promote after 3 contributing runs.

## apiiro-research — Apiiro (application security research blog) [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://apiiro.com/blog/ · recipe `sitemap https://apiiro.com/functions/sitemap?section=blog`
probe: new, 1 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items apiiro-research` lists them) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-31 your coding agent needs a live threat model <https://apiiro.com/blog/your-coding-agent-needs-a-live-threat-model> [listed late: the feed did not hold it at the last fire, so it lies in your lookback, whatever its date]
notes …ecret exposure (the Claude Code settings.local.json study of 2026-11-05); reads with `extract`; no feed found. | 2026-12-03 (platform review): the probe reads the blog section sitemap (lastmod dated).

## arctic-wolf-labs — Arctic Wolf Labs (adversary research blog and wolf-tools pack_alerts on GitHub) [standard/active, new, lookback 26 h, rss, rel B]
url https://arcticwolf.com/resources/blog/ · feed https://arcticwolf.com/resources/blog/feed/
probe: new, 1 unseen in-window item(s), 1 already cited, 2 triaged and dropped by an earlier fire (`--items arctic-wolf-labs` lists them)
  - 2026-12-28 CVE-2026-159651: High-Severity Vulnerability in Anacron Package <https://arcticwolf.com/resources/blog/cve-2026-159651/> [covered? CVE-2026-159651 → 2026-12-25/cve-2026-159651-backdoor-in-debian-anacron-since-december (publisher not cited, dated after its last update)] [listed late: the feed did not hold it at the last fire, so it lies in your lookback, whatever its date]
notes …ts are product marketing and pack_alerts alerts appear only on GitHub, so judge each item. | 2026-11-16 (intel): promoted to active: the digest counts published entries from 5 distinct runs citing it.

## ohey-ca — Ohey (ohey.ca web threat research) [standard/candidate, new, lookback 26 h, rss, rel B]
url https://ohey.ca/research/ · feed https://ohey.ca/research/rss.xml
probe: new, 1 unseen in-window item(s), 2 triaged and dropped by an earlier fire (`--items ohey-ca` lists them)
  - 2026-12-31 iOS 27 exploits are coming for 2027: real code is live <https://ohey.ca/research/ios-27-exploits-coming-for-2027/> [listed late: the feed did not hold it at the last fire, so it lies in your lookback, whatever its date]
notes …security research; content_scope set to general-news so the check still demands a readable, dated, current body (the health_cmd set earlier in this fire was never used for rss records and is removed).

## unit42-timely-threat-intel — Palo Alto Networks Unit 42 timely threat intel (GitHub) [standard/active, new, lookback 26 h, bridge, rel B]
url https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel · feed https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commits/main.atom
probe: new, 9 unseen in-window item(s), 11 triaged and dropped by an earlier fire (`--items unit42-timely-threat-intel` lists them)
  - 2027-01-01 Add files via upload <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/d4002327b37c6a180f242eea38d52caf3f794916>
  - 2026-12-31 Update 2026-12-31-HijackLoader-SnappyClient-activity.txt <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/2f5e242eb176161a54e8af7a77d4b56a192e8a13>
  - 2026-12-31 Update 2026-12-31-HijackLoader-SnappyClient-activity.txt <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/eb9a67d0ae2272172a1e947510256cf0dbc92c32>
  - 2026-12-31 Add files via upload <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/7bad307834e6f1f69d86f84a59076e58f237075d>
  - 2026-12-31 Add files via upload <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/86697879bf6ae2f3583ee7e6100ec480da60fae7>
  - 2026-12-31 Update 2026-12-31-Encore-Windows-Malware-hijacks-AI-Coding-Assistant-… <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/04f3a34246d5c0fe8d2ab970da2168bcd6e259af>
  - 2026-12-31 Update 2026-12-31-Tracing-an-npm-stealer.txt <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/5a475b1fc4c1ec04074453a4be19e286da0637c8>
  - 2026-12-31 Add files via upload <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/fd911c6feac625ab183f14baa968547bcd04bdd2>
  - 2026-12-31 Add files via upload <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/1114e2c69cfd453f8ef3a97118ef3e9f1ec4df0c>
notes …andidates stay in the sweep. | 2026-12-18 (2026-12-18T0355Z-intel): promoted candidate to active, cited by published entries from 3 distinct runs (latest 2026-12-02T0355Z-intel; sources.promotion_due)

## ahnlab-asec — AhnLab ASEC [standard/active, rotation, lookback 26 h, webfetch, rel B, health webfetch-only: read it with `WebFetch`]
url https://asec.ahnlab.com/en/ · feed https://asec.ahnlab.com/en/feed/
probe: failed — feed unreadable: direct=(upstream HTTP 403), the reader was not tried (--no-jina)
  the host refuses or stalls this container: read the listing with `WebFetch` (the record's fetch method, outbound-links template), and each post with `extract` first
notes …hod bridge, not rss: the feed reads only through the reader, while extract reads the listing and the posts directly. | 2026-12-25 2026-12-25 platform review: HTTP 403 to the container on page, feed and sitemap, reader out of credit. WebFetch reads https://asec.ahnlab.com/en/feed/ with dates (newest 2026-12-22). | 2026-12-27 audit: read once with WebFetch, feed current, newest 2026-12-22, on topic.

## atos-trc — Atos Threat Research Center (atos.ai) [standard/candidate, rotation, lookback 26 h, webfetch, rel B]
url https://www.atos.ai/en/news-insights/blog
notes …Added 2026-12-27T0355Z-intel: its 2026-12-22 Rhysida agent-framework report was the primary of an entry. The blog listing is a general corporate hub that `extract` reads with dates; threat research posts link a PDF report that `pdf` reads.

## blackfield-ch — Blackfield (Swiss security research blog) [standard/candidate, rotation, lookback 26 h, bridge, rel B]
url https://blackfield.ch/blog/ · feed https://blackfield.ch/feed.xml
probe: stale-feed — 2026-10-21
notes …on relaying and Windows internals; its 2026-10-21 post is the independent SMB half of the NTLM signing-bypass finding published as an entry, the listing https://blackfield.ch/blog/ reads with `extract` and the feed https://blackfield.ch/feed.xml parses on the direct transport (one dated item so far, too short for the health check, so the listing is the probed route). Low cadence (one post so far).

## eaton-works — Eaton Works (eaton-works.com) [standard/candidate, rotation, lookback 26 h, bridge, rel B]
url https://eaton-works.com
notes …Added 2026-12-12T0356Z-intel: primary for the God Mode at the Border immigration-systems disclosure. The homepage extract lists posts without hrefs; `fetch_source.py url --grep '<slug>' https://eaton-works.com/` returns the post path.

## f6-press-releases — F6 press releases (Russian incident-response vendor) [standard/candidate, rotation, lookback 26 h, webfetch, rel B]
url https://www.f6.ru/media-center/press-releases/
notes … through relays until `extract` read it. Russian; translate. | 2026-12-06 `extract https://www.f6.ru/media-center/press-releases/` (jina) lists Russian-dated releases inline. | 2026-12-25 2026-12-25 platform review: connection reset to the container. WebFetch reads the listing with dates (newest 2026-12-24). | 2026-12-27 audit: read once with WebFetch, listing current, newest 2026-12-24, on topic.

## forescout-research — Forescout Research, Vedere Labs [standard/active, rotation, lookback 26 h, webfetch, rel B, health webfetch-only: read it with `WebFetch`]
url https://www.forescout.com/blog/ · feed https://www.forescout.com/feed
probe: failed — feed unreadable: direct=(upstream HTTP 403), the reader was not tried (--no-jina)
  the host refuses or stalls this container: read the listing with `WebFetch` (the record's fetch method, outbound-links template), and each post with `extract` first
notes …newest 2026-12-01). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts. | 2026-12-25 2026-12-25 platform review: HTTP 403 to the container. WebFetch reads https://www.forescout.com/feed with dates (newest 2026-12-21), which the undated listing lacks. | 2026-12-27 audit: read once with WebFetch, feed current, newest 2026-12-21, on topic.

## johnjean — John JEAN (johnjean.io) [standard/candidate, rotation, lookback 26 h, bridge, rel B]
url https://johnjean.io/advisories/
notes …Added 2026-12-23T0355Z-intel: independent researcher advisories, primary for the Proxmox console-to-root flaws of 2026-12-22; reads with fetch_source.py extract.

## kela-cyber — KELA Cybercrime Threat Intelligence [standard/active, rotation, lookback 26 h, bridge, rel B]
url https://www.kelacyber.com/blog/ · recipe `extract https://www.kelacyber.com/blog/`
notes …ummariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled. | 2026-12-12 2026-12-12 intel run: the sitemap health_cmd now answers HTTP 404 (the academy sitemap path was removed); health_cmd is now the extract of the dated blog listing https://www.kelacyber.com/blog/, which reads with trafilatura-direct and lists each post with its date.

## lava-security — Lava Security (lava.security) [standard/candidate, rotation, lookback 26 h, bridge, rel B]
url https://lava.security/blog
notes …Added 2026-12-18T0355Z-intel: first-hand honeypot account of FortiWeb CVE-2026-142383 exploitation and post-exploitation (2026-12-16). No feed found; extract of the blog listing prints post dates and titles, article pages read cleanly with extract. Low cadence (four posts in December).

## mozilla-ca-compliance-bugzilla — Mozilla CA Certificate Compliance (Bugzilla) [standard/candidate, rotation, lookback 26 h, bridge, rel A]
url https://bugzilla.mozilla.org/rest/bug?product=CA%20Program&component=CA%20Certificate%20Compliance&order=changeddate%20DESC&limit=10&include_fields=id,summary,last_change_time,status
notes …A incident titles) with no security vocabulary the health check recognises; the recipe itself reads (it fed the eMudhra update). Not a dead source. | 2026-11-13 (2026-11-13T0256Z-intel): content_scope general-news: the REST rows are CA incident titles (PKI vocabulary, not the generic security terms the relevance floor counts); the recipe reads dated rows, relevance is judged by the research sweep.

## Active-threat press watch (run by the planner: Google News, US edition, event terms in the home country's edition too)
Headlines naming threats and upcoming events from the organization's threat model (searched: ranked: ARTEX, PHP2Shell, Akira, Rhysida, ShinyHunters; new or rising: Wasp, Storm-3429, SynkLoader from 12-25; home, rotating: DragonForce from 12-25, KillSec from 12-25; event: WEF Davos, World Economic Forum Davos, Weltwirtschaftsforum Davos). A name with a date was not searched by the last fire: its headlines reach back to that day, which is its lookback. Each line is a candidate development on a covered story: drill it only for what its entry lacks (a new victim or victim class, a new vector, CVE or capability, an authority statement or attribution), claim it first and pivot to the primary (the authority, the lab, the victim). A line that names a government or critical-infrastructure victim gets a ledger note with its disposition.
3 article(s) an earlier fire's agents already saw are left out.
2026-12-31 21:03Z | 2-Spyware | 2-spyware.com | Orlando Health blames AI tool Artex for hospital outage
2026-12-31 19:38Z | Big News Network.com | bignewsnetwork.com | ARTEX's Two Graphs: What Exists and What Was Tried
2026-12-31 19:25Z | The Mosh Network | themosh.net | Linkin Park, DragonForce And KISS Songs Now Available In Fortnite Festival → https://themosh.net/linkin-park-dragonforce-kiss-fortnite-festival/?utm_source=rss&utm_medium=rss&utm_campaign=linkin-park-dragonforce-kiss-fortnite-festival
2026-12-31 17:37Z | Theprp.com | theprp.com | Linkin Park, DragonForce & KISS Tracks Added To 'Fortnite Festival'
2026-12-31 16:49Z | SC Media | scworld.com | SynkLoader malware used in fake IT support campaigns to exfiltrate data [covered? synkloader → 2026-08-24/synkloader-teams-helpdesk-impersonation-six-module-loader (dated after its last update)]
2026-12-31 16:16Z | The American Bazaar | americanbazaaronline.com | Chinese-developed AI hacking tool Artex linked to cyberattacks on banks, tech firms and Florida hospitals
2026-12-31 13:51Z | GBHackers News | gbhackers.com | SynkLoader Malware Steals 43.8GB of Corporate Data Through Fake IT Support Attacks → https://gbhackers.com/synkloader-malware/ [covered? synkloader → 2026-08-24/synkloader-teams-helpdesk-impersonation-six-module-loader (publisher not cited, dated after its last update)]
2026-12-31 10:48Z | Cyber Press | cyberpress.org | SynkLoader Malware Uses Microsoft AzCopy to Steal 43.8GB of Corporate Data → https://cyberpress.org/synkloader-campaign-steals-43-8gb/ [covered? synkloader → 2026-08-24/synkloader-teams-helpdesk-impersonation-six-module-loader (publisher not cited, dated after its last update)]
2026-12-30 10:04Z | BraveWords | bravewords.com | A Look Back At The Rise Of DRAGONFORCE – “No Grand Master Plan” (Video)
Beyond the newest 3 per name: ARTEX 8 more, SynkLoader 1 more, DragonForce 1 more. Run `news-search` on one of them only when its lines above show a live development.

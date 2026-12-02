# Slice S3 — 45 records (window 24 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, unseen by any entry: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row).

## akamai-sirt — Akamai Security Intelligence Group [standard/active, new, lookback 24 h, rss, rel B]
url https://feeds.feedburner.com/akamai/blog
probe: new, 1 unseen in-window item(s)
  - 2026-12-01 Our Vision for Securing the AI Agents Your Business Builds and Your People Use <https://www.akamai.com/blog/security/2026/dec/vision-securing-ai-agents-business-builds-people-use>
notes …only a 1.7 KB fragment of a post body; use WebFetch for full Akamai post bodies. | 2026-10-17 (2026-10-17T0256Z-intel): S3: extract returned a full 10 KB post body; try extract first, WebFetch second.

## checkpoint-research — Check Point Research [standard/active, new, lookback 57 h, rss, rel B]
url https://research.checkpoint.com/ · feed https://research.checkpoint.com/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-11-30 30th November – Threat Intelligence Report <https://research.checkpoint.com/2026/30th-november-threat-intelligence-report/>
notes … rss_url pinned to https://research.checkpoint.com/feed/ (fetch_method is rss but the feed lived only in the notes, so it never reached the research slice). (2026-09-29 operator-directed setup review)

## crowdstrike — CrowdStrike Threat Research [standard/active, new, lookback 24 h, rss, rel B]
url https://www.crowdstrike.com/blog/category/counter-adversary-operations/ · feed https://www.crowdstrike.com/en-us/blog/feed/
probe: new, 3 unseen in-window item(s)
  - 2026-12-01 CrowdStrike Secures AI Agents and the AWS Workloads Behind Them <https://www.crowdstrike.com/en-us/blog/crowdstrike-secures-ai-agents-and-aws-workloads/>
  - 2026-12-01 Inside the Agents of Chaos Challenge: Winners, Insights, and Lessons Learned <https://www.crowdstrike.com/en-us/blog/crowdstrike-agents-of-chaos-challenge-winners-and-findings/>
  - 2026-12-01 How Session Token Theft Works and How CrowdStrike Stops It <https://www.crowdstrike.com/en-us/blog/how-session-token-theft-works-how-crowdstrike-stops-it/>
notes …9Z-audit): The feed is only about 10 items deep (about 3 days); check an article's JSON-LD datePublished with `url --direct`, because trafilatura's date on the category page is the last-modified date.

## cyberscoop — CyberScoop [standard/active, new, lookback 57 h, rss, rel B]
url https://cyberscoop.com/ · feed https://cyberscoop.com/feed/
probe: new, 9 unseen in-window item(s)
  - 2026-12-01 AI hacking frameworks are speeding up cyberattacks in every corner of the world <https://cyberscoop.com/cisa-guide-agentic-offensive-frameworks-ai-cyberattacks/>
  - 2026-12-01 Bipartisan lawmakers press ID verification companies on Nexus breach <https://cyberscoop.com/bipartisan-lawmakers-press-id-verification-companies-on-nexus-breach/>
  - 2026-12-01 FBI’s Countershift cyber campaign focuses on thwarting attackers’ use of AI tools <https://cyberscoop.com/fbi-countershift-cyber-campaign-artex-ai/>
  - 2026-12-01 Apparent Azerbaijan government-linked hackers target political prisoners’ spouses, think tank with malware <https://cyberscoop.com/azerbaijani-hackers-protopterus-malware-political-prisoners/>
  - 2026-12-01 Anthropic’s quantum research is a reason to pay attention, not a reason to worry <https://cyberscoop.com/anthropic-claude-post-quantum-encryption-research/>
  - 2026-11-30 British man sentenced to more than 14 years in Com network sextortion case <https://cyberscoop.com/beau-jack-mensforth-the-com-sextortion-sentencing/>
  - 2026-11-30 Anthropic announces six-week delay for latest frontier model to address security <https://cyberscoop.com/anthropic-delays-frontier-ai-model-safety-safeguards/>
  - 2026-11-30 College Board limits services as it investigates security incident <https://cyberscoop.com/college-board-data-breach-ai-tool-artex/>
  - 2026-11-30 Train as you fight: Why government cyber readiness must be practiced, not assumed <https://cyberscoop.com/government-cyber-readiness-realistic-exercises/>
notes …26-09-29: rss_url pinned to https://cyberscoop.com/feed/ (fetch_method is rss but the feed lived only in the notes, so it never reached the research slice). (2026-09-29 operator-directed setup review)

## darkreading — Dark Reading [standard/active, new, lookback 33 h, rss, rel C]
url https://www.darkreading.com/rss.xml
probe: new, 4 unseen in-window item(s)
  - 2026-12-02 API Security Weaknesses Trigger Massive Welfare Fraud in South Africa <https://www.darkreading.com/cyberattacks-data-breaches/api-security-weaknesses-massive-welfare-fraud-south-africa>
  - 2026-12-01 Canada Spots AI Threats to Government Networks <https://www.darkreading.com/cyber-risk/canada-ai-threats-government-networks>
  - 2026-12-01 ArtexPot Looks to Turn Tables on AI Pen Testing Tool <https://www.darkreading.com/cybersecurity-operations/artexpot-turns-tables-ai-pen-testing-tool>
  - 2026-12-01 Pro-Iran Adversary Builds Attack Platform to Target US Water Systems <https://www.darkreading.com/threat-intelligence/iran-adversary-attack-us-water-systems>
notes …se the feed and pivot to the named primaries instead. | 2026-11-23 run (2026-11-23T0355Z-intel): extract falls through to the metered reader rung; prefer the feed item text where it carries the story.

## group-ib — Group-IB [standard/active, new, lookback 33 h, rss, rel B]
url https://www.group-ib.com/blog/ · feed https://www.group-ib.com/blog/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-01 2027 Cybersecurity Predictions By Dmitry Volkov, CEO of Group-IB <https://www.group-ib.com/blog/cybersecurity-predictions-2027/>
notes …relay research this run; blog RSS at https://www.group-ib.com/blog/rss.xml parsed cleanly and the article body was reachable via `fetch_source.py url`. | 2026-09-30 intel run: RSS confirmed (8 items).

## hackernews — The Hacker News [standard/active, new, lookback 24 h, rss, rel C]
url https://feeds.feedburner.com/TheHackersNews · feed https://feeds.feedburner.com/TheHackersNews
probe: new, 6 unseen in-window item(s), 1 already cited
  - 2026-12-02 Foundational Doesn't Mean Easy: The Security Questions Business Leaders Should Ask About AI <https://thehackernews.com/2026/12/foundational-doesnt-mean-easy-security.html>
  - 2026-12-02 New TZRat Android Malware Silently Hijacks Phones and Streams Victims' Screens <https://thehackernews.com/2026/12/new-tzrat-android-malware-silently.html>
  - 2026-12-02 Microsoft Details AI-Assisted ISP Attack That Compromised Three Peer Servers in 13 Minutes <https://thehackernews.com/2026/12/microsoft-details-ai-assisted-isp.html>
  - 2026-12-01 Google and Anthropic AI Found an 18-Year-Old UEFI Flaw That Can Bypass Secure Boot <https://thehackernews.com/2026/12/google-and-anthropic-ai-found-18-year.html>
  - 2026-12-01 Docker Sandboxes Flaw Lets Malicious AI Agent Kit Updates Steal Developers' API Keys <https://thehackernews.com/2026/12/docker-sandboxes-flaw-lets-malicious-ai.html>
  - 2026-12-01 Hackers Flood Hugging Face and GitHub With 5,000+ Fake Game Cheat Malware Lures <https://thehackernews.com/2026/12/hackers-flood-hugging-face-and-github.html>
notes …pped at 50 items (about 3.5 days), shorter than a 148 h lookback; supplement with `url https://thehackernews.com/2026/10/` (monthly archive, not strictly newest-first) and read each post with extract.

## huntress — Huntress Labs [standard/active, new, lookback 24 h, rss, rel B]
url https://www.huntress.com/blog · feed https://www.huntress.com/blog/rss.xml
probe: new, 2 unseen in-window item(s)
  - 2026-12-01 Threat Hunting: What It Is, How It Works, & Why It Matters <https://www.huntress.com/blog/what-is-threat-hunting>
  - 2026-12-01 Endpoint Attack Prevention with Huntress Managed ESPM <https://www.huntress.com/blog/managed-espm-endpoint-attack-prevention>
notes …dates inside; re-read it for later updates. | 2026-11-13 run: the RSS lags the site; after the feed, WebFetch https://www.huntress.com/blog (it showed the 2026-11-12 device-code post the feed lacked).

## infosec-magazine — Infosecurity Magazine [standard/active, new, lookback 33 h, rss, rel C]
url https://www.infosecurity-magazine.com/rss/news/
probe: new, 9 unseen in-window item(s)
  - 2026-12-02 FCA Chief Warns UK Financial Sector Not Ready for Cyber Crisis <https://www.infosecurity-magazine.com/news/fca-dont-wait-crisis-before/>
  - 2026-12-02 UK Security Agencies Warn of Major Shift in AI’s Offensive Capabilities <https://www.infosecurity-magazine.com/news/uk-security-agencies-warn-shift/>
  - 2026-12-01 Highest Paid US CISOs Earn Seven Times the Median Salary <https://www.infosecurity-magazine.com/news/us-ciso-salaries-drop/>
  - 2026-12-01 FBI Launches Countershift to Combat AI Cyber-Attacks Using ARTEX-Like Tools <https://www.infosecurity-magazine.com/news/fbi-countershift-combat-ai/>
  - 2026-12-01 NVIDIA and Microsoft Develop New AI Risk Controls for Open-Weight Models <https://www.infosecurity-magazine.com/news/nvidia-microsoft-risk-controls-ai/>
  - 2026-12-01 Canada Detects Suspected AI-Enabled Intrusions in Government Networks <https://www.infosecurity-magazine.com/news/canada-government-ai-enabled/>
  - 2026-12-01 New TZRat Android Malware Abuses Debugging to Stream Screens <https://www.infosecurity-magazine.com/news/tzrat-android-malware-screen/>
  - 2026-12-01 Japanese Power Generation Giant JERA Reveals Breach <https://www.infosecurity-magazine.com/news/japanese-power-generation-giant/>
  - 2026-12-01 Experts Urge Firms to Continue PQC Transition Amid Anthropic Rumors <https://www.infosecurity-magazine.com/news/experts-continue-pqc-transition/>
notes …d — RSS and article WebFetch both work.. | 2026-07-05 admiralty audit: C — reputable trade press, mostly re-reporting with some original interviews; corroborate before acting. MEDIUM->C, stays active.

## kaspersky-securelist — Kaspersky Securelist (GReAT) [standard/active, new, lookback 33 h, rss, rel B]
url https://securelist.com/ · feed https://securelist.com/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-01 Exploits and vulnerabilities in Q3 2026 <https://securelist.com/vulnerabilities-and-exploits-in-q3-2026/122124/>
notes …-intel): surfaced Operation ShadowCloud (GitDoor, GraphDoor; published as an entry) from the 168 h lookback; the AuditTeam/OpsAgent post of 2026-11-18 was read and dropped as outside the constituency.

## malware-news — malware.news [standard/active, new, lookback 129 h, rss, rel C]
url https://malware.news · feed https://malware.news/latest.rss
probe: new, 25 unseen in-window item(s)
  - 2026-12-02 Lean Security Team? What Changed When This Company Adopted SSE <https://malware.news/t/lean-security-team-what-changed-when-this-company-adopted-sse/127822>
  - 2026-12-02 Federal Zero Trust: Put Repositories on the Diagram <https://malware.news/t/federal-zero-trust-put-repositories-on-the-diagram/127821>
  - 2026-12-02 Gemini CLI CVE-2026-85259: CVSS 10 Flaw in GitHub Triage Workflows <https://malware.news/t/gemini-cli-cve-2026-85259-cvss-10-flaw-in-github-triage-workflows/127820>
  - 2026-12-02 What Are the Two Backdoors Hidden in the Stock Trading Program? <https://malware.news/t/what-are-the-two-backdoors-hidden-in-the-stock-trading-program/127819>
  - 2026-12-02 UK Cybercrime Journal: TheGentlemen Campaign <https://malware.news/t/uk-cybercrime-journal-thegentlemen-campaign/127818>
  - 2026-12-02 Google will stop making you turn off search history to opt out of AI training <https://malware.news/t/google-will-stop-making-you-turn-off-search-history-to-opt-out-of-ai-training/127817>
  - 2026-12-02 Implementing a Damerau-Levenshtein Distance Function in KQL <https://malware.news/t/implementing-a-damerau-levenshtein-distance-function-in-kql/127816>
  - 2026-12-02 Two convicted child sexual offenders arrested thanks to EU Most Wanted campaign <https://malware.news/t/two-convicted-child-sexual-offenders-arrested-thanks-to-eu-most-wanted-campaign/127815>
  - 2026-12-02 Release Notes: Making Every SOC Investigation Count with ANY.RUN Teamspace and 1,590+ Threat Coverage Updates <https://malware.news/t/release-notes-making-every-soc-investigation-count-with-any-run-teamspace-and-1-590-threat-coverage-updates/127814>
  - 2026-12-02 BreachForums Database Leak: What the bf.st Dump Reveals <https://malware.news/t/breachforums-database-leak-what-the-bf-st-dump-reveals/127813>
  - 2026-12-02 ISC Stormcast For Wednesday, December 2nd, 2026 https://isc.sans.edu/podcastdetail/10200, (Wed, Dec 2nd) <https://malware.news/t/isc-stormcast-for-wednesday-december-2nd-2026-https-isc-sans-edu-podcastdetail-10200-wed-dec-2nd/127812>
  - 2026-12-02 Artex and other AI hacking tools are giving government defenders less time to react <https://malware.news/t/artex-and-other-ai-hacking-tools-are-giving-government-defenders-less-time-to-react/127811>
  - … 13 more in work/<run-id>/probe.json
notes …N=1..3 reaches back to 2026-10-14 13:00 UTC; each topic summary carries the originating article link. | 2026-11-06 (S3): `feed ...latest.rss?page=N 30` for N=0..6 reaches back to 2026-10-29 12:35 UTC.

## malwarebytes — Malwarebytes Labs [standard/active, new, lookback 105 h, rss, rel B]
url https://www.malwarebytes.com/blog · feed https://www.malwarebytes.com/blog/feed/
probe: new, 5 unseen in-window item(s)
  - 2026-12-02 Google will stop making you turn off search history to opt out of AI training <https://www.malwarebytes.com/blog/ai/2026/12/google-will-stop-making-you-turn-off-search-history-to-opt-out-of-ai-training>
  - 2026-12-01 Meta says its glasses hide faces. Privacy groups say otherwise <https://www.malwarebytes.com/blog/privacy/2026/12/meta-says-its-glasses-hide-faces-privacy-groups-say-otherwise>
  - 2026-12-01 Can AI break post-quantum encryption? Here’s what Anthropic found <https://www.malwarebytes.com/blog/ai/2026/12/can-ai-break-post-quantum-encryption-heres-what-anthropic-found>
  - 2026-11-30 Hackers trigger password resets in College Board breach <https://www.malwarebytes.com/blog/news/2026/11/hackers-trigger-password-resets-in-college-board-breach>
  - 2026-11-30 A week in security (November 23 – November 29) <https://www.malwarebytes.com/blog/news/2026/11/a-week-in-security-november-23-november-29-2>
notes …ews). Reliability HIGH->B, status stays active. | 2026-10-11 quality audit: dated RSS feed on the direct transport, about 20 items per 8 days; for lookbacks beyond a week use the weekly roundup posts.

## recordedfuture-insikt — Recorded Future Insikt Group [standard/active, new, lookback 33 h, rss, rel B]
url https://www.recordedfuture.com/research/insikt-group · feed https://www.recordedfuture.com/feed
probe: new, 1 unseen in-window item(s)
  - 2026-12-01 Tracking the Evolving Infrastructure Behind AI-Assisted Attacks <https://www.recordedfuture.com/blog/ai-assisted-attack-infrastructure>
notes … with that rss_url; the /research/insikt-group landing page remains a mission page with no dated listing and should not be used for discovery. Contributed the crypting-services market survey this run.

## risky-biz-news — Risky Biz News (Newsletter / Catalin Cimpanu) [standard/active, new, lookback 153 h, rss, rel B]
url https://news.risky.biz/rss/
probe: new, 3 unseen in-window item(s)
  - 2026-12-02 Risky Bulletin: AI-powered campaign steals 50k secrets from 400 orgs <https://news.risky.biz/risky-bulletin-ai-powered-campaign-steals-50k-secrets-from-400-orgs/>
  - 2026-11-30 Risky Bulletin: BGP attack hijacks Bitcoin mining <https://news.risky.biz/risky-bulletin-bgp-attack-hijacks-bitcoin-mining/>
  - 2026-11-27 Risky Bulletin: Hackers breach Erlang and Elixir package manager <https://news.risky.biz/risky-bulletin-hackers-breach-erlang-and-elixir-package-manager/>
notes …ies in-feed are short; drill the link for the full bulletin.. | 2026-07-05 admiralty audit: B — established original security journalism (Cimpanu), daily, high signal. Live and fresh; active retained.

## sans-isc — SANS Internet Storm Center [standard/active, new, lookback 168 h, rss, rel B]
url https://isc.sans.edu/diaryarchive.html · feed https://isc.sans.edu/rssfeed.xml · recipe `feed https://isc.sans.edu/rssfeed.xml 10`
probe: new, 9 unseen in-window item(s)
  - 2026-12-02 ISC Stormcast For Wednesday, December 2nd, 2026 https://isc.sans.edu/podcastdetail/10200, (Wed, Dec 2nd) <https://isc.sans.edu/diary/rss/33566>
  - 2026-12-01 A few words about Johannes and the Internet Storm Center, (Tue, Dec 1st) <https://isc.sans.edu/diary/rss/33564>
  - 2026-12-01 When a "significant" cryptographic weakness is not a critical cyber security issue, (Tue, Dec 1st) <https://isc.sans.edu/diary/rss/33562>
  - 2026-12-01 ISC Stormcast For Tuesday, December 1st, 2026 https://isc.sans.edu/podcastdetail/10198, (Tue, Dec 1st) <https://isc.sans.edu/diary/rss/33560>
  - 2026-11-30 Backdoored PHP Obfuscator, (Sun, Nov 29th) <https://isc.sans.edu/diary/rss/33556>
  - 2026-11-30 ISC Stormcast For Monday, November 30th, 2026 https://isc.sans.edu/podcastdetail/10196, (Mon, Nov 30th) <https://isc.sans.edu/diary/rss/33558>
  - 2026-11-29 Holiday Hack Challenge 2026 is Now Open, (Sun, Nov 29th) <https://isc.sans.edu/diary/rss/33544>
  - 2026-11-29 &#x26;#xa;YARA-X 1.24.0 &#x26; YARA-X 1.25.0 Release, (Sun, Nov 29th) <https://isc.sans.edu/diary/rss/33542>
  - 2026-11-29 Wireshark 4.6.10 Released, (Sun, Nov 29th) <https://isc.sans.edu/diary/rss/33540>
notes …ect feed (`feed https://isc.sans.edu/rssfeed.xml`) with 10 dated items to 2026-11-29 and the health snapshot of the same day reads it relevant, so the 2026-11-27 block was transient; recipe unchanged.

## securityaffairs — Security Affairs [standard/active, new, lookback 153 h, rss, rel C]
url https://securityaffairs.com/ · feed https://securityaffairs.com/feed
probe: new, 10 unseen in-window item(s)
  - 2026-12-02 Ghana ‘s Central Bank Rations Cash as “Agent Swarm” Attacks Hit Banks <https://securityaffairs.com/204511/security/ghanas-central-bank-rations-cash-as-agent-swarm-attacks-hit-banks.html>
  - 2026-12-02 GreedyRat Malware Uses Android TV Boxes for Proxy Fraud and Cloud Phone Farms <https://securityaffairs.com/204483/malware/greedyrat-malware-uses-android-tv-boxes-for-proxy-fraud-and-cloud-phone-farms.html>
  - 2026-12-01 Japan’s Energy Firm JERA Reports Data Breach, Investigates Exposure of Business Information <https://securityaffairs.com/204464/cyber-crime/japans-energy-firm-jera-reports-data-breach-investigates-exposure-of-business-information.html>
  - 2026-12-01 Anthropic Claude Discovers New Weaknesses in Lattice Cryptography <https://securityaffairs.com/204448/ai/anthropic-claude-discovers-new-weaknesses-in-lattice-cryptography.html>
  - 2026-12-01 U.S. CISA adds Rejetto HTTP File Server and TYPO3 CMS flaws to its Known Exploited Vulnerabilities catalog <https://securityaffairs.com/204439/security/u-s-cisa-adds-rejetto-http-file-server-and-typo3-cms-flaws-to-its-known-exploited-vulnerabilities-catalog.html>
  - 2026-12-01 Canada Detects Intrusions Likely Driven by AI Tools <https://securityaffairs.com/204416/hacking/canada-detects-intrusions-likely-driven-by-ai-tools.html>
  - 2026-12-01 UltraMob: Italian Spyware That Got Onto Apple’s App Store <https://securityaffairs.com/204381/malware/ultramob-italian-spyware-that-got-onto-apples-app-store.html>
  - 2026-11-30 737,793 Payment Cards Found on Server Linked to AI-Assisted Attacks <https://securityaffairs.com/204347/cyber-crime/737793-payment-cards-found-on-server-linked-to-ai-assisted-attacks.html>
  - 2026-11-30 Germany’s BSI Reviews Unproven RSA-2048 Cracking Claim <https://securityaffairs.com/204348/hacking/bsi-reviews-unproven-rsa-2048-cracking-claim.html>
  - 2026-11-30 Godfather Tech: One Android Toolkit, 182 Banks on the Menu <https://securityaffairs.com/204320/malware/godfather-tech-one-android-toolkit-182-banks-on-the-menu.html>
notes …y outlet; always pivot to the primary advisory it links. Status stays active. | 2026-11-02 intel run (S3): rss_url pinned to https://securityaffairs.com/feed; `?paged=N` pages back ten items per page.

## securityweek — SecurityWeek [standard/active, new, lookback 168 h, rss, rel B]
url https://www.securityweek.com/ · feed https://www.securityweek.com/feed/
probe: new, 10 unseen in-window item(s)
  - 2026-12-02 Federal Agencies Targeted in AI-Assisted Attacks as CISA, FBI Release Guidance <https://www.securityweek.com/federal-agencies-targeted-in-ai-assisted-attacks-as-cisa-fbi-release-guidance/>
  - 2026-12-02 UK’s Hardest AI Hacking Test Doesn’t Survive Its First Round <https://www.securityweek.com/uks-hardest-ai-hacking-test-doesnt-survive-its-first-round/>
  - 2026-12-02 Osaic Wealth Data Breach Affects 3.3 Million Individuals <https://www.securityweek.com/osaic-wealth-data-breach-affects-3-3-million-individuals/>
  - 2026-12-01 easyDNS Data Breach Impacts Customer Information <https://www.securityweek.com/easydns-data-breach-impacts-customer-information/>
  - 2026-12-01 Typo3 CMS Vulnerability Exploited in Attacks <https://www.securityweek.com/typo3-cms-vulnerability-exploited-in-attacks/>
  - 2026-12-01 Amid Encryption Rumors, Anthropic Reveals AI-Found Attack on PQC <https://www.securityweek.com/amid-encryption-rumors-anthropic-reveals-ai-found-attack-on-pqc/>
  - 2026-12-01 React2Keys Campaign Steals 50,000 Credentials via React2Shell Exploitation <https://www.securityweek.com/react2keys-campaign-steals-50000-credentials-via-react2shell-exploitation/>
  - 2026-12-01 Canadian Government Detects Suspected AI-Assisted Cyberattack, Warns Some Services May Go Offline <https://www.securityweek.com/canadian-government-detects-suspected-ai-assisted-cyberattack-warns-some-services-may-go-offline/>
  - 2026-12-01 Critical WordPress WP Rocket Vulnerability Exploited Days After Patching <https://www.securityweek.com/critical-wordpress-wp-rocket-vulnerability-exploited-days-after-patching/>
  - 2026-12-01 Hackers Exfiltrate Data From Japanese Power Giant JERA <https://www.securityweek.com/hackers-exfiltrate-data-from-japanese-power-giant-jera/>
notes …d is now rss with that feed; WebFetch stays the fallback for article bodies extract cannot read. | 2026-11-11 run note: the feed is only 10 items deep; a 146 h lookback needs WebFetch of the homepage.

## seqrite-labs — Seqrite Labs (Quick Heal Technologies research arm) [standard/active, new, lookback 81 h, rss, rel B]
url https://www.seqrite.com/blog/ · feed https://www.seqrite.com/blog/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-11-30 How Can DPDP Preference Management Give Individuals Greater Control Over Personal Data? <https://www.seqrite.com/blog/dpdp-preference-management/>
notes …29: rss_url pinned to https://www.seqrite.com/blog/feed/ (fetch_method is rss but the feed lived only in the notes, so it never reached the research slice). (2026-09-29 operator-directed setup review)

## talos — Cisco Talos [standard/active, new, lookback 168 h, rss, rel B]
url https://blog.talosintelligence.com/ · feed https://blog.talosintelligence.com/rss/
probe: new, 2 unseen in-window item(s)
  - 2026-12-01 The times, they are a-changing: A look at evolving third-party testing in the agentic AI era <https://blog.talosintelligence.com/the-times-they-are-a-changing-a-look-at-evolving-third-party-testing-in-the-agentic-ai-era/>
  - 2026-11-25 Oh, is it Thanksgiving? I hadn’t noticed! <https://blog.talosintelligence.com/oh-is-it-thanksgiving-i-hadnt-noticed/>
notes … rather than retrying the same UA.. | 2026-07-05 admiralty audit: B — original Cisco threat-research lab; live. Keep active. | 2026-09-30 intel run: RSS returns 15 dated items on the direct transport.

## technadu — TechNadu [standard/active, new, lookback 168 h, rss, rel C]
url https://www.technadu.com/ · feed https://www.technadu.com/feed/
probe: new, 2 unseen in-window item(s)
  - 2026-11-30 Cyber Monday VPN Deals 2026: 5 Subscriptions to Consider Before the Sale Ends <https://www.technadu.com/cyber-monday-vpn-deals-2026-5-offers-compared-today/651364/>
  - 2026-11-27 Black Friday VPN Deals 2026: 5 Offers Worth Buying Today <https://www.technadu.com/best-black-friday-vpn-deals-today-november-27-2026/650980/>
notes …le. | 2026-10-21 (2026-10-21T0256Z-intel, S3): `extract` on article URLs is served by the metered reader and returns only navigation boilerplate; use the feed summaries and pivot to the named primary.

## unit42 — Palo Alto Networks Unit 42 [standard/active, new, lookback 24 h, rss, rel B]
url https://unit42.paloaltonetworks.com/ · feed https://unit42.paloaltonetworks.com/feed/
probe: new, 1 unseen in-window item(s), 1 already cited
  - 2026-12-01 Black October and This Moment in Cybersecurity <https://unit42.paloaltonetworks.com/black-october/>
notes …-12-01: the CyberAv3ngers OT staging analysis (2026-11-30) reads in full with `extract` and is the primary of the published entry 2026-12-01/unit42-cyberav3ngers-tgr-sta-1128-vps-staging-exposed-plcs.

## xlab-qianxin — Qianxin X-Lab [standard/active, new, lookback 81 h, rss, rel B]
url https://blog.xlab.qianxin.com/ · feed https://blog.xlab.qianxin.com/rss/
probe: new, 2 unseen in-window item(s)
  - 2026-11-30 Greedyrat Turns Android TV Boxes Into a Money-Printing Cloud Phone Farm & Proxyjacking Empire <https://blog.xlab.qianxin.com/greedyrat-turns-android-tv-boxes-into-a-money-printing-cloud-phone-farm-proxyjacking-empire/>
  - 2026-11-30 月入或达50万元：揭秘GreedyRat僵尸网络利用全球 Android 电视盒子构建的黑产变现体系 <https://blog.xlab.qianxin.com/greedyrat-large-scale-malicious-resource-monetization-through-the-abuse-of-legitimate-commercial-ecosystems/>
notes …). Quiet since 2026-07-29 (homepage datetimes and Ghost sitemap-posts lastmod agree); cadence is bursty with gaps up to ~70 d, so max_staleness_days 100. Prefer the -en slugs. (2026-09-29T2134Z-audit)

## zimperium-zlabs — Zimperium zLabs [standard/active, new, lookback 168 h, webfetch, rel B]
url https://zimperium.com/blog · feed https://zimperium.com/blog/rss.xml
probe: new, 2 unseen in-window item(s)
  - 2026-12-01 Mission-Ready Mobile Platform Resilience in the Age of AI-Powered Adversaries <https://zimperium.com/blog/mission-ready-mobile-platform-resilience-in-the-age-of-ai-powered-adversaries>
  - 2026-11-30 Zimperium Extends Meilo Studio's Junk-Mail Infrastructure Findings <https://zimperium.com/blog/meilo-studio-junk-mail-infrastructure>
notes …-04 (intel run 2026-11-04T0256Z): a working RSS feed exists at https://zimperium.com/blog/rss.xml (dated items, newest 2026-10-29): `feed https://zimperium.com/blog/rss.xml 10`, then `extract <post>`.

## zscaler-threatlabz — Zscaler ThreatLabz [standard/active, new, lookback 105 h, rss, rel B]
url https://www.zscaler.com/blogs/security-research · feed https://www.zscaler.com/blogs/feeds/security-research
probe: new, 1 unseen in-window item(s)
  - 2026-11-30 ThreatLabz 2026 Report: Routers, Cameras, and Decade-Old Bugs – Inside the 2026 IoT/OT Threat Increase <https://www.zscaler.com/blogs/security-research/threatlabz-2026-report-routers-cameras-and-decade-old-bugs-inside-2026-iot>
notes …ty-research listing shows only marketing posts. | 2026-10-18 (S3): the feed https://www.zscaler.com/blogs/feeds/security-research surfaced the NetScaler exploitation post; `extract` reads the article.

## theregister-security-feed — The Register, Security (discovery feed) [standard/active, new, lookback 81 h, rss, rel C]
url https://www.theregister.com/security/ · feed https://www.theregister.com/security/headlines.atom
probe: new, 12 unseen in-window item(s)
  - 2026-12-02 OpenAI's latest models compromised a network simulation without human help or a built-in flaw <https://www.theregister.com/security/2026/12/01/openais-latest-models-compromised-a-network-simulation-without-human-help-or-a-built-in-flaw/5313838>
  - 2026-12-01 CISA warns of 'numerous' AI attacks on US government, critical infrastructure systems <https://www.theregister.com/security/2026/12/01/cisa-warns-of-numerous-ai-attacks-on-us-government-critical-infrastructure-systems/5313752>
  - 2026-12-01 Canada joins UK, European Commission, 'fesses up to being pwned by AI-enabled attackers <https://www.theregister.com/security/2026/12/01/canada-joins-uk-european-commission-fesses-up-to-being-pwned-by-ai-enabled-attackers/5313677>
  - 2026-12-01 AWS presents a new way to rein in rogue agents <https://www.theregister.com/ai-and-ml/2026/12/01/aws-presents-a-new-way-to-rein-in-rogue-agents/5313531>
  - 2026-12-01 Raspberry Pi moves to daily OS images in the name of security <https://www.theregister.com/security/2026/12/01/raspberry-pi-moves-to-daily-os-images-in-the-name-of-security/5313625>
  - 2026-12-01 UK ministers blame AI-assisted hackers for benefits system meltdown <https://www.theregister.com/public-sector/2026/12/01/uk-ministers-blame-ai-assisted-hackers-for-benefits-system-meltdown/5313605>
  - 2026-12-01 Phew! AI hasn’t broken encryption and thrown the world into chaos <https://www.theregister.com/security/2026/12/01/phew-ai-hasnt-broken-encryption-and-thrown-the-world-into-chaos/5313561>
  - 2026-11-30 ARTEX may be dangerous, but it's also dumb enough to hack itself <https://www.theregister.com/security/2026/11/30/artex-may-be-dangerous-but-its-also-dumb-enough-to-hack-itself/5313498>
  - 2026-11-30 Malware devs weaponize tool that hinders AI-assisted reverse engineering <https://www.theregister.com/security/2026/11/30/malware-devs-weaponize-tool-that-hinders-ai-assisted-reverse-engineering/5313478>
  - 2026-11-30 Russian Post hacking defendant ordered to undergo psychiatric treatment <https://www.theregister.com/security/2026/11/30/russian-post-hacking-defendant-ordered-to-undergo-psychiatric-treatment/5313391>
  - 2026-11-30 Norway's biggest universities resist an identity crisis made in America <https://www.theregister.com/security/2026/11/30/norways-biggest-universities-resist-an-identity-crisis-made-in-america/5313264>
  - 2026-11-30 Ofcom slaps porn providers with £875K in fines for skipping age checks <https://www.theregister.com/security/2026/11/30/ofcom-slaps-porn-providers-with-875k-in-fines-for-skipping-age-checks/5313325>
notes …s the article body (confirmed on four articles). | 2026-11-24 intel fire (v4.25): `extract` of article pages returns navigation chrome only; read articles with `url <URL>` and strip tags, or WebFetch.

## cloudsek-triad — CloudSEK TRIAD (adversary intelligence) [standard/active, new, lookback 37 h, rss, rel B]
url https://www.cloudsek.com/blog · feed https://www.cloudsek.com/blog/rss.xml
probe: new, 2 unseen in-window item(s), 1 already cited
  - 2026-12-02 Inside A Brazilian Telegram Shop Selling Stolen Cards From The World’s Top Bank’s Customers <https://www.cloudsek.com/blog/brazilian-telegram-marketplace-35000-stolen-payment-cards-top-banks>
  - 2026-12-01 When The APIs Had No Gatekeeper: Unauthenticated Access Exposes Multi-Enterprise Logistics Data <https://www.cloudsek.com/blog/logistics-platform-api-vulnerability-exposes-enterprise-data-credentials>
notes …inct runs, sources.promotion_due); the React2Keys write-up is full length, reads with `extract` and is the primary of the published entry 2026-12-01/react2keys-react2shell-credential-harvest-cloudsek.

## stepsecurity-blog — StepSecurity [standard/active, new, lookback 168 h, bridge, rel B]
url https://www.stepsecurity.io/blog · feed https://www.stepsecurity.io/blog/rss.xml
probe: new, 1 unseen in-window item(s), 3 already cited
  - 2026-12-01 From Developer Access to Production: The GitHub Attack Path <https://www.stepsecurity.io/blog/developer-github-cicd-cloud-attack-path>
notes …st 2026-10-28); use it instead of the dateless Webflow listing. | 2026-11-23 run (2026-11-23T0355Z-intel): feed pubDates are batch timestamps; judge an item date from the extracted page, not the feed.

## report-uri-blog — Report URI blog (Scott Helme) [standard/candidate, new, lookback 153 h, rss, rel B]
url https://blog.report-uri.com/ · feed https://blog.report-uri.com/rss/
probe: new, 1 unseen in-window item(s)
  - 2026-11-26 Introducing the Report URI Threat Feed <https://blog.report-uri.com/introducing-the-report-uri-threat-feed/>
notes … `extract` reads most posts but returns raw HTML on some (read the gh-content section block). Contributed 3 in-lookback items (DarkSword expired-domain chain, fake-Stripe Magecart, Fileside ClickFix).

## opensourcemalware — OpenSourceMalware [standard/active, new, lookback 105 h, rss, rel B]
url https://opensourcemalware.com/blog · feed https://opensourcemalware.com/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-11-30 GitHub Should Stop Token-Farming npm Packages <https://opensourcemalware.com/blog/npm-token-farming-tea-indonesianfoods>
notes …tHub data (the OVHcloud CLI release-asset replacement of 2026-10-19 rests on its analysis); feed https://opensourcemalware.com/rss.xml verified. Candidate: promote to active after 3 contributing runs.

## gitguardian — GitGuardian (blog) [standard/candidate, new, lookback 33 h, rss, rel B]
url https://blog.gitguardian.com/ · feed https://blog.gitguardian.com/rss/
probe: new, 2 unseen in-window item(s)
  - 2026-12-01 Leaked Jamf Pro Credentials: 35 valid MDM credentials to 41,000 Macs, two with wipe rights <https://blog.gitguardian.com/jamf-pro-credentials-leaked/>
  - 2026-12-01 1Password Breach: One GitHub Account Reached the Backend. Here Is What Yours Can Reach <https://blog.gitguardian.com/1password-breach-github-token/>
notes …covered the publisher). Feed `feed https://blog.gitguardian.com/rss/` reads directly with dated items; most posts are product content, so judge each item. Candidate: promote after 3 contributing runs.

## arctic-wolf-labs — Arctic Wolf Labs (adversary research blog and wolf-tools pack_alerts on GitHub) [standard/active, new, lookback 81 h, rss, rel B]
url https://arcticwolf.com/resources/blog/ · feed https://arcticwolf.com/resources/blog/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-01 Meet the New Arctic Wolf Portal, Built for the AI Era <https://arcticwolf.com/resources/blog/meet-the-new-arctic-wolf-portal-built-for-the-ai-era/>
notes …ts are product marketing and pack_alerts alerts appear only on GitHub, so judge each item. | 2026-11-16 (intel): promoted to active: the digest counts published entries from 5 distinct runs citing it.

## ohey-ca — Ohey (ohey.ca web threat research) [standard/candidate, new, lookback 168 h, rss, rel B]
url https://ohey.ca/research/ · feed https://ohey.ca/research/rss.xml
probe: new, 2 unseen in-window item(s)
  - 2026-12-01 Web threats in November 2026: 52,313 hosts and testnet kits <https://ohey.ca/research/web-threats-november-2026/>
  - 2026-11-25 3,821 Philippine casino sites frame Coruna and DarkSword <https://ohey.ca/research/coruna-darksword-philippine-casino-network/>
notes …security research; content_scope set to general-news so the check still demands a readable, dated, current body (the health_cmd set earlier in this fire was never used for rss records and is removed).

## aws-security-blog — Amazon Threat Intelligence (AWS Security Blog) [standard/active, new, lookback 168 h, rss, rel B]
url https://aws.amazon.com/blogs/security/ · feed https://aws.amazon.com/blogs/security/feed/
probe: new, 6 unseen in-window item(s)
  - 2026-12-01 Announcing the general availability of AWS Assurance <https://aws.amazon.com/blogs/security/announcing-the-general-availability-of-aws-assurance/>
  - 2026-11-26 Make post-quantum cryptography updates routine with AWS-LC <https://aws.amazon.com/blogs/security/make-post-quantum-cryptography-updates-routine-with-aws-lc/>
  - 2026-11-25 ICYMI: October 2026 @AWS Security <https://aws.amazon.com/blogs/security/icymi-october-2026-aws-security/>
  - 2026-11-25 Secure agentic access to AWS with Enterprise-Managed Authorization <https://aws.amazon.com/blogs/security/secure-agentic-access-to-aws-with-enterprise-managed-authorization/>
  - 2026-11-25 Reduce operational overhead by migrating from AWS CloudHSM to AWS KMS <https://aws.amazon.com/blogs/security/reduce-operational-overhead-by-migrating-from-aws-cloudhsm-to-aws-kms/>
  - 2026-11-25 Planning for 99.99 percent availability with the Amazon Cognito Plus feature plan <https://aws.amazon.com/blogs/security/planning-for-99-99-percent-availability-with-the-amazon-cognito-plus-feature-plan/>
notes …11-17. Added as a candidate; promote after three contributing runs. | 2026-11-24 intel fire (v4.25): promoted candidate to active: cited by 3 or more distinct runs (state digest sources.promotion_due)

## okta-threat-intelligence — Okta Threat Intelligence (blog) [standard/candidate, new, lookback 153 h, rss, rel B]
url https://www.okta.com/blog/threat-intelligence/ · feed https://www.okta.com/blog/threat-intelligence.rss
probe: new, 1 unseen in-window item(s)
  - 2026-11-30 Analyzing how attackers use agentic offensive frameworks | Threat Intelligence <https://www.okta.com/blog/threat-intelligence/how-attackers-use-agentic-offensive-frameworks/>
notes …candidate, 168 h lookback) returned the 2026-11-23 disposable-email post. FETCH: `feed https://www.okta.com/blog/threat-intelligence.rss 10` works over https; rss_url and fetch_method set accordingly.

## threatdown-blog — ThreatDown (Malwarebytes managed detection and response blog) [standard/candidate, new, lookback 85 h, rss, rel B]
url https://www.threatdown.com/blog/ · feed https://www.threatdown.com/blog/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-01 CARBONATO, Part 2: The wallet factory next to the botnet <https://www.threatdown.com/blog/carbonato-part-2/>
notes …ps://www.threatdown.com/blog/feed/ parses on the direct transport with dated items and `extract` reads the article bodies with no reader credit. Candidate: promote to active after 3 contributing runs.

## phorion — Phorion (macOS EDR vendor research blog) [standard/candidate, rotation, lookback 168 h, bridge, rel B]
url https://phorion.io/blog/
notes …chnical analysis, with macOS endpoint tradecraft that Microsoft Threat Intelligence then confirmed independently. No feed found (two probed paths 404); `fetch_source.py extract` of an article URL read cleanly, the listing path is unverified. Candidate: promote after three contributing runs. | 2026-11-01: `extract https://phorion.io/blog/` returns a dated listing with 7 cards, so no feed is needed.

## elttam-blog — elttam (security research blog) [standard/candidate, rotation, lookback 168 h, bridge, rel B]
url https://www.elttam.com/blog
notes …-09-23) published before any CVE exists, invisible to KEV and EUVD discovery. RECIPE: `extract https://www.elttam.com/blog` then `extract <post URL>`; not verified. (2026-10-02T0404Z-intel) | 2026-10-03 S3: the listing extract redirects to /resources; use `feed https://www.elttam.com/blog/rss.xml 15` (dated) then `extract <post>`. Bursty cadence, one post per 3 to 6 weeks. (2026-10-03T0404Z-intel)

## nict-cynex-lettice — NICT CYNEX (LETTICE threat-intelligence analysis team) [standard/candidate, rotation, lookback 168 h, bridge, rel A]
url https://cynex.nict.go.jp/library/
notes …(2026-11-01T1312Z-audit): G3 recipe: `extract` and WebFetch return a JS shell; only `jina https://cynex.nict.go.jp/library/` returns the dated item list, so this source spends reader credit. | 2026-11-16 (intel): `python3 tools/fetch_source.py url https://cynex.nict.go.jp/js/data/library-results.json --direct` returns the full dated item list without reader credit; newest item then was 2026-10-13.

## previdian — Previdian (exploitation intelligence) [standard/active, rotation, lookback 168 h, bridge, rel C]
url https://previdian.com/CVE-2026-21589
notes … extract, jina and WebFetch, so the exploited-vulnerability list cannot be swept. | 2026-11-07 run 2026-11-07T0256Z-intel: per-CVE telemetry pages read with `extract https://previdian.com/CVE-<id>` (CVE-2026-123158 read with counts and timeline). | 2026-11-24 intel fire (v4.25): per-CVE pages (https://previdian.com/CVE-<id>) carry the honeypot-attempt telemetry; the homepage links the recent ones.

## semperis-research — Semperis (research blog) [standard/candidate, rotation, lookback 168 h, bridge, rel B]
url https://www.semperis.com/blog/
notes …y the former SafeBreach researcher who first reported the Tornado stage). No feed; `extract https://www.semperis.com/blog/` reads the dated listing and `extract` reads each post. Candidate: promote after 3 contributing runs. | 2026-10-26 (S3): `extract https://www.semperis.com/blog/` gives dated cards without hrefs and `url` gives hrefs without dates; pair them by reading each post with `extract`.

## socradar — SOCRadar (Threat Research Unit) [standard/active, rotation, lookback 168 h, bridge, rel C]
url https://socradar.io/blog/
notes … true date, 2026-09-10). fetch_method webfetch -> bridge (the `extract` subcommand). | 2026-10-24 (S3): Recipe confirmed: `extract https://socradar.io/blog/` lists links and teasers; the listing date metadata is stale (2026-09-10) and per-article extract gives the true date (INC/Gentlemen 2026-10-20, PHP2Shell tooling 2026-10-22). `url https://socradar.io/blog/` returned the full article-link set.

## symantec-security-com — Symantec / Broadcom (Threat Hunter Team) [standard/active, rotation, lookback 168 h, bridge, rel B]
url https://www.security.com/threat-intelligence
notes …ry.json sources.promotion_due (6 contributing runs, last cited by 2026-08-16T0411Z-intel). | 2026-10-19 intel run S3: `url https://www.security.com/threat-intelligence` yields only five links and unrelated dates; drill each with `extract` (date field reliable). | 2026-11-17 intel run: `feed https://www.security.com/rss/v1/blogs/rss.xml/221` returns dated items; the listing page is a Next.js shell.

## team-cymru — Team Cymru S2 Research [standard/active, rotation, lookback 168 h, webfetch, rel B]
url https://www.team-cymru.com/blog
notes …(2026-11-01T1312Z-audit): G3: the listing now carries dates: `extract https://www.team-cymru.com/blog` returns raw HTML whose cards hold `data-bp="date"` values, newest first; the earlier note that dates are missing is stale. | 2026-11-10: `extract https://www.team-cymru.com/blog` returns markdown cards with dates inline (e.g. 'November 2, 2026'); the 2026-11-01 note about data-bp markup is stale.

## iverify-blog — iVerify (mobile threat research) [standard/candidate, rotation, lookback 168 h, bridge, rel B]
url https://www.iverify.com/blog
notes …13 (S3): working recipe: `url --direct https://www.iverify.com/blog`, grep the relative ./blog/<slug> links, then `extract https://www.iverify.com/blog/<slug>` for the body with a correct date. Contributed 1 in-lookback item (P7 DarkSword, 2026-10-08). | 2026-10-22 (S3): `url --direct https://www.iverify.com/blog` lists relative ./blog/<slug> links with no dates; per-post `extract` gives the date.

## nau-ch — nau.ch (Keystone-SDA relay, carries cantonal communiqués verbatim) [standard/candidate, rotation, lookback 168 h, bridge, rel C]
url https://www.nau.ch/
notes …s (the Basel-Stadt PHP shutdown notice); /rss is 404, so discover through the homepage href scan and read articles with `extract`. Candidate: promote to active after 3 contributing runs. | 2026-11-04 (intel run 2026-11-04T0256Z): `url https://www.nau.ch/news/digital` is the productive listing (the homepage returns about 180 article links and few cyber items); `extract` of an article reads in full.

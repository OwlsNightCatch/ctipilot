# Your mission (S3)

Which primary technical research in-window changes how a defender reasons about a technique class? Which malware analyses carry detection-relevant behavior? Which new clusters or attribution shifts came from telemetry-holding labs? Did a periodic or annual report land (flag `ANNUAL REPORT — {name}`)? What did the English press report in-window about the actors, campaigns, malware and tools the brief carries most (the planner's active-threat press watch closing `slice.S3.md`, v4.114), and does any line add a victim, vector, capability, authority statement or attribution the entry lacks? Shape: lab write-ups read in full (never the digest), original investigative reporting. A repackaging of another lab's finding is a lead to that lab.

# Slice S3 — 57 records (window 26 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row). An item marked `[covered? <term> → <entry>]` names a story that in-window entry carries (its parenthesis: whether the entry cites this publisher, and whether the item is dated after the entry's last update, v4.122): open it only when its title promises a development the entry lacks, which an uncited publisher or a later date makes likely (`coverage_lookup.py check` prints the entry), and when the term is a false match, triage it as new. A mark reading `<CVE> (older entry)` names an entry outside the coverage window that carries the CVE: news on it is most likely a development, an update record on that entry when it clears PD-11.

## akamai-sirt — Akamai Security Intelligence Group [standard/active, new, lookback 26 h, rss, rel B]
url https://feeds.feedburner.com/akamai/blog
probe: new, 1 unseen in-window item(s)
  - 2026-12-17 Akamai and Leading Browsers Collaborate on a Privacy-First Approach to Curbing Web Abuse <https://www.akamai.com/blog/security/2026/dec/akamai-leading-browsers-privacy-first-curbing-web-abuse>
notes …only a 1.7 KB fragment of a post body; use WebFetch for full Akamai post bodies. | 2026-10-17 (2026-10-17T0256Z-intel): S3: extract returned a full 10 KB post body; try extract first, WebFetch second.

## csa-labs — Cloud Security Alliance — Lab Space (Research Notes) [standard/active, new, lookback 26 h, bridge, rel C]
url https://labs.cloudsecurityalliance.org/research/ · recipe `sitemap https://labs.cloudsecurityalliance.org/news-sitemap.xml --prefix https://labs.cloudsecurityalliance.org/research/`
probe: new, 9 unseen in-window item(s)
  - 2026-12-17 Frontier Ready Digest - 17 December 2026 <https://labs.cloudsecurityalliance.org/research/frontier-ready-digest-20261217/>
  - 2026-12-17 Frontier Ready Daily - 17 December 2026 <https://labs.cloudsecurityalliance.org/research/frontier-ready-daily-20261217/>
  - 2026-12-17 CISO Daily Briefing - 2026-12-17 <https://labs.cloudsecurityalliance.org/research/alt-ciso-briefing-2026-12-17/>
  - 2026-12-17 CISO Daily Briefing - December 17, 2026 <https://labs.cloudsecurityalliance.org/research/ciso-daily-briefing-20261217/>
  - 2026-12-17 Retirement Plans Locked for Twelve Days: Insurers as Correlated Risk <https://labs.cloudsecurityalliance.org/research/csa-research-note-insurer-retirement-cluster-correlated-risk/>
  - 2026-12-17 Default-On AI: Lessons from the FTC&#039;s $1 Billion Gemini Settlement <https://labs.cloudsecurityalliance.org/research/csa-research-note-ftc-gemini-coppa-default-on-ai-20261217-cs/>
  - 2026-12-17 Bex Compromise: Secret Theft Through Public CI Logs <https://labs.cloudsecurityalliance.org/research/csa-research-note-bex-public-ci-log-secret-exfiltration-2026/>
  - 2026-12-17 FortiWeb CVE-2026-142383: Backdoor Admins Can Survive Patching <https://labs.cloudsecurityalliance.org/research/csa-research-note-fortiweb-cve-2026-142383-persistent-backdo/> [covered? CVE-2026-142383 → 2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path (publisher not cited, dated after its last update)]
  - 2026-12-17 Barracuda ESG CVE-2026-151754: Log Injection to Root, Evidence Wiped <https://labs.cloudsecurityalliance.org/research/csa-research-note-barracuda-esg-cve-2026-151754-log-injectio/> [covered? CVE-2026-151754 → 2026-12-17/cve-2026-151754-barracuda-email-security-gateway (publisher not cited, dated after its last update)]
notes …e health check reads it inside the container (extract+direct), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## cyberscoop — CyberScoop [standard/active, new, lookback 26 h, rss, rel B]
url https://cyberscoop.com/ · feed https://cyberscoop.com/feed/
probe: new, 4 unseen in-window item(s)
  - 2026-12-17 Russian man gets 100 months in prison for role in oil and gas hacking conspiracy <https://cyberscoop.com/russian-access-broker-artem-revenskii-100-months-prison-sector16-scada/>
  - 2026-12-17 Iranian espionage campaign targeting academics, former officials tracks alongside war <https://cyberscoop.com/iranian-hackers-fake-cbs-news-atlantic-council-randapp-dotnetagent/>
  - 2026-12-17 Finland sounds alarm over Russian spies targeting Signal users <https://cyberscoop.com/finland-supo-warns-russian-intelligence-signal-account-hijacking/>
  - 2026-12-17 Vibecoding comes to the mercenary spyware business <https://cyberscoop.com/citizen-lab-candiru-vibecoding-ai-wechat-zero-click-exploit/>
notes …26-09-29: rss_url pinned to https://cyberscoop.com/feed/ (fetch_method is rss but the feed lived only in the notes, so it never reached the research slice). (2026-09-29 operator-directed setup review)

## darkreading — Dark Reading [standard/active, new, lookback 26 h, rss, rel C]
url https://www.darkreading.com/rss.xml
probe: new, 3 unseen in-window item(s)
  - 2026-12-17 Abbott Suffers 14M+ Data Breach &amp; Class 1 Device Recall <https://www.darkreading.com/cyberattacks-data-breaches/abbott-14m-data-breach-class-1-device-recall>
  - 2026-12-17 What We Missed: Chinese Code Found in Air Force's Platform One <https://www.darkreading.com/application-security/what-we-missed-chinese-code-air-force-platform-one>
  - 2026-12-17 UAE, Saudi Institutions Targeted by Hackers for Hire <https://www.darkreading.com/cyberattacks-data-breaches/uae-saudi-institutions-hackers-hire>
notes …se the feed and pivot to the named primaries instead. | 2026-11-23 run (2026-11-23T0355Z-intel): extract falls through to the metered reader rung; prefer the feed item text where it carries the story.

## elastic-seclabs — Elastic Security Labs [standard/active, new, lookback 26 h, rss, rel B]
url https://www.elastic.co/security-labs · feed https://www.elastic.co/security-labs/rss/feed.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-17 Agentic telemetry is evolving; are your security detections keeping up? <https://www.elastic.co/security-labs/threat-command/agentic-telemetry-security-detections>
notes …urity-report) that links the full PDF; read the PDF with `fetch_source.py pdf`. Fires of 2026-11-0x dropped the November threats, etc. report as landing-page-only; the audit recovered it from the PDF.

## eset — ESET WeLiveSecurity [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.eset.com/blog/en/research/ · recipe `sitemap https://www.eset.com/blog/en/research/ --prefix https://www.eset.com/blog/en/research/`
probe: new, 2 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  ESET Research Trading in trouble: GhostBroker roots Android devices while DarkSwordBroker targets iOS ESET Research Trading in trouble: GhostBroker roots Android devices while DarkSwordBroker targets <https://www.eset.com/blog/en/research/trading-trouble-ghostbroker-roots-android-devices-darkswordbroker-targets-ios/>
  -  ESET Research IIS servers under siege: Inside a week of mass NemesIIS exploitation ESET Research IIS servers under siege: Inside a week of mass NemesIIS exploitation ESET blocks millions of attempts t <https://www.eset.com/blog/en/research/iis-servers-siege-week-nemesiis-exploitation/> [covered? nemesiis → 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net (publisher not cited)]
notes …sting, which the planner probes every fire as an undated listing compared with the last fire's read (10 research posts on 2026-12-06, newest Silent takeover Android malware). Fetch posts with extract.

## hackernews — The Hacker News [standard/active, new, lookback 26 h, rss, rel C]
url https://feeds.feedburner.com/TheHackersNews · feed https://feeds.feedburner.com/TheHackersNews
probe: new, 15 unseen in-window item(s) · the 9 with a security word in the title lead, newest first within each group
  - 2026-12-18 ThreatsDay: 18-Second Account Hijack, AI-Powered Bank Hacks, 100+ Critical Flaws and 17 More Stories <https://thehackernews.com/2026/12/threatsday-18-second-account-hijack-ai.html>
  - 2026-12-17 Candiru-Linked WeChat Exploit Enabled Zero-Click Code Execution on Android via Friend Requests <https://thehackernews.com/2026/12/candiru-linked-wechat-exploit-enabled.html>
  - 2026-12-17 Hackers Abuse jsDelivr and Lowe's CDNs to Deploy WebRTC Payment Card Skimmers <https://thehackernews.com/2026/12/hackers-abuse-jsdelivr-and-lowes-cdns.html>
  - 2026-12-17 When Attackers Move at Machine Speed: 7 Predictions for Cybersecurity in 2027 <https://thehackernews.com/2026/12/when-attackers-move-at-machine-speed-7.html>
  - 2026-12-17 Hackers Exploit Critical Barracuda Flaw to Hijack Email Security Gateways and Erase Logs <https://thehackernews.com/2026/12/hackers-exploit-critical-barracuda-flaw.html>
  - 2026-12-17 Suspected Hack-for-Hire Group Targets Gulf Strategic Sectors With Targeted Credential Phishing <https://thehackernews.com/2026/12/suspected-hack-for-hire-group-targets.html>
  - 2026-12-17 Hackers Breach U.S. Justice Department Emergency Alert System Using AI-Assisted Attack Tools <https://thehackernews.com/2026/12/hackers-breach-us-justice-department.html>
  - 2026-12-17 Drupal Warns of Actively Exploited Critical JSON:API Flaw That Can Expose Restricted Data <https://thehackernews.com/2026/12/drupal-warns-of-actively-exploited.html> [covered? drupal → 2026-12-17/drupal-core-sa-core-2026-020-cve-2026-154269-json-api-access (publisher not cited, dated after its last update)]
  - 2026-12-17 Hackers Exploit Critical FortiWeb Flaw to Plant Admin Backdoors that Survive Patching <https://thehackernews.com/2026/12/hackers-exploit-critical-fortiweb-flaw.html> [covered? fortiweb → 2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path (publisher not cited, dated after its last update)]
  - 2026-12-18 Critical Node.js 26 JSON.parse Flaw Could Allow Unauthenticated Remote Code Execution <https://thehackernews.com/2026/12/critical-nodejs-26-jsonparse-flaw-could.html>
  - 2026-12-17 PHP Patches 5 Critical Flaws, Including Decades-Old Command Execution Bugs in Its Apache Module <https://thehackernews.com/2026/12/php-patches-four-potential-rce-flaws.html>
  - 2026-12-17 AI Agents at Fortune 500 Firms Download Researcher-Planted Packages in Supply Chain Experiment <https://thehackernews.com/2026/12/ai-agents-at-fortune-500-firms-download.html>
  - … 3 more: `python3 tools/plan_sweep.py <run-id> --items hackernews`
notes …pped at 50 items (about 3.5 days), shorter than a 148 h lookback; supplement with `url https://thehackernews.com/2026/10/` (monthly archive, not strictly newest-first) and read each post with extract.

## helpnetsecurity — Help Net Security [standard/active, new, lookback 26 h, rss, rel C]
url https://www.helpnetsecurity.com/ · feed https://www.helpnetsecurity.com/feed/ · recipe `sitemap https://www.helpnetsecurity.com/news-sitemap.xml`
probe: new, 16 unseen in-window item(s) · the 8 with a security word in the title lead, newest first within each group
  - 2026-12-17 Iran-aligned hackers use destructive UEFI malware on Israeli firm with military ties <https://www.helpnetsecurity.com/2026/12/17/randreaper-uefi-wiper-israeli-firm/>
  - 2026-12-17 Maximum-severity RCE flaw in Cisco firewalls under active attack (CVE-2026-131524) <https://www.helpnetsecurity.com/2026/12/17/cve-2026-131524-cisco-firewalls-dos/> [covered? CVE-2026-131524 → 2026-12-17/cisco-asa-and-ftd-cve-2026-131524-vpn-web-server-heap (publisher not cited, dated after its last update)]
  - 2026-12-17 Google opens its new zero-day hunting AI to vetted defenders only <https://www.helpnetsecurity.com/2026/12/17/google-gemini-titanium-cyber-defense-model/>
  - 2026-12-17 Harness automates container image hardening to accelerate zero-day remediation <https://www.helpnetsecurity.com/2026/12/17/harness-hardened-images-security-testing-agent/>
  - 2026-12-17 Omri Hurwitz Media surpasses 90 active cybersecurity clients as it redefines technology PR <https://www.helpnetsecurity.com/2026/12/17/omri-hurwitz-media-cybersecurity-pr-clients/>
  - 2026-12-17 What you type can leak when AI agents train on your device <https://www.helpnetsecurity.com/2026/12/17/ai-agent-privacy-device/>
  - 2026-12-17 Security advisories aren’t always the starting gun for exploitation <https://www.helpnetsecurity.com/2026/12/17/fastly-vulnerability-exploitation-attempts-report/>
  - 2026-12-17 You may be paying for a small business’s last hack <https://www.helpnetsecurity.com/2026/12/17/itrc-small-business-cyberattacks/>
  - 2026-12-17 Ironscales Agentic Shield quarantines emails carrying prompt injection <https://www.helpnetsecurity.com/2026/12/17/ironscales-agentic-shield-prompt-injection-email/>
  - 2026-12-17 Rein Security partners with E2B to bring runtime protection to sandboxed AI agents <https://www.helpnetsecurity.com/2026/12/17/rein-security-e2b-partnership-runtime-protection-ai-agents/>
  - 2026-12-17 Product showcase: ANY.RUN helps SOCs triage and respond to more threats with same resources <https://www.helpnetsecurity.com/2026/12/17/product-showcase-any-run-interactive-sandbox/>
  - 2026-12-17 CVEs have doubled this year, but the Vulnpocalypse hasn’t arrived <https://www.helpnetsecurity.com/2026/12/17/cve-exploited-vulnerabilities-2026/>
  - … 4 more: `python3 tools/plan_sweep.py <run-id> --items helpnetsecurity`
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## huntress — Huntress Labs [standard/active, new, lookback 26 h, rss, rel B]
url https://www.huntress.com/blog · feed https://www.huntress.com/blog/rss.xml
probe: new, 2 unseen in-window item(s)
  - 2026-12-17 Everyday Pests in the Huntress Tragic Quadrant | Huntress <https://www.huntress.com/blog/tragic-quadrant-everyday-pests>
  - 2026-12-17 macOS 27.3 Adds Granular Privacy Controls | Huntress <https://www.huntress.com/blog/macos-tcc-privacy-controls>
notes …dates inside; re-read it for later updates. | 2026-11-13 run: the RSS lags the site; after the feed, WebFetch https://www.huntress.com/blog (it showed the 2026-11-12 device-code post the feed lacked).

## infosec-magazine — Infosecurity Magazine [standard/active, new, lookback 26 h, rss, rel C]
url https://www.infosecurity-magazine.com/rss/news/
probe: new, 7 unseen in-window item(s)
  - 2026-12-17 PHP Releases Patches Fixing New Series of Critical Vulnerabilities <https://www.infosecurity-magazine.com/news/php-patches-fixing-critical/>
  - 2026-12-17 DarkApex Kit Lets AI Draft Fraud Emails From Hijacked Inboxes <https://www.infosecurity-magazine.com/news/darkapex-phishing-kit-ai-fraud/>
  - 2026-12-17 Redis Swaps Signing Key After Attack on Its Build Systems <https://www.infosecurity-magazine.com/news/redis-signing-key-build-systems/>
  - 2026-12-17 ARTEX-Like Frameworks Account for Third of Critical Incidents <https://www.infosecurity-magazine.com/news/artexlike-frameworks-third/>
  - 2026-12-17 Google Unveils Gemini Titanium AI Model for Advanced Cybersecurity Operations <https://www.infosecurity-magazine.com/news/google-gemini-titanium-ai-model/>
  - 2026-12-17 N0n Group Makes Up Quarter of Ransomware Attacks in November <https://www.infosecurity-magazine.com/news/n0n-ransomware-attacks-november/>
  - 2026-12-17 ICO Fines NHS Dumfries & Galloway After 4.7TB Data Theft <https://www.infosecurity-magazine.com/news/ico-fines-nhs-dumfries-galloway/>
notes …d — RSS and article WebFetch both work.. | 2026-07-05 admiralty audit: C — reputable trade press, mostly re-reporting with some original interviews; corroborate before acting. MEDIUM->C, stays active.

## intel471 — Intel 471 Blog [standard/active, new, lookback 26 h, rss, rel B]
url https://www.intel471.com/blog · feed https://www.intel471.com/blog/feed
probe: new, 2 unseen in-window item(s)
  - 2026-12-17 ARTEX Update <https://www.intel471.com/blog/emerging-threat-artex-update>
  - 2026-12-17 NemesIIS <https://www.intel471.com/blog/emerging-threat-nemesiis> [covered? nemesiis → 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net (publisher not cited, dated after its last update)]
notes …kly: the HTML blog listing did not expose post titles or dates to WebFetch; lead with the recorded rss_url (https://www.intel471.com/blog/feed) for discovery on this host rather than the listing page.

## kaspersky-securelist — Kaspersky Securelist (GReAT) [standard/active, new, lookback 26 h, rss, rel B]
url https://securelist.com/ · feed https://securelist.com/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-17 Threat landscape for industrial automation systems. Q3 2026 <https://securelist.com/industrial-threat-report-q3-2026/122383/>
notes …-intel): surfaced Operation ShadowCloud (GitDoor, GraphDoor; published as an entry) from the 168 h lookback; the AuditTeam/OpsAgent post of 2026-11-18 was read and dropped as outside the constituency.

## malware-news — malware.news [standard/active, new, lookback 26 h, rss, rel C]
url https://malware.news · feed https://malware.news/latest.rss
probe: new, 30 unseen in-window item(s) · the feed reaches back only to 2026-12-17T14:15Z: read the listing for what the source published between the lookback start and then
  - 2026-12-18 ISC Stormcast For Friday, December 18th, 2026 https://isc.sans.edu/podcastdetail/10224, (Fri, Dec 18th) <https://malware.news/t/isc-stormcast-for-friday-december-18th-2026-https-isc-sans-edu-podcastdetail-10224-fri-dec-18th/128448>
  - 2026-12-18 Your Environment Changes Constantly. Your Asset Inventory Should Too. by Zoey Chu <https://malware.news/t/your-environment-changes-constantly-your-asset-inventory-should-too-by-zoey-chu/128447>
  - 2026-12-18 Proactive Leadership Communication as Part of Incident Management, (Fri, Dec 18th) <https://malware.news/t/proactive-leadership-communication-as-part-of-incident-management-fri-dec-18th/128446>
  - 2026-12-18 Thank You Dr. J!, (Fri, Dec 18th) <https://malware.news/t/thank-you-dr-j-fri-dec-18th/128445>
  - 2026-12-18 HHS Office for Civil Rights Settles Ransomware Investigation of Central Kentucky Radiology, PLLC <https://malware.news/t/hhs-office-for-civil-rights-settles-ransomware-investigation-of-central-kentucky-radiology-pllc/128444>
  - 2026-12-17 Switzerland Indicted Two Russian Nationals in 8Base Ransomware Investigation; They Admitted to Crimes <https://malware.news/t/switzerland-indicted-two-russian-nationals-in-8base-ransomware-investigation-they-admitted-to-crimes/128443>
  - 2026-12-17 North Korean TraderTraitor Operated Fictitious Company "CITA Lab" to Target Blockchain and Cryptocurrency Company DevOps Employees <https://malware.news/t/north-korean-tradertraitor-operated-fictitious-company-cita-lab-to-target-blockchain-and-cryptocurrency-company-devops-employees/128442>
  - 2026-12-17 Tenable security advisory (AV26-1283) <https://malware.news/t/tenable-security-advisory-av26-1283/128441>
  - 2026-12-17 Attackers Can Bypass Your Endpoint Security. They Can’t Bypass Intent <https://malware.news/t/attackers-can-bypass-your-endpoint-security-they-can-t-bypass-intent/128440>
  - 2026-12-17 Zimbra security advisory (AV26-1282) <https://malware.news/t/zimbra-security-advisory-av26-1282/128439>
  - 2026-12-17 Acronis security advisory (AV26-1281) <https://malware.news/t/acronis-security-advisory-av26-1281/128438> [covered? acronis → 2026-12-04/acronis-backup-plugin-for-cpanel-whm-and-plesk-extension-cve (publisher not cited, dated after its last update)]
  - 2026-12-17 Apache Software Foundation security advisory (AV26-1280) <https://malware.news/t/apache-software-foundation-security-advisory-av26-1280/128437>
  - … 18 more: `python3 tools/plan_sweep.py <run-id> --items malware-news`
notes …atest.rss caps at 30 items and /c/news.rss fails; `?page=1..9` on latest.rss reaches back about a week (to 2026-10-02). | 2026-10-19 intel run S3: `feed https://malware.news/latest.rss?page=N 30` for N=1..3 reaches back to 2026-10-14 13:00 UTC; each topic summary carries the originating article link. | 2026-11-06 (S3): `feed ...latest.rss?page=N 30` for N=0..6 reaches back to 2026-10-29 12:35 UTC.

## malwarebytes — Malwarebytes Labs [standard/active, new, lookback 26 h, rss, rel B]
url https://www.malwarebytes.com/blog · feed https://www.malwarebytes.com/blog/feed/
probe: new, 6 unseen in-window item(s)
  - 2026-12-17 US states sue AI giants to force stronger safety measures <https://www.malwarebytes.com/blog/ai/2026/12/us-states-sue-ai-giants-to-force-stronger-safety-measures>
  - 2026-12-17 Holiday shopping? Don’t let scammers spoil the fun <https://www.malwarebytes.com/blog/product/2026/12/holiday-shopping-dont-let-scammers-spoil-the-fun>
  - 2026-12-17 Warning: Scammers plan a wave of fake bank calls this Christmas <https://www.malwarebytes.com/blog/scams/2026/12/scammers-are-planning-a-wave-of-fake-bank-calls-this-christmas>
  - 2026-12-17 WhatsApp scammers exploit stolen Hostelworld booking details <https://www.malwarebytes.com/blog/data-breaches/2026/12/whatsapp-scammers-exploit-stolen-hostelworld-booking-details>
  - 2026-12-17 Your private conversation could end up on someone else’s Apple Watch <https://www.malwarebytes.com/blog/privacy/2026/12/your-private-conversation-could-end-up-on-someone-elses-apple-watch>
  - 2026-12-17 Inside the AI deepfake tool that turns your photos into nudes <https://www.malwarebytes.com/blog/threat-intel/2026/12/inside-the-ai-deepfake-tool-that-turns-your-photos-into-nudes>
notes …ews). Reliability HIGH->B, status stays active. | 2026-10-11 quality audit: dated RSS feed on the direct transport, about 20 items per 8 days; for lookbacks beyond a week use the weekly roundup posts.

## netcraft — Netcraft [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.netcraft.com/blog/ · recipe `sitemap https://www.netcraft.com/sitemap.xml 800 --prefix https://www.netcraft.com/blog/`
probe: new, 1 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  fake mobile app takedown <https://www.netcraft.com/blog/fake-mobile-app-takedown>
notes …: the health check reads it inside the container (health_cmd), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## ox-security — OX Security Blog [standard/active, new, lookback 26 h, rss, rel C]
url https://www.ox.security/feed/ · feed https://www.ox.security/feed/ · recipe `url --direct https://www.ox.security/feed/`
probe: new, 3 unseen in-window item(s)
  - 2026-12-17 CVE-2026-143945: Critical JSON.parse() Flaw in Node.js 26 Opens Servers to Remote Code Execution <https://www.ox.security/blog/cve-2026-143945-node-js-json-parse-rce/>
  - 2026-12-17 PyGhost: Malicious PyPI Packages Backdoor PyHost Cloud for a Telegram Bot Pushing Illegal Content <https://www.ox.security/blog/pyghost-malicious-pypi-packages-backdoor-pyhost-cloud-for-a-telegram-bot-pushing-illegal-content/>
  - 2026-12-17 CVE-2026-154269: Unauthenticated Drupal JSON:API Flaw Exploited in the Wild <https://www.ox.security/blog/cve-2026-154269-unauthenticated-drupal-jsonapi-flaw-exploited-in-the-wild/> [covered? CVE-2026-154269 → 2026-12-17/drupal-core-sa-core-2026-020-cve-2026-154269-json-api-access (publisher not cited, dated after its last update)]
notes …ed at the feed (https://www.ox.security/feed/), the only endpoint that answers from the container; the blog page URL 403s every UA and extract returns it empty. Cite the post URLs taken from the feed.

## recordedfuture-insikt — Recorded Future Insikt Group [standard/active, new, lookback 26 h, rss, rel B]
url https://www.recordedfuture.com/research/insikt-group · feed https://www.recordedfuture.com/feed
probe: new, 1 unseen in-window item(s)
  - 2026-12-17 CTEM is Only as Good as the Intelligence Behind it <https://www.recordedfuture.com/blog/ctem-threat-intelligence>
notes … with that rss_url; the /research/insikt-group landing page remains a mission page with no dated listing and should not be used for discovery. Contributed the crypting-services market survey this run.

## redcanary — Red Canary [standard/active, new, lookback 26 h, rss, rel B]
url https://www.zscaler.com/blogs/cybersecurity-best-practices · feed https://www.zscaler.com/blogs/feeds/cybersecurity-best-practices
probe: new, 1 unseen in-window item(s)
  - 2026-12-17 The Rise of AI Attacks: How GT13 Combined Six Techniques to Compromise 22+ Organizations <https://www.zscaler.com/blogs/cybersecurity-best-practices/the-rise-of-ai-attacks-gt13>
notes …, 2026-10-11 audit recommendation 5 decided): repointed to the Zscaler blog feed by 2026-10-20T0256Z-intel (Red Canary is part of Zscaler); the same day's probe read it as relevant. No further change.

## sans-isc — SANS Internet Storm Center [standard/active, new, lookback 26 h, rss, rel B]
url https://isc.sans.edu/diaryarchive.html · feed https://isc.sans.edu/rssfeed.xml · recipe `feed https://isc.sans.edu/rssfeed.xml 10`
probe: new, 3 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items sans-isc` lists them)
  - 2026-12-18 ISC Stormcast For Friday, December 18th, 2026 https://isc.sans.edu/podcastdetail/10224, (Fri, Dec 18th) <https://isc.sans.edu/diary/rss/33640>
  - 2026-12-18 Proactive Leadership Communication as Part of Incident Management, (Fri, Dec 18th) <https://isc.sans.edu/diary/rss/33636>
  - 2026-12-17 Probing for AI Tooling: MCP Scans and AI-Named SSH Logins &#x5b;Guest Diary&#x5d;, (Thu, Dec 17th) <https://isc.sans.edu/diary/rss/33596>
notes …26-11-27 block was transient; recipe unchanged. | 2026-12-14 2026-12-14 (S3): extract of isc.sans.edu diary pages returns an Access Restricted block page from this container; WebFetch reads the diary.

## schneier — Schneier on Security [standard/active, new, lookback 26 h, rss, rel C]
url https://www.schneier.com/blog/ · feed https://www.schneier.com/feed/atom/ · recipe `extract https://www.schneier.com/`
probe: new, 1 unseen in-window item(s)
  - 2026-12-17 New Cryptanalytic Results Against ECC <https://www.schneier.com/blog/archives/2026/12/new-cryptanalytic-results-against-ecc.html>
notes …ainer, and the reader passes the feed through as raw XML, which the probe and `feed` now parse with dates (before, the reader fallback found no items). Where the reader is out too, read with WebFetch.

## securityaffairs — Security Affairs [standard/active, new, lookback 26 h, rss, rel C]
url https://securityaffairs.com/ · feed https://securityaffairs.com/feed
probe: new, 4 unseen in-window item(s)
  - 2026-12-17 U.S. CISA adds Barracuda, Drupal and Ping Identity PingAM flaws to its Known Exploited Vulnerabilities catalog <https://securityaffairs.com/205827/hacking/u-s-cisa-adds-barracuda-drupal-and-ping-identity-pingam-flaws-to-its-known-exploited-vulnerabilities-catalog.html> [covered? drupal → 2026-12-17/drupal-core-sa-core-2026-020-cve-2026-154269-json-api-access (publisher not cited, dated after its last update)]
  - 2026-12-17 EU Fines TikTok a Record €1.91 Billion Over Addictive Design <https://securityaffairs.com/205806/laws-and-regulations/eu-fines-tiktok-a-record-e1-91-billion-over-addictive-design.html>
  - 2026-12-17 Poland’s Energy Sector Faces Another Cyberattack, One Year After DynoWiper <https://securityaffairs.com/205799/security/polands-energy-sector-faces-another-cyberattack-one-year-after-dynowiper.html>
  - 2026-12-17 U.S. CISA adds a record-breaking 22 vulnerabilities to its Known Exploited Vulnerabilities catalog <https://securityaffairs.com/205774/security/u-s-cisa-adds-a-record-breaking-22-vulnerabilities-to-its-known-exploited-vulnerabilities-catalog.html>
notes …y outlet; always pivot to the primary advisory it links. Status stays active. | 2026-11-02 intel run (S3): rss_url pinned to https://securityaffairs.com/feed; `?paged=N` pages back ten items per page.

## securityweek — SecurityWeek [standard/active, new, lookback 26 h, rss, rel B]
url https://www.securityweek.com/ · feed https://www.securityweek.com/feed/
probe: new, 7 unseen in-window item(s)
  - 2026-12-17 PHP Security Updates Resolve Critical Code Execution Vulnerabilities <https://www.securityweek.com/php-security-updates-resolve-critical-code-execution-vulnerabilities/>
  - 2026-12-17 Redis Development Systems Hacked, Customer Data Exposed <https://www.securityweek.com/redis-development-systems-hacked-customer-data-exposed/>
  - 2026-12-17 US Justice Department Reportedly Hacked via NemesIIS Vulnerability <https://www.securityweek.com/us-justice-department-reportedly-hacked-via-nemesiis-vulnerability/> [covered? nemesiis → 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net (publisher not cited, dated after its last update)]
  - 2026-12-17 Microsoft Flags In-the-Wild Exploitation of IIS2Bleed Vulnerability <https://www.securityweek.com/microsoft-flags-in-the-wild-exploitation-of-iis2bleed-vulnerability/>
  - 2026-12-17 Abbott Data Breach Reportedly Impacts 14.5 Million People <https://www.securityweek.com/abbott-data-breach-reportedly-impacts-14-5-million-people/>
  - 2026-12-17 Code Execution Flaw in Cisco Firewalls Exploited in Attacks <https://www.securityweek.com/code-execution-flaw-in-cisco-firewalls-exploited-in-attacks/>
  - 2026-12-17 Irregular Bags $200 Million at $1.5 Billion Valuation <https://www.securityweek.com/irregular-bags-200-million-at-1-5-billion-valuation/>
notes …d is now rss with that feed; WebFetch stays the fallback for article bodies extract cannot read. | 2026-11-11 run note: the feed is only 10 items deep; a 146 h lookback needs WebFetch of the homepage.

## seqrite-labs — Seqrite Labs (Quick Heal Technologies research arm) [standard/active, new, lookback 26 h, rss, rel B]
url https://www.seqrite.com/blog/ · feed https://www.seqrite.com/blog/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-17 How Can Cyber Threat Intelligence Improve Proactive Security? <https://www.seqrite.com/blog/how-can-cyber-threat-intelligence-improve-proactive-security/>
notes …29: rss_url pinned to https://www.seqrite.com/blog/feed/ (fetch_method is rss but the feed lived only in the notes, so it never reached the research slice). (2026-09-29 operator-directed setup review)

## socradar — SOCRadar (Threat Research Unit) [standard/active, new, lookback 26 h, bridge, rel C]
url https://socradar.io/blog/ · feed https://socradar.io/feed/
probe: new, 4 unseen in-window item(s)
  - 2026-12-17 PHP Security Update Fixes 5 Critical Flaws, Including mod_php RCE <https://socradar.io/blog/php-security-update-critical-flaws/>
  - 2026-12-17 Top 10 Free AI Vulnerability Scanning Tools <https://socradar.io/blog/top-free-ai-vulnerability-scanning-tools/>
  - 2026-12-17 Redis GitHub Breach: Hijacked Accounts Dump CI Secrets <https://socradar.io/blog/redis-github-breach-ci-secrets/>
  - 2026-12-17 FortiWeb, Cisco ASA and SAP NetWeaver Flaws Exploited in the Wild <https://socradar.io/blog/fortiweb-cisco-asa-sap-netweaver-flaws-exploited/> [covered? netweaver → 2026-11-10/sap-november-2026-cna-records-four-unauth-cvss-10-rows (publisher not cited, dated after its last update); fortiweb → 2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path (publisher not cited, dated after its last update)]
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## talos — Cisco Talos [standard/active, new, lookback 26 h, rss, rel B]
url https://blog.talosintelligence.com/ · feed https://blog.talosintelligence.com/rss/
probe: new, 1 unseen in-window item(s)
  - 2026-12-17 Pour one out for our incident response friends <https://blog.talosintelligence.com/pour-one-out-for-our-incident-response-friends/>
notes … rather than retrying the same UA.. | 2026-07-05 admiralty audit: B — original Cisco threat-research lab; live. Keep active. | 2026-09-30 intel run: RSS returns 15 dated items on the direct transport.

## technadu — TechNadu [standard/active, new, lookback 26 h, rss, rel C]
url https://www.technadu.com/ · feed https://www.technadu.com/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-17 Windscribe VPN to Leave and Move Headquarters Out of Canada Over Bill C-22 <https://www.technadu.com/windscribe-vpn-to-leave-canada-following-bill-c-22-passage/653865/>
notes …le. | 2026-10-21 (2026-10-21T0256Z-intel, S3): `extract` on article URLs is served by the metered reader and returns only navigation boilerplate; use the feed summaries and pivot to the named primary.

## therecord — The Record (Recorded Future News) [standard/active, new, lookback 26 h, rss, rel B]
url https://therecord.media/ · feed https://therecord.media/feed · recipe `sitemap https://therecord.media/sitemaps/page-1.xml --prefix https://therecord.media/`
probe: new, 9 unseen in-window item(s) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-17 spyware maker candiru developed zero click exploit targeting wechat <https://therecord.media/spyware-maker-candiru-developed-zero-click-exploit-targeting-wechat>
  - 2026-12-17 canada alberta cyberattack data <https://therecord.media/canada-alberta-cyberattack-data>
  - 2026-12-17 house votes to extend powerful surveillance law but faces obstacles senate <https://therecord.media/house-votes-to-extend-powerful-surveillance-law-but-faces-obstacles-senate>
  - 2026-12-17 google ai overview ftc <https://therecord.media/google-ai-overview-ftc>
  - 2026-12-17 belarus silver fox china malware <https://therecord.media/belarus-silver-fox-china-malware>
  - 2026-12-17 italy fashion ransomware cyberattacks <https://therecord.media/italy-fashion-ransomware-cyberattacks>
  - 2026-12-17 germany android malware infection <https://therecord.media/germany-android-malware-infection>
  - 2026-12-17 swiss ncsc warns of ai driving attacks on critical infrastructure <https://therecord.media/swiss-ncsc-warns-of-ai-driving-attacks-on-critical-infrastructure>
  - 2026-12-17 scam malware android ios ghostbroker darkswordbroker <https://therecord.media/scam-malware-android-ios-ghostbroker-darkswordbroker>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## zimperium-zlabs — Zimperium zLabs [standard/active, new, lookback 26 h, rss, rel B]
url https://zimperium.com/blog · feed https://zimperium.com/blog/rss.xml
probe: new, 2 unseen in-window item(s)
  - 2026-12-17 Extended Rapid Response: Zimperium Uncovers a 471 New Domains Behind the Kylin DHL Impersonation Smishing Kit <https://zimperium.com/blog/extended-rapid-response-zimperium-uncovers-a-471-new-domains-behind-the-kylin-dhl-impersonation-smishing-kit>
  - 2026-12-17 The iOS Exploit Threat is Escalating: What Government Agencies Need to Know Now <https://zimperium.com/blog/the-ios-exploit-threat-is-escalating-what-government-agencies-need-to-know-now>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## zscaler-threatlabz — Zscaler ThreatLabz [standard/active, new, lookback 26 h, rss, rel B]
url https://www.zscaler.com/blogs/security-research · feed https://www.zscaler.com/blogs/feeds/security-research
probe: new, 2 unseen in-window item(s)
  - 2026-12-17 Automated C2 Extraction For The Warden Information Stealer <https://www.zscaler.com/blogs/security-research/automated-c2-extraction-warden-information-stealer>
  - 2026-12-17 ThreatLabz 2026 Mobile Report: How AI Is Reshaping Android Malware <https://www.zscaler.com/blogs/security-research/threatlabz-2026-mobile-report-how-ai-reshaping-android-malware>
notes …ty-research listing shows only marketing posts. | 2026-10-18 (S3): the feed https://www.zscaler.com/blogs/feeds/security-research surfaced the NetScaler exploitation post; `extract` reads the article.

## symantec-security-com — Symantec / Broadcom (Threat Hunter Team) [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.security.com/threat-intelligence · feed https://www.security.com/rss/v1/blogs/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-17 Mooncrack: Attacker Targets AI Gateways for Cloud Takeover and Credential Theft <https://www.security.com/threat-intelligence/mooncrack-ai-gateway-credential-theft>
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## theregister-security-feed — The Register, Security (discovery feed) [standard/active, new, lookback 26 h, rss, rel C]
url https://www.theregister.com/security/ · feed https://www.theregister.com/security/headlines.atom
probe: new, 13 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items theregister-security-feed` lists them)
  - 2026-12-18 How AI Enables Proactive Prevention: Introducing 'Frontier Virtual Patching' <https://www.theregister.com/security/2026/12/18/sponsored-how-ai-enables-proactive-prevention-introducing-frontier-virtual-patching/5317061>
  - 2026-12-18 Secure hybrid clouds and AI workloads with next-gen software firewalls <https://www.theregister.com/security/2026/12/18/sponsored-secure-hybrid-clouds-and-ai-workloads-with-next-gen-software-firewalls/5317072>
  - 2026-12-18 Cisco inferno: 10.0-rated firewall flaw already under attack <https://www.theregister.com/patches/2026/12/17/cisco-inferno-100-rated-firewall-flaw-already-under-attack/5317544>
  - 2026-12-17 Inception joins the ARTEX hacking party <https://www.theregister.com/cyber-crime/2026/12/17/inception-joins-the-artex-hacking-party/5317534>
  - 2026-12-17 Spyware maker vibe coded a zero-click exploit in WeChat <https://www.theregister.com/research/2026/12/17/spyware-maker-vibe-coded-a-zero-click-exploit-in-wechat/5317501>
  - 2026-12-17 OpenAI's GPT-6.3 Astra guesses iPhone PINs from videos of thumb movements <https://www.theregister.com/security/2026/12/17/openais-gpt-63-astra-guesses-iphone-pins-from-videos-of-thumb-movements/5317387>
  - 2026-12-17 Imagine a social network without the surveillance <https://www.theregister.com/security/2026/12/17/nodle-uses-mutual-contact-discovery-mcd-protocol-to-create-a-social-network-without-the-surveillance/5317494>
  - 2026-12-17 Oracle squashes critical database bug that's been lurking since 2002 <https://www.theregister.com/security/2026/12/17/oracle-squashes-critical-database-bug-thats-been-lurking-since-2002/5317373>
  - 2026-12-17 US Justice Department caught up in AI-powered NemesIIS hacking spree <https://www.theregister.com/security/2026/12/17/us-justice-department-caught-up-in-ai-powered-nemesiis-hacking-spree/5317290> [covered? nemesiis → 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net (publisher not cited, dated after its last update)]
  - 2026-12-17 Happy New Year! Exchange Online to start blocking SMTP Basic Auth in January <https://www.theregister.com/saas/2026/12/17/happy-new-year-exchange-online-to-start-blocking-smtp-basic-auth-in-january/5317272>
  - 2026-12-17 MySQL database dump left online for anyone to download <https://www.theregister.com/security/2026/12/17/mysql-database-dump-left-online-for-anyone-to-download/5317143>
  - 2026-12-17 Hackers net Liverpool FC fans' personal data in Yotpo break-in <https://www.theregister.com/security/2026/12/17/hackers-net-liverpool-fc-fans-personal-data-in-yotpo-break-in/5317253>
  - … 1 more: `python3 tools/plan_sweep.py <run-id> --items theregister-security-feed`
notes …s the article body (confirmed on four articles). | 2026-11-24 intel fire (v4.25): `extract` of article pages returns navigation chrome only; read articles with `url <URL>` and strip tags, or WebFetch.

## cloudsek-triad — CloudSEK TRIAD (adversary intelligence) [standard/active, new, lookback 26 h, rss, rel B]
url https://www.cloudsek.com/blog · feed https://www.cloudsek.com/blog/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-17 Cracks in the Armor: Inside the WhiteArmor Ransomware Affiliate Panel <https://www.cloudsek.com/blog/whitearmor-ransomware-affiliate-panel-inside-extortion-operations>
notes …inct runs, sources.promotion_due); the React2Keys write-up is full length, reads with `extract` and is the primary of the published entry 2026-12-01/react2keys-react2shell-credential-harvest-cloudsek.

## previdian — Previdian (exploitation intelligence) [standard/active, new, lookback 26 h, bridge, rel C]
url https://previdian.com/CVE-2026-21589 · recipe `sitemap https://previdian.com/ --prefix https://previdian.com/CVE-`
probe: new, 2 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  CVE-2026-154269 Drupal Drupal core · CISA 2026-12-17 Recorded 23 hours before CISA KEV <https://previdian.com/CVE-2026-154269> [covered? CVE-2026-154269 → 2026-12-17/drupal-core-sa-core-2026-020-cve-2026-154269-json-api-access (publisher not cited)]
  -  CVE-2026-151754 Barracuda Email Security Gateway (ESG) · CISA 2026-12-17 Recorded 9 hours before CISA KEV <https://previdian.com/CVE-2026-151754> [covered? CVE-2026-151754 → 2026-12-17/cve-2026-151754-barracuda-email-security-gateway (publisher not cited)]
notes …(platform review, v4.96): health_cmd set so the planner probes this record mechanically, tested live: the homepage's recent per-CVE pages read as an undated sitemap (its sitemap-kevs.xml answers 403).

## lumen-black-lotus-labs — Lumen Black Lotus Labs [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.lumen.com/en-us/security/black-lotus-labs.html · recipe `sitemap https://www.lumen.com/blog/sitemap.xml`
probe: new, 4 unseen in-window item(s) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-17 reliable network connectivity kb transportation <https://www.lumen.com/blog/en-us/reliable-network-connectivity-kb-transportation>
  - 2026-12-17 lumen defender plus is now available with dedicated internet access <https://www.lumen.com/blog/en-us/lumen-defender-plus-is-now-available-with-dedicated-internet-access> [listed before: its lastmod moved, not a new post]
  - 2026-12-17 powering connected operations how fsioffice is preparing for the next era of business intelligence <https://www.lumen.com/blog/en-us/powering-connected-operations-how-fsioffice-is-preparing-for-the-next-era-of-business-intelligence> [listed before: its lastmod moved, not a new post]
  - 2026-12-17 defender impact artex ai pentest dec26 <https://www.lumen.com/blog/en-us/defender-impact-artex-ai-pentest-dec26> [listed before: its lastmod moved, not a new post]
notes …tmod (newest 2026-12-04), Black Lotus Labs posts among them (chaos-go-based-swiss-army-knife-malware, 2026-12-01). The query-index.json recipe above stays the way to filter for Black Lotus Labs posts.

## report-uri-blog — Report URI blog (Scott Helme) [standard/candidate, new, lookback 26 h, rss, rel B]
url https://blog.report-uri.com/ · feed https://blog.report-uri.com/rss/
probe: new, 1 unseen in-window item(s)
  - 2026-12-17 Magecart Supply Chain Attack: UserWay Accessibility Widget Compromised <https://blog.report-uri.com/magecart-supply-chain-attack-userway-accessibility-widget-compromised/>
notes … `extract` reads most posts but returns raw HTML on some (read the gh-content section block). Contributed 3 in-lookback items (DarkSword expired-domain chain, fake-Stripe Magecart, Fileside ClickFix).

## iverify-blog — iVerify (mobile threat research) [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.iverify.com/blog · feed https://rss.iverify.com/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-17 Burned Bugs, Cheap Reach: November Coruna and DarkSword Infections Hit New High <https://www.iverify.com/blog/coruna-darksword-infections-november-2026> [covered? darksword → 2026-10-28/deadtag-expired-tag-domains-coruna-darksword-iphone-kits (publisher cited, dated after its last update)]
notes …record every fire instead of waiting for rotation (50 dated items, newest 2026-11-23). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## blick-ch — Blick [standard/active, new, lookback 26 h, rss, rel C]
url https://www.blick.ch/wirtschaft/ · feed https://www.blick.ch/schweiz/rss.xml
probe: new, 18 unseen in-window item(s)
  - 2026-12-17 Hacker melden Mega-Angriff auf Galaxus <https://www.blick.ch/schweiz/zuerich/zoo-zuerich-hack-bei-aleno-gefaehrdet-besucherdaten/gbw4p5d>
  - 2026-12-17 Ex-Rennfahrer zu Haftstrafe verurteilt <https://www.blick.ch/schweiz/westschweiz/waadt/ex-rennfahrer-zu-haftstrafe-wegen-schaendung-verurteilt/nw8h3dh>
  - 2026-12-17 Wegen Parkplatz-Knatsch in der blauen Zone – Beck schliesst Laden für immer <https://www.blick.ch/schweiz/zuerich/winterthurer-beck-muss-schliessen-wegen-knatsch-um-parkzone/ts6s06g>
  - 2026-12-17 Jetzt fliegt auch EasyJet auf gehypte Mittelmeerinsel <https://www.blick.ch/schweiz/basel/easyjet-neue-fluege-ab-basel-nach-salerno-und-zakynthos-ab-2027/bnm4s1p>
  - … 14 more: `python3 tools/plan_sweep.py <run-id> --items blick-ch`
notes …l returned the ten newest items with pubDate and link verbatim, so read the feed through WebFetch while the container is refused. Switch fetch_method to webfetch only if the 403 persists across fires.

## specterops — SpecterOps [standard/active, new, lookback 26 h, rss, rel B]
url https://specterops.io/blog/ · feed https://specterops.io/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-17 Introducing Manticore, a Go library for Building Security Tools <https://specterops.io/blog/2026/12/17/introducing-manticore-a-go-library-for-building-security-tools/>
notes …lary; it published a same-day analysis of the ConnectWise SkyKick Microsoft 365 incident (2026-10-17). Working feed https://specterops.io/feed/. Candidate: promote to active after 3 contributing runs.

## opensourcemalware — OpenSourceMalware [standard/active, new, lookback 26 h, rss, rel B]
url https://opensourcemalware.com/blog · feed https://opensourcemalware.com/rss.xml
probe: new, 1 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items opensourcemalware` lists them)
  - 2026-12-18 The OpenSourceMalware Show #34 <https://opensourcemalware.com/blog/the-opensourcemalwareshow-episode34>
notes …tHub data (the OVHcloud CLI release-asset replacement of 2026-10-19 rests on its analysis); feed https://opensourcemalware.com/rss.xml verified. Candidate: promote to active after 3 contributing runs.

## forescout-research — Forescout Research, Vedere Labs [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.forescout.com/blog/ · feed https://www.forescout.com/feed
probe: new, 1 unseen in-window item(s)
  - 2026-12-17 NemesIIS: How Forescout Helps You Find and Protect Exposed IIS Servers <https://www.forescout.com/blog/nemesiis-how-forescout-helps-you-find-and-protect-exposed-iis-servers/> [covered? nemesiis → 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net (publisher not cited, dated after its last update)]
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-12-01). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## nau-ch — nau.ch (Keystone-SDA relay, carries cantonal communiqués verbatim) [standard/active, new, lookback 26 h, bridge, rel C]
url https://www.nau.ch/ · recipe `sitemap https://www.nau.ch/news/digital --prefix https://www.nau.ch/news/digital/`
probe: new, 1 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  Windows BIOS am Ende – Microsoft setzt ab 2027 auf UEFI <https://www.nau.ch/news/digital/windows-bios-am-ende-microsoft-setzt-ab-2027-auf-uefi-67216858>
notes …ine carries a security word. | 2026-12-12 (2026-12-12T0356Z-intel): promoted candidate to active, cited by published entries from 3 distinct runs (latest 2026-12-12T0356Z-intel; sources.promotion_due)

## imperva-threat-research — Imperva Threat Research (Red Team validation write-ups) [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.imperva.com/blog/ · feed https://www.imperva.com/blog/feed
probe: new, 1 unseen in-window item(s)
  - 2026-12-17 Imperva Protects Against CVE-2026-151070 and CVE-2026-151113 PHP Vulnerabilities <https://www.imperva.com/blog/imperva-protects-against-cve-2026-151070-and-cve-2026-151113-php-vulnerabilities/>
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-12-01). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## blackpoint-cyber — Blackpoint Cyber (Adversary Pursuit Group) [standard/active, new, lookback 26 h, bridge, rel B]
url https://blackpointcyber.com/blog/ · recipe `sitemap https://blackpointcyber.com/bp_resources-sitemap.xml --prefix https://blackpointcyber.com/blog/`
probe: new, 1 unseen in-window item(s) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-17 the next move where ai is headed msps <https://blackpointcyber.com/blog/the-next-move-where-ai-is-headed-msps/>
notes …so the planner probes the lastmod dates of /blog/ URLs and skips the record when nothing changed in its lookback (1325Z retro R2). Titles are slugs and lastmod is a change date, never a citation date.

## arctic-wolf-labs — Arctic Wolf Labs (adversary research blog and wolf-tools pack_alerts on GitHub) [standard/active, new, lookback 26 h, rss, rel B]
url https://arcticwolf.com/resources/blog/ · feed https://arcticwolf.com/resources/blog/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-17 Attackers Can Bypass Your Endpoint Security. They Can’t Bypass Intent. <https://arcticwolf.com/resources/blog/attackers-can-bypass-your-endpoint-security-they-cant-bypass-intent/>
notes …ts are product marketing and pack_alerts alerts appear only on GitHub, so judge each item. | 2026-11-16 (intel): promoted to active: the digest counts published entries from 5 distinct runs citing it.

## aws-security-blog — Amazon Threat Intelligence (AWS Security Blog) [standard/active, new, lookback 26 h, rss, rel B]
url https://aws.amazon.com/blogs/security/ · feed https://aws.amazon.com/blogs/security/feed/
probe: new, 3 unseen in-window item(s), 2 triaged and dropped by an earlier fire (`--items aws-security-blog` lists them)
  - 2026-12-17 Build a data-residency-compliant AI assistant with Amazon Bedrock AgentCore <https://aws.amazon.com/blogs/security/build-a-data-residency-compliant-ai-assistant-with-amazon-bedrock-agentcore/>
  - 2026-12-17 Manage time-bound access to customer accounts with AWS IAM Cross Organization Delegation and Access <https://aws.amazon.com/blogs/security/manage-time-bound-access-to-customer-accounts-with-aws-iam-cross-organization-delegation-and-access/>
  - 2026-12-17 How AWS and OpenAI created a more secure training environment for frontier models <https://aws.amazon.com/blogs/security/how-aws-and-openai-created-a-more-secure-training-environment-for-frontier-models/>
notes …11-17. Added as a candidate; promote after three contributing runs. | 2026-11-24 intel fire (v4.25): promoted candidate to active: cited by 3 or more distinct runs (state digest sources.promotion_due)

## unit42-timely-threat-intel — Palo Alto Networks Unit 42 timely threat intel (GitHub) [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel · feed https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commits/main.atom
probe: new, 5 unseen in-window item(s)
  - 2026-12-17 Update 2026-12-17-JScript-dropper-leads-to-RMM-software.txt <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/0fc2aa11df5567b0b396ce5d3e381dc547ab61de>
  - 2026-12-17 Update 2026-12-17-attack-on-exposed-MSSQL-server.txt <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/987f73f47bbc033eef06b091ece57dbe0e3cd345>
  - 2026-12-17 Update 2026-12-17-JScript-dropper-leads-to-RMM-software.txt <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/c8d4eae3169c892488a33e42e97401b5147030b7>
  - 2026-12-17 Add files via upload <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/9aa25f2db5c51ff10c70f9893c4fdc47f03962c0>
  - 2026-12-17 Add files via upload <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/5dba23d32d9acd33cbe449a61e2d791318636dfd>
notes …55Z-intel). Promotion now counts only the source's own account, raw.githubusercontent.com included (content_model.cites_source), so one more contributing run promotes it. Candidates stay in the sweep.

## okta-threat-intelligence — Okta Threat Intelligence (blog) [standard/candidate, new, lookback 26 h, rss, rel B]
url https://www.okta.com/blog/threat-intelligence/ · feed https://www.okta.com/blog/threat-intelligence.rss
probe: new, 1 unseen in-window item(s)
  - 2026-12-17 State-aligned ARTEX operator targets chipmakers and newsmakers <https://www.okta.com/blog/threat-intelligence/state-aligned-artex-operator-targets-chipmakers-and-newsmakers/>
notes …candidate, 168 h lookback) returned the 2026-11-23 disposable-email post. FETCH: `feed https://www.okta.com/blog/threat-intelligence.rss 10` works over https; rss_url and fetch_method set accordingly.

## opensec-blog — OpenSec (opensec.in research blog) [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://opensec.in/blog/nfs2root-cve-2026-99362 · feed https://opensec.in/blog/feed.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-17 escape2shell (CVE-2026-128988): one byte turns PHP's shell escaping into a shell <https://opensec.in/blog/escape2shell-cve-2026-128988>
notes … record every fire instead of waiting for rotation (3 dated items, newest 2026-12-01). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## threatdown-blog — ThreatDown (Malwarebytes managed detection and response blog) [standard/candidate, new, lookback 26 h, rss, rel B]
url https://www.threatdown.com/blog/ · feed https://www.threatdown.com/blog/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-17 Inside Barracuda ransomware: ClickFix, DLL side-loading, and BYOVD <https://www.threatdown.com/blog/inside-barracuda-ransomware/>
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
English headlines naming the actors, campaigns, malware and tools the window's threat, incident and research entries carry most (searched: Akira, Shahid Kaveh, CyberAv3ngers, PLUME CASTLE, FLASHHILL, COLDSTART, ARTEX, Cairn, Ven0m, Booba). Each is a candidate development on a covered story: drill a line only for what its entry lacks (a new victim or victim class, a new vector, CVE or capability, an authority statement or attribution), claim it first and pivot to the primary (the authority, the lab, the victim). A line that names a government or critical-infrastructure victim gets a ledger note with its disposition.
31 article(s) an earlier fire's agents already saw are left out.
2026-12-18 03:45Z | Bleap | bleap.finance | 1 ETH to ARTEX - Ethereum to The Terminator Live Exchange Rate
2026-12-18 03:33Z | Live Trading News | livetradingnews.com | ARTEX AI Cyberattack: Why Quantum Security Can't Wait → https://www.livetradingnews.com/artex-ai-cyberattack-why-quantum-security-cant-wait
2026-12-18 00:24Z | OrcaRouter | orcarouter.ai | ARTEX NemesIIS Campaign: 81 U.S. Government Servers in Under 13 Hours [covered? nemesiis → 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net (dated after its last update)]
2026-12-18 00:08Z | Coinpaper | coinpaper.com | ARTEX AI Cyberattacks: Could Cybersecurity Stocks Benefit in 2027? → https://coinpaper.com/40684/artex-ai-cyberattacks-could-cybersecurity-stocks-benefit-in-2027
2026-12-17 23:01Z | New York Post | nypost.com | Chinese ‘Terminator’ bot ARTEX breaches 81 US government servers in ‘unprecedented’ AI crime wave → https://nypost.com/2026/12/17/us-news/chinas-artex-breaches-81-us-government-servers-report/
2026-12-17 22:58Z | Cyber Daily | cyberdaily.au | In Conversation with CrowdStrike’s Michael Sentonas: “That's what makes ARTEX so devastating. It's changed everything.”
2026-12-17 22:28Z | The Register | theregister.com | Inception joins the ARTEX hacking party → https://www.theregister.com/cyber-crime/2026/12/17/inception-joins-the-artex-hacking-party/5317534
2026-12-17 19:55Z | Field Effect | fieldeffect.com | ARTEX and AI-powered hacking: Hype vs. Reality
2026-12-17 15:19Z | Cyber Magazine | cybermagazine.com | Akira Ransomware Takedown: Halcyon on Why It Matters → https://cybermagazine.com/hacking-malware/akira-ransomware-takedown
2026-12-17 12:38Z | USA Herald | usaherald.com | Akira ransomware crackdown reveals FBI’s early warnings

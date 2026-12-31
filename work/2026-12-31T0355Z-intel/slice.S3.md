# Your mission (S3)

Which primary technical research in-window changes how a defender reasons about a technique class? Which malware analyses carry detection-relevant behavior? Which new clusters or attribution shifts came from telemetry-holding labs? Did a periodic or annual report land (flag `ANNUAL REPORT — {name}`)? What did the English press report in-window about the names in the organization's threat model (the threat watch closing `slice.S3.md`, where a date beside a name is its lookback), and does any line add a victim, vector, capability, authority statement or attribution the entry lacks? Shape: lab write-ups read in full (never the digest), original investigative reporting. A repackaging of another lab's finding is a lead to that lab.

# Slice S3 — 55 records (window 50 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row). An item marked `[covered? <term> → <entry>]` names a story that in-window entry carries (its parenthesis: whether the entry cites this publisher, and whether the item is dated after the entry's last update): open it only when its title promises a development the entry lacks, which an uncited publisher or a later date makes likely (`coverage_lookup.py check` prints the entry), and when the term is a false match, triage it as new. A mark reading `<CVE> (older entry)` names an entry outside the coverage window that carries the CVE: news on it is most likely a development, an update record on that entry when it clears PD-11.

## acronis-tru — Acronis Threat Research Unit (TRU) [standard/active, new, lookback 50 h, rss, rel B]
url https://www.acronis.com/en/tru/ · feed https://www.acronis.com/en-us/tru/feed.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-29 Cinnabar Starling part 2: Inside an AI-assisted vulnerability exploitation pipeline <https://www.acronis.com/en/tru/posts/cinnabar-starling-part-2-inside-an-ai-assisted-vulnerability-exploitation-pipeline/>
notes …r is three. Reached through the generic bridge transport where a direct fetch is refused. | 2026-10-04: S3 verified RSS https://www.acronis.com/en-us/tru/feed.xml (12 dated items); rss_url now pinned.

## crowdstrike — CrowdStrike Threat Research [standard/active, new, lookback 50 h, rss, rel B]
url https://www.crowdstrike.com/en-us/blog/category.counter-adversary-operations/ · feed https://www.crowdstrike.com/en-us/blog/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-30 Defend Against Agentic Offensive Frameworks with the Falcon Platform <https://www.crowdstrike.com/en-us/blog/stop-agentic-offensive-frameworks-falcon-platform/>
notes …). The probe keeps the dated all-blog feed, which carries product posts too. The health check now judges a titles-only feed by this same-host page, so the standing irrelevant verdict was a false flag.

## csa-labs — Cloud Security Alliance — Lab Space (Research Notes) [standard/active, new, lookback 50 h, bridge, rel C]
url https://labs.cloudsecurityalliance.org/research/ · recipe `sitemap https://labs.cloudsecurityalliance.org/news-sitemap.xml --prefix https://labs.cloudsecurityalliance.org/research/`
probe: new, 16 unseen in-window item(s)
  - 2026-12-30 Frontier Ready Daily - 30 December 2026 <https://labs.cloudsecurityalliance.org/research/frontier-ready-daily-20261230/>
  - 2026-12-30 CISO Daily Briefing - 2026-12-30 <https://labs.cloudsecurityalliance.org/research/alt-ciso-briefing-2026-12-30/>
  - 2026-12-30 CISO Daily Briefing - December 30, 2026 <https://labs.cloudsecurityalliance.org/research/ciso-daily-briefing-20261230/>
  - 2026-12-30 Undisclosed Telemetry in AI Clients: Lessons From Umber Finch <https://labs.cloudsecurityalliance.org/research/csa-research-note-ai-client-telemetry-consent-umber-finch-20/>
  - 2026-12-30 Gemini 4 Code Theft: Frontier Models as Espionage Targets <https://labs.cloudsecurityalliance.org/research/csa-research-note-gemini-4-model-code-theft-frontier-lab-sec/>
  - 2026-12-30 UI-TARS MCP Server Exploitation: When the Fix Never Ships <https://labs.cloudsecurityalliance.org/research/csa-research-note-ui-tars-mcp-server-cve-2026-81735-npm-unpa/>
  - 2026-12-30 ASF Syncope Demo Breach: Demo Environments as Attack Surface <https://labs.cloudsecurityalliance.org/research/csa-research-note-asf-syncope-demo-breach-cve-2026-149407-20/>
  - 2026-12-30 Citrix Endpoint Management Cloud Breach: The MDM Control Plane as Credential Vault <https://labs.cloudsecurityalliance.org/research/csa-research-note-citrix-cem-cloud-breach-mdm-credential-rot/> [covered? citrix endpoint management cloud breach → 2026-12-29/citrix-endpoint-management-cloud-breached-through-apache (publisher not cited, dated after its last update)]
  - 2026-12-29 Frontier Ready Daily - 29 December 2026 <https://labs.cloudsecurityalliance.org/research/frontier-ready-daily-20261229/>
  - 2026-12-29 CISO Daily Briefing - 2026-12-29 <https://labs.cloudsecurityalliance.org/research/alt-ciso-briefing-2026-12-29/>
  - 2026-12-29 CISO Daily Briefing - 2026-12-29 <https://labs.cloudsecurityalliance.org/research/ciso-daily-briefing-20261229/>
  - 2026-12-29 ERP-to-Bank Payment Channel Attacks: Lessons for the AI Era <https://labs.cloudsecurityalliance.org/research/csa-research-note-erp-bank-direct-payment-channel-risk-20261/>
  - … 4 more: `python3 tools/plan_sweep.py <run-id> --items csa-labs`
notes …e health check reads it inside the container (extract+direct), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## cyberscoop — CyberScoop [standard/active, new, lookback 50 h, rss, rel B]
url https://cyberscoop.com/ · feed https://cyberscoop.com/feed/
probe: new, 6 unseen in-window item(s)
  - 2026-12-30 Some encryption algorithms need to be mitigated ‘immediately,’ federal agencies warn <https://cyberscoop.com/federal-agencies-warn-mitigate-encryption-algorithms-post-quantum-immediately/>
  - 2026-12-30 How AI can help federal cyber defenders outpace adversaries <https://cyberscoop.com/ai-federal-cyber-defenders-outpace-adversaries-crogl-op-ed/>
  - 2026-12-29 Hackers made off with Google’s AI code, company says in SEC disclosure <https://cyberscoop.com/google-sec-disclosure-gemini-4-carbon-hydrogen-code-theft-breach/>
  - 2026-12-29 Following outcry, Anthropic removes encrypted ‘fingerprinting’ feature for user devices <https://cyberscoop.com/anthropic-removes-system-fingerprinting-check-claude-apps-apology/>
  - 2026-12-29 Hackers breached Citrix’s cloud service for managing work devices <https://cyberscoop.com/citrix-endpoint-management-cloud-breach-cve-2026-90436-apache-axis/> [covered? CVE-2026-90436 → 2026-12-29/citrix-endpoint-management-cloud-breached-through-apache (publisher not cited, dated after its last update); CVE-2026-90436 → 2026-12-26/cve-2026-103052-rsa-authentication-manager-ct-kip (publisher not cited, dated after its last update)]
  - 2026-12-29 In 2027, the hardest part of remediation will be the fix itself <https://cyberscoop.com/2027-software-vulnerability-remediation-ai-supply-chain-sonatype-op-ed/>
notes …26-09-29: rss_url pinned to https://cyberscoop.com/feed/ (fetch_method is rss but the feed lived only in the notes, so it never reached the research slice). (2026-09-29 operator-directed setup review)

## darkreading — Dark Reading [standard/active, new, lookback 50 h, rss, rel C]
url https://www.darkreading.com/rss.xml
probe: new, 4 unseen in-window item(s)
  - 2026-12-30 Africa, Latin America Face Cyber-Risks as Digital Transformation Accelerates <https://www.darkreading.com/cyber-risk/africa-latin-america-cyber-risks-digital-transformation>
  - 2026-12-30 Why One-Size-Fits-All AI Governance Fails in APAC <https://www.darkreading.com/cybersecurity-operations/one-size-ai-governance-fails-apac>
  - 2026-12-29 3 AI Adoption Risks That Can Be Corrected — If You Act Now <https://www.darkreading.com/cybersecurity-operations/ai-adoption-risks-corrected-act-now>
  - 2026-12-29 Panic, Prepare &amp; Nothing Happens: The Paradox of Crisis Prevention <https://www.darkreading.com/cyber-risk/panic-prepare-nothing-paradox-crisis-prevention>
notes …se the feed and pivot to the named primaries instead. | 2026-11-23 run (2026-11-23T0355Z-intel): extract falls through to the metered reader rung; prefer the feed item text where it carries the story.

## gambit-security — Gambit Security [standard/active, new, lookback 50 h, bridge, rel B]
url https://gambit.security/news-resources · recipe `sitemap https://gambit.security/sitemap.xml --prefix https://gambit.security/blog-posts/`
probe: new, 1 unseen in-window item(s) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-30 before you rehearse failure <https://gambit.security/blog-posts/before-you-rehearse-failure>
notes …: the health check reads it inside the container (health_cmd), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## group-ib — Group-IB [standard/active, new, lookback 50 h, rss, rel B]
url https://www.group-ib.com/blog/ · feed https://www.group-ib.com/blog/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-29 How to Vet a Red Team Vendor: A Buyer’s Checklist <https://www.group-ib.com/blog/red-team-vendor-checklist/>
notes …relay research this run; blog RSS at https://www.group-ib.com/blog/rss.xml parsed cleanly and the article body was reachable via `fetch_source.py url`. | 2026-09-30 intel run: RSS confirmed (8 items).

## hackernews — The Hacker News [standard/active, new, lookback 50 h, rss, rel C]
url https://feeds.feedburner.com/TheHackersNews · feed https://feeds.feedburner.com/TheHackersNews
probe: new, 22 unseen in-window item(s), 2 already cited · the 16 with a security word in the title lead, newest first within each group
  - 2026-12-31 Zoho Confirms Hackers Stole Customer Data After Compromising Two Employee Accounts <https://thehackernews.com/2026/12/zoho-confirms-hackers-stole-customer.html>
  - 2026-12-31 AI-Assisted Hackers Abused HaloPSA Ticket API Weeks Before Halo2Shell Disclosure <https://thehackernews.com/2026/12/ai-assisted-hackers-abused-halopsa.html> [covered? halopsa → 2026-12-28/halopsa-halo2shell-public-exploit-chain-for-unauthenticated (publisher cited, dated after its last update)]
  - 2026-12-30 Hacker Exploits Critical Citrix NetScaler Flaw to Obtain 94 Unauthorized Sessions in 8 Seconds <https://thehackernews.com/2026/12/hacker-exploits-critical-citrix.html> [covered? netscaler → 2026-12-12/netscaler-adc-and-gateway-bulletin-ctx697390-four-critical (publisher cited, dated after its last update)]
  - 2026-12-30 New macOS RPG Stealer Poses as Chrome Update to Steal Passwords and Hijack Browser Sessions <https://thehackernews.com/2026/12/new-macos-rpg-stealer-poses-as-chrome.html>
  - 2026-12-30 Thousands of iPhones Infected With Malware That Reads C2 Addresses Hidden in Brand Logos <https://thehackernews.com/2026/12/thousands-of-iphones-infected-with.html>
  - 2026-12-30 CISA Flags 4 Actively Exploited Flaws in GLPI, CAREL and Nu.Validator Behind W3C Breach <https://thehackernews.com/2026/12/cisa-flags-4-actively-exploited-flaws.html>
  - 2026-12-30 Apache Software Foundation Breached via Public Syncope Demo, Exposing Backups and Credentials <https://thehackernews.com/2026/12/apache-software-foundation-breached-via.html>
  - 2026-12-29 Google Confirms Hackers Stole Gemini 4 AI Model Code in Christmas Cyberattack <https://thehackernews.com/2026/12/google-confirms-hackers-stole-gemini-4.html>
  - 2026-12-29 New "BunkerBuster" Linux Kernel Flaw Lets Attackers Reach Services Blocked by IPv6 Firewall Rules <https://thehackernews.com/2026/12/new-bunkerbuster-linux-kernel-flaw-lets.html>
  - 2026-12-29 Laravel Livewire Patches Critical Flaw That Could Let Unauthenticated Attackers Execute PHP Code <https://thehackernews.com/2026/12/laravel-livewire-patches-critical-flaw.html>
  - 2026-12-29 CISA Warns of Active Attacks Exploiting SonicWall, Movable Type, and Rocket Software Flaws <https://thehackernews.com/2026/12/cisa-warns-of-active-exploitation-of.html> [covered? movable type → 2026-12-24/cve-2026-125615-and-cve-2026-144980-movable-type-os-command (publisher not cited, dated after its last update); rocket → 2026-12-26/cve-2026-155261-rocket-terminal-emulator-web-edition (publisher not cited, dated after its last update)]
  - 2026-12-29 Hackers Exploit CVSS 10.0 ByteDance UI-TARS Flaw Still Unpatched in 3 npm Packages <https://thehackernews.com/2026/12/hackers-exploit-cvss-100-bytedance-ui.html>
  - … 10 more: `python3 tools/plan_sweep.py <run-id> --items hackernews`
notes …pped at 50 items (about 3.5 days), shorter than a 148 h lookback; supplement with `url https://thehackernews.com/2026/10/` (monthly archive, not strictly newest-first) and read each post with extract.

## helpnetsecurity — Help Net Security [standard/active, new, lookback 50 h, rss, rel C]
url https://www.helpnetsecurity.com/ · feed https://www.helpnetsecurity.com/feed/ · recipe `sitemap https://www.helpnetsecurity.com/news-sitemap.xml`
probe: new, 9 unseen in-window item(s)
  - 2026-12-30 Companies gave AI agents power they’re struggling to take back <https://www.helpnetsecurity.com/2026/12/30/ai-agents-ai-agent-security-controls-reports/>
  - 2026-12-30 Phishers favor free services provided by Google and Cloudflare <https://www.helpnetsecurity.com/2026/12/30/phisheye-phishing-website-hosting-report/>
  - 2026-12-30 Hottest cybersecurity open-source tools of the month: December 2026 <https://www.helpnetsecurity.com/2026/12/30/hottest-cybersecurity-open-source-tools-of-the-month-december-2026/>
  - 2026-12-30 Security teams rate human threat hunters above LLMs for catching new attacks <https://www.helpnetsecurity.com/2026/12/30/llm-threat-detection-new-attacks/>
  - 2026-12-29 AI agent attacks are noisy, predictable and beatable, says Defused CEO <https://www.helpnetsecurity.com/2026/12/29/simo-kohonen-defused-ai-agent-attacks/>
  - 2026-12-29 AI is changing cybersecurity from the codebase to the factory floor <https://www.helpnetsecurity.com/2026/12/29/ai-cybersecurity-2026-reports/>
  - 2026-12-29 Product showcase: Straja checks suspicious messages and links for signs of fraud <https://www.helpnetsecurity.com/2026/12/29/product-showcase-straja/>
  - 2026-12-29 Automation overtakes humans in responding to high-impact security incidents <https://www.helpnetsecurity.com/2026/12/29/anomali-report-ai-decision-authority-security/>
  - 2026-12-29 Most public safety workers worry about colleagues snooping in sensitive records <https://www.helpnetsecurity.com/2026/12/29/public-safety-cybersecurity-report/>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## hunt-io — Hunt.io [standard/active, new, lookback 50 h, bridge, rel B]
url https://hunt.io/blog · recipe `sitemap https://hunt.io/sitemap.xml --prefix https://hunt.io/blog/`
probe: new, 1 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  2026 in review <https://hunt.io/blog/2026-in-review>
notes …p carries no dates, so the probe compares its pages with the last fire's read and lists the pages added since (slug titles, take each page's date from the page). The first read only records the pages.

## huntress — Huntress Labs [standard/active, new, lookback 50 h, rss, rel B]
url https://www.huntress.com/blog · feed https://www.huntress.com/blog/rss.xml
probe: new, 2 unseen in-window item(s)
  - 2026-12-30 SDR Career Path: How Huntress SDRs Get Promoted <https://www.huntress.com/blog/sdr-career-growth-launchpad>
  - 2026-12-29 2027 Cybercrime Report <https://www.huntress.com/blog/cybercrime-trends-2027>
notes …dates inside; re-read it for later updates. | 2026-11-13 run: the RSS lags the site; after the feed, WebFetch https://www.huntress.com/blog (it showed the 2026-11-12 device-code post the feed lacked).

## krebs — Krebs on Security [standard/active, new, lookback 50 h, rss, rel B]
url https://krebsonsecurity.com/ · feed https://krebsonsecurity.com/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-29 Happy 17th Birthday to KrebsOnSecurity.com <https://krebsonsecurity.com/2026/12/happy-17th-birthday-to-krebsonsecurity-com/>
notes …ms with rich summaries; the feed is the cheaper path.. | 2026-07-05 admiralty audit: B — original investigative journalism, corroborated, strong track record. Reliability HIGH->B, status stays active.

## malware-news — malware.news [standard/active, new, lookback 50 h, rss, rel C]
url https://malware.news · feed https://malware.news/latest.rss
probe: new, 30 unseen in-window item(s) · the feed reaches back only to 2026-12-30T14:45Z: read the listing for what the source published between the lookback start and then
  - 2026-12-31 Amadey panel behind fake “cracked” checker tools <https://malware.news/t/amadey-panel-behind-fake-cracked-checker-tools/128879>
  - 2026-12-31 Installer Panel: a live cryptominer panel behind fake game cheats <https://malware.news/t/installer-panel-a-live-cryptominer-panel-behind-fake-game-cheats/128878>
  - 2026-12-31 Nullset Targets Origin Cranes Group in Australia <https://malware.news/t/nullset-targets-origin-cranes-group-in-australia/128877>
  - 2026-12-31 Nullset Strikes N.A.B Accounting and Tax Services <https://malware.news/t/nullset-strikes-n-a-b-accounting-and-tax-services/128876>
  - 2026-12-31 Cuckleaks Strikes Home Insurance Provider Openly <https://malware.news/t/cuckleaks-strikes-home-insurance-provider-openly/128875>
  - 2026-12-31 Cuckleaks Targets Art Giant Sotheby’s in Ransomware Attack <https://malware.news/t/cuckleaks-targets-art-giant-sotheby-s-in-ransomware-attack/128874>
  - 2026-12-31 BrainCipher Ransomware Attack on Arna Marketing <https://malware.news/t/braincipher-ransomware-attack-on-arna-marketing/128873>
  - 2026-12-31 Rhysida Ransomware Breach Targets US Conec <https://malware.news/t/rhysida-ransomware-breach-targets-us-conec/128872> [covered? rhysida → 2026-12-27/rhysida-affiliate-built-its-intrusion-framework (publisher not cited, dated after its last update)]
  - 2026-12-31 Qilin Ransomware Hits National Beverage <https://malware.news/t/qilin-ransomware-hits-national-beverage/128871>
  - 2026-12-31 Red John Ransomware Attack on RJ-016 Exodus Cryptocurrency Exchange <https://malware.news/t/red-john-ransomware-attack-on-rj-016-exodus-cryptocurrency-exchange/128870>
  - 2026-12-31 Qilin Strikes Carmel Catholic High School in Ransomware Attack <https://malware.news/t/qilin-strikes-carmel-catholic-high-school-in-ransomware-attack/128869>
  - 2026-12-31 Qilin Ransomware Strikes Inner Net <https://malware.news/t/qilin-ransomware-strikes-inner-net/128868>
  - … 18 more: `python3 tools/plan_sweep.py <run-id> --items malware-news`
notes …atest.rss caps at 30 items and /c/news.rss fails; `?page=1..9` on latest.rss reaches back about a week (to 2026-10-02). | 2026-10-19 intel run S3: `feed https://malware.news/latest.rss?page=N 30` for N=1..3 reaches back to 2026-10-14 13:00 UTC; each topic summary carries the originating article link. | 2026-11-06 (S3): `feed ...latest.rss?page=N 30` for N=0..6 reaches back to 2026-10-29 12:35 UTC.

## malwarebytes — Malwarebytes Labs [standard/active, new, lookback 50 h, rss, rel B]
url https://www.malwarebytes.com/blog · feed https://www.malwarebytes.com/blog/feed/
probe: new, 2 unseen in-window item(s)
  - 2026-12-30 5 hard lessons in cybersecurity from 2026 <https://www.malwarebytes.com/blog/ai/2026/12/5-hard-lessons-in-cybersecurity-from-2026>
  - 2026-12-29 If your phone is lost or stolen, do these 5 things first <https://www.malwarebytes.com/blog/mobile/2026/12/if-your-phone-is-lost-or-stolen-do-these-5-things-first>
notes …ews). Reliability HIGH->B, status stays active. | 2026-10-11 quality audit: dated RSS feed on the direct transport, about 20 items per 8 days; for lookbacks beyond a week use the weekly roundup posts.

## ox-security — OX Security Blog [standard/active, new, lookback 50 h, rss, rel C]
url https://www.ox.security/feed/ · feed https://www.ox.security/feed/ · recipe `url --direct https://www.ox.security/feed/`
probe: new, 1 unseen in-window item(s)
  - 2026-12-30 @ironwallet/mcp-server: malicious npm versions 1.3.1 and 1.3.2 <https://www.ox.security/blog/ironwallet-mcp-server-malicious-npm-versions-1-3-1-and-1-3-2/>
notes …he feed. | 2026-12-19 S3 on the 12-19 fire: blog posts are a script shell to extract. The feed's item summaries are the readable text, so cite a post only for what its summary or another reader shows.

## recordedfuture-insikt — Recorded Future Insikt Group [standard/active, new, lookback 50 h, rss, rel B]
url https://www.recordedfuture.com/research/insikt-group · feed https://www.recordedfuture.com/feed
probe: new, 1 unseen in-window item(s)
  - 2026-12-29 Vendor Data Breach Early Detection Guide | Recorded Future <https://www.recordedfuture.com/blog/vendor-data-breach>
notes … with that rss_url; the /research/insikt-group landing page remains a mission page with no dated listing and should not be used for discovery. Contributed the crypting-services market survey this run.

## risky-biz-news — Risky Biz News (Newsletter / Catalin Cimpanu) [standard/active, new, lookback 50 h, rss, rel B]
url https://news.risky.biz/rss/
probe: new, 1 unseen in-window item(s)
  - 2026-12-30 Risky Bulletin: Hackers stole two Google AI models <https://news.risky.biz/risky-bulletin-hackers-stole-two-google-ai-models/>
notes …ies in-feed are short; drill the link for the full bulletin.. | 2026-07-05 admiralty audit: B — established original security journalism (Cimpanu), daily, high signal. Live and fresh; active retained.

## sans-isc — SANS Internet Storm Center [standard/active, new, lookback 50 h, rss, rel B]
url https://isc.sans.edu/diaryarchive.html · feed https://isc.sans.edu/rssfeed.xml · recipe `feed https://isc.sans.edu/rssfeed.xml 10`
probe: new, 3 unseen in-window item(s)
  - 2026-12-30 People Remember how you Make them Feel, (Wed, Dec 30th) <https://isc.sans.edu/diary/rss/33662>
  - 2026-12-29 ISC Stormcast For Tuesday, December 29th, 2026 https://isc.sans.edu/podcastdetail/10232, (Tue, Dec 29th) <https://isc.sans.edu/diary/rss/33660>
  - 2026-12-29 Scan or Attack&#x3f; 51 ToolShell Requests Hit My Honeypot &#x5b;Guest Diary&#x5d;, (Tue, Dec 29th) <https://isc.sans.edu/diary/rss/33658>
notes …26-11-27 block was transient; recipe unchanged. | 2026-12-14 2026-12-14 (S3): extract of isc.sans.edu diary pages returns an Access Restricted block page from this container; WebFetch reads the diary.

## securityaffairs — Security Affairs [standard/active, new, lookback 50 h, rss, rel C]
url https://securityaffairs.com/ · feed https://securityaffairs.com/feed
probe: new, 11 unseen in-window item(s)
  - 2026-12-30 U.S. CISA adds Validator, pluginsGLPI GenericObject, CAREL boss supervisors, and Teclib GLPI flaws to its Known Exploited Vulnerabilities catalog <https://securityaffairs.com/206939/security/u-s-cisa-adds-validator-pluginsglpi-genericobject-carel-boss-supervisors-and-teclib-glpi-flaws-to-its-known-exploited-vulnerabilities-catalog.html>
  - 2026-12-30 Wyoming Declares Cyber Emergency After Wave of Attacks on State Systems <https://securityaffairs.com/206926/cyber-crime/wyoming-declares-cyber-emergency-after-wave-of-attacks-on-state-systems.html>
  - 2026-12-30 Cybercrime in 2026: An Industry That Keeps Breaking Records <https://securityaffairs.com/206911/cyber-crime/cybercrime-in-2026-an-industry-that-keeps-breaking-records.html>
  - 2026-12-30 Two Students Hack Starlink Dishes Without Physical Access <https://securityaffairs.com/206902/hacking/two-students-hack-starlink-dishes-without-physical-access.html>
  - 2026-12-30 P7 iPhone Stealer Hides C2 Servers Inside Nike, Facebook and Telegram Logos <https://securityaffairs.com/206879/malware/p7-iphone-stealer-hides-c2-servers-inside-nike-facebook-and-telegram-logos.html>
  - 2026-12-30 Leaked.cx shuts down after massive data breach exposed 325,000 accounts <https://securityaffairs.com/206862/cyber-crime/leaked-cx-shuts-down-after-massive-data-breach-exposed-325000-accounts.html>
  - 2026-12-29 Hackers Breach Google Testing Environment and Steal Gemini Code <https://securityaffairs.com/206852/ai/hackers-breach-google-testing-environment-and-steal-gemini-code.html>
  - 2026-12-29 Dutch Banks Face Cyber Threats as Customers Lose Online Access <https://securityaffairs.com/206840/security/dutch-banks-face-cyber-threats-as-customers-lose-online-access.html>
  - 2026-12-29 U.S. CISA adds SonicWall SMA1000, Six Apart Movable Type, and Rocket flaws to its Known Exploited Vulnerabilities catalog <https://securityaffairs.com/206828/security/u-s-cisa-adds-sonicwall-sma1000-six-apart-movable-type-and-rocket-flaws-to-its-known-exploited-vulnerabilities-catalog.html> [covered? movable type → 2026-12-24/cve-2026-125615-and-cve-2026-144980-movable-type-os-command (publisher not cited, dated after its last update); rocket → 2026-12-26/cve-2026-155261-rocket-terminal-emulator-web-edition (publisher not cited, dated after its last update)]
  - 2026-12-29 Vim Flaw Allows Command Execution When Opening Text Files <https://securityaffairs.com/206785/security/vim-flaw-allows-command-execution-when-opening-text-files.html>
  - 2026-12-29 Hackers Breached Samsung Through a Vendor, South Korean Lawmaker Says <https://securityaffairs.com/206805/security/hackers-breached-samsung-through-a-vendor-south-korean-lawmaker-says.html>
notes …y outlet; always pivot to the primary advisory it links. Status stays active. | 2026-11-02 intel run (S3): rss_url pinned to https://securityaffairs.com/feed; `?paged=N` pages back ten items per page.

## securityweek — SecurityWeek [standard/active, new, lookback 50 h, rss, rel B]
url https://www.securityweek.com/ · feed https://www.securityweek.com/feed/
probe: new, 12 unseen in-window item(s)
  - 2026-12-30 CISA Urges Immediate Patching of Seven Exploited Vulnerabilities <https://www.securityweek.com/cisa-urges-immediate-patching-of-seven-exploited-vulnerabilities/>
  - 2026-12-30 Oscar Health Data Breaches Impact 8.1 Million People <https://www.securityweek.com/oscar-health-data-breach-impacts-8-1-million-people/>
  - 2026-12-30 Wyoming Becomes Fourth State to Declare Cyber Emergency in December <https://www.securityweek.com/wyoming-becomes-fourth-state-to-declare-cyber-emergency-in-december/>
  - 2026-12-30 Critical ByteDance AI Agent Vulnerability Exploited in Attacks <https://www.securityweek.com/critical-bytedance-ai-agent-vulnerability-exploited-in-attacks/>
  - 2026-12-30 ezTaxReturn Data Breach Impacts 2.6 Million People <https://www.securityweek.com/eztaxreturn-data-breach-impacts-2-6-million-people/>
  - 2026-12-29 Google Working to Identify Hacker Who Stole Gemini AI Code <https://www.securityweek.com/google-working-to-identify-hacker-who-stole-gemini-ai-code/>
  - 2026-12-29 CISO Conversations: James Blake, CISO of CISOs <https://www.securityweek.com/ciso-conversations-james-blake-ciso-of-cisos/>
  - 2026-12-29 Red Hat Investigating Ansible Galaxy Hack <https://www.securityweek.com/red-hat-investigating-ansible-galaxy-hack/> [covered? ansible galaxy → 2026-12-29/ansible-galaxy-compromised-through-a-zero-day (publisher not cited, dated after its last update)]
  - 2026-12-29 Citrix Cloud Service Hacked via Known Apache Vulnerability <https://www.securityweek.com/citrix-cloud-service-hacked-via-known-apache-vulnerability/>
  - 2026-12-29 HaloPSA Zero-Day Halo2Shell Exploited One Day After Disclosure <https://www.securityweek.com/halopsa-zero-day-halo2shell-exploited-one-day-after-disclosure/> [covered? halopsa → 2026-12-28/halopsa-halo2shell-public-exploit-chain-for-unauthenticated (publisher not cited, dated after its last update)]
  - 2026-12-29 PaperCut Rolls Out Patches for Exploited Zero-Days <https://www.securityweek.com/papercut-rolls-out-patches-for-exploited-zero-days/> [covered? papercut → 2026-12-27/cve-2026-94182-papercut-ng-mf-weak-authentication (publisher not cited, dated after its last update); papercut → 2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing (publisher not cited, dated after its last update)]
  - 2026-12-29 Industrial Automation Giant Phoenix Contact Hit by Cyberattack <https://www.securityweek.com/industrial-automation-giant-phoenix-contact-hit-by-cyberattack/>
notes …d is now rss with that feed; WebFetch stays the fallback for article bodies extract cannot read. | 2026-11-11 run note: the feed is only 10 items deep; a 146 h lookback needs WebFetch of the homepage.

## socradar — SOCRadar (Threat Research Unit) [standard/active, new, lookback 50 h, bridge, rel C]
url https://socradar.io/blog/ · feed https://socradar.io/feed/
probe: new, 7 unseen in-window item(s)
  - 2026-12-30 Ansible Galaxy Breach Exposed Admin Credentials and GitHub Tokens <https://socradar.io/blog/ansible-galaxy-breach-collections-github-tokens/> [covered? ansible galaxy → 2026-12-29/ansible-galaxy-compromised-through-a-zero-day (publisher not cited, dated after its last update)]
  - 2026-12-30 CVE-2026-152654: SonicWall SMA 1000 Flaw Exploited for Auth Bypass <https://socradar.io/blog/sonicwall-sma-1000-cve-2026-152654-exploited/> [covered? CVE-2026-152654 → 2026-12-18/cve-2026-152654-sonicwall-sma-1000-management-api (publisher not cited, dated after its last update)]
  - 2026-12-30 HexStrike AI: From Pentest Tool to Attacker Toolkit <https://socradar.io/blog/hexstrike-ai-attacker-toolkit/>
  - 2026-12-29 Voided Forum Breach: What Its Private Messages Reveal <https://socradar.io/blog/voided-forum-breach-private-messages/>
  - 2026-12-29 CVE-2026-19490 Mass Exploitation Hits 94 NetScaler Endpoints <https://socradar.io/blog/cve-2026-19490-netscaler-mass-exploitation/> [covered? CVE-2026-19490 (older entry) → 2026-08-20/cve-2026-19490-netscaler-gateway-aaa-auth-bypass (publisher not cited); netscaler → 2026-12-12/netscaler-adc-and-gateway-bulletin-ctx697390-four-critical (publisher not cited, dated after its last update)]
  - 2026-12-29 Recent Cyberattacks on Banks: What 232 Incidents Say About 2027 <https://socradar.io/blog/2026-cyberattacks-on-banks/>
  - 2026-12-29 Citrix Endpoint Management Cloud Breach Exposes Customer Secrets <https://socradar.io/blog/citrix-endpoint-management-cloud-breach/> [covered? citrix endpoint management cloud breach → 2026-12-29/citrix-endpoint-management-cloud-breached-through-apache (publisher not cited, dated after its last update)]
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## therecord — The Record (Recorded Future News) [standard/active, new, lookback 50 h, rss, rel B]
url https://therecord.media/ · feed https://therecord.media/feed · recipe `sitemap https://therecord.media/sitemaps/page-1.xml --prefix https://therecord.media/`
probe: new, 14 unseen in-window item(s) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date) · the 8 with a security word in the title lead, newest first within each group
  - 2026-12-30 singapore cyberattacks hiv ai <https://therecord.media/singapore-cyberattacks-hiv-ai>
  - 2026-12-30 slovakia cyberattack government office <https://therecord.media/slovakia-cyberattack-government-office>
  - 2026-12-29 wyoming state government cyberattacks <https://therecord.media/wyoming-state-government-cyberattacks>
  - 2026-12-29 starlink hack vienna students <https://therecord.media/starlink-hack-vienna-students>
  - 2026-12-29 google gemini cyberattack ai <https://therecord.media/google-gemini-cyberattack-ai>
  - 2026-12-29 yale new haven health to pay 7 million for breach <https://therecord.media/yale-new-haven-health-to-pay-7-million-for-breach>
  - 2026-12-29 citrix cyberattack breach cloud <https://therecord.media/citrix-cyberattack-breach-cloud>
  - 2026-12-29 russia ukraine cyber arrest fsb <https://therecord.media/russia-ukraine-cyber-arrest-fsb>
  - 2026-12-30 nsa cisa dni nist specify four cryptologic algorithms for upgrades <https://therecord.media/nsa-cisa-dni-nist-specify-four-cryptologic-algorithms-for-upgrades>
  - 2026-12-30 snapchat state attorney generals lawsuit proposed settlement <https://therecord.media/snapchat-state-attorney-generals-lawsuit-proposed-settlement>
  - 2026-12-30 rhode island cancels court dates after incident <https://therecord.media/rhode-island-cancels-court-dates-after-incident>
  - 2026-12-30 ai agents hit dozens of systems uzbekistan <https://therecord.media/ai-agents-hit-dozens-of-systems-uzbekistan>
  - … 2 more: `python3 tools/plan_sweep.py <run-id> --items therecord`
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## unit42 — Palo Alto Networks Unit 42 [standard/active, new, lookback 50 h, rss, rel B]
url https://unit42.paloaltonetworks.com/ · feed https://unit42.paloaltonetworks.com/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-30 Clear Rules, Creative Excuses: What Using ARTEX Teaches Us About Guardrails <https://unit42.paloaltonetworks.com/what-using-artex-teaches-us-about-guardrails/>
notes …-12-01: the CyberAv3ngers OT staging analysis (2026-11-30) reads in full with `extract` and is the primary of the published entry 2026-12-01/unit42-cyberav3ngers-tgr-sta-1128-vps-staging-exposed-plcs.

## symantec-security-com — Symantec / Broadcom (Threat Hunter Team) [standard/active, new, lookback 50 h, bridge, rel B]
url https://www.security.com/threat-intelligence · feed https://www.security.com/rss/v1/blogs/rss.xml
probe: new, 2 unseen in-window item(s)
  - 2026-12-30 523 Protection Bulletins Tell The 2026 Threat Story <https://www.security.com/expert-perspectives/523-protection-bulletins-tell-2026-threat-story>
  - 2026-12-29 Why Governing AI Agents in Silos Fails at Machine Speed <https://www.security.com/product-insights/why-governing-ai-agents-silos-fails-machine-speed>
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## air-security — AIR Security [standard/candidate, new, lookback 50 h, bridge, rel B]
url https://www.air.security/blog · recipe `sitemap https://www.air.security/sitemap.xml --prefix https://www.air.security/blog-posts/`
probe: new, 3 unseen in-window item(s) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-29 malicious ai skills campaigns a timeline of incidents 2026 <https://www.air.security/blog-posts/malicious-ai-skills-campaigns-a-timeline-of-incidents-2026>
  - 2026-12-29 the naughty list <https://www.air.security/blog-posts/the-naughty-list>
  - 2026-12-29 trojanpony <https://www.air.security/blog-posts/trojanpony> [listed before: its lastmod moved, not a new post]
notes …: the health check reads it inside the container (health_cmd), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## previdian — Previdian (exploitation intelligence) [standard/active, new, lookback 50 h, bridge, rel C]
url https://previdian.com/CVE-2026-21589 · recipe `sitemap https://previdian.com/ --prefix https://previdian.com/CVE-`
probe: new, 4 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  CVE-2026-160619 PaperCut NG, MF · CISA 2026-12-30 Recorded 1 day before CISA KEV <https://previdian.com/CVE-2026-160619> [covered? CVE-2026-160619 → 2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing (publisher not cited); papercut ng → 2026-12-27/cve-2026-94182-papercut-ng-mf-weak-authentication (publisher cited)]
  -  CVE-2026-107101 Trellix Trellix HX Console · CISA 2026-12-30 Recorded 13 days before CISA KEV <https://previdian.com/CVE-2026-107101> [covered? CVE-2026-107101 → 2026-12-16/trellix-hx-console-10-0-5-three-unauthenticated-critical (publisher not cited)]
  -  CVE-2026-149358 CAREL boss supervisors, including boss, boss one, boss micro and boss mini. · CISA 2026-12-29 Recorded 2 days before CISA KEV <https://previdian.com/CVE-2026-149358> [covered? CVE-2026-149358 → 2026-12-22/cve-2026-149358-carel-boss-hvac-r-supervisors-predictable (publisher not cited)]
  -  View CVE-2026-120706 <https://previdian.com/CVE-2026-120706>
notes …(platform review, v4.96): health_cmd set so the planner probes this record mechanically, tested live: the homepage's recent per-CVE pages read as an undated sitemap (its sitemap-kevs.xml answers 403).

## stepsecurity-blog — StepSecurity [standard/active, new, lookback 50 h, bridge, rel B]
url https://www.stepsecurity.io/blog · feed https://www.stepsecurity.io/blog/rss.xml
probe: new, 1 unseen in-window item(s), 1 already cited
  - 2026-12-30 ByteDance MCP Filesystem Server: A Cloned Git Repo Can Read SSH Keys and Overwrite .zshrc <https://www.stepsecurity.io/blog/bytedance-ui-tars-cve-2026-81735-filesystem-server-escape>
notes …st 2026-10-28); use it instead of the dateless Webflow listing. | 2026-11-23 run (2026-11-23T0355Z-intel): feed pubDates are batch timestamps; judge an item date from the extracted page, not the feed.

## iverify-blog — iVerify (mobile threat research) [standard/candidate, new, lookback 50 h, bridge, rel B]
url https://www.iverify.com/blog · feed https://rss.iverify.com/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-29 iPhone Stealer Hides Its Server List Inside Nike, Facebook and Telegram Logos <https://www.iverify.com/blog/iphone-stealer-hides-server-list-nike-facebook-telegram-logos>
notes …record every fire instead of waiting for rotation (50 dated items, newest 2026-11-23). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## blick-ch — Blick [standard/active, new, lookback 50 h, rss, rel C]
url https://www.blick.ch/wirtschaft/ · feed https://www.blick.ch/schweiz/rss.xml
probe: new, 35 unseen in-window item(s) · the feed reaches back only to 2026-12-29T14:45Z: read the listing for what the source published between the lookback start and then · the 2 with a security word in the title lead, newest first within each group
  - 2026-12-30 Cyberangriff auf Mieterverband Deutschschweiz <https://www.blick.ch/schweiz/cyberangriff-auf-mieterverband-hacker-klauen-daten/s30v09j>
  - 2026-12-30 700'000 Kundendaten bei Cyberangriff gegen Mobiliar betroffen <https://www.blick.ch/schweiz/cyberattacke-auf-mobiliar-daten-von-700000-kunden-betroffen/f2944t7>
  - 2026-12-30 Mädchen (10) bei Unfall auf der A12 aus Auto geschleudert <https://www.blick.ch/schweiz/freiburg/matran-fr-maedchen-bei-unfall-aus-auto-geschleudert/57wlc7j>
  - 2026-12-30 Das sind die heiss diskutierten Firmenpleiten des Jahres <https://www.blick.ch/schweiz/ostschweiz/st-gallen/firmenpleiten-schweiz-2026-die-groessten-konkurse-des-jahres/5f4pdv6>
  - 2026-12-30 Coco Chanels Mega-Villa in Lausanne kommt unter den Hammer <https://www.blick.ch/schweiz/coco-chanel-villa-von-weltstar-wird-verkauft/92swbf3>
  - … 30 more: `python3 tools/plan_sweep.py <run-id> --items blick-ch`
notes …review): from about 11:00Z every blick.ch path answered 403 to the container (all four feeds and news.xml), while the 04:52Z health sweep read the feed. WebFetch of https://www.blick.ch/schweiz/rss.xml returned the ten newest items with pubDate and link verbatim, so read the feed through WebFetch while the container is refused. Switch fetch_method to webfetch only if the 403 persists across fires.

## todyl — Todyl MXDR (threat intelligence blog) [standard/candidate, new, lookback 50 h, bridge, rel B]
url https://www.todyl.com/blog · feed https://www.todyl.com/blog/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-29 Todyl Ranks #1 in 13 G2 Winter 2027 Reports, Earns 56 Badges | Todyl <https://www.todyl.com/blog/todyl-g2-winter-2027-reports>
notes …record every fire instead of waiting for rotation (60 dated items, newest 2026-11-30). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## gitguardian — GitGuardian (blog) [standard/candidate, new, lookback 50 h, rss, rel B]
url https://blog.gitguardian.com/ · feed https://blog.gitguardian.com/rss/
probe: new, 2 unseen in-window item(s)
  - 2026-12-30 GitHub Actions Security Best Practices [cheat sheet included] <https://blog.gitguardian.com/github-actions-security-cheat-sheet/>
  - 2026-12-29 What the AWS Credential Daemon Means for AI Agent Secrets <https://blog.gitguardian.com/what-the-aws-credential-daemon-means-for-ai-agent-secrets/>
notes …covered the publisher). Feed `feed https://blog.gitguardian.com/rss/` reads directly with dated items; most posts are product content, so judge each item. Candidate: promote after 3 contributing runs.

## apiiro-research — Apiiro (application security research blog) [standard/candidate, new, lookback 50 h, bridge, rel B]
url https://apiiro.com/blog/ · recipe `sitemap https://apiiro.com/functions/sitemap?section=blog`
probe: new, 1 unseen in-window item(s) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-30 ai assisted attack malicious code 1password production <https://apiiro.com/blog/ai-assisted-attack-malicious-code-1password-production> [covered? 1password → 2026-11-26/1password-employee-github-account-backend-compromise (publisher not cited, dated after its last update)]
notes …ecret exposure (the Claude Code settings.local.json study of 2026-11-05); reads with `extract`; no feed found. | 2026-12-03 (platform review): the probe reads the blog section sitemap (lastmod dated).

## blackpoint-cyber — Blackpoint Cyber (Adversary Pursuit Group) [standard/active, new, lookback 50 h, bridge, rel B]
url https://blackpointcyber.com/blog/ · recipe `sitemap https://blackpointcyber.com/bp_resources-sitemap.xml --prefix https://blackpointcyber.com/blog/`
probe: new, 2 unseen in-window item(s), 2 triaged and dropped by an earlier fire (`--items blackpoint-cyber` lists them) — 55 pages carry the lastmod 2026-12-30, a site-wide re-save rather than 55 new posts (54 listed by an earlier fire's probe and left out): take each post's date from the listing page before triaging (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-30 most watched webinars 2026 <https://blackpointcyber.com/blog/most-watched-webinars-2026/>
  - 2026-12-29 threat pulse 78 <https://blackpointcyber.com/blog/threat-pulse-78/>
notes …so the planner probes the lastmod dates of /blog/ URLs and skips the record when nothing changed in its lookback (1325Z retro R2). Titles are slugs and lastmod is a change date, never a citation date.

## arctic-wolf-labs — Arctic Wolf Labs (adversary research blog and wolf-tools pack_alerts on GitHub) [standard/active, new, lookback 50 h, rss, rel B]
url https://arcticwolf.com/resources/blog/ · feed https://arcticwolf.com/resources/blog/feed/
probe: new, 3 unseen in-window item(s)
  - 2026-12-30 Multiple Vulnerabilities in PaperCut NG and PaperCut MF <https://arcticwolf.com/resources/blog/multiple-vulnerabilities-in-papercut-ng-and-papercut-mf/> [covered? papercut ng → 2026-12-27/cve-2026-94182-papercut-ng-mf-weak-authentication (publisher not cited, dated after its last update); papercut ng → 2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing (publisher not cited, dated after its last update)]
  - 2026-12-30 Multiple Critical and High-Severity Vulnerabilities in Ubiquiti UniFi OS <https://arcticwolf.com/resources/blog/multiple-critical-and-high-severity-vulnerabilities-in-ubiquiti-unifi-os/>
  - 2026-12-29 6 Things That Help Stop Today’s Fastest Attacks, Our New Year’s Gift to You <https://arcticwolf.com/resources/blog/6-things-that-help-stop-todays-fastest-attacks-our-new-years-gift-to-you/>
notes …ts are product marketing and pack_alerts alerts appear only on GitHub, so judge each item. | 2026-11-16 (intel): promoted to active: the digest counts published entries from 5 distinct runs citing it.

## ohey-ca — Ohey (ohey.ca web threat research) [standard/candidate, new, lookback 50 h, rss, rel B]
url https://ohey.ca/research/ · feed https://ohey.ca/research/rss.xml
probe: new, 2 unseen in-window item(s)
  - 2026-12-30 iOS exploits are overtaking ClickFix as the #1 web threat <https://ohey.ca/research/ios-exploits-overtaking-clickfix-2027/>
  - 2026-12-30 A 2.93 GiB code model for web malware missed by signatures <https://ohey.ca/research/sub-3gib-web-malware-classifier/>
notes …security research; content_scope set to general-news so the check still demands a readable, dated, current body (the health_cmd set earlier in this fire was never used for rss records and is removed).

## unit42-timely-threat-intel — Palo Alto Networks Unit 42 timely threat intel (GitHub) [standard/active, new, lookback 50 h, bridge, rel B]
url https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel · feed https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commits/main.atom
probe: new, 19 unseen in-window item(s)
  - 2026-12-31 Update 2026-12-18-ClickFix-pushes-malicious-MSI-for-Node_js-backdoor.txt <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/de53732d3f7a3c61da61734a98197e02b13fea87>
  - 2026-12-31 Update 2026-12-30-PyPI-Packages-for-Telegram-Bots.txt <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/6982cb70eccd0f3cf642e3c4a1c8f2de1ec8ad43>
  - 2026-12-30 Delete 2026-10-31-TTI-post-image-03.png <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/aa0afb8abe6f44f10b3e6c52802a87e985135c4a>
  - 2026-12-30 Update 2026-12-30-PyPI-Packages-for-Telegram-Bots.txt <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/a4dabb265b62363e6c1597322d4c9730b1348df0>
  - 2026-12-30 Update 2026-12-30-PyPI-Packages-for-Telegram-Bots.txt <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/25239784004da2d3fd80189f2d1afac057eebb72>
  - 2026-12-30 Add files via upload <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/e049c7e035e7812c7b6b035767fae6fa286923a1>
  - 2026-12-30 Update 2026-12-30-Malicious-desktop-store-apps.txt <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/30c2e9c1f41ef859a84af8e4ee9903ff918230a8>
  - 2026-12-30 Update 2026-12-30-Malicious-desktop-store-apps.txt <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/d9abecf825ef3c14476c6ce42ca28aa01f594f78>
  - 2026-12-30 Update 2026-12-30-Malicious-desktop-store-apps.txt <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/60beca4a1742d7b7729b618b85d40df897ca4a66>
  - 2026-12-30 Update 2026-12-30-Malicious-desktop-store-apps.txt <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/db530a2cf00223d504187ae7880f87dc9e627846>
  - 2026-12-30 Update 2026-12-30-Malicious-desktop-store-apps.txt <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/e58ba8b8f00291b7a38cc2dc30ccb26468672a51>
  - 2026-12-30 Add files via upload <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/0b4d3d315f338624effb9eaf8a4de2a1c3765398>
  - … 7 more: `python3 tools/plan_sweep.py <run-id> --items unit42-timely-threat-intel`
notes …andidates stay in the sweep. | 2026-12-18 (2026-12-18T0355Z-intel): promoted candidate to active, cited by published entries from 3 distinct runs (latest 2026-12-02T0355Z-intel; sources.promotion_due)

## reversinglabs-blog — ReversingLabs (RL Blog, threat research) [standard/candidate, new, lookback 50 h, rss, rel B]
url https://www.reversinglabs.com/blog · feed https://www.reversinglabs.com/blog/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-31 Securing Software from Agentic Code to Quantum Readiness: Spectra Assure 2026 Year in Review <https://www.reversinglabs.com/blog/securing-software-from-agentic-code-to-quantum-readiness-spectra-assure-2026-year-in-review> [covered? quantum → 2026-12-21/quantum-catdv-server-cve-2026-156441-zero-day-exploited (publisher not cited, dated after its last update)]
notes …a candidate: original malware and supply-chain research with detection guidance (the Turla Cereal follow-up); `feed https://www.reversinglabs.com/blog/rss.xml` returned dated items on 2026-11-20 (S3).

## blackfield-ch — Blackfield (Swiss security research blog) [standard/candidate, rotation, lookback 73 h, bridge, rel B]
url https://blackfield.ch/blog/ · feed https://blackfield.ch/feed.xml
probe: stale-feed — 2026-10-21
notes …on relaying and Windows internals; its 2026-10-21 post is the independent SMB half of the NTLM signing-bypass finding published as an entry, the listing https://blackfield.ch/blog/ reads with `extract` and the feed https://blackfield.ch/feed.xml parses on the direct transport (one dated item so far, too short for the health check, so the listing is the probed route). Low cadence (one post so far).

## kela-cyber — KELA Cybercrime Threat Intelligence [standard/active, rotation, lookback 73 h, bridge, rel B]
url https://www.kelacyber.com/blog/ · recipe `extract https://www.kelacyber.com/blog/`
notes …ummariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled. | 2026-12-12 2026-12-12 intel run: the sitemap health_cmd now answers HTTP 404 (the academy sitemap path was removed); health_cmd is now the extract of the dated blog listing https://www.kelacyber.com/blog/, which reads with trafilatura-direct and lists each post with its date.

## lava-security — Lava Security (lava.security) [standard/candidate, rotation, lookback 73 h, bridge, rel B]
url https://lava.security/blog
notes …Added 2026-12-18T0355Z-intel: first-hand honeypot account of FortiWeb CVE-2026-142383 exploitation and post-exploitation (2026-12-16). No feed found; extract of the blog listing prints post dates and titles, article pages read cleanly with extract. Low cadence (four posts in December).

## mozilla-ca-compliance-bugzilla — Mozilla CA Certificate Compliance (Bugzilla) [standard/candidate, rotation, lookback 73 h, bridge, rel A]
url https://bugzilla.mozilla.org/rest/bug?product=CA%20Program&component=CA%20Certificate%20Compliance&order=changeddate%20DESC&limit=10&include_fields=id,summary,last_change_time,status
notes …A incident titles) with no security vocabulary the health check recognises; the recipe itself reads (it fed the eMudhra update). Not a dead source. | 2026-11-13 (2026-11-13T0256Z-intel): content_scope general-news: the REST rows are CA incident titles (PKI vocabulary, not the generic security terms the relevance floor counts); the recipe reads dated rows, relevance is judged by the research sweep.

## nomios-uk-cdoc — Nomios UK Cyber Defence Operations Centre (nomios.co.uk) [standard/candidate, rotation, lookback 73 h, bridge, rel B]
url https://www.nomios.co.uk/news-blog/ivanti-itsm-incident-nomios-soc-findings-guidance/
notes …Added 2026-12-22T0355Z-intel: partner SOC with first-hand sign-in telemetry on the Ivanti ITSM credential incident, published within a day with hunting guidance; no feed found, page reads with extract.

## spycloud-labs — SpyCloud Labs (spycloud.com blog) [standard/candidate, rotation, lookback 73 h, bridge, rel B]
url https://spycloud.com/blog/
notes …sis of exposed ARTEX operator servers (the only technical record of the US Agriculture Department intrusion chain). No feed: the listing page reads with extract (about 67 kB, items without dates), so drill each post and take its date from the post. Fits infostealer, stolen-token and AI-driven intrusion research. | 2026-12-10 fetch_method bridge: read with fetch_source.py extract on the listing URL

## striga-research — Striga research blog (striga.ai) [standard/candidate, rotation, lookback 73 h, bridge, rel B]
url https://www.striga.ai/research
notes …Added 2026-12-12T0356Z-intel: primary for the Apache httpd h2oodwink write-up (CVE-2026-137827) with a full exploit chain and timeline; reads with extract.

## ahnlab-asec — AhnLab ASEC [standard/active, rotation, lookback 50 h, webfetch, rel B, health webfetch-only: read it with `WebFetch`]
url https://asec.ahnlab.com/en/ · feed https://asec.ahnlab.com/en/feed/
probe: failed — feed unreadable: direct=(upstream HTTP 403), the reader was not tried (--no-jina)
  the host refuses or stalls this container: read the listing with `WebFetch` (the record's fetch method, outbound-links template), and each post with `extract` first
notes …back for a page that comes back walled. | 2026-12-03 (platform review, v4.64): fetch_method bridge, not rss: the feed reads only through the reader, while extract reads the listing and the posts directly. | 2026-12-25 2026-12-25 platform review: HTTP 403 to the container on page, feed and sitemap, reader out of credit. WebFetch reads https://asec.ahnlab.com/en/feed/ with dates (newest 2026-12-22).

## atos-trc — Atos Threat Research Center (atos.ai) [standard/candidate, rotation, lookback 50 h, webfetch, rel B]
url https://www.atos.ai/en/news-insights/blog
notes …Added 2026-12-27T0355Z-intel: its 2026-12-22 Rhysida agent-framework report was the primary of an entry. The blog listing is a general corporate hub that `extract` reads with dates; threat research posts link a PDF report that `pdf` reads.

## eaton-works — Eaton Works (eaton-works.com) [standard/candidate, rotation, lookback 50 h, bridge, rel B]
url https://eaton-works.com
notes …Added 2026-12-12T0356Z-intel: primary for the God Mode at the Border immigration-systems disclosure. The homepage extract lists posts without hrefs; `fetch_source.py url --grep '<slug>' https://eaton-works.com/` returns the post path.

## f6-press-releases — F6 press releases (Russian incident-response vendor) [standard/candidate, rotation, lookback 50 h, webfetch, rel B]
url https://www.f6.ru/media-center/press-releases/
notes …E-2026-76466 (2026-11-18) with a log marker and stop-gap, which S1 and S3 both reached only through relays until `extract` read it. Russian; translate. | 2026-12-06 `extract https://www.f6.ru/media-center/press-releases/` (jina) lists Russian-dated releases inline. | 2026-12-25 2026-12-25 platform review: connection reset to the container. WebFetch reads the listing with dates (newest 2026-12-24).

## forescout-research — Forescout Research, Vedere Labs [standard/active, rotation, lookback 50 h, webfetch, rel B, health webfetch-only: read it with `WebFetch`]
url https://www.forescout.com/blog/ · feed https://www.forescout.com/feed
probe: failed — feed unreadable: direct=(upstream HTTP 403), the reader was not tried (--no-jina)
  the host refuses or stalls this container: read the listing with `WebFetch` (the record's fetch method, outbound-links template), and each post with `extract` first
notes …the probe reads this record every fire instead of waiting for rotation (10 dated items, newest 2026-12-01). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts. | 2026-12-25 2026-12-25 platform review: HTTP 403 to the container. WebFetch reads https://www.forescout.com/feed with dates (newest 2026-12-21), which the undated listing lacks.

## johnjean — John JEAN (johnjean.io) [standard/candidate, rotation, lookback 50 h, bridge, rel B]
url https://johnjean.io/advisories/
notes …Added 2026-12-23T0355Z-intel: independent researcher advisories, primary for the Proxmox console-to-root flaws of 2026-12-22; reads with fetch_source.py extract.

## nethemba — Nethemba [standard/candidate, rotation, lookback 50 h, bridge, rel B]
url https://nethemba.com · feed https://nethemba.com/feed/
probe: stale-feed — 2026-10-19
notes …osts. | 2026-12-17 2026-12-17T0355Z-intel: every transport failed (direct connection reset by peer, trafilatura no body, jina pool out of credit); feed and article pages unreachable this fire. Re-probe next fire. | 2026-12-19 2026-12-19T0355Z-intel: health sweep read relevant content by direct transport again (previous fire: every transport failed), so fetch_method restored from blocked to bridge.

## nict-cynex-lettice — NICT CYNEX (LETTICE threat-intelligence analysis team) [standard/candidate, rotation, lookback 50 h, bridge, rel A]
url https://cynex.nict.go.jp/library/
notes …(2026-11-01T1312Z-audit): G3 recipe: `extract` and WebFetch return a JS shell; only `jina https://cynex.nict.go.jp/library/` returns the dated item list, so this source spends reader credit. | 2026-11-16 (intel): `python3 tools/fetch_source.py url https://cynex.nict.go.jp/js/data/library-results.json --direct` returns the full dated item list without reader credit; newest item then was 2026-10-13.

## onlinereports — OnlineReports (onlinereports.ch, Basel regional news) [standard/candidate, rotation, lookback 50 h, bridge, rel B]
url https://onlinereports.ch
notes …Added 2026-12-19T0355Z-intel: first outlet with the University of Basel statement and the Basel-Landschaft cantonal-administration incident; regional public-body incidents of Basel-Stadt and Basel-Landschaft. Reads with extract. | 2026-12-29 2026-12-29T0355Z-intel: regional general news, so the health check no longer expects security vocabulary

## trellix — Trellix Blogs [standard/active, rotation, lookback 50 h, bridge, rel B]
url https://www.trellix.com/blogs/
notes …th sweep filed a needs-content-fix repair order for a known wall. WebFetch reads outside the container, the health check now reports the record as webfetch-only, and extract stays worth a try first. | 2026-12-14 2026-12-14 (S3): extract of the blogs listing reads it (dates_in_text lists the newest post, 2026-12-08) while WebFetch now returns 403, so extract first; the webfetch-only mark was stale.

## xlab-qianxin — Qianxin X-Lab [standard/active, rotation, lookback 50 h, rss, rel B]
url https://blog.xlab.qianxin.com/ · feed https://blog.xlab.qianxin.com/rss/
probe: failed — feed unreadable via both transports: direct=(Connection reset by peer); jina=(reader proxy failed: key …mBLzW1: balance exhausted (HTTP 402); anonymous free tier: invalid/revoked )
  the host refuses or stalls this container: read the listing with `fetch_source.py extract <url>` once, and where that fails too, with `WebFetch` (the reader outside the container, outbound-links template)
notes …change (active). Prefer English -en slugs. | 2026-09-29: recipe confirmed (feed https://blog.xlab.qianxin.com/rss/ 30; add rss_url to the record; feed lastBuildDate is always current so use item dates). Quiet since 2026-07-29 (homepage datetimes and Ghost sitemap-posts lastmod agree); cadence is bursty with gaps up to ~70 d, so max_staleness_days 100. Prefer the -en slugs. (2026-09-29T2134Z-audit)

## Active-threat press watch (run by the planner: Google News, US edition, event terms in the home country's edition too)
Headlines naming threats and upcoming events from the organization's threat model (searched: ranked: ARTEX, PHP2Shell, Akira, Rhysida, ShinyHunters; new or rising: Wasp from 12-23, Storm-3429 from 12-25, CL-CRI-1313 from 12-23; home, rotating: DarkLunnen from 12-23, Payload from 12-23; event: WEF Davos, World Economic Forum Davos, Weltwirtschaftsforum Davos). A name with a date was not searched by the last fire: its headlines reach back to that day, which is its lookback. Each line is a candidate development on a covered story: drill it only for what its entry lacks (a new victim or victim class, a new vector, CVE or capability, an authority statement or attribution), claim it first and pivot to the primary (the authority, the lab, the victim). A line that names a government or critical-infrastructure victim gets a ledger note with its disposition.
5 article(s) an earlier fire's agents already saw are left out.
2026-12-31 01:32Z | OrcaRouter | orcarouter.ai | BaaRai ARTEX 0.7.2 shared-browser RCE, fixed in 0.7.3
2026-12-30 22:37Z | Security Boulevard | securityboulevard.com | RidgeGen vs. ARTEX: Equal Power, Built for Enterprise Control
2026-12-30 22:12Z | CEO Economy | ceoeconomy.com | Orlando Health confirms AI-driven hack tied to Artex tool, nears full EHR restoration → https://ceoeconomy.com/article/orlando-health-confirms-ai-driven-hack-tied-to-artex-tool-nears-full-e
2026-12-30 09:30Z | SMBtech | smbtech.au | ReconX Finds Ransomware Group Rhysida Selling Passport And Australian Council Data From Melbourne’s Merit Technology Breach – SMBtech → https://smbtech.au/news/reconx-finds-ransomware-group-rhysida-offering-passport-and-council-data-from-melbournes-merit-technology-breach/ [covered? rhysida → 2026-12-27/rhysida-affiliate-built-its-intrusion-framework (publisher not cited, dated after its last update)]
2026-12-29 08:00Z | SOCRadar | socradar.io | Rhysida Ransomware Group: Victims, Leak Site, TTPs & IOCs [covered? rhysida → 2026-12-27/rhysida-affiliate-built-its-intrusion-framework (dated after its last update)]
2026-12-29 00:00Z | DeXpose | dexpose.io | Wasp Ransomware Strikes Planned Parenthood of Indiana and Kentucky
2026-12-28 11:36Z | Pasquale Pillitteri | pasqualepillitteri.it | Il Sole 24 Ore hacked? Wasp ransomware claims it, no proof yet
Beyond the newest 3 per name: ARTEX 20 more. Run `news-search` on one of them only when its lines above show a live development.

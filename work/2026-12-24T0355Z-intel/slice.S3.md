# Your mission (S3)

Which primary technical research in-window changes how a defender reasons about a technique class? Which malware analyses carry detection-relevant behavior? Which new clusters or attribution shifts came from telemetry-holding labs? Did a periodic or annual report land (flag `ANNUAL REPORT — {name}`)? What did the English press report in-window about the actors, campaigns, malware and tools the brief carries most (the planner's active-threat press watch closing `slice.S3.md`, v4.114), and does any line add a victim, vector, capability, authority statement or attribution the entry lacks? Shape: lab write-ups read in full (never the digest), original investigative reporting. A repackaging of another lab's finding is a lead to that lab.

# Slice S3 — 43 records (window 26 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row). An item marked `[covered? <term> → <entry>]` names a story that in-window entry carries (its parenthesis: whether the entry cites this publisher, and whether the item is dated after the entry's last update, v4.122): open it only when its title promises a development the entry lacks, which an uncited publisher or a later date makes likely (`coverage_lookup.py check` prints the entry), and when the term is a false match, triage it as new. A mark reading `<CVE> (older entry)` names an entry outside the coverage window that carries the CVE: news on it is most likely a development, an update record on that entry when it clears PD-11.

## csa-labs — Cloud Security Alliance — Lab Space (Research Notes) [standard/active, new, lookback 26 h, bridge, rel C]
url https://labs.cloudsecurityalliance.org/research/ · recipe `sitemap https://labs.cloudsecurityalliance.org/news-sitemap.xml --prefix https://labs.cloudsecurityalliance.org/research/`
probe: new, 8 unseen in-window item(s)
  - 2026-12-23 Frontier Ready Daily - 23 December 2026 <https://labs.cloudsecurityalliance.org/research/frontier-ready-daily-20261223/>
  - 2026-12-23 CISO Daily Briefing - December 23, 2026 <https://labs.cloudsecurityalliance.org/research/alt-ciso-briefing-2026-12-23/>
  - 2026-12-23 CISO Daily Briefing - 2026-12-23 <https://labs.cloudsecurityalliance.org/research/ciso-daily-briefing-20261223/>
  - 2026-12-23 Deleted Isn&#039;t Revoked: December&#039;s Provider Breaches and Customer Credentials <https://labs.cloudsecurityalliance.org/research/csa-research-note-provider-breach-cluster-credential-revocat/>
  - 2026-12-23 Five Eyes Agentic AI Guidance Revised: Harnesses and Managed Providers <https://labs.cloudsecurityalliance.org/research/csa-research-note-five-eyes-agentic-ai-guidance-dec-revision/>
  - 2026-12-23 Rotated but Still Resident: Storm-3429&#039;s Self-Issued Entra App Secrets <https://labs.cloudsecurityalliance.org/research/csa-research-note-storm3429-ivanti-itsm-entra-app-secret-per/>
  - 2026-12-23 PyMilvus 3.0.6: A Trusted Release Pipeline Turned Against Its Users <https://labs.cloudsecurityalliance.org/research/csa-research-note-pymilvus-release-pipeline-compromise-20261/>
  - 2026-12-23 Nu HTML Checker RCE: The W3C Breach and Self-Hosted Validators <https://labs.cloudsecurityalliance.org/research/csa-research-note-nu-html-checker-rce-w3c-breach-20261223-cs/>
notes …e health check reads it inside the container (extract+direct), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## cyberscoop — CyberScoop [standard/active, new, lookback 26 h, rss, rel B]
url https://cyberscoop.com/ · feed https://cyberscoop.com/feed/
probe: new, 2 unseen in-window item(s)
  - 2026-12-23 House leaders press financial industry on quantum-era encryption <https://cyberscoop.com/house-leaders-press-financial-industry-on-quantum-era-encryption/> [covered? quantum → 2026-12-21/quantum-catdv-server-cve-2026-156441-zero-day-exploited (publisher not cited, dated after its last update)]
  - 2026-12-23 Palo Alto Networks to buy offensive AI security startup Terra Security <https://cyberscoop.com/palo-alto-networks-to-acquire-terra-security-agentic-offensive-ai/>
notes …26-09-29: rss_url pinned to https://cyberscoop.com/feed/ (fetch_method is rss but the feed lived only in the notes, so it never reached the research slice). (2026-09-29 operator-directed setup review)

## darkreading — Dark Reading [standard/active, new, lookback 26 h, rss, rel C]
url https://www.darkreading.com/rss.xml
probe: new, 2 unseen in-window item(s)
  - 2026-12-23 Carnegie Mellon, Duke Face AI-Assisted Cyberattacks <https://www.darkreading.com/cyberattacks-data-breaches/carnegie-mellon-duke-ai-assisted-cyberattacks>
  - 2026-12-23 'SyncPress' Campaign Kicks Off WordPress Attackapalooza <https://www.darkreading.com/application-security/syncpress-campaign-wordpress-attackapalooza>
notes …se the feed and pivot to the named primaries instead. | 2026-11-23 run (2026-11-23T0355Z-intel): extract falls through to the metered reader rung; prefer the feed item text where it carries the story.

## gambit-security — Gambit Security [standard/active, new, lookback 26 h, bridge, rel B]
url https://gambit.security/news-resources · recipe `sitemap https://gambit.security/sitemap.xml --prefix https://gambit.security/blog-posts/`
probe: new, 1 unseen in-window item(s) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-23 iam roles disaster recovery <https://gambit.security/blog-posts/iam-roles-disaster-recovery>
notes …: the health check reads it inside the container (health_cmd), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## group-ib — Group-IB [standard/active, new, lookback 26 h, rss, rel B]
url https://www.group-ib.com/blog/ · feed https://www.group-ib.com/blog/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-23 Anatomy of a Linux Kill-Chain: Phantom Droppers, Rootkits, and the Criticality of Ecosystem-Wide Incident Response <https://www.group-ib.com/blog/linux-kill-chain-phantom-dropper-rootkit/>
notes …relay research this run; blog RSS at https://www.group-ib.com/blog/rss.xml parsed cleanly and the article body was reachable via `fetch_source.py url`. | 2026-09-30 intel run: RSS confirmed (8 items).

## hackernews — The Hacker News [standard/active, new, lookback 26 h, rss, rel C]
url https://feeds.feedburner.com/TheHackersNews · feed https://feeds.feedburner.com/TheHackersNews
probe: new, 13 unseen in-window item(s) · the 9 with a security word in the title lead, newest first within each group
  - 2026-12-23 New WA Sync Malware Steals WhatsApp Web Sessions, Browser Cookies, and Saved Passwords <https://thehackernews.com/2026/12/new-wa-sync-malware-steals-whatsapp-web.html>
  - 2026-12-23 Critical MongoDB Ops Manager Flaw Lets Unauthenticated Attackers Reset Admin Passwords <https://thehackernews.com/2026/12/critical-mongodb-ops-manager-flaw-lets.html>
  - 2026-12-23 Attacker Uses AI to Hijack Five Gaming and Software Download Sites to Spread Windows Malware <https://thehackernews.com/2026/12/attacker-uses-ai-to-hijack-five-gaming.html>
  - 2026-12-23 DNSSEC Flaw Let Attackers Trick Major DNS Resolvers Into Authenticating Forged Answers <https://thehackernews.com/2026/12/dnssec-flaw-let-attackers-trick-major.html>
  - 2026-12-23 548 Linux Kernel CVEs Land in One Day, Led by 14-Year-Old Local Kernel Memory Read Vulnerability <https://thehackernews.com/2026/12/548-linux-kernel-cves-land-in-one-day.html>
  - 2026-12-23 Redis Confirms Stolen Credentials Were Used to Gain Unauthorized Access After Breach <https://thehackernews.com/2026/12/redis-confirms-stolen-credentials-were.html>
  - 2026-12-23 Hackers Deploy DarkSword on News Sites to Steal iPhone Passwords, Messages and Crypto Wallets <https://thehackernews.com/2026/12/hackers-deploy-darksword-on-news-sites.html>
  - 2026-12-23 Scylla Attacker Got Back In Using Stolen Credentials ScyllaDB Had Already Deleted From Jenkins <https://thehackernews.com/2026/12/scylla-attacker-got-back-in-using.html>
  - 2026-12-23 Hackers Behind Ivanti Breach Signed In to Microsoft Tenants Using App Secrets They Created <https://thehackernews.com/2026/12/hackers-behind-ivanti-breach-signed-in.html>
  - 2026-12-24 Anthropic Says Open-Source Maintainers Patched 21,337 Flaws Found by Its AI Scanner <https://thehackernews.com/2026/12/anthropic-says-open-source-maintainers.html>
  - 2026-12-23 Grafana Patches Critical SQL Expressions Flaw That Could Let Viewers Execute Arbitrary Code <https://thehackernews.com/2026/12/grafana-patches-critical-sql.html>
  - 2026-12-23 Why Helpdesk Verification Has to Work Both Ways <https://thehackernews.com/2026/12/why-helpdesk-verification-has-to-work.html>
  - … 1 more: `python3 tools/plan_sweep.py <run-id> --items hackernews`
notes …pped at 50 items (about 3.5 days), shorter than a 148 h lookback; supplement with `url https://thehackernews.com/2026/10/` (monthly archive, not strictly newest-first) and read each post with extract.

## helpnetsecurity — Help Net Security [standard/active, new, lookback 26 h, rss, rel C]
url https://www.helpnetsecurity.com/ · feed https://www.helpnetsecurity.com/feed/ · recipe `sitemap https://www.helpnetsecurity.com/news-sitemap.xml`
probe: new, 9 unseen in-window item(s)
  - 2026-12-23 Alleged ShinyHunters members accused of hacking over 60 companies, founding BreachForums <https://www.helpnetsecurity.com/2026/12/23/shinyhunters-breachforums-suspects-charged/>
  - 2026-12-23 AI-driven attack forces Ivanti to shut down its cloud ITSM platform <https://www.helpnetsecurity.com/2026/12/23/ivanti-cloud-itsm-ai-attack-stolen-credentials/>
  - 2026-12-23 Google DeepMind adds security checks between AI agents and their actions <https://www.helpnetsecurity.com/2026/12/23/google-deepmind-oversight-agent/>
  - 2026-12-23 Defending against agentic attacks without replacing your security stack <https://www.helpnetsecurity.com/2026/12/23/sola-security-defending-against-agentic-cyberattacks/>
  - 2026-12-23 Someone pasted confidential data into a chatbot? Here’s what to ask first <https://www.helpnetsecurity.com/2026/12/23/chris-newton-smith-io-unapproved-ai-tools/>
  - 2026-12-23 GHOSTS: Free user simulation framework for cyber training and exercise <https://www.helpnetsecurity.com/2026/12/23/ghosts-free-npc-framework/>
  - 2026-12-23 A 90-day plan for securing enterprise AI <https://www.helpnetsecurity.com/2026/12/23/securing-enterprise-ai-video/>
  - 2026-12-23 Blame for AI agent misbehavior falls on vendors and staff almost equally <https://www.helpnetsecurity.com/2026/12/23/gravitee-report-ai-agent-security-incidents-accountability/>
  - 2026-12-23 They had backups, but 54% got only part of their data back <https://www.helpnetsecurity.com/2026/12/23/data-backup-recovery/>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## infosec-magazine — Infosecurity Magazine [standard/active, new, lookback 26 h, rss, rel C]
url https://www.infosecurity-magazine.com/rss/news/
probe: new, 4 unseen in-window item(s)
  - 2026-12-23 MOTT Botnet Targets Exposed Android Devices in 83 Countries <https://www.infosecurity-magazine.com/news/mott-botnet-android-phones-tv-boxes/>
  - 2026-12-23 CISA Sets Christmas Day Deadline For ServiceNow Zero-Day Fix <https://www.infosecurity-magazine.com/news/cisa-christmas-deadline-servicenow/> [covered? servicenow → 2026-12-20/servicenow-ai-platform-cve-2026-138442-unauthenticated (publisher not cited, dated after its last update)]
  - 2026-12-23 Ivanti Takes ITSM Service Offline After ARTEX Attack <https://www.infosecurity-magazine.com/news/ivanti-takes-itsm-service-offline/>
  - 2026-12-23 Duke University and CMU Restrict Online Access After AI Attacks <https://www.infosecurity-magazine.com/news/duke-university-cmu-restrict/>
notes …d — RSS and article WebFetch both work.. | 2026-07-05 admiralty audit: C — reputable trade press, mostly re-reporting with some original interviews; corroborate before acting. MEDIUM->C, stays active.

## intel471 — Intel 471 Blog [standard/active, new, lookback 26 h, rss, rel B]
url https://www.intel471.com/blog · feed https://www.intel471.com/blog/feed
probe: new, 1 unseen in-window item(s)
  - 2026-12-23 n0n Ransomware <https://www.intel471.com/blog/emerging-threat-n0n-ransomware>
notes …kly: the HTML blog listing did not expose post titles or dates to WebFetch; lead with the recorded rss_url (https://www.intel471.com/blog/feed) for discovery on this host rather than the listing page.

## kaspersky-securelist — Kaspersky Securelist (GReAT) [standard/active, new, lookback 26 h, rss, rel B]
url https://securelist.com/ · feed https://securelist.com/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-23 The signed checkpoint that told two different stories: the Verus-Ethereum incident <https://securelist.com/a-dfir-look-on-the-verus-ethereum-cross-chain-incident/122509/>
notes …-intel): surfaced Operation ShadowCloud (GitDoor, GraphDoor; published as an entry) from the 168 h lookback; the AuditTeam/OpsAgent post of 2026-11-18 was read and dropped as outside the constituency.

## malware-news — malware.news [standard/active, new, lookback 26 h, rss, rel C]
url https://malware.news · feed https://malware.news/latest.rss
probe: new, 30 unseen in-window item(s) · the feed reaches back only to 2026-12-23T12:40Z: read the listing for what the source published between the lookback start and then
  - 2026-12-24 Sanguis Ransomware Targets Saudi Contracting Giant ISCC / JAROUDI GROUP <https://malware.news/t/sanguis-ransomware-targets-saudi-contracting-giant-iscc-jaroudi-group/128639>
  - 2026-12-24 Play Ransomware Strikes EZ Pay Buildings <https://malware.news/t/play-ransomware-strikes-ez-pay-buildings/128638>
  - 2026-12-24 Qilin Ransomware Strikes SUN Automation Group <https://malware.news/t/qilin-ransomware-strikes-sun-automation-group/128637>
  - 2026-12-24 ARTEX Has Called In Your Access Debt <https://malware.news/t/artex-has-called-in-your-access-debt/128636>
  - 2026-12-24 N0n Ransomware Group Targets Lyft, Inc <https://malware.news/t/n0n-ransomware-group-targets-lyft-inc/128635>
  - 2026-12-24 N0n Ransomware Attack on Fidelidade, Portugal’s Leading Insurance Provider <https://malware.news/t/n0n-ransomware-attack-on-fidelidade-portugal-s-leading-insurance-provider/128634>
  - 2026-12-24 N0n Ransomware Group Strikes Babyshop in UAE <https://malware.news/t/n0n-ransomware-group-strikes-babyshop-in-uae/128633>
  - 2026-12-24 N0n Ransomware Targets Canadian Retailer Simons <https://malware.news/t/n0n-ransomware-targets-canadian-retailer-simons/128632>
  - 2026-12-24 N0n Ransomware Group Strikes TA Equipment Finance <https://malware.news/t/n0n-ransomware-group-strikes-ta-equipment-finance/128631>
  - 2026-12-23 My 2027 Security Predictions, Refined By My Own Machine (Part 2) <https://malware.news/t/my-2027-security-predictions-refined-by-my-own-machine-part-2/128630>
  - 2026-12-23 Mender: Near-Real-Time Vulnerability Patching <https://malware.news/t/mender-near-real-time-vulnerability-patching/128629>
  - 2026-12-23 MongoDB security advisory (AV26-1301) <https://malware.news/t/mongodb-security-advisory-av26-1301/128628>
  - … 18 more: `python3 tools/plan_sweep.py <run-id> --items malware-news`
notes …atest.rss caps at 30 items and /c/news.rss fails; `?page=1..9` on latest.rss reaches back about a week (to 2026-10-02). | 2026-10-19 intel run S3: `feed https://malware.news/latest.rss?page=N 30` for N=1..3 reaches back to 2026-10-14 13:00 UTC; each topic summary carries the originating article link. | 2026-11-06 (S3): `feed ...latest.rss?page=N 30` for N=0..6 reaches back to 2026-10-29 12:35 UTC.

## malwarebytes — Malwarebytes Labs [standard/active, new, lookback 26 h, rss, rel B]
url https://www.malwarebytes.com/blog · feed https://www.malwarebytes.com/blog/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-23 Apple fixes exploited iPhone flaw in latest security update <https://www.malwarebytes.com/blog/bugs/2026/12/apple-fixes-exploited-iphone-flaw-in-latest-security-update>
notes …ews). Reliability HIGH->B, status stays active. | 2026-10-11 quality audit: dated RSS feed on the direct transport, about 20 items per 8 days; for lookbacks beyond a week use the weekly roundup posts.

## msft-ti — Microsoft Threat Intelligence [standard/active, new, lookback 26 h, rss, rel B]
url https://www.microsoft.com/en-us/security/blog/topic/threat-intelligence/ · feed https://www.microsoft.com/en-us/security/blog/topic/threat-intelligence/feed/
probe: new, 1 unseen in-window item(s), 1 already cited, 1 triaged and dropped by an earlier fire (`--items msft-ti` lists them)
  - 2026-12-23 Behind the prompts: What agentic attackers’ own conversations reveal <https://www.microsoft.com/en-us/security/blog/2026/12/23/behind-the-prompts-what-agentic-attackers-own-conversations-reveal/>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## risky-biz-news — Risky Biz News (Newsletter / Catalin Cimpanu) [standard/active, new, lookback 26 h, rss, rel B]
url https://news.risky.biz/rss/
probe: new, 1 unseen in-window item(s)
  - 2026-12-23 Risky Bulletin: Germany takes down AI-coded dark web marketplace <https://news.risky.biz/risky-bulletin-germany-takes-down-ai-coded-dark-web-marketplace/>
notes …ies in-feed are short; drill the link for the full bulletin.. | 2026-07-05 admiralty audit: B — established original security journalism (Cimpanu), daily, high signal. Live and fresh; active retained.

## sans-isc — SANS Internet Storm Center [standard/active, new, lookback 26 h, rss, rel B]
url https://isc.sans.edu/diaryarchive.html · feed https://isc.sans.edu/rssfeed.xml · recipe `feed https://isc.sans.edu/rssfeed.xml 10`
probe: new, 1 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items sans-isc` lists them)
  - 2026-12-23 Wireshark's Process Metadata Capture, (Wed, Dec 23rd) <https://isc.sans.edu/diary/rss/33650>
notes …26-11-27 block was transient; recipe unchanged. | 2026-12-14 2026-12-14 (S3): extract of isc.sans.edu diary pages returns an Access Restricted block page from this container; WebFetch reads the diary.

## schneier — Schneier on Security [standard/active, new, lookback 26 h, rss, rel C]
url https://www.schneier.com/blog/ · feed https://www.schneier.com/feed/atom/ · recipe `extract https://www.schneier.com/`
probe: new, 1 unseen in-window item(s)
  - 2026-12-23 Anthropic’s Offer to Fund Biology Research <https://www.schneier.com/blog/archives/2026/12/anthropics-offer-to-fund-biology-research.html>
notes …ainer, and the reader passes the feed through as raw XML, which the probe and `feed` now parse with dates (before, the reader fallback found no items). Where the reader is out too, read with WebFetch.

## securityaffairs — Security Affairs [standard/active, new, lookback 26 h, rss, rel C]
url https://securityaffairs.com/ · feed https://securityaffairs.com/feed
probe: new, 4 unseen in-window item(s)
  - 2026-12-23 Anthropic Says Its OSS Scanner Helped Fix More Than 21,000 Vulnerabilities <https://securityaffairs.com/206287/ai/anthropic-says-its-oss-scanner-helped-fix-more-than-21000-vulnerabilities.html>
  - 2026-12-23 Attackers Exploit Critical Trellix HX Vulnerabilities Before Patches <https://securityaffairs.com/206270/security/attackers-exploit-critical-trellix-hx-vulnerabilities-before-patches.html> [covered? trellix → 2026-12-16/trellix-hx-console-10-0-5-three-unauthenticated-critical (publisher not cited, dated after its last update)]
  - 2026-12-23 German Police Investigate Teen Who Ran AI-Powered darknet drug market <https://securityaffairs.com/206239/cyber-crime/german-police-investigate-teen-who-ran-ai-powered-darknet-drug-market.html>
  - 2026-12-23 U.S. CISA adds ServiceNow and Apple flaws to its Known Exploited Vulnerabilities catalog <https://securityaffairs.com/206230/hacking/u-s-cisa-adds-servicenow-and-apple-flaws-to-its-known-exploited-vulnerabilities-catalog.html> [covered? servicenow → 2026-12-20/servicenow-ai-platform-cve-2026-138442-unauthenticated (publisher not cited, dated after its last update)]
notes …y outlet; always pivot to the primary advisory it links. Status stays active. | 2026-11-02 intel run (S3): rss_url pinned to https://securityaffairs.com/feed; `?paged=N` pages back ten items per page.

## securityweek — SecurityWeek [standard/active, new, lookback 26 h, rss, rel B]
url https://www.securityweek.com/ · feed https://www.securityweek.com/feed/
probe: new, 5 unseen in-window item(s)
  - 2026-12-23 AI-Assisted Campaign Targets Aerospace and Defense Firms in US, Europe <https://www.securityweek.com/ai-assisted-campaign-targets-aerospace-and-defense-firms-in-us-europe/>
  - 2026-12-23 Vendor Breach Puts Up to 27.57 Million Sompo Records at Risk <https://www.securityweek.com/vendor-breach-puts-up-to-27-57-million-sompo-records-at-risk/>
  - 2026-12-23 CISA Calls for Urgent Patching of ServiceNow Flaw Exploited as Zero-Day <https://www.securityweek.com/cisa-calls-for-urgent-patching-of-servicenow-flaw-exploited-as-zero-day/> [covered? servicenow → 2026-12-20/servicenow-ai-platform-cve-2026-138442-unauthenticated (publisher not cited, dated after its last update)]
  - 2026-12-23 Voya Financial Discloses Data Breach Impacting Thousands <https://www.securityweek.com/voya-financial-discloses-data-breach-impacting-thousands/>
  - 2026-12-23 Critical Trellix Vulnerabilities Linked to Zero-Day Attacks <https://www.securityweek.com/critical-trellix-vulnerabilities-linked-to-zero-day-attacks/> [covered? trellix → 2026-12-16/trellix-hx-console-10-0-5-three-unauthenticated-critical (publisher not cited, dated after its last update)]
notes …d is now rss with that feed; WebFetch stays the fallback for article bodies extract cannot read. | 2026-11-11 run note: the feed is only 10 items deep; a 146 h lookback needs WebFetch of the homepage.

## socradar — SOCRadar (Threat Research Unit) [standard/active, new, lookback 26 h, bridge, rel C]
url https://socradar.io/blog/ · feed https://socradar.io/feed/
probe: new, 3 unseen in-window item(s)
  - 2026-12-23 DigiCert Breach: QuickFetch Card Skimmer Found on Shopping Cart via OneLink <https://socradar.io/blog/digicert-breach-quickfetch-card-skimmer/>
  - 2026-12-23 CVE-2026-145459: Apple MobileBackup Zero-Day Exploited <https://socradar.io/blog/cve-2026-145459-apple-mobilebackup-zero-day/> [covered? CVE-2026-145459 → 2026-12-22/cve-2026-145459-apple-ios-and-ipados-27-3-1-mobilebackup (publisher not cited, dated after its last update)]
  - 2026-12-23 LeaderboardCoup Floods skills.sh With 10,000 Malicious AI Skills <https://socradar.io/blog/leaderboardcoup-skills-sh-malicious-ai-agent-skills/> [covered? leaderboardcoup → 2026-12-22/leaderboardcoup-about-9-100-malicious-ai-agent-skills (publisher not cited, dated after its last update)]
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## sophos-xops — Sophos X-Ops (incl. former Secureworks CTU) [standard/active, new, lookback 26 h, rss, rel B]
url https://www.sophos.com/en-us/blog · feed https://www.sophos.com/en-us/blog/feed?id=blt6f15f4f7deaf4242
probe: new, 1 unseen in-window item(s)
  - 2026-12-23 Make yourself small before the holidays <https://www.sophos.com/en-us/blog/make-yourself-small-before-the-holidays>
notes … | 2026-12-05 (2026-12-05T0355Z-intel) every sophos.com read timed out again (sweep and a re-probe); egress problem recorded 2026-12-02/03, not content death; read the feed with WebFetch; no demotion.

## therecord — The Record (Recorded Future News) [standard/active, new, lookback 26 h, rss, rel B]
url https://therecord.media/ · feed https://therecord.media/feed · recipe `sitemap https://therecord.media/sitemaps/page-1.xml --prefix https://therecord.media/`
probe: new, 5 unseen in-window item(s) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-23 moneygram new york state 5 million settlement <https://therecord.media/moneygram-new-york-state-5-million-settlement>
  - 2026-12-23 omaha cyberattack ransomware nebraska <https://therecord.media/omaha-cyberattack-ransomware-nebraska>
  - 2026-12-23 fidelity uk investment platform data breach <https://therecord.media/fidelity-uk-investment-platform-data-breach>
  - 2026-12-23 alleged scam compound boss su yuanmiao extradited to us <https://therecord.media/alleged-scam-compound-boss-su-yuanmiao-extradited-to-us>
  - 2026-12-23 hackers test bank accounts after cyberattack on french accounting firm <https://therecord.media/hackers-test-bank-accounts-after-cyberattack-on-french-accounting-firm>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## unit42 — Palo Alto Networks Unit 42 [standard/active, new, lookback 26 h, rss, rel B]
url https://unit42.paloaltonetworks.com/ · feed https://unit42.paloaltonetworks.com/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-23 2026 Wrapped: Unit 42 Insights Edition <https://unit42.paloaltonetworks.com/2026-insights-wrapped/>
notes …-12-01: the CyberAv3ngers OT staging analysis (2026-11-30) reads in full with `extract` and is the primary of the published entry 2026-12-01/unit42-cyberav3ngers-tgr-sta-1128-vps-staging-exposed-plcs.

## zimperium-zlabs — Zimperium zLabs [standard/active, new, lookback 26 h, rss, rel B]
url https://zimperium.com/blog · feed https://zimperium.com/blog/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-23 HTTP/2 CVEs and Leaked Mobile App APIs | Zimperium <https://zimperium.com/blog/mobile-app-recon-http2-cves-leaked-rest-apis>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## symantec-security-com — Symantec / Broadcom (Threat Hunter Team) [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.security.com/threat-intelligence · feed https://www.security.com/rss/v1/blogs/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-23 Your Agents Can Move Money, But Can You Prove They’re Governed? <https://www.security.com/product-insights/your-agents-can-move-money-can-you-prove-theyre-governed>
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## previdian — Previdian (exploitation intelligence) [standard/active, new, lookback 26 h, bridge, rel C]
url https://previdian.com/CVE-2026-21589 · recipe `sitemap https://previdian.com/ --prefix https://previdian.com/CVE-`
probe: new, 1 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  CVE-2026-144980 Six Apart Movable Type, Movable Type Advanced, Movable Type Premium, Movable Type Premium Advanced Edition · CISA 2026-12-23 Recorded 1 day before CISA KEV <https://previdian.com/CVE-2026-144980>
notes …(platform review, v4.96): health_cmd set so the planner probes this record mechanically, tested live: the homepage's recent per-CVE pages read as an undated sitemap (its sitemap-kevs.xml answers 403).

## report-uri-blog — Report URI blog (Scott Helme) [standard/candidate, new, lookback 26 h, rss, rel B]
url https://blog.report-uri.com/ · feed https://blog.report-uri.com/rss/
probe: new, 1 unseen in-window item(s)
  - 2026-12-23 Our JavaScript Fingerprint Database Just Grew by 58% <https://blog.report-uri.com/our-javascript-fingerprint-database-just-grew-by-58/>
notes … `extract` reads most posts but returns raw HTML on some (read the gh-content section block). Contributed 3 in-lookback items (DarkSword expired-domain chain, fake-Stripe Magecart, Fileside ClickFix).

## iverify-blog — iVerify (mobile threat research) [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.iverify.com/blog · feed https://rss.iverify.com/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-23 Chinese-Speaking Malware Operator Used Claude, Codex and Gemini to Run iOS and Android Theft Panels <https://www.iverify.com/blog/chinese-speaking-malware-operator-used-claude-codex-and-gemini-to-run-ios-and-android-theft-panels>
notes …record every fire instead of waiting for rotation (50 dated items, newest 2026-11-23). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## todyl — Todyl MXDR (threat intelligence blog) [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.todyl.com/blog · feed https://www.todyl.com/blog/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-23 Todyl and Compliance: Federal Trade Commission's (FTC) Safeguards Rule | Todyl <https://www.todyl.com/blog/todyl-compliance-federal-trade-commissions-ftc-safeguards-rule>
notes …record every fire instead of waiting for rotation (60 dated items, newest 2026-11-30). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## opensourcemalware — OpenSourceMalware [standard/active, new, lookback 26 h, rss, rel B]
url https://opensourcemalware.com/blog · feed https://opensourcemalware.com/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-24 The OpenSourceMalware Show #35 <https://opensourcemalware.com/blog/the-opensourcemalwareshow-episode35>
notes …tHub data (the OVHcloud CLI release-asset replacement of 2026-10-19 rests on its analysis); feed https://opensourcemalware.com/rss.xml verified. Candidate: promote to active after 3 contributing runs.

## gitguardian — GitGuardian (blog) [standard/candidate, new, lookback 26 h, rss, rel B]
url https://blog.gitguardian.com/ · feed https://blog.gitguardian.com/rss/
probe: new, 1 unseen in-window item(s)
  - 2026-12-23 AI Coding Agents Are Leaking Credentials: Cursor, Claude Code, Copilot, and MCP <https://blog.gitguardian.com/ai-coding-agents-credential-security/>
notes …covered the publisher). Feed `feed https://blog.gitguardian.com/rss/` reads directly with dated items; most posts are product content, so judge each item. Candidate: promote after 3 contributing runs.

## blackpoint-cyber — Blackpoint Cyber (Adversary Pursuit Group) [standard/active, new, lookback 26 h, bridge, rel B]
url https://blackpointcyber.com/blog/ · recipe `sitemap https://blackpointcyber.com/bp_resources-sitemap.xml --prefix https://blackpointcyber.com/blog/`
probe: new, 1 unseen in-window item(s) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-23 how to evaluate an agentic soc <https://blackpointcyber.com/blog/how-to-evaluate-an-agentic-soc/>
notes …so the planner probes the lastmod dates of /blog/ URLs and skips the record when nothing changed in its lookback (1325Z retro R2). Titles are slugs and lastmod is a change date, never a citation date.

## unit42-timely-threat-intel — Palo Alto Networks Unit 42 timely threat intel (GitHub) [standard/active, new, lookback 26 h, bridge, rel B]
url https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel · feed https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commits/main.atom
probe: new, 5 unseen in-window item(s)
  - 2026-12-23 Update 2026-12-23-ClickFix-wave-uses-dual-loaders.txt <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/4112c690c8cf75ec818de6af95d923e5747f305f>
  - 2026-12-23 Add files via upload <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/91aec6deec3a35d9d62e4659c13d03056646550f>
  - 2026-12-23 Update 2026-12-23-Campaign-switches-from-SalatStealer-to-Remus.txt <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/ff0ee3ede8ee17b0841313a11b7c3ae05145e323>
  - 2026-12-23 Update 2026-12-22-(Tuesday)-Remus-Stealer-Activity.txt <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/5b7779da2deb9363cbabbce3d10a840afde20584>
  - 2026-12-23 Add files via upload <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/702b43c5d442ff7df4b673f738b6a03b546b79ff>
notes …andidates stay in the sweep. | 2026-12-18 (2026-12-18T0355Z-intel): promoted candidate to active, cited by published entries from 3 distinct runs (latest 2026-12-02T0355Z-intel; sources.promotion_due)

## reversinglabs-blog — ReversingLabs (RL Blog, threat research) [standard/candidate, new, lookback 26 h, rss, rel B]
url https://www.reversinglabs.com/blog · feed https://www.reversinglabs.com/blog/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-23 Threat Researcher's Notebook: NukeRAT <https://www.reversinglabs.com/blog/threat-researchers-notebook-nukerat>
notes …a candidate: original malware and supply-chain research with detection guidance (the Turla Cereal follow-up); `feed https://www.reversinglabs.com/blog/rss.xml` returned dated items on 2026-11-20 (S3).

## nomios-uk-cdoc — Nomios UK Cyber Defence Operations Centre (nomios.co.uk) [standard/candidate, rotation, lookback 53 h, bridge, rel B]
url https://www.nomios.co.uk/news-blog/ivanti-itsm-incident-nomios-soc-findings-guidance/
notes …Added 2026-12-22T0355Z-intel: partner SOC with first-hand sign-in telemetry on the Ivanti ITSM credential incident, published within a day with hunting guidance; no feed found, page reads with extract.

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

## johnjean — John JEAN (johnjean.io) [standard/candidate, rotation, lookback 29 h, bridge, rel B]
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

## Active-threat press watch (run by the planner: Google News US edition, en, the window only)
English headlines naming the actors, campaigns, malware and tools the window's threat, incident and research entries carry most (searched: Akira, Storm-3429, Shahid Kaveh, CyberAv3ngers, PLUME CASTLE, FLASHHILL, COLDSTART, ARTEX, Storm-0940, UNC7228). Each is a candidate development on a covered story: drill a line only for what its entry lacks (a new victim or victim class, a new vector, CVE or capability, an authority statement or attribution), claim it first and pivot to the primary (the authority, the lab, the victim). A line that names a government or critical-infrastructure victim gets a ledger note with its disposition.
43 article(s) an earlier fire's agents already saw are left out.
2026-12-23 20:58Z | Barracuda Blog | blog.barracuda.com | Law enforcement agencies takedown Akira ransomware infrastructure
2026-12-23 20:32Z | Digg | digg.com | Okta says AI-powered ARTEX attacks target U.S. chipmakers and federal agencies → https://digg.com/tech/eh3964px
2026-12-23 18:28Z | Security Boulevard | securityboulevard.com | ARTEX AI Mapped to MITRE ATT&CK: How to Break the Attack Chain
2026-12-23 16:06Z | UA.NEWS | ua.news | More than 50 organizations in Australia targeted in attacks using AI tool ARTEX — Anadolu
2026-12-23 15:41Z | Anadolu Ajansı | aa.com.tr | Chinese-developed ARTEX tool used by cybercriminals to automate attacks worldwide: Report → https://www.aa.com.tr/en/asia-pacific/chinese-developed-artex-tool-used-by-cybercriminals-to-automate-attacks-worldwide-report/4168941
2026-12-23 15:26Z | The New York Times | nytimes.com | What to Know About Cyberattacks Fueled by A.I. Tools Like Artex → https://www.nytimes.com/article/ai-cyberattacks-hackers-artex.html
2026-12-23 14:28Z | International Business Times, Singapore Edition | ibtimes.sg | Chinese AI Hacking Tool ARTEX Targets 60 Australian Organizations as Cyberattacks Spread → https://www.ibtimes.sg/chinese-ai-hacking-tool-artex-targets-60-australian-organizations-cyberattacks-spread-97967
2026-12-23 14:24Z | MLQ.ai | mlq.ai | Microsoft says Storm-3429 used Ivanti secrets to raid Entra ID and AKS → https://mlq.ai/news/microsoft-exposes-storm-3429-exploiting-ivanti-integration-secrets-to-raid-entra-id-and-aks-clusters/
2026-12-23 14:17Z | news.lavx.hu | news.lavx.hu | China-aligned group used ARTEX agentic AI to breach US chipmakers and agencies → https://news.lavx.hu/article/china-aligned-group-used-artex-agentic-ai-to-breach-us-chipmakers-and-agencies
2026-12-23 13:30Z | Tom's Hardware | tomshardware.com | China-aligned hacking group reportedly deploys agentic AI attacks against chipmakers and government agencies in the US — ARTEX pentesting tool exploits poor security policies to gain access at a range of institutions → https://www.tomshardware.com/tech-industry/cyber-security/china-aligned-hacking-group-reportedly-deploys-agentic-ai-attacks-against-chipmakers-and-government-agencies-in-the-us-artex-pentesting-tool-exploits-poor-security-policies-to-gain-access-at-a-range-of-institutions
2026-12-23 10:53Z | SecNews.gr | secnews.gr | Storm-3429: Hackers behind Ivanti breach entered Microsoft Tenants → https://www.secnews.gr/761556/storm-3429-ivanti-microsoft-tenants/
2026-12-23 08:55Z | Sky Sports | skysports.com | Japanese tennis player Akira Santillan handed longest-ever ban for doping after admitting to breaches → https://www.skysports.com/tennis/news/12110/13627010/japanese-tennis-player-akira-santillan-handed-longest-ever-ban-for-doping-after-admitting-to-breaches
2026-12-23 05:26Z | GBHackers News | gbhackers.com | Microsoft Warns Storm-3429 Hackers Access Microsoft 365 Emails Using Stolen Ivanti Credentials → https://gbhackers.com/storm-3429-cyberattacks/

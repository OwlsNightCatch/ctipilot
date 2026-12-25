# Your mission (S3)

Which primary technical research in-window changes how a defender reasons about a technique class? Which malware analyses carry detection-relevant behavior? Which new clusters or attribution shifts came from telemetry-holding labs? Did a periodic or annual report land (flag `ANNUAL REPORT — {name}`)? What did the English press report in-window about the actors, campaigns, malware and tools the brief carries most (the planner's active-threat press watch closing `slice.S3.md`, v4.114), and does any line add a victim, vector, capability, authority statement or attribution the entry lacks? Shape: lab write-ups read in full (never the digest), original investigative reporting. A repackaging of another lab's finding is a lead to that lab.

# Slice S3 — 33 records (window 26 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row). An item marked `[covered? <term> → <entry>]` names a story that in-window entry carries (its parenthesis: whether the entry cites this publisher, and whether the item is dated after the entry's last update, v4.122): open it only when its title promises a development the entry lacks, which an uncited publisher or a later date makes likely (`coverage_lookup.py check` prints the entry), and when the term is a false match, triage it as new. A mark reading `<CVE> (older entry)` names an entry outside the coverage window that carries the CVE: news on it is most likely a development, an update record on that entry when it clears PD-11.

## csa-labs — Cloud Security Alliance — Lab Space (Research Notes) [standard/active, new, lookback 26 h, bridge, rel C]
url https://labs.cloudsecurityalliance.org/research/ · recipe `sitemap https://labs.cloudsecurityalliance.org/news-sitemap.xml --prefix https://labs.cloudsecurityalliance.org/research/`
probe: new, 9 unseen in-window item(s)
  - 2026-12-24 Frontier Ready Digest - 24 December 2026 <https://labs.cloudsecurityalliance.org/research/frontier-ready-digest-20261224/>
  - 2026-12-24 Frontier Ready Daily - 24 December 2026 <https://labs.cloudsecurityalliance.org/research/frontier-ready-daily-20261224/>
  - 2026-12-24 CISO Daily Briefing - 2026-12-24 <https://labs.cloudsecurityalliance.org/research/alt-ciso-briefing-2026-12-24/>
  - 2026-12-24 CISO Daily Briefing - 2026-12-24 <https://labs.cloudsecurityalliance.org/research/ciso-daily-briefing-20261224/>
  - 2026-12-24 The Defense Tax: Frontier AI Pricing and the Cyber Poverty Line <https://labs.cloudsecurityalliance.org/research/csa-research-note-ai-defense-cost-tax-cyber-poverty-line-202/>
  - 2026-12-24 ENISA Becomes a CVE Top-Level Root: Governance at AI Scale <https://labs.cloudsecurityalliance.org/research/csa-research-note-enisa-cve-top-level-root-vulnerability-gov/>
  - 2026-12-24 Yodeck Breach: When a Signage SaaS Pushes Code to Every Screen <https://labs.cloudsecurityalliance.org/research/csa-research-note-yodeck-signage-saas-device-push-compromise/>
  - 2026-12-24 A Valid Signature in the Wrong Zone: DNSSEC and Agent Discovery <https://labs.cloudsecurityalliance.org/research/csa-research-note-dnssec-cross-zone-wildcard-forgery-2026122/>
  - 2026-12-24 Inside the Agentic Attack Loop: AI Agents Work Defense Targets <https://labs.cloudsecurityalliance.org/research/csa-research-note-hunt-io-agentic-defense-supplier-campaign/>
notes …e health check reads it inside the container (extract+direct), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## cyberscoop — CyberScoop [standard/active, new, lookback 26 h, rss, rel B]
url https://cyberscoop.com/ · feed https://cyberscoop.com/feed/
probe: new, 3 unseen in-window item(s)
  - 2026-12-24 Exposed servers reveal how AI agents are going after the US government <https://cyberscoop.com/exposed-servers-artex-ai-agents-target-us-government-defense-suppliers/>
  - 2026-12-24 Pentagon unveils new cyber strategy that highlights AI threats and opportunities <https://defensescoop.com/2026/12/24/defense-department-2026-cyber-strategy-hegseth/>
  - 2026-12-24 Trump’s AI task force tells agencies to address risks with existing laws <https://fedscoop.com/trump-ai-force-agencies-risks-existing-law-memo/>
notes …26-09-29: rss_url pinned to https://cyberscoop.com/feed/ (fetch_method is rss but the feed lived only in the notes, so it never reached the research slice). (2026-09-29 operator-directed setup review)

## darkreading — Dark Reading [standard/active, new, lookback 26 h, rss, rel C]
url https://www.darkreading.com/rss.xml
probe: new, 2 unseen in-window item(s)
  - 2026-12-24 The Case for Boring Cybersecurity: Why the Basics Still Do the Heavy Lifting <https://www.darkreading.com/cybersecurity-operations/boring-cybersecurity-basics-still-do-heavy-lifting>
  - 2026-12-24 As AI Finds More Flaws, Insurers Debate the Breach Risk <https://www.darkreading.com/cyber-risk/ai-finds-flaws-insurers-debate-breach-risk>
notes …se the feed and pivot to the named primaries instead. | 2026-11-23 run (2026-11-23T0355Z-intel): extract falls through to the metered reader rung; prefer the feed item text where it carries the story.

## gambit-security — Gambit Security [standard/active, new, lookback 26 h, bridge, rel B]
url https://gambit.security/news-resources · recipe `sitemap https://gambit.security/sitemap.xml --prefix https://gambit.security/blog-posts/`
probe: new, 3 unseen in-window item(s) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-24 agentic enterprise cyber resilience <https://gambit.security/blog-posts/agentic-enterprise-cyber-resilience>
  - 2026-12-24 ransomware recovery <https://gambit.security/blog-posts/ransomware-recovery> [listed before: its lastmod moved, not a new post]
  - 2026-12-24 fedramp 20x continuous validation <https://gambit.security/blog-posts/fedramp-20x-continuous-validation> [listed before: its lastmod moved, not a new post]
notes …: the health check reads it inside the container (health_cmd), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## hackernews — The Hacker News [standard/active, new, lookback 26 h, rss, rel C]
url https://feeds.feedburner.com/TheHackersNews · feed https://feeds.feedburner.com/TheHackersNews
probe: new, 7 unseen in-window item(s)
  - 2026-12-24 PaperCut Warns of Active Exploitation of Multiple Unpatched Flaws in Internet-Facing NG/MF Servers <https://thehackernews.com/2026/12/papercut-warns-of-ai-generated-attacks.html>
  - 2026-12-24 Hackers Plant Card-Skimming Loaders on 300+ Payment Pages, Including Tax and Social Security Portals <https://thehackernews.com/2026/12/hackers-plant-card-skimming-loaders-on.html>
  - 2026-12-24 ThreatsDay: Signal Tip Line Hijack, Malicious AI Model Repo, 83-Country Botnet and 17 More Stories <https://thehackernews.com/2026/12/threatsday-signal-tip-line-hijack.html>
  - 2026-12-24 Researchers Uncover 40+ Hugging Face Repositories Used to Test Attacks on AI Infrastructure <https://thehackernews.com/2026/12/researchers-uncover-40-hugging-face.html>
  - 2026-12-24 Attackers Exploit 3 Critical Trellix HX Flaws, Including a CVSS 10.0 Command Execution Flaw <https://thehackernews.com/2026/12/attackers-exploit-3-critical-trellix-hx.html> [covered? trellix → 2026-12-16/trellix-hx-console-10-0-5-three-unauthenticated-critical (publisher not cited, dated after its last update)]
  - 2026-12-24 Microsoft Warns of Unpatched SMB Flaw That Defeats Signing in Windows 11 and Windows Server <https://thehackernews.com/2026/12/microsoft-warns-of-unpatched-smb-flaw.html>
  - 2026-12-24 Hackers Exploit Two Quantum CatDV Zero-Days to Create Admin Accounts and Write Files <https://thehackernews.com/2026/12/hackers-exploit-two-quantum-catdv-zero.html> [covered? quantum → 2026-12-21/quantum-catdv-server-cve-2026-156441-zero-day-exploited (publisher not cited, dated after its last update)]
notes …pped at 50 items (about 3.5 days), shorter than a 148 h lookback; supplement with `url https://thehackernews.com/2026/10/` (monthly archive, not strictly newest-first) and read each post with extract.

## helpnetsecurity — Help Net Security [standard/active, new, lookback 26 h, rss, rel C]
url https://www.helpnetsecurity.com/ · feed https://www.helpnetsecurity.com/feed/ · recipe `sitemap https://www.helpnetsecurity.com/news-sitemap.xml`
probe: new, 3 unseen in-window item(s)
  - 2026-12-24 Cybercriminals find new ways to weaponize AI in Android malware <https://www.helpnetsecurity.com/2026/12/24/zscaler-ai-powered-android-malware-report/>
  - 2026-12-24 Healthcare has the worst record on identity recovery testing <https://www.helpnetsecurity.com/2026/12/24/quest-identity-threat-detection/>
  - 2026-12-24 Mobile phishing on employee devices is up 380% <https://www.helpnetsecurity.com/2026/12/24/zimperium-report-mobile-phishing-employee-devices/>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## infosec-magazine — Infosecurity Magazine [standard/active, new, lookback 26 h, rss, rel C]
url https://www.infosecurity-magazine.com/rss/news/
probe: new, 3 unseen in-window item(s)
  - 2026-12-24 Com-Linked Murder Plot Not an Isolated Incident, Researcher Warns <https://www.infosecurity-magazine.com/news/comlinked-murder-plot-not-isolated/>
  - 2026-12-24 HAECHI VII Operation Yields $142m in Seized Assets <https://www.infosecurity-magazine.com/news/haechi-vii-operation-yields-142m/>
  - 2026-12-24 Demon Cookies Kit Fakes Adobe Sign to Target Microsoft 365 <https://www.infosecurity-magazine.com/news/demon-cookies-fake-adobe-sign/>
notes …d — RSS and article WebFetch both work.. | 2026-07-05 admiralty audit: C — reputable trade press, mostly re-reporting with some original interviews; corroborate before acting. MEDIUM->C, stays active.

## malware-news — malware.news [standard/active, new, lookback 26 h, rss, rel C]
url https://malware.news · feed https://malware.news/latest.rss
probe: new, 29 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items malware-news` lists them) · the feed reaches back only to 2026-12-24T02:16Z: read the listing for what the source published between the lookback start and then
  - 2026-12-25 Falcon Ransomware Strikes AAR CORP <https://malware.news/t/falcon-ransomware-strikes-aar-corp/128668>
  - 2026-12-25 RedWire Ransomware Targets Freedom Mortgage <https://malware.news/t/redwire-ransomware-targets-freedom-mortgage/128667>
  - 2026-12-25 RedWire Ransomware Attack on Saia Freight Carrier <https://malware.news/t/redwire-ransomware-attack-on-saia-freight-carrier/128666>
  - 2026-12-25 RedWire Ransomware Strikes MeUndies <https://malware.news/t/redwire-ransomware-strikes-meundies/128665>
  - 2026-12-25 RedWire Targets Protective Life in Ransomware Attack <https://malware.news/t/redwire-targets-protective-life-in-ransomware-attack/128664>
  - 2026-12-25 Redwire Strikes UAE Healthcare Leader Medcare <https://malware.news/t/redwire-strikes-uae-healthcare-leader-medcare/128663>
  - 2026-12-25 Vexy Strikes Thailand’s UniNet <https://malware.news/t/vexy-strikes-thailand-s-uninet/128662>
  - 2026-12-25 RedWire Targets Little Otter Health <https://malware.news/t/redwire-targets-little-otter-health/128661>
  - 2026-12-25 RedWire Targets Wellthy in Ransomware Attack <https://malware.news/t/redwire-targets-wellthy-in-ransomware-attack/128660>
  - 2026-12-25 Redwire Ransomware Strikes Aster DM Healthcare <https://malware.news/t/redwire-ransomware-strikes-aster-dm-healthcare/128659>
  - 2026-12-25 RedWire Breaches 1-800Accountant in Significant Ransomware Attack <https://malware.news/t/redwire-breaches-1-800accountant-in-significant-ransomware-attack/128658>
  - 2026-12-25 WhiteArmor Strikes CSX Group in Ransomware Attack <https://malware.news/t/whitearmor-strikes-csx-group-in-ransomware-attack/128657>
  - … 17 more: `python3 tools/plan_sweep.py <run-id> --items malware-news`
notes …atest.rss caps at 30 items and /c/news.rss fails; `?page=1..9` on latest.rss reaches back about a week (to 2026-10-02). | 2026-10-19 intel run S3: `feed https://malware.news/latest.rss?page=N 30` for N=1..3 reaches back to 2026-10-14 13:00 UTC; each topic summary carries the originating article link. | 2026-11-06 (S3): `feed ...latest.rss?page=N 30` for N=0..6 reaches back to 2026-10-29 12:35 UTC.

## malwarebytes — Malwarebytes Labs [standard/active, new, lookback 26 h, rss, rel B]
url https://www.malwarebytes.com/blog · feed https://www.malwarebytes.com/blog/feed/
probe: new, 2 unseen in-window item(s)
  - 2026-12-24 How to set up your new phone safely this Christmas <https://www.malwarebytes.com/blog/how-to/2026/12/how-to-set-up-your-new-phone-safely-this-christmas>
  - 2026-12-24 Malwarebytes earns top certification in all 6 MRG Effitas tests of 2026 <https://www.malwarebytes.com/blog/product/2026/12/malwarebytes-earns-top-certification-in-all-6-mrg-effitas-tests-of-2026>
notes …ews). Reliability HIGH->B, status stays active. | 2026-10-11 quality audit: dated RSS feed on the direct transport, about 20 items per 8 days; for lookbacks beyond a week use the weekly roundup posts.

## netcraft — Netcraft [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.netcraft.com/blog/ · recipe `sitemap https://www.netcraft.com/sitemap.xml 800 --prefix https://www.netcraft.com/blog/`
probe: new, 1 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  netcraft 2026 year in review video <https://www.netcraft.com/blog/netcraft-2026-year-in-review-video>
notes …: the health check reads it inside the container (health_cmd), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## ox-security — OX Security Blog [standard/active, new, lookback 26 h, rss, rel C]
url https://www.ox.security/feed/ · feed https://www.ox.security/feed/ · recipe `url --direct https://www.ox.security/feed/`
probe: new, 1 unseen in-window item(s)
  - 2026-12-24 One Attacker, 40+ Malicious Packages, Four Attack Waves Against PyHost Cloud <https://www.ox.security/blog/pyhost-cloud-attack-malicious-pypi-packages/>
notes …he feed. | 2026-12-19 S3 on the 12-19 fire: blog posts are a script shell to extract. The feed's item summaries are the readable text, so cite a post only for what its summary or another reader shows.

## securityaffairs — Security Affairs [standard/active, new, lookback 26 h, rss, rel C]
url https://securityaffairs.com/ · feed https://securityaffairs.com/feed
probe: new, 5 unseen in-window item(s)
  - 2026-12-25 Singapore Healthcare Breach: Attackers Accessed Data of 1.1 Million People <https://securityaffairs.com/206378/data-breach/singapore-healthcare-breach-attackers-accessed-data-of-1-1-million-people.html>
  - 2026-12-24 KFC Japan Data Breach May Expose Personal Information of 17.45 Million Users <https://securityaffairs.com/206366/uncategorized/kfc-japan-data-breach-may-expose-personal-information-of-17-45-million-users.html>
  - 2026-12-24 Meta Ray-Ban Glasses Face Sales Ban in the Netherlands <https://securityaffairs.com/206354/security/meta-ray-ban-glasses-face-sales-ban-in-the-netherlands.html>
  - 2026-12-24 Cyberattack on France’s Interior Ministry Exposes Sensitive Police Data <https://securityaffairs.com/206335/data-breach/cyberattack-on-frances-interior-ministry-exposes-sensitive-police-data.html>
  - 2026-12-24 U.S. CISA adds Quantum CatDV Server and Six Apart Movable Type flaws to its Known Exploited Vulnerabilities catalog <https://securityaffairs.com/206312/security/u-s-cisa-adds-quantum-catdv-server-and-six-apart-movable-type-flaws-to-its-known-exploited-vulnerabilities-catalog.html> [covered? quantum catdv server → 2026-12-21/quantum-catdv-server-cve-2026-156441-zero-day-exploited (publisher not cited, dated after its last update); movable type → 2026-12-24/cve-2026-125615-and-cve-2026-144980-movable-type-os-command (publisher not cited, dated after its last update)]
notes …y outlet; always pivot to the primary advisory it links. Status stays active. | 2026-11-02 intel run (S3): rss_url pinned to https://securityaffairs.com/feed; `?paged=N` pages back ten items per page.

## securityweek — SecurityWeek [standard/active, new, lookback 26 h, rss, rel B]
url https://www.securityweek.com/ · feed https://www.securityweek.com/feed/
probe: new, 5 unseen in-window item(s)
  - 2026-12-24 CISA Orders Urgent Fixes for Two Quantum CatDV Zero-Days <https://www.securityweek.com/cisa-orders-urgent-fixes-for-two-quantum-catdv-zero-days/> [covered? quantum → 2026-12-21/quantum-catdv-server-cve-2026-156441-zero-day-exploited (publisher not cited, dated after its last update)]
  - 2026-12-24 Three Movable Type Vulnerabilities Exploited in Attacks <https://www.securityweek.com/three-movable-type-vulnerabilities-exploited-in-attacks/> [covered? movable type → 2026-12-24/cve-2026-125615-and-cve-2026-144980-movable-type-os-command (publisher not cited, dated after its last update)]
  - 2026-12-24 ScyllaDB Cloud Breach Exposes Customer Data and Source Code <https://www.securityweek.com/scylladb-cloud-breach-exposes-customer-data-and-source-code/>
  - 2026-12-24 Palo Alto Networks to Acquire Terra Security in Reported $500 Million Deal <https://www.securityweek.com/palo-alto-networks-to-acquire-terra-security-in-reported-500-million-deal/>
  - 2026-12-24 Open Source Projects Fix 21,000 Issues Reported by Anthropic’s AI Scanner <https://www.securityweek.com/open-source-projects-fix-21000-issues-reported-by-anthropics-ai-scanner/>
notes …d is now rss with that feed; WebFetch stays the fallback for article bodies extract cannot read. | 2026-11-11 run note: the feed is only 10 items deep; a 146 h lookback needs WebFetch of the homepage.

## socradar — SOCRadar (Threat Research Unit) [standard/active, new, lookback 26 h, bridge, rel C]
url https://socradar.io/blog/ · feed https://socradar.io/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-24 WhatsApp Post-Quantum Encryption Reaches One-to-One Chats <https://socradar.io/blog/whatsapp-post-quantum-encryption-one-to-one-chats/> [covered? quantum → 2026-12-21/quantum-catdv-server-cve-2026-156441-zero-day-exploited (publisher not cited, dated after its last update)]
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## therecord — The Record (Recorded Future News) [standard/active, new, lookback 26 h, rss, rel B]
url https://therecord.media/ · feed https://therecord.media/feed · recipe `sitemap https://therecord.media/sitemaps/page-1.xml --prefix https://therecord.media/`
probe: new, 2 unseen in-window item(s) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-24 pentagon turns to private sector offensive hacking <https://therecord.media/pentagon-turns-to-private-sector-offensive-hacking>
  - 2026-12-24 spacex confirms it imposed ukraine starlink limits <https://therecord.media/spacex-confirms-it-imposed-ukraine-starlink-limits>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## air-security — AIR Security [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.air.security/blog · recipe `sitemap https://www.air.security/sitemap.xml --prefix https://www.air.security/blog-posts/`
probe: new, 1 unseen in-window item(s) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-24 skillroulette <https://www.air.security/blog-posts/skillroulette>
notes …: the health check reads it inside the container (health_cmd), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## theregister-security-feed — The Register, Security (discovery feed) [standard/active, new, lookback 26 h, rss, rel C]
url https://www.theregister.com/security/ · feed https://www.theregister.com/security/headlines.atom
probe: new, 3 unseen in-window item(s)
  - 2026-12-24 ARTEX agents posed as an Air Force colonel to self-register on a DoD platform <https://www.theregister.com/security/2026/12/24/artex-agents-posed-as-an-air-force-colonel-to-self-register-on-a-dod-platform/5318429>
  - 2026-12-24 Apply mitigations now for this unpatched Windows SMB bug <https://www.theregister.com/security/2026/12/24/apply-mitigations-now-for-this-unpatched-windows-smb-bug/5318418>
  - 2026-12-24 Hacker couple stole CEO's business phone number by sweet-talking the carrier's customer service agent <https://www.theregister.com/security/2026/12/24/hacker-couple-stole-ceos-business-phone-number-by-sweet-talking-the-carriers-customer-service-agent/5318323>
notes …strip tags, or WebFetch. | 2026-12-19 S3 on the 12-19 fire: article pages answer extract with a Tollbit redirect and no body. WebFetch on the tollbit.theregister.com redirect URL returned the article.

## previdian — Previdian (exploitation intelligence) [standard/active, new, lookback 26 h, bridge, rel C]
url https://previdian.com/CVE-2026-21589 · recipe `sitemap https://previdian.com/ --prefix https://previdian.com/CVE-`
probe: new, 1 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  View CVE-2026-155121 <https://previdian.com/CVE-2026-155121> [covered? CVE-2026-155121 → 2026-12-04/mitel-misa-2026-0015-micollab-and-mivb-svi-vulnerabilities (publisher not cited)]
notes …(platform review, v4.96): health_cmd set so the planner probes this record mechanically, tested live: the homepage's recent per-CVE pages read as an undated sitemap (its sitemap-kevs.xml answers 403).

## stepsecurity-blog — StepSecurity [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.stepsecurity.io/blog · feed https://www.stepsecurity.io/blog/rss.xml
probe: new, 2 unseen in-window item(s)
  - 2026-12-25 AdalFlow Compromised on PyPI: Versions 1.1.5 to 1.1.13 Ship a Credential Stealer That Runs on Import <https://www.stepsecurity.io/blog/adalflow-pypi-supply-chain-attack>
  - 2026-12-24 Adoptium CI Incident: Two Bot Accounts Exposed Release Secrets, Reached Azure, and Re-Signed a Temurin Marketplace Listing <https://www.stepsecurity.io/blog/adoptium-ci-compromise-bot-accounts-release-secrets-azure-temurin>
notes …st 2026-10-28); use it instead of the dateless Webflow listing. | 2026-11-23 run (2026-11-23T0355Z-intel): feed pubDates are batch timestamps; judge an item date from the extracted page, not the feed.

## nau-ch — nau.ch (Keystone-SDA relay, carries cantonal communiqués verbatim) [standard/active, new, lookback 26 h, bridge, rel C]
url https://www.nau.ch/ · recipe `sitemap https://www.nau.ch/news/digital --prefix https://www.nau.ch/news/digital/`
probe: new, 2 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  Spotify-Störung – Viele Nutzer können keine Musik abspielen <https://www.nau.ch/news/digital/spotify-storung-tausende-nutzer-konnen-keine-musik-abspielen-67219208>
  -  One UI 9.5 – Samsung baut Kamera-App deutlich um <https://www.nau.ch/news/digital/one-ui-95-samsung-baut-kamera-app-deutlich-um-67219133>
notes …ine carries a security word. | 2026-12-12 (2026-12-12T0356Z-intel): promoted candidate to active, cited by published entries from 3 distinct runs (latest 2026-12-12T0356Z-intel; sources.promotion_due)

## gitguardian — GitGuardian (blog) [standard/candidate, new, lookback 26 h, rss, rel B]
url https://blog.gitguardian.com/ · feed https://blog.gitguardian.com/rss/
probe: new, 2 unseen in-window item(s)
  - 2026-12-24 AI Security Posture Management (AISPM): An Eight-Phase Guide to Auditing Agent Access <https://blog.gitguardian.com/ai-security-posture-management/>
  - 2026-12-24 Docker Security Best Practices: A Checklist for Secure Containers <https://blog.gitguardian.com/how-to-improve-your-docker-containers-security-cheat-sheet/>
notes …covered the publisher). Feed `feed https://blog.gitguardian.com/rss/` reads directly with dated items; most posts are product content, so judge each item. Candidate: promote after 3 contributing runs.

## apiiro-research — Apiiro (application security research blog) [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://apiiro.com/blog/ · recipe `sitemap https://apiiro.com/functions/sitemap?section=blog`
probe: new, 1 unseen in-window item(s) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-24 vercel eve unauthenticated rce self hosted ai agents <https://apiiro.com/blog/vercel-eve-unauthenticated-rce-self-hosted-ai-agents>
notes …ecret exposure (the Claude Code settings.local.json study of 2026-11-05); reads with `extract`; no feed found. | 2026-12-03 (platform review): the probe reads the blog section sitemap (lastmod dated).

## ohey-ca — Ohey (ohey.ca web threat research) [standard/candidate, new, lookback 26 h, rss, rel B]
url https://ohey.ca/research/ · feed https://ohey.ca/research/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-24 Christmas 2026 card skimming: five families, 2,197 sites <https://ohey.ca/research/christmas-2026-checkout-skimmers/>
notes …security research; content_scope set to general-news so the check still demands a readable, dated, current body (the health_cmd set earlier in this fire was never used for rss records and is removed).

## nethemba — Nethemba [standard/candidate, rotation, lookback 50 h, bridge, rel B]
url https://nethemba.com · feed https://nethemba.com/feed/
probe: stale-feed — 2026-10-19
notes …osts. | 2026-12-17 2026-12-17T0355Z-intel: every transport failed (direct connection reset by peer, trafilatura no body, jina pool out of credit); feed and article pages unreachable this fire. Re-probe next fire. | 2026-12-19 2026-12-19T0355Z-intel: health sweep read relevant content by direct transport again (previous fire: every transport failed), so fetch_method restored from blocked to bridge.

## nict-cynex-lettice — NICT CYNEX (LETTICE threat-intelligence analysis team) [standard/candidate, rotation, lookback 50 h, bridge, rel A]
url https://cynex.nict.go.jp/library/
notes …(2026-11-01T1312Z-audit): G3 recipe: `extract` and WebFetch return a JS shell; only `jina https://cynex.nict.go.jp/library/` returns the dated item list, so this source spends reader credit. | 2026-11-16 (intel): `python3 tools/fetch_source.py url https://cynex.nict.go.jp/js/data/library-results.json --direct` returns the full dated item list without reader credit; newest item then was 2026-10-13.

## onlinereports — OnlineReports (onlinereports.ch, Basel regional news) [standard/candidate, rotation, lookback 50 h, bridge, rel B]
url https://onlinereports.ch
notes …Added 2026-12-19T0355Z-intel: first outlet with the University of Basel statement and the Basel-Landschaft cantonal-administration incident; regional public-body incidents of Basel-Stadt and Basel-Landschaft. Reads with extract.

## trellix — Trellix Blogs [standard/active, rotation, lookback 50 h, bridge, rel B]
url https://www.trellix.com/blogs/
notes …th sweep filed a needs-content-fix repair order for a known wall. WebFetch reads outside the container, the health check now reports the record as webfetch-only, and extract stays worth a try first. | 2026-12-14 2026-12-14 (S3): extract of the blogs listing reads it (dates_in_text lists the newest post, 2026-12-08) while WebFetch now returns 403, so extract first; the webfetch-only mark was stale.

## ahnlab-asec — AhnLab ASEC [standard/active, rotation, lookback 26 h, bridge, rel B]
url https://asec.ahnlab.com/en/ · feed https://asec.ahnlab.com/en/feed/
probe: failed — feed unreadable via both transports: direct=(upstream HTTP 403); jina=(reader proxy failed: key …d_WRtz: balance exhausted (HTTP 402); key …3M7yQg: balance exhausted (HTTP 40)
  the host refuses or stalls this container: read the listing with `fetch_source.py extract <url>` once, and where that fails too, with `WebFetch` (the reader outside the container, outbound-links template)
notes …fetch -> rss: its feed reads directly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled. | 2026-12-03 (platform review, v4.64): fetch_method bridge, not rss: the feed reads only through the reader, while extract reads the listing and the posts directly.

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

## forescout-research — Forescout Research, Vedere Labs [standard/active, rotation, lookback 26 h, bridge, rel B]
url https://www.forescout.com/blog/ · feed https://www.forescout.com/feed
probe: failed — feed unreadable via both transports: direct=(upstream HTTP 403); jina=(reader proxy failed: key …mBLzW1: balance exhausted (HTTP 402); anonymous free tier: invalid/revoked (HTT)
  the host refuses or stalls this container: read the listing with `fetch_source.py extract <url>` once, and where that fails too, with `WebFetch` (the reader outside the container, outbound-links template)
notes …undated and lacks hrefs; raw `url` gives the hrefs; per-post `extract` carries the date. | 2026-12-02 2026-12-02 (platform review, v4.40): rss_url set from feed autodiscovery, so the probe reads this record every fire instead of waiting for rotation (10 dated items, newest 2026-12-01). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## johnjean — John JEAN (johnjean.io) [standard/candidate, rotation, lookback 26 h, bridge, rel B]
url https://johnjean.io/advisories/
notes …Added 2026-12-23T0355Z-intel: independent researcher advisories, primary for the Proxmox console-to-root flaws of 2026-12-22; reads with fetch_source.py extract.

## Active-threat press watch (run by the planner: Google News US edition, en, the window only)
English headlines naming the actors, campaigns, malware and tools the window's threat, incident and research entries carry most (searched: Akira, Storm-3429, Shahid Kaveh, CyberAv3ngers, PLUME CASTLE, FLASHHILL, COLDSTART, ARTEX, SyncPress, Storm-0940). Each is a candidate development on a covered story: drill a line only for what its entry lacks (a new victim or victim class, a new vector, CVE or capability, an authority statement or attribution), claim it first and pivot to the primary (the authority, the lab, the victim). A line that names a government or critical-infrastructure victim gets a ledger note with its disposition.
43 article(s) an earlier fire's agents already saw are left out.
2026-12-25 00:46Z | OrcaRouter | orcarouter.ai | SOCRadar: ARTEX agents posed as an Air Force colonel
2026-12-25 00:32Z | NeoTeo | neoteo.com | ARTEX agents allegedly used false Air Force identity to register on DoD platform → https://www.neoteo.com/en/artex-agents-allegedly-used-false-air-force-identity-to-register-on-dod-platform
2026-12-25 00:16Z | OrcaRouter | orcarouter.ai | ARTEX agents posed as an Air Force colonel on DoD platform
2026-12-24 22:58Z | MLQ.ai | mlq.ai | Hackers used ARTEX AI agents to probe 51 US government organizations → https://mlq.ai/news/hackers-used-artex-ai-agents-to-probe-51-us-government-organizations-and-breach-defense-suppliers/
2026-12-24 22:54Z | SiliconANGLE | siliconangle.com | ARTEX agents posed as an Air Force colonel in attacks on US government organizations
2026-12-24 21:48Z | Arageek | arageek.com | ARTEX AI agents posed as an Air Force colonel to get into a Pentagon platform → https://www.arageek.com/en/artex-ai-agents-posed-as-an-air-force-colonel-to-get-into-a-pentagon-platform
2026-12-24 19:24Z | The Register | theregister.com | ARTEX agents posed as an Air Force colonel to self-register on a DoD platform → https://www.theregister.com/security/2026/12/24/artex-agents-posed-as-an-air-force-colonel-to-self-register-on-a-dod-platform/5318429
2026-12-24 18:22Z | OrcaRouter | orcarouter.ai | Ivanti ITSM offline after AI-assisted Storm-3429 attack
2026-12-24 18:19Z | OrcaRouter | orcarouter.ai | פריצה ל-NHN Cloud: 6 מיליון רשומות Payco, קונסולת ARTEX
2026-12-24 14:52Z | SC Media | scworld.com | SyncPress campaign targets WordPress sites with multi-pronged attack strategy [covered? syncpress → 2026-12-24/syncpress-wordpress-sites-compromised-with-admin-credentials (dated after its last update)]

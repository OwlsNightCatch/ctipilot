# Your mission (S3)

Which primary technical research in-window changes how a defender reasons about a technique class? Which malware analyses carry detection-relevant behavior? Which new clusters or attribution shifts came from telemetry-holding labs? Did a periodic or annual report land (flag `ANNUAL REPORT — {name}`)? What did the English press report in-window about the actors, campaigns, malware and tools the brief carries most (the planner's active-threat press watch closing `slice.S3.md`, v4.114), and does any line add a victim, vector, capability, authority statement or attribution the entry lacks? Shape: lab write-ups read in full (never the digest), original investigative reporting. A repackaging of another lab's finding is a lead to that lab.

# Slice S3 — 16 records (window 26 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row). An item marked `[covered? <term> → <entry>]` names a story that in-window entry carries: open it only when its title promises a development the entry lacks (`coverage_lookup.py check` prints the entry), and when the term is a false match, triage it as new. A mark reading `<CVE> (older entry)` names an entry outside the coverage window that carries the CVE: news on it is most likely a development, an update record on that entry when it clears PD-11.

## csa-labs — Cloud Security Alliance — Lab Space (Research Notes) [standard/active, new, lookback 26 h, bridge, rel C]
url https://labs.cloudsecurityalliance.org/research/ · recipe `sitemap https://labs.cloudsecurityalliance.org/news-sitemap.xml --prefix https://labs.cloudsecurityalliance.org/research/`
probe: new, 8 unseen in-window item(s)
  - 2026-12-12 Frontier Ready Daily - 12 December 2026 <https://labs.cloudsecurityalliance.org/research/frontier-ready-daily-20261212/>
  - 2026-12-12 CISO Daily Briefing - 12 December 2026 <https://labs.cloudsecurityalliance.org/research/alt-ciso-briefing-2026-12-12/>
  - 2026-12-12 CISO Daily Briefing - 12 December 2026 <https://labs.cloudsecurityalliance.org/research/ciso-daily-briefing-20261212/>
  - 2026-12-12 Agents at the Bank Door: Unauthorized AI Account Access as Systemic Risk <https://labs.cloudsecurityalliance.org/research/csa-research-note-ai-agent-bank-access-systemic-risk-2026121/>
  - 2026-12-12 GitLab&#039;s Hidden Agent Instructions: Vendor Prompts as a Supply-Chain Channel <https://labs.cloudsecurityalliance.org/research/csa-research-note-gitlab-hidden-agent-instructions-20261212/>
  - 2026-12-12 HCP Terraform Breach: When the IaC Control Plane Holds Your Cloud Keys <https://labs.cloudsecurityalliance.org/research/csa-research-note-hcp-terraform-breach-state-credentials-202/>
  - 2026-12-12 NIST SI RMF 2.0 Draft: The Agent Gap and What to Comment <https://labs.cloudsecurityalliance.org/research/csa-research-note-nist-si-rmf-2-draft-comments-20261212-csa/>
  - 2026-12-12 PLUME CASTLE: SharePoint Zero-Day Re-Entry and a Patch-Surviving NetScaler Bootkit <https://labs.cloudsecurityalliance.org/research/csa-research-note-plume-castle-sharepoint-netscaler-bootkit/> [covered? plume castle → 2026-12-11/plume-castle-flashhill-bootkit-on-netscaler-and-coldstart; netscaler → 2026-12-12/netscaler-adc-and-gateway-bulletin-ctx697390-four-critical]
notes …e health check reads it inside the container (extract+direct), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## hackernews — The Hacker News [standard/active, new, lookback 26 h, rss, rel C]
url https://feeds.feedburner.com/TheHackersNews · feed https://feeds.feedburner.com/TheHackersNews
probe: new, 4 unseen in-window item(s)
  - 2026-12-12 Ledger Urges Affected Users to Move Funds as Signing Flaw Risks Private Keys in 8 Crypto Apps <https://thehackernews.com/2026/12/ledger-urges-affected-users-to-move.html>
  - 2026-12-12 HashiCorp Confirms HCP Terraform Breach Impacted Customers as Service Remains Offline <https://thehackernews.com/2026/12/hashicorp-confirms-hcp-terraform-breach.html> [covered? hashicorp → 2026-12-10/hashicorp-ci-compromise-secret-stealing-workflows-pushed]
  - 2026-12-12 NemesIIS Hackers Use ARTEX AI to Hunt for ASP.NET Keys That Could Preserve Post-Patch Access <https://thehackernews.com/2026/12/nemesiis-hackers-use-artex-ai-to-hunt.html> [covered? artex → 2026-10-30/vapor-panda-artex-agentic-campaign-foreign-ministries; artex → 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse]
  - 2026-12-12 Microsoft Details ShadowWraith Windows Backdoor That Compiles and Runs C# in Memory <https://thehackernews.com/2026/12/microsoft-details-shadowwraith-windows.html> [covered? shadowwraith → 2026-12-12/secret-blizzard-microsoft-reverse-engineers-shadowwraith]
notes …pped at 50 items (about 3.5 days), shorter than a 148 h lookback; supplement with `url https://thehackernews.com/2026/10/` (monthly archive, not strictly newest-first) and read each post with extract.

## malware-news — malware.news [standard/active, new, lookback 26 h, rss, rel C]
url https://malware.news · feed https://malware.news/latest.rss
probe: new, 7 unseen in-window item(s), 2 triaged and dropped by an earlier fire (`--items malware-news` lists them)
  - 2026-12-13 EVE Online data breach exposes players’ real-world identities <https://malware.news/t/eve-online-data-breach-exposes-players-real-world-identities/128236>
  - 2026-12-12 Inside Server7th / Simple_C2: Uncovering an Exposed RAT, Infostealer, HVNC and Cryptocurrency Drainer Framework <https://malware.news/t/inside-server7th-simple-c2-uncovering-an-exposed-rat-infostealer-hvnc-and-cryptocurrency-drainer-framework/128235>
  - 2026-12-12 Global NemesIIS Pandemic Infects 532 Servers in 56 Countries <https://malware.news/t/global-nemesiis-pandemic-infects-532-servers-in-56-countries/128234>
  - 2026-12-12 Court of Appeals for the Ninth Circuit Lowers the Article III Hurdle for Certain Data-Breach Plaintiffs, but Defenses Remain <https://malware.news/t/court-of-appeals-for-the-ninth-circuit-lowers-the-article-iii-hurdle-for-certain-data-breach-plaintiffs-but-defenses-remain/128233>
  - 2026-12-12 Principal Financial Group’s Attack-Related Outage Has Blocked Customer Access for Nine Days <https://malware.news/t/principal-financial-group-s-attack-related-outage-has-blocked-customer-access-for-nine-days/128232>
  - 2026-12-12 The DGA of Eris <https://malware.news/t/the-dga-of-eris/128231>
  - 2026-12-12 “Kazu” arrested in Morocco over ManageMyHealth cyberattack <https://malware.news/t/kazu-arrested-in-morocco-over-managemyhealth-cyberattack/128230>
notes …N=1..3 reaches back to 2026-10-14 13:00 UTC; each topic summary carries the originating article link. | 2026-11-06 (S3): `feed ...latest.rss?page=N 30` for N=0..6 reaches back to 2026-10-29 12:35 UTC.

## msft-ti — Microsoft Threat Intelligence [standard/active, new, lookback 26 h, rss, rel B]
url https://www.microsoft.com/en-us/security/blog/topic/threat-intelligence/ · feed https://www.microsoft.com/en-us/security/blog/topic/threat-intelligence/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-12 Beyond patching: Protecting your business against AI-enabled attacks like ARTEX <https://www.microsoft.com/en-us/security/blog/2026/12/11/beyond-patching-protecting-your-business-against-ai-enabled-attacks-like-artex/> [covered? artex → 2026-10-30/vapor-panda-artex-agentic-campaign-foreign-ministries; artex → 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse]
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## securityaffairs — Security Affairs [standard/active, new, lookback 26 h, rss, rel C]
url https://securityaffairs.com/ · feed https://securityaffairs.com/feed
probe: new, 3 unseen in-window item(s)
  - 2026-12-13 Czech Interior Ministry shuts down systems after serious cyberattack <https://securityaffairs.com/205379/hacking/czech-interior-ministry-shuts-down-systems-after-serious-cyberattack.html>
  - 2026-12-12 Anthropic warns that AI research automation risks are becoming harder to assess <https://securityaffairs.com/205366/ai/anthropic-warns-that-ai-research-automation-risks-are-becoming-harder-to-assess.html>
  - 2026-12-12 Ryanair Wasn’t Alone: Wizz Air and Jet2 Confirm Data Breaches <https://securityaffairs.com/205338/data-breach/ryanair-wasnt-alone-wizz-air-and-jet2-confirm-data-breaches.html>
notes …y outlet; always pivot to the primary advisory it links. Status stays active. | 2026-11-02 intel run (S3): rss_url pinned to https://securityaffairs.com/feed; `?paged=N` pages back ten items per page.

## securityweek — SecurityWeek [standard/active, new, lookback 26 h, rss, rel B]
url https://www.securityweek.com/ · feed https://www.securityweek.com/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-12 AI-Assisted Hunting Pushes GitHub Bug Bounty Payouts Near $1 Million <https://www.securityweek.com/ai-assisted-hunting-pushes-github-bug-bounty-payouts-near-1-million/>
notes …d is now rss with that feed; WebFetch stays the fallback for article bodies extract cannot read. | 2026-11-11 run note: the feed is only 10 items deep; a 146 h lookback needs WebFetch of the homepage.

## socradar — SOCRadar (Threat Research Unit) [standard/active, new, lookback 26 h, bridge, rel C]
url https://socradar.io/blog/ · feed https://socradar.io/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-12 Global NemesIIS (CVE-2026-142748) Campaign: AI-Aided Operator Hits 532 IIS Servers in 56 Countries <https://socradar.io/blog/global-nemesiis-campaign-cve-2026-142748/> [covered? CVE-2026-142748 → 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net]
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## blick-ch — Blick [standard/active, new, lookback 26 h, rss, rel C]
url https://www.blick.ch/wirtschaft/ · feed https://www.blick.ch/schweiz/rss.xml
probe: new, 14 unseen in-window item(s)
  - 2026-12-12 Alice Weidel feiert Weihnachten mit Freiheitstrychlern <https://www.blick.ch/schweiz/zentralschweiz/schwyz/afd-chefin-weidel-lobt-freiheitstrychler-in-schwyz/b3l90c9>
  - 2026-12-12 Desaster ohne Ende in Uster <https://www.blick.ch/schweiz/zuerich/polizeiaffaere-in-uster-massive-kritik-am-stadtrat/j8nw4kk>
  - 2026-12-12 Ski-Weltmeister baut millionenteures Ferien-Resort im Wallis <https://www.blick.ch/schweiz/westschweiz/wallis/baubewilligung-da-daniel-albrecht-baut-feriensiedlung-in-fiesch/8phpp6l>
  - … 11 more: `python3 tools/plan_sweep.py <run-id> --items blick-ch`
notes …l returned the ten newest items with pubDate and link verbatim, so read the feed through WebFetch while the container is refused. Switch fetch_method to webfetch only if the 403 persists across fires.

## eaton-works — Eaton Works (eaton-works.com) [standard/candidate, rotation, lookback 29 h, bridge, rel B]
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

## striga-research — Striga research blog (striga.ai) [standard/candidate, rotation, lookback 29 h, bridge, rel B]
url https://www.striga.ai/research
notes …Added 2026-12-12T0356Z-intel: primary for the Apache httpd h2oodwink write-up (CVE-2026-137827) with a full exploit chain and timeline; reads with extract.

## trellix — Trellix Blogs [standard/active, rotation, lookback 26 h, webfetch, rel B]
url https://www.trellix.com/blogs/
notes …ate. | 2026-12-06 platform review: fetch_method bridge to webfetch. Direct reads time out from the container (2026-12-03, 2026-12-05) and extract reads the listing only through the reader, so every health sweep filed a needs-content-fix repair order for a known wall. WebFetch reads outside the container, the health check now reports the record as webfetch-only, and extract stays worth a try first.

## Active-threat press watch (run by the planner: Google News US edition, en, the window only)
English headlines naming the actors, campaigns, malware and tools the window's threat, incident and research entries carry most (searched: ARTEX, CyberAv3ngers, Coruna, DarkSword, Shahid Kaveh, PLUME CASTLE, FLASHHILL, COLDSTART, Cairn, Akira). Each is a candidate development on a covered story: drill a line only for what its entry lacks (a new victim or victim class, a new vector, CVE or capability, an authority statement or attribution), claim it first and pivot to the primary (the authority, the lab, the victim). A line that names a government or critical-infrastructure victim gets a ledger note with its disposition.
35 article(s) an earlier fire's agents already saw are left out.
2026-12-12 19:43Z | Windows Report | windowsreport.com | Microsoft warns of AI-powered ARTEX attacks that can survive patching of critical IIS vulnerabilities [covered? artex → 2026-10-30/vapor-panda-artex-agentic-campaign-foreign-ministries; artex → 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse]
2026-12-12 18:25Z | FourWeekMBA | fourweekmba.com | Lawmakers Flagged ARTEX as an ARTEX Actor Hit 81 US Servers [covered? artex → 2026-10-30/vapor-panda-artex-agentic-campaign-foreign-ministries; artex → 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse]
2026-12-12 16:44Z | CASRAI | casrai.org | NemesIIS hackers use ARTEX to target ASP.NET machine keys [covered? artex → 2026-10-30/vapor-panda-artex-agentic-campaign-foreign-ministries; artex → 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse]
2026-12-12 15:55Z | Howl.Link | t.co | ARTEX Framework Used to Search NemesIIS-Compromised Servers for ASP.NET Machine Keys [covered? artex → 2026-10-30/vapor-panda-artex-agentic-campaign-foreign-ministries; artex → 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse]
2026-12-12 15:05Z | remio | remio.ai | ARTEX NemesIIS Attacks Raise Post-Patch Risks [covered? artex → 2026-10-30/vapor-panda-artex-agentic-campaign-foreign-ministries; artex → 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse]
2026-12-12 11:22Z | MLQ.ai | mlq.ai | NemesIIS hackers use ARTEX AI to steal ASP.NET keys for post-patch RCE → https://mlq.ai/news/nemesiis-hackers-use-artex-ai-to-steal-aspnet-keys-for-post-patch-rce/ [covered? artex → 2026-10-30/vapor-panda-artex-agentic-campaign-foreign-ministries; artex → 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse]
2026-12-12 11:04Z | Brief IA | briefia.fr | NemesIIS: Attackers Seek Secrets with ARTEX AI → https://www.briefia.fr/article/nemesiis-des-attaquants-cherchent-des-secrets-avec-artex-ai [covered? artex → 2026-10-30/vapor-panda-artex-agentic-campaign-foreign-ministries; artex → 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse]
2026-12-12 10:38Z | www.tokenpost.com | tokenpost.com | Microsoft Says Attackers Used ARTEX to Exploit Critical IIS Flaw [covered? artex → 2026-10-30/vapor-panda-artex-agentic-campaign-foreign-ministries; artex → 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse]

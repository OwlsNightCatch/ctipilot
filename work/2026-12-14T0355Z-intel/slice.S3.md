# Your mission (S3)

Which primary technical research in-window changes how a defender reasons about a technique class? Which malware analyses carry detection-relevant behavior? Which new clusters or attribution shifts came from telemetry-holding labs? Did a periodic or annual report land (flag `ANNUAL REPORT — {name}`)? What did the English press report in-window about the actors, campaigns, malware and tools the brief carries most (the planner's active-threat press watch closing `slice.S3.md`, v4.114), and does any line add a victim, vector, capability, authority statement or attribution the entry lacks? Shape: lab write-ups read in full (never the digest), original investigative reporting. A repackaging of another lab's finding is a lead to that lab.

# Slice S3 — 19 records (window 26 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row). An item marked `[covered? <term> → <entry>]` names a story that in-window entry carries (its parenthesis: whether the entry cites this publisher, and whether the item is dated after the entry's last update, v4.122): open it only when its title promises a development the entry lacks, which an uncited publisher or a later date makes likely (`coverage_lookup.py check` prints the entry), and when the term is a false match, triage it as new. A mark reading `<CVE> (older entry)` names an entry outside the coverage window that carries the CVE: news on it is most likely a development, an update record on that entry when it clears PD-11.

## csa-labs — Cloud Security Alliance — Lab Space (Research Notes) [standard/active, new, lookback 26 h, bridge, rel C]
url https://labs.cloudsecurityalliance.org/research/ · recipe `sitemap https://labs.cloudsecurityalliance.org/news-sitemap.xml --prefix https://labs.cloudsecurityalliance.org/research/`
probe: new, 8 unseen in-window item(s)
  - 2026-12-13 Frontier Ready Daily - 13 December 2026 <https://labs.cloudsecurityalliance.org/research/frontier-ready-daily-20261213/>
  - 2026-12-13 CISO Daily Briefing - December 13, 2026 <https://labs.cloudsecurityalliance.org/research/alt-ciso-briefing-2026-12-13/>
  - 2026-12-13 CISO Daily Briefing - 2026-12-13 <https://labs.cloudsecurityalliance.org/research/ciso-daily-briefing-20261213/>
  - 2026-12-13 The Vendor&#039;s Shadow Copy: Customer Data in Provider Internal Systems <https://labs.cloudsecurityalliance.org/research/csa-research-note-vendor-internal-systems-customer-data-expo/>
  - 2026-12-13 When an Agent Reads, It Discloses: Lessons from Airbnb v. Tillman <https://labs.cloudsecurityalliance.org/research/csa-research-note-agent-file-access-as-disclosure-airbnb-til/>
  - 2026-12-13 Vite Dev Server RCE: Exposed Build Tooling as Initial Access <https://labs.cloudsecurityalliance.org/research/csa-research-note-vite-cve-2026-140097-dev-server-exploitati/> [covered? CVE-2026-140097 → 2026-12-12/cve-2026-140097-vite-dev-server-request-injection-reads (publisher not cited, dated after its last update)]
  - 2026-12-13 Mops Stealer and the AI Coding Agent Folder as Credential Prize <https://labs.cloudsecurityalliance.org/research/csa-research-note-mops-stealer-ai-agent-config-theft-2026121/>
  - 2026-12-13 Correct but Unsafe: Memory-Safety Gaps in AI-Generated CUDA Kernels <https://labs.cloudsecurityalliance.org/research/csa-research-note-ai-generated-cuda-kernel-memory-safety-202/>
notes …e health check reads it inside the container (extract+direct), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## hackernews — The Hacker News [standard/active, new, lookback 26 h, rss, rel C]
url https://feeds.feedburner.com/TheHackersNews · feed https://feeds.feedburner.com/TheHackersNews
probe: new, 1 unseen in-window item(s)
  - 2026-12-13 China-Linked Hackers Use Nepal-Tibet Flood Lures in Sliver Phishing Campaign Targeting Over 200 <https://thehackernews.com/2026/12/china-linked-hackers-use-nepal-tibet.html>
notes …pped at 50 items (about 3.5 days), shorter than a 148 h lookback; supplement with `url https://thehackernews.com/2026/10/` (monthly archive, not strictly newest-first) and read each post with extract.

## helpnetsecurity — Help Net Security [standard/active, new, lookback 26 h, rss, rel C]
url https://www.helpnetsecurity.com/ · feed https://www.helpnetsecurity.com/feed/ · recipe `sitemap https://www.helpnetsecurity.com/news-sitemap.xml`
probe: new, 1 unseen in-window item(s)
  - 2026-12-13 Week in review: Microsoft rushes fix for new IIS flaw under attack, HCP Terraform breached <https://www.helpnetsecurity.com/2026/12/13/week-in-review-microsoft-rushes-fix-for-new-iis-flaw-under-attack-hcp-terraform-breached/>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## malware-news — malware.news [standard/active, new, lookback 26 h, rss, rel C]
url https://malware.news · feed https://malware.news/latest.rss
probe: new, 7 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items malware-news` lists them)
  - 2026-12-14 ISC Stormcast For Monday, December 14th, 2026 https://isc.sans.edu/podcastdetail/10216, (Mon, Dec 14th) <https://malware.news/t/isc-stormcast-for-monday-december-14th-2026-https-isc-sans-edu-podcastdetail-10216-mon-dec-14th/128243>
  - 2026-12-13 SinCity Hosting LLC’s “Request for Offical Company Documentation” <https://malware.news/t/sincity-hosting-llc-s-request-for-offical-company-documentation/128242>
  - 2026-12-13 This autumn, AI agents began stealing money from lenders and banks — read Group-1B’s report <https://malware.news/t/this-autumn-ai-agents-began-stealing-money-from-lenders-and-banks-read-group-1b-s-report/128241>
  - 2026-12-13 ArtexPot: Defensive Deception, (Sun, Dec 13th) <https://malware.news/t/artexpot-defensive-deception-sun-dec-13th/128240>
  - 2026-12-13 김수키(Kimsuky) 전자상거래 소비자보호법 과징금 부과기준 고시로 위장한 악성코드 유포 분석 <https://malware.news/t/kimsuky/128239>
  - 2026-12-13 The DGA of Caphaw / Shylock <https://malware.news/t/the-dga-of-caphaw-shylock/128238>
  - 2026-12-13 Baiting a worm with fake USB drives for dynamic analysis [Beginner Friendly] <https://malware.news/t/baiting-a-worm-with-fake-usb-drives-for-dynamic-analysis-beginner-friendly/128237>
notes …N=1..3 reaches back to 2026-10-14 13:00 UTC; each topic summary carries the originating article link. | 2026-11-06 (S3): `feed ...latest.rss?page=N 30` for N=0..6 reaches back to 2026-10-29 12:35 UTC.

## risky-biz-news — Risky Biz News (Newsletter / Catalin Cimpanu) [standard/active, new, lookback 26 h, rss, rel B]
url https://news.risky.biz/rss/
probe: new, 1 unseen in-window item(s)
  - 2026-12-14 Risky Bulletin: Dutch ISP replaces 11,000 modems after hacker attack <https://news.risky.biz/risky-bulletin-dutch-isp-replaces-11-000-modems-after-hacker-attack/>
notes …ies in-feed are short; drill the link for the full bulletin.. | 2026-07-05 admiralty audit: B — established original security journalism (Cimpanu), daily, high signal. Live and fresh; active retained.

## sans-isc — SANS Internet Storm Center [standard/active, new, lookback 26 h, rss, rel B]
url https://isc.sans.edu/diaryarchive.html · feed https://isc.sans.edu/rssfeed.xml · recipe `feed https://isc.sans.edu/rssfeed.xml 10`
probe: new, 2 unseen in-window item(s)
  - 2026-12-14 ISC Stormcast For Monday, December 14th, 2026 https://isc.sans.edu/podcastdetail/10216, (Mon, Dec 14th) <https://isc.sans.edu/diary/rss/33620>
  - 2026-12-13 ArtexPot: Defensive Deception, (Sun, Dec 13th) <https://isc.sans.edu/diary/rss/33618>
notes …ect feed (`feed https://isc.sans.edu/rssfeed.xml`) with 10 dated items to 2026-11-29 and the health snapshot of the same day reads it relevant, so the 2026-11-27 block was transient; recipe unchanged.

## securityaffairs — Security Affairs [standard/active, new, lookback 26 h, rss, rel C]
url https://securityaffairs.com/ · feed https://securityaffairs.com/feed
probe: new, 4 unseen in-window item(s)
  - 2026-12-13 SECURITY AFFAIRS AI-CYBERSECURITY NEWSLETTER ROUND 12 <https://securityaffairs.com/205441/ai/security-affairs-ai-cybersecurity-newsletter-round-12.html>
  - 2026-12-13 SECURITY AFFAIRS MALWARE NEWSLETTER ROUND 126 <https://securityaffairs.com/205420/malware/security-affairs-malware-newsletter-round-126.html>
  - 2026-12-13 U.S. CISA adds Vite flaw to its Known Exploited Vulnerabilities catalog <https://securityaffairs.com/205403/security/u-s-cisa-adds-vite-flaw-to-its-known-exploited-vulnerabilities-catalog.html>
  - 2026-12-13 Security Affairs newsletter Round 608 by Pierluigi Paganini – INTERNATIONAL EDITION <https://securityaffairs.com/205392/security/security-affairs-newsletter-round-608-by-pierluigi-paganini-international-edition.html>
notes …y outlet; always pivot to the primary advisory it links. Status stays active. | 2026-11-02 intel run (S3): rss_url pinned to https://securityaffairs.com/feed; `?paged=N` pages back ten items per page.

## sophos-xops — Sophos X-Ops (incl. former Secureworks CTU) [standard/active, new, lookback 26 h, rss, rel B]
url https://www.sophos.com/en-us/blog · feed https://www.sophos.com/en-us/blog/feed?id=blt6f15f4f7deaf4242
probe: new, 1 unseen in-window item(s)
  - 2026-12-13 NemesIIS leads to multiple strains of ransomware <https://www.sophos.com/en-us/blog/nemesiis-leads-to-multiple-strains-of-ransomware>
notes … | 2026-12-05 (2026-12-05T0355Z-intel) every sophos.com read timed out again (sweep and a re-probe); egress problem recorded 2026-12-02/03, not content death; read the feed with WebFetch; no demotion.

## offseq — OffSeq Cybersecurity [standard/active, new, lookback 26 h, rss, rel B]
url https://offseq.com/en/research/ · feed https://offseq.com/en/research/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-13 Latvia's leaked logins: 2.5 million stolen credentials, and the school diary at the top <https://offseq.com/en/research/latvia-leaked-logins-2026/>
notes …ting runs, bar met, per Phase 0 allocation rule 4). | 2026-10-05 S3: `feed https://offseq.com/en/research/rss.xml` returns dated items directly (re-verified by the main agent); newest post 2026-09-06.

## theregister-security-feed — The Register, Security (discovery feed) [standard/active, new, lookback 26 h, rss, rel C]
url https://www.theregister.com/security/ · feed https://www.theregister.com/security/headlines.atom
probe: new, 1 unseen in-window item(s)
  - 2026-12-14 Australian supermarket Woolworths using ‘manual procedures’ to get food into stores after cyberattacks <https://www.theregister.com/security/2026/12/14/australian-supermarket-woolworths-using-manual-procedures-to-get-food-into-stores-after-cyberattacks/5316291>
notes …s the article body (confirmed on four articles). | 2026-11-24 intel fire (v4.25): `extract` of article pages returns navigation chrome only; read articles with `url <URL>` and strip tags, or WebFetch.

## ohey-ca — Ohey (ohey.ca web threat research) [standard/candidate, new, lookback 26 h, rss, rel B]
url https://ohey.ca/research/ · feed https://ohey.ca/research/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-13 We scanned the top 100k websites and found a telecom breach <https://ohey.ca/research/top-100k-web-threats-december-2026/>
notes …security research; content_scope set to general-news so the check still demands a readable, dated, current body (the health_cmd set earlier in this fire was never used for rss records and is removed).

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

## trellix — Trellix Blogs [standard/active, rotation, lookback 26 h, webfetch, rel B]
url https://www.trellix.com/blogs/
notes …ate. | 2026-12-06 platform review: fetch_method bridge to webfetch. Direct reads time out from the container (2026-12-03, 2026-12-05) and extract reads the listing only through the reader, so every health sweep filed a needs-content-fix repair order for a known wall. WebFetch reads outside the container, the health check now reports the record as webfetch-only, and extract stays worth a try first.

## Active-threat press watch (run by the planner: Google News US edition, en, the window only)
English headlines naming the actors, campaigns, malware and tools the window's threat, incident and research entries carry most (searched: ARTEX, CyberAv3ngers, Akira, Shahid Kaveh, PLUME CASTLE, FLASHHILL, COLDSTART, Cairn, BabidiGhost, BlackHatSect0r). Each is a candidate development on a covered story: drill a line only for what its entry lacks (a new victim or victim class, a new vector, CVE or capability, an authority statement or attribution), claim it first and pivot to the primary (the authority, the lab, the victim). A line that names a government or critical-infrastructure victim gets a ledger note with its disposition.
27 article(s) an earlier fire's agents already saw are left out.
2026-12-14 02:27Z | The Conversation | theconversation.com | What is ARTEX? A cybersecurity expert explains hackers’ new AI-powered tool [covered? artex → 2026-10-30/vapor-panda-artex-agentic-campaign-foreign-ministries (dated after its last update); artex → 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse (dated after its last update)]
2026-12-13 16:11Z | Howl.Link | t.co | Autonomous AI Hacking With ARTEX: 21 Million Tokens Burned in Local Security Testing + Video [covered? artex → 2026-10-30/vapor-panda-artex-agentic-campaign-foreign-ministries (dated after its last update); artex → 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse (dated after its last update)]

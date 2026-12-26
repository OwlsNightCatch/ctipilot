# Your mission (S3)

Which primary technical research in-window changes how a defender reasons about a technique class? Which malware analyses carry detection-relevant behavior? Which new clusters or attribution shifts came from telemetry-holding labs? Did a periodic or annual report land (flag `ANNUAL REPORT — {name}`)? What did the English press report in-window about the names in the organization's threat model (the threat watch closing `slice.S3.md`, where a date beside a name is its lookback), and does any line add a victim, vector, capability, authority statement or attribution the entry lacks? Shape: lab write-ups read in full (never the digest), original investigative reporting. A repackaging of another lab's finding is a lead to that lab.

# Slice S3 — 20 records (window 26 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row). An item marked `[covered? <term> → <entry>]` names a story that in-window entry carries (its parenthesis: whether the entry cites this publisher, and whether the item is dated after the entry's last update, v4.122): open it only when its title promises a development the entry lacks, which an uncited publisher or a later date makes likely (`coverage_lookup.py check` prints the entry), and when the term is a false match, triage it as new. A mark reading `<CVE> (older entry)` names an entry outside the coverage window that carries the CVE: news on it is most likely a development, an update record on that entry when it clears PD-11.

## csa-labs — Cloud Security Alliance — Lab Space (Research Notes) [standard/active, new, lookback 26 h, bridge, rel C]
url https://labs.cloudsecurityalliance.org/research/ · recipe `sitemap https://labs.cloudsecurityalliance.org/news-sitemap.xml --prefix https://labs.cloudsecurityalliance.org/research/`
probe: new, 7 unseen in-window item(s)
  - 2026-12-25 Frontier Ready Daily - 25 December 2026 <https://labs.cloudsecurityalliance.org/research/frontier-ready-daily-20261225/>
  - 2026-12-25 CISO Daily Briefing - December 25, 2026 <https://labs.cloudsecurityalliance.org/research/alt-ciso-briefing-2026-12-25/>
  - 2026-12-25 CISO Daily Briefing - December 25, 2026 <https://labs.cloudsecurityalliance.org/research/ciso-daily-briefing-20261225/>
  - 2026-12-25 Collapsed Attribution: Shared Agentic Tooling and Its Downstream Consequences <https://labs.cloudsecurityalliance.org/research/csa-research-note-agentic-tooling-attribution-collapse-20261/>
  - 2026-12-25 Voluntary Brakes on AI R&amp;D: The Verification Gap <https://labs.cloudsecurityalliance.org/research/csa-research-note-frontier-lab-ai-rd-brakes-verification-202/>
  - 2026-12-25 Trellix HX Zero-Days: When the Security Console Becomes the Breach Path <https://labs.cloudsecurityalliance.org/research/csa-research-note-trellix-hx-console-zero-day-exploitation-2/> [covered? trellix → 2026-12-16/trellix-hx-console-10-0-5-three-unauthenticated-critical (publisher not cited, dated after its last update)]
  - 2026-12-25 Agent-Driven Download-Site Hijacking: Censys Recovers an AI Operator&#039;s Task Logs <https://labs.cloudsecurityalliance.org/research/csa-research-note-ai-agent-download-site-hijack-20261225-csa/>
notes …e health check reads it inside the container (extract+direct), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## hackernews — The Hacker News [standard/active, new, lookback 26 h, rss, rel C]
url https://feeds.feedburner.com/TheHackersNews · feed https://feeds.feedburner.com/TheHackersNews
probe: new, 9 unseen in-window item(s)
  - 2026-12-26 INTERPOL-Led Cyber Fraud Operation Seizes $142 Million, Identifies 5,760 Suspects <https://thehackernews.com/2026/12/interpol-led-cyber-fraud-operation.html>
  - 2026-12-25 Attacker Abuses University’s Firewall in WordPress Campaign That Scanned Over 351,000 Sites <https://thehackernews.com/2026/12/attacker-abuses-universitys-firewall-in.html>
  - 2026-12-25 Hackers Exploit Coinbase Deposit Processing Bug to Steal Corporate Funds <https://thehackernews.com/2026/12/hackers-exploit-coinbase-deposit.html>
  - 2026-12-25 Adminer Fixes Critical Pre-Auth RCE Flaw, But Official Docker Image Still Ships Vulnerable Version <https://thehackernews.com/2026/12/adminer-fixes-critical-pre-auth-rce.html>
  - 2026-12-25 Lazarus Deploys Rewritten BLINDINGCAN With Tools to Decrypt Chrome and Edge Passwords <https://thehackernews.com/2026/12/lazarus-deploys-rewritten-blindingcan.html>
  - 2026-12-25 Researcher Finds 3 wolfSSL Client Certificate Bypasses, All Patched With No CVEs to Track <https://thehackernews.com/2026/12/researcher-finds-3-wolfssl-client.html>
  - 2026-12-25 iOS Certificate Flaw Could Let Nearby Attackers Force iPhones to Open AirDrop PDFs Without a Tap <https://thehackernews.com/2026/12/researchers-exploit-ios-certificate.html>
  - 2026-12-25 Leaked Adoptium Key Used to Sign Temurin 17 Marketplace Listing with Altered Download URL <https://thehackernews.com/2026/12/leaked-adoptium-key-used-to-sign.html>
  - 2026-12-25 Google Uncovers Linux Backdoor Hidden in Anacron Package Shipped with Ubuntu and Debian <https://thehackernews.com/2026/12/google-uncovers-linux-backdoor-hidden.html> [covered? ubuntu → 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root (publisher not cited, dated after its last update); ubuntu → 2026-12-25/cve-2026-159651-backdoor-in-debian-anacron-since-december (publisher not cited, dated after its last update)]
notes …pped at 50 items (about 3.5 days), shorter than a 148 h lookback; supplement with `url https://thehackernews.com/2026/10/` (monthly archive, not strictly newest-first) and read each post with extract.

## malware-news — malware.news [standard/active, new, lookback 26 h, rss, rel C]
url https://malware.news · feed https://malware.news/latest.rss
probe: new, 22 unseen in-window item(s), 8 triaged and dropped by an earlier fire (`--items malware-news` lists them) · the feed reaches back only to 2026-12-25T03:25Z: read the listing for what the source published between the lookback start and then
  - 2026-12-26 Incransom Strikes V&A Inc. in Ransomware Attack <https://malware.news/t/incransom-strikes-v-a-inc-in-ransomware-attack/128690>
  - 2026-12-26 Qilin Ransomware Targets Aluminum Blanking Company <https://malware.news/t/qilin-ransomware-targets-aluminum-blanking-company/128689>
  - 2026-12-26 Qilin Strikes Avantia Labs in Ransomware Attack <https://malware.news/t/qilin-strikes-avantia-labs-in-ransomware-attack/128688>
  - 2026-12-26 Qilin Ransomware Compromises GSK InTek Co., Ltd <https://malware.news/t/qilin-ransomware-compromises-gsk-intek-co-ltd/128687>
  - 2026-12-26 Ammit Ransomware Targets Ventura Securities Limited <https://malware.news/t/ammit-ransomware-targets-ventura-securities-limited/128686>
  - 2026-12-26 Rhysida Targets Krypton Chemists in Ransomware Attack <https://malware.news/t/rhysida-targets-krypton-chemists-in-ransomware-attack/128685>
  - 2026-12-26 N0n Ransomware Targets Publicis Groupe <https://malware.news/t/n0n-ransomware-targets-publicis-groupe/128684>
  - 2026-12-26 TheGentlemen Ransomware Attack on Lumos Nigeria <https://malware.news/t/thegentlemen-ransomware-attack-on-lumos-nigeria/128683>
  - 2026-12-26 Incransom Strikes Greenfield Industries <https://malware.news/t/incransom-strikes-greenfield-industries/128682>
  - 2026-12-26 Rhysida Ransomware Attack Targets Ventec Life Systems <https://malware.news/t/rhysida-ransomware-attack-targets-ventec-life-systems/128681>
  - 2026-12-26 TheGentlemen Ransomware Attack on Secure America, Inc <https://malware.news/t/thegentlemen-ransomware-attack-on-secure-america-inc/128680>
  - 2026-12-26 TheGentlemen Ransomware Group Targets Calbee America in Cyber Attack <https://malware.news/t/thegentlemen-ransomware-group-targets-calbee-america-in-cyber-attack/128679>
  - … 10 more: `python3 tools/plan_sweep.py <run-id> --items malware-news`
notes …atest.rss caps at 30 items and /c/news.rss fails; `?page=1..9` on latest.rss reaches back about a week (to 2026-10-02). | 2026-10-19 intel run S3: `feed https://malware.news/latest.rss?page=N 30` for N=1..3 reaches back to 2026-10-14 13:00 UTC; each topic summary carries the originating article link. | 2026-11-06 (S3): `feed ...latest.rss?page=N 30` for N=0..6 reaches back to 2026-10-29 12:35 UTC.

## sans-isc — SANS Internet Storm Center [standard/active, new, lookback 26 h, rss, rel B]
url https://isc.sans.edu/diaryarchive.html · feed https://isc.sans.edu/rssfeed.xml · recipe `feed https://isc.sans.edu/rssfeed.xml 10`
probe: new, 1 unseen in-window item(s)
  - 2026-12-25 Wireshark's Distribution Feature, (Fri, Dec 25th) <https://isc.sans.edu/diary/rss/33654>
notes …26-11-27 block was transient; recipe unchanged. | 2026-12-14 2026-12-14 (S3): extract of isc.sans.edu diary pages returns an Access Restricted block page from this container; WebFetch reads the diary.

## securityaffairs — Security Affairs [standard/active, new, lookback 26 h, rss, rel C]
url https://securityaffairs.com/ · feed https://securityaffairs.com/feed
probe: new, 4 unseen in-window item(s)
  - 2026-12-25 Attackers Exploit Coinbase Software Flaw to Steal $85 million <https://securityaffairs.com/206468/cyber-crime/attackers-exploit-coinbase-software-flaw-to-steal-85-million.html>
  - 2026-12-25 From the Russian Business Network to Modern Cybercrime Empires <https://securityaffairs.com/206387/cyber-crime/from-the-russian-business-network-to-modern-cybercrime-empires.html>
  - 2026-12-25 Nexi Confirms Data Breach Involving Payment Card Details and Some CVVs <https://securityaffairs.com/206405/data-breach/nexi-confirms-data-breach-involving-payment-card-details-and-some-cvvs.html>
  - 2026-12-25 PaperCut Warns of Exploit Chains Targeting Internet-Exposed Servers <https://securityaffairs.com/206388/security/papercut-warns-of-exploit-chains-targeting-internet-exposed-servers.html> [covered? papercut → 2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing (publisher not cited, dated after its last update)]
notes …y outlet; always pivot to the primary advisory it links. Status stays active. | 2026-11-02 intel run (S3): rss_url pinned to https://securityaffairs.com/feed; `?paged=N` pages back ten items per page.

## securityweek — SecurityWeek [standard/active, new, lookback 26 h, rss, rel B]
url https://www.securityweek.com/ · feed https://www.securityweek.com/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-25 In Other News: RSA Quantum Research, Polish Energy Firms Hacked, Unpatched Windows SMB Flaw <https://www.securityweek.com/in-other-news-rsa-quantum-research-polish-energy-firms-hacked-unpatched-windows-smb-flaw/> [covered? quantum → 2026-12-21/quantum-catdv-server-cve-2026-156441-zero-day-exploited (publisher not cited, dated after its last update)]
notes …d is now rss with that feed; WebFetch stays the fallback for article bodies extract cannot read. | 2026-11-11 run note: the feed is only 10 items deep; a 146 h lookback needs WebFetch of the homepage.

## socradar — SOCRadar (Threat Research Unit) [standard/active, new, lookback 26 h, bridge, rel C]
url https://socradar.io/blog/ · feed https://socradar.io/feed/
probe: new, 2 unseen in-window item(s)
  - 2026-12-25 PaperCut NG/MF Zero-Days Hit by AI-Generated Attacks <https://socradar.io/blog/papercut-ng-mf-ai-generated-attacks-zero-day/> [covered? papercut ng → 2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing (publisher not cited, dated after its last update)]
  - 2026-12-25 Top 10 AI Agents for Cybersecurity Operations <https://socradar.io/blog/top-ai-agents-cybersecurity-operations/>
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## stepsecurity-blog — StepSecurity [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.stepsecurity.io/blog · feed https://www.stepsecurity.io/blog/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-25 Proxmox VE CVE-2026-157312: Console Flaw Lets Container Users Run Commands as Root on the Host <https://www.stepsecurity.io/blog/proxmox-cve-2026-157312-spiceterm-console-root> [covered? CVE-2026-157312 → 2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw (publisher not cited, dated after its last update); proxmox ve → 2026-12-24/cve-2026-137688-qemu-vhost-net-use-after-free-lets-guest (publisher not cited, dated after its last update)]
notes …st 2026-10-28); use it instead of the dateless Webflow listing. | 2026-11-23 run (2026-11-23T0355Z-intel): feed pubDates are batch timestamps; judge an item date from the extracted page, not the feed.

## blick-ch — Blick [standard/active, new, lookback 26 h, rss, rel C]
url https://www.blick.ch/wirtschaft/ · feed https://www.blick.ch/schweiz/rss.xml
probe: new, 11 unseen in-window item(s)
  - 2026-12-25 «Ich bin ganz sicher nicht der Töff-Raser!» <https://www.blick.ch/schweiz/mittelland/aargau/behoerden-prangern-falschen-toeff-fahrer-wegen-raserdelikt-an/2b2rs0v>
  - 2026-12-25 Töff-Fahrer kracht in Auto und stirbt <https://www.blick.ch/schweiz/westschweiz/genf/kanton-genf-toeff-prallt-gegen-abbiegendes-auto-fahrer-tot/15yjwvy>
  - 2026-12-25 Unsere Nachbarn versinken im Schnee – bei uns ist es bis 22 Grad warm <https://www.blick.ch/schweiz/ein-meter-neuschnee-schneechaos-und-lawinengefahr-in-tirol/c5cqyl0>
  - … 8 more: `python3 tools/plan_sweep.py <run-id> --items blick-ch`
notes …l returned the ten newest items with pubDate and link verbatim, so read the feed through WebFetch while the container is refused. Switch fetch_method to webfetch only if the 403 persists across fires.

## nau-ch — nau.ch (Keystone-SDA relay, carries cantonal communiqués verbatim) [standard/active, new, lookback 26 h, bridge, rel C]
url https://www.nau.ch/ · recipe `sitemap https://www.nau.ch/news/digital --prefix https://www.nau.ch/news/digital/`
probe: new, 3 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  Windows-11-Update bringt Herausforderungen für PC-Nutzer <https://www.nau.ch/news/digital/windows-11-update-das-mussen-pc-nutzer-wissen-67219356>
  -  DAZN – Steht der Sportstreamingdienst vor dem Verkauf? <https://www.nau.ch/news/digital/dazn-steht-der-sportstreamingdienst-vor-dem-verkauf-67219313>
  -  Wrapped – Wie Spotify unsere Hörgewohnheiten nutzt <https://www.nau.ch/news/digital/wrapped-wie-spotify-unsere-horgewohnheiten-nutzt-67219305>
notes …ine carries a security word. | 2026-12-12 (2026-12-12T0356Z-intel): promoted candidate to active, cited by published entries from 3 distinct runs (latest 2026-12-12T0356Z-intel; sources.promotion_due)

## kaspersky-securelist — Kaspersky Securelist (GReAT) [standard/active, rotation, lookback 49 h, webfetch, rel B, health webfetch-only: read it with `WebFetch`]
url https://securelist.com/ · feed https://securelist.com/feed/
probe: failed — feed unreadable: direct=(Connection reset by peer), the reader was not tried (--no-jina)
  the host refuses or stalls this container: read the listing with `WebFetch` (the record's fetch method, outbound-links template), and each post with `extract` first
notes …k, a single post needed WebFetch. | 2026-11-23 run (2026-11-23T0355Z-intel): surfaced Operation ShadowCloud (GitDoor, GraphDoor; published as an entry) from the 168 h lookback; the AuditTeam/OpsAgent post of 2026-11-18 was read and dropped as outside the constituency. | 2026-12-25 2026-12-25 platform review: connection reset to the container. WebFetch reads https://securelist.com/feed/ with dates.

## kela-cyber — KELA Cybercrime Threat Intelligence [standard/active, rotation, lookback 49 h, bridge, rel B]
url https://www.kelacyber.com/blog/ · recipe `extract https://www.kelacyber.com/blog/`
notes …ummariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled. | 2026-12-12 2026-12-12 intel run: the sitemap health_cmd now answers HTTP 404 (the academy sitemap path was removed); health_cmd is now the extract of the dated blog listing https://www.kelacyber.com/blog/, which reads with trafilatura-direct and lists each post with its date.

## lava-security — Lava Security (lava.security) [standard/candidate, rotation, lookback 49 h, bridge, rel B]
url https://lava.security/blog
notes …Added 2026-12-18T0355Z-intel: first-hand honeypot account of FortiWeb CVE-2026-142383 exploitation and post-exploitation (2026-12-16). No feed found; extract of the blog listing prints post dates and titles, article pages read cleanly with extract. Low cadence (four posts in December).

## mozilla-ca-compliance-bugzilla — Mozilla CA Certificate Compliance (Bugzilla) [standard/candidate, rotation, lookback 49 h, bridge, rel A]
url https://bugzilla.mozilla.org/rest/bug?product=CA%20Program&component=CA%20Certificate%20Compliance&order=changeddate%20DESC&limit=10&include_fields=id,summary,last_change_time,status
notes …A incident titles) with no security vocabulary the health check recognises; the recipe itself reads (it fed the eMudhra update). Not a dead source. | 2026-11-13 (2026-11-13T0256Z-intel): content_scope general-news: the REST rows are CA incident titles (PKI vocabulary, not the generic security terms the relevance floor counts); the recipe reads dated rows, relevance is judged by the research sweep.

## nomios-uk-cdoc — Nomios UK Cyber Defence Operations Centre (nomios.co.uk) [standard/candidate, rotation, lookback 49 h, bridge, rel B]
url https://www.nomios.co.uk/news-blog/ivanti-itsm-incident-nomios-soc-findings-guidance/
notes …Added 2026-12-22T0355Z-intel: partner SOC with first-hand sign-in telemetry on the Ivanti ITSM credential incident, published within a day with hunting guidance; no feed found, page reads with extract.

## spycloud-labs — SpyCloud Labs (spycloud.com blog) [standard/candidate, rotation, lookback 49 h, bridge, rel B]
url https://spycloud.com/blog/
notes …sis of exposed ARTEX operator servers (the only technical record of the US Agriculture Department intrusion chain). No feed: the listing page reads with extract (about 67 kB, items without dates), so drill each post and take its date from the post. Fits infostealer, stolen-token and AI-driven intrusion research. | 2026-12-10 fetch_method bridge: read with fetch_source.py extract on the listing URL

## striga-research — Striga research blog (striga.ai) [standard/candidate, rotation, lookback 49 h, bridge, rel B]
url https://www.striga.ai/research
notes …Added 2026-12-12T0356Z-intel: primary for the Apache httpd h2oodwink write-up (CVE-2026-137827) with a full exploit chain and timeline; reads with extract.

## ahnlab-asec — AhnLab ASEC [standard/active, rotation, lookback 26 h, webfetch, rel B, health webfetch-only: read it with `WebFetch`]
url https://asec.ahnlab.com/en/ · feed https://asec.ahnlab.com/en/feed/
probe: failed — feed unreadable: direct=(upstream HTTP 403), the reader was not tried (--no-jina)
  the host refuses or stalls this container: read the listing with `WebFetch` (the record's fetch method, outbound-links template), and each post with `extract` first
notes …back for a page that comes back walled. | 2026-12-03 (platform review, v4.64): fetch_method bridge, not rss: the feed reads only through the reader, while extract reads the listing and the posts directly. | 2026-12-25 2026-12-25 platform review: HTTP 403 to the container on page, feed and sitemap, reader out of credit. WebFetch reads https://asec.ahnlab.com/en/feed/ with dates (newest 2026-12-22).

## blackfield-ch — Blackfield (Swiss security research blog) [standard/candidate, rotation, lookback 26 h, bridge, rel B]
url https://blackfield.ch/blog/ · feed https://blackfield.ch/feed.xml
probe: stale-feed — 2026-10-21
notes …on relaying and Windows internals; its 2026-10-21 post is the independent SMB half of the NTLM signing-bypass finding published as an entry, the listing https://blackfield.ch/blog/ reads with `extract` and the feed https://blackfield.ch/feed.xml parses on the direct transport (one dated item so far, too short for the health check, so the listing is the probed route). Low cadence (one post so far).

## eaton-works — Eaton Works (eaton-works.com) [standard/candidate, rotation, lookback 26 h, bridge, rel B]
url https://eaton-works.com
notes …Added 2026-12-12T0356Z-intel: primary for the God Mode at the Border immigration-systems disclosure. The homepage extract lists posts without hrefs; `fetch_source.py url --grep '<slug>' https://eaton-works.com/` returns the post path.

## Active-threat press watch (run by the planner: Google News, US edition)
Headlines naming threats and upcoming events from the organization's threat model (searched: ranked: ARTEX, PHP2Shell from 12-19, Akira, ShinyHunters from 12-19, CyberAv3ngers; new or rising: Ven0m from 12-22, m00nservice from 12-19, Sandworm from 12-19; home, rotating: The Gentlemen from 12-19, Nightmare Eclipse from 12-19). A name with a date was not searched by the last fire: its headlines reach back to that day, which is its lookback. Each line is a candidate development on a covered story: drill it only for what its entry lacks (a new victim or victim class, a new vector, CVE or capability, an authority statement or attribution), claim it first and pivot to the primary (the authority, the lab, the victim). A line that names a government or critical-infrastructure victim gets a ledger note with its disposition.
25 article(s) an earlier fire's agents already saw are left out.
2026-12-25 19:40Z | cedarnews.net | cedarnews.net | Orlando Health Says It Is Still Containing Artex Cyberattack → https://cedarnews.net/newstasks/1342202/orlando-health-it-says-still-containing-artex/
2026-12-25 19:35Z | Daily Ridge | dailyridge.com | Orlando Health Says It Is Still Containing Artex Cyberattack; All Florida ERs, Including Lakeland, Remain Open → https://dailyridge.com/2026/12/25/orlando-health-cyberattack-lakeland-ers-open/
2026-12-25 15:48Z | Forbes | forbes.com | CIOs Must Be On High Alert About ARTEX And AI-Powered Hacking → https://www.forbes.com/sites/davidchou/2026/12/25/cios-must-be-on-high-alert-about-artex-and-ai-powered-hacking/
2026-12-25 10:48Z | SOCRadar | socradar.io | The Gentlemen Ransomware Group: Victims, Leak Site, TTPs & IOCs
2026-12-24 17:30Z | Dark Reading | darkreading.com | Alleged ShinyHunters Members & BreachForums Founders Indicted
2026-12-24 05:59Z | BigGo Finance | finance.biggo.com | Dutch Prosecutors: ShinyHunters Suspect Offered Payment to Kill Google Researcher, Ex-Group Member
2026-12-23 15:08Z | HotHardware | hothardware.com | ShinyHunters Suspect Accused Of Plotting To Kill Ex-Google Analyst
2026-12-22 05:00Z | cyfirma | cyfirma.com | The Gentlemen Ransomware: Tactics and Defense
Beyond the newest 3 per name: ARTEX 8 more, ShinyHunters 39 more. Run `news-search` on one of them only when its lines above show a live development.

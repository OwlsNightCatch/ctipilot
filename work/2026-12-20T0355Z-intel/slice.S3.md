# Your mission (S3)

Which primary technical research in-window changes how a defender reasons about a technique class? Which malware analyses carry detection-relevant behavior? Which new clusters or attribution shifts came from telemetry-holding labs? Did a periodic or annual report land (flag `ANNUAL REPORT — {name}`)? What did the English press report in-window about the actors, campaigns, malware and tools the brief carries most (the planner's active-threat press watch closing `slice.S3.md`, v4.114), and does any line add a victim, vector, capability, authority statement or attribution the entry lacks? Shape: lab write-ups read in full (never the digest), original investigative reporting. A repackaging of another lab's finding is a lead to that lab.

# Slice S3 — 21 records (window 26 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row). An item marked `[covered? <term> → <entry>]` names a story that in-window entry carries (its parenthesis: whether the entry cites this publisher, and whether the item is dated after the entry's last update, v4.122): open it only when its title promises a development the entry lacks, which an uncited publisher or a later date makes likely (`coverage_lookup.py check` prints the entry), and when the term is a false match, triage it as new. A mark reading `<CVE> (older entry)` names an entry outside the coverage window that carries the CVE: news on it is most likely a development, an update record on that entry when it clears PD-11.

## csa-labs — Cloud Security Alliance — Lab Space (Research Notes) [standard/active, new, lookback 26 h, bridge, rel C]
url https://labs.cloudsecurityalliance.org/research/ · recipe `sitemap https://labs.cloudsecurityalliance.org/news-sitemap.xml --prefix https://labs.cloudsecurityalliance.org/research/`
probe: new, 8 unseen in-window item(s)
  - 2026-12-19 Frontier Ready Daily - 19 December 2026 <https://labs.cloudsecurityalliance.org/research/frontier-ready-daily-20261219/>
  - 2026-12-19 CISO Daily Briefing - 2026-12-19 <https://labs.cloudsecurityalliance.org/research/alt-ciso-briefing-2026-12-19/>
  - 2026-12-19 CISO Daily Briefing - 2026-12-19 <https://labs.cloudsecurityalliance.org/research/ciso-daily-briefing-20261219/>
  - 2026-12-19 Verifying the Model Provider: Embedded Evaluators and the Multistate AG Suit <https://labs.cloudsecurityalliance.org/research/csa-research-note-frontier-lab-independent-verification-2026/>
  - 2026-12-19 Responder Capacity: A Binding Constraint in Agentic-Era Incident Response <https://labs.cloudsecurityalliance.org/research/csa-research-note-incident-response-capacity-saturation-2026/>
  - 2026-12-19 ServiceNow CVE-2026-138442: Vendor-Reported Exploitation, Conflicting Signals <https://labs.cloudsecurityalliance.org/research/csa-research-note-servicenow-cve-2026-138442-sandbox-escape/>
  - 2026-12-19 Cisco ASA/FTD CVE-2026-131524: Silent Fix, Active Exploitation <https://labs.cloudsecurityalliance.org/research/csa-research-note-cisco-asa-ftd-cve-2026-131524-20261219-csa/> [covered? CVE-2026-131524 → 2026-12-17/cisco-asa-and-ftd-cve-2026-131524-vpn-web-server-heap (publisher not cited, dated after its last update)]
  - 2026-12-19 Node.js 26 JSON.parse RCE: Patching the Runtime Beneath AI Agents <https://labs.cloudsecurityalliance.org/research/csa-research-note-nodejs-json-parse-rce-cve-2026-143945-2026/>
notes …e health check reads it inside the container (extract+direct), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## hackernews — The Hacker News [standard/active, new, lookback 26 h, rss, rel C]
url https://feeds.feedburner.com/TheHackersNews · feed https://feeds.feedburner.com/TheHackersNews
probe: new, 3 unseen in-window item(s)
  - 2026-12-19 Google Finds New Way to Trigger Critical Linux Kernel Flaw Without Multipath TCP <https://thehackernews.com/2026/12/google-finds-new-way-to-trigger.html>
  - 2026-12-19 Five Fake Meta Muse Apps on Apple's App Store Hijack Facebook Accounts Despite 2FA <https://thehackernews.com/2026/12/five-fake-meta-muse-apps-on-apples-app.html>
  - 2026-12-19 Hackers Exploit Two Acronis Backup Plugin Flaws Threatening Linux Hosting Servers <https://thehackernews.com/2026/12/hackers-exploit-two-acronis-backup.html> [covered? acronis → 2026-12-04/acronis-backup-plugin-for-cpanel-whm-and-plesk-extension-cve (publisher not cited, dated after its last update)]
notes …pped at 50 items (about 3.5 days), shorter than a 148 h lookback; supplement with `url https://thehackernews.com/2026/10/` (monthly archive, not strictly newest-first) and read each post with extract.

## malware-news — malware.news [standard/active, new, lookback 26 h, rss, rel C]
url https://malware.news · feed https://malware.news/latest.rss
probe: new, 13 unseen in-window item(s)
  - 2026-12-20 Attorney General James Secures $1.1 Million and Cybersecurity Reforms from Evolve Bank After Data Breach <https://malware.news/t/attorney-general-james-secures-1-1-million-and-cybersecurity-reforms-from-evolve-bank-after-data-breach/128491>
  - 2026-12-20 FLARE-ON in 42 Minutes. Are CTFs Over? <https://malware.news/t/flare-on-in-42-minutes-are-ctfs-over/128490>
  - 2026-12-20 Syntax Strikes Nelson Mullins Riley & Scarborough in Ransomware Attack <https://malware.news/t/syntax-strikes-nelson-mullins-riley-scarborough-in-ransomware-attack/128489>
  - 2026-12-19 About 350,000 Albertans may be affected by cyberattack, province says <https://malware.news/t/about-350-000-albertans-may-be-affected-by-cyberattack-province-says/128488>
  - 2026-12-19 Samsung Logs – Starting From Zero <https://malware.news/t/samsung-logs-starting-from-zero/128487>
  - 2026-12-19 Oxnard Union confirms data breach two weeks after cyberattack <https://malware.news/t/oxnard-union-confirms-data-breach-two-weeks-after-cyberattack/128486>
  - 2026-12-19 Weekly Threat Report | W50: Breaches, Vulnerabilities, Malware and APT (12 to 18 Dec 2026) <https://malware.news/t/weekly-threat-report-w50-breaches-vulnerabilities-malware-and-apt-12-to-18-dec-2026/128485>
  - 2026-12-19 Clinic owner sentenced in multimillion-dollar fraud scheme involving non-existent psychotherapy services <https://malware.news/t/clinic-owner-sentenced-in-multimillion-dollar-fraud-scheme-involving-non-existent-psychotherapy-services/128484>
  - 2026-12-19 Deloitte data breach exposed info of nearly 390,000 employees <https://malware.news/t/deloitte-data-breach-exposed-info-of-nearly-390-000-employees/128483>
  - 2026-12-19 Never-before-seen cyberweapon used in US water system attacks <https://malware.news/t/never-before-seen-cyberweapon-used-in-us-water-system-attacks/128482>
  - 2026-12-19 When the Payload Is a Prompt Whose Orders Is Your AI Agent Following? <https://malware.news/t/when-the-payload-is-a-prompt-whose-orders-is-your-ai-agent-following/128481>
  - 2026-12-19 Comparing Autonomous Pentesting Tools: Six Criteria That Actually Matter <https://malware.news/t/comparing-autonomous-pentesting-tools-six-criteria-that-actually-matter/128480>
  - … 1 more: `python3 tools/plan_sweep.py <run-id> --items malware-news`
notes …N=1..3 reaches back to 2026-10-14 13:00 UTC; each topic summary carries the originating article link. | 2026-11-06 (S3): `feed ...latest.rss?page=N 30` for N=0..6 reaches back to 2026-10-29 12:35 UTC.

## ox-security — OX Security Blog [standard/active, new, lookback 26 h, rss, rel C]
url https://www.ox.security/feed/ · feed https://www.ox.security/feed/ · recipe `url --direct https://www.ox.security/feed/`
probe: new, 1 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items ox-security` lists them)
  - 2026-12-19 Fork Pull Requests Stole Build Secrets From Gemini CLI, Supabase, MUI and nodejs.org, Then Went Deeper for AWS Credentials <https://www.ox.security/blog/fork-pull-requests-build-secrets-aws-credentials/>
notes …he feed. | 2026-12-19 S3 on the 12-19 fire: blog posts are a script shell to extract. The feed's item summaries are the readable text, so cite a post only for what its summary or another reader shows.

## securityaffairs — Security Affairs [standard/active, new, lookback 26 h, rss, rel C]
url https://securityaffairs.com/ · feed https://securityaffairs.com/feed
probe: new, 3 unseen in-window item(s)
  - 2026-12-19 Russian hacker sentenced to 100 months for attacks on US and European energy infrastructure <https://securityaffairs.com/205977/cyber-crime/russian-hacker-sentenced-to-100-months-for-attacks-on-us-and-european-energy-infrastructure.html>
  - 2026-12-19 U.S. CISA adds Acronis and Mitel flaws to its Known Exploited Vulnerabilities catalog <https://securityaffairs.com/205952/security/u-s-cisa-adds-acronis-and-mitel-flaws-to-its-known-exploited-vulnerabilities-catalog.html> [covered? acronis → 2026-12-04/acronis-backup-plugin-for-cpanel-whm-and-plesk-extension-cve (publisher not cited, dated after its last update)]
  - 2026-12-19 ARTEX, CyberStrikeAI and More: Tracking the Rise of Offensive AI Frameworks <https://securityaffairs.com/205921/ai/artex-cyberstrikeai-and-more-tracking-the-rise-of-offensive-ai-frameworks.html>
notes …y outlet; always pivot to the primary advisory it links. Status stays active. | 2026-11-02 intel run (S3): rss_url pinned to https://securityaffairs.com/feed; `?paged=N` pages back ten items per page.

## securityweek — SecurityWeek [standard/active, new, lookback 26 h, rss, rel B]
url https://www.securityweek.com/ · feed https://www.securityweek.com/feed/
probe: new, 2 unseen in-window item(s)
  - 2026-12-19 Fresh Acronis cPanel Backup Plugin Flaws Exploited in Attacks <https://www.securityweek.com/fresh-acronis-cpanel-backup-plugin-flaws-exploited-in-attacks/> [covered? acronis → 2026-12-04/acronis-backup-plugin-for-cpanel-whm-and-plesk-extension-cve (publisher not cited, dated after its last update)]
  - 2026-12-19 Russian Jailed in US for Role in ICS Hacking Spree <https://www.securityweek.com/russian-jailed-in-us-for-role-in-ics-hacking-spree/>
notes …d is now rss with that feed; WebFetch stays the fallback for article bodies extract cannot read. | 2026-11-11 run note: the feed is only 10 items deep; a 146 h lookback needs WebFetch of the homepage.

## theregister-security-feed — The Register, Security (discovery feed) [standard/active, new, lookback 26 h, rss, rel C]
url https://www.theregister.com/security/ · feed https://www.theregister.com/security/headlines.atom
probe: new, 1 unseen in-window item(s)
  - 2026-12-19 Never-before-seen cyberweapon used in US water system attacks <https://www.theregister.com/security/2026/12/19/never-before-seen-cyberweapon-used-in-us-water-system-attacks/5317848>
notes …strip tags, or WebFetch. | 2026-12-19 S3 on the 12-19 fire: article pages answer extract with a Tollbit redirect and no body. WebFetch on the tollbit.theregister.com redirect URL returned the article.

## report-uri-blog — Report URI blog (Scott Helme) [standard/candidate, new, lookback 26 h, rss, rel B]
url https://blog.report-uri.com/ · feed https://blog.report-uri.com/rss/
probe: new, 1 unseen in-window item(s)
  - 2026-12-19 One jQuery File, 285 Stores: The RenCommerce Card Skimmer <https://blog.report-uri.com/one-jquery-file-285-stores-the-rencommerce-card-skimmer/>
notes … `extract` reads most posts but returns raw HTML on some (read the gh-content section block). Contributed 3 in-lookback items (DarkSword expired-domain chain, fake-Stripe Magecart, Fileside ClickFix).

## blick-ch — Blick [standard/active, new, lookback 26 h, rss, rel C]
url https://www.blick.ch/wirtschaft/ · feed https://www.blick.ch/schweiz/rss.xml
probe: new, 14 unseen in-window item(s) · the 1 with a security word in the title lead, newest first within each group
  - 2026-12-19 Sonne, Schnee und Cybercrime <https://www.blick.ch/schweiz/bern/buchungsplattform-von-feratel-gehackt-touristiker-im-cyber-stress/7j4ly2t>
  - 2026-12-19 Herz-OP bei Hausi Leutenegger <https://www.blick.ch/schweiz/hausi-leutenegger-herz-op/trb0jzr>
  - 2026-12-19 Das grosse Comeback des Skilagers <https://www.blick.ch/schweiz/schneesportlager-schweiz-steuert-2026-auf-rekord-zu/hpmm2yg>
  - 2026-12-19 Einer der besten Schweizer Köche heuert bei Christian Constantins Prestigeprojekt an <https://www.blick.ch/schweiz/westschweiz/waadt/christian-constantin-holt-schweizer-spitzenkoch-ins-lavaux/5n8dpfe>
  - … 10 more: `python3 tools/plan_sweep.py <run-id> --items blick-ch`
notes …l returned the ten newest items with pubDate and link verbatim, so read the feed through WebFetch while the container is refused. Switch fetch_method to webfetch only if the 403 persists across fires.

## opensourcemalware — OpenSourceMalware [standard/active, new, lookback 26 h, rss, rel B]
url https://opensourcemalware.com/blog · feed https://opensourcemalware.com/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-19 80-Second Kraken Uses Issues and PRs to Leak GitHub Actions Secrets <https://opensourcemalware.com/blog/80-second-kraken>
notes …tHub data (the OVHcloud CLI release-asset replacement of 2026-10-19 rests on its analysis); feed https://opensourcemalware.com/rss.xml verified. Candidate: promote to active after 3 contributing runs.

## ohey-ca — Ohey (ohey.ca web threat research) [standard/candidate, new, lookback 26 h, rss, rel B]
url https://ohey.ca/research/ · feed https://ohey.ca/research/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-19 Three checkout card skimmers still live on 402 stores <https://ohey.ca/research/three-holiday-checkout-skimmers-december-2026/>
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

## lava-security — Lava Security (lava.security) [standard/candidate, rotation, lookback 26 h, bridge, rel B]
url https://lava.security/blog
notes …Added 2026-12-18T0355Z-intel: first-hand honeypot account of FortiWeb CVE-2026-142383 exploitation and post-exploitation (2026-12-16). No feed found; extract of the blog listing prints post dates and titles, article pages read cleanly with extract. Low cadence (four posts in December).

## mozilla-ca-compliance-bugzilla — Mozilla CA Certificate Compliance (Bugzilla) [standard/candidate, rotation, lookback 26 h, bridge, rel A]
url https://bugzilla.mozilla.org/rest/bug?product=CA%20Program&component=CA%20Certificate%20Compliance&order=changeddate%20DESC&limit=10&include_fields=id,summary,last_change_time,status
notes …A incident titles) with no security vocabulary the health check recognises; the recipe itself reads (it fed the eMudhra update). Not a dead source. | 2026-11-13 (2026-11-13T0256Z-intel): content_scope general-news: the REST rows are CA incident titles (PKI vocabulary, not the generic security terms the relevance floor counts); the recipe reads dated rows, relevance is judged by the research sweep.

## nethemba — Nethemba [standard/candidate, rotation, lookback 26 h, bridge, rel B]
url https://nethemba.com · feed https://nethemba.com/feed/
probe: stale-feed — 2026-10-19
notes …osts. | 2026-12-17 2026-12-17T0355Z-intel: every transport failed (direct connection reset by peer, trafilatura no body, jina pool out of credit); feed and article pages unreachable this fire. Re-probe next fire. | 2026-12-19 2026-12-19T0355Z-intel: health sweep read relevant content by direct transport again (previous fire: every transport failed), so fetch_method restored from blocked to bridge.

## nict-cynex-lettice — NICT CYNEX (LETTICE threat-intelligence analysis team) [standard/candidate, rotation, lookback 26 h, bridge, rel A]
url https://cynex.nict.go.jp/library/
notes …(2026-11-01T1312Z-audit): G3 recipe: `extract` and WebFetch return a JS shell; only `jina https://cynex.nict.go.jp/library/` returns the dated item list, so this source spends reader credit. | 2026-11-16 (intel): `python3 tools/fetch_source.py url https://cynex.nict.go.jp/js/data/library-results.json --direct` returns the full dated item list without reader credit; newest item then was 2026-10-13.

## onlinereports — OnlineReports (onlinereports.ch, Basel regional news) [standard/candidate, rotation, lookback 29 h, bridge, rel B]
url https://onlinereports.ch
notes …Added 2026-12-19T0355Z-intel: first outlet with the University of Basel statement and the Basel-Landschaft cantonal-administration incident; regional public-body incidents of Basel-Stadt and Basel-Landschaft. Reads with extract.

## spycloud-labs — SpyCloud Labs (spycloud.com blog) [standard/candidate, rotation, lookback 26 h, bridge, rel B]
url https://spycloud.com/blog/
notes …sis of exposed ARTEX operator servers (the only technical record of the US Agriculture Department intrusion chain). No feed: the listing page reads with extract (about 67 kB, items without dates), so drill each post and take its date from the post. Fits infostealer, stolen-token and AI-driven intrusion research. | 2026-12-10 fetch_method bridge: read with fetch_source.py extract on the listing URL

## striga-research — Striga research blog (striga.ai) [standard/candidate, rotation, lookback 26 h, bridge, rel B]
url https://www.striga.ai/research
notes …Added 2026-12-12T0356Z-intel: primary for the Apache httpd h2oodwink write-up (CVE-2026-137827) with a full exploit chain and timeline; reads with extract.

## Active-threat press watch (run by the planner: Google News US edition, en, the window only)
English headlines naming the actors, campaigns, malware and tools the window's threat, incident and research entries carry most (searched: Akira, Shahid Kaveh, CyberAv3ngers, PLUME CASTLE, FLASHHILL, COLDSTART, ARTEX, Cairn, Storm-0940, UNC7228). Each is a candidate development on a covered story: drill a line only for what its entry lacks (a new victim or victim class, a new vector, CVE or capability, an authority statement or attribution), claim it first and pivot to the primary (the authority, the lab, the victim). A line that names a government or critical-infrastructure victim gets a ledger note with its disposition.
41 article(s) an earlier fire's agents already saw are left out.
2026-12-20 01:54Z | Howl.link | t.co | Chinese AI Tool ARTEX Linked to Cyberattacks, 81 US Government Servers Breached
2026-12-20 01:16Z | Trak.in | trak.in | Chinese AI Hacking Tool Artex Linked to 81 US Government Server Breaches → https://trak.in/stories/chinese-ai-hacking-tool-artex-us-government-server-breaches/
2026-12-19 22:31Z | TechnoSports Media Group | technosports.co.in | Akira Ransomware Takedown Seizes 300 Servers, EUR 3M → https://technosports.co.in/akira-ransomware-takedown/
2026-12-19 22:13Z | 9Now | 9now.com.au | Watch 9News Latest Stories - Season 2026 - AI tool 'ARTEX" linked to mass cyber attacks
2026-12-19 19:33Z | Nacionale | nacionale.com | Who are CyberAv3ngers, and is Iran behind the US water system hacks?
2026-12-19 18:16Z | Free Press Journal | freepressjournal.in | China-Made AI Tool Artex Linked To Cyberattacks On US, Japan & South Korea → https://www.freepressjournal.in/world/china-made-ai-tool-artex-linked-to-cyberattacks-on-us-japan-south-korea
2026-12-19 17:47Z | DNA India | dnaindia.com | China-made AI tool 'Artex' behind global cyberattacks, 81 US govt servers breached → https://www.dnaindia.com/world/report-china-made-ai-tool-artex-behind-global-cyberattacks-81-us-govt-servers-breached-3225765
2026-12-19 17:07Z | Security Boulevard | securityboulevard.com | How Defenders Trap ARTEX AI Agents: ArtexPot, Cyber Decoys, and the Legal Line
2026-12-19 16:20Z | Security Affairs | securityaffairs.com | AT Powered tools Artex
2026-12-19 16:13Z | News9live | news9live.com | Chinese AI tool ARTEX linked to global cyberattacks as 81 US govt servers reportedly breached → https://www.news9live.com/world/chinese-ai-tool-artex-linked-to-global-cyberattacks-as-81-us-govt-servers-reportedly-breached-3034798
2026-12-19 11:31Z | KarloBag.eu | karlobag.eu | Orlen Cyberattack: Akira Group Under Investigation

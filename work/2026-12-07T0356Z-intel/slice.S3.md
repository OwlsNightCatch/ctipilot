# Your mission (S3)

Which primary technical research in-window changes how a defender reasons about a technique class? Which malware analyses carry detection-relevant behavior? Which new clusters or attribution shifts came from telemetry-holding labs? Did a periodic or annual report land (flag `ANNUAL REPORT — {name}`)? Shape: lab write-ups read in full (never the digest), original investigative reporting. A repackaging of another lab's finding is a lead to that lab.

# Slice S3 — 21 records (window 26 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row). An item marked `[covered? <term> → <entry>]` names a story that in-window entry carries: open it only when its title promises a development the entry lacks (`coverage_lookup.py check` prints the entry), and when the term is a false match, triage it as new. A mark reading `<CVE> (older entry)` names an entry outside the coverage window that carries the CVE: news on it is most likely a development, an update record on that entry when it clears PD-11.

## csa-labs — Cloud Security Alliance — Lab Space (Research Notes) [standard/active, new, lookback 26 h, bridge, rel C]
url https://labs.cloudsecurityalliance.org/research/ · recipe `sitemap https://labs.cloudsecurityalliance.org/news-sitemap.xml --prefix https://labs.cloudsecurityalliance.org/research/`
probe: new, 8 unseen in-window item(s)
  - 2026-12-06 Frontier Ready Daily - 06 December 2026 <https://labs.cloudsecurityalliance.org/research/frontier-ready-daily-20261206/>
  - 2026-12-06 CISO Daily Briefing - December 6, 2026 <https://labs.cloudsecurityalliance.org/research/alt-ciso-briefing-2026-12-06/>
  - 2026-12-06 CISO Daily Briefing - December 6, 2026 <https://labs.cloudsecurityalliance.org/research/ciso-daily-briefing-20261206/>
  - 2026-12-06 The Monitorability Assumption Is Eroding: What AISI&#039;s Findings Mean for Oversight <https://labs.cloudsecurityalliance.org/research/csa-research-note-aisi-monitorability-erosion-oversight-cont/>
  - 2026-12-06 Telecom as Systemic Weak Link: Nokia&#039;s 2026 Threat Report <https://labs.cloudsecurityalliance.org/research/csa-research-note-telecom-ai-threat-systemic-dependency-noki/>
  - 2026-12-06 PingIDM Under Active Exploitation: Identity Governance as Attack Path <https://labs.cloudsecurityalliance.org/research/csa-research-note-pingidm-cve-2026-80325-identity-governance/> [covered? CVE-2026-80325 → 2026-12-05/cve-2026-80325-and-cve-2026-80326-ping-identity-pingidm]
  - 2026-12-06 Backup and MSP Consoles Under Fire: Veeam and Acronis Exploitation <https://labs.cloudsecurityalliance.org/research/csa-research-note-backup-msp-console-exploitation-veeam-acro/> [covered? acronis → 2026-12-04/acronis-backup-plugin-for-cpanel-whm-and-plesk-extension-cve]
  - 2026-12-06 AI Infrastructure Under Fire: What AWS MadPot Telemetry Reveals <https://labs.cloudsecurityalliance.org/research/csa-research-note-aws-madpot-ai-infrastructure-attack-surge/>
notes …e health check reads it inside the container (extract+direct), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## cyberscoop — CyberScoop [standard/active, new, lookback 26 h, rss, rel B]
url https://cyberscoop.com/ · feed https://cyberscoop.com/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-06 OpenAI, Anthropic say their nonpublic cryptography research presents no ‘immediate threat to the public’ <https://cyberscoop.com/anthropic-openai-cryptography-weaknesses-post-quantum-migration/>
notes …26-09-29: rss_url pinned to https://cyberscoop.com/feed/ (fetch_method is rss but the feed lived only in the notes, so it never reached the research slice). (2026-09-29 operator-directed setup review)

## gambit-security — Gambit Security [standard/active, new, lookback 26 h, bridge, rel B]
url https://gambit.security/news-resources · recipe `sitemap https://gambit.security/sitemap.xml --prefix https://gambit.security/blog-posts/`
probe: new, 2 unseen in-window item(s) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-06 ai across the intrusion lifecycle <https://gambit.security/blog-posts/ai-across-the-intrusion-lifecycle>
  - 2026-12-06 ai cyberattacks autonomous agents <https://gambit.security/blog-posts/ai-cyberattacks-autonomous-agents>
notes …: the health check reads it inside the container (health_cmd), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## helpnetsecurity — Help Net Security [standard/active, new, lookback 26 h, rss, rel C]
url https://www.helpnetsecurity.com/ · feed https://www.helpnetsecurity.com/feed/ · recipe `sitemap https://www.helpnetsecurity.com/news-sitemap.xml`
probe: new, 2 unseen in-window item(s)
  - 2026-12-06 ParrotOS 7.5 updates Metasploit, Burp Suite and the GVM scanner stack <https://www.helpnetsecurity.com/2026/12/07/parrotos-7-5-released/>
  - 2026-12-06 Week in review: SAP tight-lipped on its GitHub environment breach, Patch Tuesday forecast <https://www.helpnetsecurity.com/2026/12/06/week-in-review-sap-tight-lipped-on-its-github-environment-breach-patch-tuesday-forecast/>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## malware-news — malware.news [standard/active, new, lookback 26 h, rss, rel C]
url https://malware.news · feed https://malware.news/latest.rss
probe: new, 14 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items malware-news` lists them)
  - 2026-12-07 DeepSeek Could Limit Its Most Powerful Models, Citing Cyberattacks <https://malware.news/t/deepseek-could-limit-its-most-powerful-models-citing-cyberattacks/127998> [covered? deepseek → 2026-11-29/csirt-italia-ai-agent-bulletin-deepseek-harness-pentagi]
  - 2026-12-07 ISC Stormcast For Monday, December 7th, 2026 https://isc.sans.edu/podcastdetail/10206, (Mon, Dec 7th) <https://malware.news/t/isc-stormcast-for-monday-december-7th-2026-https-isc-sans-edu-podcastdetail-10206-mon-dec-7th/127997>
  - 2026-12-07 Principal Financial Group hit by cyberattack, takes systems offline <https://malware.news/t/principal-financial-group-hit-by-cyberattack-takes-systems-offline/127996>
  - 2026-12-07 TH: Bangkok Dusit Medical Services issues statement after cyberattacks on affiliated hospitals <https://malware.news/t/th-bangkok-dusit-medical-services-issues-statement-after-cyberattacks-on-affiliated-hospitals/127995>
  - 2026-12-06 Wireshark 5.0.0 Released, (Sun, Dec 6th) <https://malware.news/t/wireshark-5-0-0-released-sun-dec-6th/127994>
  - 2026-12-06 HK: Hong Kong Baptist Hospital data breaches under investigation <https://malware.news/t/hk-hong-kong-baptist-hospital-data-breaches-under-investigation/127993>
  - 2026-12-06 김수키(Kimsuky) 법률사무소 경유 서울 동작경찰서 표적 공격을 의심이 되는 LNK 악성코드 분석-2026-xxxx 조X영님_고소인 의견서.lnk <https://malware.news/t/kimsuky-lnk-2026-xxxx-x-lnk/127992>
  - 2026-12-06 What the post-quantum migration means for defenders <https://malware.news/t/what-the-post-quantum-migration-means-for-defenders/127991>
  - 2026-12-06 Medical Practice Network Hit by Ransomware: Data of Up to 225,000 Patients Affected <https://malware.news/t/medical-practice-network-hit-by-ransomware-data-of-up-to-225-000-patients-affected/127990>
  - 2026-12-06 AU: Woolworths Confirms Customer Data Stolen in Cyberattack on 14 Million-Record Database <https://malware.news/t/au-woolworths-confirms-customer-data-stolen-in-cyberattack-on-14-million-record-database/127989>
  - 2026-12-06 IT: Mooney confirms hacker attack, says no ransom was paid <https://malware.news/t/it-mooney-confirms-hacker-attack-says-no-ransom-was-paid/127988>
  - 2026-12-06 KR: Personal data of nearly 14,000 prosecution employees leaked through welfare website breach <https://malware.news/t/kr-personal-data-of-nearly-14-000-prosecution-employees-leaked-through-welfare-website-breach/127987>
  - … 2 more: `python3 tools/plan_sweep.py <run-id> --items malware-news`
notes …N=1..3 reaches back to 2026-10-14 13:00 UTC; each topic summary carries the originating article link. | 2026-11-06 (S3): `feed ...latest.rss?page=N 30` for N=0..6 reaches back to 2026-10-29 12:35 UTC.

## risky-biz-news — Risky Biz News (Newsletter / Catalin Cimpanu) [standard/active, new, lookback 26 h, rss, rel B]
url https://news.risky.biz/rss/
probe: new, 1 unseen in-window item(s)
  - 2026-12-07 Risky Bulletin: AI labs broke P256 cryptography—because tech firms are rushing to drop it <https://news.risky.biz/risky-bulletin-ai-labs-broke-p256-cryptography-because-tech-firms-are-rushing-to-drop-it/>
notes …ies in-feed are short; drill the link for the full bulletin.. | 2026-07-05 admiralty audit: B — established original security journalism (Cimpanu), daily, high signal. Live and fresh; active retained.

## sans-isc — SANS Internet Storm Center [standard/active, new, lookback 26 h, rss, rel B]
url https://isc.sans.edu/diaryarchive.html · feed https://isc.sans.edu/rssfeed.xml · recipe `feed https://isc.sans.edu/rssfeed.xml 10`
probe: new, 2 unseen in-window item(s)
  - 2026-12-07 ISC Stormcast For Monday, December 7th, 2026 https://isc.sans.edu/podcastdetail/10206, (Mon, Dec 7th) <https://isc.sans.edu/diary/rss/33580>
  - 2026-12-06 Wireshark 5.0.0 Released, (Sun, Dec 6th) <https://isc.sans.edu/diary/rss/33578>
notes …ect feed (`feed https://isc.sans.edu/rssfeed.xml`) with 10 dated items to 2026-11-29 and the health snapshot of the same day reads it relevant, so the 2026-11-27 block was transient; recipe unchanged.

## securityaffairs — Security Affairs [standard/active, new, lookback 26 h, rss, rel C]
url https://securityaffairs.com/ · feed https://securityaffairs.com/feed
probe: new, 5 unseen in-window item(s)
  - 2026-12-07 Transnet declares force majeure after cyber incident disrupts South African ports <https://securityaffairs.com/204834/cyber-crime/transnet-declares-force-majeure-after-cyber-incident-disrupts-south-african-ports.html>
  - 2026-12-06 SECURITY AFFAIRS AI-CYBERSECURITY NEWSLETTER ROUND 11 <https://securityaffairs.com/204803/ai/security-affairs-ai-cybersecurity-newsletter-round-11.html>
  - 2026-12-06 SECURITY AFFAIRS MALWARE NEWSLETTER ROUND 125 <https://securityaffairs.com/204778/breaking-news/security-affairs-malware-newsletter-round-125.html>
  - 2026-12-06 Security Affairs newsletter Round 607 by Pierluigi Paganini – INTERNATIONAL EDITION <https://securityaffairs.com/204767/security/security-affairs-newsletter-round-607-by-pierluigi-paganini-international-edition.html>
  - 2026-12-06 Greece takes tax portal offline after cyberattack on government systems <https://securityaffairs.com/204752/intelligence/greece-takes-tax-portal-offline-after-cyberattack-on-government-systems.html>
notes …y outlet; always pivot to the primary advisory it links. Status stays active. | 2026-11-02 intel run (S3): rss_url pinned to https://securityaffairs.com/feed; `?paged=N` pages back ten items per page.

## offseq — OffSeq Cybersecurity [standard/active, new, lookback 26 h, rss, rel B]
url https://offseq.com/en/research/ · feed https://offseq.com/en/research/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-06 Nine decoys in Latvia: four months of honeypots, and what is actually Latvian <https://offseq.com/en/research/nine-decoys-in-latvia/>
notes …ting runs, bar met, per Phase 0 allocation rule 4). | 2026-10-05 S3: `feed https://offseq.com/en/research/rss.xml` returns dated items directly (re-verified by the main agent); newest post 2026-09-06.

## air-security — AIR Security [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.air.security/blog · recipe `sitemap https://www.air.security/sitemap.xml --prefix https://www.air.security/blog-posts/`
probe: new, 4 unseen in-window item(s), 1 already cited (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-06 mcpjacking <https://www.air.security/blog-posts/mcpjacking>
  - 2026-12-06 office party <https://www.air.security/blog-posts/office-party>
  - 2026-12-06 repojacking <https://www.air.security/blog-posts/repojacking>
  - 2026-12-06 skilljacking <https://www.air.security/blog-posts/skilljacking>
notes …: the health check reads it inside the container (health_cmd), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## blick-ch — Blick [standard/active, new, lookback 26 h, rss, rel C]
url https://www.blick.ch/wirtschaft/ · feed https://www.blick.ch/schweiz/rss.xml
probe: new, 13 unseen in-window item(s)
  - 2026-12-06 Zwei Verletzte nach Auseinandersetzung in Amriswil TG <https://www.blick.ch/schweiz/ostschweiz/thurgau/amriswil-tg-zwei-verletzte-nach-auseinandersetzung/tlykkz1>
  - 2026-12-06 Wie Digital Warfare die Schweiz bedroht <https://www.blick.ch/schweiz/cyberangriffe-auf-die-schweiz-risiken-und-schutz/32b2ngz>
  - 2026-12-06 Er lernt Pfleger – doch für den Supermarkt reicht es nicht <https://www.blick.ch/schweiz/armut-in-der-schweiz-andrang-in-den-caritas-maerkten/mnvbz57>
  - … 10 more: `python3 tools/plan_sweep.py <run-id> --items blick-ch`
notes …l returned the ten newest items with pubDate and link verbatim, so read the feed through WebFetch while the container is refused. Switch fetch_method to webfetch only if the 403 persists across fires.

## nau-ch — nau.ch (Keystone-SDA relay, carries cantonal communiqués verbatim) [standard/candidate, rotation, lookback 50 h, bridge, rel C]
url https://www.nau.ch/
notes …s (the Basel-Stadt PHP shutdown notice); /rss is 404, so discover through the homepage href scan and read articles with `extract`. Candidate: promote to active after 3 contributing runs. | 2026-11-04 (intel run 2026-11-04T0256Z): `url https://www.nau.ch/news/digital` is the productive listing (the homepage returns about 180 article links and few cyber items); `extract` of an article reads in full.

## nict-cynex-lettice — NICT CYNEX (LETTICE threat-intelligence analysis team) [standard/candidate, rotation, lookback 50 h, bridge, rel A]
url https://cynex.nict.go.jp/library/
notes …(2026-11-01T1312Z-audit): G3 recipe: `extract` and WebFetch return a JS shell; only `jina https://cynex.nict.go.jp/library/` returns the dated item list, so this source spends reader credit. | 2026-11-16 (intel): `python3 tools/fetch_source.py url https://cynex.nict.go.jp/js/data/library-results.json --direct` returns the full dated item list without reader credit; newest item then was 2026-10-13.

## plc2shell-limes — Limes Security GmbH (plc2shell.com) [standard/candidate, rotation, lookback 53 h, bridge, rel B]
url https://plc2shell.com/en/plc2shell-vulnerability/
notes …Added 2026-12-05T0355Z-intel: discoverer's primary for the CODESYS PLC2Shell research (about 40 CODESYS findings, eleven published so far), with an internet exposure scan and a withheld-exploit statement; cited in the CODESYS Control entry. Reads cleanly with extract; the project page and its internet-exposure sub-page are the sweep targets.

## previdian — Previdian (exploitation intelligence) [standard/active, rotation, lookback 50 h, bridge, rel C]
url https://previdian.com/CVE-2026-21589
notes … extract, jina and WebFetch, so the exploited-vulnerability list cannot be swept. | 2026-11-07 run 2026-11-07T0256Z-intel: per-CVE telemetry pages read with `extract https://previdian.com/CVE-<id>` (CVE-2026-123158 read with counts and timeline). | 2026-11-24 intel fire (v4.25): per-CVE pages (https://previdian.com/CVE-<id>) carry the honeypot-attempt telemetry; the homepage links the recent ones.

## accenture-apex-labs — Accenture APEX Labs (cyber-intelligence reports) [standard/candidate, rotation, lookback 26 h, bridge, rel B]
url https://accenture.github.io/cyber-intelligence/micollab-exploitation/
notes …timeline, primary for the 2026-11-26 report that Mitel MiCollab MISA-2026-0012 was exploited before its advisory; reads cleanly with `extract <URL>`; the site listing was not read. | 2026-12-02 2026-12-02 run: the ARTEX-style financial-sector intrusion report is the primary of a new incident entry (second contributing run); the listing has no dates, so take the date from extract of the report URL.

## dfirreport — The DFIR Report [standard/active, rotation, lookback 26 h, rss, rel B]
url https://thedfirreport.com/ · feed https://thedfirreport.com/feed/
probe: stale-feed — 2026-08-24
notes …ange. Low cadence (~1-2/month) is the publisher's pace, not a fetch failure; drill the per-article URL via webfetch for full body. | 2026-10-24 (main): source_health flagged stale-content at the default 60 days; publisher cadence of roughly one to two posts a month (newest 2026-08-24, 61 days); the extract listing and feed read fine, so a longer staleness limit fits; max_staleness_days set to 120.

## elttam-blog — elttam (security research blog) [standard/candidate, rotation, lookback 26 h, bridge, rel B]
url https://www.elttam.com/blog · feed https://www.elttam.com/blog/rss.xml
probe: stale-feed — 2026-09-23
notes …CIPE: `extract https://www.elttam.com/blog` then `extract <post URL>`; not verified. (2026-10-02T0404Z-intel) | 2026-10-03 S3: the listing extract redirects to /resources; use `feed https://www.elttam.com/blog/rss.xml 15` (dated) then `extract <post>`. Bursty cadence, one post per 3 to 6 weeks. (2026-10-03T0404Z-intel) | 2026-12-03 (platform review): dated RSS at /blog/rss.xml. The probe reads it.

## eset — ESET WeLiveSecurity [standard/active, rotation, lookback 26 h, bridge, rel B]
url https://www.eset.com/blog/en/research/ · recipe `sitemap https://www.eset.com/blog/en/research/ --prefix https://www.eset.com/blog/en/research/`
probe: baseline — first read of a sitemap without dates: its 12 pages are recorded, and the next fire's probe lists the pages added since
notes …s carry '01 Dec 2026' style dates). | 2026-12-06 (platform review, R5 of the 2026-12-06 audit): the welivesecurity feed lags the new blog by about two weeks, so the record now reads ESET's research listing, which the planner probes every fire as an undated listing compared with the last fire's read (10 research posts on 2026-12-06, newest Silent takeover Android malware). Fetch posts with extract.

## f6-press-releases — F6 press releases (Russian incident-response vendor) [standard/candidate, rotation, lookback 26 h, bridge, rel B]
url https://www.f6.ru/media-center/press-releases/
notes …2026-11-21 added as a candidate: Original incident-response report of the first exploitation of Cisco Expressway CVE-2026-76466 (2026-11-18) with a log marker and stop-gap, which S1 and S3 both reached only through relays until `extract` read it. Russian; translate. | 2026-12-06 `extract https://www.f6.ru/media-center/press-releases/` (jina) lists Russian-dated releases inline.

## ibm-xforce — IBM X-Force [standard/active, rotation, lookback 26 h, bridge, rel B]
url https://www.ibm.com/think/x-force · recipe `sitemap https://www.ibm.com/think/x-force --prefix https://www.ibm.com/think/x-force/`
probe: baseline — first read of a sitemap without dates: its 6 pages are recorded, and the next fire's probe lists the pages added since
notes …ps://www.ibm.com/think/x-force --max-chars 0`, grep /think/x-force/<slug> hrefs, then `extract <post>` for date_published; newest post 2026-12-04. | 2026-12-06 probe reads the hub as an HTML listing (sitemap --prefix /think/x-force/, six post links with titles, no dates): a new post shows as a page new to the listing since the last fire's read; extract <post> gives date_published (platform review)

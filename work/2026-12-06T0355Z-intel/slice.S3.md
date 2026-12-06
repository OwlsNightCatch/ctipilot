# Your mission (S3)

Which primary technical research in-window changes how a defender reasons about a technique class? Which malware analyses carry detection-relevant behavior? Which new clusters or attribution shifts came from telemetry-holding labs? Did a periodic or annual report land (flag `ANNUAL REPORT — {name}`)? Shape: lab write-ups read in full (never the digest), original investigative reporting. A repackaging of another lab's finding is a lead to that lab.

# Slice S3 — 17 records (window 26 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row).

## csa-labs — Cloud Security Alliance — Lab Space (Research Notes) [standard/active, new, lookback 26 h, bridge, rel C]
url https://labs.cloudsecurityalliance.org/research/ · recipe `sitemap https://labs.cloudsecurityalliance.org/news-sitemap.xml --prefix https://labs.cloudsecurityalliance.org/research/`
probe: new, 8 unseen in-window item(s)
  - 2026-12-05 Frontier Ready Daily - 05 December 2026 <https://labs.cloudsecurityalliance.org/research/frontier-ready-daily-20261205/>
  - 2026-12-05 ALT CISO Daily Briefing - 2026-12-05 <https://labs.cloudsecurityalliance.org/research/alt-ciso-briefing-2026-12-05/>
  - 2026-12-05 CISO Daily Briefing - 2026-12-05 <https://labs.cloudsecurityalliance.org/research/ciso-daily-briefing-20261205/>
  - 2026-12-05 UK Ransomware Payment Ban: Implications for CNI and Their Suppliers <https://labs.cloudsecurityalliance.org/research/csa-research-note-uk-ransomware-payment-ban-cni-20261205-csa/>
  - 2026-12-05 Chrome&#039;s P-256 CA Distrust: Mapping the Web PKI&#039;s Hidden Dependencies <https://labs.cloudsecurityalliance.org/research/csa-research-note-chrome-p256-ca-distrust-pki-dependency-202/>
  - 2026-12-05 PLC2Shell: Pre-Auth RCE in Multi-Vendor CODESYS PLC Runtimes <https://labs.cloudsecurityalliance.org/research/csa-research-note-codesys-plc2shell-cve-2026-127148-20261205/>
  - 2026-12-05 When the Cloud Provider Prompts Your Agent <https://labs.cloudsecurityalliance.org/research/csa-research-note-alibaba-cloud-cli-agent-prompt-injection-2/>
  - 2026-12-05 MIOU: Trojanized MCP Servers That Run Before Approval Prompts <https://labs.cloudsecurityalliance.org/research/csa-research-note-miou-mcp-server-pre-approval-execution-202/>
notes …e health check reads it inside the container (extract+direct), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## hackernews — The Hacker News [standard/active, new, lookback 26 h, rss, rel C]
url https://feeds.feedburner.com/TheHackersNews · feed https://feeds.feedburner.com/TheHackersNews
probe: new, 6 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items hackernews` lists them)
  - 2026-12-05 OpenAI and Anthropic Confirm Internet Cryptography Weaknesses Found During AI Model Testing <https://thehackernews.com/2026/12/openai-and-anthropic-confirm.html>
  - 2026-12-05 FBI Warns Hackers Are Using Autonomous AI to Attack Government and Critical Infrastructure <https://thehackernews.com/2026/12/fbi-warns-hackers-are-using-autonomous.html>
  - 2026-12-05 The State of Cybersecurity in the Age of AI <https://thehackernews.com/2026/12/the-state-of-cybersecurity-in-age-of-ai.html>
  - 2026-12-05 Hackers Exploit 10 Veeam and OpenEMR Vulnerabilities in Active Cyberattacks <https://thehackernews.com/2026/12/hackers-exploit-10-veeam-and-openemr.html>
  - 2026-12-05 Commercial iPhone Spyware UltraMob Went Undetected on Apple's App Store for Six Months <https://thehackernews.com/2026/12/commercial-iphone-spyware-ultramob-went.html>
  - 2026-12-05 CISA Warns of 3 Critical PingIDM and Azure API Management Flaws Under Active Exploitation <https://thehackernews.com/2026/12/cisa-warns-of-3-critical-pingidm-and.html>
notes …pped at 50 items (about 3.5 days), shorter than a 148 h lookback; supplement with `url https://thehackernews.com/2026/10/` (monthly archive, not strictly newest-first) and read each post with extract.

## malware-news — malware.news [standard/active, new, lookback 26 h, rss, rel C]
url https://malware.news · feed https://malware.news/latest.rss
probe: new, 5 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items malware-news` lists them)
  - 2026-12-06 Support Independent Cybersecurity Research(독립적인 사이버 보안 연구 활동을 응원해 주세요.) <https://malware.news/t/support-independent-cybersecurity-research/127984>
  - 2026-12-05 Empath Health Remains Silent After Daixin Leaks 191,000 Purported Patient Records <https://malware.news/t/empath-health-remains-silent-after-daixin-leaks-191-000-purported-patient-records/127983>
  - 2026-12-05 Hong Kong accounting body data breach exposes 110,000 people’s records <https://malware.news/t/hong-kong-accounting-body-data-breach-exposes-110-000-people-s-records/127982>
  - 2026-12-05 Cyber Actors Use Super Intelligence to Automate Attacks Against US Government and Private Sector <https://malware.news/t/cyber-actors-use-super-intelligence-to-automate-attacks-against-us-government-and-private-sector/127981>
  - 2026-12-05 The DGA of Tengu <https://malware.news/t/the-dga-of-tengu/127980>
notes …N=1..3 reaches back to 2026-10-14 13:00 UTC; each topic summary carries the originating article link. | 2026-11-06 (S3): `feed ...latest.rss?page=N 30` for N=0..6 reaches back to 2026-10-29 12:35 UTC.

## securityaffairs — Security Affairs [standard/active, new, lookback 26 h, rss, rel C]
url https://securityaffairs.com/ · feed https://securityaffairs.com/feed
probe: new, 3 unseen in-window item(s)
  - 2026-12-05 BreachForums leak was copied on handover day in August, not stolen in November <https://securityaffairs.com/204734/security/breachforums-leak-was-copied-on-handover-day-in-august-not-stolen-in-november.html>
  - 2026-12-05 Hackers exploit critical JetBrains TeamCity flaw one day after disclosure <https://securityaffairs.com/204721/hacking/hackers-exploit-critical-jetbrains-teamcity-flaw-one-day-after-disclosure.html>
  - 2026-12-05 U.S. CISA adds Microsoft Azure API and Ping Identity PingIDM flaws to its Known Exploited Vulnerabilities catalog <https://securityaffairs.com/204704/hacking/u-s-cisa-adds-microsoft-azure-api-and-ping-identity-pingidm-flaws-to-its-known-exploited-vulnerabilities-catalog.html>
notes …y outlet; always pivot to the primary advisory it links. Status stays active. | 2026-11-02 intel run (S3): rss_url pinned to https://securityaffairs.com/feed; `?paged=N` pages back ten items per page.

## securityweek — SecurityWeek [standard/active, new, lookback 26 h, rss, rel B]
url https://www.securityweek.com/ · feed https://www.securityweek.com/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-05 British Spy Chief Warns of AI’s ‘Catastrophic Risks’ and Cyber Disruption Ahead <https://www.securityweek.com/british-spy-chief-warns-of-ais-catastrophic-risks-and-cyber-disruption-ahead/>
notes …d is now rss with that feed; WebFetch stays the fallback for article bodies extract cannot read. | 2026-11-11 run note: the feed is only 10 items deep; a 146 h lookback needs WebFetch of the homepage.

## stepsecurity-blog — StepSecurity [standard/active, new, lookback 49 h, bridge, rel B]
url https://www.stepsecurity.io/blog · feed https://www.stepsecurity.io/blog/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-05 MIOU After Disclosure: 910 Live Malicious Repos, Fake MCP Servers Back at #1, and a 27,170 USDT Clipper Payment <https://www.stepsecurity.io/blog/miou-malicious-mcp-servers-after-disclosure>
notes …st 2026-10-28); use it instead of the dateless Webflow listing. | 2026-11-23 run (2026-11-23T0355Z-intel): feed pubDates are batch timestamps; judge an item date from the extracted page, not the feed.

## blick-ch — Blick [standard/active, new, lookback 49 h, rss, rel C]
url https://www.blick.ch/wirtschaft/ · feed https://www.blick.ch/schweiz/rss.xml
probe: new, 28 unseen in-window item(s) · the 1 with a security word in the title lead, newest first within each group
  - 2026-12-05 Messerattacke am Flughafen Zürich – zwei Männer verletzt <https://www.blick.ch/schweiz/zuerich/messerattacke-am-flughafen-zuerich-zwei-maenner-verletzt/e16mlej>
  - 2026-12-05 Liftbauer Schindler eckt mit schlafendem Gardisten in KI-Werbung an <https://www.blick.ch/schweiz/zentralschweiz/luzern/schindler-eckt-mit-neuer-ki-werbung-bei-der-schweizergarde-an/23x7g8j>
  - 2026-12-05 «Die Bahnen zahlen nicht» <https://www.blick.ch/schweiz/ostschweiz/glarus/braunwald-landbesitzer-sperren-zugang-zur-gondelbahn/wsw8k9v>
  - 2026-12-05 Video zeigt die Absperrung in Braunwald <https://www.blick.ch/schweiz/ostschweiz/glarus/video-zeigt-die-absperrung-in-braunwald/mrtxz35>
  - … 24 more: `python3 tools/plan_sweep.py <run-id> --items blick-ch`
notes …l returned the ten newest items with pubDate and link verbatim, so read the feed through WebFetch while the container is refused. Switch fetch_method to webfetch only if the 403 persists across fires.

## sans-newsbites — SANS NewsBites [standard/active, rotation, lookback 49 h, bridge, rel C]
url https://www.sans.org/newsletters/newsbites/
notes … is hyphenated, e.g. https://www.sans.org/newsletters/newsbites/xxviii-76, and `extract` reads it fully; the slash form 404s. | 2026-12-03 (platform review, v4.64): fetch_method webfetch -> bridge: the health check reads it inside the container (extract+direct), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## swarmcha-se — Rowan Howard-Jones (swarmcha.se) [standard/candidate, rotation, lookback 49 h, bridge, rel B]
url https://swarmcha.se/ · recipe `url --direct https://swarmcha.se/`
notes …634Z-audit) | 2026-10-10: use `url --direct https://swarmcha.se/` for the listing; `extract` of the listing spends reader credit. | 2026-12-03 (platform review, v4.64): fetch_method webfetch -> bridge: the health check reads it inside the container (health_cmd), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## trellix — Trellix Blogs [standard/active, rotation, lookback 49 h, bridge, rel B]
url https://www.trellix.com/blogs/
notes …advanced-research-center/threat-reports/<month>-<year>/ and the listing links the newest edition, so check that link for a new month. | 2026-12-05 (2026-12-05T0355Z-intel) the sweep's reads of the listing returned no content (direct reads time out from the container, as recorded 2026-12-03); transport block, never demotes; extract's reader rung and the monthly threat-report path remain the recipe.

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

## f6-press-releases — F6 press releases (Russian incident-response vendor) [standard/candidate, rotation, lookback 26 h, bridge, rel B]
url https://www.f6.ru/media-center/press-releases/
notes …2026-11-21 added as a candidate: Original incident-response report of the first exploitation of Cisco Expressway CVE-2026-76466 (2026-11-18) with a log marker and stop-gap, which S1 and S3 both reached only through relays until `extract` read it. Russian; translate.

## ibm-xforce — IBM X-Force [standard/active, rotation, lookback 26 h, bridge, rel B]
url https://www.ibm.com/think/x-force
notes … 2025-03-27 (tool false positive; do not raise max_staleness_days to mask it). (2026-09-29T2134Z-audit) | 2026-10-19 intel run S3: `url` listing gives six post links, `extract` per post gives the date; newest post 2026-10-14. | 2026-12-03 2026-12-03: listing recipe: url https://www.ibm.com/think/x-force then grep hrefs /think/x-force/<slug>; extract <post> gives date_published (newest 2026-10-15).

## lumen-black-lotus-labs — Lumen Black Lotus Labs [standard/active, rotation, lookback 26 h, bridge, rel B]
url https://www.lumen.com/en-us/security/black-lotus-labs.html · recipe `url --direct https://www.lumen.com/blog/query-index.json`
notes …'s url is a landing page. | 2026-11-02 intel run (S3): in query-index.json `lastModified` is bulk-rewritten and is not the publication date; use `blogPublishedDate`. | 2026-11-22 run 2026-11-22T0355Z-intel: health_cmd set to `url --direct https://www.lumen.com/blog/query-index.json` (the landing page shows no dated posts, which made the check call the source stale; S3 saw a post dated 2026-10-28).

## mozilla-ca-compliance-bugzilla — Mozilla CA Certificate Compliance (Bugzilla) [standard/candidate, rotation, lookback 26 h, bridge, rel A]
url https://bugzilla.mozilla.org/rest/bug?product=CA%20Program&component=CA%20Certificate%20Compliance&order=changeddate%20DESC&limit=10&include_fields=id,summary,last_change_time,status
notes …A incident titles) with no security vocabulary the health check recognises; the recipe itself reads (it fed the eMudhra update). Not a dead source. | 2026-11-13 (2026-11-13T0256Z-intel): content_scope general-news: the REST rows are CA incident titles (PKI vocabulary, not the generic security terms the relevance floor counts); the recipe reads dated rows, relevance is judged by the research sweep.

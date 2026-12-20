# Your mission (S3)

Which primary technical research in-window changes how a defender reasons about a technique class? Which malware analyses carry detection-relevant behavior? Which new clusters or attribution shifts came from telemetry-holding labs? Did a periodic or annual report land (flag `ANNUAL REPORT — {name}`)? What did the English press report in-window about the actors, campaigns, malware and tools the brief carries most (the planner's active-threat press watch closing `slice.S3.md`, v4.114), and does any line add a victim, vector, capability, authority statement or attribution the entry lacks? Shape: lab write-ups read in full (never the digest), original investigative reporting. A repackaging of another lab's finding is a lead to that lab.

# Slice S3 — 34 records (window 168 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row). An item marked `[covered? <term> → <entry>]` names a story that in-window entry carries (its parenthesis: whether the entry cites this publisher, and whether the item is dated after the entry's last update, v4.122): open it only when its title promises a development the entry lacks, which an uncited publisher or a later date makes likely (`coverage_lookup.py check` prints the entry), and when the term is a false match, triage it as new. A mark reading `<CVE> (older entry)` names an entry outside the coverage window that carries the CVE: news on it is most likely a development, an update record on that entry when it clears PD-11.

## acronis-tru — Acronis Threat Research Unit (TRU) [standard/active, new, lookback 168 h, rss, rel B]
url https://www.acronis.com/en/tru/ · feed https://www.acronis.com/en-us/tru/feed.xml
probe: new, 2 unseen in-window item(s)
  - 2026-12-17 Acronis Cyberthreats Update, December 2026 <https://www.acronis.com/en/tru/posts/acronis-cyberthreats-update-december-2026/> [covered? acronis → 2026-12-04/acronis-backup-plugin-for-cpanel-whm-and-plesk-extension-cve (publisher not cited, older than its last update)]
  - 2026-12-17 WA Extractor and WA Sync: Inside a large-scale WhatsApp account-theft operation in APAC <https://www.acronis.com/en/tru/posts/wa-extractor-and-wa-sync-inside-a-large-scale-whatsapp-account-theft-operation/>
notes …r is three. Reached through the generic bridge transport where a direct fetch is refused. | 2026-10-04: S3 verified RSS https://www.acronis.com/en-us/tru/feed.xml (12 dated items); rss_url now pinned.

## ahnlab-asec — AhnLab ASEC [standard/active, new, lookback 168 h, bridge, rel B]
url https://asec.ahnlab.com/en/ · feed https://asec.ahnlab.com/en/feed/
probe: new, 7 unseen in-window item(s)
  - 2026-12-17 November 2026: Major APT Group Trends <https://asec.ahnlab.com/en/97207/>
  - 2026-12-16 Analysis of the NemesIIS (CVE-2026-142748) Vulnerability <https://asec.ahnlab.com/en/97175/> [covered? CVE-2026-142748 → 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net (publisher not cited, older than its last update)]
  - 2026-12-15 Ransom & Dark Web Issues Week 3, December 2026 <https://asec.ahnlab.com/en/97151/>
  - 2026-12-15 The files are locked, but where did the ransomware go? <https://asec.ahnlab.com/en/97153/>
  - 2026-12-13 November 2026 Dark Web Issue Trend Report <https://asec.ahnlab.com/en/97131/>
  - 2026-12-13 November 2026 Dark Web Threat Actor Trend Report <https://asec.ahnlab.com/en/97132/>
  - 2026-12-13 November 2026 Dark Web Breach Incident Trend Report <https://asec.ahnlab.com/en/97133/>
notes … for a page that comes back walled. | 2026-12-03 (platform review, v4.64): fetch_method bridge, not rss: the feed reads only through the reader, while extract reads the listing and the posts directly.

## crowdstrike — CrowdStrike Threat Research [standard/active, new, lookback 168 h, rss, rel B]
url https://www.crowdstrike.com/en-us/blog/category.counter-adversary-operations/ · feed https://www.crowdstrike.com/en-us/blog/feed/
probe: new, 1 unseen in-window item(s), 2 triaged and dropped by an earlier fire (`--items crowdstrike` lists them)
  - 2026-12-15 CrowdStrike Capabilities Aligned to the CISA Logging Reference Architecture <https://www.crowdstrike.com/en-us/blog/crowdstrike-cisa-logging-reference-architecture/>
notes …). The probe keeps the dated all-blog feed, which carries product posts too. The health check now judges a titles-only feed by this same-host page, so the standing irrelevant verdict was a false flag.

## csa-labs — Cloud Security Alliance — Lab Space (Research Notes) [standard/active, new, lookback 168 h, bridge, rel C]
url https://labs.cloudsecurityalliance.org/research/ · recipe `sitemap https://labs.cloudsecurityalliance.org/news-sitemap.xml --prefix https://labs.cloudsecurityalliance.org/research/`
probe: new, 7 unseen in-window item(s), 9 triaged and dropped by an earlier fire (`--items csa-labs` lists them)
  - 2026-12-20 CISO Daily Briefing - December 20, 2026 <https://labs.cloudsecurityalliance.org/research/alt-ciso-briefing-2026-12-20/>
  - 2026-12-20 CISO Daily Briefing - 2026-12-20 <https://labs.cloudsecurityalliance.org/research/ciso-daily-briefing-20261220/>
  - 2026-12-20 Three Labs, Three Gated Cyber Models: Titanium and Defensive Concentration <https://labs.cloudsecurityalliance.org/research/csa-research-note-gated-cyber-models-titanium-concentration/>
  - 2026-12-20 ENISA&#039;s AI-Powered Threats Advisory: What NIS2 Entities Should Say <https://labs.cloudsecurityalliance.org/research/csa-research-note-enisa-ai-powered-threats-advisory-consulta/>
  - 2026-12-20 LiteLLM&#039;s December Advisories: Any Virtual Key to Gateway Admin <https://labs.cloudsecurityalliance.org/research/csa-research-note-litellm-december-advisories-admin-takeover/>
  - 2026-12-20 Mitel MiCollab and MiVB SVI: Eight Exploited Unified Communications Flaws <https://labs.cloudsecurityalliance.org/research/csa-research-note-mitel-micollab-mivb-svi-exploitation-20261/> [covered? mitel micollab → 2026-12-04/mitel-misa-2026-0015-micollab-and-mivb-svi-vulnerabilities (publisher not cited, dated after its last update); mitel micollab → 2026-11-18/mitel-micollab-misa-2026-0012-awv-unauth-command-injection (publisher not cited, dated after its last update)]
  - 2026-12-20 The Com Moves Into the Tenant: Identity-Centric Cloud Extortion <https://labs.cloudsecurityalliance.org/research/csa-research-note-com-identity-extortion-cloud-lateral-movem/>
notes …e health check reads it inside the container (extract+direct), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## darkreading — Dark Reading [standard/active, new, lookback 168 h, rss, rel C]
url https://www.darkreading.com/rss.xml
probe: new, 2 unseen in-window item(s), 1 already cited, 18 triaged and dropped by an earlier fire (`--items darkreading` lists them)
  - 2026-12-17 LG 조사로 인해 한국의 산업 사이버 방어 체계가 면밀히 검토되고 있다 <https://www.darkreading.com/cyberattacks-data-breaches/lg-probe-south-korea-industrial-cyber-defenses-korean>
  - 2026-12-15 IBM Resets PQC Timeline, Moves Trust Roots Up <https://www.darkreading.com/cybersecurity-operations/ibm-resets-pqc-timeline-moves-trust-roots>
notes …se the feed and pivot to the named primaries instead. | 2026-11-23 run (2026-11-23T0355Z-intel): extract falls through to the metered reader rung; prefer the feed item text where it carries the story.

## fortinet-fortiguard-blog — FortiGuard Labs (Fortinet) — Threat Research [standard/active, new, lookback 168 h, bridge, rel B]
url https://www.fortinet.com/blog/threat-research · recipe `sitemap https://www.fortinet.com/blog/sitemap.xml --prefix https://www.fortinet.com/blog/threat-research/`
probe: new, 1 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items fortinet-fortiguard-blog` lists them) — an earlier fire's probe listed every unseen page: each lastmod moved on an old page, a revision or a re-save, so open one only where a revision would matter (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-16 from edge device to backdoor inside multi architecture vshell campaign <https://www.fortinet.com/blog/threat-research/from-edge-device-to-backdoor-inside-multi-architecture-vshell-campaign> [listed before: its lastmod moved, not a new post]
notes …m on the article page. | 2026-12-02 (platform review, v4.40): health_cmd is a sitemap scoped to the publication path, so plan_sweep probes this feedless source and source_health reads the same listing

## hackernews — The Hacker News [standard/active, new, lookback 168 h, rss, rel C]
url https://feeds.feedburner.com/TheHackersNews · feed https://feeds.feedburner.com/TheHackersNews
probe: new, 3 unseen in-window item(s), 4 already cited, 43 triaged and dropped by an earlier fire (`--items hackernews` lists them)
  - 2026-12-17 AI-Generated Attack on Bitcoin and Ethereum Cryptography Goes Public but Stays Impractical <https://thehackernews.com/2026/12/ai-generated-attack-on-bitcoin-and.html>
  - 2026-12-17 Google Agrees to Record $1 Billion FTC Settlement Over Gemini's Child Privacy Violations <https://thehackernews.com/2026/12/google-agrees-to-record-1-billion-ftc.html>
  - 2026-12-17 To Me, My PHP Admins! Get Ready for a Critical Security Release Coming December 17 <https://thehackernews.com/2026/12/to-me-my-php-admins-get-ready-for.html>
notes …pped at 50 items (about 3.5 days), shorter than a 148 h lookback; supplement with `url https://thehackernews.com/2026/10/` (monthly archive, not strictly newest-first) and read each post with extract.

## helpnetsecurity — Help Net Security [standard/active, new, lookback 168 h, rss, rel C]
url https://www.helpnetsecurity.com/ · feed https://www.helpnetsecurity.com/feed/ · recipe `sitemap https://www.helpnetsecurity.com/news-sitemap.xml`
probe: new, 1 unseen in-window item(s)
  - 2026-12-20 Week in review: Deloitte breach exposes staff data, NemesIIS attacks escalate to ransomware <https://www.helpnetsecurity.com/2026/12/20/week-in-review-deloitte-breach-exposes-staff-data-nemesiis-attacks-escalate-to-ransomware/> [covered? nemesiis → 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net (publisher not cited, dated after its last update)]
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## huntress — Huntress Labs [standard/active, new, lookback 168 h, rss, rel B]
url https://www.huntress.com/blog · feed https://www.huntress.com/blog/rss.xml
probe: new, 2 unseen in-window item(s), 2 already cited, 5 triaged and dropped by an earlier fire (`--items huntress` lists them)
  - 2026-12-14 Mac Endpoint Security: How It Works & Its Limits <https://www.huntress.com/blog/endpoint-security-in-a-macos-world>
  - 2026-12-14 Aurora Ransomware: From VPN Access to Encryption <https://www.huntress.com/blog/aurora-ransomware>
notes …dates inside; re-read it for later updates. | 2026-11-13 run: the RSS lags the site; after the feed, WebFetch https://www.huntress.com/blog (it showed the 2026-11-12 device-code post the feed lacked).

## intel471 — Intel 471 Blog [standard/active, new, lookback 168 h, rss, rel B]
url https://www.intel471.com/blog · feed https://www.intel471.com/blog/feed
probe: new, 1 unseen in-window item(s), 2 triaged and dropped by an earlier fire (`--items intel471` lists them)
  - 2026-12-16 How AI Is Changing What Makes CTI Credible <https://www.intel471.com/blog/how-ai-is-changing-what-makes-cti-credible>
notes …kly: the HTML blog listing did not expose post titles or dates to WebFetch; lead with the recorded rss_url (https://www.intel471.com/blog/feed) for discovery on this host rather than the listing page.

## kaspersky-securelist — Kaspersky Securelist (GReAT) [standard/active, new, lookback 168 h, rss, rel B]
url https://securelist.com/ · feed https://securelist.com/feed/
probe: new, 1 unseen in-window item(s), 4 triaged and dropped by an earlier fire (`--items kaspersky-securelist` lists them)
  - 2026-12-16 Pickle attacks: how threat actors use AI models and PyInstaller for stealthy code execution <https://securelist.com/python-pickle-exploitation/122317/>
notes …-intel): surfaced Operation ShadowCloud (GitDoor, GraphDoor; published as an entry) from the 168 h lookback; the AuditTeam/OpsAgent post of 2026-11-18 was read and dropped as outside the constituency.

## malware-news — malware.news [standard/active, new, lookback 168 h, rss, rel C]
url https://malware.news · feed https://malware.news/latest.rss
probe: new, 6 unseen in-window item(s), 24 triaged and dropped by an earlier fire (`--items malware-news` lists them) · the feed reaches back only to 2026-12-18T13:36Z: read the listing for what the source published between the lookback start and then
  - 2026-12-19 The DGA of Gutenberg <https://malware.news/t/the-dga-of-gutenberg/128479>
  - 2026-12-18 AT&T pays $59M to settle lawsuits over data breaches after hackers took 39M Social Security numbers and call logs <https://malware.news/t/at-t-pays-59m-to-settle-lawsuits-over-data-breaches-after-hackers-took-39m-social-security-numbers-and-call-logs/128466>
  - 2026-12-18 US State Department takes some systems offline following ‘potential security incident,’ internal memo shows <https://malware.news/t/us-state-department-takes-some-systems-offline-following-potential-security-incident-internal-memo-shows/128465>
  - 2026-12-18 Vulnerability in Perfex CRM software <https://malware.news/t/vulnerability-in-perfex-crm-software/128464>
  - 2026-12-18 Nodejs security advisory (AV26-1286) <https://malware.news/t/nodejs-security-advisory-av26-1286/128463>
  - 2026-12-18 Woolworths cyberattack: online shopping shut until 2027 after A$180 million sales hit <https://malware.news/t/woolworths-cyberattack-online-shopping-shut-until-2027-after-a-180-million-sales-hit/128462>
notes …atest.rss caps at 30 items and /c/news.rss fails; `?page=1..9` on latest.rss reaches back about a week (to 2026-10-02). | 2026-10-19 intel run S3: `feed https://malware.news/latest.rss?page=N 30` for N=1..3 reaches back to 2026-10-14 13:00 UTC; each topic summary carries the originating article link. | 2026-11-06 (S3): `feed ...latest.rss?page=N 30` for N=0..6 reaches back to 2026-10-29 12:35 UTC.

## schneier — Schneier on Security [standard/active, new, lookback 168 h, rss, rel C]
url https://www.schneier.com/blog/ · feed https://www.schneier.com/feed/atom/ · recipe `extract https://www.schneier.com/`
probe: new, 1 unseen in-window item(s), 6 triaged and dropped by an earlier fire (`--items schneier` lists them)
  - 2026-12-15 AI Recovers Typing from Audio <https://www.schneier.com/blog/archives/2026/12/ai-recovers-typing-from-audio.html>
notes …ainer, and the reader passes the feed through as raw XML, which the probe and `feed` now parse with dates (before, the reader fallback found no items). Where the reader is out too, read with WebFetch.

## securityaffairs — Security Affairs [standard/active, new, lookback 168 h, rss, rel C]
url https://securityaffairs.com/ · feed https://securityaffairs.com/feed
probe: new, 3 unseen in-window item(s), 28 triaged and dropped by an earlier fire (`--items securityaffairs` lists them)
  - 2026-12-20 Security Affairs newsletter Round 609 by Pierluigi Paganini – INTERNATIONAL EDITION <https://securityaffairs.com/206013/security/security-affairs-newsletter-round-609-by-pierluigi-paganini-international-edition.html>
  - 2026-12-20 Bot Farm Used US Residential IPs to Run 330,000 Fake iPhone Giveaway Scams <https://securityaffairs.com/205992/cyber-crime/bot-farm-used-us-residential-ips-to-run-330000-fake-iphone-giveaway-scams.html>
  - 2026-12-18 Commercial spyware vendor Candiru Used Zero-Click Exploit to Target WeChat Android Users <https://securityaffairs.com/205878/malware/commercial-spyware-vendor-candiru-used-zero-click-exploit-to-target-wechat-android-users.html>
notes …y outlet; always pivot to the primary advisory it links. Status stays active. | 2026-11-02 intel run (S3): rss_url pinned to https://securityaffairs.com/feed; `?paged=N` pages back ten items per page.

## securityweek — SecurityWeek [standard/active, new, lookback 168 h, rss, rel B]
url https://www.securityweek.com/ · feed https://www.securityweek.com/feed/
probe: new, 1 unseen in-window item(s), 2 already cited, 37 triaged and dropped by an earlier fire (`--items securityweek` lists them)
  - 2026-12-20 Mitel Details Eight Exploited MiCollab Flaws as CISA Sounds Alarm <https://www.securityweek.com/mitel-details-eight-exploited-micollab-flaws-as-cisa-sounds-alarm/> [covered? micollab → 2026-12-04/mitel-misa-2026-0015-micollab-and-mivb-svi-vulnerabilities (publisher not cited, dated after its last update); micollab → 2026-11-18/mitel-micollab-misa-2026-0012-awv-unauth-command-injection (publisher not cited, dated after its last update)]
notes …d is now rss with that feed; WebFetch stays the fallback for article bodies extract cannot read. | 2026-11-11 run note: the feed is only 10 items deep; a 146 h lookback needs WebFetch of the homepage.

## sygnia — Sygnia [standard/active, new, lookback 168 h, rss, rel B]
url https://www.sygnia.co/blog/ · feed https://www.sygnia.co/feed
probe: new, 1 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items sygnia` lists them)
  - 2026-12-14 Cyber Security Assessment Consulting: What It Covers <https://www.sygnia.co/blog/cyber-security-assessment-consulting/>
notes …12-03), so the record reads through its feed and the health check judges it from inside the container. The listing and sitemap still answer 403; read posts with extract or, where that fails, WebFetch.

## air-security — AIR Security [standard/candidate, new, lookback 168 h, bridge, rel B]
url https://www.air.security/blog · recipe `sitemap https://www.air.security/sitemap.xml --prefix https://www.air.security/blog-posts/`
probe: new, 1 unseen in-window item(s), 1 already cited, 1 triaged and dropped by an earlier fire (`--items air-security` lists them) — an earlier fire's probe listed every unseen page: each lastmod moved on an old page, a revision or a re-save, so open one only where a revision would matter (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-15 air sacr uadp report <https://www.air.security/blog-posts/air-sacr-uadp-report> [listed before: its lastmod moved, not a new post]
notes …: the health check reads it inside the container (health_cmd), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## theregister-security-feed — The Register, Security (discovery feed) [standard/active, new, lookback 168 h, rss, rel C]
url https://www.theregister.com/security/ · feed https://www.theregister.com/security/headlines.atom
probe: new, 1 unseen in-window item(s), 1 already cited, 44 triaged and dropped by an earlier fire (`--items theregister-security-feed` lists them)
  - 2026-12-17 Kids' card details caught up in HyperJar payment processor breach <https://www.theregister.com/security/2026/12/17/kids-card-details-caught-up-in-hyperjar-payment-processor-breach/5317049>
notes …strip tags, or WebFetch. | 2026-12-19 S3 on the 12-19 fire: article pages answer extract with a Tollbit redirect and no body. WebFetch on the tollbit.theregister.com redirect URL returned the article.

## stepsecurity-blog — StepSecurity [standard/active, new, lookback 168 h, bridge, rel B]
url https://www.stepsecurity.io/blog · feed https://www.stepsecurity.io/blog/rss.xml
probe: new, 1 unseen in-window item(s), 1 already cited, 2 triaged and dropped by an earlier fire (`--items stepsecurity-blog` lists them)
  - 2026-12-20 Twenty Pull Requests, Eleven Projects: How One Account Ran Code in gemini-cli's CI and in Vercel and Netlify Preview Builds <https://www.stepsecurity.io/blog/massimotest2028-pull-request-ci-attack>
notes …st 2026-10-28); use it instead of the dateless Webflow listing. | 2026-11-23 run (2026-11-23T0355Z-intel): feed pubDates are batch timestamps; judge an item date from the extracted page, not the feed.

## blick-ch — Blick [standard/active, new, lookback 168 h, rss, rel C]
url https://www.blick.ch/wirtschaft/ · feed https://www.blick.ch/schweiz/rss.xml
probe: new, 22 unseen in-window item(s), 7 triaged and dropped by an earlier fire (`--items blick-ch` lists them) · the feed reaches back only to 2026-12-18T14:03Z: read the listing for what the source published between the lookback start and then · the 1 with a security word in the title lead, newest first within each group
  - 2026-12-19 Sonne, Schnee und Cybercrime <https://www.blick.ch/schweiz/westschweiz/wallis/buchungsplattform-von-feratel-gehackt-touristiker-im-cyber-stress/n4dh3mp>
  - 2026-12-20 Leservideo zeigt die Unfallstelle <https://www.blick.ch/schweiz/graubuenden/parpan-gr-zwei-postautos-und-ein-pkw-in-crash-verwickelt/lqfdgd7>
  - 2026-12-20 10 Dinge, die du vor dem Weihnachts-Wochenende einkaufen musst <https://www.blick.ch/schweiz/was-vor-dem-weihnachtswochenende-in-den-einkaufswagen-muss/wetkn2j>
  - 2026-12-20 Anhänger durchbricht Zaun an der A1 bei Neuendorf SO <https://www.blick.ch/schweiz/mittelland/solothurn/unfall-auf-a1-bei-neuendorf-so-anhaenger-ueberschlaegt-sich/z8e7rh4>
  - … 18 more: `python3 tools/plan_sweep.py <run-id> --items blick-ch`
notes …review): from about 11:00Z every blick.ch path answered 403 to the container (all four feeds and news.xml), while the 04:52Z health sweep read the feed. WebFetch of https://www.blick.ch/schweiz/rss.xml returned the ten newest items with pubDate and link verbatim, so read the feed through WebFetch while the container is refused. Switch fetch_method to webfetch only if the 403 persists across fires.

## reversinglabs-blog — ReversingLabs (RL Blog, threat research) [standard/candidate, new, lookback 168 h, rss, rel B]
url https://www.reversinglabs.com/blog · feed https://www.reversinglabs.com/blog/rss.xml
probe: new, 1 unseen in-window item(s), 2 already cited, 1 triaged and dropped by an earlier fire (`--items reversinglabs-blog` lists them)
  - 2026-12-17 Spectra Analyze in Action: Decomposing BubbleLoader <https://www.reversinglabs.com/blog/spectra-analyze-in-action-decomposing-bubbleloader>
notes …a candidate: original malware and supply-chain research with detection guidance (the Turla Cereal follow-up); `feed https://www.reversinglabs.com/blog/rss.xml` returned dated items on 2026-11-20 (S3).

## okta-threat-intelligence — Okta Threat Intelligence (blog) [standard/candidate, new, lookback 168 h, rss, rel B]
url https://www.okta.com/blog/threat-intelligence/ · feed https://www.okta.com/blog/threat-intelligence.rss
probe: new, 2 unseen in-window item(s), 1 already cited
  - 2026-12-15 Gift card fraud actors use agents to probe for API misconfigurations | Threat Intelligence <https://www.okta.com/blog/threat-intelligence/ai-agent-led-attack-probed-api-misconfigurations/>
  - 2026-12-15 Agentic attacks target overprivileged clients, insecure OAuth grants | Threat Intelligence <https://www.okta.com/blog/threat-intelligence/agentic-attacks-target/>
notes …candidate, 168 h lookback) returned the 2026-11-23 disposable-email post. FETCH: `feed https://www.okta.com/blog/threat-intelligence.rss 10` works over https; rss_url and fetch_method set accordingly.

## plc2shell-limes — Limes Security GmbH (plc2shell.com) [standard/candidate, new, lookback 168 h, bridge, rel B]
url https://plc2shell.com/en/plc2shell-vulnerability/ · recipe `sitemap https://plc2shell.com/sitemap.xml`
probe: new, 7 unseen in-window item(s), 4 already cited, 1 triaged and dropped by an earlier fire (`--items plc2shell-limes` lists them) — an earlier fire's probe listed every unseen page: each lastmod moved on an old page, a revision or a re-save, so open one only where a revision would matter (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-17 plc2shell vulnerability <https://plc2shell.com/de/plc2shell-vulnerability/> [listed before: its lastmod moved, not a new post]
  - 2026-12-17 vendor tracker <https://plc2shell.com/en/plc2shell-vulnerability/vendor-tracker/> [listed before: its lastmod moved, not a new post]
  - 2026-12-17 vendor tracker <https://plc2shell.com/de/plc2shell-vulnerability/vendor-tracker/> [listed before: its lastmod moved, not a new post]
  - 2026-12-17 internet exposure <https://plc2shell.com/de/plc2shell-vulnerability/internet-exposure/> [listed before: its lastmod moved, not a new post]
  - 2026-12-17 threat intel <https://plc2shell.com/en/plc2shell-vulnerability/threat-intel/> [listed before: its lastmod moved, not a new post]
  - 2026-12-17 threat intel <https://plc2shell.com/de/plc2shell-vulnerability/threat-intel/> [listed before: its lastmod moved, not a new post]
  - 2026-12-16 changelog <https://plc2shell.com/de/plc2shell-vulnerability/changelog/> [listed before: its lastmod moved, not a new post]
notes …rgets. | 2026-12-07 (platform review, v4.96): health_cmd set so the planner probes this record mechanically, tested live: the sitemap lists its 8 pages with lastmod (the changelog and vendor tracker).

## trellix — Trellix Blogs [standard/active, rotation, lookback 168 h, bridge, rel B]
url https://www.trellix.com/blogs/
notes …th sweep filed a needs-content-fix repair order for a known wall. WebFetch reads outside the container, the health check now reports the record as webfetch-only, and extract stays worth a try first. | 2026-12-14 2026-12-14 (S3): extract of the blogs listing reads it (dates_in_text lists the newest post, 2026-12-08) while WebFetch now returns 403, so extract first; the webfetch-only mark was stale.

## eaton-works — Eaton Works (eaton-works.com) [standard/candidate, rotation, lookback 168 h, bridge, rel B]
url https://eaton-works.com
notes …Added 2026-12-12T0356Z-intel: primary for the God Mode at the Border immigration-systems disclosure. The homepage extract lists posts without hrefs; `fetch_source.py url --grep '<slug>' https://eaton-works.com/` returns the post path.

## f6-press-releases — F6 press releases (Russian incident-response vendor) [standard/candidate, rotation, lookback 168 h, bridge, rel B]
url https://www.f6.ru/media-center/press-releases/
notes …2026-11-21 added as a candidate: Original incident-response report of the first exploitation of Cisco Expressway CVE-2026-76466 (2026-11-18) with a log marker and stop-gap, which S1 and S3 both reached only through relays until `extract` read it. Russian; translate. | 2026-12-06 `extract https://www.f6.ru/media-center/press-releases/` (jina) lists Russian-dated releases inline.

## kela-cyber — KELA Cybercrime Threat Intelligence [standard/active, rotation, lookback 168 h, bridge, rel B]
url https://www.kelacyber.com/blog/ · recipe `extract https://www.kelacyber.com/blog/`
notes …ummariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled. | 2026-12-12 2026-12-12 intel run: the sitemap health_cmd now answers HTTP 404 (the academy sitemap path was removed); health_cmd is now the extract of the dated blog listing https://www.kelacyber.com/blog/, which reads with trafilatura-direct and lists each post with its date.

## lava-security — Lava Security (lava.security) [standard/candidate, rotation, lookback 168 h, bridge, rel B]
url https://lava.security/blog
notes …Added 2026-12-18T0355Z-intel: first-hand honeypot account of FortiWeb CVE-2026-142383 exploitation and post-exploitation (2026-12-16). No feed found; extract of the blog listing prints post dates and titles, article pages read cleanly with extract. Low cadence (four posts in December).

## mozilla-ca-compliance-bugzilla — Mozilla CA Certificate Compliance (Bugzilla) [standard/candidate, rotation, lookback 168 h, bridge, rel A]
url https://bugzilla.mozilla.org/rest/bug?product=CA%20Program&component=CA%20Certificate%20Compliance&order=changeddate%20DESC&limit=10&include_fields=id,summary,last_change_time,status
notes …A incident titles) with no security vocabulary the health check recognises; the recipe itself reads (it fed the eMudhra update). Not a dead source. | 2026-11-13 (2026-11-13T0256Z-intel): content_scope general-news: the REST rows are CA incident titles (PKI vocabulary, not the generic security terms the relevance floor counts); the recipe reads dated rows, relevance is judged by the research sweep.

## nethemba — Nethemba [standard/candidate, rotation, lookback 168 h, bridge, rel B]
url https://nethemba.com · feed https://nethemba.com/feed/
probe: stale-feed — 2026-10-19
notes …osts. | 2026-12-17 2026-12-17T0355Z-intel: every transport failed (direct connection reset by peer, trafilatura no body, jina pool out of credit); feed and article pages unreachable this fire. Re-probe next fire. | 2026-12-19 2026-12-19T0355Z-intel: health sweep read relevant content by direct transport again (previous fire: every transport failed), so fetch_method restored from blocked to bridge.

## nict-cynex-lettice — NICT CYNEX (LETTICE threat-intelligence analysis team) [standard/candidate, rotation, lookback 168 h, bridge, rel A]
url https://cynex.nict.go.jp/library/
notes …(2026-11-01T1312Z-audit): G3 recipe: `extract` and WebFetch return a JS shell; only `jina https://cynex.nict.go.jp/library/` returns the dated item list, so this source spends reader credit. | 2026-11-16 (intel): `python3 tools/fetch_source.py url https://cynex.nict.go.jp/js/data/library-results.json --direct` returns the full dated item list without reader credit; newest item then was 2026-10-13.

## onlinereports — OnlineReports (onlinereports.ch, Basel regional news) [standard/candidate, rotation, lookback 168 h, bridge, rel B]
url https://onlinereports.ch
notes …Added 2026-12-19T0355Z-intel: first outlet with the University of Basel statement and the Basel-Landschaft cantonal-administration incident; regional public-body incidents of Basel-Stadt and Basel-Landschaft. Reads with extract.

## spycloud-labs — SpyCloud Labs (spycloud.com blog) [standard/candidate, rotation, lookback 168 h, bridge, rel B]
url https://spycloud.com/blog/
notes …sis of exposed ARTEX operator servers (the only technical record of the US Agriculture Department intrusion chain). No feed: the listing page reads with extract (about 67 kB, items without dates), so drill each post and take its date from the post. Fits infostealer, stolen-token and AI-driven intrusion research. | 2026-12-10 fetch_method bridge: read with fetch_source.py extract on the listing URL

## striga-research — Striga research blog (striga.ai) [standard/candidate, rotation, lookback 168 h, bridge, rel B]
url https://www.striga.ai/research
notes …Added 2026-12-12T0356Z-intel: primary for the Apache httpd h2oodwink write-up (CVE-2026-137827) with a full exploit chain and timeline; reads with extract.

## Active-threat press watch (run by the planner: Google News US edition, en, the window only)
English headlines naming the actors, campaigns, malware and tools the window's threat, incident and research entries carry most (searched: Akira, Shahid Kaveh, CyberAv3ngers, PLUME CASTLE, FLASHHILL, COLDSTART, ARTEX, Cairn, Ven0m, Storm-0940). Each is a candidate development on a covered story: drill a line only for what its entry lacks (a new victim or victim class, a new vector, CVE or capability, an authority statement or attribution), claim it first and pivot to the primary (the authority, the lab, the victim). A line that names a government or critical-infrastructure victim gets a ledger note with its disposition.
90 article(s) an earlier fire's agents already saw are left out.
2026-12-20 12:13Z | Rescana | rescana.com | ARTEX and agentic AI supply chain attacks: what third-party risk teams need to change
2026-12-20 10:30Z | WSJ | wsj.com | Exclusive | How Artex Became the Open-Source Weapon for Global Hackers → https://www.wsj.com/tech/cybersecurity/how-artex-became-the-open-source-weapon-for-global-hackers-543613fc
2026-12-15 08:00Z | Atos | atos.ai | Dissecting ARTEX: Encrypted PHP webshells recovered from real-world intrusions
2026-12-14 23:13Z | Scripps News | scrippsnews.com | FBI shuts down $400 million Akira ransomware operation
2026-12-14 14:06Z | Eurojust | eurojust.europa.eu | Targeted action against Akira: a global ransomware threat
2026-12-14 10:00Z | NBC News | nbcnews.com | How AI program Artex is supercharging cyberattacks around the world (not among the 2303 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-14 08:57Z | Infosecurity Magazine | infosecurity-magazine.com | Scores of US Government Sites Compromised by NemesIIS and ARTEX [covered? nemesiis → 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net (older than its last update)]

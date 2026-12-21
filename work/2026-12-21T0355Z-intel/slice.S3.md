# Your mission (S3)

Which primary technical research in-window changes how a defender reasons about a technique class? Which malware analyses carry detection-relevant behavior? Which new clusters or attribution shifts came from telemetry-holding labs? Did a periodic or annual report land (flag `ANNUAL REPORT — {name}`)? What did the English press report in-window about the actors, campaigns, malware and tools the brief carries most (the planner's active-threat press watch closing `slice.S3.md`, v4.114), and does any line add a victim, vector, capability, authority statement or attribution the entry lacks? Shape: lab write-ups read in full (never the digest), original investigative reporting. A repackaging of another lab's finding is a lead to that lab.

# Slice S3 — 21 records (window 26 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row). An item marked `[covered? <term> → <entry>]` names a story that in-window entry carries (its parenthesis: whether the entry cites this publisher, and whether the item is dated after the entry's last update, v4.122): open it only when its title promises a development the entry lacks, which an uncited publisher or a later date makes likely (`coverage_lookup.py check` prints the entry), and when the term is a false match, triage it as new. A mark reading `<CVE> (older entry)` names an entry outside the coverage window that carries the CVE: news on it is most likely a development, an update record on that entry when it clears PD-11.

## csa-labs — Cloud Security Alliance — Lab Space (Research Notes) [standard/active, new, lookback 26 h, bridge, rel C]
url https://labs.cloudsecurityalliance.org/research/ · recipe `sitemap https://labs.cloudsecurityalliance.org/news-sitemap.xml --prefix https://labs.cloudsecurityalliance.org/research/`
probe: new, 8 unseen in-window item(s)
  - 2026-12-20 Frontier Ready Daily - 20 December 2026 <https://labs.cloudsecurityalliance.org/research/frontier-ready-daily-20261220/>
  - 2026-12-20 CISO Daily Briefing - December 20, 2026 <https://labs.cloudsecurityalliance.org/research/alt-ciso-briefing-2026-12-20/>
  - 2026-12-20 CISO Daily Briefing - 2026-12-20 <https://labs.cloudsecurityalliance.org/research/ciso-daily-briefing-20261220/>
  - 2026-12-20 Three Labs, Three Gated Cyber Models: Titanium and Defensive Concentration <https://labs.cloudsecurityalliance.org/research/csa-research-note-gated-cyber-models-titanium-concentration/>
  - 2026-12-20 ENISA&#039;s AI-Powered Threats Advisory: What NIS2 Entities Should Say <https://labs.cloudsecurityalliance.org/research/csa-research-note-enisa-ai-powered-threats-advisory-consulta/>
  - 2026-12-20 LiteLLM&#039;s December Advisories: Any Virtual Key to Gateway Admin <https://labs.cloudsecurityalliance.org/research/csa-research-note-litellm-december-advisories-admin-takeover/>
  - 2026-12-20 Mitel MiCollab and MiVB SVI: Eight Exploited Unified Communications Flaws <https://labs.cloudsecurityalliance.org/research/csa-research-note-mitel-micollab-mivb-svi-exploitation-20261/> [covered? mitel micollab → 2026-12-04/mitel-misa-2026-0015-micollab-and-mivb-svi-vulnerabilities (publisher not cited, dated after its last update)]
  - 2026-12-20 The Com Moves Into the Tenant: Identity-Centric Cloud Extortion <https://labs.cloudsecurityalliance.org/research/csa-research-note-com-identity-extortion-cloud-lateral-movem/>
notes …e health check reads it inside the container (extract+direct), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## cyberscoop — CyberScoop [standard/active, new, lookback 26 h, rss, rel B]
url https://cyberscoop.com/ · feed https://cyberscoop.com/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-20 Senate GOP signals Davies’ nomination for national cyber director is dead <https://cyberscoop.com/senate-adjourns-without-vote-kirsten-davies-national-cyber-director/>
notes …26-09-29: rss_url pinned to https://cyberscoop.com/feed/ (fetch_method is rss but the feed lived only in the notes, so it never reached the research slice). (2026-09-29 operator-directed setup review)

## helpnetsecurity — Help Net Security [standard/active, new, lookback 26 h, rss, rel C]
url https://www.helpnetsecurity.com/ · feed https://www.helpnetsecurity.com/feed/ · recipe `sitemap https://www.helpnetsecurity.com/news-sitemap.xml`
probe: new, 3 unseen in-window item(s)
  - 2026-12-21 GitHub AI Scan now flags weak cryptography by default <https://www.helpnetsecurity.com/2026/12/21/github-ai-scan-cryptography-default/>
  - 2026-12-20 Anthropic releases Rattle, a Rust-like language, for when AI writes most code <https://www.helpnetsecurity.com/2026/12/21/anthropic-rattle-language-available/>
  - 2026-12-20 Week in review: Deloitte breach exposes staff data, NemesIIS attacks escalate to ransomware <https://www.helpnetsecurity.com/2026/12/20/week-in-review-deloitte-breach-exposes-staff-data-nemesiis-attacks-escalate-to-ransomware/> [covered? nemesiis → 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net (publisher not cited, older than its last update)]
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## malware-news — malware.news [standard/active, new, lookback 26 h, rss, rel C]
url https://malware.news · feed https://malware.news/latest.rss
probe: new, 7 unseen in-window item(s)
  - 2026-12-21 ISC Stormcast For Monday, December 21st, 2026 https://isc.sans.edu/podcastdetail/10226, (Mon, Dec 21st) <https://malware.news/t/isc-stormcast-for-monday-december-21st-2026-https-isc-sans-edu-podcastdetail-10226-mon-dec-21st/128498>
  - 2026-12-20 Senate sends Trump bill to extend contentious foreign surveillance program through June <https://malware.news/t/senate-sends-trump-bill-to-extend-contentious-foreign-surveillance-program-through-june/128497>
  - 2026-12-20 Senate leaves Trump’s pick for national cyber director unconfirmed <https://malware.news/t/senate-leaves-trump-s-pick-for-national-cyber-director-unconfirmed/128496>
  - 2026-12-20 Can You Trust AI Malware Reports? <https://malware.news/t/can-you-trust-ai-malware-reports/128495>
  - 2026-12-20 김수키(Kimsuky) 북중 정상회담 설문지로 위장한 LNK 기반 악성코드 분석 <https://malware.news/t/kimsuky-lnk/128494>
  - 2026-12-20 Introducing Cavalier’s New Threat Feeds: Deep Dive into ARTEX and Other Offensive AI Frameworks <https://malware.news/t/introducing-cavalier-s-new-threat-feeds-deep-dive-into-artex-and-other-offensive-ai-frameworks/128493>
  - 2026-12-20 The DGA of Chihi / SaleStat <https://malware.news/t/the-dga-of-chihi-salestat/128492>
notes …N=1..3 reaches back to 2026-10-14 13:00 UTC; each topic summary carries the originating article link. | 2026-11-06 (S3): `feed ...latest.rss?page=N 30` for N=0..6 reaches back to 2026-10-29 12:35 UTC.

## sans-isc — SANS Internet Storm Center [standard/active, new, lookback 26 h, rss, rel B]
url https://isc.sans.edu/diaryarchive.html · feed https://isc.sans.edu/rssfeed.xml · recipe `feed https://isc.sans.edu/rssfeed.xml 10`
probe: new, 1 unseen in-window item(s)
  - 2026-12-21 ISC Stormcast For Monday, December 21st, 2026 https://isc.sans.edu/podcastdetail/10226, (Mon, Dec 21st) <https://isc.sans.edu/diary/rss/33642>
notes …26-11-27 block was transient; recipe unchanged. | 2026-12-14 2026-12-14 (S3): extract of isc.sans.edu diary pages returns an Access Restricted block page from this container; WebFetch reads the diary.

## securityaffairs — Security Affairs [standard/active, new, lookback 26 h, rss, rel C]
url https://securityaffairs.com/ · feed https://securityaffairs.com/feed
probe: new, 4 unseen in-window item(s)
  - 2026-12-20 SECURITY AFFAIRS AI-CYBERSECURITY NEWSLETTER ROUND 13 <https://securityaffairs.com/206045/ai/security-affairs-ai-cybersecurity-newsletter-round-13.html>
  - 2026-12-20 SECURITY AFFAIRS MALWARE NEWSLETTER ROUND 127 <https://securityaffairs.com/206032/malware/security-affairs-malware-newsletter-round-127.html>
  - 2026-12-20 Security Affairs newsletter Round 609 by Pierluigi Paganini – INTERNATIONAL EDITION <https://securityaffairs.com/206013/security/security-affairs-newsletter-round-609-by-pierluigi-paganini-international-edition.html>
  - 2026-12-20 Bot Farm Used US Residential IPs to Run 330,000 Fake iPhone Giveaway Scams <https://securityaffairs.com/205992/cyber-crime/bot-farm-used-us-residential-ips-to-run-330000-fake-iphone-giveaway-scams.html>
notes …y outlet; always pivot to the primary advisory it links. Status stays active. | 2026-11-02 intel run (S3): rss_url pinned to https://securityaffairs.com/feed; `?paged=N` pages back ten items per page.

## securityweek — SecurityWeek [standard/active, new, lookback 26 h, rss, rel B]
url https://www.securityweek.com/ · feed https://www.securityweek.com/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-20 Mitel Details Eight Exploited MiCollab Flaws as CISA Sounds Alarm <https://www.securityweek.com/mitel-details-eight-exploited-micollab-flaws-as-cisa-sounds-alarm/> [covered? micollab → 2026-12-04/mitel-misa-2026-0015-micollab-and-mivb-svi-vulnerabilities (publisher not cited, dated after its last update)]
notes …d is now rss with that feed; WebFetch stays the fallback for article bodies extract cannot read. | 2026-11-11 run note: the feed is only 10 items deep; a 146 h lookback needs WebFetch of the homepage.

## therecord — The Record (Recorded Future News) [standard/active, new, lookback 26 h, rss, rel B]
url https://therecord.media/ · feed https://therecord.media/feed · recipe `sitemap https://therecord.media/sitemaps/page-1.xml --prefix https://therecord.media/`
probe: new, 2 unseen in-window item(s) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-20 senate approves fisa renewal sending it to trump <https://therecord.media/senate-approves-fisa-renewal-sending-it-to-trump>
  - 2026-12-20 cyber czar nominee in jeopardy as congress adjourns <https://therecord.media/cyber-czar-nominee-in-jeopardy-as-congress-adjourns>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## stepsecurity-blog — StepSecurity [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.stepsecurity.io/blog · feed https://www.stepsecurity.io/blog/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-20 Twenty Pull Requests, Eleven Projects: How One Account Ran Code in gemini-cli's CI and in Vercel and Netlify Preview Builds <https://www.stepsecurity.io/blog/massimotest2028-pull-request-ci-attack>
notes …st 2026-10-28); use it instead of the dateless Webflow listing. | 2026-11-23 run (2026-11-23T0355Z-intel): feed pubDates are batch timestamps; judge an item date from the extracted page, not the feed.

## blick-ch — Blick [standard/active, new, lookback 26 h, rss, rel C]
url https://www.blick.ch/wirtschaft/ · feed https://www.blick.ch/schweiz/rss.xml
probe: new, 13 unseen in-window item(s)
  - 2026-12-20 Was hinter den Pfefferspray-Attacken steckt <https://www.blick.ch/schweiz/zuerich/was-hinter-den-pfefferspray-attacken-im-warehouse-steckt/rlkxfnw>
  - 2026-12-20 Hier schlägt die Pfefferspray-Bande zu <https://www.blick.ch/schweiz/videoaufnahmen-zeigen-bande-bei-pfefferspray-attacke-im-warehouse/1ch3ezb>
  - 2026-12-20 Ausgesperrt und doch willkommen <https://www.blick.ch/schweiz/nazi-hans-ulrich-rudel-durfte-fuer-bankgeschaefte-in-die-schweiz/3v1zdc2>
  - … 10 more: `python3 tools/plan_sweep.py <run-id> --items blick-ch`
notes …l returned the ten newest items with pubDate and link verbatim, so read the feed through WebFetch while the container is refused. Switch fetch_method to webfetch only if the 403 persists across fires.

## opensourcemalware — OpenSourceMalware [standard/active, new, lookback 26 h, rss, rel B]
url https://opensourcemalware.com/blog · feed https://opensourcemalware.com/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-21 Vercel and Netlify Preview Builds Ran Attacker Code Without a Merge <https://opensourcemalware.com/blog/github-attack-google-supabase>
notes …tHub data (the OVHcloud CLI release-asset replacement of 2026-10-19 rests on its analysis); feed https://opensourcemalware.com/rss.xml verified. Candidate: promote to active after 3 contributing runs.

## trellix — Trellix Blogs [standard/active, rotation, lookback 49 h, bridge, rel B]
url https://www.trellix.com/blogs/
notes …th sweep filed a needs-content-fix repair order for a known wall. WebFetch reads outside the container, the health check now reports the record as webfetch-only, and extract stays worth a try first. | 2026-12-14 2026-12-14 (S3): extract of the blogs listing reads it (dates_in_text lists the newest post, 2026-12-08) while WebFetch now returns 403, so extract first; the webfetch-only mark was stale.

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

## onlinereports — OnlineReports (onlinereports.ch, Basel regional news) [standard/candidate, rotation, lookback 26 h, bridge, rel B]
url https://onlinereports.ch
notes …Added 2026-12-19T0355Z-intel: first outlet with the University of Basel statement and the Basel-Landschaft cantonal-administration incident; regional public-body incidents of Basel-Stadt and Basel-Landschaft. Reads with extract.

## Active-threat press watch (run by the planner: Google News US edition, en, the window only)
English headlines naming the actors, campaigns, malware and tools the window's threat, incident and research entries carry most (searched: Akira, Shahid Kaveh, CyberAv3ngers, PLUME CASTLE, FLASHHILL, COLDSTART, ARTEX, Cairn, Storm-0940, UNC7228). Each is a candidate development on a covered story: drill a line only for what its entry lacks (a new victim or victim class, a new vector, CVE or capability, an authority statement or attribution), claim it first and pivot to the primary (the authority, the lab, the victim). A line that names a government or critical-infrastructure victim gets a ledger note with its disposition.
30 article(s) an earlier fire's agents already saw are left out.
2026-12-21 02:45Z | The 420.in | the420.in | ​AI security tool ARTEX repurposed by cybercriminals for global attacks → https://the420.in/ai-security-tool-artex-repurposed-by-cybercriminals-for-global-attacks/
2026-12-21 00:57Z | PYMNTS.com | pymnts.com | AI-Powered Cyberattacks Surge Due to Artex Security Tool → https://www.pymnts.com/cybersecurity/2026/ai-powered-cyberattacks-surge-due-to-artex-security-tool/
2026-12-21 00:35Z | BigGo Finance | finance.biggo.com | Open-Source AI Hacking Tool Artex Drives Surge in Global Bank Cyberattacks
2026-12-21 00:23Z | Chosunbiz | biz.chosun.com | Open-source AI security tool Artex fuels global cyberattacks
2026-12-20 21:10Z | 아시아경제 | asiae.co.kr | AI Security Assessment Tool 'Artex' Spreads; Around 290 Organizations in 60 Countries Hacked (not among the 396 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-20 20:49Z | news.sbs.co.kr | news.sbs.co.kr | Security Testing Tool 'Artex' Emerges as Main Weapon for Global AI Hacking (not among the 127 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-20 18:15Z | 재경일보 | news.jkn.co.kr | AI hacking tool ARTEX spreads, attacking 290 sites in 60 countries → https://news.jkn.co.kr/editions/english/post/1181613
2026-12-20 14:53Z | Rescana | rescana.com | ARTEX and agentic AI supply chain attacks: what third-party risk teams need to change

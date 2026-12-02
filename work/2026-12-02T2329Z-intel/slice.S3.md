# Your mission (S3)

Which primary technical research in-window changes how a defender reasons about a technique class? Which malware analyses carry detection-relevant behavior? Which new clusters or attribution shifts came from telemetry-holding labs? Did a periodic or annual report land (flag `ANNUAL REPORT — {name}`)? Shape: lab write-ups read in full (never the digest), original investigative reporting. A repackaging of another lab's finding is a lead to that lab.

# Slice S3 — 21 records (window 24 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row).

## citizen-lab — Citizen Lab [standard/active, new, lookback 69 h, bridge, rel B]
url https://citizenlab.ca/category/research/ · feed https://citizenlab.ca/feed/ · recipe `extract https://citizenlab.ca/research/`
probe: new, 1 unseen in-window item(s)
  - 2026-12-02 Chinese Police Contacted Members of WeChat Group Discussing Melbourne Vigil <https://citizenlab.ca/chinese-police-contacted-members-of-wechat-group-discussing-melbourne-vigil/>
notes … bridge so the health probe reads the research listing through health_cmd (`extract https://citizenlab.ca/research/`), which names the reports; the feed stays in rss_url as a secondary discovery path.

## cyberscoop — CyberScoop [standard/active, new, lookback 24 h, rss, rel B]
url https://cyberscoop.com/ · feed https://cyberscoop.com/feed/
probe: new, 1 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items cyberscoop` lists them)
  - 2026-12-02 House Dems foreshadow an aggressive tone on AI, regulation <https://cyberscoop.com/house-democrats-ai-regulation-agentic-hacks-hearing/>
notes …26-09-29: rss_url pinned to https://cyberscoop.com/feed/ (fetch_method is rss but the feed lived only in the notes, so it never reached the research slice). (2026-09-29 operator-directed setup review)

## darkreading — Dark Reading [standard/active, new, lookback 24 h, rss, rel C]
url https://www.darkreading.com/rss.xml
probe: new, 2 unseen in-window item(s), 2 triaged and dropped by an earlier fire (`--items darkreading` lists them)
  - 2026-12-02 Hugging Face Kills 3,500 Pages Pushing Fake Game Cheats <https://www.darkreading.com/cyber-risk/hugging-face-kills-3500-pages-fake-game-cheats>
  - 2026-12-02 Fast But Noisy CyberStrikeAI-Assisted Attack Hits ISP <https://www.darkreading.com/vulnerabilities-threats/fast-but-noisy-cyberstrikeai-attack-isp>
notes …se the feed and pivot to the named primaries instead. | 2026-11-23 run (2026-11-23T0355Z-intel): extract falls through to the metered reader rung; prefer the feed item text where it carries the story.

## helpnetsecurity — Help Net Security [standard/active, new, lookback 24 h, webfetch, rel C]
url https://www.helpnetsecurity.com/ · feed https://www.helpnetsecurity.com/feed/
probe: partial, 0 unseen in-window item(s), 10 triaged and dropped by an earlier fire (`--items helpnetsecurity` lists them) — every item the feed holds is cited or triaged, but it reaches back only to 2026-12-02T08:55Z · the feed reaches back only to 2026-12-02T08:55Z: read the listing for what the source published between the lookback start and then
notes …intel): front-page `extract` still returns raw HTML; match the dated hrefs with a regex. | 2026-12-02 2026-12-02 (platform review, v4.40): rss_url set from feed autodiscovery, so the probe reads this record every fire instead of waiting for rotation (10 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## huntress — Huntress Labs [standard/active, new, lookback 24 h, rss, rel B]
url https://www.huntress.com/blog · feed https://www.huntress.com/blog/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-02 AD RMS Part 3: The Forgery Crosses the Trust <https://www.huntress.com/blog/ad-rms-the-forgery-crosses-the-trust>
notes …dates inside; re-read it for later updates. | 2026-11-13 run: the RSS lags the site; after the feed, WebFetch https://www.huntress.com/blog (it showed the 2026-11-12 device-code post the feed lacked).

## kela-cyber — KELA Cybercrime Threat Intelligence [standard/active, new, lookback 24 h, webfetch, rel B]
url https://www.kelacyber.com/blog/ · recipe `sitemap https://www.kelacyber.com/resources/academy/sitemaps/sitemap-blog.xml --prefix https://www.kelacyber.com/blog/`
probe: new, 56 unseen in-window item(s), 4 triaged and dropped by an earlier fire (`--items kela-cyber` lists them) — 56 pages carry the lastmod 2026-12-02, a site-wide re-save rather than 56 new posts: take each post's date from the listing page before triaging (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date) · the feed reaches back only to 2026-12-02T20:43Z: read the listing for what the source published between the lookback start and then
  - 2026-12-02 2025 cyber threats by the numbers <https://www.kelacyber.com/blog/2025-cyber-threats-by-the-numbers/>
  - 2026-12-02 token hijack the drift salesforce breach that shook saas <https://www.kelacyber.com/blog/token-hijack-the-drift-salesforce-breach-that-shook-saas/>
  - 2026-12-02 faq the cisos guide to a proactive national cybersecurity awareness month <https://www.kelacyber.com/blog/faq-the-cisos-guide-to-a-proactive-national-cybersecurity-awareness-month/>
  - … 53 more: `python3 tools/plan_sweep.py <run-id> --items kela-cyber`
notes …sts the research titles (undated) and each report reads with `extract`. | 2026-10-25 (S3): the research listing is undated; per-post `extract` carries the date; report bodies are gated landing pages with only key findings. | 2026-12-02 (platform review, v4.40): health_cmd is a sitemap scoped to the publication path, so plan_sweep probes this feedless source and source_health reads the same listing

## malware-news — malware.news [standard/active, new, lookback 24 h, rss, rel C]
url https://malware.news · feed https://malware.news/latest.rss
probe: new, 1 unseen in-window item(s), 29 triaged and dropped by an earlier fire (`--items malware-news` lists them) · the feed reaches back only to 2026-12-02T11:45Z: read the listing for what the source published between the lookback start and then
  - 2026-12-02 The Saudi and UAE 2027 Cyber Compliance Calendar: NCA, SAMA, UAE IAS <https://malware.news/t/the-saudi-and-uae-2027-cyber-compliance-calendar-nca-sama-uae-ias/127852>
notes …atest.rss caps at 30 items and /c/news.rss fails; `?page=1..9` on latest.rss reaches back about a week (to 2026-10-02). | 2026-10-19 intel run S3: `feed https://malware.news/latest.rss?page=N 30` for N=1..3 reaches back to 2026-10-14 13:00 UTC; each topic summary carries the originating article link. | 2026-11-06 (S3): `feed ...latest.rss?page=N 30` for N=0..6 reaches back to 2026-10-29 12:35 UTC.

## securityweek — SecurityWeek [standard/active, new, lookback 24 h, rss, rel B]
url https://www.securityweek.com/ · feed https://www.securityweek.com/feed/
probe: partial, 0 unseen in-window item(s), 10 triaged and dropped by an earlier fire (`--items securityweek` lists them) — every item the feed holds is cited or triaged, but it reaches back only to 2026-12-02T08:15Z · the feed reaches back only to 2026-12-02T08:15Z: read the listing for what the source published between the lookback start and then
notes …0-25T1308Z-audit): source_health needs-content-fix (extract of the homepage returns widget text only); the WordPress feed https://www.securityweek.com/feed/ reads direct with dated items, so the record is now rss with that feed; WebFetch stays the fallback for article bodies extract cannot read. | 2026-11-11 run note: the feed is only 10 items deep; a 146 h lookback needs WebFetch of the homepage.

## therecord — The Record (Recorded Future News) [standard/active, new, lookback 24 h, webfetch, rel B]
url https://therecord.media/ · feed https://therecord.media/feed
probe: new, 1 unseen in-window item(s), 4 triaged and dropped by an earlier fire (`--items therecord` lists them) · the feed reaches back only to 2026-12-02T15:45Z: read the listing for what the source published between the lookback start and then
  - 2026-12-02 Flock announces major staff reduction amid ongoing backlash <https://therecord.media/flock-safety-cameras-layoffs>
notes …ed for the newest 5, WebSearch for the rest; article slugs are not derivable from titles. | 2026-12-02 2026-12-02 (platform review, v4.40): rss_url set from feed autodiscovery, so the probe reads this record every fire instead of waiting for rotation (5 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## unit42 — Palo Alto Networks Unit 42 [standard/active, new, lookback 24 h, rss, rel B]
url https://unit42.paloaltonetworks.com/ · feed https://unit42.paloaltonetworks.com/feed/
probe: new, 1 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items unit42` lists them)
  - 2026-12-02 Perspectives on the Cryptographic Threat Horizon <https://unit42.paloaltonetworks.com/cryptographic-threat-horizon/>
notes …-12-01: the CyberAv3ngers OT staging analysis (2026-11-30) reads in full with `extract` and is the primary of the published entry 2026-12-01/unit42-cyberav3ngers-tgr-sta-1128-vps-staging-exposed-plcs.

## theregister-security-feed — The Register, Security (discovery feed) [standard/active, new, lookback 24 h, rss, rel C]
url https://www.theregister.com/security/ · feed https://www.theregister.com/security/headlines.atom
probe: new, 2 unseen in-window item(s), 4 triaged and dropped by an earlier fire (`--items theregister-security-feed` lists them)
  - 2026-12-02 NSA pushes post-quantum cryptography, but quantum computers not the cause <https://www.theregister.com/security/2026/12/02/nsa-pushes-post-quantum-cryptography-but-quantum-computers-not-the-cause/5314095>
  - 2026-12-02 It only took 13 minutes for miscreants with AI agents to compromise an ISP's servers <https://www.theregister.com/security/2026/12/02/it-only-took-13-minutes-for-miscreants-with-ai-agents-to-compromise-an-isps-servers/5314087>
notes …s the article body (confirmed on four articles). | 2026-11-24 intel fire (v4.25): `extract` of article pages returns navigation chrome only; read articles with `url <URL>` and strip tags, or WebFetch.

## accenture-apex-labs — Accenture APEX Labs (cyber-intelligence reports) [standard/candidate, rotation, lookback 24 h, bridge, rel B]
url https://accenture.github.io/cyber-intelligence/micollab-exploitation/
notes …timeline, primary for the 2026-11-26 report that Mitel MiCollab MISA-2026-0012 was exploited before its advisory; reads cleanly with `extract <URL>`; the site listing was not read. | 2026-12-02 2026-12-02 run: the ARTEX-style financial-sector intrusion report is the primary of a new incident entry (second contributing run); the listing has no dates, so take the date from extract of the report URL.

## ahnlab-asec — AhnLab ASEC [standard/active, rotation, lookback 24 h, webfetch, rel B]
url https://asec.ahnlab.com/en/
notes …the better listing recipe; per-post `extract` is also served via the reader. | 2026-11-12 (S3): per-post `extract` fails while the jina pool is dead (HTTP 402); WebFetch reads both the listing and the post body. | 2026-11-12 (2026-11-12T0255Z-intel): bridge and extract return nothing while the jina pool is dead; WebFetch reads the listing and post bodies, so the record stays fetch_method webfetch.

## apiiro-research — Apiiro (application security research blog) [standard/candidate, rotation, lookback 24 h, bridge, rel B]
url https://apiiro.com/blog/
notes …2026-11-08 run 2026-11-08T0256Z-intel: added as candidate. First-party measurement research on coding-agent secret exposure (the Claude Code settings.local.json study of 2026-11-05); reads with `extract`; no feed found.

## blick-ch — Blick [standard/active, rotation, lookback 24 h, rss, rel C]
url https://www.blick.ch/wirtschaft/ · feed https://www.blick.ch/schweiz/rss.xml
probe: failed — feed unreadable: direct=(upstream HTTP 403 (Akamai refuses this container's egress, as on cisa.gov: read the page or feed with WebFetch, the reader outside the container)); jina returned no items
  the host refuses this container: read the listing with `fetch_source.py extract <url>` once, and where that is refused too, with `WebFetch` (the reader outside the container, outbound-links template)
notes …review): from about 11:00Z every blick.ch path answered 403 to the container (all four feeds and news.xml), while the 04:52Z health sweep read the feed. WebFetch of https://www.blick.ch/schweiz/rss.xml returned the ten newest items with pubDate and link verbatim, so read the feed through WebFetch while the container is refused. Switch fetch_method to webfetch only if the 403 persists across fires.

## dfirreport — The DFIR Report [standard/active, rotation, lookback 24 h, rss, rel B]
url https://thedfirreport.com/ · feed https://thedfirreport.com/feed/
probe: stale-feed — 2026-08-24
notes …ange. Low cadence (~1-2/month) is the publisher's pace, not a fetch failure; drill the per-article URL via webfetch for full body. | 2026-10-24 (main): source_health flagged stale-content at the default 60 days; publisher cadence of roughly one to two posts a month (newest 2026-08-24, 61 days); the extract listing and feed read fine, so a longer staleness limit fits; max_staleness_days set to 120.

## dream-research — Dream Research [standard/active, rotation, lookback 24 h, bridge, rel B]
url https://dreamgroup.com/blog
notes …osed attacker infrastructure; its 2026-10-27 post on the PHP2Shell plus Fragnesia chain against firewall appliances is cited by the PHP2Shell and Fragnesia entries. No feed found; `extract` reads the blog listing and each post. Candidate: promote to active after 3 contributing runs. | 2026-10-30 (2026-10-30T0255Z-intel): promoted to active, cited by published entries from at least 3 distinct runs.

## elttam-blog — elttam (security research blog) [standard/candidate, rotation, lookback 24 h, bridge, rel B]
url https://www.elttam.com/blog
notes …-09-23) published before any CVE exists, invisible to KEV and EUVD discovery. RECIPE: `extract https://www.elttam.com/blog` then `extract <post URL>`; not verified. (2026-10-02T0404Z-intel) | 2026-10-03 S3: the listing extract redirects to /resources; use `feed https://www.elttam.com/blog/rss.xml 15` (dated) then `extract <post>`. Bursty cadence, one post per 3 to 6 weeks. (2026-10-03T0404Z-intel)

## f6-press-releases — F6 press releases (Russian incident-response vendor) [standard/candidate, rotation, lookback 24 h, bridge, rel B]
url https://www.f6.ru/media-center/press-releases/
notes …2026-11-21 added as a candidate: Original incident-response report of the first exploitation of Cisco Expressway CVE-2026-76466 (2026-11-18) with a log marker and stop-gap, which S1 and S3 both reached only through relays until `extract` read it. Russian; translate.

## gambit-security — Gambit Security [standard/active, rotation, lookback 24 h, webfetch, rel B]
url https://gambit.security/news-resources
notes …ates), then `extract` each post (date: field reliable). | 2026-10-12: S3: a post date field can show an update or republish date (the retail-agent report reads 2026-10-08 although the store carries it from 2026-09-23); check prior_coverage by title before treating a recent date as new. | 2026-10-20 (2026-10-20T0256Z-intel): promoted candidate -> active, sources.promotion_due (3 contributing runs).

## hunt-io — Hunt.io [standard/active, rotation, lookback 24 h, bridge, rel B]
url https://hunt.io/blog
notes …10-04: `extract` returns the crawl date as date: on every post; use `url https://hunt.io/blog` for slug order and WebFetch per candidate post for its displayed date. | 2026-10-21 (2026-10-21T0256Z-intel, S3): WebFetch on https://hunt.io/blog returns the ten newest posts with displayed dates and absolute URLs in one call; `url` returns a ~12 MB shell and `extract` of the listing mostly older cards.

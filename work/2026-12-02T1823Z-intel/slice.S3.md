# Your mission (S3)

Which primary technical research in-window changes how a defender reasons about a technique class? Which malware analyses carry detection-relevant behavior? Which new clusters or attribution shifts came from telemetry-holding labs? Did a periodic or annual report land (flag `ANNUAL REPORT — {name}`)? Shape: lab write-ups read in full (never the digest), original investigative reporting. A repackaging of another lab's finding is a lead to that lab.

# Slice S3 — 23 records (window 24 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row).

## crowdstrike — CrowdStrike Threat Research [standard/active, new, lookback 24 h, rss, rel B]
url https://www.crowdstrike.com/blog/category/counter-adversary-operations/ · feed https://www.crowdstrike.com/en-us/blog/feed/
probe: new, 1 unseen in-window item(s), 3 triaged and dropped by an earlier fire (`--items crowdstrike` lists them)
  - 2026-12-02 How CrowdStrike SafeMind Decision Models Catch Malicious Prompts at Scale <https://www.crowdstrike.com/en-us/blog/crowdstrike-safemind-decision-models-catch-malicious-prompts/>
notes …9Z-audit): The feed is only about 10 items deep (about 3 days); check an article's JSON-LD datePublished with `url --direct`, because trafilatura's date on the category page is the last-modified date.

## elastic-seclabs — Elastic Security Labs [standard/active, new, lookback 64 h, rss, rel B]
url https://www.elastic.co/security-labs · feed https://www.elastic.co/security-labs/rss/feed.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-02 94% noise and 20 silent rules: What our first automated detection tuning run found <https://www.elastic.co/security-labs/blog/detection-rule-tuning-elastic-workflows>
notes …urity-report) that links the full PDF; read the PDF with `fetch_source.py pdf`. Fires of 2026-11-0x dropped the November threats, etc. report as landing-page-only; the audit recovered it from the PDF.

## hackernews — The Hacker News [standard/active, new, lookback 24 h, rss, rel C]
url https://feeds.feedburner.com/TheHackersNews · feed https://feeds.feedburner.com/TheHackersNews
probe: new, 1 unseen in-window item(s), 5 triaged and dropped by an earlier fire (`--items hackernews` lists them)
  - 2026-12-02 Google Fixes Android Video Decoder and IMS Flaws That Could Allow RCE Without User Interaction <https://thehackernews.com/2026/12/google-fixes-android-video-decoder-and.html>
notes …pped at 50 items (about 3.5 days), shorter than a 148 h lookback; supplement with `url https://thehackernews.com/2026/10/` (monthly archive, not strictly newest-first) and read each post with extract.

## helpnetsecurity — Help Net Security [standard/active, new, lookback 24 h, webfetch, rel C]
url https://www.helpnetsecurity.com/ · feed https://www.helpnetsecurity.com/feed/
probe: partial, 0 unseen in-window item(s), 10 triaged and dropped by an earlier fire (`--items helpnetsecurity` lists them) — every item the feed holds is cited or triaged, but it reaches back only to 2026-12-02T08:55Z · the feed reaches back only to 2026-12-02T08:55Z: read the listing for what the source published between the lookback start and then
notes …intel): front-page `extract` still returns raw HTML; match the dated hrefs with a regex. | 2026-12-02 2026-12-02 (platform review, v4.40): rss_url set from feed autodiscovery, so the probe reads this record every fire instead of waiting for rotation (10 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## kela-cyber — KELA Cybercrime Threat Intelligence [standard/active, new, lookback 24 h, webfetch, rel B]
url https://www.kelacyber.com/blog/ · recipe `sitemap https://www.kelacyber.com/resources/academy/sitemaps/sitemap-blog.xml --prefix https://www.kelacyber.com/blog/`
probe: new, 48 unseen in-window item(s), 12 triaged and dropped by an earlier fire (`--items kela-cyber` lists them) — 48 pages carry the lastmod 2026-12-02, a site-wide re-save rather than 48 new posts: take each post's date from the listing page before triaging (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date) · the feed reaches back only to 2026-12-02T09:11Z: read the listing for what the source published between the lookback start and then
  - 2026-12-02 prompt injection attack <https://www.kelacyber.com/blog/prompt-injection-attack/>
  - 2026-12-02 2easy logs marketplace on the rise <https://www.kelacyber.com/blog/2easy-logs-marketplace-on-the-rise/>
  - 2026-12-02 anubis a new ransomware threat <https://www.kelacyber.com/blog/anubis-a-new-ransomware-threat/>
  - … 45 more: `python3 tools/plan_sweep.py <run-id> --items kela-cyber`
notes …sts the research titles (undated) and each report reads with `extract`. | 2026-10-25 (S3): the research listing is undated; per-post `extract` carries the date; report bodies are gated landing pages with only key findings. | 2026-12-02 (platform review, v4.40): health_cmd is a sitemap scoped to the publication path, so plan_sweep probes this feedless source and source_health reads the same listing

## malware-news — malware.news [standard/active, new, lookback 24 h, rss, rel C]
url https://malware.news · feed https://malware.news/latest.rss
probe: new, 3 unseen in-window item(s), 27 triaged and dropped by an earlier fire (`--items malware-news` lists them) · the feed reaches back only to 2026-12-02T07:20Z: read the listing for what the source published between the lookback start and then
  - 2026-12-02 How CrowdStrike SafeMind Decision Models Catch Malicious Prompts at Scale <https://malware.news/t/how-crowdstrike-safemind-decision-models-catch-malicious-prompts-at-scale/127842>
  - 2026-12-02 [Control systems] Advantech security advisory (AV26-1221) <https://malware.news/t/control-systems-advantech-security-advisory-av26-1221/127841>
  - 2026-12-02 HPE security advisory (AV26-1220) <https://malware.news/t/hpe-security-advisory-av26-1220/127840>
notes …atest.rss caps at 30 items and /c/news.rss fails; `?page=1..9` on latest.rss reaches back about a week (to 2026-10-02). | 2026-10-19 intel run S3: `feed https://malware.news/latest.rss?page=N 30` for N=1..3 reaches back to 2026-10-14 13:00 UTC; each topic summary carries the originating article link. | 2026-11-06 (S3): `feed ...latest.rss?page=N 30` for N=0..6 reaches back to 2026-10-29 12:35 UTC.

## push-security — Push Security Blog [standard/active, new, lookback 24 h, webfetch, rel B]
url https://pushsecurity.com/blog · feed https://pushsecurity.com/rss.xml
probe: new, 1 unseen in-window item(s), 2 triaged and dropped by an earlier fire (`--items push-security` lists them)
  - 2026-12-02 CrowdStrike is buying Zscaler: What it means for browser security buyers and existing customers <https://pushsecurity.com/blog/what-the-crowdstrike-zscaler-acquisition-means-browser-security>
notes …record every fire instead of waiting for rotation (50 dated items, newest 2026-12-01). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## redcanary — Red Canary [standard/active, new, lookback 112 h, rss, rel B]
url https://www.zscaler.com/blogs/cybersecurity-best-practices · feed https://www.zscaler.com/blogs/feeds/cybersecurity-best-practices
probe: new, 1 unseen in-window item(s)
  - 2026-12-02 When the Protocol Layer Breaks: What the NGINX HTTP/2 Disclosure Means for Enterprise Risk <https://www.zscaler.com/blogs/cybersecurity-best-practices/nginx-http2>
notes …, 2026-10-11 audit recommendation 5 decided): repointed to the Zscaler blog feed by 2026-10-20T0256Z-intel (Red Canary is part of Zscaler); the same day's probe read it as relevant. No further change.

## securityweek — SecurityWeek [standard/active, new, lookback 24 h, rss, rel B]
url https://www.securityweek.com/ · feed https://www.securityweek.com/feed/
probe: partial, 0 unseen in-window item(s), 10 triaged and dropped by an earlier fire (`--items securityweek` lists them) — every item the feed holds is cited or triaged, but it reaches back only to 2026-12-02T08:15Z · the feed reaches back only to 2026-12-02T08:15Z: read the listing for what the source published between the lookback start and then
notes …0-25T1308Z-audit): source_health needs-content-fix (extract of the homepage returns widget text only); the WordPress feed https://www.securityweek.com/feed/ reads direct with dated items, so the record is now rss with that feed; WebFetch stays the fallback for article bodies extract cannot read. | 2026-11-11 run note: the feed is only 10 items deep; a 146 h lookback needs WebFetch of the homepage.

## therecord — The Record (Recorded Future News) [standard/active, new, lookback 24 h, webfetch, rel B]
url https://therecord.media/ · feed https://therecord.media/feed
probe: new, 1 unseen in-window item(s), 4 triaged and dropped by an earlier fire (`--items therecord` lists them) · the feed reaches back only to 2026-12-02T00:00Z: read the listing for what the source published between the lookback start and then
  - 2026-12-02 Feds: AI firms disclosed ‘recent discoveries’ on cryptography; NSA wants quicker switch to quantum resistance <https://therecord.media/cisa-oncd-nsa-cryptography-warnings-quantum-resistance-guidance>
notes …ed for the newest 5, WebSearch for the rest; article slugs are not derivable from titles. | 2026-12-02 2026-12-02 (platform review, v4.40): rss_url set from feed autodiscovery, so the probe reads this record every fire instead of waiting for rotation (5 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## ohey-ca — Ohey (ohey.ca web threat research) [standard/candidate, new, lookback 24 h, rss, rel B]
url https://ohey.ca/research/ · feed https://ohey.ca/research/rss.xml
probe: new, 1 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items ohey-ca` lists them)
  - 2026-12-02 IOS-Manager and REC ADM: consoles draining hacked iPhones <https://ohey.ca/research/ios-manager-rec-adm-coruna-darksword-consoles/>
notes …security research; content_scope set to general-news so the check still demands a readable, dated, current body (the health_cmd set earlier in this fire was never used for rss records and is removed).

## unit42-timely-threat-intel — Palo Alto Networks Unit 42 timely threat intel (GitHub) [standard/active, new, lookback 24 h, bridge, rel B]
url https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel · feed https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commits/main.atom
probe: new, 2 unseen in-window item(s)
  - 2026-12-02 Update 2026-12-02-Disk-image-uses-Side-Loading-and-Steganography-for-… <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/1dce308fc946636a2e85fe376d83c2825891b8b4>
  - 2026-12-02 Create 2026-12-02-Disk-image-uses-Side-Loading-and-Steganography-for-… <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/5ae3c68bb3fa931271ddfa88e79d10a497492fd8>
notes …. Read the note at raw.githubusercontent.com/PaloAltoNetworks/Unit42-timely-threat-intel/main/<file> with url. A note's own analysis date can precede its commit by days: cite the date the note states.

## reversinglabs-blog — ReversingLabs (RL Blog, threat research) [standard/candidate, new, lookback 88 h, rss, rel B]
url https://www.reversinglabs.com/blog · feed https://www.reversinglabs.com/blog/rss.xml
probe: new, 2 unseen in-window item(s)
  - 2026-12-02 RubyGems Is No Longer Sitting Out: The 2026 Almanac of Malicious Gems <https://www.reversinglabs.com/blog/rubygems-is-no-longer-sitting-out-the-2026-almanac-of-malicious-gems>
  - 2026-12-02 MoggyDay Hub: The Operation Behind the Fake GTA VI Launchers <https://www.reversinglabs.com/blog/moggyday-hub-the-operation-behind-the-fake-gta-vi-launchers>
notes …a candidate: original malware and supply-chain research with detection guidance (the Turla Cereal follow-up); `feed https://www.reversinglabs.com/blog/rss.xml` returned dated items on 2026-11-20 (S3).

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
probe: failed — TP 403 for https://www.blick.ch/schweiz/rss.xml (Akamai refuses this container's egress, as on cisa.gov: read the page or feed with WebFetch, the reader outside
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

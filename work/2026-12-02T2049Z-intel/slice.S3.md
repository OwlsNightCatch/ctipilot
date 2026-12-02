# Your mission (S3)

Which primary technical research in-window changes how a defender reasons about a technique class? Which malware analyses carry detection-relevant behavior? Which new clusters or attribution shifts came from telemetry-holding labs? Did a periodic or annual report land (flag `ANNUAL REPORT — {name}`)? Shape: lab write-ups read in full (never the digest), original investigative reporting. A repackaging of another lab's finding is a lead to that lab.

# Slice S3 — 23 records (window 24 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row).

## akamai-sirt — Akamai Security Intelligence Group [standard/active, new, lookback 24 h, rss, rel B]
url https://feeds.feedburner.com/akamai/blog
probe: new, 1 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items akamai-sirt` lists them)
  - 2026-12-02 Don’t Panic, Post-Quantum Cryptography (PQC) Edition <https://www.akamai.com/blog/security/2026/dec/dont-panic-post-quantum-cryptography-pqc-edition>
notes …only a 1.7 KB fragment of a post body; use WebFetch for full Akamai post bodies. | 2026-10-17 (2026-10-17T0256Z-intel): S3: extract returned a full 10 KB post body; try extract first, WebFetch second.

## cyberscoop — CyberScoop [standard/active, new, lookback 24 h, rss, rel B]
url https://cyberscoop.com/ · feed https://cyberscoop.com/feed/
probe: new, 1 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items cyberscoop` lists them)
  - 2026-12-02 NSA urges faster move to quantum-resistant encryption <https://cyberscoop.com/nsa-post-quantum-cryptography-advisory/>
notes …26-09-29: rss_url pinned to https://cyberscoop.com/feed/ (fetch_method is rss but the feed lived only in the notes, so it never reached the research slice). (2026-09-29 operator-directed setup review)

## helpnetsecurity — Help Net Security [standard/active, new, lookback 24 h, webfetch, rel C]
url https://www.helpnetsecurity.com/ · feed https://www.helpnetsecurity.com/feed/
probe: partial, 0 unseen in-window item(s), 10 triaged and dropped by an earlier fire (`--items helpnetsecurity` lists them) — every item the feed holds is cited or triaged, but it reaches back only to 2026-12-02T08:55Z · the feed reaches back only to 2026-12-02T08:55Z: read the listing for what the source published between the lookback start and then
notes …intel): front-page `extract` still returns raw HTML; match the dated hrefs with a regex. | 2026-12-02 2026-12-02 (platform review, v4.40): rss_url set from feed autodiscovery, so the probe reads this record every fire instead of waiting for rotation (10 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## kela-cyber — KELA Cybercrime Threat Intelligence [standard/active, new, lookback 24 h, webfetch, rel B]
url https://www.kelacyber.com/blog/ · recipe `sitemap https://www.kelacyber.com/resources/academy/sitemaps/sitemap-blog.xml --prefix https://www.kelacyber.com/blog/`
probe: new, 48 unseen in-window item(s), 1 already cited, 11 triaged and dropped by an earlier fire (`--items kela-cyber` lists them) — 48 pages carry the lastmod 2026-12-02, a site-wide re-save rather than 48 new posts: take each post's date from the listing page before triaging (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date) · the feed reaches back only to 2026-12-02T18:04Z: read the listing for what the source published between the lookback start and then
  - 2026-12-02 how secure is cloudflare warp <https://www.kelacyber.com/blog/how-secure-is-cloudflare-warp/>
  - 2026-12-02 the state of cybercrime threat intelligence 2022 <https://www.kelacyber.com/blog/the-state-of-cybercrime-threat-intelligence-2022/>
  - 2026-12-02 teampcp background and notable attacks <https://www.kelacyber.com/blog/teampcp-background-and-notable-attacks/>
  - … 45 more: `python3 tools/plan_sweep.py <run-id> --items kela-cyber`
notes …sts the research titles (undated) and each report reads with `extract`. | 2026-10-25 (S3): the research listing is undated; per-post `extract` carries the date; report bodies are gated landing pages with only key findings. | 2026-12-02 (platform review, v4.40): health_cmd is a sitemap scoped to the publication path, so plan_sweep probes this feedless source and source_health reads the same listing

## malware-news — malware.news [standard/active, new, lookback 24 h, rss, rel C]
url https://malware.news · feed https://malware.news/latest.rss
probe: new, 9 unseen in-window item(s), 21 triaged and dropped by an earlier fire (`--items malware-news` lists them) · the feed reaches back only to 2026-12-02T11:15Z: read the listing for what the source published between the lookback start and then
  - 2026-12-02 Citrix security advisory (AV26-1223) <https://malware.news/t/citrix-security-advisory-av26-1223/127851>
  - 2026-12-02 Aurora® Adaptive Threat Protection is Now Generally Available <https://malware.news/t/aurora-adaptive-threat-protection-is-now-generally-available/127850>
  - 2026-12-02 A Close Look at PayPal Overpayment Scams That Target Craigslist Sellers, (Tue, Sep 8th) <https://malware.news/t/a-close-look-at-paypal-overpayment-scams-that-target-craigslist-sellers-tue-sep-8th/127849>
  - 2026-12-02 Red Hat security advisory (AV26-1214) <https://malware.news/t/red-hat-security-advisory-av26-1214/127848>
  - 2026-12-02 Threat Intelligence Lifecycle: 6 Phases <https://malware.news/t/threat-intelligence-lifecycle-6-phases/127847>
  - 2026-12-02 WatchGuard security advisory (AV26-1222) <https://malware.news/t/watchguard-security-advisory-av26-1222/127846>
  - 2026-12-02 A new Murofet seed <https://malware.news/t/a-new-murofet-seed/127845>
  - 2026-12-02 SSH Bots Are Guessing Passwords for AI Agents' Accounts, (Wed, Dec 2nd) <https://malware.news/t/ssh-bots-are-guessing-passwords-for-ai-agents-accounts-wed-dec-2nd/127844>
  - 2026-12-02 Agentic Intrusions in the Wild: Familiar Tactics at an Unprecedented Speed <https://malware.news/t/agentic-intrusions-in-the-wild-familiar-tactics-at-an-unprecedented-speed/127843>
notes …atest.rss caps at 30 items and /c/news.rss fails; `?page=1..9` on latest.rss reaches back about a week (to 2026-10-02). | 2026-10-19 intel run S3: `feed https://malware.news/latest.rss?page=N 30` for N=1..3 reaches back to 2026-10-14 13:00 UTC; each topic summary carries the originating article link. | 2026-11-06 (S3): `feed ...latest.rss?page=N 30` for N=0..6 reaches back to 2026-10-29 12:35 UTC.

## recordedfuture-insikt — Recorded Future Insikt Group [standard/active, new, lookback 24 h, rss, rel B]
url https://www.recordedfuture.com/research/insikt-group · feed https://www.recordedfuture.com/feed
probe: new, 1 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items recordedfuture-insikt` lists them)
  - 2026-12-02 Threat Intelligence Lifecycle: 6 Phases <https://www.recordedfuture.com/blog/threat-intelligence-lifecycle-phases>
notes … with that rss_url; the /research/insikt-group landing page remains a mission page with no dated listing and should not be used for discovery. Contributed the crypting-services market survey this run.

## sans-isc — SANS Internet Storm Center [standard/active, new, lookback 24 h, rss, rel B]
url https://isc.sans.edu/diaryarchive.html · feed https://isc.sans.edu/rssfeed.xml · recipe `feed https://isc.sans.edu/rssfeed.xml 10`
probe: new, 1 unseen in-window item(s), 2 triaged and dropped by an earlier fire (`--items sans-isc` lists them)
  - 2026-12-02 SSH Bots Are Guessing Passwords for AI Agents' Accounts, (Wed, Dec 2nd) <https://isc.sans.edu/diary/rss/33570>
notes …ect feed (`feed https://isc.sans.edu/rssfeed.xml`) with 10 dated items to 2026-11-29 and the health snapshot of the same day reads it relevant, so the 2026-11-27 block was transient; recipe unchanged.

## securityweek — SecurityWeek [standard/active, new, lookback 24 h, rss, rel B]
url https://www.securityweek.com/ · feed https://www.securityweek.com/feed/
probe: partial, 0 unseen in-window item(s), 10 triaged and dropped by an earlier fire (`--items securityweek` lists them) — every item the feed holds is cited or triaged, but it reaches back only to 2026-12-02T08:15Z · the feed reaches back only to 2026-12-02T08:15Z: read the listing for what the source published between the lookback start and then
notes …0-25T1308Z-audit): source_health needs-content-fix (extract of the homepage returns widget text only); the WordPress feed https://www.securityweek.com/feed/ reads direct with dated items, so the record is now rss with that feed; WebFetch stays the fallback for article bodies extract cannot read. | 2026-11-11 run note: the feed is only 10 items deep; a 146 h lookback needs WebFetch of the homepage.

## therecord — The Record (Recorded Future News) [standard/active, new, lookback 24 h, webfetch, rel B]
url https://therecord.media/ · feed https://therecord.media/feed
probe: new, 2 unseen in-window item(s), 3 triaged and dropped by an earlier fire (`--items therecord` lists them) · the feed reaches back only to 2026-12-02T14:02Z: read the listing for what the source published between the lookback start and then
  - 2026-12-02 NSO Group had ‘full access’ to data collected through spyware, Polish PM says <https://therecord.media/spyware-pegasus-poland-israel>
  - 2026-12-02 Accenture, Foxconn confirm breaches after ransomware groups claim attacks <https://therecord.media/accenture-foxconn-ransomware-cyber>
notes …ed for the newest 5, WebSearch for the rest; article slugs are not derivable from titles. | 2026-12-02 2026-12-02 (platform review, v4.40): rss_url set from feed autodiscovery, so the probe reads this record every fire instead of waiting for rotation (5 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## theregister-security-feed — The Register, Security (discovery feed) [standard/active, new, lookback 24 h, rss, rel C]
url https://www.theregister.com/security/ · feed https://www.theregister.com/security/headlines.atom
probe: new, 2 unseen in-window item(s), 2 triaged and dropped by an earlier fire (`--items theregister-security-feed` lists them)
  - 2026-12-02 Thieves steal thousands of payment cards and their CVVs in agentic attack on payment platforms <https://www.theregister.com/security/2026/12/02/thieves-steal-thousands-of-payment-cards-and-their-cvvs-in-agentic-attack-on-payment-platforms/5314012>
  - 2026-12-02 Italy fines security firm €2M for watching the watchmen <https://www.theregister.com/security/2026/12/02/italy-fines-security-firm-2m-for-watching-the-watchmen/5314041>
notes …s the article body (confirmed on four articles). | 2026-11-24 intel fire (v4.25): `extract` of article pages returns navigation chrome only; read articles with `url <URL>` and strip tags, or WebFetch.

## stepsecurity-blog — StepSecurity [standard/active, new, lookback 24 h, bridge, rel B]
url https://www.stepsecurity.io/blog · feed https://www.stepsecurity.io/blog/rss.xml
probe: new, 1 unseen in-window item(s), 3 already cited, 1 triaged and dropped by an earlier fire (`--items stepsecurity-blog` lists them)
  - 2026-12-02 TrojanPony: What 500 Surviving Fake Skill Forks Show <https://www.stepsecurity.io/blog/trojanpony-fake-ai-agent-skill-forks-analysis>
notes …st 2026-10-28); use it instead of the dateless Webflow listing. | 2026-11-23 run (2026-11-23T0355Z-intel): feed pubDates are batch timestamps; judge an item date from the extracted page, not the feed.

## arctic-wolf-labs — Arctic Wolf Labs (adversary research blog and wolf-tools pack_alerts on GitHub) [standard/active, new, lookback 24 h, rss, rel B]
url https://arcticwolf.com/resources/blog/ · feed https://arcticwolf.com/resources/blog/feed/
probe: new, 2 unseen in-window item(s)
  - 2026-12-02 Aurora® Adaptive Threat Protection is Now Generally Available <https://arcticwolf.com/resources/blog/aurora-adaptive-threat-protection-is-now-generally-available/>
  - 2026-12-02 Agentic Intrusions in the Wild: Familiar Tactics at an Unprecedented Speed <https://arcticwolf.com/resources/blog/agentic-intrusions-in-the-wild/>
notes …ts are product marketing and pack_alerts alerts appear only on GitHub, so judge each item. | 2026-11-16 (intel): promoted to active: the digest counts published entries from 5 distinct runs citing it.

## unit42-timely-threat-intel — Palo Alto Networks Unit 42 timely threat intel (GitHub) [standard/active, new, lookback 24 h, bridge, rel B]
url https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel · feed https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commits/main.atom
probe: new, 4 unseen in-window item(s), 2 triaged and dropped by an earlier fire (`--items unit42-timely-threat-intel` lists them)
  - 2026-12-02 Update 2026-12-02-Disk-image-uses-Side-Loading-and-Steganography-for-… <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/875ccebea3c01a9d7e3457b555354cbfd96f0db0>
  - 2026-12-02 Add files via upload <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/097f1580899595eaff687f5140f7e04aae75d7cf>
  - 2026-12-02 Add files via upload <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/0f1d033bd59a21e4beeec81860ccf49a10236ea3>
  - 2026-12-02 Add files via upload <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/65062738cf39aef9fa0760187aa446a7b076fd7e>
notes …. Read the note at raw.githubusercontent.com/PaloAltoNetworks/Unit42-timely-threat-intel/main/<file> with url. A note's own analysis date can precede its commit by days: cite the date the note states.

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

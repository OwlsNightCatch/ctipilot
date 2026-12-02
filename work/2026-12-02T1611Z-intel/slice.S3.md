# Your mission (S3)

Which primary technical research in-window changes how a defender reasons about a technique class? Which malware analyses carry detection-relevant behavior? Which new clusters or attribution shifts came from telemetry-holding labs? Did a periodic or annual report land (flag `ANNUAL REPORT — {name}`)? Shape: lab write-ups read in full (never the digest), original investigative reporting. A repackaging of another lab's finding is a lead to that lab.

# Slice S3 — 28 records (window 24 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row).

## csa-labs — Cloud Security Alliance — Lab Space (Research Notes) [standard/active, new, lookback 62 h, webfetch, rel C]
url https://labs.cloudsecurityalliance.org/research/ · recipe `sitemap https://labs.cloudsecurityalliance.org/news-sitemap.xml --prefix https://labs.cloudsecurityalliance.org/research/`
probe: new, 19 unseen in-window item(s) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date) · the feed reaches back only to 2026-11-30T16:37Z: read the listing for what the source published between the lookback start and then
  - 2026-12-02 frontier ready daily 20261202 <https://labs.cloudsecurityalliance.org/research/frontier-ready-daily-20261202/>
  - 2026-12-02 alt ciso briefing 2026 12 02 <https://labs.cloudsecurityalliance.org/research/alt-ciso-briefing-2026-12-02/>
  - 2026-12-02 ciso daily briefing 20261202 <https://labs.cloudsecurityalliance.org/research/ciso-daily-briefing-20261202/>
  - 2026-12-02 csa research note lattice confidence crypto agility 20261202 <https://labs.cloudsecurityalliance.org/research/csa-research-note-lattice-confidence-crypto-agility-20261202/>
  - 2026-12-02 csa research note manchester compact g20 ai guardrails 20261 <https://labs.cloudsecurityalliance.org/research/csa-research-note-manchester-compact-g20-ai-guardrails-20261/>
  - 2026-12-02 csa research note artex counter exploitation deception 20261 <https://labs.cloudsecurityalliance.org/research/csa-research-note-artex-counter-exploitation-deception-20261/>
  - 2026-12-02 csa research note cyberstrikeai machine speed lateral moveme <https://labs.cloudsecurityalliance.org/research/csa-research-note-cyberstrikeai-machine-speed-lateral-moveme/>
  - 2026-12-02 csa research note docker sandboxes credential binding cve 20 <https://labs.cloudsecurityalliance.org/research/csa-research-note-docker-sandboxes-credential-binding-cve-20/>
  - 2026-12-01 frontier ready daily 20261201 <https://labs.cloudsecurityalliance.org/research/frontier-ready-daily-20261201/>
  - 2026-12-01 alt ciso briefing 2026 12 01 <https://labs.cloudsecurityalliance.org/research/alt-ciso-briefing-2026-12-01/>
  - 2026-12-01 ciso daily briefing 20261201 <https://labs.cloudsecurityalliance.org/research/ciso-daily-briefing-20261201/>
  - 2026-12-01 csa research note structured lattice monoculture pqc 2026120 <https://labs.cloudsecurityalliance.org/research/csa-research-note-structured-lattice-monoculture-pqc-2026120/>
  - … 7 more in work/<run-id>/probe.json
notes …gh limited added value over the cited primaries. | 2026-10-22 (S3): `extract https://labs.cloudsecurityalliance.org/research/` works and returns dated research-note titles with teasers; notes are re-reports, used as leads. | 2026-12-02 (platform review, v4.40): health_cmd is a sitemap scoped to the publication path, so plan_sweep probes this feedless source and source_health reads the same listing

## darkreading — Dark Reading [standard/active, new, lookback 24 h, rss, rel C]
url https://www.darkreading.com/rss.xml
probe: new, 1 unseen in-window item(s), 3 triaged and dropped by an earlier fire
  - 2026-12-02 Artex Flaw Turns Websites into Platforms for Attacker Commands <https://www.darkreading.com/vulnerabilities-threats/artex-flaw-turns-websites-platforms-attacker-commands>
notes …se the feed and pivot to the named primaries instead. | 2026-11-23 run (2026-11-23T0355Z-intel): extract falls through to the metered reader rung; prefer the feed item text where it carries the story.

## hackernews — The Hacker News [standard/active, new, lookback 24 h, rss, rel C]
url https://feeds.feedburner.com/TheHackersNews · feed https://feeds.feedburner.com/TheHackersNews
probe: new, 1 unseen in-window item(s), 1 already cited, 5 triaged and dropped by an earlier fire
  - 2026-12-02 HPE Patches Two 10.0-Rated Flaws That Could Allow Full Appliance Takeover and Data Access <https://thehackernews.com/2026/12/hpe-patches-two-100-rated-flaws-that.html>
notes …pped at 50 items (about 3.5 days), shorter than a 148 h lookback; supplement with `url https://thehackernews.com/2026/10/` (monthly archive, not strictly newest-first) and read each post with extract.

## helpnetsecurity — Help Net Security [standard/active, new, lookback 38 h, webfetch, rel C]
url https://www.helpnetsecurity.com/ · feed https://www.helpnetsecurity.com/feed/
probe: new, 10 unseen in-window item(s) · the feed reaches back only to 2026-12-02T08:55Z: read the listing for what the source published between the lookback start and then
  - 2026-12-02 WhatsApp starts logging out iPhone users on older iOS versions <https://www.helpnetsecurity.com/2026/12/02/whatsapp-ios-update-iphone-malware/>
  - 2026-12-02 Novee infrastructure pentesting maps whether an attacker can reach your crown jewels <https://www.helpnetsecurity.com/2026/12/02/novee-infrastructure-pentesting/>
  - 2026-12-02 HPE strengthens sovereign cloud recovery with a cyber vault and threat detection <https://www.helpnetsecurity.com/2026/12/02/hpe-sovereign-cloud-capabilities/>
  - 2026-12-02 AI models crack AISI’s hardened cyber range, NCSC urges orgs to revisit risk assessments <https://www.helpnetsecurity.com/2026/12/02/ai-models-crack-aisis-hardened-cyber-range/>
  - 2026-12-02 Oscilar Agentic Intelligence brings AI agent detection to real-time risk decisions <https://www.helpnetsecurity.com/2026/12/02/oscilar-agentic-intelligence/>
  - 2026-12-02 Anaconda Vulnerability Remediation tests Python security fixes in customer environments <https://www.helpnetsecurity.com/2026/12/02/anaconda-vulnerability-remediation/>
  - 2026-12-02 AWS Greenlight uses math to stop AI agents from breaking company rules <https://www.helpnetsecurity.com/2026/12/02/aws-greenlight-automated-reasoning-service/>
  - 2026-12-02 AI agents in penetration tests keep stumbling at the same spot <https://www.helpnetsecurity.com/2026/12/02/ai-agents-penetration-testing-review/>
  - 2026-12-02 US startups chasing funding are lured to Europe and robbed of crypto <https://www.helpnetsecurity.com/2026/12/02/fbi-tech-startup-investment-fraud/>
  - 2026-12-02 Android’s strictest security mode gets a three-hour timeout <https://www.helpnetsecurity.com/2026/12/02/android-advanced-protection-features-update/>
notes …intel): front-page `extract` still returns raw HTML; match the dated hrefs with a regex. | 2026-12-02 2026-12-02 (platform review, v4.40): rss_url set from feed autodiscovery, so the probe reads this record every fire instead of waiting for rotation (10 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## infosec-magazine — Infosecurity Magazine [standard/active, new, lookback 24 h, rss, rel C]
url https://www.infosecurity-magazine.com/rss/news/
probe: new, 1 unseen in-window item(s), 7 triaged and dropped by an earlier fire
  - 2026-12-02 DevGating PyPI Malware Hides Until it Reaches Developers <https://www.infosecurity-magazine.com/news/devgating-pypi-malware-devs/>
notes …d — RSS and article WebFetch both work.. | 2026-07-05 admiralty audit: C — reputable trade press, mostly re-reporting with some original interviews; corroborate before acting. MEDIUM->C, stays active.

## kela-cyber — KELA Cybercrime Threat Intelligence [standard/active, new, lookback 24 h, webfetch, rel B]
url https://www.kelacyber.com/blog/ · recipe `sitemap https://www.kelacyber.com/resources/academy/sitemaps/sitemap-blog.xml --prefix https://www.kelacyber.com/blog/`
probe: new, 60 unseen in-window item(s) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date) · the feed reaches back only to 2026-12-02T09:08Z: read the listing for what the source published between the lookback start and then
  - 2026-12-02 vibe coding phishing <https://www.kelacyber.com/blog/vibe-coding-phishing-/>
  - 2026-12-02 how the cybercrime landscape has been changed following the russia ukraine war <https://www.kelacyber.com/blog/how-the-cybercrime-landscape-has-been-changed-following-the-russia-ukraine-war/>
  - 2026-12-02 how real world conflict sparks surge in hacktivist attacks <https://www.kelacyber.com/blog/how-real-world-conflict-sparks-surge-in-hacktivist-attacks/>
  - 2026-12-02 phishing as a service <https://www.kelacyber.com/blog/phishing-as-a-service/>
  - 2026-12-02 intelbroker unmasked kelas in depth analysis of a cybercrime leader <https://www.kelacyber.com/blog/intelbroker-unmasked-kelas-in-depth-analysis-of-a-cybercrime-leader/>
  - 2026-12-02 navigating cyber threats a dive into third party risks and the aldo incident <https://www.kelacyber.com/blog/navigating-cyber-threats-a-dive-into-third-party-risks-and-the-aldo-incident/>
  - 2026-12-02 revealing corporate vulnerabilities understanding how threat actors breach and exploit your data <https://www.kelacyber.com/blog/revealing-corporate-vulnerabilities-understanding-how-threat-actors-breach-and-exploit-your-data/>
  - 2026-12-02 hellcat hacking group unmasked rey and pryx <https://www.kelacyber.com/blog/hellcat-hacking-group-unmasked-rey-and-pryx/>
  - 2026-12-02 inside kela partner program <https://www.kelacyber.com/blog/inside-kela-partner-program/>
  - 2026-12-02 2026 fifa world cup threats predictions <https://www.kelacyber.com/blog/2026-fifa-world-cup-threats-predictions/>
  - 2026-12-02 i soon leak kelas insights <https://www.kelacyber.com/blog/i-soon-leak-kelas-insights/>
  - 2026-12-02 slack and the corporate attack surface part 2 <https://www.kelacyber.com/blog/slack-and-the-corporate-attack-surface-part-2/>
  - … 48 more in work/<run-id>/probe.json
notes …sts the research titles (undated) and each report reads with `extract`. | 2026-10-25 (S3): the research listing is undated; per-post `extract` carries the date; report bodies are gated landing pages with only key findings. | 2026-12-02 (platform review, v4.40): health_cmd is a sitemap scoped to the publication path, so plan_sweep probes this feedless source and source_health reads the same listing

## krebs — Krebs on Security [standard/active, new, lookback 24 h, rss, rel B]
url https://krebsonsecurity.com/ · feed https://krebsonsecurity.com/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-02 Lawmakers Probe Data Security at ID Verification Firms <https://krebsonsecurity.com/2026/12/lawmakers-probe-data-security-at-id-verification-firms/>
notes …ms with rich summaries; the feed is the cheaper path.. | 2026-07-05 admiralty audit: B — original investigative journalism, corroborated, strong track record. Reliability HIGH->B, status stays active.

## malware-news — malware.news [standard/active, new, lookback 24 h, rss, rel C]
url https://malware.news · feed https://malware.news/latest.rss
probe: new, 5 unseen in-window item(s), 25 triaged and dropped by an earlier fire · the feed reaches back only to 2026-12-02T00:05Z: read the listing for what the source published between the lookback start and then
  - 2026-12-02 D6 breach hits South African school parent portal, company says <https://malware.news/t/d6-breach-hits-south-african-school-parent-portal-company-says/127839>
  - 2026-12-02 Django security advisory (AV26-1219) <https://malware.news/t/django-security-advisory-av26-1219/127838>
  - 2026-12-02 Amazon flags nearly 3,900 attempts by suspected North Korean operatives to land jobs <https://malware.news/t/amazon-flags-nearly-3-900-attempts-by-suspected-north-korean-operatives-to-land-jobs/127837>
  - 2026-12-02 Lawmakers Probe Data Security at ID Verification Firms <https://malware.news/t/lawmakers-probe-data-security-at-id-verification-firms/127836>
  - 2026-12-02 pCloud says last week’s breach exposed encrypted password vaults <https://malware.news/t/pcloud-says-last-week-s-breach-exposed-encrypted-password-vaults/127835>
notes …atest.rss caps at 30 items and /c/news.rss fails; `?page=1..9` on latest.rss reaches back about a week (to 2026-10-02). | 2026-10-19 intel run S3: `feed https://malware.news/latest.rss?page=N 30` for N=1..3 reaches back to 2026-10-14 13:00 UTC; each topic summary carries the originating article link. | 2026-11-06 (S3): `feed ...latest.rss?page=N 30` for N=0..6 reaches back to 2026-10-29 12:35 UTC.

## push-security — Push Security Blog [standard/active, new, lookback 24 h, webfetch, rel B]
url https://pushsecurity.com/blog · feed https://pushsecurity.com/rss.xml
probe: new, 3 unseen in-window item(s)
  - 2026-12-02 CrowdStrike is buying Zscaler: What it means for browser security buyers and existing customers <https://pushsecurity.com/blog/what-the-crowdstrike-zscaler-acquition-means-browser-security>
  - 2026-12-01 AI-native from zero to hero: How to drive company-wide AI adoption beyond product & engineering <https://pushsecurity.com/blog/ai-native-from-zero-to-hero-how-to-drive-company-wide-ai-adoption-beyond-product-and-engineering>
  - 2026-12-01 Today, being secure means securing the user (again) <https://pushsecurity.com/blog/why-being-secure-means-securing-the-user-again>
notes …record every fire instead of waiting for rotation (50 dated items, newest 2026-12-01). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## securityweek — SecurityWeek [standard/active, new, lookback 24 h, rss, rel B]
url https://www.securityweek.com/ · feed https://www.securityweek.com/feed/
probe: partial, 0 unseen in-window item(s), 10 triaged and dropped by an earlier fire — every item the feed holds is cited or triaged, but it reaches back only to 2026-12-02T08:15Z · the feed reaches back only to 2026-12-02T08:15Z: read the listing for what the source published between the lookback start and then
notes …0-25T1308Z-audit): source_health needs-content-fix (extract of the homepage returns widget text only); the WordPress feed https://www.securityweek.com/feed/ reads direct with dated items, so the record is now rss with that feed; WebFetch stays the fallback for article bodies extract cannot read. | 2026-11-11 run note: the feed is only 10 items deep; a 146 h lookback needs WebFetch of the homepage.

## socradar — SOCRadar (Threat Research Unit) [standard/active, new, lookback 24 h, bridge, rel C]
url https://socradar.io/blog/ · feed https://socradar.io/feed/
probe: new, 3 unseen in-window item(s)
  - 2026-12-02 SOCRadar SentinelOne Integration: Automated Threat Intelligence in Hyperautomation <https://socradar.io/blog/socradar-sentinelone-integration/>
  - 2026-12-02 Gemini CLI CVE-2026-85259: CVSS 10 Flaw in GitHub Triage Workflows <https://socradar.io/blog/gemini-cli-cve-2026-85259-github-triage-workflows/>
  - 2026-12-02 BreachForums Database Leak: What the bf.st Dump Reveals <https://socradar.io/blog/breachforums-database-leak-bf-st/>
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## therecord — The Record (Recorded Future News) [standard/active, new, lookback 90 h, webfetch, rel B]
url https://therecord.media/ · feed https://therecord.media/feed
probe: new, 5 unseen in-window item(s) · the feed reaches back only to 2026-12-01T19:30Z: read the listing for what the source published between the lookback start and then
  - 2026-12-02 Russian hackers target Kyiv electric utility website amid widespread power outages <https://therecord.media/russia-kyiv-cyberattack-electricity>
  - 2026-12-02 AI cyberattacks are getting more capable, warns UK security institute <https://therecord.media/uk-aisi-security-tests-openai-gpt6-astra-gpt6-2-astra>
  - 2026-12-02 German public transportation apps disrupted for week after suspected cyberattack <https://therecord.media/germany-transit-cyberattack-ticketing-system-disrupted>
  - 2026-12-02 GCHQ appoints Paul Chichester as first Tech Fellow <https://therecord.media/paul-chichester-joins-gchq-as-first-tech-fellow>
  - 2026-12-01 Russia’s VK sneaks back onto App Store disguised as an app for dog owners <https://therecord.media/vkontakte-sneaks-back-onto-app-store-dog-owner-app>
notes …ed for the newest 5, WebSearch for the rest; article slugs are not derivable from titles. | 2026-12-02 2026-12-02 (platform review, v4.40): rss_url set from feed autodiscovery, so the probe reads this record every fire instead of waiting for rotation (5 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## symantec-security-com — Symantec / Broadcom (Threat Hunter Team) [standard/active, new, lookback 24 h, bridge, rel B]
url https://www.security.com/threat-intelligence · feed https://www.security.com/rss/v1/blogs/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-02 Lean Security Team? What Changed When This Company Adopted SSE <https://www.security.com/product-insights/lean-security-team-what-changed-when-company-adopted-sse>
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## theregister-security-feed — The Register, Security (discovery feed) [standard/active, new, lookback 24 h, rss, rel C]
url https://www.theregister.com/security/ · feed https://www.theregister.com/security/headlines.atom
probe: new, 1 unseen in-window item(s), 4 triaged and dropped by an earlier fire
  - 2026-12-02 You're scaling content. But can you scale trust? <https://www.theregister.com/security/2026/12/02/sponsored-youre-scaling-content-but-can-you-scale-trust/5312132>
notes …s the article body (confirmed on four articles). | 2026-11-24 intel fire (v4.25): `extract` of article pages returns navigation chrome only; read articles with `url <URL>` and strip tags, or WebFetch.

## forescout-research — Forescout Research, Vedere Labs [standard/active, new, lookback 24 h, bridge, rel B]
url https://www.forescout.com/blog/ · feed https://www.forescout.com/feed
probe: new, 1 unseen in-window item(s)
  - 2026-12-01 Don’t Stop PQC Migration: Anthropic’s Attack Isn’t Practical (Yet) <https://www.forescout.com/blog/dont-stop-pqc-migration-anthropics-attack-isn%e2%80%99t-practical-yet/>
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-12-01). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## imperva-threat-research — Imperva Threat Research (Red Team validation write-ups) [standard/active, new, lookback 24 h, bridge, rel B]
url https://www.imperva.com/blog/ · feed https://www.imperva.com/blog/feed
probe: new, 1 unseen in-window item(s)
  - 2026-12-01 Stopping AI-Driven Penetration Testing Tools at the Edge: How Imperva Detects and Blocks Tools like Artex <https://www.imperva.com/blog/stopping-ai-driven-penetration-testing-tools-at-the-edge-how-imperva-detects-and-blocks-tools-like-artex/>
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-12-01). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## gitguardian — GitGuardian (blog) [standard/candidate, new, lookback 24 h, rss, rel B]
url https://blog.gitguardian.com/ · feed https://blog.gitguardian.com/rss/
probe: new, 1 unseen in-window item(s)
  - 2026-12-02 Compromised Credentials: How to Find Them Across Your Developer Fleet Before Attackers Do <https://blog.gitguardian.com/compromised-credentials/>
notes …covered the publisher). Feed `feed https://blog.gitguardian.com/rss/` reads directly with dated items; most posts are product content, so judge each item. Candidate: promote after 3 contributing runs.

## opensec-blog — OpenSec (opensec.in research blog) [standard/candidate, new, lookback 24 h, bridge, rel B]
url https://opensec.in/blog/nfs2root-cve-2026-99362 · feed https://opensec.in/blog/feed.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-01 deno2shell: secure by default, written in Rust, and one script away from a shell <https://opensec.in/blog/deno2shell>
notes … record every fire instead of waiting for rotation (3 dated items, newest 2026-12-01). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## sans-newsbites — SANS NewsBites [standard/active, rotation, lookback 86 h, webfetch, rel C]
url https://www.sans.org/newsletters/newsbites/
notes …editorial newsletter that curates/re-reports others' news with expert annotation; live but listing is a JS SPA (fetch via websearch/direct /newsletters/newsbites/{roman}-{no} issue URLs). Aggregator, so caps at C. Status stays active. | 2026-10-15 (S3): the issue URL pattern is hyphenated, e.g. https://www.sans.org/newsletters/newsbites/xxviii-76, and `extract` reads it fully; the slash form 404s.

## schneier — Schneier on Security [standard/active, rotation, lookback 86 h, jina, rel C]
url https://www.schneier.com/blog/ · feed https://www.schneier.com/feed/atom/ · recipe `extract https://www.schneier.com/`
probe: failed — l (not a failure; the fetch continues)
fetch_source: feed unreadable for https://www.schneier.com/feed/atom/: direct=(upstream HTTP 403 for https://www.schneier
notes …n jina, health flags it until the pool is refilled or the host stops blocking. Commentary source, no coverage impact. | 2026-11-13 (2026-11-13T0256Z-intel): the health recipe now reads the home page through `extract` (post excerpts, enough security vocabulary for the content check); the atom feed titles alone carried only two distinct terms and read as irrelevant while the feed itself was healthy.

## lumen-black-lotus-labs — Lumen Black Lotus Labs [standard/active, rotation, lookback 62 h, bridge, rel B]
url https://www.lumen.com/en-us/security/black-lotus-labs.html · recipe `url --direct https://www.lumen.com/blog/query-index.json`
notes …'s url is a landing page. | 2026-11-02 intel run (S3): in query-index.json `lastModified` is bulk-rewritten and is not the publication date; use `blogPublishedDate`. | 2026-11-22 run 2026-11-22T0355Z-intel: health_cmd set to `url --direct https://www.lumen.com/blog/query-index.json` (the landing page shows no dated posts, which made the check call the source stale; S3 saw a post dated 2026-10-28).

## gambit-security — Gambit Security [standard/active, rotation, lookback 38 h, webfetch, rel B]
url https://gambit.security/news-resources
notes …ates), then `extract` each post (date: field reliable). | 2026-10-12: S3: a post date field can show an update or republish date (the retail-agent report reads 2026-10-08 although the store carries it from 2026-09-23); check prior_coverage by title before treating a recent date as new. | 2026-10-20 (2026-10-20T0256Z-intel): promoted candidate -> active, sources.promotion_due (3 contributing runs).

## sophos-xops — Sophos X-Ops (incl. former Secureworks CTU) [standard/active, rotation, lookback 38 h, rss, rel B]
url https://www.sophos.com/en-us/blog · feed https://www.sophos.com/en-us/blog/feed?id=blt6f15f4f7deaf4242
probe: failed — tial (not a failure; the fetch continues)
fetch_source: feed unreadable for https://www.sophos.com/en-us/blog/feed?id=blt6f15f4f7deaf4242: direct=(The read oper
notes …blog, root, news.sophos.com) timed out from the container, after the 04:52Z sweep read the feed. WebFetch of the feed returned the newest items with pubDate and link verbatim, so read the feed and posts through WebFetch while the container times out. The feed stamps every post 00:00:00 GMT, which the sweep probe now reads as the whole day. Not a demotion case: an egress problem, not content death.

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

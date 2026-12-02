# Your mission (S3)

Which primary technical research in-window changes how a defender reasons about a technique class? Which malware analyses carry detection-relevant behavior? Which new clusters or attribution shifts came from telemetry-holding labs? Did a periodic or annual report land (flag `ANNUAL REPORT — {name}`)? Shape: lab write-ups read in full (never the digest), original investigative reporting. A repackaging of another lab's finding is a lead to that lab.

# Slice S3 — 20 records (window 24 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row).

## akamai-sirt — Akamai Security Intelligence Group [standard/active, new, lookback 24 h, rss, rel B]
url https://feeds.feedburner.com/akamai/blog
probe: new, 1 unseen in-window item(s)
  - 2026-12-02 5 Myths About Shadow AI That Leave Organizations Exposed <https://www.akamai.com/blog/ai/2026/dec/5-myths-shadow-ai-leave-organizations-exposed>
notes …only a 1.7 KB fragment of a post body; use WebFetch for full Akamai post bodies. | 2026-10-17 (2026-10-17T0256Z-intel): S3: extract returned a full 10 KB post body; try extract first, WebFetch second.

## hackernews — The Hacker News [standard/active, new, lookback 24 h, rss, rel C]
url https://feeds.feedburner.com/TheHackersNews · feed https://feeds.feedburner.com/TheHackersNews
probe: new, 1 unseen in-window item(s), 1 already cited, 5 triaged and dropped by an earlier fire
  - 2026-12-02 New Django4Shell Vulnerability Enables Django RCE via GeoDjango Form Validation <https://thehackernews.com/2026/12/new-django4shell-vulnerability-enables.html>
notes …pped at 50 items (about 3.5 days), shorter than a 148 h lookback; supplement with `url https://thehackernews.com/2026/10/` (monthly archive, not strictly newest-first) and read each post with extract.

## infosec-magazine — Infosecurity Magazine [standard/active, new, lookback 24 h, rss, rel C]
url https://www.infosecurity-magazine.com/rss/news/
probe: new, 1 unseen in-window item(s), 7 triaged and dropped by an earlier fire
  - 2026-12-02 Canada Says Export Permit Breach Affected 125,000 Documents <https://www.infosecurity-magazine.com/news/canada-nexcol-breach-125000-docs/>
notes …d — RSS and article WebFetch both work.. | 2026-07-05 admiralty audit: C — reputable trade press, mostly re-reporting with some original interviews; corroborate before acting. MEDIUM->C, stays active.

## malware-news — malware.news [standard/active, new, lookback 24 h, rss, rel C]
url https://malware.news · feed https://malware.news/latest.rss
probe: new, 10 unseen in-window item(s), 15 triaged and dropped by an earlier fire
  - 2026-12-02 포트나이트 시간의 끝 이벤트에서 12월 5일 모든 플레이어에게 무료 순금 스킨 지급 <https://malware.news/t/12-5/127834>
  - 2026-12-02 Chinese Cyber Campaigns Out Of Control? <https://malware.news/t/chinese-cyber-campaigns-out-of-control/127833>
  - 2026-12-02 Cyberattack disrupts payments and permits in East Greenwich, Rhode Island <https://malware.news/t/cyberattack-disrupts-payments-and-permits-in-east-greenwich-rhode-island/127832>
  - 2026-12-02 Attorney General James Secures $7.1 Million From Queens Behavioral Health Provider for Committing Medicaid Fraud <https://malware.news/t/attorney-general-james-secures-7-1-million-from-queens-behavioral-health-provider-for-committing-medicaid-fraud/127831>
  - 2026-12-02 PowerSchool Data Breach Lawsuit: Where the Student Data MDL Stands <https://malware.news/t/powerschool-data-breach-lawsuit-where-the-student-data-mdl-stands/127830>
  - 2026-12-02 Iran-linked crew takes aim at US waterworks, Britain’s energy sector <https://malware.news/t/iran-linked-crew-takes-aim-at-us-waterworks-britain-s-energy-sector/127829>
  - 2026-12-02 LA: Green Clinic issues public notice on cyberattack; historical patient records remain unavailable <https://malware.news/t/la-green-clinic-issues-public-notice-on-cyberattack-historical-patient-records-remain-unavailable/127828>
  - 2026-12-02 LABScon26 Replay | Chips on the Move: Export Controls, Evasion, and the Race for Compute <https://malware.news/t/labscon26-replay-chips-on-the-move-export-controls-evasion-and-the-race-for-compute/127827>
  - 2026-12-02 21 critical vulnerabilities in the latest Chrome update <https://malware.news/t/21-critical-vulnerabilities-in-the-latest-chrome-update/127826>
  - 2026-12-02 WhatsApp will block vulnerable iPhones unless you update iOS <https://malware.news/t/whatsapp-will-block-vulnerable-iphones-unless-you-update-ios/127825>
notes …N=1..3 reaches back to 2026-10-14 13:00 UTC; each topic summary carries the originating article link. | 2026-11-06 (S3): `feed ...latest.rss?page=N 30` for N=0..6 reaches back to 2026-10-29 12:35 UTC.

## malwarebytes — Malwarebytes Labs [standard/active, new, lookback 24 h, rss, rel B]
url https://www.malwarebytes.com/blog · feed https://www.malwarebytes.com/blog/feed/
probe: new, 1 unseen in-window item(s), 4 triaged and dropped by an earlier fire
  - 2026-12-02 21 critical vulnerabilities in the latest Chrome update <https://www.malwarebytes.com/blog/bugs/2026/12/21-critical-vulnerabilities-in-the-latest-chrome-update>
notes …ews). Reliability HIGH->B, status stays active. | 2026-10-11 quality audit: dated RSS feed on the direct transport, about 20 items per 8 days; for lookbacks beyond a week use the weekly roundup posts.

## securityaffairs — Security Affairs [standard/active, new, lookback 24 h, rss, rel C]
url https://securityaffairs.com/ · feed https://securityaffairs.com/feed
probe: new, 1 unseen in-window item(s), 5 triaged and dropped by an earlier fire
  - 2026-12-02 Java4Shell (CVE-2026-114938): what security teams need to check right now <https://securityaffairs.com/204548/security/java4shell-cve-2026-114938-what-security-teams-need-to-check-right-now.html>
notes …y outlet; always pivot to the primary advisory it links. Status stays active. | 2026-11-02 intel run (S3): rss_url pinned to https://securityaffairs.com/feed; `?paged=N` pages back ten items per page.

## securityweek — SecurityWeek [standard/active, new, lookback 24 h, rss, rel B]
url https://www.securityweek.com/ · feed https://www.securityweek.com/feed/
probe: new, 4 unseen in-window item(s), 6 triaged and dropped by an earlier fire
  - 2026-12-02 Rival Security Launches With $10 Million and a Pay-for-Results Pricing Model <https://www.securityweek.com/rival-security-launches-with-10-million-and-a-pay-for-results-pricing-model/>
  - 2026-12-02 Mint Security Emerges From Stealth With $35 Million in Funding <https://www.securityweek.com/mint-security-emerges-from-stealth-with-35-million-in-funding/>
  - 2026-12-02 2026 CISO Salary Report: Company Size Matters More Than AI <https://www.securityweek.com/2026-ciso-salary-report-company-size-matters-more-than-ai/>
  - 2026-12-02 Chrome 158 Update Patches 229 Vulnerabilities <https://www.securityweek.com/chrome-158-update-patches-229-vulnerabilities/>
notes …d is now rss with that feed; WebFetch stays the fallback for article bodies extract cannot read. | 2026-11-11 run note: the feed is only 10 items deep; a 146 h lookback needs WebFetch of the homepage.

## sentinellabs — SentinelOne / SentinelLabs [standard/active, new, lookback 37 h, rss, rel B]
url https://www.sentinelone.com/labs/ · feed https://www.sentinelone.com/labs/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-02 LABScon26 Replay | Chips on the Move: Export Controls, Evasion, and the Race for Compute <https://www.sentinelone.com/labs/labscon26-replay-chips-on-the-move-export-controls-evasion-and-the-race-for-compute/>
notes …s pinned as rss_url. | 2026-11-04 (intel run 2026-11-04T0256Z): feed https://www.sentinelone.com/labs/feed/ reads directly; `extract` of an article is served through the reader (direct fetch blocked).

## unit42 — Palo Alto Networks Unit 42 [standard/active, new, lookback 24 h, rss, rel B]
url https://unit42.paloaltonetworks.com/ · feed https://unit42.paloaltonetworks.com/feed/
probe: new, 1 unseen in-window item(s), 1 already cited, 1 triaged and dropped by an earlier fire
  - 2026-12-02 Neural Override: The Evolution of a Python RAT That Uses AI to Plan Its Own Attacks and Target SCADA Systems <https://unit42.paloaltonetworks.com/neural-override-ai-telegram-rat/>
notes …-12-01: the CyberAv3ngers OT staging analysis (2026-11-30) reads in full with `extract` and is the primary of the published entry 2026-12-01/unit42-cyberav3ngers-tgr-sta-1128-vps-staging-exposed-plcs.

## blackpoint-cyber — Blackpoint Cyber (Adversary Pursuit Group) [standard/active, new, lookback 24 h, bridge, rel B]
url https://blackpointcyber.com/blog/ · recipe `sitemap https://blackpointcyber.com/bp_resources-sitemap.xml --prefix https://blackpointcyber.com/blog/`
probe: new, 2 unseen in-window item(s) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-02 november 2026 cyber threats <https://blackpointcyber.com/blog/november-2026-cyber-threats/>
  - 2026-12-02 threat pulse 74 <https://blackpointcyber.com/blog/threat-pulse-74/>
notes …so the planner probes the lastmod dates of /blog/ URLs and skips the record when nothing changed in its lookback (1325Z retro R2). Titles are slugs and lastmod is a change date, never a citation date.

## forescout-research — Forescout Research, Vedere Labs [standard/active, rotation, lookback 133 h, bridge, rel B]
url https://www.forescout.com/blog/
notes …der and ClickFix-infrastructure research (Vedere Labs: ROMULUS delivery platform 2026-10-15, loader comparison 2026-10-14) with full bodies via `extract https://www.forescout.com/blog/<post>/`; no feed found. Candidate: promote to active after 3 contributing runs. | 2026-10-25 (S3): `extract` of the listing is undated and lacks hrefs; raw `url` gives the hrefs; per-post `extract` carries the date.

## imperva-threat-research — Imperva Threat Research (Red Team validation write-ups) [standard/active, rotation, lookback 133 h, bridge, rel B]
url https://www.imperva.com/blog/
notes …Added 2026-10-24 (2026-10-24T0255Z-intel): S1/S4 candidate: independent exploit validation within a day of disclosure (Node2Shell on 2026-10-22, the PHP2Shell vulnerability updates); articles read cleanly with `extract`; feed path not probed.

## mozilla-ca-compliance-bugzilla — Mozilla CA Certificate Compliance (Bugzilla) [standard/candidate, rotation, lookback 133 h, bridge, rel A]
url https://bugzilla.mozilla.org/rest/bug?product=CA%20Program&component=CA%20Certificate%20Compliance&order=changeddate%20DESC&limit=10&include_fields=id,summary,last_change_time,status
notes …A incident titles) with no security vocabulary the health check recognises; the recipe itself reads (it fed the eMudhra update). Not a dead source. | 2026-11-13 (2026-11-13T0256Z-intel): content_scope general-news: the REST rows are CA incident titles (PKI vocabulary, not the generic security terms the relevance floor counts); the recipe reads dated rows, relevance is judged by the research sweep.

## opensec-blog — OpenSec (opensec.in research blog) [standard/candidate, rotation, lookback 137 h, bridge, rel B]
url https://opensec.in/blog/nfs2root-cve-2026-99362
notes …Added 2026-11-27 as a candidate (promote to active after 3 contributing runs): discoverer's write-up for NFS2ROOT (CVE-2026-99362, pre-authentication Linux nfsd root) with an exposure test, hunt signals and a disclosure timeline; the post reads cleanly with `extract <URL>`; the blog listing page was not read.

## unit42-timely-threat-intel — Palo Alto Networks Unit 42 timely threat intel (GitHub) [standard/active, rotation, lookback 133 h, bridge, rel B]
url https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel
notes …n-text notes on in-the-wild exploitation; its 2026-10-07 REDCap note predated the CISA KEV listing by six weeks and supplied the exploitation account of the 2026-11-19 REDCap entry. Reads through `fetch_source.py url` on raw.githubusercontent.com. Added as a candidate; promote after three contributing runs. | 2026-11-20 promoted to active (cited by published entries from at least 3 distinct runs).

## midnight-blue-blog — Midnight Blue (security research blog) [standard/candidate, rotation, lookback 109 h, bridge, rel B]
url https://www.midnightblue.nl/blog
notes …r the Danfoss AK-SM 800A pre-authentication RCE research that CCB and BSI relayed (embedded and OT devices, TETRA). No RSS found (/rss.xml, /feed.xml and /blog/rss.xml answer 404). | Fetch: the listing reads through `url --direct https://www.midnightblue.nl/blog` (no dates); article pages read through `extract <URL>`. | Added 2026-11-14 as a candidate (promote to active after 3 contributing runs).

## netcraft — Netcraft [standard/candidate, rotation, lookback 109 h, webfetch, rel B]
url https://www.netcraft.com/blog/
notes …l): /blog/ resolves to a Framer page; `url https://www.netcraft.com/resources/blog` lists posts as 'Mon. D, YYYY | summary' with slugs under /blog/<slug>. | 2026-10-10: `extract` of the blog listing returns navigation text only; `url https://www.netcraft.com/resources/blog` returns the full HTML, post cards carry date and title and slugs appear as /blog/<slug>, and each post then extracts cleanly.

## project-discovery — ProjectDiscovery [standard/candidate, rotation, lookback 109 h, webfetch, rel C]
url https://projectdiscovery.io/blog/stories/1
notes …onth D, YYYY" cards, paginated /blog/stories/N) with `url` (raw; `extract` returns only the cookie banner), then `extract https://projectdiscovery.io/blog/<slug>` per post. Newest 2026-08-16; ~2 posts/month, mostly product/AI-agent (Neo) with occasional CVE research; max_staleness_days 75. The first `url --direct` GET can hit a transient TLS handshake timeout - retry once. (2026-09-29T2134Z-audit)

## apiiro-research — Apiiro (application security research blog) [standard/candidate, rotation, lookback 85 h, bridge, rel B]
url https://apiiro.com/blog/
notes …2026-11-08 run 2026-11-08T0256Z-intel: added as candidate. First-party measurement research on coding-agent secret exposure (the Claude Code settings.local.json study of 2026-11-05); reads with `extract`; no feed found.

## f6-press-releases — F6 press releases (Russian incident-response vendor) [standard/candidate, rotation, lookback 85 h, bridge, rel B]
url https://www.f6.ru/media-center/press-releases/
notes …2026-11-21 added as a candidate: Original incident-response report of the first exploitation of Cisco Expressway CVE-2026-76466 (2026-11-18) with a log marker and stop-gap, which S1 and S3 both reached only through relays until `extract` read it. Russian; translate.

# Your mission (S3)

Which primary technical research in-window changes how a defender reasons about a technique class? Which malware analyses carry detection-relevant behavior? Which new clusters or attribution shifts came from telemetry-holding labs? Did a periodic or annual report land (flag `ANNUAL REPORT — {name}`)? Shape: lab write-ups read in full (never the digest), original investigative reporting. A repackaging of another lab's finding is a lead to that lab.

# Slice S3 — 21 records (window 24 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row).

## helpnetsecurity — Help Net Security [standard/active, new, lookback 24 h, webfetch, rel C]
url https://www.helpnetsecurity.com/ · feed https://www.helpnetsecurity.com/feed/ · recipe `sitemap https://www.helpnetsecurity.com/news-sitemap.xml`
probe: new, 2 unseen in-window item(s), 10 triaged and dropped by an earlier fire (`--items helpnetsecurity` lists them)
  - 2026-12-02 If you can’t patch a medical device, change everything around it <https://www.helpnetsecurity.com/2026/12/02/davy-preuveneers-ku-leuven-hospital-cybersecurity/>
  - 2026-12-02 Two device types account for more than 93% of targeted IoT attacks <https://www.helpnetsecurity.com/2026/12/02/zscaler-iot-malware-attacks-report/>
notes …older posts. | 2026-12-03 probe and health read the Google News sitemap (two days, dated and titled): the feed holds ten items, about eight hours, and ignores ?paged=, so every probe came back partial

## kela-cyber — KELA Cybercrime Threat Intelligence [standard/active, new, lookback 24 h, webfetch, rel B]
url https://www.kelacyber.com/blog/ · recipe `sitemap https://www.kelacyber.com/resources/academy/sitemaps/sitemap-blog.xml --prefix https://www.kelacyber.com/blog/`
probe: new, 56 unseen in-window item(s), 1 already cited, 48 triaged and dropped by an earlier fire (`--items kela-cyber` lists them) — 122 pages carry the lastmod 2026-12-02, a site-wide re-save rather than 122 new posts (94 listed by an earlier fire's probe and left out): take each post's date from the listing page before triaging (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-03 refrigeration sabotage <https://www.kelacyber.com/blog/refrigeration-sabotage-/>
  - 2026-12-03 uncovering the anonymity cloak <https://www.kelacyber.com/blog/uncovering-the-anonymity-cloak/>
  - 2026-12-03 kelas 100 over 100 september 2020 in network access sales <https://www.kelacyber.com/blog/kelas-100-over-100-september-2020-in-network-access-sales/>
  - … 53 more: `python3 tools/plan_sweep.py <run-id> --items kela-cyber`
notes … reads the same listing | 2026-12-02 2026-12-02 (2026-12-02T2329Z-intel, S3): the sitemap lastmod is a site-wide re-save, not a post date; the dated listing is extract https://www.kelacyber.com/blog/.

## malware-news — malware.news [standard/active, new, lookback 24 h, rss, rel C]
url https://malware.news · feed https://malware.news/latest.rss
probe: new, 8 unseen in-window item(s), 22 triaged and dropped by an earlier fire (`--items malware-news` lists them) · the feed reaches back only to 2026-12-02T14:15Z: read the listing for what the source published between the lookback start and then
  - 2026-12-03 [Guest Diary] Shell probes exposed a potential honeypot fingerprint, (Thu, Dec 3rd) <https://malware.news/t/guest-diary-shell-probes-exposed-a-potential-honeypot-fingerprint-thu-dec-3rd/127860>
  - 2026-12-03 Daixin starts to leak data from Florida hospice and home health care network breach <https://malware.news/t/daixin-starts-to-leak-data-from-florida-hospice-and-home-health-care-network-breach/127859>
  - 2026-12-03 LifeStance Health Confirms Security Incident, Investigating Scope <https://malware.news/t/lifestance-health-confirms-security-incident-investigating-scope/127858>
  - 2026-12-03 ISC Stormcast For Thursday, December 3rd, 2026 https://isc.sans.edu/podcastdetail/10202, (Thu, Dec 3rd) <https://malware.news/t/isc-stormcast-for-thursday-december-3rd-2026-https-isc-sans-edu-podcastdetail-10202-thu-dec-3rd/127857>
  - 2026-12-03 The Gentlemen Strike JKS Architects Engineers <https://malware.news/t/the-gentlemen-strike-jks-architects-engineers/127856>
  - 2026-12-03 TheGentlemen Strikes TV9 Network in India <https://malware.news/t/thegentlemen-strikes-tv9-network-in-india/127855>
  - 2026-12-03 TheGentlemen Ransomware Attack on Simplifi Holdings <https://malware.news/t/thegentlemen-ransomware-attack-on-simplifi-holdings/127854>
  - 2026-12-03 N0n Strikes Unigen Corporation in Ransomware Attack <https://malware.news/t/n0n-strikes-unigen-corporation-in-ransomware-attack/127853>
notes …atest.rss caps at 30 items and /c/news.rss fails; `?page=1..9` on latest.rss reaches back about a week (to 2026-10-02). | 2026-10-19 intel run S3: `feed https://malware.news/latest.rss?page=N 30` for N=1..3 reaches back to 2026-10-14 13:00 UTC; each topic summary carries the originating article link. | 2026-11-06 (S3): `feed ...latest.rss?page=N 30` for N=0..6 reaches back to 2026-10-29 12:35 UTC.

## msft-ti — Microsoft Threat Intelligence [standard/active, new, lookback 29 h, webfetch, rel B]
url https://www.microsoft.com/en-us/security/blog/topic/threat-intelligence/ · feed https://www.microsoft.com/en-us/security/blog/topic/threat-intelligence/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-03 Unpacking the SoftwareOK attack chain: A Python RAT and native backdoor <https://www.microsoft.com/en-us/security/blog/2026/12/02/unpacking-the-softwareok-attack-chain-a-python-rat-and-native-backdoor/>
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-12-01). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## risky-biz-news — Risky Biz News (Newsletter / Catalin Cimpanu) [standard/active, new, lookback 24 h, rss, rel B]
url https://news.risky.biz/rss/
probe: new, 1 unseen in-window item(s)
  - 2026-12-03 Srsly Risky Biz: Musk's Good Business Is Bad Politics <https://news.risky.biz/srsly-risky-biz-musks-good-business-is-bad-politics/>
notes …ies in-feed are short; drill the link for the full bulletin.. | 2026-07-05 admiralty audit: B — established original security journalism (Cimpanu), daily, high signal. Live and fresh; active retained.

## sans-isc — SANS Internet Storm Center [standard/active, new, lookback 24 h, rss, rel B]
url https://isc.sans.edu/diaryarchive.html · feed https://isc.sans.edu/rssfeed.xml · recipe `feed https://isc.sans.edu/rssfeed.xml 10`
probe: new, 2 unseen in-window item(s), 2 triaged and dropped by an earlier fire (`--items sans-isc` lists them)
  - 2026-12-03 &#x5b;Guest Diary&#x5d; Shell probes exposed a potential honeypot fingerprint, (Thu, Dec 3rd) <https://isc.sans.edu/diary/rss/33546>
  - 2026-12-03 ISC Stormcast For Thursday, December 3rd, 2026 https://isc.sans.edu/podcastdetail/10202, (Thu, Dec 3rd) <https://isc.sans.edu/diary/rss/33572>
notes …ect feed (`feed https://isc.sans.edu/rssfeed.xml`) with 10 dated items to 2026-11-29 and the health snapshot of the same day reads it relevant, so the 2026-11-27 block was transient; recipe unchanged.

## sophos-xops — Sophos X-Ops (incl. former Secureworks CTU) [standard/active, new, lookback 24 h, rss, rel B]
url https://www.sophos.com/en-us/blog · feed https://www.sophos.com/en-us/blog/feed?id=blt6f15f4f7deaf4242
probe: new, 2 unseen in-window item(s), 1 already cited
  - 2026-12-02 Access Used Against You: How to Stop Identity-Based Attacks <https://www.sophos.com/en-us/blog/access-used-against-you-how-to-stop-identity-based-attacks>
  - 2026-12-02 Sophos named a Leader in the 2026 Gartner® Magic Quadrant™ for Integrated Security Operations Center Systems <https://www.sophos.com/en-us/blog/sophos-named-leader-2026-gartner-magic-quadrant-for-integrated-security-operations-center-systems>
notes …ts through WebFetch while the container times out. The feed stamps every post 00:00:00 GMT, which the sweep probe now reads as the whole day. Not a demotion case: an egress problem, not content death.

## blick-ch — Blick [standard/active, new, lookback 24 h, rss, rel C]
url https://www.blick.ch/wirtschaft/ · feed https://www.blick.ch/schweiz/rss.xml
probe: new, 26 unseen in-window item(s)
  - 2026-12-02 Überlebende widersprechen Jessica Moretti <https://www.blick.ch/schweiz/westschweiz/wallis/crans-montana-ueberlebende-widersprechen-jessica-moretti/sb5lyc4>
  - 2026-12-02 GLP-Fraktion fordert von SVP Erweiterung von Bundesratsticket <https://www.blick.ch/schweiz/weder-aeschi-noch-graber-glp-will-erweitertes-bundesratsticket/sn82mwn>
  - 2026-12-02 GLP-Fraktion fordert von SVP Erweiterung von Bundesratsticket <https://www.blick.ch/schweiz/weder-aeschi-noch-graber-glp-will-erweitertes-bundesratsticket/sn82mwn>
  - 2026-12-02 Besitzerin von Nobel-Boutique schimpft über Weihnachtsmarkt <https://www.blick.ch/schweiz/zuerich/zuerich-europaallee-ladenbesitzerin-kritisiert-weihnachtsmarkt/01rqzb9>
  - 2026-12-02 Gericht fällt Urteil über Staatsverweigerer Sepp U.* (66) <https://www.blick.ch/schweiz/zuerich/entfuehrung-von-betreibungsbeamten-gericht-faellt-urteil/r3lyw9j>
  - 2026-12-02 Migros Bank schliesst traditionsreiches Hotel Bären am See <https://www.blick.ch/schweiz/bern/aus-nach-287-jahren-migros-bank-schliesst-traditions-hotel/lc6y4nh>
  - 2026-12-02 Umweltamt legt vertrauliche Dokumente ins Altpapier – statt sie zu vernichten <https://www.blick.ch/schweiz/zentralschweiz/schwyz/schwyz-vertrauliche-strafbefehle-bei-schule-gefunden/qtz12xh>
  - 2026-12-02 «Das spricht für einen schweren Mangel beim Datenschutz» <https://www.blick.ch/schweiz/zentralschweiz/schwyz/sensible-strafakten-frei-zugaenglich-expertin-ordnet-ein/1900scr>
  - 2026-12-02 Jean-Paul C. (71) aus Fully VS vermisst <https://www.blick.ch/schweiz/westschweiz/wallis/vermisstmeldung-wer-hat-jean-paul-c-71-aus-fully-vs-gesehen/7hpdte9>
  - 2026-12-02 Frontalkollision in Haag SG – Mann schwer verletzt <https://www.blick.ch/schweiz/ostschweiz/st-gallen/frontalkollision-in-haag-mann-schwer-verletzt/8s9mkhl>
  - 2026-12-02 Basejumper (†39) stürzt ab und stirbt <https://www.blick.ch/schweiz/bern/basejumper-stuerzt-ab-und-stirbt-todesfall-in-lauterbrunnen-be/lr6t3hf>
  - 2026-12-02 Anhänger kippt auf Axenstrasse in den Gegenverkehr <https://www.blick.ch/schweiz/zentralschweiz/uri/mehrere-verletzte-auf-axenstrasse-anhaenger-kippt-in-gegenverkehr/032jwx1>
  - … 14 more: `python3 tools/plan_sweep.py <run-id> --items blick-ch`
notes …l returned the ten newest items with pubDate and link verbatim, so read the feed through WebFetch while the container is refused. Switch fetch_method to webfetch only if the 403 persists across fires.

## opensourcemalware — OpenSourceMalware [standard/active, new, lookback 24 h, rss, rel B]
url https://opensourcemalware.com/blog · feed https://opensourcemalware.com/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-03 PolinRider Improves Redundancy with Fake ESLint Task and Fake API Key <https://opensourcemalware.com/blog/polinrider-redundancy-eslint-gitlab>
notes …tHub data (the OVHcloud CLI release-asset replacement of 2026-10-19 rests on its analysis); feed https://opensourcemalware.com/rss.xml verified. Candidate: promote to active after 3 contributing runs.

## aws-security-blog — Amazon Threat Intelligence (AWS Security Blog) [standard/active, new, lookback 24 h, rss, rel B]
url https://aws.amazon.com/blogs/security/ · feed https://aws.amazon.com/blogs/security/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-03 Accelerating the adoption of post-quantum cryptography <https://aws.amazon.com/blogs/security/accelerating-the-adoption-of-post-quantum-cryptography/>
notes …11-17. Added as a candidate; promote after three contributing runs. | 2026-11-24 intel fire (v4.25): promoted candidate to active: cited by 3 or more distinct runs (state digest sources.promotion_due)

## unit42-timely-threat-intel — Palo Alto Networks Unit 42 timely threat intel (GitHub) [standard/active, new, lookback 24 h, bridge, rel B]
url https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel · feed https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commits/main.atom
probe: new, 1 unseen in-window item(s), 6 triaged and dropped by an earlier fire (`--items unit42-timely-threat-intel` lists them)
  - 2026-12-03 Update 2026-12-02-Golden-Gh0st-RAT-and-DLL-Side-Loading-Activity.txt <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/3857aa8a4f5d0f956aad18c5e8ebcbf411e341d8>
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

## ibm-xforce — IBM X-Force [standard/active, rotation, lookback 26 h, bridge, rel B]
url https://www.ibm.com/think/x-force
notes …6-09-02 (Shodan/OT local-government), then 2026-08-20, 2026-07-29 x2, 2026-06-12, 2026-05-21. No RSS. Health probe flags stale only because the hub page's own metadata date is 2025-03-27 (tool false positive; do not raise max_staleness_days to mask it). (2026-09-29T2134Z-audit) | 2026-10-19 intel run S3: `url` listing gives six post links, `extract` per post gives the date; newest post 2026-10-14.

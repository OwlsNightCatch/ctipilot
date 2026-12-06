# Your mission (S3)

Which primary technical research in-window changes how a defender reasons about a technique class? Which malware analyses carry detection-relevant behavior? Which new clusters or attribution shifts came from telemetry-holding labs? Did a periodic or annual report land (flag `ANNUAL REPORT — {name}`)? Shape: lab write-ups read in full (never the digest), original investigative reporting. A repackaging of another lab's finding is a lead to that lab.

# Slice S3 — 46 records (window 170 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row). An item marked `[covered? <term> → <entry>]` names a story that in-window entry carries: open it only when its title promises a development the entry lacks (`coverage_lookup.py check` prints the entry), and when the term is a false match, triage it as new.

## acronis-tru — Acronis Threat Research Unit (TRU) [standard/active, new, lookback 170 h, rss, rel B]
url https://www.acronis.com/en/tru/ · feed https://www.acronis.com/en-us/tru/feed.xml
probe: new, 1 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items acronis-tru` lists them)
  - 2026-11-30 Acronis Cyberthreats Update, November 2026 <https://www.acronis.com/en/tru/posts/acronis-cyberthreats-update-november-2026/> [covered? acronis → 2026-12-04/acronis-backup-plugin-for-cpanel-whm-and-plesk-extension-cve]
notes …r is three. Reached through the generic bridge transport where a direct fetch is refused. | 2026-10-04: S3 verified RSS https://www.acronis.com/en-us/tru/feed.xml (12 dated items); rss_url now pinned.

## ahnlab-asec — AhnLab ASEC [standard/active, new, lookback 170 h, bridge, rel B]
url https://asec.ahnlab.com/en/ · feed https://asec.ahnlab.com/en/feed/
probe: new, 2 unseen in-window item(s)
  - 2026-12-01 Ransom & Dark Web Issues Week 1, December 2026 <https://asec.ahnlab.com/en/96891/>
  - 2026-12-01 What Are the Two Backdoors Hidden in the Stock Trading Program? <https://asec.ahnlab.com/en/96898/>
notes … for a page that comes back walled. | 2026-12-03 (platform review, v4.64): fetch_method bridge, not rss: the feed reads only through the reader, while extract reads the listing and the posts directly.

## akamai-sirt — Akamai Security Intelligence Group [standard/active, new, lookback 170 h, rss, rel B]
url https://feeds.feedburner.com/akamai/blog
probe: new, 2 unseen in-window item(s), 7 triaged and dropped by an earlier fire (`--items akamai-sirt` lists them)
  - 2026-11-30 Black Friday 2026: AI Agents Reached Checkout <https://www.akamai.com/blog/trends/2026/nov/black-friday-2026-ai-agents-checkout>
  - 2026-11-30 Stronger Together in LATAM: Partners Are the First Line of Defense <https://www.akamai.com/blog/partners/2026/nov/stronger-together-latam-partners-first-line-defense>
notes …only a 1.7 KB fragment of a post body; use WebFetch for full Akamai post bodies. | 2026-10-17 (2026-10-17T0256Z-intel): S3: extract returned a full 10 KB post body; try extract first, WebFetch second.

## crowdstrike — CrowdStrike Threat Research [standard/active, new, lookback 170 h, rss, rel B]
url https://www.crowdstrike.com/en-us/blog/category.counter-adversary-operations/ · feed https://www.crowdstrike.com/en-us/blog/feed/
probe: new, 1 unseen in-window item(s), 8 triaged and dropped by an earlier fire (`--items crowdstrike` lists them)
  - 2026-11-30 At AWS re:Invent, CrowdStrike Connects Build to Runtime to Secure the Cloud AI Runs On <https://www.crowdstrike.com/en-us/blog/crowdstrike-connects-build-to-runtime-aws-reinvent/>
notes …). The probe keeps the dated all-blog feed, which carries product posts too. The health check now judges a titles-only feed by this same-host page, so the standing irrelevant verdict was a false flag.

## csa-labs — Cloud Security Alliance — Lab Space (Research Notes) [standard/active, new, lookback 170 h, bridge, rel C]
url https://labs.cloudsecurityalliance.org/research/ · recipe `sitemap https://labs.cloudsecurityalliance.org/news-sitemap.xml --prefix https://labs.cloudsecurityalliance.org/research/`
probe: new, 7 unseen in-window item(s), 9 triaged and dropped by an earlier fire (`--items csa-labs` lists them)
  - 2026-12-06 CISO Daily Briefing - December 6, 2026 <https://labs.cloudsecurityalliance.org/research/alt-ciso-briefing-2026-12-06/>
  - 2026-12-06 CISO Daily Briefing - December 6, 2026 <https://labs.cloudsecurityalliance.org/research/ciso-daily-briefing-20261206/>
  - 2026-12-06 The Monitorability Assumption Is Eroding: What AISI&#039;s Findings Mean for Oversight <https://labs.cloudsecurityalliance.org/research/csa-research-note-aisi-monitorability-erosion-oversight-cont/>
  - 2026-12-06 Telecom as Systemic Weak Link: Nokia&#039;s 2026 Threat Report <https://labs.cloudsecurityalliance.org/research/csa-research-note-telecom-ai-threat-systemic-dependency-noki/>
  - 2026-12-06 PingIDM Under Active Exploitation: Identity Governance as Attack Path <https://labs.cloudsecurityalliance.org/research/csa-research-note-pingidm-cve-2026-80325-identity-governance/> [covered? CVE-2026-80325 → 2026-12-05/cve-2026-80325-and-cve-2026-80326-ping-identity-pingidm]
  - 2026-12-06 Backup and MSP Consoles Under Fire: Veeam and Acronis Exploitation <https://labs.cloudsecurityalliance.org/research/csa-research-note-backup-msp-console-exploitation-veeam-acro/> [covered? acronis → 2026-12-04/acronis-backup-plugin-for-cpanel-whm-and-plesk-extension-cve]
  - 2026-12-06 AI Infrastructure Under Fire: What AWS MadPot Telemetry Reveals <https://labs.cloudsecurityalliance.org/research/csa-research-note-aws-madpot-ai-infrastructure-attack-surge/>
notes …e health check reads it inside the container (extract+direct), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## cyberscoop — CyberScoop [standard/active, new, lookback 170 h, rss, rel B]
url https://cyberscoop.com/ · feed https://cyberscoop.com/feed/
probe: new, 1 unseen in-window item(s), 15 triaged and dropped by an earlier fire (`--items cyberscoop` lists them)
  - 2026-11-29 Cryptographers form review group in the midst of rumors over encryption discoveries <https://cyberscoop.com/cryptography-incident-review-group-ai-encryption-rumors/>
notes …26-09-29: rss_url pinned to https://cyberscoop.com/feed/ (fetch_method is rss but the feed lived only in the notes, so it never reached the research slice). (2026-09-29 operator-directed setup review)

## darkreading — Dark Reading [standard/active, new, lookback 170 h, rss, rel C]
url https://www.darkreading.com/rss.xml
probe: new, 9 unseen in-window item(s), 16 triaged and dropped by an earlier fire (`--items darkreading` lists them)
  - 2026-12-04 How Frontier Models Change Everything &amp; Nothing About Cybersecurity <https://www.darkreading.com/cyber-risk/how-frontier-models-change-everything-nothing-about-cybersecurity>
  - 2026-12-04 A Security Skeptic's Guide to Frontier Model Speculation <https://www.darkreading.com/cyber-risk/security-skeptic-guide-frontier-model-speculation>
  - 2026-12-03 AWS Announces New Continuum Capabilities to Boost AI Security <https://www.darkreading.com/cloud-security/aws-ai-agent-security-features-re-invent>
  - 2026-11-30 Proofpoint's Varonis Bet Hinges on Taming AI Agents <https://www.darkreading.com/cloud-security/proofpoint-s-varonis-bet-hinges-on-taming-ai-agents>
  - 2026-11-30 Android Fraud Toolkit Puts 182 Banks in Crosshairs <https://www.darkreading.com/mobile-security/android-fraud-toolkit-182-banks-crosshairs>
  - 2026-11-30 The CISO's Evolving Role: From Risk to Resilience <https://www.darkreading.com/cybersecurity-operations/ciso-evolving-role-risk-resilience>
  - 2026-11-30 'React2Keys' Campaign Plunders Org Credentials via React2Shell <https://www.darkreading.com/application-security/react2keys-campaign-credentials-react2shell> [covered? react2keys → 2026-12-01/react2keys-react2shell-credential-harvest-cloudsek]
  - 2026-11-30 The Importance of Open Source for Securing AI Workloads: KubeCon 2026 Highlights <https://www.darkreading.com/cloud-security/open-source-secure-ai-workloads-kubecon-2026>
  - 2026-11-30 'TrojanPony' Targets AI Coding Tools, Sends Malware Galloping Across 400+ Repos <https://www.darkreading.com/application-security/trojanpony-ai-coding-tools-malware-400-repos>
notes …se the feed and pivot to the named primaries instead. | 2026-11-23 run (2026-11-23T0355Z-intel): extract falls through to the metered reader rung; prefer the feed item text where it carries the story.

## gambit-security — Gambit Security [standard/active, new, lookback 170 h, bridge, rel B]
url https://gambit.security/news-resources · recipe `sitemap https://gambit.security/sitemap.xml --prefix https://gambit.security/blog-posts/`
probe: new, 1 unseen in-window item(s) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-11-29 operational resilience dora <https://gambit.security/blog-posts/operational-resilience-dora>
notes …: the health check reads it inside the container (health_cmd), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## hackernews — The Hacker News [standard/active, new, lookback 170 h, rss, rel C]
url https://feeds.feedburner.com/TheHackersNews · feed https://feeds.feedburner.com/TheHackersNews
probe: new, 13 unseen in-window item(s), 2 already cited, 35 triaged and dropped by an earlier fire (`--items hackernews` lists them) · the feed reaches back only to 2026-11-30T20:46Z: read the listing for what the source published between the lookback start and then · the 7 with a security word in the title lead, newest first within each group
  - 2026-12-01 ARTEX AI Hacking Tool Used by Cybercriminals Can Be Hacked by Its Own Targets <https://thehackernews.com/2026/12/artex-ai-hacking-tool-used-by.html> [covered? artex → 2026-12-02/sophos-ctu-an-exposed-artex-operator-server-shows-about-100; artex → 2026-12-02/accenture-apex-labs-an-intrusion-at-a-us-financial]
  - 2026-12-01 New Protopterus Windows Spyware Found Targeting Families of Azerbaijani Political Prisoners <https://thehackernews.com/2026/12/new-protopterus-windows-spyware-found.html>
  - 2026-12-01 Hackers Breach Canada's Military Export Permit System in Suspected AI-Assisted Attack <https://thehackernews.com/2026/12/hackers-breach-canadas-military-export.html>
  - 2026-12-01 Hackers Exploit Rejetto HFS to Target Check Point Servers as CISA Flags Two Flaws <https://thehackernews.com/2026/12/hackers-exploit-rejetto-hfs-to-target.html> [covered? rejetto hfs → 2026-07-13/rejetto-hfs-session-forgery-prng-rce-cve-2026-61500; rejetto hfs → 2026-11-25/greynoise-gt13-check-point-management-servers]
  - 2026-11-30 GreedyRat Botnet Turns Hijacked Android TV Boxes Into Cash via Legitimate Bandwidth-Sharing Apps <https://thehackernews.com/2026/11/greedyrat-botnet-turns-hijacked-android.html>
  - 2026-11-30 easyDNS Breach Exposes Customer AWS Keys and Mail Password Hashes, with Key Misuse Reported <https://thehackernews.com/2026/11/easydns-breach-exposes-customer-aws.html>
  - 2026-11-30 ⚡ Weekly Recap: 1Password Breach, iPhone Attacks, Drupal Exploits, and the Encryption Backdoor Battle <https://thehackernews.com/2026/11/weekly-recap-1password-breach-iphone.html> [covered? 1password → 2026-11-26/1password-employee-github-account-backend-compromise]
  - 2026-12-03 NSA Urges Immediate Post-Quantum Migration After Undisclosed AI Cryptography Discoveries <https://thehackernews.com/2026/12/nsa-urges-immediate-post-quantum.html>
  - 2026-12-01 3 Winning Moves to Grow MSSP Profits and Keep SOC Costs Under Control <https://thehackernews.com/2026/12/3-winning-moves-to-grow-mssp-profits.html>
  - 2026-12-01 USB2Shell Linux Kernel Flaw Lets Malicious USB Devices Gain Root Access Without Login <https://thehackernews.com/2026/12/usb2shell-linux-kernel-flaw-lets.html>
  - 2026-12-01 Google to Let Users Stop AI Training on Their Data Without Losing Search History <https://thehackernews.com/2026/12/google-to-let-users-stop-ai-training-on.html>
  - 2026-12-01 Claude AI Finds Quantum Attack on ML-KEM and ML-DSA Math, but It Is Far From Practical <https://thehackernews.com/2026/12/anthropics-ai-discovers-new-attack-on.html>
  - … 1 more: `python3 tools/plan_sweep.py <run-id> --items hackernews`
notes …dit: C — aggregator/general security press, re-reports primary work; live, keep active as discovery. Always trace to primary before citing. | 2026-10-17 (2026-10-17T0256Z-intel): S3: both feeds are capped at 50 items (about 3.5 days), shorter than a 148 h lookback; supplement with `url https://thehackernews.com/2026/10/` (monthly archive, not strictly newest-first) and read each post with extract.

## helpnetsecurity — Help Net Security [standard/active, new, lookback 170 h, rss, rel C]
url https://www.helpnetsecurity.com/ · feed https://www.helpnetsecurity.com/feed/ · recipe `sitemap https://www.helpnetsecurity.com/news-sitemap.xml`
probe: new, 1 unseen in-window item(s)
  - 2026-12-06 Week in review: SAP tight-lipped on its GitHub environment breach, Patch Tuesday forecast <https://www.helpnetsecurity.com/2026/12/06/week-in-review-sap-tight-lipped-on-its-github-environment-breach-patch-tuesday-forecast/>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## huntress — Huntress Labs [standard/active, new, lookback 170 h, rss, rel B]
url https://www.huntress.com/blog · feed https://www.huntress.com/blog/rss.xml
probe: new, 1 unseen in-window item(s), 1 already cited, 5 triaged and dropped by an earlier fire (`--items huntress` lists them)
  - 2026-12-04 Huntress Selected to Help Protect America's Critical Infrastructure <https://www.huntress.com/blog/huntress-blue-team-resilient-si>
notes …dates inside; re-read it for later updates. | 2026-11-13 run: the RSS lags the site; after the feed, WebFetch https://www.huntress.com/blog (it showed the 2026-11-12 device-code post the feed lacked).

## infosec-magazine — Infosecurity Magazine [standard/active, new, lookback 170 h, rss, rel C]
url https://www.infosecurity-magazine.com/rss/news/
probe: new, 6 unseen in-window item(s), 23 triaged and dropped by an earlier fire (`--items infosec-magazine` lists them)
  - 2026-11-30 Ordinary Telegram Job Ads Tied to Iran-Branded Recruitment Network <https://www.infosecurity-magazine.com/news/telegram-job-ads-iran-recruitment/>
  - 2026-11-30 Exposed Server Reveals Rhysida Affiliate’s AI Use in Cyber-Attacks <https://www.infosecurity-magazine.com/news/exposed-server-reveals-rhysida/> [covered? rhysida → 2026-11-28/hunt-io-open-directories-swiss-tax-office-ntds-ifm]
  - 2026-11-30 RuneScape Developer Jagex Urges Password Changes After Breach <https://www.infosecurity-magazine.com/news/jagex-runescape-breach/>
  - 2026-11-30 AI-Linked Attack on College Board Disrupts Financial Aid Applications <https://www.infosecurity-magazine.com/news/ai-attack-college-board-financial/>
  - 2026-11-30 Boston Scientific Notifies Customers About Personal Data Breach <https://www.infosecurity-magazine.com/news/boston-scientific-customers/>
  - 2026-11-30 New Balance Japan Discloses Cyber Incident Affecting Online Store Customers <https://www.infosecurity-magazine.com/news/new-balance-japan-breach/>
notes …d — RSS and article WebFetch both work.. | 2026-07-05 admiralty audit: C — reputable trade press, mostly re-reporting with some original interviews; corroborate before acting. MEDIUM->C, stays active.

## jamf-threat-labs — Jamf Threat Labs [standard/active, new, lookback 170 h, rss, rel B]
url https://www.jamf.com/blog/category/jamf-threat-labs/ · feed https://www.jamf.com/blog/rss/
probe: new, 3 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items jamf-threat-labs` lists them)
  - 2026-12-03 AI Governance visibility update: drilling down into devices and users for a more informed AI policy <https://www.jamf.com/blog/ai-governance-visibility-devices-users/>
  - 2026-12-01 Workbrew joins the Jamf App Catalog! <https://www.jamf.com/blog/command-line-tools-now-in-the-jamf-app-catalog/>
  - 2026-11-30 SoundCloud: From Manual Mac Setup to Zero-Touch Deployment with Jamf <https://www.jamf.com/blog/soundcloud-mac-onboarding-jamf/>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## malware-news — malware.news [standard/active, new, lookback 170 h, rss, rel C]
url https://malware.news · feed https://malware.news/latest.rss
probe: new, 13 unseen in-window item(s), 17 triaged and dropped by an earlier fire (`--items malware-news` lists them) · the feed reaches back only to 2026-12-04T15:31Z: read the listing for what the source published between the lookback start and then
  - 2026-12-06 Medical Practice Network Hit by Ransomware: Data of Up to 225,000 Patients Affected <https://malware.news/t/medical-practice-network-hit-by-ransomware-data-of-up-to-225-000-patients-affected/127990>
  - 2026-12-06 AU: Woolworths Confirms Customer Data Stolen in Cyberattack on 14 Million-Record Database <https://malware.news/t/au-woolworths-confirms-customer-data-stolen-in-cyberattack-on-14-million-record-database/127989>
  - 2026-12-06 IT: Mooney confirms hacker attack, says no ransom was paid <https://malware.news/t/it-mooney-confirms-hacker-attack-says-no-ransom-was-paid/127988>
  - 2026-12-06 KR: Personal data of nearly 14,000 prosecution employees leaked through welfare website breach <https://malware.news/t/kr-personal-data-of-nearly-14-000-prosecution-employees-leaked-through-welfare-website-breach/127987>
  - 2026-12-06 Japanese artist bait hackers with 600 million fake identities <https://malware.news/t/japanese-artist-bait-hackers-with-600-million-fake-identities/127986>
  - 2026-12-06 Unmasking HasanBroker: How a Single Deleted Message Exposed the Founder of a Cybercriminal Forum <https://malware.news/t/unmasking-hasanbroker-how-a-single-deleted-message-exposed-the-founder-of-a-cybercriminal-forum/127985>
  - 2026-12-04 Checkmarx Named a Leader for the 8th Time in the 2026 Gartner® Magic Quadrant™ for Application Security Testing <https://malware.news/t/checkmarx-named-a-leader-for-the-8th-time-in-the-2026-gartner-magic-quadrant-for-application-security-testing/127967>
  - 2026-12-04 Falcon Exposure Management Introduces Compensating Control Awareness <https://malware.news/t/falcon-exposure-management-introduces-compensating-control-awareness/127966>
  - 2026-12-04 US banks are sharing Social Security numbers with advertising giants Reddit and X <https://malware.news/t/us-banks-are-sharing-social-security-numbers-with-advertising-giants-reddit-and-x/127965>
  - 2026-12-04 Four AWS containment workflows that run on one analyst approval <https://malware.news/t/four-aws-containment-workflows-that-run-on-one-analyst-approval/127964>
  - 2026-12-04 Extortion gang emails LifeStance patients a link to leaked data <https://malware.news/t/extortion-gang-emails-lifestance-patients-a-link-to-leaked-data/127963>
  - 2026-12-04 Sintesi riepilogativa delle campagne malevole nella settimana del 28 Novembre – 4 Dicembre <https://malware.news/t/sintesi-riepilogativa-delle-campagne-malevole-nella-settimana-del-28-novembre-4-dicembre/127962>
  - … 1 more: `python3 tools/plan_sweep.py <run-id> --items malware-news`
notes …atest.rss caps at 30 items and /c/news.rss fails; `?page=1..9` on latest.rss reaches back about a week (to 2026-10-02). | 2026-10-19 intel run S3: `feed https://malware.news/latest.rss?page=N 30` for N=1..3 reaches back to 2026-10-14 13:00 UTC; each topic summary carries the originating article link. | 2026-11-06 (S3): `feed ...latest.rss?page=N 30` for N=0..6 reaches back to 2026-10-29 12:35 UTC.

## ox-security — OX Security Blog [standard/active, new, lookback 170 h, rss, rel C]
url https://www.ox.security/feed/ · feed https://www.ox.security/feed/ · recipe `url --direct https://www.ox.security/feed/`
probe: new, 1 unseen in-window item(s)
  - 2026-11-30 New at OX: Scan history, Codex support and AIDR integrations <https://www.ox.security/blog/new-at-ox-scan-history-codex-support-and-aidr-integrations/>
notes …ed at the feed (https://www.ox.security/feed/), the only endpoint that answers from the container; the blog page URL 403s every UA and extract returns it empty. Cite the post URLs taken from the feed.

## recordedfuture-insikt — Recorded Future Insikt Group [standard/active, new, lookback 170 h, rss, rel B]
url https://www.recordedfuture.com/research/insikt-group · feed https://www.recordedfuture.com/feed
probe: new, 1 unseen in-window item(s), 3 triaged and dropped by an earlier fire (`--items recordedfuture-insikt` lists them)
  - 2026-11-30 When Digital Risk Becomes Organizational Risk: Connecting Brand and Network Intelligence <https://www.recordedfuture.com/blog/digital-organizational-risk>
notes … with that rss_url; the /research/insikt-group landing page remains a mission page with no dated listing and should not be used for discovery. Contributed the crypting-services market survey this run.

## sans-isc — SANS Internet Storm Center [standard/active, new, lookback 170 h, rss, rel B]
url https://isc.sans.edu/diaryarchive.html · feed https://isc.sans.edu/rssfeed.xml · recipe `feed https://isc.sans.edu/rssfeed.xml 10`
probe: partial, 0 unseen in-window item(s), 10 triaged and dropped by an earlier fire (`--items sans-isc` lists them) — every item the feed holds is cited or triaged, but it reaches back only to 2026-12-01T02:00Z · the feed reaches back only to 2026-12-01T02:00Z: read the listing for what the source published between the lookback start and then
notes …emotion, and no user-agent rotation against the block. Items are reachable only through individual diary pages that search surfaces. | 2026-11-29 (2026-11-29T1406Z-audit): the G3 re-sweep read the direct feed (`feed https://isc.sans.edu/rssfeed.xml`) with 10 dated items to 2026-11-29 and the health snapshot of the same day reads it relevant, so the 2026-11-27 block was transient; recipe unchanged.

## schneier — Schneier on Security [standard/active, new, lookback 170 h, rss, rel C]
url https://www.schneier.com/blog/ · feed https://www.schneier.com/feed/atom/ · recipe `extract https://www.schneier.com/`
probe: new, 4 unseen in-window item(s), 4 triaged and dropped by an earlier fire (`--items schneier` lists them)
  - 2026-12-02 Location Detection Using Quantum Mechanics <https://www.schneier.com/blog/archives/2026/12/location-detection-using-quantum-mechanics.html>
  - 2026-12-01 A Three-Point Plan for AI Regulation <https://www.schneier.com/blog/archives/2026/12/a-three-point-plan-for-ai-regulation.html>
  - 2026-11-30 Will AI Break Cryptography This Week? <https://www.schneier.com/blog/archives/2026/11/will-ai-break-cryptography-this-week.html>
  - 2026-11-30 Reclaiming AI for the Public Good <https://www.schneier.com/blog/archives/2026/11/reclaiming-ai-for-the-public-good.html>
notes …ainer, and the reader passes the feed through as raw XML, which the probe and `feed` now parse with dates (before, the reader fallback found no items). Where the reader is out too, read with WebFetch.

## securityaffairs — Security Affairs [standard/active, new, lookback 170 h, rss, rel C]
url https://securityaffairs.com/ · feed https://securityaffairs.com/feed
probe: new, 8 unseen in-window item(s), 23 triaged and dropped by an earlier fire (`--items securityaffairs` lists them)
  - 2026-12-06 Security Affairs newsletter Round 607 by Pierluigi Paganini – INTERNATIONAL EDITION <https://securityaffairs.com/204767/security/security-affairs-newsletter-round-607-by-pierluigi-paganini-international-edition.html>
  - 2026-12-06 Greece takes tax portal offline after cyberattack on government systems <https://securityaffairs.com/204752/intelligence/greece-takes-tax-portal-offline-after-cyberattack-on-government-systems.html>
  - 2026-12-03 Update Your iPhone Now: WhatsApp Will Log Out Vulnerable Users <https://securityaffairs.com/204574/security/update-your-iphone-now-whatsapp-will-log-out-vulnerable-users.html>
  - 2026-11-30 Open Directories Expose a Crew Targeting US Hospitals and Law Firms <https://securityaffairs.com/204278/cyber-crime/open-directories-expose-a-crew-targeting-us-hospitals-and-law-firms.html>
  - 2026-11-30 Hex.pm Attack Exposes a Flaw Dating Back to 2016 <https://securityaffairs.com/204298/cyber-crime/hex-pm-attack-exposes-a-flaw-dating-back-to-2016.html>
  - 2026-11-29 SECURITY AFFAIRS AI-CYBERSECURITY NEWSLETTER ROUND 10 <https://securityaffairs.com/204269/ai/security-affairs-ai-cybersecurity-newsletter-round-10.html>
  - 2026-11-29 SECURITY AFFAIRS MALWARE NEWSLETTER ROUND 124 <https://securityaffairs.com/204244/malware/security-affairs-malware-newsletter-round-124.html>
  - 2026-11-29 Security Affairs newsletter Round 606 by Pierluigi Paganini – INTERNATIONAL EDITION <https://securityaffairs.com/204231/security/security-affairs-newsletter-round-606-by-pierluigi-paganini-international-edition.html>
notes …y outlet; always pivot to the primary advisory it links. Status stays active. | 2026-11-02 intel run (S3): rss_url pinned to https://securityaffairs.com/feed; `?paged=N` pages back ten items per page.

## securityweek — SecurityWeek [standard/active, new, lookback 170 h, rss, rel B]
url https://www.securityweek.com/ · feed https://www.securityweek.com/feed/
probe: new, 5 unseen in-window item(s), 35 triaged and dropped by an earlier fire (`--items securityweek` lists them) · the feed reaches back only to 2026-11-30T12:00Z: read the listing for what the source published between the lookback start and then
  - 2026-12-01 Anthropic Delays the Training of Its Latest AI Model Over Safety Concerns <https://www.securityweek.com/anthropic-delays-the-training-of-its-latest-ai-model-over-safety-concerns/>
  - 2026-11-30 pCloud Says Hackers Accessed Encrypted Password Manager Data <https://www.securityweek.com/pcloud-says-hackers-accessed-encrypted-password-manager-data/> [covered? pcloud → 2026-12-02/pcloud-pass-intrusion-attackers-gained-access-to-an-encrypte]
  - 2026-11-30 ‘4HTTP2SHELL’ Cacti Vulnerability Exploited in Attacks <https://www.securityweek.com/4http2shell-cacti-vulnerability-exploited-in-attacks/> [covered? cacti → 2026-11-28/cacti-1-2-31-4http2root-guest-session-rce-zero-day]
  - 2026-11-30 SAT Administrator College Board Breached in AI-Assisted Attack <https://www.securityweek.com/sat-administrator-college-board-breached-in-ai-assisted-attack/>
  - 2026-11-30 Quantum and Cybersecurity – Everything You Wanted to Know, but Were Afraid to Ask <https://www.securityweek.com/quantum-and-cybersecurity-everything-you-wanted-to-know-but-were-afraid-to-ask/>
notes …0-25T1308Z-audit): source_health needs-content-fix (extract of the homepage returns widget text only); the WordPress feed https://www.securityweek.com/feed/ reads direct with dated items, so the record is now rss with that feed; WebFetch stays the fallback for article bodies extract cannot read. | 2026-11-11 run note: the feed is only 10 items deep; a 146 h lookback needs WebFetch of the homepage.

## sentinellabs — SentinelOne / SentinelLabs [standard/active, new, lookback 170 h, rss, rel B]
url https://www.sentinelone.com/labs/ · feed https://www.sentinelone.com/labs/feed/
probe: new, 1 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items sentinellabs` lists them)
  - 2026-11-30 Blinding LLM Agents | Open-Source Tool Aims to Defeat AI-Assisted Reverse Engineering <https://www.sentinelone.com/labs/blinding-llm-agents-open-source-tool-aims-to-defeat-ai-assisted-reverse-engineering/>
notes …s pinned as rss_url. | 2026-11-04 (intel run 2026-11-04T0256Z): feed https://www.sentinelone.com/labs/feed/ reads directly; `extract` of an article is served through the reader (direct fetch blocked).

## socradar — SOCRadar (Threat Research Unit) [standard/active, new, lookback 170 h, bridge, rel C]
url https://socradar.io/blog/ · feed https://socradar.io/feed/
probe: new, 5 unseen in-window item(s), 7 triaged and dropped by an earlier fire (`--items socradar` lists them)
  - 2026-12-01 WP Rocket Vulnerability CVE-2026-125812 Lets Attackers Plant PHP Files <https://socradar.io/blog/wp-rocket-vulnerability-cve-2026-125812/> [covered? CVE-2026-125812 → 2026-11-29/wp-rocket-cve-2026-125812-unauthenticated-php-file-write]
  - 2026-11-30 RSA-2048 Is Not Broken: What’s Behind the AI Lab Rumor <https://socradar.io/blog/rsa-2048-break-rumor-ai-cryptanalysis/>
  - 2026-11-30 SOCRadar Threat Intelligence Is Now Available as a Connector for Microsoft Copilot Studio Agents <https://socradar.io/blog/socradar-xti-mcp-microsoft-connector-copilot-studio/>
  - 2026-11-30 AI Agents Compromised Payment Processors: 737,793 Cards Breached <https://socradar.io/blog/ai-agents-compromised-payment-processors-737793-cards/>
  - 2026-11-30 McKesson, Alaska Airlines, BAE Systems, Alfa Bank, Windows Zero-Day, FortiGate Access, and Heritage Telecom <https://socradar.io/blog/mckesson-alaska-airlines-bae-alfa-bank/>
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## sophos-xops — Sophos X-Ops (incl. former Secureworks CTU) [standard/active, new, lookback 170 h, rss, rel B]
url https://www.sophos.com/en-us/blog · feed https://www.sophos.com/en-us/blog/feed?id=blt6f15f4f7deaf4242
probe: new, 2 unseen in-window item(s), 1 already cited, 6 triaged and dropped by an earlier fire (`--items sophos-xops` lists them) · the feed reaches back only to 2026-12-01T00:00Z: read the listing for what the source published between the lookback start and then
  - 2026-12-01 The State of Ransomware in Enterprise 2026 <https://www.sophos.com/en-us/blog/the-state-of-ransomware-in-enterprise-2026>
  - 2026-12-01 Malware in, verdict out: Sophos at AVAR 2026 <https://www.sophos.com/en-us/blog/malware-in-verdict-out-sophos-at-avar-2026>
notes …credit. When that fails too, read the listing with WebFetch (cti-research rung 4). The threat-research category feed news.sophos.com/en-us/category/threat-research/feed/ also reads through the reader. | 2026-12-05 (2026-12-05T0355Z-intel) every sophos.com read timed out again (sweep and a re-probe); egress problem recorded 2026-12-02/03, not content death; read the feed with WebFetch; no demotion.

## unit42 — Palo Alto Networks Unit 42 [standard/active, new, lookback 170 h, rss, rel B]
url https://unit42.paloaltonetworks.com/ · feed https://unit42.paloaltonetworks.com/feed/
probe: new, 1 unseen in-window item(s), 2 already cited, 3 triaged and dropped by an earlier fire (`--items unit42` lists them)
  - 2026-12-01 Incident Response at a Tipping Point: Why Agentic Attacks Demand Faster Decisions <https://unit42.paloaltonetworks.com/incident-response-tipping-point/>
notes …-12-01: the CyberAv3ngers OT staging analysis (2026-11-30) reads in full with `extract` and is the primary of the published entry 2026-12-01/unit42-cyberav3ngers-tgr-sta-1128-vps-staging-exposed-plcs.

## zimperium-zlabs — Zimperium zLabs [standard/active, new, lookback 170 h, rss, rel B]
url https://zimperium.com/blog · feed https://zimperium.com/blog/rss.xml
probe: partial, 0 unseen in-window item(s), 5 triaged and dropped by an earlier fire (`--items zimperium-zlabs` lists them) — every item the feed holds is cited or triaged, but it reaches back only to 2026-11-30T18:38Z · the feed reaches back only to 2026-11-30T18:38Z: read the listing for what the source published between the lookback start and then
notes …ss.xml (dated items, newest 2026-10-29): `feed https://zimperium.com/blog/rss.xml 10`, then `extract <post>`. | 2026-12-03 (platform review, v4.64): fetch_method webfetch -> rss: its feed reads directly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## symantec-security-com — Symantec / Broadcom (Threat Hunter Team) [standard/active, new, lookback 170 h, bridge, rel B]
url https://www.security.com/threat-intelligence · feed https://www.security.com/rss/v1/blogs/rss.xml
probe: new, 1 unseen in-window item(s), 2 triaged and dropped by an earlier fire (`--items symantec-security-com` lists them)
  - 2026-11-30 A Historic First for Endpoint Security <https://www.security.com/product-insights/historic-first-endpoint-security>
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## air-security — AIR Security [standard/candidate, new, lookback 170 h, bridge, rel B]
url https://www.air.security/blog · recipe `sitemap https://www.air.security/sitemap.xml --prefix https://www.air.security/blog-posts/`
probe: new, 5 unseen in-window item(s), 2 triaged and dropped by an earlier fire (`--items air-security` lists them) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-11-30 fake it <https://www.air.security/blog-posts/fake-it>
  - 2026-11-30 repojacking <https://www.air.security/blog-posts/repojacking>
  - 2026-11-30 skilljacking <https://www.air.security/blog-posts/skilljacking>
  - 2026-11-30 mcpjacking <https://www.air.security/blog-posts/mcpjacking>
  - 2026-11-30 websec <https://www.air.security/blog-posts/websec>
notes …: the health check reads it inside the container (health_cmd), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## imperva-threat-research — Imperva Threat Research (Red Team validation write-ups) [standard/active, new, lookback 170 h, bridge, rel B]
url https://www.imperva.com/blog/ · feed https://www.imperva.com/blog/feed
probe: new, 3 unseen in-window item(s), 2 triaged and dropped by an earlier fire (`--items imperva-threat-research` lists them)
  - 2026-11-30 Thales Expands Collaboration with AWS to Strengthen Cloud Security and AI Protection <https://www.imperva.com/blog/thales-expands-collaboration-aws-strengthen-cloud-security-ai-protection/>
  - 2026-11-30 Ghost Bits: Imperva Customers Protected Against Unicode Encoding Bypass Attacks <https://www.imperva.com/blog/ghost-bits-imperva-customers-protected-against-unicode-encoding-bypass-attacks/>
  - 2026-11-29 Two Breaches, One Day: How Secure Are the Keys in Your Management APIs? <https://www.imperva.com/blog/two-breaches-one-day-how-secure-are-the-keys-in-your-management-apis/>
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-12-01). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## gitguardian — GitGuardian (blog) [standard/candidate, new, lookback 170 h, rss, rel B]
url https://blog.gitguardian.com/ · feed https://blog.gitguardian.com/rss/
probe: new, 1 unseen in-window item(s), 6 triaged and dropped by an earlier fire (`--items gitguardian` lists them)
  - 2026-11-30 8 Easy Steps to Set Up Multiple GitHub Accounts <https://blog.gitguardian.com/8-easy-steps-to-set-up-multiple-git-accounts/>
notes …covered the publisher). Feed `feed https://blog.gitguardian.com/rss/` reads directly with dated items; most posts are product content, so judge each item. Candidate: promote after 3 contributing runs.

## apiiro-research — Apiiro (application security research blog) [standard/candidate, new, lookback 170 h, bridge, rel B]
url https://apiiro.com/blog/ · recipe `sitemap https://apiiro.com/functions/sitemap?section=blog`
probe: new, 8 unseen in-window item(s), 2 triaged and dropped by an earlier fire (`--items apiiro-research` lists them) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-02 this go trojan tells ai code review to look away <https://apiiro.com/blog/this-go-trojan-tells-ai-code-review-to-look-away>
  - 2026-12-02 gitdoor <https://apiiro.com/blog/gitdoor> [covered? gitdoor → 2026-11-23/operation-shadowcloud-gitdoor-graphdoor-meshagent-gov-c2]
  - 2026-11-30 malicious mcp servers miou <https://apiiro.com/blog/malicious-mcp-servers-miou>
  - 2026-11-29 litellm 1 107 0 pypi wheel compromise credential stealer <https://apiiro.com/blog/litellm-1-107-0-pypi-wheel-compromise-credential-stealer>
  - 2026-11-29 php2shell php rce cve 2026 109618 <https://apiiro.com/blog/php2shell-php-rce-cve-2026-109618> [covered? CVE-2026-109618 → 2026-10-22/pan-os-panorama-php2shell-mgmt-interface-no-fixed-release; php2shell → 2026-05-15/cve-2026-46300-linux-kernel-local-privilege-escalation-via-x]
  - 2026-11-29 brotli decoder out of bounds write pypi brotli brotlicffi <https://apiiro.com/blog/brotli-decoder-out-of-bounds-write-pypi-brotli-brotlicffi>
  - 2026-11-29 brotli decoder out of bounds write nodejs bun runtimes <https://apiiro.com/blog/brotli-decoder-out-of-bounds-write-nodejs-bun-runtimes>
  - 2026-11-29 brotli decoder out of bounds write net powershell go envoy <https://apiiro.com/blog/brotli-decoder-out-of-bounds-write-net-powershell-go-envoy>
notes …ecret exposure (the Claude Code settings.local.json study of 2026-11-05); reads with `extract`; no feed found. | 2026-12-03 (platform review): the probe reads the blog section sitemap (lastmod dated).

## blackpoint-cyber — Blackpoint Cyber (Adversary Pursuit Group) [standard/active, new, lookback 170 h, bridge, rel B]
url https://blackpointcyber.com/blog/ · recipe `sitemap https://blackpointcyber.com/bp_resources-sitemap.xml --prefix https://blackpointcyber.com/blog/`
probe: new, 3 unseen in-window item(s), 2 triaged and dropped by an earlier fire (`--items blackpoint-cyber` lists them) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-11-30 itdr vs xdr <https://blackpointcyber.com/blog/itdr-vs-xdr/>
  - 2026-11-30 understanding detection response acronyms <https://blackpointcyber.com/blog/understanding-detection-response-acronyms/>
  - 2026-11-30 empowering msps with blackpoints cloud mdr <https://blackpointcyber.com/blog/empowering-msps-with-blackpoints-cloud-mdr/>
notes …so the planner probes the lastmod dates of /blog/ URLs and skips the record when nothing changed in its lookback (1325Z retro R2). Titles are slugs and lastmod is a change date, never a citation date.

## unit42-timely-threat-intel — Palo Alto Networks Unit 42 timely threat intel (GitHub) [standard/candidate, new, lookback 170 h, bridge, rel B]
url https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel · feed https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commits/main.atom
probe: new, 2 unseen in-window item(s), 9 triaged and dropped by an earlier fire (`--items unit42-timely-threat-intel` lists them)
  - 2026-12-01 Update 2026-11-29-Trojanized-applications-in-app-store.txt <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/7f24edc3282b1fe9ac2f5bfd20e601cc770710a2>
  - 2026-11-30 Add files via upload <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/30f295e5f10df41973265e979c7e052c9c8d592e>
notes …55Z-intel). Promotion now counts only the source's own account, raw.githubusercontent.com included (content_model.cites_source), so one more contributing run promotes it. Candidates stay in the sweep.

## nau-ch — nau.ch (Keystone-SDA relay, carries cantonal communiqués verbatim) [standard/candidate, rotation, lookback 170 h, bridge, rel C]
url https://www.nau.ch/
notes …s (the Basel-Stadt PHP shutdown notice); /rss is 404, so discover through the homepage href scan and read articles with `extract`. Candidate: promote to active after 3 contributing runs. | 2026-11-04 (intel run 2026-11-04T0256Z): `url https://www.nau.ch/news/digital` is the productive listing (the homepage returns about 180 article links and few cyber items); `extract` of an article reads in full.

## nict-cynex-lettice — NICT CYNEX (LETTICE threat-intelligence analysis team) [standard/candidate, rotation, lookback 170 h, bridge, rel A]
url https://cynex.nict.go.jp/library/
notes …(2026-11-01T1312Z-audit): G3 recipe: `extract` and WebFetch return a JS shell; only `jina https://cynex.nict.go.jp/library/` returns the dated item list, so this source spends reader credit. | 2026-11-16 (intel): `python3 tools/fetch_source.py url https://cynex.nict.go.jp/js/data/library-results.json --direct` returns the full dated item list without reader credit; newest item then was 2026-10-13.

## plc2shell-limes — Limes Security GmbH (plc2shell.com) [standard/candidate, rotation, lookback 170 h, bridge, rel B]
url https://plc2shell.com/en/plc2shell-vulnerability/
notes …Added 2026-12-05T0355Z-intel: discoverer's primary for the CODESYS PLC2Shell research (about 40 CODESYS findings, eleven published so far), with an internet exposure scan and a withheld-exploit statement; cited in the CODESYS Control entry. Reads cleanly with extract; the project page and its internet-exposure sub-page are the sweep targets.

## previdian — Previdian (exploitation intelligence) [standard/active, rotation, lookback 170 h, bridge, rel C]
url https://previdian.com/CVE-2026-21589
notes … extract, jina and WebFetch, so the exploited-vulnerability list cannot be swept. | 2026-11-07 run 2026-11-07T0256Z-intel: per-CVE telemetry pages read with `extract https://previdian.com/CVE-<id>` (CVE-2026-123158 read with counts and timeline). | 2026-11-24 intel fire (v4.25): per-CVE pages (https://previdian.com/CVE-<id>) carry the honeypot-attempt telemetry; the homepage links the recent ones.

## accenture-apex-labs — Accenture APEX Labs (cyber-intelligence reports) [standard/candidate, rotation, lookback 170 h, bridge, rel B]
url https://accenture.github.io/cyber-intelligence/micollab-exploitation/
notes …timeline, primary for the 2026-11-26 report that Mitel MiCollab MISA-2026-0012 was exploited before its advisory; reads cleanly with `extract <URL>`; the site listing was not read. | 2026-12-02 2026-12-02 run: the ARTEX-style financial-sector intrusion report is the primary of a new incident entry (second contributing run); the listing has no dates, so take the date from extract of the report URL.

## dfirreport — The DFIR Report [standard/active, rotation, lookback 170 h, rss, rel B]
url https://thedfirreport.com/ · feed https://thedfirreport.com/feed/
probe: stale-feed — 2026-08-24
notes …ange. Low cadence (~1-2/month) is the publisher's pace, not a fetch failure; drill the per-article URL via webfetch for full body. | 2026-10-24 (main): source_health flagged stale-content at the default 60 days; publisher cadence of roughly one to two posts a month (newest 2026-08-24, 61 days); the extract listing and feed read fine, so a longer staleness limit fits; max_staleness_days set to 120.

## elttam-blog — elttam (security research blog) [standard/candidate, rotation, lookback 170 h, bridge, rel B]
url https://www.elttam.com/blog · feed https://www.elttam.com/blog/rss.xml
probe: stale-feed — 2026-09-23
notes …CIPE: `extract https://www.elttam.com/blog` then `extract <post URL>`; not verified. (2026-10-02T0404Z-intel) | 2026-10-03 S3: the listing extract redirects to /resources; use `feed https://www.elttam.com/blog/rss.xml 15` (dated) then `extract <post>`. Bursty cadence, one post per 3 to 6 weeks. (2026-10-03T0404Z-intel) | 2026-12-03 (platform review): dated RSS at /blog/rss.xml. The probe reads it.

## f6-press-releases — F6 press releases (Russian incident-response vendor) [standard/candidate, rotation, lookback 170 h, bridge, rel B]
url https://www.f6.ru/media-center/press-releases/
notes …2026-11-21 added as a candidate: Original incident-response report of the first exploitation of Cisco Expressway CVE-2026-76466 (2026-11-18) with a log marker and stop-gap, which S1 and S3 both reached only through relays until `extract` read it. Russian; translate. | 2026-12-06 `extract https://www.f6.ru/media-center/press-releases/` (jina) lists Russian-dated releases inline.

## ibm-xforce — IBM X-Force [standard/active, rotation, lookback 170 h, bridge, rel B]
url https://www.ibm.com/think/x-force · recipe `sitemap https://www.ibm.com/think/x-force --prefix https://www.ibm.com/think/x-force/`
probe: baseline — first read of a sitemap without dates: its 6 pages are recorded, and the next fire's probe lists the pages added since
notes …ps://www.ibm.com/think/x-force --max-chars 0`, grep /think/x-force/<slug> hrefs, then `extract <post>` for date_published; newest post 2026-12-04. | 2026-12-06 probe reads the hub as an HTML listing (sitemap --prefix /think/x-force/, six post links with titles, no dates): a new post shows as a page new to the listing since the last fire's read; extract <post> gives date_published (platform review)

## lumen-black-lotus-labs — Lumen Black Lotus Labs [standard/active, rotation, lookback 170 h, bridge, rel B]
url https://www.lumen.com/en-us/security/black-lotus-labs.html · recipe `url --direct https://www.lumen.com/blog/query-index.json`
notes …'s url is a landing page. | 2026-11-02 intel run (S3): in query-index.json `lastModified` is bulk-rewritten and is not the publication date; use `blogPublishedDate`. | 2026-11-22 run 2026-11-22T0355Z-intel: health_cmd set to `url --direct https://www.lumen.com/blog/query-index.json` (the landing page shows no dated posts, which made the check call the source stale; S3 saw a post dated 2026-10-28).

## mozilla-ca-compliance-bugzilla — Mozilla CA Certificate Compliance (Bugzilla) [standard/candidate, rotation, lookback 170 h, bridge, rel A]
url https://bugzilla.mozilla.org/rest/bug?product=CA%20Program&component=CA%20Certificate%20Compliance&order=changeddate%20DESC&limit=10&include_fields=id,summary,last_change_time,status
notes …A incident titles) with no security vocabulary the health check recognises; the recipe itself reads (it fed the eMudhra update). Not a dead source. | 2026-11-13 (2026-11-13T0256Z-intel): content_scope general-news: the REST rows are CA incident titles (PKI vocabulary, not the generic security terms the relevance floor counts); the recipe reads dated rows, relevance is judged by the research sweep.

## sans-newsbites — SANS NewsBites [standard/active, rotation, lookback 170 h, bridge, rel C]
url https://www.sans.org/newsletters/newsbites/ · recipe `sitemap https://www.sans.org/newsletters/newsbites/ --prefix https://www.sans.org/newsletters/newsbites/`
probe: baseline — first read of a sitemap without dates: its 12 pages are recorded, and the next fire's probe lists the pages added since
notes …ainer (extract+direct), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled. | 2026-12-06 health_cmd: the NewsBites listing page read as an undated sitemap (v4.68, 12 issue links titled by their headlines, compared with the last fire's read). Prompted by the platform review of 2026-12-06 (unprobed active records).

## swarmcha-se — Rowan Howard-Jones (swarmcha.se) [standard/candidate, rotation, lookback 170 h, bridge, rel B]
url https://swarmcha.se/ · recipe `url --direct https://swarmcha.se/`
notes …634Z-audit) | 2026-10-10: use `url --direct https://swarmcha.se/` for the listing; `extract` of the listing spends reader credit. | 2026-12-03 (platform review, v4.64): fetch_method webfetch -> bridge: the health check reads it inside the container (health_cmd), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## trellix — Trellix Blogs [standard/active, rotation, lookback 170 h, webfetch, rel B]
url https://www.trellix.com/blogs/
notes …ate. | 2026-12-06 platform review: fetch_method bridge to webfetch. Direct reads time out from the container (2026-12-03, 2026-12-05) and extract reads the listing only through the reader, so every health sweep filed a needs-content-fix repair order for a known wall. WebFetch reads outside the container, the health check now reports the record as webfetch-only, and extract stays worth a try first.

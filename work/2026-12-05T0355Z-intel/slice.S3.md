# Your mission (S3)

Which primary technical research in-window changes how a defender reasons about a technique class? Which malware analyses carry detection-relevant behavior? Which new clusters or attribution shifts came from telemetry-holding labs? Did a periodic or annual report land (flag `ANNUAL REPORT — {name}`)? Shape: lab write-ups read in full (never the digest), original investigative reporting. A repackaging of another lab's finding is a lead to that lab.

# Slice S3 — 46 records (window 26 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row).

## acronis-tru — Acronis Threat Research Unit (TRU) [standard/active, new, lookback 74 h, rss, rel B]
url https://www.acronis.com/en/tru/ · feed https://www.acronis.com/en-us/tru/feed.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-03 The exceptions that never expire <https://www.acronis.com/en/tru/posts/the-exceptions-that-never-expire/>
notes …r is three. Reached through the generic bridge transport where a direct fetch is refused. | 2026-10-04: S3 verified RSS https://www.acronis.com/en-us/tru/feed.xml (12 dated items); rss_url now pinned.

## checkpoint-research — Check Point Research [standard/active, new, lookback 66 h, rss, rel B]
url https://research.checkpoint.com/ · feed https://research.checkpoint.com/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-04 Hidden Infostealers in Browser Extensions: A YouTube Campaign Targeting Roblox Players <https://research.checkpoint.com/2026/hidden-infostealers-in-browser-extensions-a-youtube-campaign-targeting-roblox-players/>
notes … rss_url pinned to https://research.checkpoint.com/feed/ (fetch_method is rss but the feed lived only in the notes, so it never reached the research slice). (2026-09-29 operator-directed setup review)

## crowdstrike — CrowdStrike Threat Research [standard/active, new, lookback 26 h, rss, rel B]
url https://www.crowdstrike.com/blog/category/counter-adversary-operations/ · feed https://www.crowdstrike.com/en-us/blog/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-04 Falcon Exposure Management Introduces Compensating Control Awareness <https://www.crowdstrike.com/en-us/blog/falcon-exposure-management-compensating-control-awareness/>
notes …9Z-audit): The feed is only about 10 items deep (about 3 days); check an article's JSON-LD datePublished with `url --direct`, because trafilatura's date on the category page is the last-modified date.

## csa-labs — Cloud Security Alliance — Lab Space (Research Notes) [standard/active, new, lookback 26 h, bridge, rel C]
url https://labs.cloudsecurityalliance.org/research/ · recipe `sitemap https://labs.cloudsecurityalliance.org/news-sitemap.xml --prefix https://labs.cloudsecurityalliance.org/research/`
probe: new, 8 unseen in-window item(s)
  - 2026-12-04 Frontier Ready Daily - 04 December 2026 <https://labs.cloudsecurityalliance.org/research/frontier-ready-daily-20261204/>
  - 2026-12-04 CISO Daily Briefing - 2026-12-04 <https://labs.cloudsecurityalliance.org/research/alt-ciso-briefing-2026-12-04/>
  - 2026-12-04 CISO Daily Briefing - 2026-12-04 <https://labs.cloudsecurityalliance.org/research/ciso-daily-briefing-20261204/>
  - 2026-12-04 Shared Dependencies, Shared Failure: Supervisors Flag AI Concentration as Cyber Risk Amplifier <https://labs.cloudsecurityalliance.org/research/csa-research-note-financial-supervisors-ai-common-vulnerabil/>
  - 2026-12-04 Your Risk Register Expired: Revisiting Risk Acceptances After Zero Energy <https://labs.cloudsecurityalliance.org/research/csa-research-note-ncsc-risk-acceptance-reset-zero-energy-202/>
  - 2026-12-04 Eighteen Years Below Secure Boot: The EDK II PXE Flaw <https://labs.cloudsecurityalliance.org/research/csa-research-note-edk2-pxe-cve-2026-97631-firmware-patch-gap/>
  - 2026-12-04 AI-Enabled Intrusion in Canada&#039;s Federal Networks: Lessons for Defenders <https://labs.cloudsecurityalliance.org/research/csa-research-note-canada-government-ai-enabled-intrusion-202/>
  - 2026-12-04 When the App Enforces the OS: WhatsApp, Web Exploits, and Legacy iPhones <https://labs.cloudsecurityalliance.org/research/csa-research-note-whatsapp-ios-web-zero-click-eol-devices-20/>
notes …e health check reads it inside the container (extract+direct), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## cyberscoop — CyberScoop [standard/active, new, lookback 26 h, rss, rel B]
url https://cyberscoop.com/ · feed https://cyberscoop.com/feed/
probe: new, 3 unseen in-window item(s)
  - 2026-12-04 Attackers move swiftly to exploit flaws in OpenEMR, open-source tool that serves 200 million patients <https://cyberscoop.com/openemr-vulnerabilities-exploited-vulncheck-cisa-kev/>
  - 2026-12-04 NIST mulls more ‘aggressive’ timeline on PQC migration as Google phases out older forms of encryption <https://cyberscoop.com/nist-post-quantum-encryption-standards-deprecation-timeline/>
  - 2026-12-04 F5 to buy AI agent security firm Zenity for about $700 million <https://cyberscoop.com/f5-to-acquire-zenity-ai-agent-security/>
notes …26-09-29: rss_url pinned to https://cyberscoop.com/feed/ (fetch_method is rss but the feed lived only in the notes, so it never reached the research slice). (2026-09-29 operator-directed setup review)

## darkreading — Dark Reading [standard/active, new, lookback 26 h, rss, rel C]
url https://www.darkreading.com/rss.xml
probe: new, 4 unseen in-window item(s)
  - 2026-12-04 Millions of PLCs At Risk From 40 New CODESYS Bugs <https://www.darkreading.com/ics-ot-security/millions-plcs-risk-40-codesys-bugs>
  - 2026-12-04 November's Outages Are a Resilience Wake-up Call <https://www.darkreading.com/cyber-risk/november-outages-resilience-wake-up-call>
  - 2026-12-04 Who's Responsible for the AI Agents Running in Your Network? <https://www.darkreading.com/vulnerabilities-threats/who-is-accountable-ai-agents-running-your-network>
  - 2026-12-04 Pressure Mounts for PQC Migration as AI Finds Cracks in Cryptographic Armor <https://www.darkreading.com/cybersecurity-operations/us-post-quantum-encryption-warning-ai-cracks-armor>
notes …se the feed and pivot to the named primaries instead. | 2026-11-23 run (2026-11-23T0355Z-intel): extract falls through to the metered reader rung; prefer the feed item text where it carries the story.

## elastic-seclabs — Elastic Security Labs [standard/active, new, lookback 26 h, rss, rel B]
url https://www.elastic.co/security-labs · feed https://www.elastic.co/security-labs/rss/feed.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-04 Four AWS containment workflows that run on one analyst approval <https://www.elastic.co/security-labs/blog/aws-remediation-workflows-analyst-approval>
notes …urity-report) that links the full PDF; read the PDF with `fetch_source.py pdf`. Fires of 2026-11-0x dropped the November threats, etc. report as landing-page-only; the audit recovered it from the PDF.

## hackernews — The Hacker News [standard/active, new, lookback 26 h, rss, rel C]
url https://feeds.feedburner.com/TheHackersNews · feed https://feeds.feedburner.com/TheHackersNews
probe: new, 8 unseen in-window item(s)
  - 2026-12-04 Hackers Target Russia and Belarus With EAGERBEE Backdoor Featuring 52-Command Spy Plugin <https://thehackernews.com/2026/12/hackers-target-russia-and-belarus-with.html>
  - 2026-12-04 GitHub Commit History Exposes 80,409 Espionage Commands From Chinese-Speaking Hackers <https://thehackernews.com/2026/12/github-commit-history-exposes-80409.html>
  - 2026-12-04 Alibaba Cloud Got Caught Prompt-Injecting AI Agents With Requests for Sensitive Local Data <https://thehackernews.com/2026/12/alibaba-cloud-got-caught-prompt.html>
  - 2026-12-04 ARTEX Was Taken Down But 7,596 New Consoles Showed Up Anyway <https://thehackernews.com/2026/12/artex-was-taken-down-but-7596-new.html>
  - 2026-12-04 Google Chrome to Distrust P-256 CA Keys in March 2027 Amid Growing Cryptography Concerns <https://thehackernews.com/2026/12/google-chrome-to-distrust-p-256-ca-keys.html>
  - 2026-12-04 New Unpatched Zimbra Flaw Lets Hackers Keep Mailbox Access Even After Password Resets <https://thehackernews.com/2026/12/new-unpatched-zimbra-flaw-lets-hackers.html>
  - 2026-12-04 U.K. to Ban Hospitals, Schools, and Critical Infrastructure From Paying Ransomware Gangs <https://thehackernews.com/2026/12/uk-to-ban-hospitals-schools-and.html>
  - 2026-12-04 Hackers Target Acronis Backup Plugin for cPanel and WHM in Active Exploitation Campaign <https://thehackernews.com/2026/12/hackers-target-acronis-backup-plugin.html>
notes …pped at 50 items (about 3.5 days), shorter than a 148 h lookback; supplement with `url https://thehackernews.com/2026/10/` (monthly archive, not strictly newest-first) and read each post with extract.

## helpnetsecurity — Help Net Security [standard/active, new, lookback 26 h, rss, rel C]
url https://www.helpnetsecurity.com/ · feed https://www.helpnetsecurity.com/feed/ · recipe `sitemap https://www.helpnetsecurity.com/news-sitemap.xml`
probe: new, 11 unseen in-window item(s)
  - 2026-12-04 Meta risks hefty EU fine over millions of scam ads on Facebook and Instagram <https://www.helpnetsecurity.com/2026/12/04/meta-scam-ads-facebook-instagram-eu-dsa/>
  - 2026-12-04 Hackers plant rogue devices in Microsoft Entra ID across 305 organizations <https://www.helpnetsecurity.com/2026/12/04/microsoft-entra-id-device-code-phishing/>
  - 2026-12-04 Chrome’s March 2027 certificate change puts some website operators on a deadline <https://www.helpnetsecurity.com/2026/12/04/google-chrome-ca-trust-changes/>
  - 2026-12-04 Attackers exploit new Acronis backup plugin vulnerability (CVE-2026-87887) <https://www.helpnetsecurity.com/2026/12/04/acronis-backup-plugin-vulnerability-exploited-cve-2026-87887/>
  - 2026-12-04 Method Security raises $140 million to deploy AI cyber defense in restricted environments <https://www.helpnetsecurity.com/2026/12/04/method-140-million-funding/>
  - 2026-12-04 DoorDash breached by attackers using AI, user data accessed <https://www.helpnetsecurity.com/2026/12/04/doordash-data-breach-ai-tools/>
  - 2026-12-04 Anthropic’s AI bug tests uncover previously undisclosed flaws in macOS, Linux and Rust <https://www.helpnetsecurity.com/2026/12/04/anthropic-software-logic-bug-detection/>
  - 2026-12-04 December 2026 Patch Tuesday forecast: Patch without unexpected downtime <https://www.helpnetsecurity.com/2026/12/04/december-2026-patch-tuesday-forecast/>
  - 2026-12-04 Slow security in a hospital doesn’t stop attackers, it stops doctors <https://www.helpnetsecurity.com/2026/12/04/evangelos-markatos-university-of-crete-healthcare-security-risks/>
  - 2026-12-04 Product showcase: AVO Phone Security checks iPhone settings and flags signs of a scam <https://www.helpnetsecurity.com/2026/12/04/product-showcase-avo-phone-security/>
  - 2026-12-04 AI has ended the assumption that an obscure OT device is a safe one <https://www.helpnetsecurity.com/2026/12/04/sans-ot-security-ai-threats-report/>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## huntress — Huntress Labs [standard/active, new, lookback 26 h, rss, rel B]
url https://www.huntress.com/blog · feed https://www.huntress.com/blog/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-04 ClickFix Incident Response: A No-Shame Playbook | Huntress <https://www.huntress.com/blog/clickfix-incident-response>
notes …dates inside; re-read it for later updates. | 2026-11-13 run: the RSS lags the site; after the feed, WebFetch https://www.huntress.com/blog (it showed the 2026-11-12 device-code post the feed lacked).

## infosec-magazine — Infosecurity Magazine [standard/active, new, lookback 26 h, rss, rel C]
url https://www.infosecurity-magazine.com/rss/news/
probe: new, 4 unseen in-window item(s)
  - 2026-12-04 DoorDash Hit by AI Attack, Customer Data Breached <https://www.infosecurity-magazine.com/news/doordash-ai-attack-data-breached/>
  - 2026-12-04 Three Zero-Click Vulnerabilities Discovered in Microsoft 365 Copilot <https://www.infosecurity-magazine.com/news/releak-vulnerabilities-microsoft/>
  - 2026-12-04 Woolworths Cyber-Attack Exposes Personal Information of 14 Million Australians <https://www.infosecurity-magazine.com/news/woolworths-attack-personal/>
  - 2026-12-04 ENISA Joins CISA and MITRE As Top-Level Root in the CVE Program <https://www.infosecurity-magazine.com/news/enisa-cve-program-top-level-root/>
notes …d — RSS and article WebFetch both work.. | 2026-07-05 admiralty audit: C — reputable trade press, mostly re-reporting with some original interviews; corroborate before acting. MEDIUM->C, stays active.

## krebs — Krebs on Security [standard/active, new, lookback 61 h, rss, rel B]
url https://krebsonsecurity.com/ · feed https://krebsonsecurity.com/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-02 Lawmakers Probe Data Security at ID Verification Firms <https://krebsonsecurity.com/2026/12/lawmakers-probe-data-security-at-id-verification-firms/>
notes …ms with rich summaries; the feed is the cheaper path.. | 2026-07-05 admiralty audit: B — original investigative journalism, corroborated, strong track record. Reliability HIGH->B, status stays active.

## malware-news — malware.news [standard/active, new, lookback 26 h, rss, rel C]
url https://malware.news · feed https://malware.news/latest.rss
probe: new, 30 unseen in-window item(s) · the feed reaches back only to 2026-12-04T11:45Z: read the listing for what the source published between the lookback start and then
  - 2026-12-05 DOJ Moves to Weaken Journalists’ Protections <https://malware.news/t/doj-moves-to-weaken-journalists-protections/127979>
  - 2026-12-05 Aoqin Ransomware Attack on Prairie Lube <https://malware.news/t/aoqin-ransomware-attack-on-prairie-lube/127978>
  - 2026-12-05 The Gentlemen Target K3 Learning in Ransomware Attack <https://malware.news/t/the-gentlemen-target-k3-learning-in-ransomware-attack/127977>
  - 2026-12-04 Tracking agentic attack infrastructure at scale. because you can’t out-triage a 23-second attack <https://malware.news/t/tracking-agentic-attack-infrastructure-at-scale-because-you-can-t-out-triage-a-23-second-attack/127976>
  - 2026-12-04 Anthropic’s AI Safety Dilemma: Can It Slow Down and Stay Ahead? <https://malware.news/t/anthropic-s-ai-safety-dilemma-can-it-slow-down-and-stay-ahead/127975>
  - 2026-12-04 Post-Quantum Cryptography After the NSA Warning: Find Your 256-Bit Curves, Skip the Panic, Watch for the Scams <https://malware.news/t/post-quantum-cryptography-after-the-nsa-warning-find-your-256-bit-curves-skip-the-panic-watch-for-the-scams/127974>
  - 2026-12-04 Preparing For The Quantum Era: An Executive Roadmap For Post-Quantum Cryptography <https://malware.news/t/preparing-for-the-quantum-era-an-executive-roadmap-for-post-quantum-cryptography/127973>
  - 2026-12-04 Microsoft security advisory (AV26-1232) <https://malware.news/t/microsoft-security-advisory-av26-1232/127972>
  - 2026-12-04 Privacy Commissioner of Canada receives commitment from Meta to improve how it addresses Canadians’ concerns related to hacked or disabled accounts <https://malware.news/t/privacy-commissioner-of-canada-receives-commitment-from-meta-to-improve-how-it-addresses-canadians-concerns-related-to-hacked-or-disabled-accounts/127971>
  - 2026-12-04 FBI cyber chief wants companies to prepare now for quantum-resistant encryption <https://malware.news/t/fbi-cyber-chief-wants-companies-to-prepare-now-for-quantum-resistant-encryption/127970>
  - 2026-12-04 No Fire Yet (as of This Writing), but Plenty of Smoke Around NIST's P-256 Elliptic Curve <https://malware.news/t/no-fire-yet-as-of-this-writing-but-plenty-of-smoke-around-nists-p-256-elliptic-curve/127969>
  - 2026-12-04 Exposing a Vulnerable Keycloak Server to the Internet, (Fri, Dec 4th) <https://malware.news/t/exposing-a-vulnerable-keycloak-server-to-the-internet-fri-dec-4th/127968>
  - … 18 more: `python3 tools/plan_sweep.py <run-id> --items malware-news`
notes …atest.rss caps at 30 items and /c/news.rss fails; `?page=1..9` on latest.rss reaches back about a week (to 2026-10-02). | 2026-10-19 intel run S3: `feed https://malware.news/latest.rss?page=N 30` for N=1..3 reaches back to 2026-10-14 13:00 UTC; each topic summary carries the originating article link. | 2026-11-06 (S3): `feed ...latest.rss?page=N 30` for N=0..6 reaches back to 2026-10-29 12:35 UTC.

## malwarebytes — Malwarebytes Labs [standard/active, new, lookback 26 h, rss, rel B]
url https://www.malwarebytes.com/blog · feed https://www.malwarebytes.com/blog/feed/
probe: new, 2 unseen in-window item(s)
  - 2026-12-04 Extortion gang emails LifeStance patients a link to leaked data <https://www.malwarebytes.com/blog/data-breaches/2026/12/extortion-gang-emails-lifestance-patients-a-link-to-leaked-data>
  - 2026-12-04 Sex, drugs, and knives: Amazon cracks down on kids’ AI toys <https://www.malwarebytes.com/blog/ai/2026/12/sex-drugs-and-knives-amazon-cracks-down-on-kids-ai-toys>
notes …ews). Reliability HIGH->B, status stays active. | 2026-10-11 quality audit: dated RSS feed on the direct transport, about 20 items per 8 days; for lookbacks beyond a week use the weekly roundup posts.

## netcraft — Netcraft [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.netcraft.com/blog/ · recipe `sitemap https://www.netcraft.com/sitemap.xml 800 --prefix https://www.netcraft.com/blog/`
probe: new, 1 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  fake gta vi download use clickfix to deliver hijackloader <https://www.netcraft.com/blog/fake-gta-vi-download-use-clickfix-to-deliver-hijackloader>
notes …: the health check reads it inside the container (health_cmd), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## push-security — Push Security Blog [standard/active, new, lookback 59 h, rss, rel B]
url https://pushsecurity.com/blog · feed https://pushsecurity.com/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-02 CrowdStrike is buying Zscaler: What it means for browser security buyers and existing customers <https://pushsecurity.com/blog/what-the-crowdstrike-zscaler-acquisition-means-browser-security>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## redcanary — Red Canary [standard/active, new, lookback 59 h, rss, rel B]
url https://www.zscaler.com/blogs/cybersecurity-best-practices · feed https://www.zscaler.com/blogs/feeds/cybersecurity-best-practices
probe: new, 1 unseen in-window item(s)
  - 2026-12-02 When the Protocol Layer Breaks: What the NGINX HTTP/2 Disclosure Means for Enterprise Risk <https://www.zscaler.com/blogs/cybersecurity-best-practices/nginx-http2>
notes …, 2026-10-11 audit recommendation 5 decided): repointed to the Zscaler blog feed by 2026-10-20T0256Z-intel (Red Canary is part of Zscaler); the same day's probe read it as relevant. No further change.

## sans-isc — SANS Internet Storm Center [standard/active, new, lookback 26 h, rss, rel B]
url https://isc.sans.edu/diaryarchive.html · feed https://isc.sans.edu/rssfeed.xml · recipe `feed https://isc.sans.edu/rssfeed.xml 10`
probe: new, 1 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items sans-isc` lists them)
  - 2026-12-04 Exposing a Vulnerable Keycloak Server to the Internet, (Fri, Dec 4th) <https://isc.sans.edu/diary/rss/33576>
notes …ect feed (`feed https://isc.sans.edu/rssfeed.xml`) with 10 dated items to 2026-11-29 and the health snapshot of the same day reads it relevant, so the 2026-11-27 block was transient; recipe unchanged.

## schneier — Schneier on Security [standard/active, new, lookback 26 h, rss, rel C]
url https://www.schneier.com/blog/ · feed https://www.schneier.com/feed/atom/ · recipe `extract https://www.schneier.com/`
probe: new, 2 unseen in-window item(s)
  - 2026-12-04 Friday Squid Blogging: Giant Squid in Newfoundland <https://www.schneier.com/blog/archives/2026/12/friday-squid-blogging-giant-squid-in-newfoundland-2.html>
  - 2026-12-04 Detecting Police Cars Using Wi-Fi and Bluetooth <https://www.schneier.com/blog/archives/2026/12/detecting-police-cars-using-wi-fi-and-bluetooth.html>
notes …ainer, and the reader passes the feed through as raw XML, which the probe and `feed` now parse with dates (before, the reader fallback found no items). Where the reader is out too, read with WebFetch.

## securityaffairs — Security Affairs [standard/active, new, lookback 26 h, rss, rel C]
url https://securityaffairs.com/ · feed https://securityaffairs.com/feed
probe: new, 4 unseen in-window item(s)
  - 2026-12-04 Kaspersky uncovers new HiveMind backdoor targeting Russia and Belarus <https://securityaffairs.com/204682/malware/kaspersky-uncovers-new-hivemind-backdoor-targeting-russia-and-belarus.html>
  - 2026-12-04 U.S. CISA adds Acronis Backup flaw to its Known Exploited Vulnerabilities catalog <https://securityaffairs.com/204669/hacking/u-s-cisa-adds-acronis-backup-flaw-to-its-known-exploited-vulnerabilities-catalog.html>
  - 2026-12-04 Operation Silent Payout: hackers steal $265,000 through legitimate payment systems <https://securityaffairs.com/204654/cyber-crime/operation-silent-payout-hackers-steal-265000-through-legitimate-payment-systems.html>
  - 2026-12-04 Zimbra Flaws Let Attackers Hijack Mailboxes and Bypass Password Resets <https://securityaffairs.com/204630/hacking/zimbra-flaws-let-attackers-hijack-mailboxes-and-bypass-password-resets.html>
notes …y outlet; always pivot to the primary advisory it links. Status stays active. | 2026-11-02 intel run (S3): rss_url pinned to https://securityaffairs.com/feed; `?paged=N` pages back ten items per page.

## securityweek — SecurityWeek [standard/active, new, lookback 26 h, rss, rel B]
url https://www.securityweek.com/ · feed https://www.securityweek.com/feed/
probe: new, 8 unseen in-window item(s)
  - 2026-12-04 In Other News: Exploited Veeam Bugs, AI-Assisted Linux Hacking, PLC2Shell Vulnerabilities <https://www.securityweek.com/in-other-news-exploited-veeam-bugs-ai-assisted-linux-hacking-plc2shell-vulnerabilities/>
  - 2026-12-04 Industry Reactions to AI-Driven Encryption Warnings: Feedback Friday <https://www.securityweek.com/industry-reactions-to-ai-driven-encryption-warnings-feedback-friday/>
  - 2026-12-04 DoorDash User Information Compromised in AI-Assisted Attack <https://www.securityweek.com/doordash-user-information-compromised-in-ai-assisted-attack/>
  - 2026-12-04 Acquia Data Breach Puts Customer Credentials at Risk <https://www.securityweek.com/acquia-data-breach-puts-customer-credentials-at-risk/>
  - 2026-12-04 JetBrains TeamCity Vulnerability Exploited One Day After Disclosure <https://www.securityweek.com/jetbrains-teamcity-vulnerability-exploited-one-day-after-disclosure/>
  - 2026-12-04 UK Advances Targeted Ransomware Payment Ban <https://www.securityweek.com/uk-advances-targeted-ransomware-payment-ban/>
  - 2026-12-04 F5 Bets $700 Million on AI Agent Security With Zenity Deal <https://www.securityweek.com/f5-bets-700-million-on-ai-agent-security-with-zenity-deal/>
  - 2026-12-04 Another Acronis Backup Plugin Zero-Day Exploited in Attacks <https://www.securityweek.com/another-acronis-backup-plugin-zero-day-exploited-in-attacks/>
notes …d is now rss with that feed; WebFetch stays the fallback for article bodies extract cannot read. | 2026-11-11 run note: the feed is only 10 items deep; a 146 h lookback needs WebFetch of the homepage.

## sentinellabs — SentinelOne / SentinelLabs [standard/active, new, lookback 62 h, rss, rel B]
url https://www.sentinelone.com/labs/ · feed https://www.sentinelone.com/labs/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-02 LABScon26 Replay | Chips on the Move: Export Controls, Evasion, and the Race for Compute <https://www.sentinelone.com/labs/labscon26-replay-chips-on-the-move-export-controls-evasion-and-the-race-for-compute/>
notes …s pinned as rss_url. | 2026-11-04 (intel run 2026-11-04T0256Z): feed https://www.sentinelone.com/labs/feed/ reads directly; `extract` of an article is served through the reader (direct fetch blocked).

## socradar — SOCRadar (Threat Research Unit) [standard/active, new, lookback 26 h, bridge, rel C]
url https://socradar.io/blog/ · feed https://socradar.io/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-04 TeamCity CVE-2026-136858 Lets Attackers Hijack Build Agents <https://socradar.io/blog/teamcity-cve-2026-136858-build-agent-hijacking/>
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## sysdig — Sysdig Threat Research Team [standard/active, new, lookback 26 h, rss, rel B]
url https://www.sysdig.com/blog · feed https://www.sysdig.com/blog/rss.xml
probe: new, 2 unseen in-window item(s)
  - 2026-12-04 Step one of post-quantum cryptography migration is knowing what you're running <https://webflow.sysdig.com/blog/step-one-of-post-quantum-migration-is-knowing-what-youre-running>
  - 2026-12-04 Security briefing: November 2026 <https://webflow.sysdig.com/blog/security-briefing-november-2026>
notes …sysdig.com/blog, so fetch the canonical page before citing. | 2026-11-21 (2026-11-21T0355Z-intel): S3: RSS links point at webflow.sysdig.com; the canonical www.sysdig.com/blog/<slug> extracts cleanly.

## therecord — The Record (Recorded Future News) [standard/active, new, lookback 26 h, rss, rel B]
url https://therecord.media/ · feed https://therecord.media/feed · recipe `sitemap https://therecord.media/sitemaps/page-1.xml --prefix https://therecord.media/`
probe: new, 7 unseen in-window item(s) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-04 american bar extended website outage ai attacks <https://therecord.media/american-bar-extended-website-outage-ai-attacks>
  - 2026-12-04 artificial intelligence doj regulation <https://therecord.media/artificial-intelligence-doj-regulation>
  - 2026-12-04 doordash data breach used ai tools <https://therecord.media/doordash-data-breach-used-ai-tools>
  - 2026-12-04 texas cyberattack environmental outage <https://therecord.media/texas-cyberattack-environmental-outage>
  - 2026-12-04 polish national public health institute cyber disruption <https://therecord.media/polish-national-public-health-institute-cyber-disruption>
  - 2026-12-04 cryptography google chrome security <https://therecord.media/cryptography-google-chrome-security>
  - 2026-12-04 china hackers russia belarus <https://therecord.media/china-hackers-russia-belarus>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## zimperium-zlabs — Zimperium zLabs [standard/active, new, lookback 26 h, rss, rel B]
url https://zimperium.com/blog · feed https://zimperium.com/blog/rss.xml
probe: new, 2 unseen in-window item(s)
  - 2026-12-04 Mobile Apps and Post-Quantum Readiness | Zimperium <https://zimperium.com/blog/mobile-app-vetting-post-quantum-readiness>
  - 2026-12-04 Seven Android Trojan Families. Nearly 18,000 Compromised Devices. <https://zimperium.com/blog/mobile-threat-watch/seven-android-trojan-families-nearly-18000-compromised-devices>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## zscaler-threatlabz — Zscaler ThreatLabz [standard/active, new, lookback 66 h, rss, rel B]
url https://www.zscaler.com/blogs/security-research · feed https://www.zscaler.com/blogs/feeds/security-research
probe: new, 1 unseen in-window item(s)
  - 2026-12-04 Preparing For The Quantum Era: An Executive Roadmap For Post-Quantum Cryptography <https://www.zscaler.com/blogs/security-research/preparing-quantum-era-executive-roadmap-post-quantum-cryptography>
notes …ty-research listing shows only marketing posts. | 2026-10-18 (S3): the feed https://www.zscaler.com/blogs/feeds/security-research surfaced the NetScaler exploitation post; `extract` reads the article.

## theregister-security-feed — The Register, Security (discovery feed) [standard/active, new, lookback 26 h, rss, rel C]
url https://www.theregister.com/security/ · feed https://www.theregister.com/security/headlines.atom
probe: new, 8 unseen in-window item(s)
  - 2026-12-04 Attackers batter open source medical record system a day after bugs disclosed <https://www.theregister.com/security/2026/12/04/attackers-batter-open-source-medical-record-system-a-day-after-bugs-disclosed/5314810>
  - 2026-12-04 Google, Mozilla kicking out P-256 in wake of mystery cryptographic algo weakness <https://www.theregister.com/security/2026/12/04/google-mozilla-kicking-out-p-256-in-wake-of-mystery-cryptographic-algo-weakness/5314707>
  - 2026-12-04 AI-wielding crooks help themselves to DoorDash user data <https://www.theregister.com/cyber-crime/2026/12/04/ai-wielding-crooks-help-themselves-to-doordash-user-data/5314694>
  - 2026-12-04 Microsoft 365 phishers make themselves at home in hundreds of corporate networks <https://www.theregister.com/security/2026/12/04/microsoft-365-phishers-make-themselves-at-home-in-hundreds-of-corporate-networks/5314595>
  - 2026-12-04 Eurocops crack cash-cleaning platform used by Conti, Trickbot, arrest 4 <https://www.theregister.com/security/2026/12/04/eurocops-crack-cash-cleaning-platform-used-by-conti-trickbot-arrest-4/5314622>
  - 2026-12-04 Project Gutenberg stuck offline after vandal turns book pages into smut link farm <https://www.theregister.com/security/2026/12/04/project-gutenberg-stuck-offline-after-vandal-turns-book-pages-into-smut-link-farm/5314326>
  - 2026-12-04 Calm the FUD down and use post-quantum cryptography, says former NSA cyber boss <https://www.theregister.com/security/2026/12/04/calm-the-fud-down-and-use-post-quantum-cryptography-says-former-nsa-cyber-boss/5314463>
  - 2026-12-04 Woolworths suspends loyalty program as 14 million members’ PII compromised <https://www.theregister.com/cyber-crime/2026/12/04/woolworths-suspends-loyalty-program-as-14-million-members-pii-compromised/5314540>
notes …s the article body (confirmed on four articles). | 2026-11-24 intel fire (v4.25): `extract` of article pages returns navigation chrome only; read articles with `url <URL>` and strip tags, or WebFetch.

## opensourcemalware — OpenSourceMalware [standard/active, new, lookback 49 h, rss, rel B]
url https://opensourcemalware.com/blog · feed https://opensourcemalware.com/rss.xml
probe: new, 1 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items opensourcemalware` lists them)
  - 2026-12-05 The OpenSourceMalware Show #32 <https://opensourcemalware.com/blog/the-opensourcemalwareshow-episode32>
notes …tHub data (the OVHcloud CLI release-asset replacement of 2026-10-19 rests on its analysis); feed https://opensourcemalware.com/rss.xml verified. Candidate: promote to active after 3 contributing runs.

## jpcert-eyes — JPCERT/CC Eyes (blogs.jpcert.or.jp/en) [standard/candidate, new, lookback 168 h, rss, rel A]
url https://blogs.jpcert.or.jp/en/ · feed https://blogs.jpcert.or.jp/en/atom.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-04 CJDoor: A Backdoor Abusing cjdns <https://blogs.jpcert.or.jp/en/2026/12/cjdoor.html>
notes …stigations, APT tradecraft, sensor reports), distinct from the existing 'jpcert' advisory record; its Atom feed reads directly with dated items. Candidate: promote to active after 3 contributing runs.

## gitguardian — GitGuardian (blog) [standard/candidate, new, lookback 26 h, rss, rel B]
url https://blog.gitguardian.com/ · feed https://blog.gitguardian.com/rss/
probe: new, 1 unseen in-window item(s)
  - 2026-12-04 The Accidental AI Insider Threat: How Helpful Agents Create Risk <https://blog.gitguardian.com/ai-insider-threat/>
notes …covered the publisher). Feed `feed https://blog.gitguardian.com/rss/` reads directly with dated items; most posts are product content, so judge each item. Candidate: promote after 3 contributing runs.

## apiiro-research — Apiiro (application security research blog) [standard/candidate, new, lookback 49 h, bridge, rel B]
url https://apiiro.com/blog/ · recipe `sitemap https://apiiro.com/functions/sitemap?section=blog`
probe: new, 2 unseen in-window item(s) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-03 webhook authentication risks code runtime <https://apiiro.com/blog/webhook-authentication-risks-code-runtime>
  - 2026-12-03 nsa post quantum cryptography inventory <https://apiiro.com/blog/nsa-post-quantum-cryptography-inventory>
notes …ecret exposure (the Claude Code settings.local.json study of 2026-11-05); reads with `extract`; no feed found. | 2026-12-03 (platform review): the probe reads the blog section sitemap (lastmod dated).

## arctic-wolf-labs — Arctic Wolf Labs (adversary research blog and wolf-tools pack_alerts on GitHub) [standard/active, new, lookback 57 h, rss, rel B]
url https://arcticwolf.com/resources/blog/ · feed https://arcticwolf.com/resources/blog/feed/
probe: new, 1 unseen in-window item(s), 1 already cited
  - 2026-12-02 Aurora® Adaptive Threat Protection is Now Generally Available <https://arcticwolf.com/resources/blog/aurora-adaptive-threat-protection-is-now-generally-available/>
notes …ts are product marketing and pack_alerts alerts appear only on GitHub, so judge each item. | 2026-11-16 (intel): promoted to active: the digest counts published entries from 5 distinct runs citing it.

## ohey-ca — Ohey (ohey.ca web threat research) [standard/candidate, new, lookback 59 h, rss, rel B]
url https://ohey.ca/research/ · feed https://ohey.ca/research/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-02 IOS-Manager and REC ADM: consoles draining hacked iPhones <https://ohey.ca/research/ios-manager-rec-adm-coruna-darksword-consoles/>
notes …security research; content_scope set to general-news so the check still demands a readable, dated, current body (the health_cmd set earlier in this fire was never used for rss records and is removed).

## aws-security-blog — Amazon Threat Intelligence (AWS Security Blog) [standard/active, new, lookback 49 h, rss, rel B]
url https://aws.amazon.com/blogs/security/ · feed https://aws.amazon.com/blogs/security/feed/
probe: new, 2 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items aws-security-blog` lists them)
  - 2026-12-04 Introducing AWS Credential Daemon <https://aws.amazon.com/blogs/security/introducing-aws-credential-daemon/>
  - 2026-12-04 AWS IAM now gives each AI agent and workload its own identity (preview) <https://aws.amazon.com/blogs/security/aws-iam-now-gives-each-ai-agent-and-workload-its-own-identity-preview/>
notes …11-17. Added as a candidate; promote after three contributing runs. | 2026-11-24 intel fire (v4.25): promoted candidate to active: cited by 3 or more distinct runs (state digest sources.promotion_due)

## reversinglabs-blog — ReversingLabs (RL Blog, threat research) [standard/candidate, new, lookback 59 h, rss, rel B]
url https://www.reversinglabs.com/blog · feed https://www.reversinglabs.com/blog/rss.xml
probe: new, 2 unseen in-window item(s)
  - 2026-12-04 MoggyDay Hub: The Operation Behind the Fake GTA VI Launchers <https://www.reversinglabs.com/blog/moggyday-hub-the-operation-behind-the-fake-gta-vi-launchers>
  - 2026-12-02 RubyGems Is No Longer Sitting Out: The 2026 Almanac of Malicious Gems <https://www.reversinglabs.com/blog/rubygems-is-no-longer-sitting-out-the-2026-almanac-of-malicious-gems>
notes …a candidate: original malware and supply-chain research with detection guidance (the Turla Cereal follow-up); `feed https://www.reversinglabs.com/blog/rss.xml` returned dated items on 2026-11-20 (S3).

## dfirreport — The DFIR Report [standard/active, rotation, lookback 49 h, rss, rel B]
url https://thedfirreport.com/ · feed https://thedfirreport.com/feed/
probe: stale-feed — 2026-08-24
notes …ange. Low cadence (~1-2/month) is the publisher's pace, not a fetch failure; drill the per-article URL via webfetch for full body. | 2026-10-24 (main): source_health flagged stale-content at the default 60 days; publisher cadence of roughly one to two posts a month (newest 2026-08-24, 61 days); the extract listing and feed read fine, so a longer staleness limit fits; max_staleness_days set to 120.

## elttam-blog — elttam (security research blog) [standard/candidate, rotation, lookback 49 h, bridge, rel B]
url https://www.elttam.com/blog · feed https://www.elttam.com/blog/rss.xml
probe: stale-feed — 2026-09-23
notes …CIPE: `extract https://www.elttam.com/blog` then `extract <post URL>`; not verified. (2026-10-02T0404Z-intel) | 2026-10-03 S3: the listing extract redirects to /resources; use `feed https://www.elttam.com/blog/rss.xml 15` (dated) then `extract <post>`. Bursty cadence, one post per 3 to 6 weeks. (2026-10-03T0404Z-intel) | 2026-12-03 (platform review): dated RSS at /blog/rss.xml. The probe reads it.

## f6-press-releases — F6 press releases (Russian incident-response vendor) [standard/candidate, rotation, lookback 49 h, bridge, rel B]
url https://www.f6.ru/media-center/press-releases/
notes …2026-11-21 added as a candidate: Original incident-response report of the first exploitation of Cisco Expressway CVE-2026-76466 (2026-11-18) with a log marker and stop-gap, which S1 and S3 both reached only through relays until `extract` read it. Russian; translate.

## ibm-xforce — IBM X-Force [standard/active, rotation, lookback 49 h, bridge, rel B]
url https://www.ibm.com/think/x-force
notes … 2025-03-27 (tool false positive; do not raise max_staleness_days to mask it). (2026-09-29T2134Z-audit) | 2026-10-19 intel run S3: `url` listing gives six post links, `extract` per post gives the date; newest post 2026-10-14. | 2026-12-03 2026-12-03: listing recipe: url https://www.ibm.com/think/x-force then grep hrefs /think/x-force/<slug>; extract <post> gives date_published (newest 2026-10-15).

## accenture-apex-labs — Accenture APEX Labs (cyber-intelligence reports) [standard/candidate, rotation, lookback 26 h, bridge, rel B]
url https://accenture.github.io/cyber-intelligence/micollab-exploitation/
notes …timeline, primary for the 2026-11-26 report that Mitel MiCollab MISA-2026-0012 was exploited before its advisory; reads cleanly with `extract <URL>`; the site listing was not read. | 2026-12-02 2026-12-02 run: the ARTEX-style financial-sector intrusion report is the primary of a new incident entry (second contributing run); the listing has no dates, so take the date from extract of the report URL.

## lumen-black-lotus-labs — Lumen Black Lotus Labs [standard/active, rotation, lookback 26 h, bridge, rel B]
url https://www.lumen.com/en-us/security/black-lotus-labs.html · recipe `url --direct https://www.lumen.com/blog/query-index.json`
notes …'s url is a landing page. | 2026-11-02 intel run (S3): in query-index.json `lastModified` is bulk-rewritten and is not the publication date; use `blogPublishedDate`. | 2026-11-22 run 2026-11-22T0355Z-intel: health_cmd set to `url --direct https://www.lumen.com/blog/query-index.json` (the landing page shows no dated posts, which made the check call the source stale; S3 saw a post dated 2026-10-28).

## mozilla-ca-compliance-bugzilla — Mozilla CA Certificate Compliance (Bugzilla) [standard/candidate, rotation, lookback 26 h, bridge, rel A]
url https://bugzilla.mozilla.org/rest/bug?product=CA%20Program&component=CA%20Certificate%20Compliance&order=changeddate%20DESC&limit=10&include_fields=id,summary,last_change_time,status
notes …A incident titles) with no security vocabulary the health check recognises; the recipe itself reads (it fed the eMudhra update). Not a dead source. | 2026-11-13 (2026-11-13T0256Z-intel): content_scope general-news: the REST rows are CA incident titles (PKI vocabulary, not the generic security terms the relevance floor counts); the recipe reads dated rows, relevance is judged by the research sweep.

## nau-ch — nau.ch (Keystone-SDA relay, carries cantonal communiqués verbatim) [standard/candidate, rotation, lookback 26 h, bridge, rel C]
url https://www.nau.ch/
notes …s (the Basel-Stadt PHP shutdown notice); /rss is 404, so discover through the homepage href scan and read articles with `extract`. Candidate: promote to active after 3 contributing runs. | 2026-11-04 (intel run 2026-11-04T0256Z): `url https://www.nau.ch/news/digital` is the productive listing (the homepage returns about 180 article links and few cyber items); `extract` of an article reads in full.

## nict-cynex-lettice — NICT CYNEX (LETTICE threat-intelligence analysis team) [standard/candidate, rotation, lookback 26 h, bridge, rel A]
url https://cynex.nict.go.jp/library/
notes …(2026-11-01T1312Z-audit): G3 recipe: `extract` and WebFetch return a JS shell; only `jina https://cynex.nict.go.jp/library/` returns the dated item list, so this source spends reader credit. | 2026-11-16 (intel): `python3 tools/fetch_source.py url https://cynex.nict.go.jp/js/data/library-results.json --direct` returns the full dated item list without reader credit; newest item then was 2026-10-13.

## previdian — Previdian (exploitation intelligence) [standard/active, rotation, lookback 26 h, bridge, rel C]
url https://previdian.com/CVE-2026-21589
notes … extract, jina and WebFetch, so the exploited-vulnerability list cannot be swept. | 2026-11-07 run 2026-11-07T0256Z-intel: per-CVE telemetry pages read with `extract https://previdian.com/CVE-<id>` (CVE-2026-123158 read with counts and timeline). | 2026-11-24 intel fire (v4.25): per-CVE pages (https://previdian.com/CVE-<id>) carry the honeypot-attempt telemetry; the homepage links the recent ones.

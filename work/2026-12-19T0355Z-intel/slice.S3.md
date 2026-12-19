# Your mission (S3)

Which primary technical research in-window changes how a defender reasons about a technique class? Which malware analyses carry detection-relevant behavior? Which new clusters or attribution shifts came from telemetry-holding labs? Did a periodic or annual report land (flag `ANNUAL REPORT — {name}`)? What did the English press report in-window about the actors, campaigns, malware and tools the brief carries most (the planner's active-threat press watch closing `slice.S3.md`, v4.114), and does any line add a victim, vector, capability, authority statement or attribution the entry lacks? Shape: lab write-ups read in full (never the digest), original investigative reporting. A repackaging of another lab's finding is a lead to that lab.

# Slice S3 — 51 records (window 26 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row). An item marked `[covered? <term> → <entry>]` names a story that in-window entry carries (its parenthesis: whether the entry cites this publisher, and whether the item is dated after the entry's last update, v4.122): open it only when its title promises a development the entry lacks, which an uncited publisher or a later date makes likely (`coverage_lookup.py check` prints the entry), and when the term is a false match, triage it as new. A mark reading `<CVE> (older entry)` names an entry outside the coverage window that carries the CVE: news on it is most likely a development, an update record on that entry when it clears PD-11.

## akamai-sirt — Akamai Security Intelligence Group [standard/active, new, lookback 26 h, rss, rel B]
url https://feeds.feedburner.com/akamai/blog
probe: new, 1 unseen in-window item(s)
  - 2026-12-18 When the Perimeter Folds: Containing Living-off-the-Land Attacks <https://www.akamai.com/blog/security-research/2026/dec/when-perimeter-folds-containing-living-off-the-land-attacks>
notes …only a 1.7 KB fragment of a post body; use WebFetch for full Akamai post bodies. | 2026-10-17 (2026-10-17T0256Z-intel): S3: extract returned a full 10 KB post body; try extract first, WebFetch second.

## citizen-lab — Citizen Lab [standard/active, new, lookback 26 h, rss, rel B]
url https://citizenlab.ca/category/research/ · feed https://citizenlab.ca/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-18 The Citizen Lab at 25: Impact Report <https://citizenlab.ca/cl-25-impact-report/>
notes …a/research/ for the newest report. | 2026-12-12 2026-12-12 intel run: content_scope general-news, the feed titles are digital-rights and policy research (journalism, surveillance), few security terms.

## crowdstrike — CrowdStrike Threat Research [standard/active, new, lookback 26 h, rss, rel B]
url https://www.crowdstrike.com/en-us/blog/category.counter-adversary-operations/ · feed https://www.crowdstrike.com/en-us/blog/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-18 Investigate AI Threats with Falcon Guardian and CrowdStrike MCP <https://www.crowdstrike.com/en-us/blog/investigate-ai-threats-falcon-guardian-crowdstrike-mcp/>
notes …). The probe keeps the dated all-blog feed, which carries product posts too. The health check now judges a titles-only feed by this same-host page, so the standing irrelevant verdict was a false flag.

## csa-labs — Cloud Security Alliance — Lab Space (Research Notes) [standard/active, new, lookback 26 h, bridge, rel C]
url https://labs.cloudsecurityalliance.org/research/ · recipe `sitemap https://labs.cloudsecurityalliance.org/news-sitemap.xml --prefix https://labs.cloudsecurityalliance.org/research/`
probe: new, 8 unseen in-window item(s)
  - 2026-12-18 Frontier Ready Daily - 18 December 2026 <https://labs.cloudsecurityalliance.org/research/frontier-ready-daily-20261218/>
  - 2026-12-18 CISO Daily Briefing - December 18, 2026 <https://labs.cloudsecurityalliance.org/research/alt-ciso-briefing-2026-12-18/>
  - 2026-12-18 CISO Daily Briefing - December 18, 2026 <https://labs.cloudsecurityalliance.org/research/ciso-daily-briefing-20261218/>
  - 2026-12-18 Claims Faster Than Verification: AI-Authored ECC Cryptanalysis <https://labs.cloudsecurityalliance.org/research/csa-research-note-ai-authored-ecc-cryptanalysis-trust-shock/>
  - 2026-12-18 Deepfake-Contested Evidence: Preparing Enterprise Investigations for NIST GoFE <https://labs.cloudsecurityalliance.org/research/csa-research-note-nist-deepfake-forensic-evidence-20261218-c/>
  - 2026-12-18 Skill Rotsquatting: Dangling References Turn Agent Skills into Attack Channels <https://labs.cloudsecurityalliance.org/research/csa-research-note-skill-rotsquatting-agent-supply-chain-2026/>
  - 2026-12-18 Drupal JSON:API Access Bypass and the Drupal 10 EOL Exception <https://labs.cloudsecurityalliance.org/research/csa-research-note-drupal-jsonapi-access-bypass-eol-20261218/> [covered? drupal → 2026-12-17/drupal-core-sa-core-2026-020-cve-2026-154269-json-api-access (publisher not cited, dated after its last update)]
  - 2026-12-18 DEUTZ SerDia Updater Hijack: Suspected AI-Paced Attack on an Industrial Supply Chain <https://labs.cloudsecurityalliance.org/research/csa-research-note-deutz-serdia-agentic-supply-chain-20261218/> [covered? serdia → 2026-12-15/deutz-serdia-updater-supply-chain-delivered-credential (publisher not cited, dated after its last update)]
notes …e health check reads it inside the container (extract+direct), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## cyberscoop — CyberScoop [standard/active, new, lookback 26 h, rss, rel B]
url https://cyberscoop.com/ · feed https://cyberscoop.com/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-18 Microsoft joins tech industry push for faster post-quantum encryption adoption <https://cyberscoop.com/microsoft-accelerates-post-quantum-cryptography-2027-linux-foundation/>
notes …26-09-29: rss_url pinned to https://cyberscoop.com/feed/ (fetch_method is rss but the feed lived only in the notes, so it never reached the research slice). (2026-09-29 operator-directed setup review)

## darkreading — Dark Reading [standard/active, new, lookback 26 h, rss, rel C]
url https://www.darkreading.com/rss.xml
probe: new, 4 unseen in-window item(s)
  - 2026-12-18 Hackers Hit 2 Polish Energy Companies, Cause Disruption <https://www.darkreading.com/cyberattacks-data-breaches/hackers-hit-2-polish-energy-companies-disruption>
  - 2026-12-18 Max-Severity Cisco, Barracuda Edge Device Flaws Under Attack <https://www.darkreading.com/perimeter/max-severity-cisco-barracuda-edge-device-flaws-under-attack>
  - 2026-12-18 Time to Ownership Is Your Largest Hidden Delay in Reducing Risk <https://www.darkreading.com/cyber-risk/ownership-is-your-largest-hidden-delay-reducing-risk>
  - 2026-12-18 Amid Increasing Attacks, Small Businesses Need More Government Support <https://www.darkreading.com/cybersecurity-operations/increasing-attacks-small-businesses-government-support>
notes …se the feed and pivot to the named primaries instead. | 2026-11-23 run (2026-11-23T0355Z-intel): extract falls through to the metered reader rung; prefer the feed item text where it carries the story.

## elastic-seclabs — Elastic Security Labs [standard/active, new, lookback 26 h, rss, rel B]
url https://www.elastic.co/security-labs · feed https://www.elastic.co/security-labs/rss/feed.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-18 SUOMIRAT: Meet the Rust backdoor distributed via KongTuke with worm capabilities <https://www.elastic.co/security-labs/threat-command/suomirat-rust-backdoor-clickfix-kongtuke>
notes …urity-report) that links the full PDF; read the PDF with `fetch_source.py pdf`. Fires of 2026-11-0x dropped the November threats, etc. report as landing-page-only; the audit recovered it from the PDF.

## group-ib — Group-IB [standard/active, new, lookback 26 h, rss, rel B]
url https://www.group-ib.com/blog/ · feed https://www.group-ib.com/blog/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-18 Best Threat Intelligence Platforms in 2027: Top 10 Compared for Enterprise Security Teams <https://www.group-ib.com/blog/best-threat-intelligence-platforms-in-2027/>
notes …relay research this run; blog RSS at https://www.group-ib.com/blog/rss.xml parsed cleanly and the article body was reachable via `fetch_source.py url`. | 2026-09-30 intel run: RSS confirmed (8 items).

## hackernews — The Hacker News [standard/active, new, lookback 26 h, rss, rel C]
url https://feeds.feedburner.com/TheHackersNews · feed https://feeds.feedburner.com/TheHackersNews
probe: new, 12 unseen in-window item(s)
  - 2026-12-18 New Rust-Based SUOMIRAT Backdoor With Worming Capabilities Deployed via ClickFix Attacks <https://thehackernews.com/2026/12/new-rust-based-suomirat-backdoor-with.html>
  - 2026-12-18 Hackers Exploit Eight Mitel MiCollab and MiVoice Flaws, Including Critical RCE Bugs <https://thehackernews.com/2026/12/hackers-exploit-eight-mitel-micollab.html> [covered? mitel micollab → 2026-12-04/mitel-misa-2026-0015-micollab-and-mivb-svi-vulnerabilities (publisher not cited, dated after its last update); mitel micollab → 2026-11-18/mitel-micollab-misa-2026-0012-awv-unauth-command-injection (publisher not cited, dated after its last update)]
  - 2026-12-18 Critical LiteLLM Proxy Flaws Enable Admin Takeover and AI Provider API Key Theft <https://thehackernews.com/2026/12/critical-litellm-proxy-flaws-enable.html>
  - 2026-12-18 Suspected Iranian Hackers Use Fake Atlantic Council and CBS News Sites to Deliver Backdoors <https://thehackernews.com/2026/12/suspected-iranian-hackers-use-fake.html>
  - 2026-12-18 How to Prove Your AI Guardrails Stop Real Attacks <https://thehackernews.com/2026/12/how-to-prove-your-ai-guardrails-stop.html>
  - 2026-12-18 Apache Traffic Server Patches 39 Vulnerabilities, Including Two CVSS 3.1 Flaws Scoring 10.0 <https://thehackernews.com/2026/12/apache-traffic-server-patches-39.html>
  - 2026-12-18 CISA Flags 21 Flaws Under Active Attack, Including PingAM, Barracuda ESG, and Drupal <https://thehackernews.com/2026/12/cisa-flags-21-flaws-under-active-attack.html> [covered? pingam → 2026-12-18/cve-2026-133146-ping-identity-pingam-a-registered-username (publisher not cited, dated after its last update); drupal → 2026-12-17/drupal-core-sa-core-2026-020-cve-2026-154269-json-api-access (publisher not cited, dated after its last update)]
  - 2026-12-18 1Password Hack Began With a Fake Job Interview and Led to Customer Account Data Theft <https://thehackernews.com/2026/12/1password-hack-began-with-fake-job.html>
  - 2026-12-18 Hackers Exploit Two More Acronis Backup Flaws in cPanel Privilege Escalation Attacks <https://thehackernews.com/2026/12/hackers-exploit-two-more-acronis-backup.html> [covered? acronis → 2026-12-04/acronis-backup-plugin-for-cpanel-whm-and-plesk-extension-cve (publisher not cited, dated after its last update)]
  - 2026-12-18 Critical ServiceNow AI Platform Bug Exploited in Attacks Allows Unauthenticated Code Execution <https://thehackernews.com/2026/12/critical-servicenow-ai-platform-bug.html>
  - 2026-12-18 SonicWall Warns of Suspected Exploitation Attempts Targeting Critical SMA 1000 Vulnerability <https://thehackernews.com/2026/12/sonicwall-warns-of-suspected.html>
  - 2026-12-18 Critical VMware Flaws Could Enable VM Escape and Arbitrary Code Execution on Hosts <https://thehackernews.com/2026/12/four-critical-vmware-flaws-could-enable.html>
notes …pped at 50 items (about 3.5 days), shorter than a 148 h lookback; supplement with `url https://thehackernews.com/2026/10/` (monthly archive, not strictly newest-first) and read each post with extract.

## helpnetsecurity — Help Net Security [standard/active, new, lookback 26 h, rss, rel C]
url https://www.helpnetsecurity.com/ · feed https://www.helpnetsecurity.com/feed/ · recipe `sitemap https://www.helpnetsecurity.com/news-sitemap.xml`
probe: new, 14 unseen in-window item(s) · the 7 with a security word in the title lead, newest first within each group
  - 2026-12-18 Attackers exploit Barracuda ESG flaw to gain root access, delete log entries (CVE-2026-151754) <https://www.helpnetsecurity.com/2026/12/18/barracuda-esg-flaw-exploited-cve-2026-151754/> [covered? CVE-2026-151754 → 2026-12-17/cve-2026-151754-barracuda-email-security-gateway (publisher not cited, dated after its last update)]
  - 2026-12-18 Persona introduces spoken authorization to defend against phishing and injection attacks <https://www.helpnetsecurity.com/2026/12/18/persona-voice-attestation/>
  - 2026-12-18 Russian cybercriminal who funded SCADA attacks on oil and gas sites gets 100 months behind bars <https://www.helpnetsecurity.com/2026/12/18/russian-cybercriminal-scada-attacks/>
  - 2026-12-18 Cloaked phishing kit built for live vishing calls targets customers of some 40 banks <https://www.helpnetsecurity.com/2026/12/18/vishing-phishing-kit-us-uk-banks/>
  - 2026-12-18 NIST wants forensic labs’ deepfake findings to stand up in court <https://www.helpnetsecurity.com/2026/12/18/nist-deepfake-detection-framework/>
  - 2026-12-18 Booking.com discloses second breach this year, customers’ ID verification data exposed <https://www.helpnetsecurity.com/2026/12/18/booking-com-identity-verification-data-breach/>
  - 2026-12-18 Old OT vulnerabilities can stay dangerous for years <https://www.helpnetsecurity.com/2026/12/18/patch-ot-vulnerabilities/>
  - 2026-12-18 Red Hat offers free readiness review to kick-start post-quantum migration <https://www.helpnetsecurity.com/2026/12/18/red-hat-pqc-readiness-review/>
  - 2026-12-18 Fiorano AI Shield detects malicious requests before they reach critical business systems <https://www.helpnetsecurity.com/2026/12/18/fiorano-ai-shield/>
  - 2026-12-18 GitLab 19.7 adds safeguards for agent-driven software development <https://www.helpnetsecurity.com/2026/12/18/gitlab-19-7-new-capabilities/>
  - 2026-12-18 Upwind positions itself for the next phase of AI security as the market consolidates <https://www.helpnetsecurity.com/2026/12/18/upwind-ai-security/>
  - 2026-12-18 The scam invoice that got almost everything right <https://www.helpnetsecurity.com/2026/12/18/ben-skean-360-privacy-family-office-scam/>
  - … 2 more: `python3 tools/plan_sweep.py <run-id> --items helpnetsecurity`
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## huntress — Huntress Labs [standard/active, new, lookback 26 h, rss, rel B]
url https://www.huntress.com/blog · feed https://www.huntress.com/blog/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-18 Rapid Response Rewind: 2026 Incident Recap | Huntress <https://www.huntress.com/blog/2026-rapid-response-rewind>
notes …dates inside; re-read it for later updates. | 2026-11-13 run: the RSS lags the site; after the feed, WebFetch https://www.huntress.com/blog (it showed the 2026-11-12 device-code post the feed lacked).

## infosec-magazine — Infosecurity Magazine [standard/active, new, lookback 26 h, rss, rel C]
url https://www.infosecurity-magazine.com/rss/news/
probe: new, 3 unseen in-window item(s)
  - 2026-12-18 Critical Cisco Vulnerability Under Active Exploitation <https://www.infosecurity-magazine.com/news/critical-cisco-vulnerability/>
  - 2026-12-18 North Korean Hackers Set Up Fake Company to Target Crypto Firms: FBI <https://www.infosecurity-magazine.com/news/north-korea-fake-company-crypto/>
  - 2026-12-18 Employee Readiness for AI Cyber Threats Falls Short <https://www.infosecurity-magazine.com/news/employee-readiness-ai-threats/>
notes …d — RSS and article WebFetch both work.. | 2026-07-05 admiralty audit: C — reputable trade press, mostly re-reporting with some original interviews; corroborate before acting. MEDIUM->C, stays active.

## kaspersky-securelist — Kaspersky Securelist (GReAT) [standard/active, new, lookback 26 h, rss, rel B]
url https://securelist.com/ · feed https://securelist.com/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-18 A new Rekoobe variant seen in the wild <https://securelist.com/new-rekoobe-variant-linux-backdoor/122374/>
notes …-intel): surfaced Operation ShadowCloud (GitDoor, GraphDoor; published as an entry) from the 168 h lookback; the AuditTeam/OpsAgent post of 2026-11-18 was read and dropped as outside the constituency.

## malware-news — malware.news [standard/active, new, lookback 26 h, rss, rel C]
url https://malware.news · feed https://malware.news/latest.rss
probe: new, 30 unseen in-window item(s) · the feed reaches back only to 2026-12-18T04:06Z: read the listing for what the source published between the lookback start and then
  - 2026-12-19 Investigate AI Threats with Falcon Guardian and CrowdStrike MCP <https://malware.news/t/investigate-ai-threats-with-falcon-guardian-and-crowdstrike-mcp/128478>
  - 2026-12-19 AI Infrastructure GPU Security Report 2026 <https://malware.news/t/ai-infrastructure-gpu-security-report-2026/128477>
  - 2026-12-18 BIOSX, 1337 C2 and AutoRoot: Infrastructure and Website Defacement Correlations <https://malware.news/t/biosx-1337-c2-and-autoroot-infrastructure-and-website-defacement-correlations/128476>
  - 2026-12-18 Infrastructure Cyber Trends 2026-27: InfraTrust Findings Review <https://malware.news/t/infrastructure-cyber-trends-2026-27-infratrust-findings-review/128475>
  - 2026-12-18 Over 100 .gov domains lack full anti-spoofing protections, Wyden says <https://malware.news/t/over-100-gov-domains-lack-full-anti-spoofing-protections-wyden-says/128474>
  - 2026-12-18 SonicWall security advisory (AV26-1289) <https://malware.news/t/sonicwall-security-advisory-av26-1289/128473>
  - 2026-12-18 Spring security advisory (AV26-1288) <https://malware.news/t/spring-security-advisory-av26-1288/128472>
  - 2026-12-18 Google security advisory (AV26-1287) <https://malware.news/t/google-security-advisory-av26-1287/128471>
  - 2026-12-18 A not-so-secret key exposed every Govee smart device on the planet <https://malware.news/t/a-not-so-secret-key-exposed-every-govee-smart-device-on-the-planet/128470>
  - 2026-12-18 Sintesi riepilogativa delle campagne malevole nella settimana del 12 – 18 Dicembre <https://malware.news/t/sintesi-riepilogativa-delle-campagne-malevole-nella-settimana-del-12-18-dicembre/128469>
  - 2026-12-18 Booking.com data breach puts customers’ passports and IDs at risk <https://malware.news/t/booking-com-data-breach-puts-customers-passports-and-ids-at-risk/128468>
  - 2026-12-18 Inside 13Cubed: My Studio and Home Lab <https://malware.news/t/inside-13cubed-my-studio-and-home-lab/128467>
  - … 18 more: `python3 tools/plan_sweep.py <run-id> --items malware-news`
notes …atest.rss caps at 30 items and /c/news.rss fails; `?page=1..9` on latest.rss reaches back about a week (to 2026-10-02). | 2026-10-19 intel run S3: `feed https://malware.news/latest.rss?page=N 30` for N=1..3 reaches back to 2026-10-14 13:00 UTC; each topic summary carries the originating article link. | 2026-11-06 (S3): `feed ...latest.rss?page=N 30` for N=0..6 reaches back to 2026-10-29 12:35 UTC.

## malwarebytes — Malwarebytes Labs [standard/active, new, lookback 26 h, rss, rel B]
url https://www.malwarebytes.com/blog · feed https://www.malwarebytes.com/blog/feed/
probe: new, 2 unseen in-window item(s)
  - 2026-12-18 A not-so-secret key exposed every Govee smart device on the planet <https://www.malwarebytes.com/blog/bugs/2026/12/a-not-so-secret-key-exposed-every-govee-smart-device-on-the-planet>
  - 2026-12-18 Booking.com data breach puts customers’ passports and IDs at risk <https://www.malwarebytes.com/blog/data-breaches/2026/12/booking-com-data-breach-puts-customers-passports-and-ids-at-risk>
notes …ews). Reliability HIGH->B, status stays active. | 2026-10-11 quality audit: dated RSS feed on the direct transport, about 20 items per 8 days; for lookbacks beyond a week use the weekly roundup posts.

## ox-security — OX Security Blog [standard/active, new, lookback 26 h, rss, rel C]
url https://www.ox.security/feed/ · feed https://www.ox.security/feed/ · recipe `url --direct https://www.ox.security/feed/`
probe: new, 3 unseen in-window item(s)
  - 2026-12-19 Five LiteLLM Proxy Flaws Let Attackers Take Over the AI Gateway and Steal Its Provider Keys <https://www.ox.security/blog/litellm-proxy-vulnerabilities-admin-takeover-key-theft/>
  - 2026-12-18 LlamaFactory FSDP2 RCE: Unsafe Deserialization in the v1 Training Plugin <https://www.ox.security/blog/llamafactory-fsdp2-rce-unsafe-deserialization-in-the-v1-training-plugin/>
  - 2026-12-18 One Actor, Four PyPI Accounts: Fourteen Crypto Wallet-Themed Packages Steal Credentials <https://www.ox.security/blog/one-actor-four-pypi-accounts-fourteen-wallet-themed-packages-steal-credentials-on-import/>
notes …ed at the feed (https://www.ox.security/feed/), the only endpoint that answers from the container; the blog page URL 403s every UA and extract returns it empty. Cite the post URLs taken from the feed.

## push-security — Push Security Blog [standard/active, new, lookback 26 h, rss, rel B]
url https://pushsecurity.com/blog · feed https://pushsecurity.com/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-18 InstallFix campaign teardown: Fake install pages for Claude Code, Qwen Code, Hermes Agent, and more <https://pushsecurity.com/blog/installfix-campaign-teardown-fake-install-pages-bing-seo-poisoning> [covered? hermes → 2026-09-23/gambit-ai-agent-retail-skimmer-campaign-strix-cairn-hermes (publisher not cited, dated after its last update)]
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## recordedfuture-insikt — Recorded Future Insikt Group [standard/active, new, lookback 26 h, rss, rel B]
url https://www.recordedfuture.com/research/insikt-group · feed https://www.recordedfuture.com/feed
probe: new, 1 unseen in-window item(s)
  - 2026-12-18 How to Build a Threat Actor Profile for Your Organization <https://www.recordedfuture.com/blog/threat-actor-profiling-guide-recorded-future>
notes … with that rss_url; the /research/insikt-group landing page remains a mission page with no dated listing and should not be used for discovery. Contributed the crypting-services market survey this run.

## risky-biz-news — Risky Biz News (Newsletter / Catalin Cimpanu) [standard/active, new, lookback 26 h, rss, rel B]
url https://news.risky.biz/rss/
probe: new, 1 unseen in-window item(s)
  - 2026-12-18 Risky Bulletin: Your fancy keyboard may get you pwned <https://news.risky.biz/risky-bulletin-your-fancy-keyboard-may-get-you-pwned/>
notes …ies in-feed are short; drill the link for the full bulletin.. | 2026-07-05 admiralty audit: B — established original security journalism (Cimpanu), daily, high signal. Live and fresh; active retained.

## sans-newsbites — SANS NewsBites [standard/active, new, lookback 26 h, bridge, rel C]
url https://www.sans.org/newsletters/newsbites/ · recipe `sitemap https://www.sans.org/newsletters/newsbites/ --prefix https://www.sans.org/newsletters/newsbites/`
probe: new, 1 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  NemesIIS Attacks: DoJ, Trend Micro, & Worm; Max-Severity Flaw in Cisco ASA & FTD VPN Web Server; CISA KEV Adds VMware cCenter Flaw Newsletter Newsbites 18 Dec 2026 Volume #XXVIII Issue #93 <https://www.sans.org/newsletters/newsbites/xxviii-93> [covered? nemesiis → 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net (publisher not cited)]
notes … listing page read as an undated sitemap (v4.68, 12 issue links titled by their headlines, compared with the last fire's read). Prompted by the platform review of 2026-12-06 (unprobed active records).

## schneier — Schneier on Security [standard/active, new, lookback 26 h, rss, rel C]
url https://www.schneier.com/blog/ · feed https://www.schneier.com/feed/atom/ · recipe `extract https://www.schneier.com/`
probe: new, 2 unseen in-window item(s)
  - 2026-12-18 Friday Squid Blogging: Two Hours of Squid <https://www.schneier.com/blog/archives/2026/12/friday-squid-blogging-two-hours-of-squid.html>
  - 2026-12-18 AI Used to Recover Shredded Documents <https://www.schneier.com/blog/archives/2026/12/ai-used-to-recover-shredded-documents.html>
notes …ainer, and the reader passes the feed through as raw XML, which the probe and `feed` now parse with dates (before, the reader fallback found no items). Where the reader is out too, read with WebFetch.

## securityaffairs — Security Affairs [standard/active, new, lookback 26 h, rss, rel C]
url https://securityaffairs.com/ · feed https://securityaffairs.com/feed
probe: new, 4 unseen in-window item(s)
  - 2026-12-18 Christmas Smart Lights Could Have Exposed 14.7 Million Govee Users to Hackers <https://securityaffairs.com/205905/hacking/christmas-smart-lights-could-have-exposed-14-7-million-govee-users-to-hackers.html>
  - 2026-12-18 Commercial spyware vendor Candiru Used Zero-Click Exploit to Target WeChat Android Users <https://securityaffairs.com/205878/uncategorized/commercial-spyware-vendor-candiru-used-zero-click-exploit-to-target-wechat-android-users.html>
  - 2026-12-18 PHP Fixes 15 Security Flaws, Including Bugs Dating Back More Than 20 Years <https://securityaffairs.com/205863/security/php-fixes-15-security-flaws-including-bugs-dating-back-more-than-20-years.html>
  - 2026-12-18 Google Faces Record $1 Billion Penalty Over Gemini and Children’s Privacy <https://securityaffairs.com/205849/laws-and-regulations/google-faces-record-1-billion-penalty-over-gemini-and-childrens-privacy.html>
notes …y outlet; always pivot to the primary advisory it links. Status stays active. | 2026-11-02 intel run (S3): rss_url pinned to https://securityaffairs.com/feed; `?paged=N` pages back ten items per page.

## securityweek — SecurityWeek [standard/active, new, lookback 26 h, rss, rel B]
url https://www.securityweek.com/ · feed https://www.securityweek.com/feed/
probe: new, 8 unseen in-window item(s)
  - 2026-12-18 In Other News: Deloitte Breach Affects 390k, Google’s Gemini Titanium, Record Crypto Theft <https://www.securityweek.com/in-other-news-deloitte-breach-affects-390k-googles-gemini-titanium-record-crypto-theft/>
  - 2026-12-18 Fake Job Interview Led to 1Password Data Breach <https://www.securityweek.com/fake-job-interview-led-to-1password-data-breach/>
  - 2026-12-18 Microsoft Security Scan Triggered Major Azure Outage <https://www.securityweek.com/microsoft-security-scan-triggered-major-azure-outage/>
  - 2026-12-18 Palo Alto Networks Confirms Clutch Security Deal Following Reported $500M Talks <https://www.securityweek.com/palo-alto-networks-confirms-clutch-security-deal-following-reported-500m-talks/>
  - 2026-12-18 Critical Ping Identity Vulnerability Exploited in Attacks <https://www.securityweek.com/critical-ping-identity-vulnerability-exploited-in-attacks/>
  - 2026-12-18 Second Anthropic-Found Drupal Flaw Comes Under Attack <https://www.securityweek.com/second-anthropic-found-drupal-flaw-comes-under-attack/> [covered? drupal → 2026-12-17/drupal-core-sa-core-2026-020-cve-2026-154269-json-api-access (publisher not cited, dated after its last update)]
  - 2026-12-18 Barracuda Warns of Third Exploited ESG Vulnerability Since November <https://www.securityweek.com/barracuda-warns-of-third-exploited-esg-vulnerability-since-november/>
  - 2026-12-18 SonicWall Fixes SMA 1000 Flaw After Suspected Attacks <https://www.securityweek.com/sonicwall-fixes-sma-1000-flaw-after-suspected-attacks/>
notes …d is now rss with that feed; WebFetch stays the fallback for article bodies extract cannot read. | 2026-11-11 run note: the feed is only 10 items deep; a 146 h lookback needs WebFetch of the homepage.

## seqrite-labs — Seqrite Labs (Quick Heal Technologies research arm) [standard/active, new, lookback 26 h, rss, rel B]
url https://www.seqrite.com/blog/ · feed https://www.seqrite.com/blog/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-18 How Can Businesses Strengthen Privacy Protection for Sensitive Data? <https://www.seqrite.com/blog/how-can-businesses-strengthen-privacy-protection-for-sensitive-data/>
notes …29: rss_url pinned to https://www.seqrite.com/blog/feed/ (fetch_method is rss but the feed lived only in the notes, so it never reached the research slice). (2026-09-29 operator-directed setup review)

## socradar — SOCRadar (Threat Research Unit) [standard/active, new, lookback 26 h, bridge, rel C]
url https://socradar.io/blog/ · feed https://socradar.io/feed/
probe: new, 2 unseen in-window item(s)
  - 2026-12-18 ServiceNow AI Platform Sandbox Escape Exploited for Code Execution <https://socradar.io/blog/servicenow-ai-platform-sandbox-escape-cve-2026-138442/>
  - 2026-12-18 CVE-2026-143945: Node.js 26 JSON.parse() Flaw Can Lead to RCE <https://socradar.io/blog/cve-2026-143945-nodejs-json-parse-rce/>
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## sophos-xops — Sophos X-Ops (incl. former Secureworks CTU) [standard/active, new, lookback 26 h, rss, rel B]
url https://www.sophos.com/en-us/blog · feed https://www.sophos.com/en-us/blog/feed?id=blt6f15f4f7deaf4242
probe: new, 1 unseen in-window item(s)
  - 2026-12-18 The NemesIIS case that wasn’t: how a hands-on intruder hid among the exploiters <https://www.sophos.com/en-us/blog/the-nemesiis-case-that-wasnt> [covered? nemesiis → 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net (publisher cited, older than its last update)]
notes … | 2026-12-05 (2026-12-05T0355Z-intel) every sophos.com read timed out again (sweep and a re-probe); egress problem recorded 2026-12-02/03, not content death; read the feed with WebFetch; no demotion.

## sysdig — Sysdig Threat Research Team [standard/active, new, lookback 26 h, rss, rel B]
url https://www.sysdig.com/blog · feed https://www.sysdig.com/blog/rss.xml
probe: new, 2 unseen in-window item(s)
  - 2026-12-18 Why your coding agent looks like a C2 implant <https://www.sysdig.com/blog/why-your-coding-agent-looks-like-a-c2-implant>
  - 2026-12-18 The citizen developer: Securing agentic AI use across your organization <https://www.sysdig.com/blog/citizen-developer-securing-agentic-ai-use-across-organization>
notes …sysdig.com/blog, so fetch the canonical page before citing. | 2026-11-21 (2026-11-21T0355Z-intel): S3: RSS links point at webflow.sysdig.com; the canonical www.sysdig.com/blog/<slug> extracts cleanly.

## therecord — The Record (Recorded Future News) [standard/active, new, lookback 26 h, rss, rel B]
url https://therecord.media/ · feed https://therecord.media/feed · recipe `sitemap https://therecord.media/sitemaps/page-1.xml --prefix https://therecord.media/`
probe: new, 7 unseen in-window item(s) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-18 italy social media ban children <https://therecord.media/italy-social-media-ban-children>
  - 2026-12-18 poland orlen tauron cyber incidents disruptions <https://therecord.media/poland-orlen-tauron-cyber-incidents-disruptions>
  - 2026-12-18 british tax agency hacked and never told victims <https://therecord.media/british-tax-agency-hacked-and-never-told-victims>
  - 2026-12-18 fbi warns of fake cita lab company operating as north korean front <https://therecord.media/fbi-warns-of-fake-cita-lab-company-operating-as-north-korean-front>
  - 2026-12-18 british brands report wave of christmas breaches <https://therecord.media/british-brands-report-wave-of-christmas-breaches>
  - 2026-12-18 crypto thefts hit record ten billion <https://therecord.media/crypto-thefts-hit-record-ten-billion>
  - 2026-12-18 russian hacker artem revenskii sentenced <https://therecord.media/russian-hacker-artem-revenskii-sentenced>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## unit42 — Palo Alto Networks Unit 42 [standard/active, new, lookback 26 h, rss, rel B]
url https://unit42.paloaltonetworks.com/ · feed https://unit42.paloaltonetworks.com/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-18 The Com’s Identity-Centric Extortion Operations Are Using Cloud-Enabled Lateral Movement <https://unit42.paloaltonetworks.com/identity-extortion-cloud-lateral-movement/>
notes …-12-01: the CyberAv3ngers OT staging analysis (2026-11-30) reads in full with `extract` and is the primary of the published entry 2026-12-01/unit42-cyberav3ngers-tgr-sta-1128-vps-staging-exposed-plcs.

## theregister-security-feed — The Register, Security (discovery feed) [standard/active, new, lookback 26 h, rss, rel C]
url https://www.theregister.com/security/ · feed https://www.theregister.com/security/headlines.atom
probe: new, 5 unseen in-window item(s)
  - 2026-12-18 Five charged with selling US security clearances to fed jobseekers for as much as $3,500 a pop <https://www.theregister.com/security/2026/12/18/five-charged-with-selling-us-security-clearances-to-fed-jobseekers-for-as-much-as-3500-a-pop/5317773>
  - 2026-12-18 1Password to ditch corporate Linux devices after bogus job interview led to breach <https://www.theregister.com/security/2026/12/18/1password-to-ditch-corporate-linux-devices-after-bogus-job-interview-led-to-breach/5317662>
  - 2026-12-18 Three UK councils suffer disruption amid suspected NemesIIS fallout <https://www.theregister.com/security/2026/12/18/three-uk-councils-suffer-disruption-amid-suspected-nemesiis-fallout/5317639> [covered? nemesiis → 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net (publisher not cited, dated after its last update)]
  - 2026-12-18 Blue Badge holders' personal details exposed in parking supplier breach <https://www.theregister.com/security/2026/12/18/blue-badge-holders-personal-details-exposed-in-parking-supplier-breach/5317266>
  - 2026-12-18 Three critical VMware vulns allow attackers to execute code on the host <https://www.theregister.com/virtualization/2026/12/18/three-critical-vmware-vulns-allow-attackers-to-execute-code-on-the-host/5317592>
notes …s the article body (confirmed on four articles). | 2026-11-24 intel fire (v4.25): `extract` of article pages returns navigation chrome only; read articles with `url <URL>` and strip tags, or WebFetch.

## previdian — Previdian (exploitation intelligence) [standard/active, new, lookback 26 h, bridge, rel C]
url https://previdian.com/CVE-2026-21589 · recipe `sitemap https://previdian.com/ --prefix https://previdian.com/CVE-`
probe: new, 2 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  CVE-2026-155112 Mitel MiCollab · CISA 2026-12-18 Recorded 10 hours before CISA KEV <https://previdian.com/CVE-2026-155112> [covered? CVE-2026-155112 → 2026-12-04/mitel-misa-2026-0015-micollab-and-mivb-svi-vulnerabilities (publisher not cited); mitel micollab → 2026-11-18/mitel-micollab-misa-2026-0012-awv-unauth-command-injection (publisher not cited)]
  -  CVE-2026-152079 Acronis Acronis Backup plugin for cPanel & WHM · CISA 2026-12-18 Recorded 10 hours before CISA KEV <https://previdian.com/CVE-2026-152079> [covered? acronis → 2026-12-04/acronis-backup-plugin-for-cpanel-whm-and-plesk-extension-cve (publisher not cited)]
notes …(platform review, v4.96): health_cmd set so the planner probes this record mechanically, tested live: the homepage's recent per-CVE pages read as an undated sitemap (its sitemap-kevs.xml answers 403).

## report-uri-blog — Report URI blog (Scott Helme) [standard/candidate, new, lookback 26 h, rss, rel B]
url https://blog.report-uri.com/ · feed https://blog.report-uri.com/rss/
probe: new, 1 unseen in-window item(s)
  - 2026-12-18 Over a Million Loads: The Payment Card Skimmers Hiding on jsDelivr <https://blog.report-uri.com/over-a-million-loads-the-payment-card-skimmers-hiding-on-jsdelivr/>
notes … `extract` reads most posts but returns raw HTML on some (read the gh-content section block). Contributed 3 in-lookback items (DarkSword expired-domain chain, fake-Stripe Magecart, Fileside ClickFix).

## iverify-blog — iVerify (mobile threat research) [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.iverify.com/blog · feed https://rss.iverify.com/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-18 Where BYOD Fits in the Federal Security Stack <https://www.iverify.com/blog/federal-byod-mobile-security-stack>
notes …record every fire instead of waiting for rotation (50 dated items, newest 2026-11-23). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## blick-ch — Blick [standard/active, new, lookback 26 h, rss, rel C]
url https://www.blick.ch/wirtschaft/ · feed https://www.blick.ch/schweiz/rss.xml
probe: new, 19 unseen in-window item(s) · the 2 with a security word in the title lead, newest first within each group
  - 2026-12-18 Aleno nimmt nach Hacker-Angriffen Stellung <https://www.blick.ch/schweiz/cyberangriffe-systembetreiberin-aleno-bezieht-stellung/4mtcz5t>
  - 2026-12-18 Die grosse Hacker-Übersicht für die Schweiz <https://www.blick.ch/schweiz/hacker-angriffe-grosse-uebersicht-fuer-die-schweiz/nw1g1c7>
  - 2026-12-18 «Ich hätte ihm eine solche Tat niemals zugetraut» <https://www.blick.ch/schweiz/mittelland/solothurn/gewaltverbrechen-in-walterswil-so-umfeld-fassungslos/8x3de9j>
  - 2026-12-18 Dieses Mal greifen Betrüger zu einem besonders gemeinen Trick <https://www.blick.ch/schweiz/betrugsmasche-domain-squatting-polizei-warnt/ekz9z6k>
  - 2026-12-18 «Das Analoge gewinnt wieder an Wert» <https://www.blick.ch/schweiz/schutz-vor-ki-betrug-warum-misstrauen-jetzt-hilft/zndqwyw>
  - … 14 more: `python3 tools/plan_sweep.py <run-id> --items blick-ch`
notes …l returned the ten newest items with pubDate and link verbatim, so read the feed through WebFetch while the container is refused. Switch fetch_method to webfetch only if the 403 persists across fires.

## todyl — Todyl MXDR (threat intelligence blog) [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.todyl.com/blog · feed https://www.todyl.com/blog/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-18 FTC Safeguards Rule: What MSPs need to know in 2026 | Todyl <https://www.todyl.com/blog/ftc-safeguards-rule-msp>
notes …record every fire instead of waiting for rotation (60 dated items, newest 2026-11-30). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## semperis-research — Semperis (research blog) [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.semperis.com/blog/ · recipe `sitemap https://www.semperis.com/post-sitemap.xml --prefix https://www.semperis.com/blog/`
probe: new, 2 unseen in-window item(s) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-18 active directory migration know who is in your house <https://www.semperis.com/blog/active-directory-migration-know-who-is-in-your-house/>
  - 2026-12-18 how cisos can reduce ransomware risk in 2027 <https://www.semperis.com/blog/how-cisos-can-reduce-ransomware-risk-in-2027/> [listed before: its lastmod moved, not a new post]
notes …h post with `extract`. | 2026-12-02 (platform review, v4.40): health_cmd is a sitemap scoped to the publication path, so plan_sweep probes this feedless source and source_health reads the same listing

## datadog-security-labs — Datadog Security Labs [standard/active, new, lookback 26 h, rss, rel B]
url https://securitylabs.datadoghq.com/ · feed https://securitylabs.datadoghq.com/rss/feed.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-18 Oracle24Shell: Pre-authentication RCE in Oracle Database (CVE-2026-127507) <https://securitylabs.datadoghq.com/articles/oracle24shell-pre-authentication-rce-oracle-database/> [covered? CVE-2026-127507 → 2026-12-16/oracle-december-2026-critical-security-patch-update-27-cves (publisher not cited, dated after its last update)]
notes …ntity research gap in the slices. Candidate: promote to active after 3 contributing runs. | 2026-11-10 (v4.24 run): promoted candidate to active after 3 contributing runs (state digest promotion_due).

## gitguardian — GitGuardian (blog) [standard/candidate, new, lookback 26 h, rss, rel B]
url https://blog.gitguardian.com/ · feed https://blog.gitguardian.com/rss/
probe: new, 2 unseen in-window item(s)
  - 2026-12-18 The GitHub Security Incident: How One Laptop Token Led to About 4,300 Copied Repositories <https://blog.gitguardian.com/grafana-github-breached-the-code-leak-risk/>
  - 2026-12-18 Terraform Secrets Management Best Practices: Secret Managers, State, and Ephemeral Resources <https://blog.gitguardian.com/terraform-secrets-management/>
notes …covered the publisher). Feed `feed https://blog.gitguardian.com/rss/` reads directly with dated items; most posts are product content, so judge each item. Candidate: promote after 3 contributing runs.

## apiiro-research — Apiiro (application security research blog) [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://apiiro.com/blog/ · recipe `sitemap https://apiiro.com/functions/sitemap?section=blog`
probe: new, 1 unseen in-window item(s) — an earlier fire's probe listed every unseen page: each lastmod moved on an old page, a revision or a re-save, so open one only where a revision would matter (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-18 getting coding agents to plant backdoors at scale <https://apiiro.com/blog/getting-coding-agents-to-plant-backdoors-at-scale> [listed before: its lastmod moved, not a new post]
notes …ecret exposure (the Claude Code settings.local.json study of 2026-11-05); reads with `extract`; no feed found. | 2026-12-03 (platform review): the probe reads the blog section sitemap (lastmod dated).

## aws-security-blog — Amazon Threat Intelligence (AWS Security Blog) [standard/active, new, lookback 26 h, rss, rel B]
url https://aws.amazon.com/blogs/security/ · feed https://aws.amazon.com/blogs/security/feed/
probe: new, 2 unseen in-window item(s)
  - 2026-12-19 How to detect and defend against ARTEX AI agent activity in your AWS environment <https://aws.amazon.com/blogs/security/how-to-detect-and-defend-against-artex-ai-agent-activity-in-your-aws-environment/>
  - 2026-12-19 Managing vulnerabilities across the software lifecycle on AWS <https://aws.amazon.com/blogs/security/managing-vulnerabilities-across-the-software-lifecycle-on-aws/>
notes …11-17. Added as a candidate; promote after three contributing runs. | 2026-11-24 intel fire (v4.25): promoted candidate to active: cited by 3 or more distinct runs (state digest sources.promotion_due)

## unit42-timely-threat-intel — Palo Alto Networks Unit 42 timely threat intel (GitHub) [standard/active, new, lookback 26 h, bridge, rel B]
url https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel · feed https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commits/main.atom
probe: new, 6 unseen in-window item(s)
  - 2026-12-18 Update 2026-12-18-ClickFix-pushes-malicious-MSI-for-Node_js-backdoor.txt <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/ed07b1623fab690d2903c54cc279a17e5d7340b4>
  - 2026-12-18 Update 2026-12-18-ClickFix-pushes-malicious-MSI-for-Node_js-backdoor.txt <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/cfd1fdc184c9102bee7675a143e62d129fb3b1fe>
  - 2026-12-18 Update 2026-12-18-ClickFix-pushes-malicious-MSI-for-Node_js-backdoor.txt <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/ae7de99291e9dff4923272430d75fdb4c86e09fe>
  - 2026-12-18 Add files via upload <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/a0091dfab197ee8bd2d812bd302867ad7854c3f3>
  - 2026-12-18 Update 2026-12-18-JSCeal-loader-activity.txt <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/6c8d96d5cd0a45dadc6b52dac46e2898e33dd488>
  - 2026-12-18 Add files via upload <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/10e54ee0628269751630ea849e6e93704adfbde3>
notes …andidates stay in the sweep. | 2026-12-18 (2026-12-18T0355Z-intel): promoted candidate to active, cited by published entries from 3 distinct runs (latest 2026-12-02T0355Z-intel; sources.promotion_due)

## reversinglabs-blog — ReversingLabs (RL Blog, threat research) [standard/candidate, new, lookback 26 h, rss, rel B]
url https://www.reversinglabs.com/blog · feed https://www.reversinglabs.com/blog/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-18 Threat Researcher’s Notebook: What 24,000 Compiled Exploitation DLLs Reveal About NemesIIS Attacks <https://www.reversinglabs.com/blog/threat-researchers-notebook-what-24000-compiled-exploitation-dlls-reveal-about-nemesiis-attacks> [covered? nemesiis → 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net (publisher cited, dated after its last update)]
notes …a candidate: original malware and supply-chain research with detection guidance (the Turla Cereal follow-up); `feed https://www.reversinglabs.com/blog/rss.xml` returned dated items on 2026-11-20 (S3).

## eaton-works — Eaton Works (eaton-works.com) [standard/candidate, rotation, lookback 26 h, bridge, rel B]
url https://eaton-works.com
notes …Added 2026-12-12T0356Z-intel: primary for the God Mode at the Border immigration-systems disclosure. The homepage extract lists posts without hrefs; `fetch_source.py url --grep '<slug>' https://eaton-works.com/` returns the post path.

## f6-press-releases — F6 press releases (Russian incident-response vendor) [standard/candidate, rotation, lookback 26 h, bridge, rel B]
url https://www.f6.ru/media-center/press-releases/
notes …2026-11-21 added as a candidate: Original incident-response report of the first exploitation of Cisco Expressway CVE-2026-76466 (2026-11-18) with a log marker and stop-gap, which S1 and S3 both reached only through relays until `extract` read it. Russian; translate. | 2026-12-06 `extract https://www.f6.ru/media-center/press-releases/` (jina) lists Russian-dated releases inline.

## kela-cyber — KELA Cybercrime Threat Intelligence [standard/active, rotation, lookback 26 h, bridge, rel B]
url https://www.kelacyber.com/blog/ · recipe `extract https://www.kelacyber.com/blog/`
notes …ummariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled. | 2026-12-12 2026-12-12 intel run: the sitemap health_cmd now answers HTTP 404 (the academy sitemap path was removed); health_cmd is now the extract of the dated blog listing https://www.kelacyber.com/blog/, which reads with trafilatura-direct and lists each post with its date.

## lava-security — Lava Security (lava.security) [standard/candidate, rotation, lookback 29 h, bridge, rel B]
url https://lava.security/blog
notes …Added 2026-12-18T0355Z-intel: first-hand honeypot account of FortiWeb CVE-2026-142383 exploitation and post-exploitation (2026-12-16). No feed found; extract of the blog listing prints post dates and titles, article pages read cleanly with extract. Low cadence (four posts in December).

## mozilla-ca-compliance-bugzilla — Mozilla CA Certificate Compliance (Bugzilla) [standard/candidate, rotation, lookback 26 h, bridge, rel A]
url https://bugzilla.mozilla.org/rest/bug?product=CA%20Program&component=CA%20Certificate%20Compliance&order=changeddate%20DESC&limit=10&include_fields=id,summary,last_change_time,status
notes …A incident titles) with no security vocabulary the health check recognises; the recipe itself reads (it fed the eMudhra update). Not a dead source. | 2026-11-13 (2026-11-13T0256Z-intel): content_scope general-news: the REST rows are CA incident titles (PKI vocabulary, not the generic security terms the relevance floor counts); the recipe reads dated rows, relevance is judged by the research sweep.

## nict-cynex-lettice — NICT CYNEX (LETTICE threat-intelligence analysis team) [standard/candidate, rotation, lookback 26 h, bridge, rel A]
url https://cynex.nict.go.jp/library/
notes …(2026-11-01T1312Z-audit): G3 recipe: `extract` and WebFetch return a JS shell; only `jina https://cynex.nict.go.jp/library/` returns the dated item list, so this source spends reader credit. | 2026-11-16 (intel): `python3 tools/fetch_source.py url https://cynex.nict.go.jp/js/data/library-results.json --direct` returns the full dated item list without reader credit; newest item then was 2026-10-13.

## spycloud-labs — SpyCloud Labs (spycloud.com blog) [standard/candidate, rotation, lookback 26 h, bridge, rel B]
url https://spycloud.com/blog/
notes …sis of exposed ARTEX operator servers (the only technical record of the US Agriculture Department intrusion chain). No feed: the listing page reads with extract (about 67 kB, items without dates), so drill each post and take its date from the post. Fits infostealer, stolen-token and AI-driven intrusion research. | 2026-12-10 fetch_method bridge: read with fetch_source.py extract on the listing URL

## striga-research — Striga research blog (striga.ai) [standard/candidate, rotation, lookback 26 h, bridge, rel B]
url https://www.striga.ai/research
notes …Added 2026-12-12T0356Z-intel: primary for the Apache httpd h2oodwink write-up (CVE-2026-137827) with a full exploit chain and timeline; reads with extract.

## trellix — Trellix Blogs [standard/active, rotation, lookback 26 h, bridge, rel B]
url https://www.trellix.com/blogs/
notes …th sweep filed a needs-content-fix repair order for a known wall. WebFetch reads outside the container, the health check now reports the record as webfetch-only, and extract stays worth a try first. | 2026-12-14 2026-12-14 (S3): extract of the blogs listing reads it (dates_in_text lists the newest post, 2026-12-08) while WebFetch now returns 403, so extract first; the webfetch-only mark was stale.

## Active-threat press watch (run by the planner: Google News US edition, en, the window only)
English headlines naming the actors, campaigns, malware and tools the window's threat, incident and research entries carry most (searched: Akira, Shahid Kaveh, CyberAv3ngers, PLUME CASTLE, FLASHHILL, COLDSTART, ARTEX, Cairn, Storm-0940, UNC7228). Each is a candidate development on a covered story: drill a line only for what its entry lacks (a new victim or victim class, a new vector, CVE or capability, an authority statement or attribution), claim it first and pivot to the primary (the authority, the lab, the victim). A line that names a government or critical-infrastructure victim gets a ledger note with its disposition.
36 article(s) an earlier fire's agents already saw are left out.
2026-12-19 02:52Z | Bleap | bleap.finance | 1 ARTEX to BNB - The Terminator to Binance Coin Live Exchange Rate
2026-12-19 00:56Z | Bleap | bleap.finance | ARTEX Price Today, Historical Data & Market Cap
2026-12-18 23:21Z | CryptoRank | cryptorank.io | ARTEX AI Cyberattacks: Could Cybersecurity Stocks Benefit in 2027?
2026-12-18 17:40Z | www.mojkraj.hr | mojkraj.hr | AI tool Artex has triggered a wave of automated cyber-attacks (not among the 122 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-18 16:31Z | Cybersecurity Insiders | cybersecurity-insiders.com | AI-Powered Pen-Testing Tool ARTEX Leaves Predictable Traces for Threat Hunters
2026-12-18 15:56Z | Bleap | bleap.finance | 1 EUR to ARTEX - Euro to The Terminator Live Exchange Rate
2026-12-18 14:55Z | Tech Digest | techdigest.tv | AI hacking tool Artex to blame for wave of cyber attacks, James Bond game sequel announced → https://www.techdigest.tv/2026/12/ai-hacking-tool-artex-to-blame-for-wave-of-cyber-attacks-james-bond-game-sequel-announced.html?utm_source=rss&utm_medium=rss&utm_campaign=ai-hacking-tool-artex-to-blame-for-wave-of-cyber-attacks-james-bond-game-sequel-announced
2026-12-18 14:52Z | bdnews24.com | bdnews24.com | AI hacking tool artex fuels global surge in cyber-attacks: BBC → https://bdnews24.com/technology/jq1gt2f3oh

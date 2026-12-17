# Your mission (S3)

Which primary technical research in-window changes how a defender reasons about a technique class? Which malware analyses carry detection-relevant behavior? Which new clusters or attribution shifts came from telemetry-holding labs? Did a periodic or annual report land (flag `ANNUAL REPORT — {name}`)? What did the English press report in-window about the actors, campaigns, malware and tools the brief carries most (the planner's active-threat press watch closing `slice.S3.md`, v4.114), and does any line add a victim, vector, capability, authority statement or attribution the entry lacks? Shape: lab write-ups read in full (never the digest), original investigative reporting. A repackaging of another lab's finding is a lead to that lab.

# Slice S3 — 61 records (window 26 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row). An item marked `[covered? <term> → <entry>]` names a story that in-window entry carries (its parenthesis: whether the entry cites this publisher, and whether the item is dated after the entry's last update, v4.122): open it only when its title promises a development the entry lacks, which an uncited publisher or a later date makes likely (`coverage_lookup.py check` prints the entry), and when the term is a false match, triage it as new. A mark reading `<CVE> (older entry)` names an entry outside the coverage window that carries the CVE: news on it is most likely a development, an update record on that entry when it clears PD-11.

## akamai-sirt — Akamai Security Intelligence Group [standard/active, new, lookback 26 h, rss, rel B]
url https://feeds.feedburner.com/akamai/blog
probe: new, 1 unseen in-window item(s)
  - 2026-12-16 Akamai Cloud Observability for Akamai Cloud VMs and Akamai Cloud Block Storage Now in GA <https://www.akamai.com/blog/cloud/2026/dec/akamai-cloud-observability-cloud-vms-cloud-block-storage-ga>
notes …only a 1.7 KB fragment of a post body; use WebFetch for full Akamai post bodies. | 2026-10-17 (2026-10-17T0256Z-intel): S3: extract returned a full 10 KB post body; try extract first, WebFetch second.

## csa-labs — Cloud Security Alliance — Lab Space (Research Notes) [standard/active, new, lookback 26 h, bridge, rel C]
url https://labs.cloudsecurityalliance.org/research/ · recipe `sitemap https://labs.cloudsecurityalliance.org/news-sitemap.xml --prefix https://labs.cloudsecurityalliance.org/research/`
probe: new, 8 unseen in-window item(s)
  - 2026-12-16 Frontier Ready Daily - 16 December 2026 <https://labs.cloudsecurityalliance.org/research/frontier-ready-daily-20261216/>
  - 2026-12-16 CISO Daily Briefing - December 16, 2026 <https://labs.cloudsecurityalliance.org/research/alt-ciso-briefing-2026-12-16/>
  - 2026-12-16 CISO Daily Briefing - 2026-12-16 <https://labs.cloudsecurityalliance.org/research/ciso-daily-briefing-20261216/>
  - 2026-12-16 Security Debt Comes Due: Edge Estates and Balance-Sheet Loss <https://labs.cloudsecurityalliance.org/research/csa-research-note-security-debt-peripheral-estate-balance-sh/>
  - 2026-12-16 AI Lands in SOC 2: The 2027 Trust Services Criteria Draft <https://labs.cloudsecurityalliance.org/research/csa-research-note-soc2-2027-tsc-ai-points-of-focus-20261216/>
  - 2026-12-16 SAP NetWeaver SAML2 Bypass (CVE-2026-120017): Forged Logons Under Active Exploitation <https://labs.cloudsecurityalliance.org/research/csa-research-note-sap-netweaver-cve-2026-120017-saml-bypass/> [covered? CVE-2026-120017 (older entry) → 2026-11-10/sap-november-2026-cna-records-four-unauth-cvss-10-rows (publisher not cited)]
  - 2026-12-16 Redis CI Compromise: Signing Keys Within Reach of Benchmark Jobs <https://labs.cloudsecurityalliance.org/research/csa-research-note-redis-ci-signing-key-exposure-20261216-csa/>
  - 2026-12-16 Suspected Agent-Paced Exploitation of NetScaler SVM: Rethinking Patch Windows <https://labs.cloudsecurityalliance.org/research/csa-research-note-netscaler-svm-cve-2026-141110-agentic-expl/> [covered? CVE-2026-141110 → 2026-12-12/netscaler-adc-and-gateway-bulletin-ctx697390-four-critical (publisher not cited, dated after its last update); netscaler → 2026-12-11/plume-castle-flashhill-bootkit-on-netscaler-and-coldstart (publisher not cited, dated after its last update)]
notes …e health check reads it inside the container (extract+direct), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## cyberscoop — CyberScoop [standard/active, new, lookback 26 h, rss, rel B]
url https://cyberscoop.com/ · feed https://cyberscoop.com/feed/
probe: new, 5 unseen in-window item(s)
  - 2026-12-16 ESET identifies new wiper malware targeting Israeli critical infrastructure <https://cyberscoop.com/eset-randreaper-uefi-wiper-malware-israeli-firm-iran-aligned/>
  - 2026-12-16 Google debuts Titanium, a restricted-access AI model for cyber defense <https://cyberscoop.com/google-debuts-gemini-titanium-ai-cyber-defense-fairwind-beacon/>
  - 2026-12-16 Four states sued AI companies, citing ‘reckless’ agentic hacking spree <https://cyberscoop.com/four-states-sue-openai-anthropic-google-deepseek-ai-hacking-safeguards/>
  - 2026-12-16 Com-linked extortion group shows signs of using ARTEX <https://cyberscoop.com/unit-42-com-extortion-group-inception-artex-ai-framework/>
  - 2026-12-16 An acquisition is an attack surface you paid for <https://cyberscoop.com/mergers-acquisitions-cybersecurity-due-diligence-inherited-risk-opinion/>
notes …26-09-29: rss_url pinned to https://cyberscoop.com/feed/ (fetch_method is rss but the feed lived only in the notes, so it never reached the research slice). (2026-09-29 operator-directed setup review)

## darkreading — Dark Reading [standard/active, new, lookback 26 h, rss, rel C]
url https://www.darkreading.com/rss.xml
probe: new, 4 unseen in-window item(s)
  - 2026-12-16 Insurance Sector's Cybersecurity Challenges Spiral Amid Spate of Attacks <https://www.darkreading.com/cyber-risk/insurance-sector-cybersecurity-challenges-attacks>
  - 2026-12-16 RandReaper UEFI Wiper Targets Israeli Security Ecosystem <https://www.darkreading.com/cyberattacks-data-breaches/randreaper-uefi-wiper-targets-israeli-security-ecosystem>
  - 2026-12-16 'Operation Fake Badge' Targets Israelis for Remote System Takeover <https://www.darkreading.com/cyberattacks-data-breaches/operation-fake-badge-targets-israelis-remote-system-takeover>
  - 2026-12-16 Privacy Is Hard. NIST Updates Framework to Make It Easier <https://www.darkreading.com/data-privacy/privacy-hard-nist-update-framework-help>
notes …se the feed and pivot to the named primaries instead. | 2026-11-23 run (2026-11-23T0355Z-intel): extract falls through to the metered reader rung; prefer the feed item text where it carries the story.

## elastic-seclabs — Elastic Security Labs [standard/active, new, lookback 26 h, rss, rel B]
url https://www.elastic.co/security-labs · feed https://www.elastic.co/security-labs/rss/feed.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-16 How the Elastic InfoSec team collects Linux security telemetry from 2 million containers a day with Auditbeat <https://www.elastic.co/security-labs/blog/auditbeat-linux-cloud-server-monitoring>
notes …urity-report) that links the full PDF; read the PDF with `fetch_source.py pdf`. Fires of 2026-11-0x dropped the November threats, etc. report as landing-page-only; the audit recovered it from the PDF.

## eset — ESET WeLiveSecurity [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.eset.com/blog/en/research/ · recipe `sitemap https://www.eset.com/blog/en/research/ --prefix https://www.eset.com/blog/en/research/`
probe: new, 1 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  ESET Research RandReaper: UEFI wiper targets an Israeli company ESET Research RandReaper: UEFI wiper targets an Israeli company ESET Research discovers RandReaper, a Rust-based UEFI wiper deployed in <https://www.eset.com/blog/en/research/randreaper-uefi-wiper-targets-israeli-company/>
notes …sting, which the planner probes every fire as an undated listing compared with the last fire's read (10 research posts on 2026-12-06, newest Silent takeover Android malware). Fetch posts with extract.

## fortinet-fortiguard-blog — FortiGuard Labs (Fortinet) — Threat Research [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.fortinet.com/blog/threat-research · recipe `sitemap https://www.fortinet.com/blog/sitemap.xml --prefix https://www.fortinet.com/blog/threat-research/`
probe: new, 1 unseen in-window item(s) — an earlier fire's probe listed every unseen page: each lastmod moved on an old page, a revision or a re-save, so open one only where a revision would matter (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-17 malicious customer complaints deliver a new rmm tool and purehvnc rat <https://www.fortinet.com/blog/threat-research/malicious-customer-complaints-deliver-a-new-rmm-tool-and-purehvnc-rat> [listed before: its lastmod moved, not a new post]
notes …m on the article page. | 2026-12-02 (platform review, v4.40): health_cmd is a sitemap scoped to the publication path, so plan_sweep probes this feedless source and source_health reads the same listing

## group-ib — Group-IB [standard/active, new, lookback 26 h, rss, rel B]
url https://www.group-ib.com/blog/ · feed https://www.group-ib.com/blog/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-16 Operation Fake Badge: From GitHub-Hosted Lures to Remote Access Infrastructure <https://www.group-ib.com/blog/operation-fake-badge/>
notes …relay research this run; blog RSS at https://www.group-ib.com/blog/rss.xml parsed cleanly and the article body was reachable via `fetch_source.py url`. | 2026-09-30 intel run: RSS confirmed (8 items).

## hackernews — The Hacker News [standard/active, new, lookback 26 h, rss, rel C]
url https://feeds.feedburner.com/TheHackersNews · feed https://feeds.feedburner.com/TheHackersNews
probe: new, 12 unseen in-window item(s)
  - 2026-12-17 New Linux 'Dirty Wrap' Exploit Lets Unprivileged Users Gain Root Across Major Distributions <https://thehackernews.com/2026/12/new-linux-dirty-wrap-exploit-lets.html>
  - 2026-12-17 Cisco Discloses Actively Exploited CVSS 10.0 VPN RCE Flaw in ASA and FTD Firewalls <https://thehackernews.com/2026/12/cisco-discloses-actively-exploited-cvss.html>
  - 2026-12-16 Germany Sends Security Alerts to Keenadu-Infected Android Devices Using the Backdoor Itself <https://thehackernews.com/2026/12/germany-sends-security-alerts-to.html>
  - 2026-12-16 Hackers Breach Julia Programming Language CI Systems, Steal AWS Keys and PyPI Tokens <https://thehackernews.com/2026/12/hackers-breach-julia-programming.html>
  - 2026-12-16 New Pendlock Rust Backdoor Runs Only on Attacker-Approved Computers to Evade Detection <https://thehackernews.com/2026/12/new-pendlock-rust-backdoor-runs-only-on.html>
  - 2026-12-16 Two Redis Engineers' GitHub Accounts Hijacked in Attack Targeting Linux Package-Signing Key <https://thehackernews.com/2026/12/two-redis-engineers-github-accounts.html>
  - 2026-12-16 Rebuild the planet <https://thehackernews.com/2026/12/rebuild-planet.html>
  - 2026-12-16 GitLab Patches Critical ExifTool Flaw That Could Enable Code Execution via Crafted Images <https://thehackernews.com/2026/12/gitlab-patches-critical-exiftool-flaw.html>
  - 2026-12-16 Hackers Exploit CVSS 10.0 SAP NetWeaver Flaw to Target Privileged Accounts <https://thehackernews.com/2026/12/hackers-exploit-cvss-100-sap-netweaver.html>
  - 2026-12-16 New RandReaper UEFI Wiper Targets Israeli Defense-Linked Firm to Destroy Disk Data <https://thehackernews.com/2026/12/new-randreaper-uefi-wiper-targets.html>
  - 2026-12-16 24-Year-Old Oracle24Shell Database Flaw Lets Attackers Run Server Commands Without a Login <https://thehackernews.com/2026/12/24-year-old-oracle24shell-database-flaw.html>
  - 2026-12-16 CISA Flags Critical VMware vCenter and ONLYOFFICE Flaws Exploited in Real-World Attacks <https://thehackernews.com/2026/12/cisa-flags-critical-vmware-vcenter-and.html> [covered? onlyoffice → 2026-12-16/cve-2026-142119-onlyoffice-workspace-on-mono-unauthenticated (publisher not cited, dated after its last update); vcenter → 2026-11-25/vmsa-2026-0011-vcenter-bypass-esx-io-filter-rce (publisher not cited, dated after its last update)]
notes …pped at 50 items (about 3.5 days), shorter than a 148 h lookback; supplement with `url https://thehackernews.com/2026/10/` (monthly archive, not strictly newest-first) and read each post with extract.

## helpnetsecurity — Help Net Security [standard/active, new, lookback 26 h, rss, rel C]
url https://www.helpnetsecurity.com/ · feed https://www.helpnetsecurity.com/feed/ · recipe `sitemap https://www.helpnetsecurity.com/news-sitemap.xml`
probe: new, 17 unseen in-window item(s) · the 8 with a security word in the title lead, newest first within each group
  - 2026-12-16 Attackers use FortiWeb flaw to steal configs, break into internal apps (CVE-2026-142383) <https://www.helpnetsecurity.com/2026/12/16/attackers-use-fortiweb-flaw-cve-2026-142383/> [covered? CVE-2026-142383 → 2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path (publisher not cited, dated after its last update)]
  - 2026-12-16 Exploited SAP NetWeaver SAML vulnerability hands attackers super user access (CVE-2026-120017) <https://www.helpnetsecurity.com/2026/12/16/exploiting-cve-2026-120017-sap-netweaver-saml-vulnerability/> [covered? CVE-2026-120017 (older entry) → 2026-11-10/sap-november-2026-cna-records-four-unauth-cvss-10-rows (publisher not cited)]
  - 2026-12-16 Broadcom expands TrueSource Data Services with risk-based vulnerability management <https://www.helpnetsecurity.com/2026/12/16/broadcom-truesource-data-services/>
  - 2026-12-16 Two more Acronis Backup plugin vulnerabilities exploited in targeted attacks <https://www.helpnetsecurity.com/2026/12/16/acronis-backup-plugin-cpanel-vulnerabilities-exploited/> [covered? acronis → 2026-12-04/acronis-backup-plugin-for-cpanel-whm-and-plesk-extension-cve (publisher not cited, dated after its last update)]
  - 2026-12-16 NemesIIS hits Trend Micro; self-spreading worm hunts for vulnerable IIS servers <https://www.helpnetsecurity.com/2026/12/16/nemesiis-trend-micro-breach-autohunt-worm/>
  - 2026-12-16 Allstate blames AI-driven cyberattacks for widespread system outages <https://www.helpnetsecurity.com/2026/12/16/allstate-ai-driven-cyberattacks-outage/>
  - 2026-12-16 Endor Labs CEO warns: AI agents are racing ahead of cybersecurity guardrails <https://www.helpnetsecurity.com/2026/12/16/endor-labs-ai-agents-cybersecurity-guardrails/>
  - 2026-12-16 Cyberattack attribution has a consistency problem <https://www.helpnetsecurity.com/2026/12/16/cyber-threat-alliance-report-cyber-threat-attribution/>
  - 2026-12-16 Aurascape extends security policies to shadow AI and autonomous agents <https://www.helpnetsecurity.com/2026/12/16/aurascape-zero-bypass-ai-security-platform/>
  - 2026-12-16 HarborMind launches self-hosted platform to trace attack paths to sensitive data <https://www.helpnetsecurity.com/2026/12/16/harbormind-private-console/>
  - 2026-12-16 Airia automates routine AI assessments and flags overdue reviews <https://www.helpnetsecurity.com/2026/12/16/airia-governance-action-center/>
  - 2026-12-16 Askeal Starter brings AI and curated OSINT to security teams <https://www.helpnetsecurity.com/2026/12/16/askeal-starter/>
  - … 5 more: `python3 tools/plan_sweep.py <run-id> --items helpnetsecurity`
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## hunt-io — Hunt.io [standard/active, new, lookback 26 h, bridge, rel B]
url https://hunt.io/blog · recipe `sitemap https://hunt.io/sitemap.xml --prefix https://hunt.io/blog/`
probe: new, 1 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  hunting ai offensive frameworks <https://hunt.io/blog/hunting-ai-offensive-frameworks>
notes …p carries no dates, so the probe compares its pages with the last fire's read and lists the pages added since (slug titles, take each page's date from the page). The first read only records the pages.

## huntress — Huntress Labs [standard/active, new, lookback 26 h, rss, rel B]
url https://www.huntress.com/blog · feed https://www.huntress.com/blog/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-16 Inside the Lorem Ipsum Loader <https://www.huntress.com/blog/inside-lorem-ipsum-loader>
notes …dates inside; re-read it for later updates. | 2026-11-13 run: the RSS lags the site; after the feed, WebFetch https://www.huntress.com/blog (it showed the 2026-11-12 device-code post the feed lacked).

## infosec-magazine — Infosecurity Magazine [standard/active, new, lookback 26 h, rss, rel C]
url https://www.infosecurity-magazine.com/rss/news/
probe: new, 6 unseen in-window item(s)
  - 2026-12-16 Oracle Patches Database Bug That Went Unnoticed Since 2002 <https://www.infosecurity-magazine.com/news/oracle-database-bug-unnoticed/>
  - 2026-12-16 Attacker Rigged Bex Log Redactor to Leak Cloud Secrets <https://www.infosecurity-magazine.com/news/bex-log-redactor-cloud-secrets-leak/>
  - 2026-12-16 UK Retailers Hit by Wave of Cyber Incidents Ahead of Christmas <https://www.infosecurity-magazine.com/news/retailers-cyber-incidents-christmas/>
  - 2026-12-16 Trend Micro Confirms Hack Via NemesIIS Exploit, Customer Data Leaked <https://www.infosecurity-magazine.com/news/trend-micro-hack-nemesiis/>
  - 2026-12-16 Nine in 10 Companies Report a Printer Compromise <https://www.infosecurity-magazine.com/news/nine-10-companies-report-printer/>
  - 2026-12-16 Crypto Attacks Triple to Hit $9bn in Losses <https://www.infosecurity-magazine.com/news/crypto-attacks-triple-to-hit-9bn/>
notes …d — RSS and article WebFetch both work.. | 2026-07-05 admiralty audit: C — reputable trade press, mostly re-reporting with some original interviews; corroborate before acting. MEDIUM->C, stays active.

## malware-news — malware.news [standard/active, new, lookback 26 h, rss, rel C]
url https://malware.news · feed https://malware.news/latest.rss
probe: new, 30 unseen in-window item(s) · the feed reaches back only to 2026-12-16T15:06Z: read the listing for what the source published between the lookback start and then
  - 2026-12-17 ISC Stormcast For Thursday, December 17th, 2026 https://isc.sans.edu/podcastdetail/10222, (Thu, Dec 17th) <https://malware.news/t/isc-stormcast-for-thursday-december-17th-2026-https-isc-sans-edu-podcastdetail-10222-thu-dec-17th/128395>
  - 2026-12-17 Meet Your NemesIIS (CVE-2026-142748): Resolving the Microsoft IIS Vulnerability <https://malware.news/t/meet-your-nemesiis-cve-2026-142748-resolving-the-microsoft-iis-vulnerability/128394> [covered? CVE-2026-142748 → 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net (publisher not cited, dated after its last update); microsoft iis → 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw (publisher not cited, dated after its last update)]
  - 2026-12-17 A Practical Playbook for BigQuery Cost Forensics — Part 2: Follow the Money <https://malware.news/t/a-practical-playbook-for-bigquery-cost-forensics-part-2-follow-the-money/128393>
  - 2026-12-16 Exclusive: Two small school districts hacked and leaked; access allegedly linked to credentials found on infostealer logs <https://malware.news/t/exclusive-two-small-school-districts-hacked-and-leaked-access-allegedly-linked-to-credentials-found-on-infostealer-logs/128392>
  - 2026-12-16 Self-Spreading Worm Automatically Hunts for Vulnerable IIS Servers <https://malware.news/t/self-spreading-worm-automatically-hunts-for-vulnerable-iis-servers/128391>
  - 2026-12-16 An In Threat Hunting: How to Use AI Before AI Uses You <https://malware.news/t/an-in-threat-hunting-how-to-use-ai-before-ai-uses-you/128390>
  - 2026-12-16 2026 Wrapped: Security Lessons for MSPs <https://malware.news/t/2026-wrapped-security-lessons-for-msps/128389>
  - 2026-12-16 NSPM-19 Requirements and Deadlines: 10 Questions Every Federal CISO Should Be Asking <https://malware.news/t/nspm-19-requirements-and-deadlines-10-questions-every-federal-ciso-should-be-asking/128388>
  - 2026-12-16 Nokia security advisory (AV26-1274) <https://malware.news/t/nokia-security-advisory-av26-1274/128387>
  - 2026-12-16 F5 security advisory (AV26-461) - Update 1 <https://malware.news/t/f5-security-advisory-av26-461-update-1/128386>
  - 2026-12-16 Cisco security advisory (AV26-1273) <https://malware.news/t/cisco-security-advisory-av26-1273/128385>
  - 2026-12-16 NemesIIS: What It Looks Like on the IIS Lab and Where It Leaves a Trace (Part 2 of 2) <https://malware.news/t/nemesiis-what-it-looks-like-on-the-iis-lab-and-where-it-leaves-a-trace-part-2-of-2/128384>
  - … 18 more: `python3 tools/plan_sweep.py <run-id> --items malware-news`
notes …atest.rss caps at 30 items and /c/news.rss fails; `?page=1..9` on latest.rss reaches back about a week (to 2026-10-02). | 2026-10-19 intel run S3: `feed https://malware.news/latest.rss?page=N 30` for N=1..3 reaches back to 2026-10-14 13:00 UTC; each topic summary carries the originating article link. | 2026-11-06 (S3): `feed ...latest.rss?page=N 30` for N=0..6 reaches back to 2026-10-29 12:35 UTC.

## malwarebytes — Malwarebytes Labs [standard/active, new, lookback 26 h, rss, rel B]
url https://www.malwarebytes.com/blog · feed https://www.malwarebytes.com/blog/feed/
probe: new, 2 unseen in-window item(s)
  - 2026-12-16 Unpatched iPhone flaw “Hotd0g” lets apps spy on other apps <https://www.malwarebytes.com/blog/bugs/2026/12/unpatched-iphone-flaw-hotd0g-lets-apps-spy-on-other-apps>
  - 2026-12-16 Chrome update fixes 236 security flaws, 22 of them critical <https://www.malwarebytes.com/blog/bugs/2026/12/chrome-update-fixes-236-security-flaws-22-of-them-critical>
notes …ews). Reliability HIGH->B, status stays active. | 2026-10-11 quality audit: dated RSS feed on the direct transport, about 20 items per 8 days; for lookbacks beyond a week use the weekly roundup posts.

## ox-security — OX Security Blog [standard/active, new, lookback 26 h, rss, rel C]
url https://www.ox.security/feed/ · feed https://www.ox.security/feed/ · recipe `url --direct https://www.ox.security/feed/`
probe: new, 1 unseen in-window item(s)
  - 2026-12-16 CVE-2026-140097: Critical Vite Dev Server Flaw Exploited to Steal Developer Credentials <https://www.ox.security/blog/cve-2026-140097-critical-vite-dev-server-flaw-exploited-to-steal-developer-credentials/> [covered? CVE-2026-140097 → 2026-12-12/cve-2026-140097-vite-dev-server-request-injection-reads (publisher not cited, dated after its last update)]
notes …ed at the feed (https://www.ox.security/feed/), the only endpoint that answers from the container; the blog page URL 403s every UA and extract returns it empty. Cite the post URLs taken from the feed.

## proofpoint — Proofpoint Threat Research [standard/active, new, lookback 26 h, rss, rel B]
url https://www.proofpoint.com/us/blog/threat-insight · feed https://www.proofpoint.com/us/threat-insight-blog.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-16 Killing Me Softly: TA393 Hackers-for-Hire Cultivate Gulf Targets for Credential Phishing <https://www.proofpoint.com/us/blog/threat-insight/killing-me-softly-ta393-hackers-hire-cultivate-gulf-targets-credential-phishing>
notes … parses cleanly with <time datetime> tags. | 2026-10-11 quality audit: the threat-insight listing was stale (nothing after 2026-09-22 while a 2026-10-01 post existed); the feed returns 10 dated items.

## recordedfuture-insikt — Recorded Future Insikt Group [standard/active, new, lookback 26 h, rss, rel B]
url https://www.recordedfuture.com/research/insikt-group · feed https://www.recordedfuture.com/feed
probe: new, 2 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items recordedfuture-insikt` lists them)
  - 2026-12-16 Meet Your NemesIIS (CVE-2026-142748): Resolving the Microsoft IIS Vulnerability <https://www.recordedfuture.com/blog/nemesiis-vulnerability-fix> [covered? CVE-2026-142748 → 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net (publisher not cited, older than its last update); microsoft iis → 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw (publisher not cited, dated after its last update)]
  - 2026-12-16 HashWhisker: A New Windows RAT with 22 Commands <https://www.recordedfuture.com/research/hashwhisker-windows-rat-analysis>
notes … with that rss_url; the /research/insikt-group landing page remains a mission page with no dated listing and should not be used for discovery. Contributed the crypting-services market survey this run.

## reliaquest — ReliaQuest Threat Research [standard/active, new, lookback 26 h, bridge, rel B]
url https://reliaquest.com/blog/ · feed https://reliaquest.com/rss.xml
probe: new, 2 unseen in-window item(s)
  - 2026-12-16 Post-Quantum Cryptography: Plan for It, Don't Panic Over It <https://reliaquest.com/blog/post-quantum-cryptography-plan-for-it-dont-panic-over-it/>
  - 2026-12-16 GreyMatter DRP Executive Monitoring: Agentic Defense That Follows Your Leaders <https://reliaquest.com/blog/greymatter-drp-executive-monitoring-agentic-defense-that-follows-your-leaders/>
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-11-23). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## risky-biz-news — Risky Biz News (Newsletter / Catalin Cimpanu) [standard/active, new, lookback 26 h, rss, rel B]
url https://news.risky.biz/rss/
probe: new, 2 unseen in-window item(s)
  - 2026-12-17 Srsly Risky Biz: Brace For Impact <https://news.risky.biz/srsly-risky-biz-brace-for-impact/>
  - 2026-12-16 Risky Bulletin: EU and UK issue fresh cyber sanctions <https://news.risky.biz/risky-bulletin-eu-and-uk-issue-fresh-cyber-sanctions/>
notes …ies in-feed are short; drill the link for the full bulletin.. | 2026-07-05 admiralty audit: B — established original security journalism (Cimpanu), daily, high signal. Live and fresh; active retained.

## sans-isc — SANS Internet Storm Center [standard/active, new, lookback 26 h, rss, rel B]
url https://isc.sans.edu/diaryarchive.html · feed https://isc.sans.edu/rssfeed.xml · recipe `feed https://isc.sans.edu/rssfeed.xml 10`
probe: new, 3 unseen in-window item(s)
  - 2026-12-17 ISC Stormcast For Thursday, December 17th, 2026 https://isc.sans.edu/podcastdetail/10222, (Thu, Dec 17th) <https://isc.sans.edu/diary/rss/33634>
  - 2026-12-16 Thank You, Johannes: Twenty-Five Years of ISC Diaries, (Wed, Dec 16th) <https://isc.sans.edu/diary/rss/33632>
  - 2026-12-16 ISC Stormcast For Wednesday, December 16th, 2026 https://isc.sans.edu/podcastdetail/10220, (Wed, Dec 16th) <https://isc.sans.edu/diary/rss/33630>
notes …26-11-27 block was transient; recipe unchanged. | 2026-12-14 2026-12-14 (S3): extract of isc.sans.edu diary pages returns an Access Restricted block page from this container; WebFetch reads the diary.

## schneier — Schneier on Security [standard/active, new, lookback 26 h, rss, rel C]
url https://www.schneier.com/blog/ · feed https://www.schneier.com/feed/atom/ · recipe `extract https://www.schneier.com/`
probe: new, 1 unseen in-window item(s)
  - 2026-12-16 Hacking the Law <https://www.schneier.com/blog/archives/2026/12/hacking-the-law.html>
notes …ainer, and the reader passes the feed through as raw XML, which the probe and `feed` now parse with dates (before, the reader fallback found no items). Where the reader is out too, read with WebFetch.

## securityaffairs — Security Affairs [standard/active, new, lookback 26 h, rss, rel C]
url https://securityaffairs.com/ · feed https://securityaffairs.com/feed
probe: new, 5 unseen in-window item(s)
  - 2026-12-16 AI-powered attack reportedly breached US Justice Department exploiting NemesIIS flaw <https://securityaffairs.com/205755/hacking/ai-powered-attack-reportedly-breached-us-justice-department-exploiting-nemesiis-flaw.html>
  - 2026-12-16 Germany warns Android users of Keenadu malware infections through device pop-ups <https://securityaffairs.com/205732/malware/germany-warns-android-users-of-keenadu-malware-infections-through-device-pop-ups.html>
  - 2026-12-16 Attackers exploit max-severity SAP NetWeaver flaw to forge administrator logins <https://securityaffairs.com/205717/uncategorized/attackers-exploit-max-severity-sap-netweaver-flaw-to-forge-administrator-logins.html>
  - 2026-12-16 After Athene and Principal, MetLife Joins the List of Insurers Hit by Cyber Attacks <https://securityaffairs.com/205689/data-breach/after-athene-and-principal-metlife-joins-the-list-of-insurers-hit-by-cyber-attacks.html>
  - 2026-12-16 U.S. CISA adds ONLYOFFICE Workspace and VMware vCenter Server flaws to its Known Exploited Vulnerabilities catalog <https://securityaffairs.com/205662/hacking/u-s-cisa-adds-onlyoffice-workspace-and-vmware-vcenter-server-flaws-to-its-known-exploited-vulnerabilities-catalog.html> [covered? onlyoffice workspace → 2026-12-16/cve-2026-142119-onlyoffice-workspace-on-mono-unauthenticated (publisher not cited, dated after its last update); vcenter → 2026-11-25/vmsa-2026-0011-vcenter-bypass-esx-io-filter-rce (publisher not cited, dated after its last update)]
notes …y outlet; always pivot to the primary advisory it links. Status stays active. | 2026-11-02 intel run (S3): rss_url pinned to https://securityaffairs.com/feed; `?paged=N` pages back ten items per page.

## securityweek — SecurityWeek [standard/active, new, lookback 26 h, rss, rel B]
url https://www.securityweek.com/ · feed https://www.securityweek.com/feed/
probe: new, 9 unseen in-window item(s)
  - 2026-12-16 Recently Patched FortiWeb Vulnerability Comes Under Attack <https://www.securityweek.com/recently-patched-fortiweb-vulnerability-comes-under-attack/> [covered? fortiweb → 2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path (publisher not cited, dated after its last update)]
  - 2026-12-16 Oracle Patches 797 Vulnerabilities With December 2026 CSPU <https://www.securityweek.com/oracle-patches-797-vulnerabilities-with-december-2026-cspu/>
  - 2026-12-16 $1 Billion Funding Round Lifts Cyera Valuation to $20 Billion <https://www.securityweek.com/1-billion-funding-round-lifts-cyera-valuation-to-20-billion/>
  - 2026-12-16 Trend Micro Hacked via NemesIIS Vulnerability <https://www.securityweek.com/trend-micro-hacked-via-nemesiis-vulnerability/>
  - 2026-12-16 Cyberattack Wave Hits US Insurers as MetLife, Athene, Allstate Disclose Incidents <https://www.securityweek.com/cyberattack-wave-hits-us-insurers-as-metlife-athene-allstate-come-forward/>
  - 2026-12-16 Max-Severity SAP NetWeaver Vulnerability Exploited in Attacks <https://www.securityweek.com/max-severity-sap-netweaver-vulnerability-exploited-in-attacks/>
  - 2026-12-16 Governors of Missouri and Virginia Announce Actions Over Cyberattacks on Unemployment Systems <https://www.securityweek.com/governors-of-missouri-and-virginia-announce-actions-over-cyberattacks-on-unemployment-systems/>
  - 2026-12-16 CISA Urges Immediate Patching of OnlyOffice Flaw Exploited as Zero-Day <https://www.securityweek.com/cisa-urges-immediate-patching-of-onlyoffice-flaw-exploited-as-zero-day/> [covered? onlyoffice → 2026-12-16/cve-2026-142119-onlyoffice-workspace-on-mono-unauthenticated (publisher not cited, dated after its last update)]
  - 2026-12-16 Critical VMware vCenter Flaw Exploited in AI-Assisted Attack <https://www.securityweek.com/critical-vmware-vcenter-flaw-exploited-in-ai-assisted-attack/> [covered? vcenter → 2026-11-25/vmsa-2026-0011-vcenter-bypass-esx-io-filter-rce (publisher not cited, dated after its last update)]
notes …d is now rss with that feed; WebFetch stays the fallback for article bodies extract cannot read. | 2026-11-11 run note: the feed is only 10 items deep; a 146 h lookback needs WebFetch of the homepage.

## sentinellabs — SentinelOne / SentinelLabs [standard/active, new, lookback 26 h, rss, rel B]
url https://www.sentinelone.com/labs/ · feed https://www.sentinelone.com/labs/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-16 LABScon26 Replay | Cybermaxxing Models: Why Flexing Offensive Muscles Teaches Us How To Defend In The Age Of AI <https://www.sentinelone.com/labs/labscon26-replay-cybermaxxing-models-why-flexing-offensive-muscles-teaches-us-how-to-defend-in-the-age-of-ai/>
notes …s pinned as rss_url. | 2026-11-04 (intel run 2026-11-04T0256Z): feed https://www.sentinelone.com/labs/feed/ reads directly; `extract` of an article is served through the reader (direct fetch blocked).

## seqrite-labs — Seqrite Labs (Quick Heal Technologies research arm) [standard/active, new, lookback 26 h, rss, rel B]
url https://www.seqrite.com/blog/ · feed https://www.seqrite.com/blog/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-16 What Are the Biggest Security Risks of Generative AI? <https://www.seqrite.com/blog/what-are-the-biggest-security-risks-of-generative-ai/>
notes …29: rss_url pinned to https://www.seqrite.com/blog/feed/ (fetch_method is rss but the feed lived only in the notes, so it never reached the research slice). (2026-09-29 operator-directed setup review)

## socradar — SOCRadar (Threat Research Unit) [standard/active, new, lookback 26 h, bridge, rel C]
url https://socradar.io/blog/ · feed https://socradar.io/feed/
probe: new, 3 unseen in-window item(s)
  - 2026-12-16 NSPM-19 Requirements and Deadlines: 10 Questions Every Federal CISO Should Be Asking <https://socradar.io/blog/nspm-19-federal-ciso-guide/>
  - 2026-12-16 Oktos: An Agentic C2 Framework for Post-Exploitation <https://socradar.io/blog/oktos-agentic-c2-framework/>
  - 2026-12-16 Oracle24Shell (CVE-2026-127507): What You Need to Know <https://socradar.io/blog/oracle24shell-cve-2026-127507/> [covered? CVE-2026-127507 → 2026-12-16/oracle-december-2026-critical-security-patch-update-27-cves (publisher not cited, dated after its last update)]
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## sophos-xops — Sophos X-Ops (incl. former Secureworks CTU) [standard/active, new, lookback 26 h, rss, rel B]
url https://www.sophos.com/en-us/blog · feed https://www.sophos.com/en-us/blog/feed?id=blt6f15f4f7deaf4242
probe: new, 1 unseen in-window item(s)
  - 2026-12-16 Cybersecurity’s Pandemic Moment: The Growing Strain on Incident Response Capacity <https://www.sophos.com/en-us/blog/cybersecurity-s-pandemic-moment-the-growing-strain-on-incident-response-capacity>
notes … | 2026-12-05 (2026-12-05T0355Z-intel) every sophos.com read timed out again (sweep and a re-probe); egress problem recorded 2026-12-02/03, not content death; read the feed with WebFetch; no demotion.

## talos — Cisco Talos [standard/active, new, lookback 26 h, rss, rel B]
url https://blog.talosintelligence.com/ · feed https://blog.talosintelligence.com/rss/
probe: new, 1 unseen in-window item(s)
  - 2026-12-16 Bridging PR and cyber research with Blake Thompson Heuer <https://blog.talosintelligence.com/bridging-pr-and-cyber-research-with-blake-thompson-heuer/>
notes … rather than retrying the same UA.. | 2026-07-05 admiralty audit: B — original Cisco threat-research lab; live. Keep active. | 2026-09-30 intel run: RSS returns 15 dated items on the direct transport.

## team-cymru — Team Cymru S2 Research [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.team-cymru.com/blog · recipe `sitemap https://www.team-cymru.com/sitemap.xml --prefix https://www.team-cymru.com/post/`
probe: new, 1 unseen in-window item(s) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-16 nspm 19 internet facing asset visibility <https://www.team-cymru.com/post/nspm-19-internet-facing-asset-visibility>
notes …: the health check reads it inside the container (health_cmd), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## therecord — The Record (Recorded Future News) [standard/active, new, lookback 26 h, rss, rel B]
url https://therecord.media/ · feed https://therecord.media/feed · recipe `sitemap https://therecord.media/sitemaps/page-1.xml --prefix https://therecord.media/`
probe: new, 10 unseen in-window item(s) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-16 warner senate intelligence ai <https://therecord.media/warner-senate-intelligence-ai>
  - 2026-12-16 cisa researchers warn of ransomware gangs exploiting nemesIIS <https://therecord.media/cisa-researchers-warn-of-ransomware-gangs-exploiting-nemesIIS>
  - 2026-12-16 australia grapples with cyberattacks as pm blames ai <https://therecord.media/australia-grapples-with-cyberattacks-as-pm-blames-ai>
  - 2026-12-16 states sue ai giants to halt development of new models <https://therecord.media/states-sue-ai-giants-to-halt-development-of-new-models>
  - 2026-12-16 omaha and county offices closed cyberattack <https://therecord.media/omaha-and-county-offices-closed-cyberattack>
  - 2026-12-16 czech republic cyberattack babis <https://therecord.media/czech-republic-cyberattack-babis>
  - 2026-12-16 nhs cyberattack scotland ransomware <https://therecord.media/nhs-cyberattack-scotland-ransomware>
  - 2026-12-16 nemesiis autohunt <https://therecord.media/nemesiis-autohunt>
  - 2026-12-16 trend micro nemesiis breach <https://therecord.media/trend-micro-nemesiis-breach>
  - 2026-12-16 hackers target israeli company with military ties iran <https://therecord.media/hackers-target-israeli-company-with-military-ties-iran>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## unit42 — Palo Alto Networks Unit 42 [standard/active, new, lookback 26 h, rss, rel B]
url https://unit42.paloaltonetworks.com/ · feed https://unit42.paloaltonetworks.com/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-16 The Future of OAuth Threats <https://unit42.paloaltonetworks.com/future-of-oauth-threats/>
notes …-12-01: the CyberAv3ngers OT staging analysis (2026-11-30) reads in full with `extract` and is the primary of the published entry 2026-12-01/unit42-cyberav3ngers-tgr-sta-1128-vps-staging-exposed-plcs.

## zimperium-zlabs — Zimperium zLabs [standard/active, new, lookback 26 h, rss, rel B]
url https://zimperium.com/blog · feed https://zimperium.com/blog/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-16 GhostWaves and GHOSTBLADE: How Coruna and DarkSword Evolved into Multi-Chain iOS Delivery Hubs <https://zimperium.com/blog/ghostwaves-and-ghostblade-how-coruna-and-darksword-evolved-into-multi-chain-ios-delivery-hubs> [covered? darksword → 2026-10-28/deadtag-expired-tag-domains-coruna-darksword-iphone-kits (publisher not cited, dated after its last update)]
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## air-security — AIR Security [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.air.security/blog · recipe `sitemap https://www.air.security/sitemap.xml --prefix https://www.air.security/blog-posts/`
probe: new, 1 unseen in-window item(s) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-16 finders keepers <https://www.air.security/blog-posts/finders-keepers>
notes …: the health check reads it inside the container (health_cmd), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## theregister-security-feed — The Register, Security (discovery feed) [standard/active, new, lookback 26 h, rss, rel C]
url https://www.theregister.com/security/ · feed https://www.theregister.com/security/headlines.atom
probe: new, 7 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items theregister-security-feed` lists them)
  - 2026-12-17 Redis recovering after attackers creamed creds, boosted backups <https://www.theregister.com/security/2026/12/17/redis-recovering-after-attackers-creamed-creds-boosted-backups/5317186>
  - 2026-12-16 Critical Fortinet authentication bypass flaw under attack <https://www.theregister.com/security/2026/12/16/critical-fortinet-authentication-bypass-flaw-under-attack/5317115>
  - 2026-12-16 Cybercrooks go shopping for customer data at The Range, Homebase, and Wilko <https://www.theregister.com/security/2026/12/16/cybercrooks-go-shopping-for-customer-data-at-the-range-homebase-and-wilko/5316969>
  - 2026-12-16 Downing Street's 'first' Russian cyberattack claim needs some explaining <https://www.theregister.com/security/2026/12/16/downing-streets-first-russian-cyberattack-claim-needs-some-explaining/5316656>
  - 2026-12-16 Airbus's all-hands bug alarms go off 65 times as AI flaw finding goes into overdrive <https://www.theregister.com/cyber-crime/2026/12/16/airbuss-all-hands-bug-alarms-go-off-65-times-as-ai-flaw-finding-goes-into-overdrive/5316379>
  - 2026-12-16 Security through obscurity is over: All software must now be open source <https://www.theregister.com/security/2026/12/16/security-through-obscurity-is-over-all-software-must-now-be-open-source/5316906>
  - 2026-12-16 Some RIPE Atlas location reports have been off the map for years <https://www.theregister.com/networks/2026/12/16/some-ripe-atlas-location-reports-have-been-off-the-map-for-years/5316927>
notes …s the article body (confirmed on four articles). | 2026-11-24 intel fire (v4.25): `extract` of article pages returns navigation chrome only; read articles with `url <URL>` and strip tags, or WebFetch.

## previdian — Previdian (exploitation intelligence) [standard/active, new, lookback 26 h, bridge, rel C]
url https://previdian.com/CVE-2026-21589 · recipe `sitemap https://previdian.com/ --prefix https://previdian.com/CVE-`
probe: new, 3 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  CVE-2026-131524 Cisco Cisco Secure Firewall Adaptive Security Appliance (ASA) Software, Cisco Secure Firewall Threat Defense (FTD) Software · CISA 2026-12-16 Recorded 2 hours before CISA KEV <https://previdian.com/CVE-2026-131524>
  -  CVE-2026-142383 Fortinet FortiWeb · CISA 2026-12-16 Recorded 1 hour before CISA KEV <https://previdian.com/CVE-2026-142383> [covered? CVE-2026-142383 → 2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path (publisher not cited)]
  -  View CVE-2026-141110 <https://previdian.com/CVE-2026-141110> [covered? CVE-2026-141110 → 2026-12-12/netscaler-adc-and-gateway-bulletin-ctx697390-four-critical (publisher not cited)]
notes …(platform review, v4.96): health_cmd set so the planner probes this record mechanically, tested live: the homepage's recent per-CVE pages read as an undated sitemap (its sitemap-kevs.xml answers 403).

## stepsecurity-blog — StepSecurity [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.stepsecurity.io/blog · feed https://www.stepsecurity.io/blog/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-16 Redis CI Compromise: Secret-Dumping Workflows Pushed From Two Engineer Accounts <https://www.stepsecurity.io/blog/redis-ci-account-compromise-timeline>
notes …st 2026-10-28); use it instead of the dateless Webflow listing. | 2026-11-23 run (2026-11-23T0355Z-intel): feed pubDates are batch timestamps; judge an item date from the extracted page, not the feed.

## report-uri-blog — Report URI blog (Scott Helme) [standard/candidate, new, lookback 26 h, rss, rel B]
url https://blog.report-uri.com/ · feed https://blog.report-uri.com/rss/
probe: new, 1 unseen in-window item(s)
  - 2026-12-16 Magecart Hits the Fortune 100: Lowe's Infected With a Payment Card Skimmer <https://blog.report-uri.com/magecart-hits-the-fortune-100-lowes-infected-with-a-payment-card-skimmer/>
notes … `extract` reads most posts but returns raw HTML on some (read the gh-content section block). Contributed 3 in-lookback items (DarkSword expired-domain chain, fake-Stripe Magecart, Fileside ClickFix).

## blick-ch — Blick [standard/active, new, lookback 26 h, rss, rel C]
url https://www.blick.ch/wirtschaft/ · feed https://www.blick.ch/schweiz/rss.xml
probe: new, 22 unseen in-window item(s) · the 1 with a security word in the title lead, newest first within each group
  - 2026-12-16 Fieser Hackerangriff auf Zürcher Luxushotel <https://www.blick.ch/schweiz/zuerich/hackerangriff-auf-dolder-grand-gaestedaten-gestohlen/b63829t>
  - 2026-12-16 Tram erfasst Volvo in Zürich <https://www.blick.ch/schweiz/zuerich/zuerich-altstetten-tram-der-linie-2-kollidiert-mit-volvo/p1j0fgm>
  - 2026-12-16 Fahrerin (51) kracht mit über zwei Promille in Strassenlampe <https://www.blick.ch/schweiz/mittelland/aargau/eggenwil-ag-mit-ueber-zwei-promille-gegen-strassenlampe-gekracht/c778rkb>
  - 2026-12-16 Denner-Filiale in Rheinfelden muss trotz Nachfrage schliessen <https://www.blick.ch/schweiz/mittelland/aargau/denner-filiale-in-rheinfelden-ag-schliesst-ende-januar/kn6vmgf>
  - … 18 more: `python3 tools/plan_sweep.py <run-id> --items blick-ch`
notes …l returned the ten newest items with pubDate and link verbatim, so read the feed through WebFetch while the container is refused. Switch fetch_method to webfetch only if the 403 persists across fires.

## specterops — SpecterOps [standard/active, new, lookback 26 h, rss, rel B]
url https://specterops.io/blog/ · feed https://specterops.io/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-16 10 Years, 10 Voices: Checkymander on a Decade of BloodHound <https://specterops.io/blog/2026/12/16/10-years-10-voices-checkymander-on-a-decade-of-bloodhound/>
notes …lary; it published a same-day analysis of the ConnectWise SkyKick Microsoft 365 incident (2026-10-17). Working feed https://specterops.io/feed/. Candidate: promote to active after 3 contributing runs.

## opensourcemalware — OpenSourceMalware [standard/active, new, lookback 26 h, rss, rel B]
url https://opensourcemalware.com/blog · feed https://opensourcemalware.com/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-17 Don't Let Attacker PRs Run Your GitHub Workflows <https://opensourcemalware.com/blog/attacker-prs-github-workflows>
notes …tHub data (the OVHcloud CLI release-asset replacement of 2026-10-19 rests on its analysis); feed https://opensourcemalware.com/rss.xml verified. Candidate: promote to active after 3 contributing runs.

## nau-ch — nau.ch (Keystone-SDA relay, carries cantonal communiqués verbatim) [standard/active, new, lookback 26 h, bridge, rel C]
url https://www.nau.ch/ · recipe `sitemap https://www.nau.ch/news/digital --prefix https://www.nau.ch/news/digital/`
probe: new, 2 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  Microsoft-Lücke – KI macht Cyberangriffe schneller <https://www.nau.ch/news/digital/microsoft-lucke-ki-macht-cyberangriffe-immer-schneller-67215975>
  -  Android 18 – Google schaltet neue Funktionen frei <https://www.nau.ch/news/digital/android-18-google-schaltet-neue-funktionen-frei-67215922>
notes …ine carries a security word. | 2026-12-12 (2026-12-12T0356Z-intel): promoted candidate to active, cited by published entries from 3 distinct runs (latest 2026-12-12T0356Z-intel; sources.promotion_due)

## semperis-research — Semperis (research blog) [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.semperis.com/blog/ · recipe `sitemap https://www.semperis.com/post-sitemap.xml --prefix https://www.semperis.com/blog/`
probe: new, 1 unseen in-window item(s) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-16 semperis and tenable connect critical identity risk data to security exposure management <https://www.semperis.com/blog/semperis-and-tenable-connect-critical-identity-risk-data-to-security-exposure-management/>
notes …h post with `extract`. | 2026-12-02 (platform review, v4.40): health_cmd is a sitemap scoped to the publication path, so plan_sweep probes this feedless source and source_health reads the same listing

## gitguardian — GitGuardian (blog) [standard/candidate, new, lookback 26 h, rss, rel B]
url https://blog.gitguardian.com/ · feed https://blog.gitguardian.com/rss/
probe: new, 2 unseen in-window item(s)
  - 2026-12-16 Vibe Coding Governance: How to Secure Vibe Coding in Your Organization <https://blog.gitguardian.com/vibe-coding-governance/>
  - 2026-12-16 Your CI Is Scanning the Internet: Inside the Shellpanel Campaign <https://blog.gitguardian.com/shellpanel-github-ci-internet-scanner/>
notes …covered the publisher). Feed `feed https://blog.gitguardian.com/rss/` reads directly with dated items; most posts are product content, so judge each item. Candidate: promote after 3 contributing runs.

## apiiro-research — Apiiro (application security research blog) [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://apiiro.com/blog/ · recipe `sitemap https://apiiro.com/functions/sitemap?section=blog`
probe: new, 1 unseen in-window item(s) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-16 getting coding agents to plant backdoors at scale <https://apiiro.com/blog/getting-coding-agents-to-plant-backdoors-at-scale>
notes …ecret exposure (the Claude Code settings.local.json study of 2026-11-05); reads with `extract`; no feed found. | 2026-12-03 (platform review): the probe reads the blog section sitemap (lastmod dated).

## arctic-wolf-labs — Arctic Wolf Labs (adversary research blog and wolf-tools pack_alerts on GitHub) [standard/active, new, lookback 26 h, rss, rel B]
url https://arcticwolf.com/resources/blog/ · feed https://arcticwolf.com/resources/blog/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-16 2026 Wrapped: Security Lessons for MSPs <https://arcticwolf.com/resources/blog/2026-wrapped-security-lessons-for-msps/>
notes …ts are product marketing and pack_alerts alerts appear only on GitHub, so judge each item. | 2026-11-16 (intel): promoted to active: the digest counts published entries from 5 distinct runs citing it.

## aws-security-blog — Amazon Threat Intelligence (AWS Security Blog) [standard/active, new, lookback 26 h, rss, rel B]
url https://aws.amazon.com/blogs/security/ · feed https://aws.amazon.com/blogs/security/feed/
probe: new, 2 unseen in-window item(s)
  - 2026-12-17 What to do when you suspect a security event in your AWS account <https://aws.amazon.com/blogs/security/what-to-do-when-you-suspect-a-security-event-in-your-aws-account/>
  - 2026-12-17 Accelerating PQC migration on AWS <https://aws.amazon.com/blogs/security/accelerating-pqc-migration-on-aws/>
notes …11-17. Added as a candidate; promote after three contributing runs. | 2026-11-24 intel fire (v4.25): promoted candidate to active: cited by 3 or more distinct runs (state digest sources.promotion_due)

## unit42-timely-threat-intel — Palo Alto Networks Unit 42 timely threat intel (GitHub) [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel · feed https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commits/main.atom
probe: new, 8 unseen in-window item(s)
  - 2026-12-17 Update 2026-11-20-RRM-packages-disguised-as-PDF-reader-software.txt <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/440f62c7791cb5c5ba1ce10bb3a4ccfbbe316ac1>
  - 2026-12-17 Update 2026-11-20-RRM-packages-disguised-as-PDF-reader-software.txt <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/c890db3511b1baad07bed232a029c4a3b7d64e56>
  - 2026-12-17 Update 2026-11-20-RRM-packages-disguised-as-PDF-reader-software.txt <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/96639fa61ffaf7b4d80c8da36813710bb9bbf355>
  - 2026-12-16 Update 2026-12-16-Wallet-Vulnerability-Fix-Themed-Phishing.txt <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/3623c94947945f72e9559a7f68b6356cd93b2314>
  - 2026-12-16 Update 2026-12-16-Wallet-Vulnerability-Fix-Themed-Phishing.txt <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/0a1ad16d518b05135c91a1fde62d9abd73112bd1>
  - 2026-12-16 Add files via upload <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/d47531f54b10533ae918efba1bdba7081cac3c96>
  - 2026-12-16 Update 2026-12-16-AutoHotkey-Polling-Backdoor.txt <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/1b7a4d7a9bc401f79827c240b8022cf33746dff9>
  - 2026-12-16 Add files via upload <https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/commit/000d2e4564a7487377c992296a053de46616395c>
notes …55Z-intel). Promotion now counts only the source's own account, raw.githubusercontent.com included (content_model.cites_source), so one more contributing run promotes it. Candidates stay in the sweep.

## reversinglabs-blog — ReversingLabs (RL Blog, threat research) [standard/candidate, new, lookback 26 h, rss, rel B]
url https://www.reversinglabs.com/blog · feed https://www.reversinglabs.com/blog/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-16 NVIDIA OpenShell allows the host. Who checks the file your AI agent downloads? <https://www.reversinglabs.com/blog/nvidia-openshell-allows-the-host-who-checks-the-file-your-ai-agent-downloads>
notes …a candidate: original malware and supply-chain research with detection guidance (the Turla Cereal follow-up); `feed https://www.reversinglabs.com/blog/rss.xml` returned dated items on 2026-11-20 (S3).

## threatdown-blog — ThreatDown (Malwarebytes managed detection and response blog) [standard/candidate, new, lookback 26 h, rss, rel B]
url https://www.threatdown.com/blog/ · feed https://www.threatdown.com/blog/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-16 Rawmind: the criminal AI built to retry when a model says no <https://www.threatdown.com/blog/rawmind/>
notes …ps://www.threatdown.com/blog/feed/ parses on the direct transport with dated items and `extract` reads the article bodies with no reader credit. Candidate: promote to active after 3 contributing runs.

## plc2shell-limes — Limes Security GmbH (plc2shell.com) [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://plc2shell.com/en/plc2shell-vulnerability/ · recipe `sitemap https://plc2shell.com/sitemap.xml`
probe: new, 2 unseen in-window item(s), 3 already cited — 9 pages carry the lastmod 2026-12-16, a site-wide re-save rather than 9 new posts (7 listed by an earlier fire's probe and left out): take each post's date from the listing page before triaging (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-16 detect <https://plc2shell.com/en/plc2shell-vulnerability/detect/>
  - 2026-12-16 detect <https://plc2shell.com/de/plc2shell-vulnerability/detect/>
notes …rgets. | 2026-12-07 (platform review, v4.96): health_cmd set so the planner probes this record mechanically, tested live: the sitemap lists its 8 pages with lastmod (the changelog and vendor tracker).

## trellix — Trellix Blogs [standard/active, rotation, lookback 49 h, bridge, rel B]
url https://www.trellix.com/blogs/
notes …th sweep filed a needs-content-fix repair order for a known wall. WebFetch reads outside the container, the health check now reports the record as webfetch-only, and extract stays worth a try first. | 2026-12-14 2026-12-14 (S3): extract of the blogs listing reads it (dates_in_text lists the newest post, 2026-12-08) while WebFetch now returns 403, so extract first; the webfetch-only mark was stale.

## eaton-works — Eaton Works (eaton-works.com) [standard/candidate, rotation, lookback 26 h, bridge, rel B]
url https://eaton-works.com
notes …Added 2026-12-12T0356Z-intel: primary for the God Mode at the Border immigration-systems disclosure. The homepage extract lists posts without hrefs; `fetch_source.py url --grep '<slug>' https://eaton-works.com/` returns the post path.

## f6-press-releases — F6 press releases (Russian incident-response vendor) [standard/candidate, rotation, lookback 26 h, bridge, rel B]
url https://www.f6.ru/media-center/press-releases/
notes …2026-11-21 added as a candidate: Original incident-response report of the first exploitation of Cisco Expressway CVE-2026-76466 (2026-11-18) with a log marker and stop-gap, which S1 and S3 both reached only through relays until `extract` read it. Russian; translate. | 2026-12-06 `extract https://www.f6.ru/media-center/press-releases/` (jina) lists Russian-dated releases inline.

## kaspersky-securelist — Kaspersky Securelist (GReAT) [standard/active, rotation, lookback 26 h, rss, rel B]
url https://securelist.com/ · feed https://securelist.com/feed/
probe: failed — feed unreadable via both transports: direct=(Connection reset by peer); jina=(reader proxy failed: key …mBLzW1: balance exhausted (HTTP 402); anonymous free tier: HTTP 422 — generate a )
  the host refuses or stalls this container: read the listing with `fetch_source.py extract <url>` once, and where that fails too, with `WebFetch` (the reader outside the container, outbound-links template)
notes …15: 2026-11-15: per-post `extract` reset the connection; the feed https://securelist.com/feed/ and `url https://securelist.com/` work, a single post needed WebFetch. | 2026-11-23 run (2026-11-23T0355Z-intel): surfaced Operation ShadowCloud (GitDoor, GraphDoor; published as an entry) from the 168 h lookback; the AuditTeam/OpsAgent post of 2026-11-18 was read and dropped as outside the constituency.

## kela-cyber — KELA Cybercrime Threat Intelligence [standard/active, rotation, lookback 26 h, bridge, rel B]
url https://www.kelacyber.com/blog/ · recipe `extract https://www.kelacyber.com/blog/`
notes …ummariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled. | 2026-12-12 2026-12-12 intel run: the sitemap health_cmd now answers HTTP 404 (the academy sitemap path was removed); health_cmd is now the extract of the dated blog listing https://www.kelacyber.com/blog/, which reads with trafilatura-direct and lists each post with its date.

## mozilla-ca-compliance-bugzilla — Mozilla CA Certificate Compliance (Bugzilla) [standard/candidate, rotation, lookback 26 h, bridge, rel A]
url https://bugzilla.mozilla.org/rest/bug?product=CA%20Program&component=CA%20Certificate%20Compliance&order=changeddate%20DESC&limit=10&include_fields=id,summary,last_change_time,status
notes …A incident titles) with no security vocabulary the health check recognises; the recipe itself reads (it fed the eMudhra update). Not a dead source. | 2026-11-13 (2026-11-13T0256Z-intel): content_scope general-news: the REST rows are CA incident titles (PKI vocabulary, not the generic security terms the relevance floor counts); the recipe reads dated rows, relevance is judged by the research sweep.

## nethemba — Nethemba [standard/candidate, rotation, lookback 26 h, bridge, rel B]
url https://nethemba.com · feed https://nethemba.com/feed/
probe: failed — feed unreadable via both transports: direct=(Connection reset by peer); jina=(reader proxy failed: key …mBLzW1: balance exhausted (HTTP 402); anonymous free tier: HTTP 422 — generate a ne)
  the host refuses or stalls this container: read the listing with `fetch_source.py extract <url>` once, and where that fails too, with `WebFetch` (the reader outside the container, outbound-links template)
notes …d with extract, no feed checked. Candidate: promote to active after 3 contributing runs. | 2026-12-02 2026-12-02 (platform review, v4.40): rss_url set from feed autodiscovery, so the probe reads this record every fire instead of waiting for rotation (10 dated items, newest 2026-10-19). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## nict-cynex-lettice — NICT CYNEX (LETTICE threat-intelligence analysis team) [standard/candidate, rotation, lookback 26 h, bridge, rel A]
url https://cynex.nict.go.jp/library/
notes …(2026-11-01T1312Z-audit): G3 recipe: `extract` and WebFetch return a JS shell; only `jina https://cynex.nict.go.jp/library/` returns the dated item list, so this source spends reader credit. | 2026-11-16 (intel): `python3 tools/fetch_source.py url https://cynex.nict.go.jp/js/data/library-results.json --direct` returns the full dated item list without reader credit; newest item then was 2026-10-13.

## spycloud-labs — SpyCloud Labs (spycloud.com blog) [standard/candidate, rotation, lookback 26 h, bridge, rel B]
url https://spycloud.com/blog/
notes …sis of exposed ARTEX operator servers (the only technical record of the US Agriculture Department intrusion chain). No feed: the listing page reads with extract (about 67 kB, items without dates), so drill each post and take its date from the post. Fits infostealer, stolen-token and AI-driven intrusion research. | 2026-12-10 fetch_method bridge: read with fetch_source.py extract on the listing URL

## striga-research — Striga research blog (striga.ai) [standard/candidate, rotation, lookback 26 h, bridge, rel B]
url https://www.striga.ai/research
notes …Added 2026-12-12T0356Z-intel: primary for the Apache httpd h2oodwink write-up (CVE-2026-137827) with a full exploit chain and timeline; reads with extract.

## Active-threat press watch (run by the planner: Google News US edition, en, the window only)
English headlines naming the actors, campaigns, malware and tools the window's threat, incident and research entries carry most (searched: Akira, Shahid Kaveh, CyberAv3ngers, PLUME CASTLE, FLASHHILL, COLDSTART, ARTEX, Cairn, Ven0m, Booba). Each is a candidate development on a covered story: drill a line only for what its entry lacks (a new victim or victim class, a new vector, CVE or capability, an authority statement or attribution), claim it first and pivot to the primary (the authority, the lab, the victim). A line that names a government or critical-infrastructure victim gets a ledger note with its disposition.
45 article(s) an earlier fire's agents already saw are left out.
2026-12-17 03:02Z | OrcaRouter | orcarouter.ai | Artex-Killa: Thinkst's trap that stops an ARTEX agent
2026-12-16 19:50Z | EIN News | einnews.com | Akira ransomware group disrupted, DOJ says
2026-12-16 18:23Z | Security Boulevard | securityboulevard.com | International Operation Disrupts Akira Ransomware Group
2026-12-16 16:48Z | CyberScoop | cyberscoop.com | Com-linked extortion group shows signs of using ARTEX → https://cyberscoop.com/unit-42-com-extortion-group-inception-artex-ai-framework/
2026-12-16 16:33Z | Security Boulevard | securityboulevard.com | How ARTEX Got Into South Korea’s Banks Through Side Doors
2026-12-16 16:00Z | Bit2Me News | news.bit2me.com | Akira ransomware: US seizes 3 million USDT → https://news.bit2me.com/eeuu-desmantela-akira-confisca-usdt/
2026-12-16 13:46Z | Bitsight | bitsight.com | ARTEX and the 3-Hour Break-In
2026-12-16 13:27Z | Argaam | argaam.com | ARTEX expects power tariff hike to raise revenue cost by 0.87% → https://www.argaam.com/en/article/articledetail/id/1961566
2026-12-16 13:23Z | Information Age | ACS | ia.acs.org.au | ARTEX has changed cybersecurity forever – but what is it?
2026-12-16 13:12Z | Howl.Link | t.co | Ask Artex to shut itself down – Thinkst Thoughts
2026-12-16 11:33Z | eSecurity Planet | esecurityplanet.com | Akira Ransomware Disrupted: How IT Can Act on FBI Warnings → https://www.esecurityplanet.com/ransomware/news-akira-ransomware-fbi-warning/
2026-12-16 09:12Z | AI Weekly | aiweekly.co | ARTEX and forks turn legacy tech debt into mass breaches → https://aiweekly.co/alerts/artex-and-forks-turn-legacy-tech-debt-into-mass-breaches
2026-12-16 05:10Z | Escudo Digital | escudodigital.com | Police launch crackdown on Akira, the ransomware gang behind more than 12,000 attacks since 2023 → https://www.escudodigital.com/en/cybersecurity/police-launch-crackdown-on-akira-the-ransomware-gang-behind-more-than-12000-attacks-since-2023.html
2026-12-16 05:05Z | SOCRadar | socradar.io | Booba Project Ransomware Group: Victims, Leak Site, TTPs & IOCs

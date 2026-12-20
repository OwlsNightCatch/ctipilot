# review entries/2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net.md against ccc202add47dabdf239dd37ccb8f46ecef5bba49 for 2026-12-20T1406Z-audit: current state and every change whole; collapsed: sources 52/54, evidence 14/16, updates 10/11, sections 9/11 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-142748 (NemesIIS), Microsoft .NET Framework ASP.NET: unauthenticated code injection on IIS exploited within a day of the fix (CVSS 9.8)"
    5  headline: "NemesIIS: one unauthenticated request runs code on IIS with ASP.NET on .NET Framework; exploited, ransomware seen"
    6  summary: >
    7    CVE-2026-142748 (NemesIIS, CVSS 9.8) lets an unauthenticated attacker run code on any IIS host that serves classic ASP.NET on .NET Framework, which includes Exchange OWA, SharePoint and RD Web Access; Microsoft fixed it on 2026-12-08 and exploitation was reported from 2026-12-09, CISA's KEV catalogue flags known ransomware campaign use, and Unit 42 reports ransomware deployed to an Exchange server through the flaw.
    8    Patch and restart, then rotate machine keys, auto-generated ones included, and secrets on any host exposed since 2026-12-08 that cannot be shown clean, because the observed post-exploitation hunts for them.
    9  discovered_at: "2026-12-10T04:42:10Z"
   10  updated_at: "2026-12-20T15:28:34Z"
   11  event_date: "2026-12-08"
   12  run_id: 2026-12-10T0355Z-intel
   13  priority: critical
   14  immediate_action:
   15    title: "Patch and restart every IIS host with ASP.NET on .NET Framework, then rotate its secrets"
   16    action: >
   17      NemesIIS (CVE-2026-142748) is exploited against IIS hosts running ASP.NET on .NET Framework, within a day of Microsoft's 2026-12-08 fix; one unauthenticated request runs code, and Huntress sees the commands search for machine keys, connection strings and credentials.
   18      Install the December .NET Framework update (4.8 at 4.8.4813.0 or later, 4.8.1 at 4.8.9366.0 or later) and restart the server today, internet-facing hosts first (Exchange OWA, SharePoint, RD Web Access, WSUS), and on any host that was unpatched and reachable since 2026-12-08 and cannot be shown clean rotate the machine keys and the secrets the application pool can read.
   19  tags: [vulnerabilities, rce, pre-auth, zero-click, actively-exploited, cisa-kev, patch-available, ransomware]
   20  regions: [global, switzerland]
   21  sectors: [technology, public-sector]
   22  entities: ["product:microsoft-iis", "product:microsoft-net-framework", "product:microsoft-windows-server-http-sys-iis", "tool:artex", "malware:sorry-ransomware", "malware:weaxor", "product:siemens-desigo-cc", "malware:winwatchdog", "product:siemens-sentron-powermanager", "malware:nemesiis-autohunt", "actor:evasive-panda", "actor:rubyserpent"]
   23  techniques: [T1190, T1059.001, T1059.003, T1552.001, T1552.004, T1552.005, T1505.003, T1068, T1496.001, T1053.005, T1047, T1486, T1620, T1127.001, T1685, T1574.001, T1136.001, T1222.001, T1595.001, T1105]
   24  affected_products: ["Microsoft .NET Framework", "Microsoft IIS", "Microsoft Windows Server (HTTP.sys/IIS)", "Siemens Desigo CC", "Siemens SENTRON Powermanager", "Siemens SIMATIC WinCC", "Siemens SiPass", "Siemens Siveillance Video", "Mitel MiVoice Connect"]
   25  cves:
   26    - id: CVE-2026-142748
   27      cvss: "9.8"
   28      epss: null
   29      type: rce
   30      vector: zero-click
   31      auth: pre-auth
   32      status: [exploited, cisa-kev, patch-available]
   33      affected: ".NET Framework 3.5, 4.6.2, 4.7, 4.7.1, 4.7.2, 4.8 and 4.8.1 where the vulnerable ASP.NET functionality is used; .NET 5 and later and .NET Core are not affected"
   34      fixed: "December 2026 .NET Framework security update, for example 4.8 at 4.8.4813.0 and 4.8.1 at 4.8.9366.0; no fix listed for Windows Server 2012 and 2012 R2"
   35    - id: CVE-2026-145705
   36      cvss: "7.5"
   37      epss: null
   38      type: info-disclosure
   39      vector: zero-click
   40      auth: pre-auth
   41      status: [exploited, cisa-kev, patch-available, poc-public]
   42      affected: "Windows 10 1809, 21H2 and 22H2, Windows 11 24H2 to 26H2, Windows Server 2019, 2022 and 2025 with HTTP/2 or HTTP/3 enabled in HTTP.sys"
   43      fixed: "December 2026 Windows security update"
   44  sources:
        … 39 sources record(s) unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, lines 45-200
  201    - url: "https://www.trendmicro.com/ja_jp/about/announce/announces-20261215-01.html"
  202      publisher: "Trend Micro Japan (partner-portal notice)"
  203      date: "2026-12-15"
  204      role: corroborating
        … 13 sources record(s) unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, lines 205-256
  257    - url: "https://asec.ahnlab.com/en/97175/"
  258      publisher: "AhnLab ASEC"
  259      date: "2026-12-16"
  260      role: corroborating
  261  closed_sources: []
  262  evidence:
        … 6 evidence record(s) unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, lines 263-280
  281    - quote: "We observed an attacker exploiting CVE-2026-142748 to deploy ransomware to a vulnerable Exchange server."
  282      publisher: "Palo Alto Networks Unit 42"
  283      source_url: "https://unit42.paloaltonetworks.com/nemesiis-cve-2026-142748/"
        … 7 evidence record(s) unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, lines 284-304
  305    - quote: "Trend Micro: one of the affected IIS servers leaked information, which affected some partners who had registered on the partner portal. (translated from Japanese)"
  306      original: "しかし、影響を受けたIISサーバのうち1台から情報が漏洩し、パートナーポータルへご登録いただいていた一部のパートナー様に影響が及びました。"
  307      publisher: "Trend Micro Japan (partner-portal notice)"
  308      source_url: "https://www.trendmicro.com/ja_jp/about/announce/announces-20261215-01.html"
        … 1 evidence record(s) unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, lines 309-311
  312  verification: multi-source
  313  sourcing_note: "Microsoft owns the CVE record and fix and lists the flaw as exploited, as do NCSC-UK, CISA's catalogue and VulnCheck and Huntress telemetry; completed ransomware encryption rests on Unit 42's, Huntress's and Sophos's telemetry, and the SOCRadar, Hudson Rock, Infrawatch and Previdian counts come from attacker-held files or honeypot sensors, not victim confirmation. Etherscan's incident rests on its own status page, posted 2026-12-14 at 06:17 UTC."
  314  confidence: high
  315  references: []
  316  deep_dive: false
  317  deep_dive_category: null
  318  org_triage: null
  319  classification:
  320    reliability: A
  321    credibility: 1
  322  watchlist_hit: false
  323  actions:
  324    - "Install the December 2026 .NET Framework update and restart every Windows server that runs ASP.NET on .NET Framework, internet-facing IIS first (Exchange OWA, SharePoint, RD Web Access, WSUS), because the vulnerable components stay in memory until the restart."
  325    - "On each such host that was unpatched and reachable since 2026-12-08 and cannot be shown clean, rotate the ASP.NET machine keys, auto-generated ones included, and the connection-string and application secrets the application pool can read, then invalidate existing authentication sessions."
  326  updates:
  327  … 2026-12-11T04:38:24Z update: CISA's KEV catalogue now flags CVE-2026-142748 for known ransomware campaign use without saying what the flag rests on; the reports cited here are Bitdefender's attempted Mallox deployments, with no completed encryption reported by Bitdefender, and Huntress' domain-controller observation. In an Elastic lab test a cookie forged with a stolen machine key stayed accepted after the vulnerable entry path was disabled and failed only after key rotation, and CISA and Siemens say to rotate keys. Microsoft's record now lists the flaw as exploited, Elastic counts about 280 servers with exploitation activity among 630 reviewed, Siemens and Xerox report supplier impact, and Neuchâtel says its analyses during the outage found no compromise before it restored its sites.
  340  … 2026-12-12T04:32:43Z update: Microsoft says its analysts directly observed the agentic framework ARTEX in many NemesIIS attacks and publishes a host hunt and stopgaps for servers that cannot be patched yet, and Huntress counts at least 3,374 impacted servers as of 2026-12-11 22:31 UTC, dating the first exploitation it observed to 2026-12-08. Hudson Rock describes an exposed operator workspace listing 91 hostnames, 90 of them .gov; Previdian's honeypots log exploitation attempts and a public proof of concept exists for the separate IIS2Bleed flaw; Citrix says NetScaler ADC, Gateway and Console are not impacted and tells Virtual Apps and Desktops customers to apply the .NET Framework update; and the canton of Neuchâtel announced a second precautionary shutdown of its internet-facing services on 2026-12-11.
  353  … 2026-12-13T04:21:47Z update: Unit 42 reports ransomware delivered to an Exchange server through CVE-2026-142748 in a single exploit request, and Sophos reports Weaxor ransomware samples on 22 servers and says to replace auto-generated ASP.NET machine keys and invalidate sessions as well. SOCRadar and Hudson Rock describe a second operator's loaders and webshell-revival loop across hundreds of hosts, and watchTowr counts over 500 exploitation attempts in the first 24 hours.
  363  … 2026-12-13T15:22:34Z update: Infrawatch counts working web shells on 81 US government servers planted in under 13 hours, 45 of the 65 bodies are cities, counties and towns; Acronis sees at least eight operations using the exploit, including an EDR killer whose second stage runs only where the IIS application pool has administrator rights. Siemens says the fixes apply to Desigo CC V8 to V10, and Huntress has seen ransomware deployed on Windows Server 2012 R2 hosts.
  373  … 2026-12-14T04:23:30Z update: Unit 42 added to its brief on 2026-12-13 that an attacker on its honeypot broke the exploit path so every later attempt got HTTP 404 while the server stayed unpatched, so a host that stops answering NemesIIS probes is not necessarily patched, and that a miner persists through an ASP.NET start-up list. Sophos MDR reports ransomware 22 hours after the first exploit request, exploitation continuing where the December update was installed but not restarted or a December package was missing, and an encryptor run inside MSBuild.exe.
  384  … 2026-12-15T04:37:10Z update: Etherscan says a review after the NemesIIS and IIS2Bleed disclosures found exploitation on some of its servers, and Siemens added SENTRON Powermanager V8 to V10 to its affected products in SSA-774070 V1.2 on 2026-12-14.
  392  … 2026-12-16T04:48:28Z update: ESET describes a self-spreading worm that scans random /16 blocks of a chosen country on ports 80 and 443 and exploits the flaw on IIS servers; Censys adds that a 404 does not show a server is patched and ReversingLabs gives request markers for IIS logs; Trend Micro confirms a partner-portal data leak from one server compromised through the flaw.
  401  … 2026-12-17T04:36:45Z update: Microsoft revised its record for the separate IIS2Bleed flaw, HTTP.sys CVE-2026-145705, on 2026-12-16 to say it has reliable evidence of exploitation, and CISA added it to its Known Exploited Vulnerabilities catalogue the same day; Microsoft's 15 December update to its NemesIIS post adds the Autohunt worm's persistence and spread steps and the hunting signals for them.
  410  … 2026-12-18T04:39:28Z update: Luxembourg's Cyber Risk Evaluation Cell confirms a NemesIIS intrusion that moved from an internet-facing government server into the government network, ESET reports mass exploitation attempts, scanning from as early as four days before disclosure and at least three China-aligned groups, and Siemens (SSA-135195) and Mitel (MISA-2026-0016) list further affected industrial and telephony products.
  420  … 2026-12-19T04:51:55Z update: ReversingLabs's analysis of 24,657 compiled exploit DLLs shows attacks on other dormant WinSxS pages and adds on-disk and logging checks; Sophos MDR describes a hands-on intruder who hid behind opportunistic NemesIIS exploitation on the same IIS servers; and three Cambridgeshire councils and Omaha and Douglas County report outages with a public NemesIIS link, suspected for the councils.
  429    - at: "2026-12-20T15:28:34Z"
  430      run_id: 2026-12-20T1406Z-audit
  431      type: update
  432      summary: >
  433        AhnLab ASEC published the flaw's root cause and says a compromised server's compilation cache must
  434        be deleted after patching, since the injected code runs again after a restart; Huntress's count rose
  435        to at least 3,722 servers by 2026-12-15 with machine-key theft attempts on Exchange; Etherscan dated
  436        the access to 9 to 11 December; Siemens's list adds SiPass and Siveillance Video; Trend Micro's
  437        revised notice addresses partner-portal registrants.
  438      fields: [affected_products, body, evidence, sources]
  439  migrated_from: null
  440  ---
  441  
  442  Microsoft fixed CVE-2026-142748, a code injection in the ASP.NET runtime-compilation pipeline of .NET Framework, on 2026-12-08: an unauthenticated attacker sends a crafted request to an ASP.NET application that allows runtime compilation, and the code runs with the permissions of the web application; .NET 5 and later and .NET Core are not affected ([Microsoft MSRC, 2026-12-08](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-142748)). CERT-EU says the chain uses `.aspx` files present on every standard Windows installation, so a server needs no custom ASP.NET site ([CERT-EU, 2026-12-09](https://cert.europa.eu/publications/security-advisories/2026-024)).
  443  
  444  NCSC-UK is aware of active exploitation ([NCSC-UK, 2026-12-09](https://www.ncsc.gov.uk/news/active-exploitation-of-vulnerability-affecting-microsoft-net-framework-aspnet)), CISA added the flaw to its catalogue on 2026-12-09 ([CISA, 2026-12-09](https://www.cisa.gov/news-events/alerts/2026/12/09/cisa-adds-six-known-exploited-vulnerabilities-catalog)). As of 2026-12-11 22:31 UTC Huntress counts at least 3,374 impacted servers, and on nearly a third attackers went beyond the initial exploit ([Huntress, 2026-12-09](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet)). The commands Huntress studied searched for ASP.NET machine keys, connection strings, credentials and API secrets ([Huntress, 2026-12-09](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet)).
  445  
  446  The fix needs a restart after the .NET Framework update: watchTowr lists 4.8 fixed at 4.8.4813.0 and 4.8.1 at 4.8.9366.0 ([watchTowr, 2026-12-08](https://watchtowr.com/intelligence/nemesiis-microsoft-iis-remote-code-execution-cve-2026-142748/)), and Huntress says vulnerable components stay in memory until restart ([Huntress, 2026-12-09](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet)). CERT-EU lists no fix for Windows Server 2012 and 2012 R2 and recommends isolating or decommissioning those IIS servers ([CERT-EU, 2026-12-09](https://cert.europa.eu/publications/security-advisories/2026-024)).
  447  
  448  **Exposure:** every IIS host serving classic ASP.NET on .NET Framework 3.5 or 4.6.2 to 4.8.1 is in scope: CERT-EU names Exchange Server and SharePoint Server ([CERT-EU, 2026-12-09](https://cert.europa.eu/publications/security-advisories/2026-024)), and Huntress relays reports naming Outlook on the web, RD Web Access and WSUS ([Huntress, 2026-12-09](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet)). Huntress and watchTowr report that exploitation is believed to need legacy path handling, on in a default web.config and for applications targeting a framework older than 4.6.2 ([Huntress, 2026-12-09](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); [watchTowr, 2026-12-08](https://watchtowr.com/intelligence/nemesiis-microsoft-iis-remote-code-execution-cve-2026-142748/)). The canton of Neuchâtel took its internet-exposed services offline on 2026-12-09 as a precaution after alerts of critical web-publishing server flaws ([Canton of Neuchâtel, 2026-12-09](https://www.ne.ch/communiques-de-presse/vulnerabilite-majeure-sur-les-serveurs-de-publication-web-le-canton-de-neuchatel-prend-des-mesures-preventives)).
  449  
  450  **Detection:** process lineage first: the IIS worker process (`w3wp.exe`) starting the Visual Basic compiler twice per compile, or starting `cmd.exe` with output redirected to a temp file, then discovery tools ([Huntress, 2026-12-09](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet)). Check persistence artifacts (unexpected `.aspx` or script files under web roots, new accounts, scheduled tasks, IIS modules, Defender exclusions) and requests from the server to cloud instance-metadata endpoints ([Huntress, 2026-12-09](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet)). In web logs CERT-EU suggests long URL paths with directory-traversal sequences, cookieless session tokens and encoded Unicode quotation marks, with false positives expected ([CERT-EU, 2026-12-09](https://cert.europa.eu/publications/security-advisories/2026-024)). HTTP status codes do not reliably show whether an exploit worked, and a 404 or 400 on a crafted path does not by itself show a server is patched ([Huntress, 2026-12-09](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet)). After patching a compromised host, delete its ASP.NET compilation cache, since an injected DLL left there runs again after a restart ([AhnLab ASEC, 2026-12-16](https://asec.ahnlab.com/en/97175/)).
  451  
  452  **Defender takeaway:** patch and restart every IIS host with ASP.NET on .NET Framework today, internet-facing hosts first, then check each host that was unpatched and reachable since 2026-12-08, because Huntress counts impacted servers from the first exploitation it observed, on 2026-12-08 ([Huntress, 2026-12-09](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet)), and rotate its machine keys and application secrets where exposure cannot be excluded ([CERT-EU, 2026-12-09](https://cert.europa.eu/publications/security-advisories/2026-024)). Where a host cannot be patched today, Huntress lists disabling legacy path handling, targeting .NET Framework 4.6.2 or later and WAF rules as stopgaps ([Huntress, 2026-12-09](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet)), though AhnLab ASEC says legacy handling still applies at a 4.6.2 target, so only a later target helps ([AhnLab ASEC, 2026-12-16](https://asec.ahnlab.com/en/97175/)), and CERT-EU adds removing ASP.NET where unneeded ([CERT-EU, 2026-12-09](https://cert.europa.eu/publications/security-advisories/2026-024)).
  453  
  454  ## Update — 2026-12-11T04:38:24Z   … unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, 535 words, lines 454-467
  468  ## Update — 2026-12-12T04:32:43Z   … unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, 643 words, lines 468-483
  484  ## Update — 2026-12-13T04:21:47Z   … unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, 682 words, lines 484-497
  498  ## Update — 2026-12-13T15:22:34Z   … unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, 384 words, lines 498-505
  506  ## Update — 2026-12-14T04:23:30Z   … unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, 520 words, lines 506-515
  516  ## Update — 2026-12-15T04:37:10Z   … unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, 144 words, lines 516-521
  522  ## Update — 2026-12-16T04:48:28Z
  523  
  524  ESET Research describes a worm its authors named NemesIIS Autohunt that discovers, exploits and reports internet-facing IIS and ASP.NET servers on its own. It picks a country at random, weighted toward a preferred list of 34 that includes the United States, the United Kingdom, France, Germany and the Netherlands, downloads that country's address list, picks a random /16 block and scans it on ports 80 and 443 with 512 concurrent threads, fingerprints IIS hosts and exploits them. Its payload is a downloader for next-stage malware; ESET saw a Monero miner in some cases and says it is not necessarily the only payload. The Hacker News prints only part of ESET's country lists, so Switzerland's absence from them does not show it is excluded, and ESET's account as relayed there gives no count of servers the worm infected ([The Hacker News, 2026-12-15](https://thehackernews.com/2026/12/self-spreading-worm-exploits-critical.html)).
  525  
  526  Censys's lab tests found that a 404 on the exploit path does not mean a server is patched, because the path embeds a build-specific folder name; the System.Web.dll file version is the reliable patch check, and Windows Server 2012 R2 with .NET Framework 4.5.1, which Microsoft neither lists nor patches, was exploitable ([Censys, 2026-12-10](https://censys.com/blog/nemesiis-cve-2026-142748-technical-analysis/)). ReversingLabs analysed a Chinese-language proof-of-concept repository first seen in ReversingLabs's file repository on 2026-12-09 and lists request markers for IIS and proxy logs: a minimal User-Agent that no real browser sends and no Accept, Accept-Language, Accept-Encoding or Cookie headers, typographic quotation marks and a Unicode line separator in the request path, triple-dot path segments and WinSxS aspnet_webadmin paths. It found no link between that proof of concept and the Cobalt Strike activity it also analysed ([ReversingLabs, 2026-12-15](https://www.reversinglabs.com/blog/threat-bulletin-additional-nemesiis-detection-signals)).
  527  
  528  Trend Micro's notice of 2026-12-15, which it revised on 2026-12-17 to address registrants of its corporate partner portal, says that attacks exploiting NemesIIS led one of its IIS servers to leak partner-portal data (names, company names, e-mail addresses, user names and portal passwords) although it had identified more than 50,000 potentially affected assets, started defensive measures at once and contained earlier attempts. It reset the affected passwords and has seen no unauthorised logins with the leaked data ([Trend Micro Japan, 2026-12-15](https://www.trendmicro.com/ja_jp/about/announce/announces-20261215-01.html)).
  529  
  530  ## Update — 2026-12-17T04:36:45Z   … unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, 228 words, lines 530-535
  536  ## Update — 2026-12-18T04:39:28Z   … unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, 378 words, lines 536-543
  544  ## Update — 2026-12-19T04:51:55Z   … unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, 455 words, lines 544-553
  554  ## Update — 2026-12-20T15:28:34Z
  555  
  556  AhnLab ASEC describes the root cause as three flaws reached with one unauthenticated request. The ASP.NET filter that strips the cookieless-session token from the URL does not reset its saved query position when it removes a parent-directory segment, so query text leaks into the path; the .NET Framework's legacy path normaliser collapses segments of three or more dots, and the suspicious-path check falls back to a simplified test when the physical path exceeds 259 characters or holds a colon anywhere other than directly after the drive letter, which lets the request reach an old administration page in the Windows component store; and the VB.NET code generator writes the page's file path into a line pragma, where Unicode look-alike quotation marks and the Unicode line separator break out of the string and become compiled code ([AhnLab ASEC, 2026-12-16](https://asec.ahnlab.com/en/97175/)). ASEC says legacy path handling applies when `httpRuntime targetFramework` in web.config is 4.6.2 or lower or not set, so a default site with no web.config is affected too. On a compromised server the injected code stays in the compilation cache in the Temporary ASP.NET Files folder and runs again with the same request after the web service restarts, so ASEC says that cache must be deleted after patching ([AhnLab ASEC, 2026-12-16](https://asec.ahnlab.com/en/97175/)).
  557  
  558  Huntress counted at least 3,722 impacted servers in about 3,354 organisations under 1,712 partners as of 19:21 UTC on 2026-12-15. It saw attempts to steal ASP.NET machine keys from Exchange servers where the only process that alerted was the Visual Basic .NET compiler under the Exchange Web Services application pool, and notes that a compiler launch alone does not confirm that a key was taken; it also saw in-memory execution attempts through Cloudflare Quick Tunnels and a deployment it may link to Pikabot ([Huntress, 2026-12-09](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet)).
  559  
  560  Etherscan's update of 2026-12-16 says an unauthorised party accessed some of its web servers between 9 and 11 December, that as of 14 December it had found no further sign of ongoing activity and the affected servers were secured, and that its review of the files involved continues ([Etherscan, 2026-12-14](https://status.etherscan.io/incidents/q6ybsk24b2rw)). Siemens's SSA-774070 also lists SiPass and Siveillance Video, all versions, as affected by CVE-2026-142748 and CVE-2026-145705 ([Siemens ProductCERT, 2026-12-10](https://cert-portal.siemens.com/productcert/html/ssa-774070.html)). Trend Micro revised its notice on 2026-12-17 to address registrants of its corporate partner portal ([Trend Micro Japan, 2026-12-15](https://www.trendmicro.com/ja_jp/about/announce/announces-20261215-01.html)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain ccc202add47dabdf239dd37ccb8f46ecef5bba49: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -10 +10 @@ discovered_at: "2026-12-10T04:42:10Z"
updated_at: [-"2026-12-19T04:51:55Z"-]{+"2026-12-20T15:28:34Z"+}
@@ -24 +24 @@ techniques: [T1190, T1059.001, T1059.003, T1552.001, T1552.004, T1552.005, T1505
… (HTTP.sys/IIS)", "Siemens Desigo CC", "Siemens SENTRON Powermanager", "Siemens SIMATIC WinCC", {+"Siemens SiPass", "Siemens Siveillance Video",+} "Mitel MiVoice Connect"]
@@ -202 +202 @@ sources:
    publisher: "Trend Micro Japan [-(customer-]{+(partner-portal+} notice)"
@@ -256,0 +257,4 @@ sources:
  {+- url: "https://asec.ahnlab.com/en/97175/"+}
{+    publisher: "AhnLab ASEC"+}
{+    date: "2026-12-16"+}
{+    role: corroborating+}
@@ -277 +281 @@ evidence:
  - quote: "We observed[-CVE-2026-142748 exploited by-] an attacker {+exploiting CVE-2026-142748+} to deploy ransomware to a vulnerable Exchange server."
@@ -301,3 +305,3 @@ evidence:
… of the affected IIS servers leaked information, which affected some [-customers.-]{+partners who had registered on the partner portal.+} (translated from Japanese)"
    original: [-"影響を受けたIISサーバのうち1台から情報が漏洩し、一部のお客さまに影響が及びました。"-]{+"しかし、影響を受けたIISサーバのうち1台から情報が漏洩し、パートナーポータルへご登録いただいていた一部のパートナー様に影響が及びました。"+}
    publisher: "Trend Micro Japan [-(customer-]{+(partner-portal+} notice)"
@@ -424,0 +429,10 @@ updates:
  {+- at: "2026-12-20T15:28:34Z"+}
{+    run_id: 2026-12-20T1406Z-audit+}
{+    type: update+}
{+    summary: >+}
{+      AhnLab ASEC published the flaw's root cause and says a compromised server's compilation cache must+}
{+      be deleted after patching, since the injected code runs again after a restart; Huntress's count rose+}
{+      to at least 3,722 servers by 2026-12-15 with machine-key theft attempts on Exchange; Etherscan dated+}
{+      the access to 9 to 11 December; Siemens's list adds SiPass and Siveillance Video; Trend Micro's+}
{+      revised notice addresses partner-portal registrants.+}
{+    fields: [affected_products, body, evidence, sources]+}
@@ -430 +444 @@ Microsoft fixed CVE-2026-142748, a code injection in the ASP.NET runtime-compila
… 2026-12-11 22:31 UTC Huntress counts at least 3,374 impacted servers,[-with new compromises down from a peak of about 145 an hour on the evening of 2026-12-09 to about three an hour by the afternoon of 2026-12-11,-] and on nearly a third attackers went beyond the initial …
@@ -432 +446 @@ NCSC-UK is aware of active exploitation ([NCSC-UK, 2026-12-09](https://www.ncsc.
… and recommends isolating or decommissioning those IIS servers ([CERT-EU, 2026-12-09](https://cert.europa.eu/publications/security-advisories/2026-024)).[-The same advisory covers IIS2Bleed (CVE-2026-145705, CVSS 7.5), a `web.config` leak through HTTP/2 or HTTP/3 range requests ([CERT-EU, 2026-12-09](https://cert.europa.eu/publications/security-advisories/2026-024)).-]
@@ -436 +450 @@ The fix needs a restart after the .NET Framework update: watchTowr lists 4.8 fix
… not by itself show a server is patched ([Huntress, 2026-12-09](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet)). {+After patching a compromised host, delete its ASP.NET compilation cache, since an injected DLL left there runs again after a restart ([AhnLab ASEC, 2026-12-16](https://asec.ahnlab.com/en/97175/)).+}
@@ -438 +452 @@ The fix needs a restart after the .NET Framework update: watchTowr lists 4.8 fix
… 4.6.2 or later and WAF rules as stopgaps ([Huntress, 2026-12-09](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet)), {+though AhnLab ASEC says legacy handling still applies at a 4.6.2 target, so only a later target helps ([AhnLab ASEC, 2026-12-16](https://asec.ahnlab.com/en/97175/)),+} and CERT-EU adds removing ASP.NET where unneeded ([CERT-EU, 2026-12-09](https://cert.europa.eu/publications/security-advisories/2026-024)).
@@ -514 +528 @@ Censys's lab tests found that a 404 on the exploit path does not mean a server i
Trend Micro's[-customer-] notice of [-2026-12-15-]{+2026-12-15, which it revised on 2026-12-17 to address registrants of its corporate partner portal,+} says that attacks exploiting NemesIIS led one of its IIS …
@@ -538,0 +553,8 @@ Two local-government outages now carry a public NemesIIS link. Crypto Briefing,

{+## Update — 2026-12-20T15:28:34Z+}

{+AhnLab ASEC describes the root cause as three flaws reached with one … (208 words, whole in the current state above) … ASEC says that cache must be deleted after patching ([AhnLab ASEC, 2026-12-16](https://asec.ahnlab.com/en/97175/)).+}

{+Huntress counted at least 3,722 impacted servers in about 3,354 organisations under … (85 words, whole in the current state above) … Quick Tunnels and a deployment it may link to Pikabot ([Huntress, 2026-12-09](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet)).+}

{+Etherscan's update of 2026-12-16 says an unauthorised party accessed some of its … (88 words, whole in the current state above) … to address registrants of its corporate partner portal ([Trend Micro Japan, 2026-12-15](https://www.trendmicro.com/ja_jp/about/announce/announces-20261215-01.html)).+}

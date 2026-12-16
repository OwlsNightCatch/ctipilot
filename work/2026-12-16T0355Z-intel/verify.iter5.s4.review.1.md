# review entries/2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net.md against 29bd48b087c2e1f368deedca9c6a7c31cc1e1817 for 2026-12-16T0355Z-intel: current state and every change whole; collapsed: sources 36/40, evidence 13/15, updates 6/7, sections 6/7 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-142748 (NemesIIS), Microsoft .NET Framework ASP.NET: unauthenticated code injection on IIS exploited within a day of the fix (CVSS 9.8)"
    5  headline: "NemesIIS: one unauthenticated request runs code on IIS with ASP.NET on .NET Framework; exploited, ransomware seen"
    6  summary: >
    7    CVE-2026-142748 (NemesIIS, CVSS 9.8) lets an unauthenticated attacker run code on any IIS host that serves classic ASP.NET on .NET Framework, which includes Exchange OWA, SharePoint and RD Web Access; Microsoft fixed it on 2026-12-08 and exploitation was reported from 2026-12-09, CISA's KEV catalogue flags known ransomware campaign use, and Unit 42 reports ransomware deployed to an Exchange server through the flaw.
    8    Patch and restart, then rotate machine keys, auto-generated ones included, and secrets on any host exposed since 2026-12-08 that cannot be shown clean, because the observed post-exploitation hunts for them.
    9  discovered_at: "2026-12-10T04:42:10Z"
   10  updated_at: "2026-12-16T04:48:28Z"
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
   22  entities: ["product:microsoft-iis", "product:microsoft-net-framework", "product:microsoft-windows-server-http-sys-iis", "tool:artex", "malware:sorry-ransomware", "malware:weaxor", "product:siemens-desigo-cc", "malware:winwatchdog", "product:siemens-sentron-powermanager"]
   23  techniques: [T1190, T1059.001, T1059.003, T1552.001, T1552.004, T1552.005, T1505.003, T1068, T1496.001, T1053.005, T1047, T1486, T1620, T1127.001, T1685, T1574.001, T1136.001, T1222.001, T1595.001, T1105]
   24  affected_products: ["Microsoft .NET Framework", "Microsoft IIS", "Microsoft Windows Server (HTTP.sys/IIS)", "Siemens Desigo CC", "Siemens SENTRON Powermanager"]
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
   41      status: [patch-available, poc-public]
   42      affected: "Windows 10 1809, 21H2 and 22H2, Windows 11 24H2 to 26H2, Windows Server 2019, 2022 and 2025 with HTTP/2 or HTTP/3 enabled in HTTP.sys"
   43      fixed: "December 2026 Windows security update"
   44  sources:
        … 36 sources record(s) unchanged since 29bd48b087c2e1f368deedca9c6a7c31cc1e1817, lines 45-188
  189    - url: "https://thehackernews.com/2026/12/self-spreading-worm-exploits-critical.html"
  190      publisher: "The Hacker News (reporting ESET Research)"
  191      date: "2026-12-15"
  192      role: corroborating
  193    - url: "https://censys.com/blog/nemesiis-cve-2026-142748-technical-analysis/"
  194      publisher: "Censys"
  195      date: "2026-12-10"
  196      role: corroborating
  197    - url: "https://www.reversinglabs.com/blog/threat-bulletin-additional-nemesiis-detection-signals"
  198      publisher: "ReversingLabs"
  199      date: "2026-12-15"
  200      role: corroborating
  201    - url: "https://www.trendmicro.com/ja_jp/about/announce/announces-20261215-01.html"
  202      publisher: "Trend Micro Japan (customer notice)"
  203      date: "2026-12-15"
  204      role: corroborating
  205  closed_sources: []
  206  evidence:
        … 13 evidence record(s) unchanged since 29bd48b087c2e1f368deedca9c6a7c31cc1e1817, lines 207-245
  246    - quote: "Named NemesIIS Autohunt by its authors, the worm is designed to discover, exploit, and report internet-facing Microsoft IIS / ASP.NET web servers"
  247      publisher: "ESET Research (quoted by The Hacker News)"
  248      source_url: "https://thehackernews.com/2026/12/self-spreading-worm-exploits-critical.html"
  249    - quote: "Trend Micro: one of the affected IIS servers leaked information, which affected some customers. (translated from Japanese)"
  250      original: "影響を受けたIISサーバのうち1台から情報が漏洩し、一部のお客さまに影響が及びました。"
  251      publisher: "Trend Micro Japan (customer notice)"
  252      source_url: "https://www.trendmicro.com/ja_jp/about/announce/announces-20261215-01.html"
  253  verification: multi-source
  254  sourcing_note: "Microsoft owns the CVE record and fix and lists the flaw as exploited, as do NCSC-UK, CISA's catalogue and VulnCheck and Huntress telemetry; completed ransomware encryption rests on Unit 42's, Huntress's and Sophos's telemetry, and the SOCRadar, Hudson Rock, Infrawatch and Previdian counts come from attacker-held files or honeypot sensors, not victim confirmation. Etherscan's incident rests on its own status page, posted 2026-12-14 at 06:17 UTC."
  255  confidence: high
  256  references: []
  257  deep_dive: false
  258  deep_dive_category: null
  259  org_triage: null
  260  classification:
  261    reliability: A
  262    credibility: 1
  263  watchlist_hit: false
  264  actions:
  265    - "Install the December 2026 .NET Framework update and restart every Windows server that runs ASP.NET on .NET Framework, internet-facing IIS first (Exchange OWA, SharePoint, RD Web Access, WSUS), because the vulnerable components stay in memory until the restart."
  266    - "On each such host that was unpatched and reachable since 2026-12-08 and cannot be shown clean, rotate the ASP.NET machine keys, auto-generated ones included, and the connection-string and application secrets the application pool can read, then invalidate existing authentication sessions."
  267  updates:
  268  … 2026-12-11T04:38:24Z update: CISA's KEV catalogue now flags CVE-2026-142748 for known ransomware campaign use without saying what the flag rests on; the reports cited here are Bitdefender's attempted Mallox deployments, with no completed encryption reported by Bitdefender, and Huntress' domain-controller observation. In an Elastic lab test a cookie forged with a stolen machine key stayed accepted after the vulnerable entry path was disabled and failed only after key rotation, and CISA and Siemens say to rotate keys. Microsoft's record now lists the flaw as exploited, Elastic counts about 280 servers with exploitation activity among 630 reviewed, Siemens and Xerox report supplier impact, and Neuchâtel says its analyses during the outage found no compromise before it restored its sites.
  281  … 2026-12-12T04:32:43Z update: Microsoft says its analysts directly observed the agentic framework ARTEX in many NemesIIS attacks and publishes a host hunt and stopgaps for servers that cannot be patched yet, and Huntress counts at least 3,374 impacted servers as of 2026-12-11 22:31 UTC, dating the first exploitation it observed to 2026-12-08. Hudson Rock describes an exposed operator workspace listing 91 hostnames, 90 of them .gov; Previdian's honeypots log exploitation attempts and a public proof of concept exists for the separate IIS2Bleed flaw; Citrix says NetScaler ADC, Gateway and Console are not impacted and tells Virtual Apps and Desktops customers to apply the .NET Framework update; and the canton of Neuchâtel announced a second precautionary shutdown of its internet-facing services on 2026-12-11.
  294  … 2026-12-13T04:21:47Z update: Unit 42 reports ransomware delivered to an Exchange server through CVE-2026-142748 in a single exploit request, and Sophos reports Weaxor ransomware samples on 22 servers and says to replace auto-generated ASP.NET machine keys and invalidate sessions as well. SOCRadar and Hudson Rock describe a second operator's loaders and webshell-revival loop across hundreds of hosts, and watchTowr counts over 500 exploitation attempts in the first 24 hours.
  304  … 2026-12-13T15:22:34Z update: Infrawatch counts working web shells on 81 US government servers planted in under 13 hours, 45 of the 65 bodies are cities, counties and towns; Acronis sees at least eight operations using the exploit, including an EDR killer whose second stage runs only where the IIS application pool has administrator rights. Siemens says the fixes apply to Desigo CC V8 to V10, and Huntress has seen ransomware deployed on Windows Server 2012 R2 hosts.
  314  … 2026-12-14T04:23:30Z update: Unit 42 added to its brief on 2026-12-13 that an attacker on its honeypot broke the exploit path so every later attempt got HTTP 404 while the server stayed unpatched, so a host that stops answering NemesIIS probes is not necessarily patched, and that a miner persists through an ASP.NET start-up list. Sophos MDR reports ransomware 22 hours after the first exploit request, exploitation continuing where the December update was installed but not restarted or a December package was missing, and an encryptor run inside MSBuild.exe.
  325  … 2026-12-15T04:37:10Z update: Etherscan says a review after the NemesIIS and IIS2Bleed disclosures found exploitation on some of its servers, and Siemens added SENTRON Powermanager V8 to V10 to its affected products in SSA-774070 V1.2 on 2026-12-14.
  333    - at: "2026-12-16T04:48:28Z"
  334      run_id: 2026-12-16T0355Z-intel
  335      type: update
  336      summary: >
  337        ESET describes a self-spreading worm that scans random /16 blocks of a chosen country on ports 80
  338        and 443 and exploits the flaw on IIS servers; Censys adds that a 404 does not show
  339        a server is patched and ReversingLabs gives request markers for IIS logs; Trend Micro confirms a partner-portal
  340        data leak from one server compromised through the flaw.
  341      fields: [evidence, sources, techniques, body]
  342  migrated_from: null
  343  ---
  344  
  345  Microsoft fixed CVE-2026-142748, a code injection in the ASP.NET runtime-compilation pipeline of .NET Framework, on 2026-12-08: an unauthenticated attacker sends a crafted request to an ASP.NET application that allows runtime compilation, and the code runs with the permissions of the web application; .NET 5 and later and .NET Core are not affected ([Microsoft MSRC, 2026-12-08](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-142748)). CERT-EU says the chain uses `.aspx` files present on every standard Windows installation, so a server needs no custom ASP.NET site ([CERT-EU, 2026-12-09](https://cert.europa.eu/publications/security-advisories/2026-024)).
  346  
  347  NCSC-UK is aware of active exploitation ([NCSC-UK, 2026-12-09](https://www.ncsc.gov.uk/news/active-exploitation-of-vulnerability-affecting-microsoft-net-framework-aspnet)), CISA added the flaw to its catalogue on 2026-12-09 ([CISA, 2026-12-09](https://www.cisa.gov/news-events/alerts/2026/12/09/cisa-adds-six-known-exploited-vulnerabilities-catalog)). As of 2026-12-11 22:31 UTC Huntress counts at least 3,374 impacted servers, with new compromises down from a peak of about 145 an hour on the evening of 2026-12-09 to about three an hour by the afternoon of 2026-12-11, and on nearly a third attackers went beyond the initial exploit ([Huntress, 2026-12-09](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet)). The commands Huntress studied searched for ASP.NET machine keys, connection strings, credentials and API secrets ([Huntress, 2026-12-09](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet)).
  348  
  349  The fix needs a restart after the .NET Framework update: watchTowr lists 4.8 fixed at 4.8.4813.0 and 4.8.1 at 4.8.9366.0 ([watchTowr, 2026-12-08](https://watchtowr.com/intelligence/nemesiis-microsoft-iis-remote-code-execution-cve-2026-142748/)), and Huntress says vulnerable components stay in memory until restart ([Huntress, 2026-12-09](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet)). CERT-EU lists no fix for Windows Server 2012 and 2012 R2 and recommends isolating or decommissioning those IIS servers ([CERT-EU, 2026-12-09](https://cert.europa.eu/publications/security-advisories/2026-024)). The same advisory covers IIS2Bleed (CVE-2026-145705, CVSS 7.5), a `web.config` leak through HTTP/2 or HTTP/3 range requests ([CERT-EU, 2026-12-09](https://cert.europa.eu/publications/security-advisories/2026-024)).
  350  
  351  **Exposure:** every IIS host serving classic ASP.NET on .NET Framework 3.5 or 4.6.2 to 4.8.1 is in scope: CERT-EU names Exchange Server and SharePoint Server ([CERT-EU, 2026-12-09](https://cert.europa.eu/publications/security-advisories/2026-024)), and Huntress relays reports naming Outlook on the web, RD Web Access and WSUS ([Huntress, 2026-12-09](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet)). Huntress and watchTowr report that exploitation is believed to need legacy path handling, on in a default web.config and for applications targeting a framework older than 4.6.2 ([Huntress, 2026-12-09](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); [watchTowr, 2026-12-08](https://watchtowr.com/intelligence/nemesiis-microsoft-iis-remote-code-execution-cve-2026-142748/)). The canton of Neuchâtel took its internet-exposed services offline on 2026-12-09 as a precaution after alerts of critical web-publishing server flaws ([Canton of Neuchâtel, 2026-12-09](https://www.ne.ch/communiques-de-presse/vulnerabilite-majeure-sur-les-serveurs-de-publication-web-le-canton-de-neuchatel-prend-des-mesures-preventives)).
  352  
  353  **Detection:** process lineage first: the IIS worker process (`w3wp.exe`) starting the Visual Basic compiler twice per compile, or starting `cmd.exe` with output redirected to a temp file, then discovery tools ([Huntress, 2026-12-09](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet)). Check persistence artifacts (unexpected `.aspx` or script files under web roots, new accounts, scheduled tasks, IIS modules, Defender exclusions) and requests from the server to cloud instance-metadata endpoints ([Huntress, 2026-12-09](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet)). In web logs CERT-EU suggests long URL paths with directory-traversal sequences, cookieless session tokens and encoded Unicode quotation marks, with false positives expected ([CERT-EU, 2026-12-09](https://cert.europa.eu/publications/security-advisories/2026-024)). HTTP status codes do not reliably show whether an exploit worked, and a 404 or 400 on a crafted path does not by itself show a server is patched ([Huntress, 2026-12-09](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet)).
  354  
  355  **Defender takeaway:** patch and restart every IIS host with ASP.NET on .NET Framework today, internet-facing hosts first, then check each host that was unpatched and reachable since 2026-12-08, because Huntress counts impacted servers from the first exploitation it observed, on 2026-12-08 ([Huntress, 2026-12-09](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet)), and rotate its machine keys and application secrets where exposure cannot be excluded ([CERT-EU, 2026-12-09](https://cert.europa.eu/publications/security-advisories/2026-024)). Where a host cannot be patched today, Huntress lists disabling legacy path handling, targeting .NET Framework 4.6.2 or later and WAF rules as stopgaps ([Huntress, 2026-12-09](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet)), and CERT-EU adds removing ASP.NET where unneeded ([CERT-EU, 2026-12-09](https://cert.europa.eu/publications/security-advisories/2026-024)).
  356  
  357  ## Update — 2026-12-11T04:38:24Z   … unchanged since 29bd48b087c2e1f368deedca9c6a7c31cc1e1817, 535 words, lines 357-370
  371  ## Update — 2026-12-12T04:32:43Z   … unchanged since 29bd48b087c2e1f368deedca9c6a7c31cc1e1817, 643 words, lines 371-386
  387  ## Update — 2026-12-13T04:21:47Z   … unchanged since 29bd48b087c2e1f368deedca9c6a7c31cc1e1817, 682 words, lines 387-400
  401  ## Update — 2026-12-13T15:22:34Z   … unchanged since 29bd48b087c2e1f368deedca9c6a7c31cc1e1817, 384 words, lines 401-408
  409  ## Update — 2026-12-14T04:23:30Z   … unchanged since 29bd48b087c2e1f368deedca9c6a7c31cc1e1817, 520 words, lines 409-418
  419  ## Update — 2026-12-15T04:37:10Z   … unchanged since 29bd48b087c2e1f368deedca9c6a7c31cc1e1817, 144 words, lines 419-424
  425  ## Update — 2026-12-16T04:48:28Z
  426  
  427  ESET Research describes a worm its authors named NemesIIS Autohunt that discovers, exploits and reports internet-facing IIS and ASP.NET servers on its own. It picks a country at random, weighted toward a preferred list of 34 that includes the United States, the United Kingdom, France, Germany and the Netherlands, downloads that country's address list, picks a random /16 block and scans it on ports 80 and 443 with 512 concurrent threads, fingerprints IIS hosts and exploits them. Its payload is a downloader for next-stage malware; ESET saw a Monero miner in some cases and says it is not necessarily the only payload. The Hacker News prints only part of ESET's country lists, so Switzerland's absence from them does not show it is excluded, and its account gives no infection count ([The Hacker News, 2026-12-15](https://thehackernews.com/2026/12/self-spreading-worm-exploits-critical.html)).
  428  
  429  Censys's lab tests found that a 404 on the exploit path does not mean a server is patched, because the path embeds a build-specific folder name; the System.Web.dll file version is the reliable patch check, and Windows Server 2012 R2 with .NET Framework 4.5.1, which Microsoft neither lists nor patches, was exploitable ([Censys, 2026-12-10](https://censys.com/blog/nemesiis-cve-2026-142748-technical-analysis/)). ReversingLabs analysed a Chinese-language proof-of-concept repository first seen in ReversingLabs's file repository on 2026-12-09 and lists request markers for IIS and proxy logs: a minimal User-Agent that no real browser sends and no Accept, Accept-Language, Accept-Encoding or Cookie headers, typographic quotation marks and a Unicode line separator in the request path, triple-dot path segments and WinSxS aspnet_webadmin paths. It found no link between that proof of concept and the Cobalt Strike activity it also analysed ([ReversingLabs, 2026-12-15](https://www.reversinglabs.com/blog/threat-bulletin-additional-nemesiis-detection-signals)).
  430  
  431  Trend Micro's customer notice of 2026-12-15 says that attacks exploiting NemesIIS led one of its IIS servers to leak partner-portal data (names, company names, e-mail addresses, user names and portal passwords) although it had identified more than 50,000 potentially affected assets, started defensive measures at once and contained earlier attempts. It reset the affected passwords and has seen no unauthorised logins with the leaked data ([Trend Micro Japan, 2026-12-15](https://www.trendmicro.com/ja_jp/about/announce/announces-20261215-01.html)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 29bd48b087c2e1f368deedca9c6a7c31cc1e1817: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -10 +10 @@ discovered_at: "2026-12-10T04:42:10Z"
updated_at: [-"2026-12-15T04:37:10Z"-]{+"2026-12-16T04:48:28Z"+}
@@ -23 +23 @@ entities: ["product:microsoft-iis", "product:microsoft-net-framework", "product:
… T1068, T1496.001, T1053.005, T1047, T1486, T1620, T1127.001, T1685, T1574.001, T1136.001, [-T1222.001]-]{+T1222.001, T1595.001, T1105]+}
@@ -188,0 +189,16 @@ sources:
  {+- url: "https://thehackernews.com/2026/12/self-spreading-worm-exploits-critical.html"+}
{+    publisher: "The Hacker News (reporting ESET Research)"+}
{+    date: "2026-12-15"+}
{+    role: corroborating+}
{+  - url: "https://censys.com/blog/nemesiis-cve-2026-142748-technical-analysis/"+}
{+    publisher: "Censys"+}
{+    date: "2026-12-10"+}
{+    role: corroborating+}
{+  - url: "https://www.reversinglabs.com/blog/threat-bulletin-additional-nemesiis-detection-signals"+}
{+    publisher: "ReversingLabs"+}
{+    date: "2026-12-15"+}
{+    role: corroborating+}
{+  - url: "https://www.trendmicro.com/ja_jp/about/announce/announces-20261215-01.html"+}
{+    publisher: "Trend Micro Japan (customer notice)"+}
{+    date: "2026-12-15"+}
{+    role: corroborating+}
@@ -229,0 +246,7 @@ evidence:
  {+- quote: "Named NemesIIS Autohunt by its authors, the worm is designed to discover, exploit, and report internet-facing Microsoft IIS / ASP.NET web servers"+}
{+    publisher: "ESET Research (quoted by The Hacker News)"+}
{+    source_url: "https://thehackernews.com/2026/12/self-spreading-worm-exploits-critical.html"+}
{+  - quote: "Trend Micro: one of the affected IIS servers leaked information, which affected some customers. (translated from Japanese)"+}
{+    original: "影響を受けたIISサーバのうち1台から情報が漏洩し、一部のお客さまに影響が及びました。"+}
{+    publisher: "Trend Micro Japan (customer notice)"+}
{+    source_url: "https://www.trendmicro.com/ja_jp/about/announce/announces-20261215-01.html"+}
@@ -309,0 +333,9 @@ updates:
  {+- at: "2026-12-16T04:48:28Z"+}
{+    run_id: 2026-12-16T0355Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      ESET describes a self-spreading worm that scans random /16 blocks of a chosen country on ports 80+}
{+      and 443 and exploits the flaw on IIS servers; Censys adds that a 404 does not show+}
{+      a server is patched and ReversingLabs gives request markers for IIS logs; Trend Micro confirms a partner-portal+}
{+      data leak from one server compromised through the flaw.+}
{+    fields: [evidence, sources, techniques, body]+}
@@ -391,0 +424,8 @@ Siemens revised SSA-774070 to V1.2 on 2026-12-14, adding SENTRON Powermanager V8

{+## Update — 2026-12-16T04:48:28Z+}

{+ESET Research describes a worm its authors named NemesIIS Autohunt that discovers, … (134 words, whole in the current state above) … excluded, and its account gives no infection count ([The Hacker News, 2026-12-15](https://thehackernews.com/2026/12/self-spreading-worm-exploits-critical.html)).+}

{+Censys's lab tests found that a 404 on the exploit path does … (131 words, whole in the current state above) … of concept and the Cobalt Strike activity it also analysed ([ReversingLabs, 2026-12-15](https://www.reversinglabs.com/blog/threat-bulletin-additional-nemesiis-detection-signals)).+}

{+Trend Micro's customer notice of 2026-12-15 says that attacks exploiting NemesIIS led … (69 words, whole in the current state above) … seen no unauthorised logins with the leaked data ([Trend Micro Japan, 2026-12-15](https://www.trendmicro.com/ja_jp/about/announce/announces-20261215-01.html)).+}

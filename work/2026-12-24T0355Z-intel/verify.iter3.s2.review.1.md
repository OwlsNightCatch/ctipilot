# review entries/2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net.md against 53d4df07b5c1f8ac61bd5e27fe7de03238cf0c87 for 2026-12-24T0355Z-intel: current state and every change whole; collapsed: sources 57/58, evidence 17/19, updates 13/14, sections 13/14 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-142748 (NemesIIS), Microsoft .NET Framework ASP.NET: unauthenticated code injection on IIS exploited within a day of the fix (CVSS 9.8)"
    5  headline: "NemesIIS: one unauthenticated request runs code on IIS with ASP.NET on .NET Framework; exploited, ransomware seen"
    6  summary: >
    7    CVE-2026-142748 (NemesIIS, CVSS 9.8) lets an unauthenticated attacker run code on any IIS host serving classic ASP.NET on .NET Framework, Exchange OWA, SharePoint and RD Web Access included; it was fixed on 2026-12-08, exploitation was reported from 2026-12-09 and it has been used for ransomware. Hyper-V systems were not offered the update until 2026-12-23.
    8    Patch and restart, then rotate machine keys, auto-generated ones included, and secrets on any host exposed since 2026-12-08 that cannot be shown clean, because the observed post-exploitation hunts for them.
    9  discovered_at: "2026-12-10T04:42:10Z"
   10  updated_at: "2026-12-24T04:46:04Z"
   11  event_date: "2026-12-08"
   12  run_id: 2026-12-10T0355Z-intel
   13  priority: critical
   14  immediate_action:
   15    title: "Patch and restart every IIS host with ASP.NET on .NET Framework, then rotate its secrets"
   16    action: >
   17      NemesIIS (CVE-2026-142748) is exploited against IIS hosts running ASP.NET on .NET Framework, within a day of Microsoft's 2026-12-08 fix; one unauthenticated request runs code, and Huntress sees the commands search for machine keys, connection strings and credentials.
   18      Install the December .NET Framework update (4.8 at 4.8.4813.0 or later, 4.8.1 at 4.8.9366.0 or later, 4.8.10011.0 on Windows 11 26H2) and restart the server today, internet-facing hosts first (Exchange OWA, SharePoint, RD Web Access, WSUS), and on any host that was unpatched and reachable since 2026-12-08 and cannot be shown clean rotate the machine keys and the secrets the application pool can read. Microsoft did not offer the update to Hyper-V systems until a 2026-12-23 correction, so confirm they received it.
   19  tags: [vulnerabilities, rce, pre-auth, zero-click, actively-exploited, cisa-kev, patch-available, ransomware]
   20  regions: [global, switzerland]
   21  sectors: [technology, public-sector]
   22  entities: ["product:microsoft-iis", "product:microsoft-net-framework", "product:microsoft-windows-server-http-sys-iis", "tool:artex", "malware:sorry-ransomware", "malware:weaxor", "product:siemens-desigo-cc", "malware:winwatchdog", "product:siemens-sentron-powermanager", "malware:nemesiis-autohunt", "actor:evasive-panda", "actor:rubyserpent", "malware:nukerat"]
   23  techniques: [T1190, T1059.001, T1059.003, T1552.001, T1552.004, T1552.005, T1505.003, T1068, T1496.001, T1053.005, T1047, T1486, T1620, T1127.001, T1685, T1574.001, T1136.001, T1222.001, T1595.001, T1105, T1003.001, T1003.002, T1003.004, T1003.005, T1110.002, T1055, T1071.001]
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
   34      fixed: "December 2026 .NET Framework security update, for example 4.8 at 4.8.4813.0 and 4.8.1 at 4.8.9366.0 (4.8.10011.0 on Windows 11 26H2); no fix listed for Windows Server 2012 and 2012 R2"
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
        … 57 sources record(s) unchanged since 53d4df07b5c1f8ac61bd5e27fe7de03238cf0c87, lines 45-272
  273    - url: "https://www.reversinglabs.com/blog/threat-researchers-notebook-nukerat"
  274      publisher: "ReversingLabs"
  275      date: "2026-12-23"
  276      role: corroborating
  277  closed_sources: []
  278  evidence:
  279    - quote: "The December 2026 security updates that address this vulnerability were not being offered to Hyper-V systems."
  280      publisher: "Microsoft MSRC"
  281      source_url: "https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-142748"
  282    - quote: "Threat actors deployed NukeRAT through the NemesIIS vulnerability about a month after its public release on GitHub."
  283      publisher: "ReversingLabs"
  284      source_url: "https://www.reversinglabs.com/blog/threat-researchers-notebook-nukerat"
        … 17 evidence record(s) unchanged since 53d4df07b5c1f8ac61bd5e27fe7de03238cf0c87, lines 285-336
  337  verification: multi-source
  338  sourcing_note: "Microsoft owns the CVE record and fix and lists the flaw as exploited, as do NCSC-UK, CISA's catalogue and VulnCheck and Huntress telemetry; completed ransomware encryption rests on Unit 42's, Huntress's and Sophos's telemetry, and the SOCRadar, Hudson Rock, Infrawatch and Previdian counts come from attacker-held files or honeypot sensors, not victim confirmation. Etherscan's incident rests on its own status page, posted 2026-12-14 at 06:17 UTC."
  339  confidence: high
  340  references: []
  341  deep_dive: false
  342  deep_dive_category: null
  343  org_triage: null
  344  classification:
  345    reliability: A
  346    credibility: 1
  347  watchlist_hit: false
  348  actions:
  349    - "Install the December 2026 .NET Framework update and restart every Windows server that runs ASP.NET on .NET Framework, internet-facing IIS first (Exchange OWA, SharePoint, RD Web Access, WSUS), because the vulnerable components stay in memory until the restart; check that Hyper-V systems received it, because Microsoft says they were not being offered it until a 2026-12-23 correction."
  350    - "On each such host that was unpatched and reachable since 2026-12-08 and cannot be shown clean, rotate the ASP.NET machine keys, auto-generated ones included, and the connection-string and application secrets the application pool can read, then invalidate existing authentication sessions."
  351  updates:
  352  … 2026-12-11T04:38:24Z update: CISA's KEV catalogue now flags CVE-2026-142748 for known ransomware campaign use without saying what the flag rests on; the reports cited here are Bitdefender's attempted Mallox deployments, with no completed encryption reported by Bitdefender, and Huntress' domain-controller observation. In an Elastic lab test a cookie forged with a stolen machine key stayed accepted after the vulnerable entry path was disabled and failed only after key rotation, and CISA and Siemens say to rotate keys. Microsoft's record now lists the flaw as exploited, Elastic counts about 280 servers with exploitation activity among 630 reviewed, Siemens and Xerox report supplier impact, and Neuchâtel says its analyses during the outage found no compromise before it restored its sites.
  365  … 2026-12-12T04:32:43Z update: Microsoft says its analysts directly observed the agentic framework ARTEX in many NemesIIS attacks and publishes a host hunt and stopgaps for servers that cannot be patched yet, and Huntress counts at least 3,374 impacted servers as of 2026-12-11 22:31 UTC, dating the first exploitation it observed to 2026-12-08. Hudson Rock describes an exposed operator workspace listing 91 hostnames, 90 of them .gov; Previdian's honeypots log exploitation attempts and a public proof of concept exists for the separate IIS2Bleed flaw; Citrix says NetScaler ADC, Gateway and Console are not impacted and tells Virtual Apps and Desktops customers to apply the .NET Framework update; and the canton of Neuchâtel announced a second precautionary shutdown of its internet-facing services on 2026-12-11.
  378  … 2026-12-13T04:21:47Z update: Unit 42 reports ransomware delivered to an Exchange server through CVE-2026-142748 in a single exploit request, and Sophos reports Weaxor ransomware samples on 22 servers and says to replace auto-generated ASP.NET machine keys and invalidate sessions as well. SOCRadar and Hudson Rock describe a second operator's loaders and webshell-revival loop across hundreds of hosts, and watchTowr counts over 500 exploitation attempts in the first 24 hours.
  388  … 2026-12-13T15:22:34Z update: Infrawatch counts working web shells on 81 US government servers planted in under 13 hours, 45 of the 65 bodies are cities, counties and towns; Acronis sees at least eight operations using the exploit, including an EDR killer whose second stage runs only where the IIS application pool has administrator rights. Siemens says the fixes apply to Desigo CC V8 to V10, and Huntress has seen ransomware deployed on Windows Server 2012 R2 hosts.
  398  … 2026-12-14T04:23:30Z update: Unit 42 added to its brief on 2026-12-13 that an attacker on its honeypot broke the exploit path so every later attempt got HTTP 404 while the server stayed unpatched, so a host that stops answering NemesIIS probes is not necessarily patched, and that a miner persists through an ASP.NET start-up list. Sophos MDR reports ransomware 22 hours after the first exploit request, exploitation continuing where the December update was installed but not restarted or a December package was missing, and an encryptor run inside MSBuild.exe.
  409  … 2026-12-15T04:37:10Z update: Etherscan says a review after the NemesIIS and IIS2Bleed disclosures found exploitation on some of its servers, and Siemens added SENTRON Powermanager V8 to V10 to its affected products in SSA-774070 V1.2 on 2026-12-14.
  417  … 2026-12-16T04:48:28Z update: ESET describes a self-spreading worm that scans random /16 blocks of a chosen country on ports 80 and 443 and exploits the flaw on IIS servers; Censys adds that a 404 does not show a server is patched and ReversingLabs gives request markers for IIS logs; Trend Micro confirms a partner-portal data leak from one server compromised through the flaw.
  426  … 2026-12-17T04:36:45Z update: Microsoft revised its record for the separate IIS2Bleed flaw, HTTP.sys CVE-2026-145705, on 2026-12-16 to say it has reliable evidence of exploitation, and CISA added it to its Known Exploited Vulnerabilities catalogue the same day; Microsoft's 15 December update to its NemesIIS post adds the Autohunt worm's persistence and spread steps and the hunting signals for them.
  435  … 2026-12-18T04:39:28Z update: Luxembourg's Cyber Risk Evaluation Cell confirms a NemesIIS intrusion that moved from an internet-facing government server into the government network, ESET reports mass exploitation attempts, scanning from as early as four days before disclosure and at least three China-aligned groups, and Siemens (SSA-135195) and Mitel (MISA-2026-0016) list further affected industrial and telephony products.
  445  … 2026-12-19T04:51:55Z update: ReversingLabs's analysis of 24,657 compiled exploit DLLs shows attacks on other dormant WinSxS pages and adds on-disk and logging checks; Sophos MDR describes a hands-on intruder who hid behind opportunistic NemesIIS exploitation on the same IIS servers; and three Cambridgeshire councils and Omaha and Douglas County report outages with a public NemesIIS link, suspected for the councils.
  454  … 2026-12-20T15:28:34Z update: AhnLab ASEC published the flaw's root cause and says a compromised server's compilation cache must be deleted after patching, since the injected code runs again after a restart; Huntress's count rose to at least 3,722 servers by 2026-12-15 with machine-key theft attempts on Exchange; Etherscan dated the access to 9 to 11 December; Siemens's SSA-774070 (V1.2) also lists SiPass and Siveillance Video; Trend Micro's revised notice addresses partner-portal registrants.
  464  … 2026-12-21T04:22:11Z update: Lupovis reports files from an ARTEX operator's server in which every traceable entry used CVE-2026-142748, with an armed ESXi and Windows ransomware chain against an unnamed German company, whose launch of 15 December Lupovis says most likely timed out on the operator's own relay.
  472  … 2026-12-22T04:35:03Z update: JPCERT/CC reports AI agents attacking IIS servers in Japan through the flaw and a reconstructed intrusion that took under five hours, and Seqrite ties Sorry ransomware waves to the exploit requests through ASP.NET Application-log events and a hidden scheduled task that runs MSBuild as SYSTEM.
  481    - at: "2026-12-24T04:46:04Z"
  482      run_id: 2026-12-24T0355Z-intel
  483      type: update
  484      summary: >
  485        Microsoft revised its record on 2026-12-23: the December 2026 update was not being offered to
  486        Hyper-V systems until it corrected the offering metadata. ReversingLabs reports that the open-source
  487        NukeRAT framework, whose server lets AI agents issue commands, was deployed through the flaw.
  488      fields: [actions, body, cves, entities, evidence, immediate_action, sources, summary, techniques]
  489  migrated_from: null
  490  ---
  491  
  492  Microsoft fixed CVE-2026-142748, a code injection in the ASP.NET runtime-compilation pipeline of .NET Framework, on 2026-12-08: an unauthenticated attacker sends a crafted request to an ASP.NET application that allows runtime compilation, and the code runs with the permissions of the web application; .NET 5 and later and .NET Core are not affected ([Microsoft MSRC, 2026-12-08](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-142748)). CERT-EU says the chain uses `.aspx` files present on every standard Windows installation, so a server needs no custom ASP.NET site ([CERT-EU, 2026-12-09](https://cert.europa.eu/publications/security-advisories/2026-024)).
  493  
  494  NCSC-UK is aware of active exploitation ([NCSC-UK, 2026-12-09](https://www.ncsc.gov.uk/news/active-exploitation-of-vulnerability-affecting-microsoft-net-framework-aspnet)), CISA added the flaw to its catalogue on 2026-12-09 ([CISA, 2026-12-09](https://www.cisa.gov/news-events/alerts/2026/12/09/cisa-adds-six-known-exploited-vulnerabilities-catalog)). Huntress says that as of 2026-12-11 attackers had gone beyond the initial exploit on nearly a third of impacted servers ([Huntress, 2026-12-09](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet)). The commands Huntress studied searched for ASP.NET machine keys, connection strings, credentials and API secrets ([Huntress, 2026-12-09](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet)).
  495  
  496  The fix needs a restart after the .NET Framework update: watchTowr lists 4.8 fixed at 4.8.4813.0 and 4.8.1 at 4.8.9366.0 ([watchTowr, 2026-12-08](https://watchtowr.com/intelligence/nemesiis-microsoft-iis-remote-code-execution-cve-2026-142748/)), and Huntress says vulnerable components stay in memory until restart ([Huntress, 2026-12-09](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet)). CERT-EU lists no fix for Windows Server 2012 and 2012 R2 and recommends isolating or decommissioning those IIS servers ([CERT-EU, 2026-12-09](https://cert.europa.eu/publications/security-advisories/2026-024)).
  497  
  498  **Exposure:** every IIS host serving classic ASP.NET on .NET Framework 3.5 or 4.6.2 to 4.8.1 is in scope: CERT-EU names Exchange Server and SharePoint Server ([CERT-EU, 2026-12-09](https://cert.europa.eu/publications/security-advisories/2026-024)), and Huntress relays reports naming Outlook on the web, RD Web Access and WSUS ([Huntress, 2026-12-09](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet)). watchTowr reports that exploitation is believed to need legacy path handling ([watchTowr, 2026-12-08](https://watchtowr.com/intelligence/nemesiis-microsoft-iis-remote-code-execution-cve-2026-142748/)), which Huntress says is on in a default web.config and for applications targeting a framework older than 4.6.2 ([Huntress, 2026-12-09](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet)). The canton of Neuchâtel took its internet-exposed services offline on 2026-12-09 as a precaution after alerts of critical web-publishing server flaws ([Canton of Neuchâtel, 2026-12-09](https://www.ne.ch/communiques-de-presse/vulnerabilite-majeure-sur-les-serveurs-de-publication-web-le-canton-de-neuchatel-prend-des-mesures-preventives)).
  499  
  500  **Detection:** process lineage first: the IIS worker process (`w3wp.exe`) starting the Visual Basic compiler twice per compile, or starting `cmd.exe` with output redirected to a temp file, then discovery tools ([Huntress, 2026-12-09](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet)). Check persistence artifacts (unexpected `.aspx` or script files under web roots, new accounts, scheduled tasks, IIS modules, Defender exclusions) and requests from the server to cloud instance-metadata endpoints ([Huntress, 2026-12-09](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet)). In web logs CERT-EU suggests long URL paths with directory-traversal sequences, cookieless session tokens and encoded Unicode quotation marks, with false positives expected ([CERT-EU, 2026-12-09](https://cert.europa.eu/publications/security-advisories/2026-024)). HTTP status codes do not reliably show whether an exploit worked, and a 404 or 400 on a crafted path does not by itself show a server is patched ([Huntress, 2026-12-09](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet)). After patching a compromised host, copy its ASP.NET compilation cache as evidence, then delete it: an injected DLL left there runs again after a restart ([AhnLab ASEC, 2026-12-16](https://asec.ahnlab.com/en/97175/)).
  501  
  502  **Defender takeaway:** patch and restart every IIS host with ASP.NET on .NET Framework today, internet-facing hosts first, confirm that Hyper-V systems received the update, which Microsoft did not offer them until a 2026-12-23 correction ([Microsoft MSRC, 2026-12-08](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-142748)), then check each host that was unpatched and reachable since 2026-12-08 ([Huntress, 2026-12-09](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet)), and rotate its machine keys and application secrets where exposure cannot be excluded ([CERT-EU, 2026-12-09](https://cert.europa.eu/publications/security-advisories/2026-024)). Where a host cannot be patched today, Huntress lists disabling legacy path handling, targeting .NET Framework 4.6.2 or later and WAF rules as stopgaps ([Huntress, 2026-12-09](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet)), though AhnLab ASEC says legacy handling still applies at a 4.6.2 target, so only a later target helps ([AhnLab ASEC, 2026-12-16](https://asec.ahnlab.com/en/97175/)).
  503  
  504  ## Update — 2026-12-11T04:38:24Z   … unchanged since 53d4df07b5c1f8ac61bd5e27fe7de03238cf0c87, 535 words, lines 504-517
  518  ## Update — 2026-12-12T04:32:43Z   … unchanged since 53d4df07b5c1f8ac61bd5e27fe7de03238cf0c87, 643 words, lines 518-533
  534  ## Update — 2026-12-13T04:21:47Z   … unchanged since 53d4df07b5c1f8ac61bd5e27fe7de03238cf0c87, 682 words, lines 534-547
  548  ## Update — 2026-12-13T15:22:34Z   … unchanged since 53d4df07b5c1f8ac61bd5e27fe7de03238cf0c87, 384 words, lines 548-555
  556  ## Update — 2026-12-14T04:23:30Z   … unchanged since 53d4df07b5c1f8ac61bd5e27fe7de03238cf0c87, 520 words, lines 556-565
  566  ## Update — 2026-12-15T04:37:10Z   … unchanged since 53d4df07b5c1f8ac61bd5e27fe7de03238cf0c87, 144 words, lines 566-571
  572  ## Update — 2026-12-16T04:48:28Z   … unchanged since 53d4df07b5c1f8ac61bd5e27fe7de03238cf0c87, 341 words, lines 572-579
  580  ## Update — 2026-12-17T04:36:45Z   … unchanged since 53d4df07b5c1f8ac61bd5e27fe7de03238cf0c87, 228 words, lines 580-585
  586  ## Update — 2026-12-18T04:39:28Z   … unchanged since 53d4df07b5c1f8ac61bd5e27fe7de03238cf0c87, 378 words, lines 586-593
  594  ## Update — 2026-12-19T04:51:55Z   … unchanged since 53d4df07b5c1f8ac61bd5e27fe7de03238cf0c87, 455 words, lines 594-603
  604  ## Update — 2026-12-20T15:28:34Z   … unchanged since 53d4df07b5c1f8ac61bd5e27fe7de03238cf0c87, 388 words, lines 604-611
  612  ## Update — 2026-12-21T04:22:11Z   … unchanged since 53d4df07b5c1f8ac61bd5e27fe7de03238cf0c87, 408 words, lines 612-619
  620  ## Update — 2026-12-22T04:35:03Z   … unchanged since 53d4df07b5c1f8ac61bd5e27fe7de03238cf0c87, 307 words, lines 620-625
  626  ## Update — 2026-12-24T04:46:04Z
  627  
  628  Microsoft's revision of 2026-12-23 says the December 2026 security updates that fix the flaw were not being offered to Hyper-V systems, and that it has corrected the update offering metadata. Hosts that already installed them need no further update step for this correction; the rest should install them ([Microsoft MSRC, 2026-12-08](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-142748)).
  629  
  630  ReversingLabs reports that NukeRAT, an open-source command-and-control framework published on GitHub on 2026-11-06, was deployed through the flaw about a month later; Huntress saw it deployed in several incidents, and the two cases ReversingLabs examined used different builds and servers. Its server lets AI agents issue commands through an MCP endpoint, its implants call back over HTTP or HTTPS, and its Windows implant can inject into other processes and patch AMSI and ETW ([ReversingLabs, 2026-12-23](https://www.reversinglabs.com/blog/threat-researchers-notebook-nukerat)). Hunt for `w3wp.exe` starting `cmd.exe` or `powershell.exe` followed by an unsigned executable from `C:\Windows\Temp`, for `mspaint.exe` with an unusual parent or network connections, for `clr.dll` loaded by a process that does not normally use .NET, and for regular TLS connections without a server name from non-Windows processes ([ReversingLabs, 2026-12-23](https://www.reversinglabs.com/blog/threat-researchers-notebook-nukerat)). ReversingLabs also identified three modified versions that add persistence, credential theft, UAC bypasses and command and control over Dropbox ([ReversingLabs, 2026-12-23](https://www.reversinglabs.com/blog/threat-researchers-notebook-nukerat)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 53d4df07b5c1f8ac61bd5e27fe7de03238cf0c87: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -7 +7 @@ summary: >
… lets an unauthenticated attacker run code on any IIS host [-that serves-]{+serving+} classic ASP.NET on .NET Framework,[-which includes-] Exchange OWA, SharePoint and RD Web [-Access; Microsoft fixed-]{+Access included;+} it {+was fixed+} on [-2026-12-08 and-]{+2026-12-08,+} exploitation was reported from [-2026-12-09, CISA's KEV catalogue flags known ransomware campaign use,-]{+2026-12-09+} and [-Unit 42 reports ransomware deployed to an Exchange server through-]{+it has been used for ransomware. Hyper-V systems were not offered+} the [-flaw.-]{+update until 2026-12-23.+}
@@ -10 +10 @@ discovered_at: "2026-12-10T04:42:10Z"
updated_at: [-"2026-12-22T04:35:03Z"-]{+"2026-12-24T04:46:04Z"+}
@@ -18 +18 @@ immediate_action:
… update (4.8 at 4.8.4813.0 or later, 4.8.1 at 4.8.9366.0 or [-later)-]{+later, 4.8.10011.0 on Windows 11 26H2)+} and restart the server today, internet-facing hosts first (Exchange OWA, … machine keys and the secrets the application pool can read. {+Microsoft did not offer the update to Hyper-V systems until a 2026-12-23 correction, so confirm they received it.+}
@@ -22,2 +22,2 @@ sectors: [technology, public-sector]
… "product:microsoft-net-framework", "product:microsoft-windows-server-http-sys-iis", "tool:artex", "malware:sorry-ransomware", "malware:weaxor", "product:siemens-desigo-cc", "malware:winwatchdog", "product:siemens-sentron-powermanager", "malware:nemesiis-autohunt", "actor:evasive-panda", [-"actor:rubyserpent"]-]{+"actor:rubyserpent", "malware:nukerat"]+}
… T1685, T1574.001, T1136.001, T1222.001, T1595.001, T1105, T1003.001, T1003.002, T1003.004, T1003.005, [-T1110.002]-]{+T1110.002, T1055, T1071.001]+}
@@ -34 +34 @@ cves:
… security update, for example 4.8 at 4.8.4813.0 and 4.8.1 at [-4.8.9366.0;-]{+4.8.9366.0 (4.8.10011.0 on Windows 11 26H2);+} no fix listed for Windows Server 2012 and 2012 R2"
@@ -272,0 +273,4 @@ sources:
  {+- url: "https://www.reversinglabs.com/blog/threat-researchers-notebook-nukerat"+}
{+    publisher: "ReversingLabs"+}
{+    date: "2026-12-23"+}
{+    role: corroborating+}
@@ -274,0 +279,6 @@ evidence:
  {+- quote: "The December 2026 security updates that address this vulnerability were not being offered to Hyper-V systems."+}
{+    publisher: "Microsoft MSRC"+}
{+    source_url: "https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-142748"+}
{+  - quote: "Threat actors deployed NukeRAT through the NemesIIS vulnerability about a month after its public release on GitHub."+}
{+    publisher: "ReversingLabs"+}
{+    source_url: "https://www.reversinglabs.com/blog/threat-researchers-notebook-nukerat"+}
@@ -339 +349 @@ actions:
… WSUS), because the vulnerable components stay in memory until the [-restart."-]{+restart; check that Hyper-V systems received it, because Microsoft says they were not being offered it until a 2026-12-23 correction."+}
@@ -470,0 +481,8 @@ updates:
  {+- at: "2026-12-24T04:46:04Z"+}
{+    run_id: 2026-12-24T0355Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      Microsoft revised its record on 2026-12-23: the December 2026 update was not being offered to+}
{+      Hyper-V systems until it corrected the offering metadata. ReversingLabs reports that the open-source+}
{+      NukeRAT framework, whose server lets AI agents issue commands, was deployed through the flaw.+}
{+    fields: [actions, body, cves, entities, evidence, immediate_action, sources, summary, techniques]+}
@@ -476 +494 @@ Microsoft fixed CVE-2026-142748, a code injection in the ASP.NET runtime-compila
… added the flaw to its catalogue on 2026-12-09 ([CISA, 2026-12-09](https://www.cisa.gov/news-events/alerts/2026/12/09/cisa-adds-six-known-exploited-vulnerabilities-catalog)).[-As of 2026-12-15-] Huntress [-counts at least 3,722 impacted servers; on-]{+says that as of+} 2026-12-11 attackers had gone beyond the initial exploit on nearly a third {+of impacted servers+} ([Huntress, 2026-12-09](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet)). The commands Huntress studied searched for ASP.NET machine …
@@ -484 +502 @@ The fix needs a restart after the .NET Framework update: watchTowr lists 4.8 fix
… host with ASP.NET on .NET Framework today, internet-facing hosts first, {+confirm that Hyper-V systems received the update, which Microsoft did not offer them until a 2026-12-23 correction ([Microsoft MSRC, 2026-12-08](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-142748)),+} then check each host that was unpatched and reachable since [-2026-12-08, the date of the first exploitation Huntress observed-]{+2026-12-08+} ([Huntress, 2026-12-09](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet)), and rotate its machine keys and application secrets … 4.6.2 target, so only a later target helps ([AhnLab ASEC, [-2026-12-16](https://asec.ahnlab.com/en/97175/)), and CERT-EU adds removing ASP.NET where unneeded ([CERT-EU, 2026-12-09](https://cert.europa.eu/publications/security-advisories/2026-024)).-]{+2026-12-16](https://asec.ahnlab.com/en/97175/)).+}
@@ -606,0 +625,6 @@ Seqrite's analysis of one internet-exposed IIS server ties exploit requests on 2

{+## Update — 2026-12-24T04:46:04Z+}

{+Microsoft's revision of 2026-12-23 says the December 2026 security updates that fix … (51 words, whole in the current state above) … step for this correction; the rest should install them ([Microsoft MSRC, 2026-12-08](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-142748)).+}

{+ReversingLabs reports that NukeRAT, an open-source command-and-control framework published on GitHub on … (145 words, whole in the current state above) … credential theft, UAC bypasses and command and control over Dropbox ([ReversingLabs, 2026-12-23](https://www.reversinglabs.com/blog/threat-researchers-notebook-nukerat)).+}

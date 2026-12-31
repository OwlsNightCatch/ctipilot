# review entries/2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net.md against 2fa6ea32897234577429083bac346b7f1c0f298b for 2026-12-27T1406Z-audit: current state and every change whole; collapsed: sources 57/60, evidence 19/19, updates 14/15, sections 12/15 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-142748 (NemesIIS), Microsoft .NET Framework ASP.NET: unauthenticated code injection on IIS exploited within a day of the fix (CVSS 9.8)"
    5  headline: "NemesIIS: one unauthenticated request runs code on IIS with ASP.NET on .NET Framework; exploited, ransomware seen"
    6  summary: >
    7    CVE-2026-142748 (NemesIIS, CVSS 9.8) lets an unauthenticated attacker run code on any IIS host serving classic ASP.NET on .NET Framework, Exchange OWA, SharePoint and RD Web Access included; it was fixed on 2026-12-08, exploitation was reported from 2026-12-09 and it has been used for ransomware. Hyper-V systems were not offered the update until 2026-12-23.
    8    Patch and restart, then rotate machine keys, auto-generated ones included, and secrets on any host exposed since 2026-12-08 that cannot be shown clean, because the observed post-exploitation hunts for them.
    9  discovered_at: "2026-12-10T04:42:10Z"
   10  updated_at: "2026-12-27T15:05:03Z"
   11  event_date: "2026-12-08"
   12  run_id: 2026-12-10T0355Z-intel
   13  priority: critical
   14  immediate_action:
   15    title: "Patch and restart every IIS host with ASP.NET on .NET Framework, then rotate its secrets"
   16    action: >
   17      NemesIIS (CVE-2026-142748) is exploited: one unauthenticated request runs code on IIS hosts with ASP.NET on .NET
   18      Framework. Install the December .NET Framework update (4.7.4152.0, 4.8.4813.0 or 4.8.9366.0, by version) and
   19      restart every such server today, internet-facing hosts first, then rotate machine keys and secrets on any host
   20      that was reachable unpatched and cannot be shown clean.
   21  tags: [vulnerabilities, rce, pre-auth, zero-click, actively-exploited, cisa-kev, patch-available, ransomware]
   22  regions: [global, switzerland]
   23  sectors: [technology, public-sector]
   24  entities: ["product:microsoft-iis", "product:microsoft-net-framework", "product:microsoft-windows-server-http-sys-iis", "tool:artex", "malware:sorry-ransomware", "malware:weaxor", "product:siemens-desigo-cc", "malware:winwatchdog", "product:siemens-sentron-powermanager", "malware:nemesiis-autohunt", "actor:evasive-panda", "actor:rubyserpent", "malware:nukerat"]
   25  techniques: [T1190, T1059.001, T1059.003, T1552.001, T1552.004, T1552.005, T1505.003, T1068, T1496.001, T1053.005, T1047, T1486, T1620, T1127.001, T1685, T1574.001, T1136.001, T1222.001, T1595.001, T1105, T1003.001, T1003.002, T1003.004, T1003.005, T1110.002, T1055, T1071.001]
   26  affected_products: ["Microsoft .NET Framework", "Microsoft IIS", "Microsoft Windows Server (HTTP.sys/IIS)", "Siemens Desigo CC", "Siemens SENTRON Powermanager", "Siemens SIMATIC WinCC", "Siemens SiPass", "Siemens Siveillance Video", "Mitel MiVoice Connect"]
   27  cves:
   28    - id: CVE-2026-142748
   29      cvss: "9.8"
   30      epss: null
   31      type: rce
   32      vector: zero-click
   33      auth: pre-auth
   34      status: [exploited, cisa-kev, patch-available]
   35      affected: ".NET Framework 3.5, 4.6.2, 4.7, 4.7.1, 4.7.2, 4.8 and 4.8.1 where the vulnerable ASP.NET functionality is used; .NET 5 and later and .NET Core are not affected"
   36      fixed: "December 2026 .NET Framework security update, for example 4.8 at 4.8.4813.0 and 4.8.1 at 4.8.9366.0 (4.8.10011.0 on Windows 11 26H2); no fix listed for Windows Server 2012 and 2012 R2"
   37    - id: CVE-2026-145705
   38      cvss: "7.5"
   39      epss: null
   40      type: info-disclosure
   41      vector: zero-click
   42      auth: pre-auth
   43      status: [exploited, cisa-kev, patch-available, poc-public]
   44      affected: "Windows 10 1809, 21H2 and 22H2, Windows 11 24H2 to 26H2, Windows Server 2019, 2022 and 2025 with HTTP/2 or HTTP/3 enabled in HTTP.sys"
   45      fixed: "December 2026 Windows security update"
   46  sources:
        … 48 sources record(s) unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, lines 47-238
  239    - url: "https://www.scambs.gov.uk/news/councils-confirm-no-data-has-been-breached-following-national-microsoft-cyber-security-incident"
  240      publisher: "South Cambridgeshire District Council"
  241      date: "2026-12-14"
  242      role: corroborating
        … 3 sources record(s) unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, lines 243-254
  255    - url: "https://wowt.com/2026/12/22/cyberattack-omaha-douglas-county-was-ransomware-attack-officials-say/"
  256      publisher: "WOWT (6 News Omaha)"
  257      date: "2026-12-22"
  258      role: primary
  259    - url: "https://therecord.media/omaha-cyberattack-ransomware-nebraska"
  260      publisher: "The Record"
  261      date: "2026-12-23"
  262      role: corroborating
        … 6 sources record(s) unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, lines 263-286
  287  closed_sources: []
  288  evidence:
        … 19 evidence record(s) unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, lines 289-346
  347  verification: multi-source
  348  sourcing_note: "Microsoft owns the CVE record and fix and lists the flaw as exploited, as do NCSC-UK, CISA's catalogue and VulnCheck and Huntress telemetry; completed ransomware encryption rests on Unit 42's, Huntress's and Sophos's telemetry, and the SOCRadar, Hudson Rock, Infrawatch and Previdian counts come from attacker-held files or honeypot sensors, not victim confirmation. Etherscan's incident rests on its own status page, posted 2026-12-14 at 06:17 UTC."
  349  confidence: high
  350  references: []
  351  deep_dive: false
  352  deep_dive_category: null
  353  org_triage: null
  354  classification:
  355    reliability: A
  356    credibility: 1
  357  watchlist_hit: false
  358  actions:
  359    - "Install the December 2026 .NET Framework update (4.6.2 to 4.7.2: 4.7.4152.0; 4.8: 4.8.4813.0; 4.8.1: 4.8.9366.0; Windows 11 26H2: 4.8.10011.0) and restart every Windows server that runs ASP.NET on .NET Framework, internet-facing IIS first (Exchange OWA, SharePoint, RD Web Access, WSUS): the vulnerable components stay in memory until then. Check that Hyper-V systems received it, because Microsoft did not offer it to them until 2026-12-23."
  360    - "On each such host that was unpatched and reachable since 2026-12-08 and cannot be shown clean, rotate the ASP.NET machine keys, auto-generated ones included, and the connection-string and application secrets the application pool can read, then invalidate existing authentication sessions."
  361  updates:
  362  … 2026-12-11T04:38:24Z update: CISA's KEV catalogue now flags CVE-2026-142748 for known ransomware campaign use without saying what the flag rests on; the reports cited here are Bitdefender's attempted Mallox deployments, with no completed encryption reported by Bitdefender, and Huntress' domain-controller observation. In an Elastic lab test a cookie forged with a stolen machine key stayed accepted after the vulnerable entry path was disabled and failed only after key rotation, and CISA and Siemens say to rotate keys. Microsoft's record now lists the flaw as exploited, Elastic counts about 280 servers with exploitation activity among 630 reviewed, Siemens and Xerox report supplier impact, and Neuchâtel says its analyses during the outage found no compromise before it restored its sites.
  375  … 2026-12-12T04:32:43Z update: Microsoft says its analysts directly observed the agentic framework ARTEX in many NemesIIS attacks and publishes a host hunt and stopgaps for servers that cannot be patched yet, and Huntress counts at least 3,374 impacted servers as of 2026-12-11 22:31 UTC, dating the first exploitation it observed to 2026-12-08. Hudson Rock describes an exposed operator workspace listing 91 hostnames, 90 of them .gov; Previdian's honeypots log exploitation attempts and a public proof of concept exists for the separate IIS2Bleed flaw; Citrix says NetScaler ADC, Gateway and Console are not impacted and tells Virtual Apps and Desktops customers to apply the .NET Framework update; and the canton of Neuchâtel announced a second precautionary shutdown of its internet-facing services on 2026-12-11.
  388  … 2026-12-13T04:21:47Z update: Unit 42 reports ransomware delivered to an Exchange server through CVE-2026-142748 in a single exploit request, and Sophos reports Weaxor ransomware samples on 22 servers and says to replace auto-generated ASP.NET machine keys and invalidate sessions as well. SOCRadar and Hudson Rock describe a second operator's loaders and webshell-revival loop across hundreds of hosts, and watchTowr counts over 500 exploitation attempts in the first 24 hours.
  398  … 2026-12-13T15:22:34Z update: Infrawatch counts working web shells on 81 US government servers planted in under 13 hours, 45 of the 65 bodies are cities, counties and towns; Acronis sees at least eight operations using the exploit, including an EDR killer whose second stage runs only where the IIS application pool has administrator rights. Siemens says the fixes apply to Desigo CC V8 to V10, and Huntress has seen ransomware deployed on Windows Server 2012 R2 hosts.
  408  … 2026-12-14T04:23:30Z update: Unit 42 added to its brief on 2026-12-13 that an attacker on its honeypot broke the exploit path so every later attempt got HTTP 404 while the server stayed unpatched, so a host that stops answering NemesIIS probes is not necessarily patched, and that a miner persists through an ASP.NET start-up list. Sophos MDR reports ransomware 22 hours after the first exploit request, exploitation continuing where the December update was installed but not restarted or a December package was missing, and an encryptor run inside MSBuild.exe.
  419  … 2026-12-15T04:37:10Z update: Etherscan says a review after the NemesIIS and IIS2Bleed disclosures found exploitation on some of its servers, and Siemens added SENTRON Powermanager V8 to V10 to its affected products in SSA-774070 V1.2 on 2026-12-14.
  427  … 2026-12-16T04:48:28Z update: ESET describes a self-spreading worm that scans random /16 blocks of a chosen country on ports 80 and 443 and exploits the flaw on IIS servers; Censys adds that a 404 does not show a server is patched and ReversingLabs gives request markers for IIS logs; Trend Micro confirms a partner-portal data leak from one server compromised through the flaw.
  436  … 2026-12-17T04:36:45Z update: Microsoft revised its record for the separate IIS2Bleed flaw, HTTP.sys CVE-2026-145705, on 2026-12-16 to say it has reliable evidence of exploitation, and CISA added it to its Known Exploited Vulnerabilities catalogue the same day; Microsoft's 15 December update to its NemesIIS post adds the Autohunt worm's persistence and spread steps and the hunting signals for them.
  445  … 2026-12-18T04:39:28Z update: Luxembourg's Cyber Risk Evaluation Cell confirms a NemesIIS intrusion that moved from an internet-facing government server into the government network, ESET reports mass exploitation attempts, scanning from as early as four days before disclosure and at least three China-aligned groups, and Siemens (SSA-135195) and Mitel (MISA-2026-0016) list further affected industrial and telephony products.
  455  … 2026-12-19T04:51:55Z update: ReversingLabs's analysis of 24,657 compiled exploit DLLs shows attacks on other dormant WinSxS pages and adds on-disk and logging checks; Sophos MDR describes a hands-on intruder who hid behind opportunistic NemesIIS exploitation on the same IIS servers; and three Cambridgeshire councils and Omaha and Douglas County report outages with a public NemesIIS link, suspected for the councils.
  464  … 2026-12-20T15:28:34Z update: AhnLab ASEC published the flaw's root cause and says a compromised server's compilation cache must be deleted after patching, since the injected code runs again after a restart; Huntress's count rose to at least 3,722 servers by 2026-12-15 with machine-key theft attempts on Exchange; Etherscan dated the access to 9 to 11 December; Siemens's SSA-774070 (V1.2) also lists SiPass and Siveillance Video; Trend Micro's revised notice addresses partner-portal registrants.
  474  … 2026-12-21T04:22:11Z update: Lupovis reports files from an ARTEX operator's server in which every traceable entry used CVE-2026-142748, with an armed ESXi and Windows ransomware chain against an unnamed German company, whose launch of 15 December Lupovis says most likely timed out on the operator's own relay.
  482  … 2026-12-22T04:35:03Z update: JPCERT/CC reports AI agents attacking IIS servers in Japan through the flaw and a reconstructed intrusion that took under five hours, and Seqrite ties Sorry ransomware waves to the exploit requests through ASP.NET Application-log events and a hidden scheduled task that runs MSBuild as SYSTEM.
  491  … 2026-12-24T04:46:04Z update: Microsoft revised its record on 2026-12-23: the December 2026 update was not being offered to Hyper-V systems until it corrected the offering metadata. ReversingLabs reports that the open-source NukeRAT framework, whose server lets AI agents issue commands, was deployed through the flaw.
  499    - at: "2026-12-27T15:05:03Z"
  500      run_id: 2026-12-27T1406Z-audit
  501      type: update
  502      change:
  503        kind: action
  504        line: "On Windows Server 2016 and 2019 with .NET Framework 4.6.2 to 4.7.2, check for the fixed build 4.7.4152.0."
  505      summary: >
  506        Omaha and Douglas County, Nebraska, say the attack on their services was ransomware and that data
  507        was stolen; NemesIIS was the way in. Servers on .NET Framework 4.6.2 to 4.7.2, such as Windows
  508        Server 2016 and 2019, are fixed at 4.7.4152.0.
  509      fields: [actions, body, immediate_action, sources]
  510  migrated_from: null
  511  ---
  512  
  513  Microsoft fixed CVE-2026-142748, a code injection in the ASP.NET runtime-compilation pipeline of .NET Framework, on 2026-12-08: an unauthenticated attacker sends a crafted request to an ASP.NET application that allows runtime compilation, and the code runs with the permissions of the web application; .NET 5 and later and .NET Core are not affected ([Microsoft MSRC, 2026-12-08](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-142748)). CERT-EU says the chain uses `.aspx` files present on every standard Windows installation, so a server needs no custom ASP.NET site ([CERT-EU, 2026-12-09](https://cert.europa.eu/publications/security-advisories/2026-024)).
  514  
  515  NCSC-UK is aware of active exploitation ([NCSC-UK, 2026-12-09](https://www.ncsc.gov.uk/news/active-exploitation-of-vulnerability-affecting-microsoft-net-framework-aspnet)), CISA added the flaw to its catalogue on 2026-12-09 ([CISA, 2026-12-09](https://www.cisa.gov/news-events/alerts/2026/12/09/cisa-adds-six-known-exploited-vulnerabilities-catalog)). Huntress says that as of 2026-12-11 attackers had gone beyond the initial exploit on nearly a third of impacted servers ([Huntress, 2026-12-09](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet)). The commands Huntress studied searched for ASP.NET machine keys, connection strings, credentials and API secrets ([Huntress, 2026-12-09](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet)).
  516  
  517  The fix needs a restart after the .NET Framework update: watchTowr lists 4.8 fixed at 4.8.4813.0 and 4.8.1 at 4.8.9366.0 ([watchTowr, 2026-12-08](https://watchtowr.com/intelligence/nemesiis-microsoft-iis-remote-code-execution-cve-2026-142748/)), and Huntress says vulnerable components stay in memory until restart ([Huntress, 2026-12-09](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet)). CERT-EU lists no fix for Windows Server 2012 and 2012 R2 and recommends isolating or decommissioning those IIS servers ([CERT-EU, 2026-12-09](https://cert.europa.eu/publications/security-advisories/2026-024)).
  518  
  519  **Exposure:** every IIS host serving classic ASP.NET on .NET Framework 3.5 or 4.6.2 to 4.8.1 is in scope: CERT-EU names Exchange Server and SharePoint Server ([CERT-EU, 2026-12-09](https://cert.europa.eu/publications/security-advisories/2026-024)), and Huntress relays reports naming Outlook on the web, RD Web Access and WSUS ([Huntress, 2026-12-09](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet)). watchTowr reports that exploitation is believed to need legacy path handling ([watchTowr, 2026-12-08](https://watchtowr.com/intelligence/nemesiis-microsoft-iis-remote-code-execution-cve-2026-142748/)), which Huntress says is on in a default web.config and for applications targeting a framework older than 4.6.2 ([Huntress, 2026-12-09](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet)). The canton of Neuchâtel took its internet-exposed services offline on 2026-12-09 as a precaution after alerts of critical web-publishing server flaws ([Canton of Neuchâtel, 2026-12-09](https://www.ne.ch/communiques-de-presse/vulnerabilite-majeure-sur-les-serveurs-de-publication-web-le-canton-de-neuchatel-prend-des-mesures-preventives)).
  520  
  521  **Detection:** process lineage first: the IIS worker process (`w3wp.exe`) starting the Visual Basic compiler twice per compile, or starting `cmd.exe` with output redirected to a temp file, then discovery tools ([Huntress, 2026-12-09](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet)). Check persistence artifacts (unexpected `.aspx` or script files under web roots, new accounts, scheduled tasks, IIS modules, Defender exclusions) and requests from the server to cloud instance-metadata endpoints ([Huntress, 2026-12-09](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet)). In web logs CERT-EU suggests long URL paths with directory-traversal sequences, cookieless session tokens and encoded Unicode quotation marks, with false positives expected ([CERT-EU, 2026-12-09](https://cert.europa.eu/publications/security-advisories/2026-024)). HTTP status codes do not reliably show whether an exploit worked, and a 404 or 400 on a crafted path does not by itself show a server is patched ([Huntress, 2026-12-09](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet)). After patching a compromised host, copy its ASP.NET compilation cache as evidence, then delete it: an injected DLL left there runs again after a restart ([AhnLab ASEC, 2026-12-16](https://asec.ahnlab.com/en/97175/)).
  522  
  523  **Defender takeaway:** patch and restart every IIS host with ASP.NET on .NET Framework today, internet-facing hosts first, confirm that Hyper-V systems received the update, which Microsoft did not offer them until a 2026-12-23 correction ([Microsoft MSRC, 2026-12-08](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-142748)), then check each host that was unpatched and reachable since 2026-12-08 ([Huntress, 2026-12-09](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet)), and rotate its machine keys and application secrets where exposure cannot be excluded ([CERT-EU, 2026-12-09](https://cert.europa.eu/publications/security-advisories/2026-024)). Where a host cannot be patched today, Huntress lists disabling legacy path handling, targeting .NET Framework 4.6.2 or later and WAF rules as stopgaps ([Huntress, 2026-12-09](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet)), though AhnLab ASEC says legacy handling still applies at a 4.6.2 target, so only a later target helps ([AhnLab ASEC, 2026-12-16](https://asec.ahnlab.com/en/97175/)).
  524  
  525  ## Update — 2026-12-11T04:38:24Z   … unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, 486 words, lines 525-538
  539  ## Update — 2026-12-12T04:32:43Z   … unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, 601 words, lines 539-554
  555  ## Update — 2026-12-13T04:21:47Z   … unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, 664 words, lines 555-568
  569  ## Update — 2026-12-13T15:22:34Z   … unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, 364 words, lines 569-576
  577  ## Update — 2026-12-14T04:23:30Z   … unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, 468 words, lines 577-586
  587  ## Update — 2026-12-15T04:37:10Z   … unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, 130 words, lines 587-592
  593  ## Update — 2026-12-16T04:48:28Z   … unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, 329 words, lines 593-600
  601  ## Update — 2026-12-17T04:36:45Z   … unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, 203 words, lines 601-606
  607  ## Update — 2026-12-18T04:39:28Z
  608  
  609  Luxembourg's Cyber Risk Evaluation Cell stated on 2026-12-15 that an attacker exploited NemesIIS on the evening of 2026-12-09 to compromise an internet-facing server of a government department, the General Inspectorate of Social Security, reached other administration servers from it and then a technical server on the government's IT network; it says GOVCERT, CTIE and IGSS isolated the affected systems, analysed them and reinstalled the servers ([Luxembourg CERC, 2026-12-15](https://infocrise.public.lu/en/actualites/2026/la-cerc-salue-la-reactivite-face-aux-vulnerabilites-php1.html)).
  610  
  611  ESET Research reports mass exploitation attempts in the week from 2026-12-09 and says scans for vulnerable IIS servers began as early as 2026-12-04, four days before Microsoft's disclosure, through an operational relay box network shared by several China-aligned actors ([ESET Research, 2026-12-16](https://www.eset.com/blog/en/research/iis-servers-siege-week-nemesiis-exploitation/)). It saw at least three China-aligned groups, among them Evasive Panda, RubySerpent and a ShadowPad-related cluster, attempting the flaw against organisations in sensitive sectors, and says Evasive Panda compromised targets in dozens of countries first and followed up only on in-scope geographies ([ESET Research, 2026-12-16](https://www.eset.com/blog/en/research/iis-servers-siege-week-nemesiis-exploitation/)). Its Dutch SOC saw one web shell in the six weeks before disclosure and 91 web shells on 48 servers in the 16 hours after, and ESET also saw attackers stealing ASP.NET machine keys ([ESET Research, 2026-12-16](https://www.eset.com/blog/en/research/iis-servers-siege-week-nemesiis-exploitation/)).
  612  
  613  Siemens' SSA-135195 of 2026-12-17 adds products beyond Desigo CC and SENTRON, among them COMOS Web, WinCC WebNavigator, SIMATIC BRAUMAT and several SIMATIC IPC models, with the IPC models also listed for CVE-2026-145705 and CVE-2026-105519 ([Siemens ProductCERT, 2026-12-17](https://cert-portal.siemens.com/productcert/html/ssa-135195.html)). For all three flaws it says to install the latest Windows and .NET updates and to restrict network access to the IIS web server to trusted networks and hosts; for CVE-2026-105519 and CVE-2026-142748 it adds restricting access to the affected IIS web applications to trusted networks and hosts until then; and for CVE-2026-145705 it says to rotate secrets such as ASP.NET machine keys and database credentials where configuration data may have been exposed, because installing the update does not invalidate compromised credentials or keys, and to consider turning HTTP/2 and HTTP/3 off in HTTP.sys, which may affect dependent applications ([Siemens ProductCERT, 2026-12-17](https://cert-portal.siemens.com/productcert/html/ssa-135195.html)). Mitel's advisory MISA-2026-0016 of 2026-12-17 considers every Windows system hosting Mitel products affected by CVE-2026-145705 and CVE-2026-105519, says Mitel is investigating CVE-2026-142748 for products running on Windows Servers and lists MiVoice Connect R20.0 SP2 and earlier, CMG, InAttend, Virtual Reception, OpenScape SESAP, MiContact Center Business and Enterprise and Mitel CX as affected, and says Linux-based products are not affected ([Mitel, 2026-12-17](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0016)).
  614  
  615  ## Update — 2026-12-19T04:51:55Z
  616  
  617  ReversingLabs analysed 24,657 compiled exploit DLLs collected between 2026-12-09 and 2026-12-17 from the Temporary ASP.NET Files folder. The exploit has ASP.NET copy the attacker's code into the compiled class name, so each DLL keeps the executed code and its compile time even where IIS logs show nothing, and one DLL records one successful exploit request, not one victim ([ReversingLabs, 2026-12-18](https://www.reversinglabs.com/blog/threat-researchers-notebook-what-24000-compiled-exploitation-dlls-reveal-about-nemesiis-attacks)). About 24% are probes, 35% command execution, 23% theft of environment secrets and configuration files, 12% reading back command output and 5% payload delivery (webshells, a miner and the Sorry ransomware deployer). Most target one old administration page in the Windows component store, but almost all of 614 more target other dormant WinSxS pages, mostly logon and console pages and RD Web Access components, and ReversingLabs says attackers are not limited to the first page ([ReversingLabs, 2026-12-18](https://www.reversinglabs.com/blog/threat-researchers-notebook-what-24000-compiled-exploitation-dlls-reveal-about-nemesiis-attacks)).
  618  
  619  ReversingLabs advises checking the Temporary ASP.NET Files folder for App_Web DLLs compiled since 2026-12-08 whose class name carries VB.NET code before the WinSxS page path, a check it says finds over 99% of its DLLs; enabling IIS Enhanced Logging, because default logging does not capture stolen data or response headers; and alerting on w3wp.exe starting cmd.exe, powershell.exe, wscript.exe or MSBuild.exe ([ReversingLabs, 2026-12-18](https://www.reversinglabs.com/blog/threat-researchers-notebook-what-24000-compiled-exploitation-dlls-reveal-about-nemesiis-attacks)).
  620  
  621  Sophos MDR describes one customer whose IIS servers took two unrelated sets of activity in a week: opportunistic NemesIIS exploiters that stopped at reconnaissance, and a hands-on intruder whose 360 NemesIIS requests all failed and who then used SQL injection against a custom web application, reached the database server, collected the SAM and SECURITY hives from a domain controller and kept a tunnel in a QEMU virtual machine; responders rotated KRBTGT twice ([Sophos, 2026-12-18](https://www.sophos.com/en-us/blog/the-nemesiis-case-that-wasnt)). Sophos separated the two by matching the time of each exploit compile and command in the process journal to the IIS requests in flight, and notes that IIS does not log request bodies by default, so the injection payloads appeared only once the intruder switched to GET requests ([Sophos, 2026-12-18](https://www.sophos.com/en-us/blog/the-nemesiis-case-that-wasnt)).
  622  
  623  Two local-government outages now carry a public NemesIIS link. Crypto Briefing, relaying The Register, reports that Huntingdonshire, South Cambridgeshire and Cambridge City councils, which run shared systems, disconnected them after a critical Microsoft alert about NemesIIS, and that it is not known whether attackers reached the councils' systems ([Crypto Briefing, 2026-12-18](https://cryptobriefing.com/cambridgeshire-councils-nemesiis-service-disruption/)). South Cambridgeshire's own page speaks of a national Microsoft cyber-security incident and says the three councils confirmed that no data was breached ([South Cambridgeshire, 2026-12-14](https://www.scambs.gov.uk/news/councils-confirm-no-data-has-been-breached-following-national-microsoft-cyber-security-incident)), and Cambridge City still had some services unavailable on 2026-12-18 ([Cambridge City, 2026-12-10](https://www.cambridge.gov.uk/updates/2026/12/10/technical-issues-affecting-systems)); neither page names the flaw. In Omaha and Douglas County, KMTV reports that DOTComm, the technology agency for both, identified the vulnerability behind the cyberattack as NemesIIS ([KMTV, 2026-12-17](https://www.3newsnow.com/news/local-news/officials-identify-security-flaw-behind-cyberattack-that-disrupted-omaha-douglas-county-services)), and WOWT reports officials confirmed a cyberattack and a criminal investigation ([WOWT, 2026-12-16](https://wowt.com/2026/12/16/omaha-douglas-county-work-restore-services-after-cyberattack)).
  624  
  625  ## Update — 2026-12-20T15:28:34Z   … unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, 371 words, lines 625-632
  633  ## Update — 2026-12-21T04:22:11Z   … unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, 392 words, lines 633-640
  641  ## Update — 2026-12-22T04:35:03Z   … unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, 297 words, lines 641-646
  647  ## Update — 2026-12-24T04:46:04Z   … unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, 187 words, lines 647-652
  653  ## Update — 2026-12-27T15:05:03Z
  654  
  655  Omaha and Douglas County, Nebraska, say the attack on their services was ransomware and that data was stolen. Their IT provider's chief information officer says the attackers used NemesIIS to reach the network that city and county share ([WOWT, 2026-12-22](https://wowt.com/2026/12/22/cyberattack-omaha-douglas-county-was-ransomware-attack-officials-say/)). It took down all government internet and phone networks and police systems, and INC Ransom claims it ([The Record, 2026-12-23](https://therecord.media/omaha-cyberattack-ransomware-nebraska)).
  656  
  657  Servers on .NET Framework 4.6.2 to 4.7.2, such as Windows Server 2016 and 2019, are fixed at 4.7.4152.0 ([Microsoft MSRC, 2026-12-08](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-142748)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 2fa6ea32897234577429083bac346b7f1c0f298b: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -10 +10 @@ discovered_at: "2026-12-10T04:42:10Z"
updated_at: [-"2026-12-24T04:46:04Z"-]{+"2026-12-27T15:05:03Z"+}
@@ -17,2 +17,4 @@ immediate_action:
    NemesIIS (CVE-2026-142748) is [-exploited against-]{+exploited: one unauthenticated request runs code on+} IIS hosts [-running-]{+with+} ASP.NET on .NET
    [-Framework, within a day of Microsoft's 2026-12-08 fix; one unauthenticated request runs code, and Huntress sees the commands search for machine keys, connection strings and credentials.-]{+Framework.+} Install the December .NET Framework update [-(4.8 at-]{+(4.7.4152.0,+} 4.8.4813.0 or [-later, 4.8.1 at 4.8.9366.0 or later, 4.8.10011.0 on Windows 11 26H2)-]{+4.8.9366.0, by version)+} and
    restart [-the-]{+every such+} server today, internet-facing hosts [-first (Exchange OWA, SharePoint, RD Web Access, WSUS),-]{+first, then rotate machine keys+} and {+secrets+} on any host
    that was[-unpatched and-] reachable [-since 2026-12-08-]{+unpatched+} and cannot be shown [-clean rotate the machine keys and the secrets the application pool can read. Microsoft did not offer the update to Hyper-V systems until a 2026-12-23 correction, so confirm they received it.-]{+clean.+}
@@ -237 +239 @@ sources:
  - url: [-"https://www.scambs.gov.uk/update-on-cyber-security-incident-affecting-council-services"-]{+"https://www.scambs.gov.uk/news/councils-confirm-no-data-has-been-breached-following-national-microsoft-cyber-security-incident"+}
@@ -239 +241 @@ sources:
    date: [-"2026-12-10"-]{+"2026-12-14"+}
@@ -252,0 +255,8 @@ sources:
  {+- url: "https://wowt.com/2026/12/22/cyberattack-omaha-douglas-county-was-ransomware-attack-officials-say/"+}
{+    publisher: "WOWT (6 News Omaha)"+}
{+    date: "2026-12-22"+}
{+    role: primary+}
{+  - url: "https://therecord.media/omaha-cyberattack-ransomware-nebraska"+}
{+    publisher: "The Record"+}
{+    date: "2026-12-23"+}
{+    role: corroborating+}
@@ -349 +359 @@ actions:
  - "Install the December 2026 .NET Framework update {+(4.6.2 to 4.7.2: 4.7.4152.0; 4.8: 4.8.4813.0; 4.8.1: 4.8.9366.0; Windows 11 26H2: 4.8.10011.0)+} and restart every Windows server that runs ASP.NET on .NET Framework, internet-facing IIS first (Exchange OWA, SharePoint, RD Web Access, [-WSUS), because-]{+WSUS):+} the vulnerable components stay in memory until [-the restart; check-]{+then. Check+} that Hyper-V systems received it, because Microsoft [-says they were-]{+did+} not [-being offered-]{+offer+} it {+to them+} until [-a 2026-12-23 correction."-]{+2026-12-23."+}
@@ -488,0 +499,11 @@ updates:
  {+- at: "2026-12-27T15:05:03Z"+}
{+    run_id: 2026-12-27T1406Z-audit+}
{+    type: update+}
{+    change:+}
{+      kind: action+}
{+      line: "On Windows Server 2016 and 2019 with .NET Framework 4.6.2 to 4.7.2, check for the fixed build 4.7.4152.0."+}
{+    summary: >+}
{+      Omaha and Douglas County, Nebraska, say the attack on their services was ransomware and that data+}
{+      was stolen; NemesIIS was the way in. Servers on .NET Framework 4.6.2 to 4.7.2, such as Windows+}
{+      Server 2016 and 2019, are fixed at 4.7.4152.0.+}
{+    fields: [actions, body, immediate_action, sources]+}
@@ -592 +613 @@ ESET Research reports mass exploitation attempts in the week from 2026-12-09 and
… on Windows Servers and lists MiVoice Connect R20.0 SP2 and [-earlier-]{+earlier, CMG, InAttend, Virtual Reception, OpenScape SESAP, MiContact Center Business and Enterprise and Mitel CX+} as affected, and says Linux-based products are not affected ([Mitel, …
@@ -602 +623 @@ Sophos MDR describes one customer whose IIS servers took two unrelated sets of a
… ([Crypto Briefing, 2026-12-18](https://cryptobriefing.com/cambridgeshire-councils-nemesiis-service-disruption/)). South Cambridgeshire's own page speaks of a [-global-]{+national+} Microsoft cyber-security incident [-and, in its 17 December update,-]{+and+} says {+the three councils confirmed that+} no[-personal-] data was breached ([South Cambridgeshire, [-2026-12-10](https://www.scambs.gov.uk/update-on-cyber-security-incident-affecting-council-services)),-]{+2026-12-14](https://www.scambs.gov.uk/news/councils-confirm-no-data-has-been-breached-following-national-microsoft-cyber-security-incident)),+} and Cambridge City still had some services unavailable on 2026-12-18 …
@@ -630,0 +652,6 @@ ReversingLabs reports that NukeRAT, an open-source command-and-control framework

{+## Update — 2026-12-27T15:05:03Z+}

{+Omaha and Douglas County, Nebraska, say the attack on their services was … (60 words, whole in the current state above) … networks and police systems, and INC Ransom claims it ([The Record, 2026-12-23](https://therecord.media/omaha-cyberattack-ransomware-nebraska)).+}

{+Servers on .NET Framework 4.6.2 to 4.7.2, such as Windows Server 2016 and 2019, are fixed at 4.7.4152.0 ([Microsoft MSRC, 2026-12-08](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-142748)).+}

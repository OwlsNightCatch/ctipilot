# review entries/2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net.md against a34395d0dccc3a5acd60aab2b8928286e7ff39fe for 2026-12-18T0355Z-intel: current state and every change whole; collapsed: sources 42/46, evidence 16/16, updates 8/9, sections 8/9 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-142748 (NemesIIS), Microsoft .NET Framework ASP.NET: unauthenticated code injection on IIS exploited within a day of the fix (CVSS 9.8)"
    5  headline: "NemesIIS: one unauthenticated request runs code on IIS with ASP.NET on .NET Framework; exploited, ransomware seen"
    6  summary: >
    7    CVE-2026-142748 (NemesIIS, CVSS 9.8) lets an unauthenticated attacker run code on any IIS host that serves classic ASP.NET on .NET Framework, which includes Exchange OWA, SharePoint and RD Web Access; Microsoft fixed it on 2026-12-08 and exploitation was reported from 2026-12-09, CISA's KEV catalogue flags known ransomware campaign use, and Unit 42 reports ransomware deployed to an Exchange server through the flaw.
    8    Patch and restart, then rotate machine keys, auto-generated ones included, and secrets on any host exposed since 2026-12-08 that cannot be shown clean, because the observed post-exploitation hunts for them.
    9  discovered_at: "2026-12-10T04:42:10Z"
   10  updated_at: "2026-12-18T04:39:28Z"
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
   24  affected_products: ["Microsoft .NET Framework", "Microsoft IIS", "Microsoft Windows Server (HTTP.sys/IIS)", "Siemens Desigo CC", "Siemens SENTRON Powermanager", "Siemens SIMATIC WinCC", "Mitel MiVoice Connect"]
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
        … 42 sources record(s) unchanged since a34395d0dccc3a5acd60aab2b8928286e7ff39fe, lines 45-212
  213    - url: "https://infocrise.public.lu/en/actualites/2026/la-cerc-salue-la-reactivite-face-aux-vulnerabilites-php1.html"
  214      publisher: "Luxembourg government, Cyber Risk Evaluation Cell (CERC)"
  215      date: "2026-12-15"
  216      role: corroborating
  217    - url: "https://www.eset.com/blog/en/research/iis-servers-siege-week-nemesiis-exploitation/"
  218      publisher: "ESET Research"
  219      date: "2026-12-16"
  220      role: corroborating
  221    - url: "https://cert-portal.siemens.com/productcert/html/ssa-135195.html"
  222      publisher: "Siemens ProductCERT (SSA-135195)"
  223      date: "2026-12-17"
  224      role: corroborating
  225    - url: "https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0016"
  226      publisher: "Mitel (MISA-2026-0016)"
  227      date: "2026-12-17"
  228      role: corroborating
  229  closed_sources: []
  230  evidence:
        … 16 evidence record(s) unchanged since a34395d0dccc3a5acd60aab2b8928286e7ff39fe, lines 231-279
  280  verification: multi-source
  281  sourcing_note: "Microsoft owns the CVE record and fix and lists the flaw as exploited, as do NCSC-UK, CISA's catalogue and VulnCheck and Huntress telemetry; completed ransomware encryption rests on Unit 42's, Huntress's and Sophos's telemetry, and the SOCRadar, Hudson Rock, Infrawatch and Previdian counts come from attacker-held files or honeypot sensors, not victim confirmation. Etherscan's incident rests on its own status page, posted 2026-12-14 at 06:17 UTC."
  282  confidence: high
  283  references: []
  284  deep_dive: false
  285  deep_dive_category: null
  286  org_triage: null
  287  classification:
  288    reliability: A
  289    credibility: 1
  290  watchlist_hit: false
  291  actions:
  292    - "Install the December 2026 .NET Framework update and restart every Windows server that runs ASP.NET on .NET Framework, internet-facing IIS first (Exchange OWA, SharePoint, RD Web Access, WSUS), because the vulnerable components stay in memory until the restart."
  293    - "On each such host that was unpatched and reachable since 2026-12-08 and cannot be shown clean, rotate the ASP.NET machine keys, auto-generated ones included, and the connection-string and application secrets the application pool can read, then invalidate existing authentication sessions."
  294  updates:
  295  … 2026-12-11T04:38:24Z update: CISA's KEV catalogue now flags CVE-2026-142748 for known ransomware campaign use without saying what the flag rests on; the reports cited here are Bitdefender's attempted Mallox deployments, with no completed encryption reported by Bitdefender, and Huntress' domain-controller observation. In an Elastic lab test a cookie forged with a stolen machine key stayed accepted after the vulnerable entry path was disabled and failed only after key rotation, and CISA and Siemens say to rotate keys. Microsoft's record now lists the flaw as exploited, Elastic counts about 280 servers with exploitation activity among 630 reviewed, Siemens and Xerox report supplier impact, and Neuchâtel says its analyses during the outage found no compromise before it restored its sites.
  308  … 2026-12-12T04:32:43Z update: Microsoft says its analysts directly observed the agentic framework ARTEX in many NemesIIS attacks and publishes a host hunt and stopgaps for servers that cannot be patched yet, and Huntress counts at least 3,374 impacted servers as of 2026-12-11 22:31 UTC, dating the first exploitation it observed to 2026-12-08. Hudson Rock describes an exposed operator workspace listing 91 hostnames, 90 of them .gov; Previdian's honeypots log exploitation attempts and a public proof of concept exists for the separate IIS2Bleed flaw; Citrix says NetScaler ADC, Gateway and Console are not impacted and tells Virtual Apps and Desktops customers to apply the .NET Framework update; and the canton of Neuchâtel announced a second precautionary shutdown of its internet-facing services on 2026-12-11.
  321  … 2026-12-13T04:21:47Z update: Unit 42 reports ransomware delivered to an Exchange server through CVE-2026-142748 in a single exploit request, and Sophos reports Weaxor ransomware samples on 22 servers and says to replace auto-generated ASP.NET machine keys and invalidate sessions as well. SOCRadar and Hudson Rock describe a second operator's loaders and webshell-revival loop across hundreds of hosts, and watchTowr counts over 500 exploitation attempts in the first 24 hours.
  331  … 2026-12-13T15:22:34Z update: Infrawatch counts working web shells on 81 US government servers planted in under 13 hours, 45 of the 65 bodies are cities, counties and towns; Acronis sees at least eight operations using the exploit, including an EDR killer whose second stage runs only where the IIS application pool has administrator rights. Siemens says the fixes apply to Desigo CC V8 to V10, and Huntress has seen ransomware deployed on Windows Server 2012 R2 hosts.
  341  … 2026-12-14T04:23:30Z update: Unit 42 added to its brief on 2026-12-13 that an attacker on its honeypot broke the exploit path so every later attempt got HTTP 404 while the server stayed unpatched, so a host that stops answering NemesIIS probes is not necessarily patched, and that a miner persists through an ASP.NET start-up list. Sophos MDR reports ransomware 22 hours after the first exploit request, exploitation continuing where the December update was installed but not restarted or a December package was missing, and an encryptor run inside MSBuild.exe.
  352  … 2026-12-15T04:37:10Z update: Etherscan says a review after the NemesIIS and IIS2Bleed disclosures found exploitation on some of its servers, and Siemens added SENTRON Powermanager V8 to V10 to its affected products in SSA-774070 V1.2 on 2026-12-14.
  360  … 2026-12-16T04:48:28Z update: ESET describes a self-spreading worm that scans random /16 blocks of a chosen country on ports 80 and 443 and exploits the flaw on IIS servers; Censys adds that a 404 does not show a server is patched and ReversingLabs gives request markers for IIS logs; Trend Micro confirms a partner-portal data leak from one server compromised through the flaw.
  369  … 2026-12-17T04:36:45Z update: Microsoft revised its record for the separate IIS2Bleed flaw, HTTP.sys CVE-2026-145705, on 2026-12-16 to say it has reliable evidence of exploitation, and CISA added it to its Known Exploited Vulnerabilities catalogue the same day; Microsoft's 15 December update to its NemesIIS post adds the Autohunt worm's persistence and spread steps and the hunting signals for them.
  378    - at: "2026-12-18T04:39:28Z"
  379      run_id: 2026-12-18T0355Z-intel
  380      type: update
  381      summary: >
  382        Luxembourg's Cyber Risk Evaluation Cell confirms a NemesIIS intrusion that moved from an
  383        internet-facing government server into the government network, ESET reports mass exploitation
  384        attempts, scanning from as early as four days before disclosure and at least three China-aligned
  385        groups, and Siemens (SSA-135195) and Mitel (MISA-2026-0016) list further affected industrial and
  386        telephony products.
  387      fields: [affected_products, entities, sources]
  388  migrated_from: null
  389  ---
  390  
  391  Microsoft fixed CVE-2026-142748, a code injection in the ASP.NET runtime-compilation pipeline of .NET Framework, on 2026-12-08: an unauthenticated attacker sends a crafted request to an ASP.NET application that allows runtime compilation, and the code runs with the permissions of the web application; .NET 5 and later and .NET Core are not affected ([Microsoft MSRC, 2026-12-08](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-142748)). CERT-EU says the chain uses `.aspx` files present on every standard Windows installation, so a server needs no custom ASP.NET site ([CERT-EU, 2026-12-09](https://cert.europa.eu/publications/security-advisories/2026-024)).
  392  
  393  NCSC-UK is aware of active exploitation ([NCSC-UK, 2026-12-09](https://www.ncsc.gov.uk/news/active-exploitation-of-vulnerability-affecting-microsoft-net-framework-aspnet)), CISA added the flaw to its catalogue on 2026-12-09 ([CISA, 2026-12-09](https://www.cisa.gov/news-events/alerts/2026/12/09/cisa-adds-six-known-exploited-vulnerabilities-catalog)). As of 2026-12-11 22:31 UTC Huntress counts at least 3,374 impacted servers, with new compromises down from a peak of about 145 an hour on the evening of 2026-12-09 to about three an hour by the afternoon of 2026-12-11, and on nearly a third attackers went beyond the initial exploit ([Huntress, 2026-12-09](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet)). The commands Huntress studied searched for ASP.NET machine keys, connection strings, credentials and API secrets ([Huntress, 2026-12-09](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet)).
  394  
  395  The fix needs a restart after the .NET Framework update: watchTowr lists 4.8 fixed at 4.8.4813.0 and 4.8.1 at 4.8.9366.0 ([watchTowr, 2026-12-08](https://watchtowr.com/intelligence/nemesiis-microsoft-iis-remote-code-execution-cve-2026-142748/)), and Huntress says vulnerable components stay in memory until restart ([Huntress, 2026-12-09](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet)). CERT-EU lists no fix for Windows Server 2012 and 2012 R2 and recommends isolating or decommissioning those IIS servers ([CERT-EU, 2026-12-09](https://cert.europa.eu/publications/security-advisories/2026-024)). The same advisory covers IIS2Bleed (CVE-2026-145705, CVSS 7.5), a `web.config` leak through HTTP/2 or HTTP/3 range requests ([CERT-EU, 2026-12-09](https://cert.europa.eu/publications/security-advisories/2026-024)).
  396  
  397  **Exposure:** every IIS host serving classic ASP.NET on .NET Framework 3.5 or 4.6.2 to 4.8.1 is in scope: CERT-EU names Exchange Server and SharePoint Server ([CERT-EU, 2026-12-09](https://cert.europa.eu/publications/security-advisories/2026-024)), and Huntress relays reports naming Outlook on the web, RD Web Access and WSUS ([Huntress, 2026-12-09](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet)). Huntress and watchTowr report that exploitation is believed to need legacy path handling, on in a default web.config and for applications targeting a framework older than 4.6.2 ([Huntress, 2026-12-09](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); [watchTowr, 2026-12-08](https://watchtowr.com/intelligence/nemesiis-microsoft-iis-remote-code-execution-cve-2026-142748/)). The canton of Neuchâtel took its internet-exposed services offline on 2026-12-09 as a precaution after alerts of critical web-publishing server flaws ([Canton of Neuchâtel, 2026-12-09](https://www.ne.ch/communiques-de-presse/vulnerabilite-majeure-sur-les-serveurs-de-publication-web-le-canton-de-neuchatel-prend-des-mesures-preventives)).
  398  
  399  **Detection:** process lineage first: the IIS worker process (`w3wp.exe`) starting the Visual Basic compiler twice per compile, or starting `cmd.exe` with output redirected to a temp file, then discovery tools ([Huntress, 2026-12-09](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet)). Check persistence artifacts (unexpected `.aspx` or script files under web roots, new accounts, scheduled tasks, IIS modules, Defender exclusions) and requests from the server to cloud instance-metadata endpoints ([Huntress, 2026-12-09](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet)). In web logs CERT-EU suggests long URL paths with directory-traversal sequences, cookieless session tokens and encoded Unicode quotation marks, with false positives expected ([CERT-EU, 2026-12-09](https://cert.europa.eu/publications/security-advisories/2026-024)). HTTP status codes do not reliably show whether an exploit worked, and a 404 or 400 on a crafted path does not by itself show a server is patched ([Huntress, 2026-12-09](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet)).
  400  
  401  **Defender takeaway:** patch and restart every IIS host with ASP.NET on .NET Framework today, internet-facing hosts first, then check each host that was unpatched and reachable since 2026-12-08, because Huntress counts impacted servers from the first exploitation it observed, on 2026-12-08 ([Huntress, 2026-12-09](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet)), and rotate its machine keys and application secrets where exposure cannot be excluded ([CERT-EU, 2026-12-09](https://cert.europa.eu/publications/security-advisories/2026-024)). Where a host cannot be patched today, Huntress lists disabling legacy path handling, targeting .NET Framework 4.6.2 or later and WAF rules as stopgaps ([Huntress, 2026-12-09](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet)), and CERT-EU adds removing ASP.NET where unneeded ([CERT-EU, 2026-12-09](https://cert.europa.eu/publications/security-advisories/2026-024)).
  402  
  403  ## Update — 2026-12-11T04:38:24Z   … unchanged since a34395d0dccc3a5acd60aab2b8928286e7ff39fe, 535 words, lines 403-416
  417  ## Update — 2026-12-12T04:32:43Z   … unchanged since a34395d0dccc3a5acd60aab2b8928286e7ff39fe, 643 words, lines 417-432
  433  ## Update — 2026-12-13T04:21:47Z   … unchanged since a34395d0dccc3a5acd60aab2b8928286e7ff39fe, 682 words, lines 433-446
  447  ## Update — 2026-12-13T15:22:34Z   … unchanged since a34395d0dccc3a5acd60aab2b8928286e7ff39fe, 384 words, lines 447-454
  455  ## Update — 2026-12-14T04:23:30Z   … unchanged since a34395d0dccc3a5acd60aab2b8928286e7ff39fe, 520 words, lines 455-464
  465  ## Update — 2026-12-15T04:37:10Z   … unchanged since a34395d0dccc3a5acd60aab2b8928286e7ff39fe, 144 words, lines 465-470
  471  ## Update — 2026-12-16T04:48:28Z   … unchanged since a34395d0dccc3a5acd60aab2b8928286e7ff39fe, 341 words, lines 471-478
  479  ## Update — 2026-12-17T04:36:45Z   … unchanged since a34395d0dccc3a5acd60aab2b8928286e7ff39fe, 228 words, lines 479-484
  485  ## Update — 2026-12-18T04:39:28Z
  486  
  487  Luxembourg's Cyber Risk Evaluation Cell stated on 2026-12-15 that an attacker exploited NemesIIS on the evening of 2026-12-09 to compromise an internet-facing server of a government department, the General Inspectorate of Social Security, reached other administration servers from it and then a technical server on the government's IT network; it says GOVCERT, CTIE and IGSS isolated the affected systems, analysed them and reinstalled the servers ([Luxembourg CERC, 2026-12-15](https://infocrise.public.lu/en/actualites/2026/la-cerc-salue-la-reactivite-face-aux-vulnerabilites-php1.html)).
  488  
  489  ESET Research reports mass exploitation attempts in the week from 2026-12-09 and says scans for vulnerable IIS servers began as early as 2026-12-04, four days before Microsoft's disclosure, through an operational relay box network shared by several China-aligned actors ([ESET Research, 2026-12-16](https://www.eset.com/blog/en/research/iis-servers-siege-week-nemesiis-exploitation/)). It saw at least three China-aligned groups, among them Evasive Panda, RubySerpent and a ShadowPad-related cluster, attempting the flaw against organisations in sensitive sectors, and says Evasive Panda compromised targets in dozens of countries first and followed up only on in-scope geographies ([ESET Research, 2026-12-16](https://www.eset.com/blog/en/research/iis-servers-siege-week-nemesiis-exploitation/)). Its Dutch SOC saw one web shell in the six weeks before disclosure and 91 web shells on 48 servers in the 16 hours after, and ESET also saw attackers stealing ASP.NET machine keys ([ESET Research, 2026-12-16](https://www.eset.com/blog/en/research/iis-servers-siege-week-nemesiis-exploitation/)).
  490  
  491  Siemens' SSA-135195 of 2026-12-17 adds products beyond Desigo CC and SENTRON, among them COMOS Web, WinCC WebNavigator, SIMATIC BRAUMAT and several SIMATIC IPC models, with the IPC models also listed for CVE-2026-145705 and CVE-2026-105519 ([Siemens ProductCERT, 2026-12-17](https://cert-portal.siemens.com/productcert/html/ssa-135195.html)). For all three flaws it says to install the latest Windows and .NET updates and to restrict network access to the IIS web server to trusted networks and hosts; for CVE-2026-105519 and CVE-2026-142748 it adds restricting access to the affected IIS web applications to trusted networks and hosts until then; and for CVE-2026-145705 it says to rotate secrets such as ASP.NET machine keys and database credentials where configuration data may have been exposed, because installing the update does not invalidate compromised credentials or keys, and to consider turning HTTP/2 and HTTP/3 off in HTTP.sys, which may affect dependent applications ([Siemens ProductCERT, 2026-12-17](https://cert-portal.siemens.com/productcert/html/ssa-135195.html)). Mitel's advisory MISA-2026-0016 of 2026-12-17 considers every Windows system hosting Mitel products affected by CVE-2026-145705 and CVE-2026-105519, says Mitel is investigating CVE-2026-142748 for products running on Windows Servers and lists MiVoice Connect R20.0 SP2 and earlier as affected, and says Linux-based products are not affected ([Mitel, 2026-12-17](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0016)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain a34395d0dccc3a5acd60aab2b8928286e7ff39fe: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -10 +10 @@ discovered_at: "2026-12-10T04:42:10Z"
updated_at: [-"2026-12-17T04:36:45Z"-]{+"2026-12-18T04:39:28Z"+}
@@ -22 +22 @@ sectors: [technology, public-sector]
entities: ["product:microsoft-iis", "product:microsoft-net-framework", "product:microsoft-windows-server-http-sys-iis", "tool:artex", "malware:sorry-ransomware", "malware:weaxor", "product:siemens-desigo-cc", "malware:winwatchdog", "product:siemens-sentron-powermanager", [-"malware:nemesiis-autohunt"]-]{+"malware:nemesiis-autohunt", "actor:evasive-panda", "actor:rubyserpent"]+}
@@ -24 +24 @@ techniques: [T1190, T1059.001, T1059.003, T1552.001, T1552.004, T1552.005, T1505
… IIS", "Microsoft Windows Server (HTTP.sys/IIS)", "Siemens Desigo CC", "Siemens SENTRON [-Powermanager"]-]{+Powermanager", "Siemens SIMATIC WinCC", "Mitel MiVoice Connect"]+}
@@ -212,0 +213,16 @@ sources:
  {+- url: "https://infocrise.public.lu/en/actualites/2026/la-cerc-salue-la-reactivite-face-aux-vulnerabilites-php1.html"+}
{+    publisher: "Luxembourg government, Cyber Risk Evaluation Cell (CERC)"+}
{+    date: "2026-12-15"+}
{+    role: corroborating+}
{+  - url: "https://www.eset.com/blog/en/research/iis-servers-siege-week-nemesiis-exploitation/"+}
{+    publisher: "ESET Research"+}
{+    date: "2026-12-16"+}
{+    role: corroborating+}
{+  - url: "https://cert-portal.siemens.com/productcert/html/ssa-135195.html"+}
{+    publisher: "Siemens ProductCERT (SSA-135195)"+}
{+    date: "2026-12-17"+}
{+    role: corroborating+}
{+  - url: "https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0016"+}
{+    publisher: "Mitel (MISA-2026-0016)"+}
{+    date: "2026-12-17"+}
{+    role: corroborating+}
@@ -361,0 +378,10 @@ updates:
  {+- at: "2026-12-18T04:39:28Z"+}
{+    run_id: 2026-12-18T0355Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      Luxembourg's Cyber Risk Evaluation Cell confirms a NemesIIS intrusion that moved from an+}
{+      internet-facing government server into the government network, ESET reports mass exploitation+}
{+      attempts, scanning from as early as four days before disclosure and at least three China-aligned+}
{+      groups, and Siemens (SSA-135195) and Mitel (MISA-2026-0016) list further affected industrial and+}
{+      telephony products.+}
{+    fields: [affected_products, entities, sources]+}
@@ -457,0 +484,8 @@ Microsoft's update of 2026-12-15 to its NemesIIS post says the Autohunt loader c

{+## Update — 2026-12-18T04:39:28Z+}

{+Luxembourg's Cyber Risk Evaluation Cell stated on 2026-12-15 that an attacker exploited … (68 words, whole in the current state above) … the affected systems, analysed them and reinstalled the servers ([Luxembourg CERC, 2026-12-15](https://infocrise.public.lu/en/actualites/2026/la-cerc-salue-la-reactivite-face-aux-vulnerabilites-php1.html)).+}

{+ESET Research reports mass exploitation attempts in the week from 2026-12-09 and … (124 words, whole in the current state above) … and ESET also saw attackers stealing ASP.NET machine keys ([ESET Research, 2026-12-16](https://www.eset.com/blog/en/research/iis-servers-siege-week-nemesiis-exploitation/)).+}

{+Siemens' SSA-135195 of 2026-12-17 adds products beyond Desigo CC and SENTRON, among … (186 words, whole in the current state above) … earlier as affected, and says Linux-based products are not affected ([Mitel, 2026-12-17](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0016)).+}

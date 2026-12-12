# review entries/2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net.md against 37e38e9f6147e0d4d08e370f5a5f0f284444823e for 2026-12-12T0356Z-intel: current state and every change whole; collapsed: sources 18/23, evidence 4/6, updates 1/2, sections 1/2 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-142748 (NemesIIS), Microsoft .NET Framework ASP.NET: unauthenticated code injection on IIS exploited within a day of the fix (CVSS 9.8)"
    5  headline: "NemesIIS: one unauthenticated request runs code on IIS with ASP.NET on .NET Framework; exploited, on CISA KEV"
    6  summary: >
    7    CVE-2026-142748 (NemesIIS, CVSS 9.8) lets an unauthenticated attacker run code on any IIS host that serves classic ASP.NET on .NET Framework, which includes Exchange OWA, SharePoint and RD Web Access; Microsoft fixed it on 2026-12-08 and exploitation was reported from 2026-12-09, and CISA's KEV catalogue lists the flaw with known ransomware campaign use.
    8    Patch and restart, then rotate machine keys and secrets on any host exposed since 2026-12-08 that cannot be shown clean, because the observed post-exploitation hunts for them.
    9  discovered_at: "2026-12-10T04:42:10Z"
   10  updated_at: "2026-12-12T04:32:43Z"
   11  event_date: "2026-12-09"
   12  run_id: 2026-12-10T0355Z-intel
   13  priority: critical
   14  immediate_action:
   15    title: "Patch and restart every IIS host with ASP.NET on .NET Framework, then rotate its secrets"
   16    action: >
   17      NemesIIS (CVE-2026-142748) is exploited against IIS hosts running ASP.NET on .NET Framework, within a day of Microsoft's 2026-12-08 fix; one unauthenticated request runs code, and Huntress sees the commands search for machine keys, connection strings and credentials.
   18      Install the December .NET Framework update (4.8 at 4.8.4813.0 or later, 4.8.1 at 4.8.9366.0 or later) and restart the server today, internet-facing hosts first (Exchange OWA, SharePoint, RD Web Access, WSUS), and on any host that was unpatched and reachable since 2026-12-08 and cannot be shown clean rotate the machine keys and the secrets the application pool can read.
   19  tags: [vulnerabilities, rce, pre-auth, zero-click, actively-exploited, cisa-kev, patch-available]
   20  regions: [global, switzerland]
   21  sectors: [technology, public-sector]
   22  entities: ["product:microsoft-iis", "product:microsoft-net-framework", "product:microsoft-windows-server-http-sys-iis", "tool:artex"]
   23  techniques: [T1190, T1059.001, T1059.003, T1552.001, T1552.004, T1552.005, T1505.003, T1068, T1496.001, T1053.005, T1047]
   24  affected_products: ["Microsoft .NET Framework", "Microsoft IIS", "Microsoft Windows Server (HTTP.sys/IIS)"]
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
        … 18 sources record(s) unchanged since 37e38e9f6147e0d4d08e370f5a5f0f284444823e, lines 45-116
  117    - url: "https://www.microsoft.com/en-us/security/blog/2026/12/11/critical-asp-net-iis-vulnerabilities-exploitation-mitigation-microsoft-defender-guidance/"
  118      publisher: "Microsoft Threat Intelligence"
  119      date: "2026-12-11"
  120      role: corroborating
  121    - url: "https://www.infostealers.com/article/inside-an-exposed-nemesiis-workspace-targeting-government-systems/"
  122      publisher: "Hudson Rock (Infostealers.com)"
  123      date: "2026-12-11"
  124      role: corroborating
  125    - url: "https://previdian.com/CVE-2026-145705"
  126      publisher: "Previdian"
  127      date: "2026-12-08"
  128      role: corroborating
  129    - url: "https://www.ne.ch/communiques-de-presse/nouvelle-vulnerabilite-detectee-sur-les-serveurs-de-publication-web-le-canton-de-neuchatel-prend-des-mesures-preventives"
  130      publisher: "Canton of Neuchâtel (DSDC)"
  131      date: "2026-12-11"
  132      role: corroborating
  133    - url: "https://support.citrix.com/external/article/CTX697427"
  134      publisher: "Citrix (Cloud Software Group)"
  135      date: "2026-12-10"
  136      role: corroborating
  137  closed_sources: []
  138  evidence:
        … 2 evidence record(s) unchanged since 37e38e9f6147e0d4d08e370f5a5f0f284444823e, lines 139-144
  145    - quote: "As of December 11 at 22:31 UTC, we have seen at least 3,374 servers in about 3,051 organizations under 1,591 partners impacted since the first exploitation we observed on December 8."
  146      publisher: "Huntress"
  147      source_url: "https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet"
  148    - quote: "Microsoft Threat Intelligence analysts directly observed threat actors using ARTEX to exploit CVE-2026-142748 in many of the attacks we reviewed."
  149      publisher: "Microsoft Threat Intelligence"
  150      source_url: "https://www.microsoft.com/en-us/security/blog/2026/12/11/critical-asp-net-iis-vulnerabilities-exploitation-mitigation-microsoft-defender-guidance/"
        … 2 evidence record(s) unchanged since 37e38e9f6147e0d4d08e370f5a5f0f284444823e, lines 151-156
  157  verification: multi-source
  158  sourcing_note: >
  159    Microsoft owns the CVE record and its fix and, since its revision 2.1 of 2026-12-09, lists the flaw as exploited, as do NCSC-UK, CISA's catalogue and the telemetry of VulnCheck and Huntress. The ransomware link rests on CISA's catalogue flag and on Bitdefender's and Huntress's telemetry, with no completed encryption reported by Bitdefender; the IIS2Bleed attempt counts are Previdian's honeypot sensors, and Hudson Rock's workspace reading is one researcher's.
  160  confidence: high
  161  references: []
  162  deep_dive: false
  163  deep_dive_category: null
  164  org_triage: null
  165  classification:
  166    reliability: A
  167    credibility: 1
  168  watchlist_hit: false
  169  actions:
  170    - "Install the December 2026 .NET Framework update and restart every Windows server that runs ASP.NET on .NET Framework, internet-facing IIS first (Exchange OWA, SharePoint, RD Web Access, WSUS), because the vulnerable components stay in memory until the restart."
  171    - "On each such host that was unpatched and reachable since 2026-12-08 and cannot be shown clean, rotate the ASP.NET machine keys and the connection-string and application secrets the application pool can read."
  172  updates:
  173  … 2026-12-11T04:38:24Z update: CISA's KEV catalogue now flags CVE-2026-142748 for known ransomware campaign use without saying what the flag rests on; the reports cited here are Bitdefender's attempted Mallox deployments, with no completed encryption reported by Bitdefender, and Huntress' domain-controller observation. In an Elastic lab test a cookie forged with a stolen machine key stayed accepted after the vulnerable entry path was disabled and failed only after key rotation, and CISA and Siemens say to rotate keys. Microsoft's record now lists the flaw as exploited, Elastic counts about 280 servers with exploitation activity among 630 reviewed, Siemens and Xerox report supplier impact, and Neuchâtel says its analyses during the outage found no compromise before it restored its sites.
  186    - at: "2026-12-12T04:32:43Z"
  187      run_id: 2026-12-12T0356Z-intel
  188      type: update
  189      summary: >
  190        Microsoft says its analysts directly observed the agentic framework ARTEX in many NemesIIS attacks
  191        and publishes a host hunt and stopgaps for servers that cannot be patched yet, and Huntress counts
  192        at least 3,374 impacted servers as of 2026-12-11 22:31 UTC, dating the first exploitation it
  193        observed to 2026-12-08. Hudson Rock describes an exposed operator workspace listing 91 hostnames, 90
  194        of them .gov; Previdian's honeypots log exploitation attempts and a public proof of concept exists
  195        for the separate IIS2Bleed flaw; Citrix says NetScaler ADC, Gateway and Console are not impacted and
  196        tells Virtual Apps and Desktops customers to apply the .NET Framework update; and the canton of
  197        Neuchâtel took its services offline again on 2026-12-11.
  198      fields: [body, cves, entities, evidence, sources, sourcing_note, techniques, immediate_action]
  199  migrated_from: null
  200  ---
  201  
  202  Microsoft fixed CVE-2026-142748, a code injection in the ASP.NET runtime-compilation pipeline of .NET Framework, on 2026-12-08: an unauthenticated attacker sends a crafted request to an ASP.NET application that allows runtime compilation, and the code runs with the permissions of the web application; .NET 5 and later and .NET Core are not affected ([Microsoft MSRC, 2026-12-08](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-142748)). CERT-EU says the chain uses `.aspx` files present on every standard Windows installation, so a server needs no custom ASP.NET site ([CERT-EU, 2026-12-09](https://cert.europa.eu/publications/security-advisories/2026-024)).
  203  
  204  NCSC-UK is aware of active exploitation ([NCSC-UK, 2026-12-09](https://www.ncsc.gov.uk/news/active-exploitation-of-vulnerability-affecting-microsoft-net-framework-aspnet)), CISA added the flaw to its catalogue on 2026-12-09 ([CISA, 2026-12-09](https://www.cisa.gov/news-events/alerts/2026/12/09/cisa-adds-six-known-exploited-vulnerabilities-catalog)). As of 2026-12-11 22:31 UTC Huntress counts at least 3,374 impacted servers, with new compromises down from a peak of about 145 an hour on the evening of 2026-12-09 to about three an hour by the afternoon of 2026-12-11, and on nearly a third attackers went beyond the initial exploit ([Huntress, 2026-12-09](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet)). The commands Huntress studied searched for ASP.NET machine keys, connection strings, credentials and API secrets ([Huntress, 2026-12-09](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet)).
  205  
  206  The fix needs a restart after the .NET Framework update: watchTowr lists 4.8 fixed at 4.8.4813.0 and 4.8.1 at 4.8.9366.0 ([watchTowr, 2026-12-08](https://watchtowr.com/intelligence/nemesiis-microsoft-iis-remote-code-execution-cve-2026-142748/)), and Huntress says vulnerable components stay in memory until restart ([Huntress, 2026-12-09](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet)). CERT-EU lists no fix for Windows Server 2012 and 2012 R2 and recommends isolating or decommissioning those IIS servers ([CERT-EU, 2026-12-09](https://cert.europa.eu/publications/security-advisories/2026-024)). The same advisory covers IIS2Bleed (CVE-2026-145705, CVSS 7.5), a `web.config` leak through HTTP/2 or HTTP/3 range requests ([CERT-EU, 2026-12-09](https://cert.europa.eu/publications/security-advisories/2026-024)).
  207  
  208  **Exposure:** every IIS host serving classic ASP.NET on .NET Framework 3.5 or 4.6.2 to 4.8.1 is in scope: CERT-EU names Exchange Server and SharePoint Server ([CERT-EU, 2026-12-09](https://cert.europa.eu/publications/security-advisories/2026-024)), and Huntress relays reports naming Outlook on the web, RD Web Access and WSUS ([Huntress, 2026-12-09](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet)). Huntress and watchTowr report that exploitation is believed to need legacy path handling, on in a default web.config and for applications targeting a framework older than 4.6.2 ([Huntress, 2026-12-09](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); [watchTowr, 2026-12-08](https://watchtowr.com/intelligence/nemesiis-microsoft-iis-remote-code-execution-cve-2026-142748/)). The canton of Neuchâtel took its internet-exposed services offline on 2026-12-09 as a precaution after alerts of critical web-publishing server flaws ([Canton of Neuchâtel, 2026-12-09](https://www.ne.ch/communiques-de-presse/vulnerabilite-majeure-sur-les-serveurs-de-publication-web-le-canton-de-neuchatel-prend-des-mesures-preventives)).
  209  
  210  **Detection:** process lineage first: the IIS worker process (`w3wp.exe`) starting the Visual Basic compiler twice per compile, or starting `cmd.exe` with output redirected to a temp file, then discovery tools ([Huntress, 2026-12-09](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet)). Check persistence artifacts (unexpected `.aspx` or script files under web roots, new accounts, scheduled tasks, IIS modules, Defender exclusions) and requests from the server to cloud instance-metadata endpoints ([Huntress, 2026-12-09](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet)). In web logs CERT-EU suggests long URL paths with directory-traversal sequences, cookieless session tokens and encoded Unicode quotation marks, with false positives expected ([CERT-EU, 2026-12-09](https://cert.europa.eu/publications/security-advisories/2026-024)). HTTP status codes do not reliably show whether an exploit worked, and a 404 or 400 on a crafted path does not by itself show a server is patched ([Huntress, 2026-12-09](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet)).
  211  
  212  **Defender takeaway:** patch and restart every IIS host with ASP.NET on .NET Framework today, internet-facing hosts first, then check each host that was unpatched and reachable since 2026-12-08, because Huntress counts impacted servers from the first exploitation it observed, on 2026-12-08 ([Huntress, 2026-12-09](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet)), and rotate its machine keys and application secrets where exposure cannot be excluded ([CERT-EU, 2026-12-09](https://cert.europa.eu/publications/security-advisories/2026-024)). Where a host cannot be patched today, Huntress lists disabling legacy path handling, targeting .NET Framework 4.6.2 or later and WAF rules as stopgaps ([Huntress, 2026-12-09](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet)), and CERT-EU adds removing ASP.NET where unneeded ([CERT-EU, 2026-12-09](https://cert.europa.eu/publications/security-advisories/2026-024)).
  213  
  214  ## Update — 2026-12-11T04:38:24Z   … unchanged since 37e38e9f6147e0d4d08e370f5a5f0f284444823e, 535 words, lines 214-227
  228  ## Update — 2026-12-12T04:32:43Z
  229  
  230  Microsoft Threat Intelligence's post of 2026-12-11 says its analysts directly observed ARTEX, an agentic offensive framework, exploiting CVE-2026-142748 in many of the attacks they reviewed, alongside other unidentified frameworks, and that ARTEX frequently writes its framework name and an intent number into the commands it runs ([Microsoft Threat Intelligence, 2026-12-11](https://www.microsoft.com/en-us/security/blog/2026/12/11/critical-asp-net-iis-vulnerabilities-exploitation-mitigation-microsoft-defender-guidance/)). On the servers it describes, post-breach activity included configuration searches for machineKey settings, HashiCorp Vault references and connection strings, credentialed attempts on the IPC, NETLOGON and SYSVOL shares, an attempted web shell write under an Office Web Apps web root, and PrintSpoofer and GodPotato attempts that security controls partly blocked; in one Exchange example the injected code searches for the Exchange Server Auth Certificate and exports it ([Microsoft Threat Intelligence, 2026-12-11](https://www.microsoft.com/en-us/security/blog/2026/12/11/critical-asp-net-iis-vulnerabilities-exploitation-mitigation-microsoft-defender-guidance/)).
  231  
  232  Microsoft's host hunt is three events close together inside one `w3wp.exe`: a burst of `vbc.exe` runs, an `App_Web_default.aspx.*.dll` load and a suspicious child process, and it warns that its advanced-hunting query can also match legitimate ASP.NET compilation, so request logs are to be correlated before concluding compromise ([Microsoft Threat Intelligence, 2026-12-11](https://www.microsoft.com/en-us/security/blog/2026/12/11/critical-asp-net-iis-vulnerabilities-exploitation-mitigation-microsoft-defender-guidance/)). Its stopgaps for servers that cannot be patched yet are restricting access, Azure WAF rules, setting `Switch.System.IO.UseLegacyPathHandling` to false or raising the target framework to 4.6.2 or later for .NET Framework 4.x applications, and turning off URL line pragmas in every ASP.NET application; legacy path handling cannot be turned off for .NET Framework 2.0 to 3.5 application pools ([Microsoft Threat Intelligence, 2026-12-11](https://www.microsoft.com/en-us/security/blog/2026/12/11/critical-asp-net-iis-vulnerabilities-exploitation-mitigation-microsoft-defender-guidance/)). Restarting IIS or recycling application pools does not complete the update, a server reboot does ([Microsoft Threat Intelligence, 2026-12-11](https://www.microsoft.com/en-us/security/blog/2026/12/11/critical-asp-net-iis-vulnerabilities-exploitation-mitigation-microsoft-defender-guidance/)).
  233  
  234  Huntress says some servers compromised after the update was installed were hit while the reboot was still pending and the vulnerable code was still loaded ([Huntress, 2026-12-09](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet)). It expects attackers to return to patched servers that were never fully cleaned and says its SOC is observing it: in a small number of cases customers running Windows Server 2012 R2, which has no update, released servers from quarantine after cleaning out payloads and were compromised again immediately ([Huntress, 2026-12-09](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet)). Its latest update dates the first exploitation it observed to 2026-12-08, where its background section gives 2026-12-09 ([Huntress, 2026-12-09](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet)).
  235  
  236  Hudson Rock reports an exposed server holding an operator's working files for NemesIIS exploitation: an access ledger of 91 URL hostnames, 90 of them ending in .gov, and 137 recorded endpoint checks, 57 of which show a Windows execution identity and 15 NT AUTHORITY\SYSTEM ([Hudson Rock, 2026-12-11](https://www.infostealers.com/article/inside-an-exposed-nemesiis-workspace-targeting-government-systems/)). It classifies 32 of the 44 hostnames with an identity as local government, says the counts describe the files and are not independently confirmed breaches, and names the elevation tools EfsPotato, PrintNotifyPotato and PrintSpoofer as the operator's reported methods; it also says the second-server material it reviewed does not independently establish ARTEX attribution, a particular AI model or autonomous operation ([Hudson Rock, 2026-12-11](https://www.infostealers.com/article/inside-an-exposed-nemesiis-workspace-targeting-government-systems/)).
  237  
  238  For the separate IIS2Bleed flaw (CVE-2026-145705), Previdian's honeypot sensors count, as of 2026-12-12, 74 exploitation attempts from 8 source addresses in 7 countries, first seen on 2026-12-10 and last on 2026-12-11; Previdian says the attempts do not show that a target was vulnerable or that an attempt succeeded, that public proof-of-concept code is available and that the flaw is not in CISA's catalogue ([Previdian, 2026-12-08](https://previdian.com/CVE-2026-145705)).
  239  
  240  Citrix's advisory says NetScaler ADC, Gateway and Console are not impacted, tells Citrix Virtual Apps and Desktops customers running Delivery Controller, Session Recording, Director, Web Studio, StoreFront, Session Remote Start or Cloud Connector to apply the Microsoft .NET Framework security update and restart, and points to NetScaler Web App Firewall signatures as a mitigation ([Citrix, 2026-12-10](https://support.citrix.com/external/article/CTX697427)).
  241  
  242  The canton of Neuchâtel announced on 2026-12-11 a precautionary shutdown of its internet-facing services, communal and parastatal websites among them, after Microsoft published an urgent update overnight from Thursday 10 to Friday 11 December; the duration was unclear and its release names no CVE ([Canton of Neuchâtel, 2026-12-11](https://www.ne.ch/communiques-de-presse/nouvelle-vulnerabilite-detectee-sur-les-serveurs-de-publication-web-le-canton-de-neuchatel-prend-des-mesures-preventives)). It had already shut those services down on 2026-12-09 and restored them ([ICTjournal, 2026-12-10](https://www.ictjournal.ch/news/2026-12-10/faille-critique-chez-microsoft-neuchatel-a-suspendu-ses-services-en-ligne-par)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 37e38e9f6147e0d4d08e370f5a5f0f284444823e: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -10 +10 @@ discovered_at: "2026-12-10T04:42:10Z"
updated_at: [-"2026-12-11T04:38:24Z"-]{+"2026-12-12T04:32:43Z"+}
@@ -17 +17 @@ immediate_action:
… is exploited against IIS hosts running ASP.NET on .NET Framework, {+within+} a day [-after-]{+of+} Microsoft's 2026-12-08 fix; one unauthenticated request runs code, and Huntress …
@@ -22,2 +22,2 @@ sectors: [technology, public-sector]
entities: ["product:microsoft-iis", "product:microsoft-net-framework", [-"product:microsoft-windows-server-http-sys-iis"]-]{+"product:microsoft-windows-server-http-sys-iis", "tool:artex"]+}
techniques: [T1190, T1059.001, T1059.003, T1552.001, {+T1552.004,+} T1552.005, T1505.003, {+T1068,+} T1496.001, T1053.005, T1047]
@@ -41 +41 @@ cves:
    status: [-[patch-available]-]{+[patch-available, poc-public]+}
@@ -116,0 +117,20 @@ sources:
  {+- url: "https://www.microsoft.com/en-us/security/blog/2026/12/11/critical-asp-net-iis-vulnerabilities-exploitation-mitigation-microsoft-defender-guidance/"+}
{+    publisher: "Microsoft Threat Intelligence"+}
{+    date: "2026-12-11"+}
{+    role: corroborating+}
{+  - url: "https://www.infostealers.com/article/inside-an-exposed-nemesiis-workspace-targeting-government-systems/"+}
{+    publisher: "Hudson Rock (Infostealers.com)"+}
{+    date: "2026-12-11"+}
{+    role: corroborating+}
{+  - url: "https://previdian.com/CVE-2026-145705"+}
{+    publisher: "Previdian"+}
{+    date: "2026-12-08"+}
{+    role: corroborating+}
{+  - url: "https://www.ne.ch/communiques-de-presse/nouvelle-vulnerabilite-detectee-sur-les-serveurs-de-publication-web-le-canton-de-neuchatel-prend-des-mesures-preventives"+}
{+    publisher: "Canton of Neuchâtel (DSDC)"+}
{+    date: "2026-12-11"+}
{+    role: corroborating+}
{+  - url: "https://support.citrix.com/external/article/CTX697427"+}
{+    publisher: "Citrix (Cloud Software Group)"+}
{+    date: "2026-12-10"+}
{+    role: corroborating+}
@@ -125 +145 @@ evidence:
  - quote: "As of December [-10-]{+11+} at [-2:30-]{+22:31+} UTC, [-we've-]{+we have+} seen [-2261 hosts-]{+at least 3,374 servers in about 3,051 organizations under 1,591 partners+} impacted [-by-]{+since the first+} exploitation [-activity."-]{+we observed on December 8."+}
@@ -127,0 +148,3 @@ evidence:
  {+- quote: "Microsoft Threat Intelligence analysts directly observed threat actors using ARTEX to exploit CVE-2026-142748 in many of the attacks we reviewed."+}
{+    publisher: "Microsoft Threat Intelligence"+}
{+    source_url: "https://www.microsoft.com/en-us/security/blog/2026/12/11/critical-asp-net-iis-vulnerabilities-exploitation-mitigation-microsoft-defender-guidance/"+}
@@ -136 +159 @@ sourcing_note: >
… on CISA's catalogue flag and on Bitdefender's and Huntress's telemetry, [-and Truesec notes that Bitdefender does not report-]{+with no+} completed [-encryption.-]{+encryption reported by Bitdefender; the IIS2Bleed attempt counts are Previdian's honeypot sensors, and Hudson Rock's workspace reading is one researcher's.+}
@@ -162,0 +186,13 @@ updates:
  {+- at: "2026-12-12T04:32:43Z"+}
{+    run_id: 2026-12-12T0356Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      Microsoft says its analysts directly observed the agentic framework ARTEX in many NemesIIS attacks+}
{+      and publishes a host hunt and stopgaps for servers that cannot be patched yet, and Huntress counts+}
{+      at least 3,374 impacted servers as of 2026-12-11 22:31 UTC, dating the first exploitation it+}
{+      observed to 2026-12-08. Hudson Rock describes an exposed operator workspace listing 91 hostnames, 90+}
{+      of them .gov; Previdian's honeypots log exploitation attempts and a public proof of concept exists+}
{+      for the separate IIS2Bleed flaw; Citrix says NetScaler ADC, Gateway and Console are not impacted and+}
{+      tells Virtual Apps and Desktops customers to apply the .NET Framework update; and the canton of+}
{+      Neuchâtel took its services offline again on 2026-12-11.+}
{+    fields: [body, cves, entities, evidence, sources, sourcing_note, techniques, immediate_action]+}
@@ -168 +204 @@ Microsoft fixed CVE-2026-142748, a code injection in the ASP.NET runtime-compila
… added the flaw to its catalogue on 2026-12-09 ([CISA, 2026-12-09](https://www.cisa.gov/news-events/alerts/2026/12/09/cisa-adds-six-known-exploited-vulnerabilities-catalog)). {+As of 2026-12-11 22:31 UTC+} Huntress counts [-2,261 hosts-]{+at least 3,374 impacted servers,+} with [-exploitation activity as-]{+new compromises down from a peak of about 145 an hour on the evening+} of[-2026-12-10 02:30 UTC; at-] 2026-12-09 [-21:00 UTC,-]{+to about three an hour by the afternoon+} of [-over 1,579 servers, most had only been probed, a minority had web shells, credential theft attempts and cryptominers,-]{+2026-12-11,+} and {+on nearly+} a [-few hands-on-keyboard activity-]{+third attackers went beyond the initial exploit+} ([Huntress, 2026-12-09](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet)). [-Its-]{+The+} commands {+Huntress studied+} searched for ASP.NET machine keys, connection strings, credentials and API …
@@ -172 +208 @@ The fix needs a restart after the .NET Framework update: watchTowr lists 4.8 fix
… than 4.6.2 ([Huntress, 2026-12-09](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); [watchTowr, 2026-12-08](https://watchtowr.com/intelligence/nemesiis-microsoft-iis-remote-code-execution-cve-2026-142748/)). The canton of Neuchâtel [-said on 2026-12-09 that it had disabled-]{+took+} its internet-exposed services {+offline on 2026-12-09 as a precaution+} after alerts of critical web-publishing server flaws[-and is applying a patch it dates 2026-12-09, a day after Microsoft's release; its release names no CVE-] ([Canton of Neuchâtel, 2026-12-09](https://www.ne.ch/communiques-de-presse/vulnerabilite-majeure-sur-les-serveurs-de-publication-web-le-canton-de-neuchatel-prend-des-mesures-preventives)).
@@ -176 +212 @@ The fix needs a restart after the .NET Framework update: watchTowr lists 4.8 fix
… host that was unpatched and reachable since 2026-12-08, because Huntress [-saw-]{+counts impacted servers from the first+} exploitation [-begin-]{+it observed,+} on [-2026-12-09-]{+2026-12-08+} ([Huntress, 2026-12-09](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet)), and rotate its machine keys and application secrets …
@@ -190,0 +227,16 @@ A separate IIS flaw, CVE-2026-105519, was fixed out of band on 2026-12-10 and Mi

{+## Update — 2026-12-12T04:32:43Z+}

{+Microsoft Threat Intelligence's post of 2026-12-11 says its analysts directly observed ARTEX, … (121 words, whole in the current state above) … the Exchange Server Auth Certificate and exports it ([Microsoft Threat Intelligence, 2026-12-11](https://www.microsoft.com/en-us/security/blog/2026/12/11/critical-asp-net-iis-vulnerabilities-exploitation-mitigation-microsoft-defender-guidance/)).+}

{+Microsoft's host hunt is three events close together inside one `w3wp.exe`: a … (132 words, whole in the current state above) … not complete the update, a server reboot does ([Microsoft Threat Intelligence, 2026-12-11](https://www.microsoft.com/en-us/security/blog/2026/12/11/critical-asp-net-iis-vulnerabilities-exploitation-mitigation-microsoft-defender-guidance/)).+}

{+Huntress says some servers compromised after the update was installed were hit … (97 words, whole in the current state above) … it observed to 2026-12-08, where its background section gives 2026-12-09 ([Huntress, 2026-12-09](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet)).+}

{+Hudson Rock reports an exposed server holding an operator's working files for … (110 words, whole in the current state above) … ARTEX attribution, a particular AI model or autonomous operation ([Hudson Rock, 2026-12-11](https://www.infostealers.com/article/inside-an-exposed-nemesiis-workspace-targeting-government-systems/)).+}

{+For the separate IIS2Bleed flaw (CVE-2026-145705), Previdian's honeypot sensors count, as of … (65 words, whole in the current state above) … available and that the flaw is not in CISA's catalogue ([Previdian, 2026-12-08](https://previdian.com/CVE-2026-145705)).+}

{+Citrix's advisory says NetScaler ADC, Gateway and Console are not impacted, tells … (56 words, whole in the current state above) … points to NetScaler Web App Firewall signatures as a mitigation ([Citrix, 2026-12-10](https://support.citrix.com/external/article/CTX697427)).+}

{+The canton of Neuchâtel announced on 2026-12-11 a precautionary shutdown of its … (62 words, whole in the current state above) … already shut those services down on 2026-12-09 and restored them ([ICTjournal, 2026-12-10](https://www.ictjournal.ch/news/2026-12-10/faille-critique-chez-microsoft-neuchatel-a-suspendu-ses-services-en-ligne-par)).+}

# review entries/2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net.md against 6a5743d1d3466a1e6ce1e9d19e7d123dabfca0ec for 2026-12-13T0356Z-intel: current state and every change whole; collapsed: sources 23/29, evidence 6/8, updates 2/3, sections 2/3 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-142748 (NemesIIS), Microsoft .NET Framework ASP.NET: unauthenticated code injection on IIS exploited within a day of the fix (CVSS 9.8)"
    5  headline: "NemesIIS: one unauthenticated request runs code on IIS with ASP.NET on .NET Framework; exploited, ransomware seen"
    6  summary: >
    7    CVE-2026-142748 (NemesIIS, CVSS 9.8) lets an unauthenticated attacker run code on any IIS host that serves classic ASP.NET on .NET Framework, which includes Exchange OWA, SharePoint and RD Web Access; Microsoft fixed it on 2026-12-08 and exploitation was reported from 2026-12-09, CISA's KEV catalogue flags known ransomware campaign use, and Unit 42 reports ransomware deployed to an Exchange server through the flaw.
    8    Patch and restart, then rotate machine keys, auto-generated ones included, and secrets on any host exposed since 2026-12-08 that cannot be shown clean, because the observed post-exploitation hunts for them.
    9  discovered_at: "2026-12-10T04:42:10Z"
   10  updated_at: "2026-12-13T04:21:47Z"
   11  event_date: "2026-12-09"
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
   22  entities: ["product:microsoft-iis", "product:microsoft-net-framework", "product:microsoft-windows-server-http-sys-iis", "tool:artex", "malware:sorry-ransomware", "malware:weaxor"]
   23  techniques: [T1190, T1059.001, T1059.003, T1552.001, T1552.004, T1552.005, T1505.003, T1068, T1496.001, T1053.005, T1047, T1486, T1620, T1127.001]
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
        … 23 sources record(s) unchanged since 6a5743d1d3466a1e6ce1e9d19e7d123dabfca0ec, lines 45-136
  137    - url: "https://unit42.paloaltonetworks.com/nemesiis-cve-2026-142748/"
  138      publisher: "Palo Alto Networks Unit 42"
  139      date: "2026-12-11"
  140      role: corroborating
  141    - url: "https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys"
  142      publisher: "Sophos Counter Threat Unit"
  143      date: "2026-12-09"
  144      role: corroborating
  145    - url: "https://socradar.io/blog/global-nemesiis-campaign-cve-2026-142748/"
  146      publisher: "SOCRadar"
  147      date: "2026-12-12"
  148      role: corroborating
  149    - url: "https://socradar.io/blog/us-government-exploitation-nemesiis-cve-2026-142748/"
  150      publisher: "SOCRadar"
  151      date: "2026-12-11"
  152      role: corroborating
  153    - url: "https://www.infostealers.com/article/inside-a-second-nemesiis-attack-operation-527-compromised-hosts-across-273-organizations/"
  154      publisher: "InfoStealers (Hudson Rock)"
  155      date: "2026-12-12"
  156      role: corroborating
  157    - url: "https://watchtowr.com/intelligence/active-exploitation-insights-from-nemesiis-cve-2026-142748/"
  158      publisher: "watchTowr Intel"
  159      date: "2026-12-12"
  160      role: corroborating
  161  closed_sources: []
  162  evidence:
        … 6 evidence record(s) unchanged since 6a5743d1d3466a1e6ce1e9d19e7d123dabfca0ec, lines 163-180
  181    - quote: "We observed CVE-2026-142748 exploited by an attacker to deploy ransomware to a vulnerable Exchange server."
  182      publisher: "Palo Alto Networks Unit 42"
  183      source_url: "https://unit42.paloaltonetworks.com/nemesiis-cve-2026-142748/"
  184    - quote: "Beginning at 14:58 UTC on December 9, Sophos telemetry recorded Weaxor ransomware samples on 22 servers belonging to 21 organizations."
  185      publisher: "Sophos Counter Threat Unit"
  186      source_url: "https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys"
  187  verification: multi-source
  188  sourcing_note: >
  189    Microsoft owns the CVE record and fix and lists the flaw as exploited, as do NCSC-UK, CISA's catalogue and VulnCheck and Huntress telemetry. Completed ransomware encryption rests on Unit 42's telemetry alone and the Weaxor samples on Sophos's, and the SOCRadar, Hudson Rock and Previdian counts come from attacker-held files or honeypot sensors, not victim confirmation.
  190  confidence: high
  191  references: []
  192  deep_dive: false
  193  deep_dive_category: null
  194  org_triage: null
  195  classification:
  196    reliability: A
  197    credibility: 1
  198  watchlist_hit: false
  199  actions:
  200    - "Install the December 2026 .NET Framework update and restart every Windows server that runs ASP.NET on .NET Framework, internet-facing IIS first (Exchange OWA, SharePoint, RD Web Access, WSUS), because the vulnerable components stay in memory until the restart."
  201    - "On each such host that was unpatched and reachable since 2026-12-08 and cannot be shown clean, rotate the ASP.NET machine keys, auto-generated ones included, and the connection-string and application secrets the application pool can read, then invalidate existing authentication sessions."
  202  updates:
  203  … 2026-12-11T04:38:24Z update: CISA's KEV catalogue now flags CVE-2026-142748 for known ransomware campaign use without saying what the flag rests on; the reports cited here are Bitdefender's attempted Mallox deployments, with no completed encryption reported by Bitdefender, and Huntress' domain-controller observation. In an Elastic lab test a cookie forged with a stolen machine key stayed accepted after the vulnerable entry path was disabled and failed only after key rotation, and CISA and Siemens say to rotate keys. Microsoft's record now lists the flaw as exploited, Elastic counts about 280 servers with exploitation activity among 630 reviewed, Siemens and Xerox report supplier impact, and Neuchâtel says its analyses during the outage found no compromise before it restored its sites.
  216  … 2026-12-12T04:32:43Z update: Microsoft says its analysts directly observed the agentic framework ARTEX in many NemesIIS attacks and publishes a host hunt and stopgaps for servers that cannot be patched yet, and Huntress counts at least 3,374 impacted servers as of 2026-12-11 22:31 UTC, dating the first exploitation it observed to 2026-12-08. Hudson Rock describes an exposed operator workspace listing 91 hostnames, 90 of them .gov; Previdian's honeypots log exploitation attempts and a public proof of concept exists for the separate IIS2Bleed flaw; Citrix says NetScaler ADC, Gateway and Console are not impacted and tells Virtual Apps and Desktops customers to apply the .NET Framework update; and the canton of Neuchâtel announced a second precautionary shutdown of its internet-facing services on 2026-12-11.
  229    - at: "2026-12-13T04:21:47Z"
  230      run_id: 2026-12-13T0356Z-intel
  231      type: update
  232      summary: >
  233        Unit 42 reports ransomware delivered to an Exchange server through CVE-2026-142748 in a single
  234        exploit request, and Sophos reports Weaxor ransomware samples on 22 servers and says to replace
  235        auto-generated ASP.NET machine keys and invalidate sessions as well. SOCRadar and Hudson Rock
  236        describe a second operator's loaders and webshell-revival loop across hundreds of hosts, and
  237        watchTowr counts over 500 exploitation attempts in the first 24 hours.
  238      fields: [actions, body, entities, evidence, headline, sources, sourcing_note, summary, tags, techniques]
  239  migrated_from: null
  240  ---
  241  
  242  Microsoft fixed CVE-2026-142748, a code injection in the ASP.NET runtime-compilation pipeline of .NET Framework, on 2026-12-08: an unauthenticated attacker sends a crafted request to an ASP.NET application that allows runtime compilation, and the code runs with the permissions of the web application; .NET 5 and later and .NET Core are not affected ([Microsoft MSRC, 2026-12-08](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-142748)). CERT-EU says the chain uses `.aspx` files present on every standard Windows installation, so a server needs no custom ASP.NET site ([CERT-EU, 2026-12-09](https://cert.europa.eu/publications/security-advisories/2026-024)).
  243  
  244  NCSC-UK is aware of active exploitation ([NCSC-UK, 2026-12-09](https://www.ncsc.gov.uk/news/active-exploitation-of-vulnerability-affecting-microsoft-net-framework-aspnet)), CISA added the flaw to its catalogue on 2026-12-09 ([CISA, 2026-12-09](https://www.cisa.gov/news-events/alerts/2026/12/09/cisa-adds-six-known-exploited-vulnerabilities-catalog)). As of 2026-12-11 22:31 UTC Huntress counts at least 3,374 impacted servers, with new compromises down from a peak of about 145 an hour on the evening of 2026-12-09 to about three an hour by the afternoon of 2026-12-11, and on nearly a third attackers went beyond the initial exploit ([Huntress, 2026-12-09](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet)). The commands Huntress studied searched for ASP.NET machine keys, connection strings, credentials and API secrets ([Huntress, 2026-12-09](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet)).
  245  
  246  The fix needs a restart after the .NET Framework update: watchTowr lists 4.8 fixed at 4.8.4813.0 and 4.8.1 at 4.8.9366.0 ([watchTowr, 2026-12-08](https://watchtowr.com/intelligence/nemesiis-microsoft-iis-remote-code-execution-cve-2026-142748/)), and Huntress says vulnerable components stay in memory until restart ([Huntress, 2026-12-09](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet)). CERT-EU lists no fix for Windows Server 2012 and 2012 R2 and recommends isolating or decommissioning those IIS servers ([CERT-EU, 2026-12-09](https://cert.europa.eu/publications/security-advisories/2026-024)). The same advisory covers IIS2Bleed (CVE-2026-145705, CVSS 7.5), a `web.config` leak through HTTP/2 or HTTP/3 range requests ([CERT-EU, 2026-12-09](https://cert.europa.eu/publications/security-advisories/2026-024)).
  247  
  248  **Exposure:** every IIS host serving classic ASP.NET on .NET Framework 3.5 or 4.6.2 to 4.8.1 is in scope: CERT-EU names Exchange Server and SharePoint Server ([CERT-EU, 2026-12-09](https://cert.europa.eu/publications/security-advisories/2026-024)), and Huntress relays reports naming Outlook on the web, RD Web Access and WSUS ([Huntress, 2026-12-09](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet)). Huntress and watchTowr report that exploitation is believed to need legacy path handling, on in a default web.config and for applications targeting a framework older than 4.6.2 ([Huntress, 2026-12-09](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); [watchTowr, 2026-12-08](https://watchtowr.com/intelligence/nemesiis-microsoft-iis-remote-code-execution-cve-2026-142748/)). The canton of Neuchâtel took its internet-exposed services offline on 2026-12-09 as a precaution after alerts of critical web-publishing server flaws ([Canton of Neuchâtel, 2026-12-09](https://www.ne.ch/communiques-de-presse/vulnerabilite-majeure-sur-les-serveurs-de-publication-web-le-canton-de-neuchatel-prend-des-mesures-preventives)).
  249  
  250  **Detection:** process lineage first: the IIS worker process (`w3wp.exe`) starting the Visual Basic compiler twice per compile, or starting `cmd.exe` with output redirected to a temp file, then discovery tools ([Huntress, 2026-12-09](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet)). Check persistence artifacts (unexpected `.aspx` or script files under web roots, new accounts, scheduled tasks, IIS modules, Defender exclusions) and requests from the server to cloud instance-metadata endpoints ([Huntress, 2026-12-09](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet)). In web logs CERT-EU suggests long URL paths with directory-traversal sequences, cookieless session tokens and encoded Unicode quotation marks, with false positives expected ([CERT-EU, 2026-12-09](https://cert.europa.eu/publications/security-advisories/2026-024)). HTTP status codes do not reliably show whether an exploit worked, and a 404 or 400 on a crafted path does not by itself show a server is patched ([Huntress, 2026-12-09](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet)).
  251  
  252  **Defender takeaway:** patch and restart every IIS host with ASP.NET on .NET Framework today, internet-facing hosts first, then check each host that was unpatched and reachable since 2026-12-08, because Huntress counts impacted servers from the first exploitation it observed, on 2026-12-08 ([Huntress, 2026-12-09](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet)), and rotate its machine keys and application secrets where exposure cannot be excluded ([CERT-EU, 2026-12-09](https://cert.europa.eu/publications/security-advisories/2026-024)). Where a host cannot be patched today, Huntress lists disabling legacy path handling, targeting .NET Framework 4.6.2 or later and WAF rules as stopgaps ([Huntress, 2026-12-09](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet)), and CERT-EU adds removing ASP.NET where unneeded ([CERT-EU, 2026-12-09](https://cert.europa.eu/publications/security-advisories/2026-024)).
  253  
  254  ## Update — 2026-12-11T04:38:24Z   … unchanged since 6a5743d1d3466a1e6ce1e9d19e7d123dabfca0ec, 535 words, lines 254-267
  268  ## Update — 2026-12-12T04:32:43Z   … unchanged since 6a5743d1d3466a1e6ce1e9d19e7d123dabfca0ec, 643 words, lines 268-283
  284  ## Update — 2026-12-13T04:21:47Z
  285  
  286  Unit 42 added to its brief on 2026-12-12 that it observed CVE-2026-142748 exploited to deploy ransomware to a vulnerable Exchange server, and assesses that the encrypted-file extension and ransom note match the Sorry ransomware family ([Palo Alto Networks Unit 42, 2026-12-11](https://unit42.paloaltonetworks.com/nemesiis-cve-2026-142748/)). It says a single exploit request carried the attack from initial access to encryption, with no additional manual activity or prior reconnaissance, and that on Exchange the application pools run as LocalSystem, so every stage ran as SYSTEM inside Microsoft-signed processes and no ransomware executable was written to disk ([Unit 42](https://unit42.paloaltonetworks.com/nemesiis-cve-2026-142748/)). Unit 42 treats `w3wp.exe` starting `MSBuild.exe` as a high-fidelity sign of compromise, because the pair has no legitimate use on an IIS or Exchange server, and reports no lateral movement or data exfiltration in this case ([Unit 42](https://unit42.paloaltonetworks.com/nemesiis-cve-2026-142748/)).
  287  
  288  Sophos added to its post of 2026-12-09, in an update of 2026-12-11, that its telemetry recorded Weaxor ransomware samples on 22 servers at 21 organisations beginning 14:58 UTC on 2026-12-09, and assesses that the actor likely added NemesIIS as a new initial access vector to existing Weaxor operations because the samples were in use before the flaw was disclosed ([Sophos CTU, 2026-12-09](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys)). Sophos also saw `w3wp.exe` launching `cmd.exe` on more than 181 hosts at 149 organisations, with no similar activity before 2026-12-09, among them higher-education, local-government and manufacturing and engineering organisations ([Sophos CTU](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys)). It reports that actors moved from reconnaissance to backdoors, EDR killers, credential stealers, web shells and cryptocurrency miners, several campaigns carrying ARTEX artifacts, and it does not attribute the activity to a group ([Sophos CTU](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys)).
  289  
  290  Key rotation covers more than configured keys: Sophos says the observed command chain also queried the registry location where ASP.NET stores the keys it generates automatically for each application-pool account, that installing the .NET Framework update does not change keys, and recommends replacing both explicitly configured and automatically generated machine keys and invalidating existing authentication sessions ([Sophos CTU](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys)).
  291  
  292  SOCRadar reports, from an operator server it found exposed, that a second operator planted in-memory loaders on 532 internet-facing IIS servers in 56 countries (loader endpoints: United States 155, Iran 73, China 59, United Kingdom 33, Netherlands 29) and moved into the internal networks of 23 organisations; the counts come from the operator's own files ([SOCRadar, 2026-12-12](https://socradar.io/blog/global-nemesiis-campaign-cve-2026-142748/)). Per SOCRadar the loader runs only inside the IIS worker process and writes nothing to disk, and a loader already running survives the patch until the application pool recycles ([SOCRadar](https://socradar.io/blog/global-nemesiis-campaign-cve-2026-142748/)). Against selected targets the operator combined NemesIIS with SQL Server abuse, a vCenter file-upload flaw, a Cisco IOS XE web UI flaw (SOCRadar gives no CVE ids) and stolen cloud tokens, and the victims it lists include a statistics office, a science ministry, a state tax administration and an audit office of other countries ([SOCRadar](https://socradar.io/blog/global-nemesiis-campaign-cve-2026-142748/)). SOCRadar says ARTEX ran on the same server with a DeepSeek model while the intrusions themselves were worked by hand, does not attribute the operator, and advises resetting krbtgt twice, resetting privileged and service accounts and revoking certificates issued since 2026-12-04 ([SOCRadar](https://socradar.io/blog/global-nemesiis-campaign-cve-2026-142748/)). Its earlier post on a different operator now counts 150 webshells on 92 hosts at 78 organisations ([SOCRadar, 2026-12-11](https://socradar.io/blog/us-government-exploitation-nemesiis-cve-2026-142748/)).
  293  
  294  Hudson Rock reports a second exposed operator workspace, distinct from the 91-hostname one above, whose 594 endpoints on 532 hosts and 25,405 target entries match SOCRadar's figures and whose records hold 588 retained execution identities across 527 hosts, grouped into 273 apparent organisational domains across commercial, educational, government and healthcare infrastructure; it calls these internally corroborated findings, not victim-side confirmation, and says the records are historical ([InfoStealers, 2026-12-12](https://www.infostealers.com/article/inside-a-second-nemesiis-attack-operation-527-compromised-hosts-across-273-organizations/)). From a static review of the operator's refresh script it says that when a shell's expected response is missing the script attempts to redeploy a payload through the exploitation mechanism before testing access again, and it states that patching closes the vulnerability but does not remove an already deployed webshell or other persistence ([InfoStealers](https://www.infostealers.com/article/inside-a-second-nemesiis-attack-operation-527-compromised-hosts-across-273-organizations/)).
  295  
  296  watchTowr counted over 500 exploitation attempts from more than 50 IP addresses in the first 24 hours after disclosure and notes that the attack is entirely in the request URI ([watchTowr Intel, 2026-12-12](https://watchtowr.com/intelligence/active-exploitation-insights-from-nemesiis-cve-2026-142748/)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 6a5743d1d3466a1e6ce1e9d19e7d123dabfca0ec: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -5 +5 @@ title: "CVE-2026-142748 (NemesIIS), Microsoft .NET Framework ASP.NET: unauthenti
… runs code on IIS with ASP.NET on .NET Framework; exploited, [-on CISA KEV"-]{+ransomware seen"+}
@@ -7,2 +7,2 @@ summary: >
… fixed it on 2026-12-08 and exploitation was reported from 2026-12-09,[-and-] CISA's KEV catalogue [-lists the flaw with-]{+flags+} known ransomware campaign [-use.-]{+use, and Unit 42 reports ransomware deployed to an Exchange server through the flaw.+}
  Patch and restart, then rotate machine [-keys-]{+keys, auto-generated ones included,+} and secrets on any host exposed since 2026-12-08 that cannot …
@@ -10 +10 @@ discovered_at: "2026-12-10T04:42:10Z"
updated_at: [-"2026-12-12T04:32:43Z"-]{+"2026-12-13T04:21:47Z"+}
@@ -19 +19 @@ immediate_action:
tags: [vulnerabilities, rce, pre-auth, zero-click, actively-exploited, cisa-kev, [-patch-available]-]{+patch-available, ransomware]+}
@@ -22,2 +22,2 @@ sectors: [technology, public-sector]
entities: ["product:microsoft-iis", "product:microsoft-net-framework", "product:microsoft-windows-server-http-sys-iis", [-"tool:artex"]-]{+"tool:artex", "malware:sorry-ransomware", "malware:weaxor"]+}
… [T1190, T1059.001, T1059.003, T1552.001, T1552.004, T1552.005, T1505.003, T1068, T1496.001, T1053.005, [-T1047]-]{+T1047, T1486, T1620, T1127.001]+}
@@ -136,0 +137,24 @@ sources:
  {+- url: "https://unit42.paloaltonetworks.com/nemesiis-cve-2026-142748/"+}
{+    publisher: "Palo Alto Networks Unit 42"+}
{+    date: "2026-12-11"+}
{+    role: corroborating+}
{+  - url: "https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys"+}
{+    publisher: "Sophos Counter Threat Unit"+}
{+    date: "2026-12-09"+}
{+    role: corroborating+}
{+  - url: "https://socradar.io/blog/global-nemesiis-campaign-cve-2026-142748/"+}
{+    publisher: "SOCRadar"+}
{+    date: "2026-12-12"+}
{+    role: corroborating+}
{+  - url: "https://socradar.io/blog/us-government-exploitation-nemesiis-cve-2026-142748/"+}
{+    publisher: "SOCRadar"+}
{+    date: "2026-12-11"+}
{+    role: corroborating+}
{+  - url: "https://www.infostealers.com/article/inside-a-second-nemesiis-attack-operation-527-compromised-hosts-across-273-organizations/"+}
{+    publisher: "InfoStealers (Hudson Rock)"+}
{+    date: "2026-12-12"+}
{+    role: corroborating+}
{+  - url: "https://watchtowr.com/intelligence/active-exploitation-insights-from-nemesiis-cve-2026-142748/"+}
{+    publisher: "watchTowr Intel"+}
{+    date: "2026-12-12"+}
{+    role: corroborating+}
@@ -156,0 +181,6 @@ evidence:
  {+- quote: "We observed CVE-2026-142748 exploited by an attacker to deploy ransomware to a vulnerable Exchange server."+}
{+    publisher: "Palo Alto Networks Unit 42"+}
{+    source_url: "https://unit42.paloaltonetworks.com/nemesiis-cve-2026-142748/"+}
{+  - quote: "Beginning at 14:58 UTC on December 9, Sophos telemetry recorded Weaxor ransomware samples on 22 servers belonging to 21 organizations."+}
{+    publisher: "Sophos Counter Threat Unit"+}
{+    source_url: "https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys"+}
@@ -159 +189 @@ sourcing_note: >
  Microsoft owns the CVE record and[-its-] fix [-and, since its revision 2.1 of 2026-12-09,-]{+and+} lists the flaw as exploited, as do NCSC-UK, CISA's catalogue and[-the telemetry of-] VulnCheck and [-Huntress. The-]{+Huntress telemetry. Completed+} ransomware [-link-]{+encryption+} rests on [-CISA's catalogue flag-]{+Unit 42's telemetry alone+} and {+the Weaxor samples+} on [-Bitdefender's-]{+Sophos's,+} and[-Huntress's telemetry, with no completed encryption reported by Bitdefender;-] the [-IIS2Bleed attempt-]{+SOCRadar, Hudson Rock and Previdian+} counts [-are Previdian's-]{+come from attacker-held files or+} honeypot sensors, [-and Hudson Rock's workspace reading is one researcher's.-]{+not victim confirmation.+}
@@ -171 +201 @@ actions:
… 2026-12-08 and cannot be shown clean, rotate the ASP.NET machine [-keys-]{+keys, auto-generated ones included,+} and the connection-string and application secrets the application pool can [-read."-]{+read, then invalidate existing authentication sessions."+}
@@ -198,0 +229,10 @@ updates:
  {+- at: "2026-12-13T04:21:47Z"+}
{+    run_id: 2026-12-13T0356Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      Unit 42 reports ransomware delivered to an Exchange server through CVE-2026-142748 in a single+}
{+      exploit request, and Sophos reports Weaxor ransomware samples on 22 servers and says to replace+}
{+      auto-generated ASP.NET machine keys and invalidate sessions as well. SOCRadar and Hudson Rock+}
{+      describe a second operator's loaders and webshell-revival loop across hundreds of hosts, and+}
{+      watchTowr counts over 500 exploitation attempts in the first 24 hours.+}
{+    fields: [actions, body, entities, evidence, headline, sources, sourcing_note, summary, tags, techniques]+}
@@ -242,0 +283,14 @@ The canton of Neuchâtel announced on 2026-12-11 a precautionary shutdown of its

{+## Update — 2026-12-13T04:21:47Z+}

{+Unit 42 added to its brief on 2026-12-12 that it observed CVE-2026-142748 … (130 words, whole in the current state above) … reports no lateral movement or data exfiltration in this case ([Unit 42](https://unit42.paloaltonetworks.com/nemesiis-cve-2026-142748/)).+}

{+Sophos added to its post of 2026-12-09, in an update of 2026-12-11, … (128 words, whole in the current state above) … and it does not attribute the activity to a group ([Sophos CTU](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys)).+}

{+Key rotation covers more than configured keys: Sophos says the observed command … (58 words, whole in the current state above) … and automatically generated machine keys and invalidating existing authentication sessions ([Sophos CTU](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys)).+}

{+SOCRadar reports, from an operator server it found exposed, that a second … (203 words, whole in the current state above) … now counts 150 webshells on 92 hosts at 78 organisations ([SOCRadar, 2026-12-11](https://socradar.io/blog/us-government-exploitation-nemesiis-cve-2026-142748/)).+}

{+Hudson Rock reports a second exposed operator workspace, distinct from the 91-hostname … (122 words, whole in the current state above) … but does not remove an already deployed webshell or other persistence ([InfoStealers](https://www.infostealers.com/article/inside-a-second-nemesiis-attack-operation-527-compromised-hosts-across-273-organizations/)).+}

{+watchTowr counted over 500 exploitation attempts from more than 50 IP addresses in the first 24 hours after disclosure and notes that the attack is entirely in the request URI ([watchTowr Intel, 2026-12-12](https://watchtowr.com/intelligence/active-exploitation-insights-from-nemesiis-cve-2026-142748/)).+}

# review entries/2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net.md against 18a820964c840ab25dd398a95fbce9aac474cef8 for 2026-12-14T0355Z-intel: current state and every change whole; collapsed: sources 33/34, evidence 10/12, updates 4/5, sections 4/5 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-142748 (NemesIIS), Microsoft .NET Framework ASP.NET: unauthenticated code injection on IIS exploited within a day of the fix (CVSS 9.8)"
    5  headline: "NemesIIS: one unauthenticated request runs code on IIS with ASP.NET on .NET Framework; exploited, ransomware seen"
    6  summary: >
    7    CVE-2026-142748 (NemesIIS, CVSS 9.8) lets an unauthenticated attacker run code on any IIS host that serves classic ASP.NET on .NET Framework, which includes Exchange OWA, SharePoint and RD Web Access; Microsoft fixed it on 2026-12-08 and exploitation was reported from 2026-12-09, CISA's KEV catalogue flags known ransomware campaign use, and Unit 42 reports ransomware deployed to an Exchange server through the flaw.
    8    Patch and restart, then rotate machine keys, auto-generated ones included, and secrets on any host exposed since 2026-12-08 that cannot be shown clean, because the observed post-exploitation hunts for them.
    9  discovered_at: "2026-12-10T04:42:10Z"
   10  updated_at: "2026-12-14T04:23:30Z"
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
   22  entities: ["product:microsoft-iis", "product:microsoft-net-framework", "product:microsoft-windows-server-http-sys-iis", "tool:artex", "malware:sorry-ransomware", "malware:weaxor", "product:siemens-desigo-cc", "malware:winwatchdog"]
   23  techniques: [T1190, T1059.001, T1059.003, T1552.001, T1552.004, T1552.005, T1505.003, T1068, T1496.001, T1053.005, T1047, T1486, T1620, T1127.001, T1685, T1574.001, T1136.001, T1222.001]
   24  affected_products: ["Microsoft .NET Framework", "Microsoft IIS", "Microsoft Windows Server (HTTP.sys/IIS)", "Siemens Desigo CC"]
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
        … 33 sources record(s) unchanged since 18a820964c840ab25dd398a95fbce9aac474cef8, lines 45-176
  177    - url: "https://www.sophos.com/en-us/blog/nemesiis-leads-to-multiple-strains-of-ransomware"
  178      publisher: "Sophos (Managed Detection and Response)"
  179      date: "2026-12-13"
  180      role: corroborating
  181  closed_sources: []
  182  evidence:
        … 10 evidence record(s) unchanged since 18a820964c840ab25dd398a95fbce9aac474cef8, lines 183-212
  213    - quote: "Every later exploit attempt returned HTTP 404, including the Sorry operator's return about 4.5 hours later, yet the server remained unpatched and compromised."
  214      publisher: "Palo Alto Networks Unit 42"
  215      source_url: "https://unit42.paloaltonetworks.com/nemesiis-cve-2026-142748/"
  216    - quote: "Seven had the December update installed but hadn't restarted, so the fix wasn't yet in effect."
  217      publisher: "Sophos (Managed Detection and Response)"
  218      source_url: "https://www.sophos.com/en-us/blog/nemesiis-leads-to-multiple-strains-of-ransomware"
  219  verification: multi-source
  220  sourcing_note: >
  221    Microsoft owns the CVE record and fix and lists the flaw as exploited, as do NCSC-UK, CISA's catalogue and VulnCheck and Huntress telemetry. Completed ransomware encryption rests on Unit 42's and Huntress's telemetry and the Weaxor samples on Sophos's, the eight operations and the EDR killer on Acronis's, and the SOCRadar, Hudson Rock, Infrawatch and Previdian counts come from attacker-held files or honeypot sensors, not victim confirmation.
  222  confidence: high
  223  references: []
  224  deep_dive: false
  225  deep_dive_category: null
  226  org_triage: null
  227  classification:
  228    reliability: A
  229    credibility: 1
  230  watchlist_hit: false
  231  actions:
  232    - "Install the December 2026 .NET Framework update and restart every Windows server that runs ASP.NET on .NET Framework, internet-facing IIS first (Exchange OWA, SharePoint, RD Web Access, WSUS), because the vulnerable components stay in memory until the restart."
  233    - "On each such host that was unpatched and reachable since 2026-12-08 and cannot be shown clean, rotate the ASP.NET machine keys, auto-generated ones included, and the connection-string and application secrets the application pool can read, then invalidate existing authentication sessions."
  234  updates:
  235  … 2026-12-11T04:38:24Z update: CISA's KEV catalogue now flags CVE-2026-142748 for known ransomware campaign use without saying what the flag rests on; the reports cited here are Bitdefender's attempted Mallox deployments, with no completed encryption reported by Bitdefender, and Huntress' domain-controller observation. In an Elastic lab test a cookie forged with a stolen machine key stayed accepted after the vulnerable entry path was disabled and failed only after key rotation, and CISA and Siemens say to rotate keys. Microsoft's record now lists the flaw as exploited, Elastic counts about 280 servers with exploitation activity among 630 reviewed, Siemens and Xerox report supplier impact, and Neuchâtel says its analyses during the outage found no compromise before it restored its sites.
  248  … 2026-12-12T04:32:43Z update: Microsoft says its analysts directly observed the agentic framework ARTEX in many NemesIIS attacks and publishes a host hunt and stopgaps for servers that cannot be patched yet, and Huntress counts at least 3,374 impacted servers as of 2026-12-11 22:31 UTC, dating the first exploitation it observed to 2026-12-08. Hudson Rock describes an exposed operator workspace listing 91 hostnames, 90 of them .gov; Previdian's honeypots log exploitation attempts and a public proof of concept exists for the separate IIS2Bleed flaw; Citrix says NetScaler ADC, Gateway and Console are not impacted and tells Virtual Apps and Desktops customers to apply the .NET Framework update; and the canton of Neuchâtel announced a second precautionary shutdown of its internet-facing services on 2026-12-11.
  261  … 2026-12-13T04:21:47Z update: Unit 42 reports ransomware delivered to an Exchange server through CVE-2026-142748 in a single exploit request, and Sophos reports Weaxor ransomware samples on 22 servers and says to replace auto-generated ASP.NET machine keys and invalidate sessions as well. SOCRadar and Hudson Rock describe a second operator's loaders and webshell-revival loop across hundreds of hosts, and watchTowr counts over 500 exploitation attempts in the first 24 hours.
  271  … 2026-12-13T15:22:34Z update: Infrawatch counts working web shells on 81 US government servers planted in under 13 hours, 45 of the 65 bodies are cities, counties and towns; Acronis sees at least eight operations using the exploit, including an EDR killer whose second stage runs only where the IIS application pool has administrator rights. Siemens says the fixes apply to Desigo CC V8 to V10, and Huntress has seen ransomware deployed on Windows Server 2012 R2 hosts.
  281    - at: "2026-12-14T04:23:30Z"
  282      run_id: 2026-12-14T0355Z-intel
  283      type: update
  284      summary: >
  285        Unit 42 reports that an attacker on its honeypot broke the exploit path so every later attempt got
  286        HTTP 404 while the server stayed unpatched, so a host that stops answering NemesIIS probes is not
  287        necessarily patched, and that a miner persists through an ASP.NET start-up list. Sophos MDR reports
  288        ransomware 22 hours after the first exploit request, exploitation continuing where the December
  289        update was installed but not restarted or a December package was missing, and an encryptor run
  290        inside MSBuild.exe.
  291      fields: [body, evidence, sources, techniques]
  292  migrated_from: null
  293  ---
  294  
  295  Microsoft fixed CVE-2026-142748, a code injection in the ASP.NET runtime-compilation pipeline of .NET Framework, on 2026-12-08: an unauthenticated attacker sends a crafted request to an ASP.NET application that allows runtime compilation, and the code runs with the permissions of the web application; .NET 5 and later and .NET Core are not affected ([Microsoft MSRC, 2026-12-08](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-142748)). CERT-EU says the chain uses `.aspx` files present on every standard Windows installation, so a server needs no custom ASP.NET site ([CERT-EU, 2026-12-09](https://cert.europa.eu/publications/security-advisories/2026-024)).
  296  
  297  NCSC-UK is aware of active exploitation ([NCSC-UK, 2026-12-09](https://www.ncsc.gov.uk/news/active-exploitation-of-vulnerability-affecting-microsoft-net-framework-aspnet)), CISA added the flaw to its catalogue on 2026-12-09 ([CISA, 2026-12-09](https://www.cisa.gov/news-events/alerts/2026/12/09/cisa-adds-six-known-exploited-vulnerabilities-catalog)). As of 2026-12-11 22:31 UTC Huntress counts at least 3,374 impacted servers, with new compromises down from a peak of about 145 an hour on the evening of 2026-12-09 to about three an hour by the afternoon of 2026-12-11, and on nearly a third attackers went beyond the initial exploit ([Huntress, 2026-12-09](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet)). The commands Huntress studied searched for ASP.NET machine keys, connection strings, credentials and API secrets ([Huntress, 2026-12-09](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet)).
  298  
  299  The fix needs a restart after the .NET Framework update: watchTowr lists 4.8 fixed at 4.8.4813.0 and 4.8.1 at 4.8.9366.0 ([watchTowr, 2026-12-08](https://watchtowr.com/intelligence/nemesiis-microsoft-iis-remote-code-execution-cve-2026-142748/)), and Huntress says vulnerable components stay in memory until restart ([Huntress, 2026-12-09](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet)). CERT-EU lists no fix for Windows Server 2012 and 2012 R2 and recommends isolating or decommissioning those IIS servers ([CERT-EU, 2026-12-09](https://cert.europa.eu/publications/security-advisories/2026-024)). The same advisory covers IIS2Bleed (CVE-2026-145705, CVSS 7.5), a `web.config` leak through HTTP/2 or HTTP/3 range requests ([CERT-EU, 2026-12-09](https://cert.europa.eu/publications/security-advisories/2026-024)).
  300  
  301  **Exposure:** every IIS host serving classic ASP.NET on .NET Framework 3.5 or 4.6.2 to 4.8.1 is in scope: CERT-EU names Exchange Server and SharePoint Server ([CERT-EU, 2026-12-09](https://cert.europa.eu/publications/security-advisories/2026-024)), and Huntress relays reports naming Outlook on the web, RD Web Access and WSUS ([Huntress, 2026-12-09](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet)). Huntress and watchTowr report that exploitation is believed to need legacy path handling, on in a default web.config and for applications targeting a framework older than 4.6.2 ([Huntress, 2026-12-09](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); [watchTowr, 2026-12-08](https://watchtowr.com/intelligence/nemesiis-microsoft-iis-remote-code-execution-cve-2026-142748/)). The canton of Neuchâtel took its internet-exposed services offline on 2026-12-09 as a precaution after alerts of critical web-publishing server flaws ([Canton of Neuchâtel, 2026-12-09](https://www.ne.ch/communiques-de-presse/vulnerabilite-majeure-sur-les-serveurs-de-publication-web-le-canton-de-neuchatel-prend-des-mesures-preventives)).
  302  
  303  **Detection:** process lineage first: the IIS worker process (`w3wp.exe`) starting the Visual Basic compiler twice per compile, or starting `cmd.exe` with output redirected to a temp file, then discovery tools ([Huntress, 2026-12-09](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet)). Check persistence artifacts (unexpected `.aspx` or script files under web roots, new accounts, scheduled tasks, IIS modules, Defender exclusions) and requests from the server to cloud instance-metadata endpoints ([Huntress, 2026-12-09](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet)). In web logs CERT-EU suggests long URL paths with directory-traversal sequences, cookieless session tokens and encoded Unicode quotation marks, with false positives expected ([CERT-EU, 2026-12-09](https://cert.europa.eu/publications/security-advisories/2026-024)). HTTP status codes do not reliably show whether an exploit worked, and a 404 or 400 on a crafted path does not by itself show a server is patched ([Huntress, 2026-12-09](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet)).
  304  
  305  **Defender takeaway:** patch and restart every IIS host with ASP.NET on .NET Framework today, internet-facing hosts first, then check each host that was unpatched and reachable since 2026-12-08, because Huntress counts impacted servers from the first exploitation it observed, on 2026-12-08 ([Huntress, 2026-12-09](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet)), and rotate its machine keys and application secrets where exposure cannot be excluded ([CERT-EU, 2026-12-09](https://cert.europa.eu/publications/security-advisories/2026-024)). Where a host cannot be patched today, Huntress lists disabling legacy path handling, targeting .NET Framework 4.6.2 or later and WAF rules as stopgaps ([Huntress, 2026-12-09](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet)), and CERT-EU adds removing ASP.NET where unneeded ([CERT-EU, 2026-12-09](https://cert.europa.eu/publications/security-advisories/2026-024)).
  306  
  307  ## Update — 2026-12-11T04:38:24Z   … unchanged since 18a820964c840ab25dd398a95fbce9aac474cef8, 535 words, lines 307-320
  321  ## Update — 2026-12-12T04:32:43Z   … unchanged since 18a820964c840ab25dd398a95fbce9aac474cef8, 643 words, lines 321-336
  337  ## Update — 2026-12-13T04:21:47Z   … unchanged since 18a820964c840ab25dd398a95fbce9aac474cef8, 682 words, lines 337-350
  351  ## Update — 2026-12-13T15:22:34Z   … unchanged since 18a820964c840ab25dd398a95fbce9aac474cef8, 384 words, lines 351-358
  359  ## Update — 2026-12-14T04:23:30Z
  360  
  361  Unit 42 reports that between 12 and 13 December 2026 it observed four further clusters exploiting CVE-2026-142748 on its own unpatched honeypot Exchange server. In one automated intrusion that took about 75 seconds, the attacker created a hidden local administrator, enabled RDP and a WinRM listener, then used a self-deleting scheduled task to take ownership of the WinSxS folders the exploit depends on and rename a file there; every later exploit attempt returned HTTP 404, the Sorry operator's return about 4.5 hours later included, while the server stayed unpatched and compromised ([Palo Alto Networks Unit 42, 2026-12-11](https://unit42.paloaltonetworks.com/nemesiis-cve-2026-142748/)). Unit 42 concludes that a server that stops responding to NemesIIS probes is not necessarily patched ([Palo Alto Networks Unit 42, 2026-12-11](https://unit42.paloaltonetworks.com/nemesiis-cve-2026-142748/)). The Sorry operator encrypted the server again on 13 December, about 45 minutes after the exploit path reopened, and the header that carries the payload URL changes on every run, so detections should not rely on it ([Palo Alto Networks Unit 42, 2026-12-11](https://unit42.paloaltonetworks.com/nemesiis-cve-2026-142748/)).
  362  
  363  A different cluster installed a Monero miner on 13 December whose persistence is a DLL in Temporary ASP.NET Files, listed in that folder's `preStartInitList.web`, which loads on every application pool start with no service, scheduled task or Run key involved ([Palo Alto Networks Unit 42, 2026-12-11](https://unit42.paloaltonetworks.com/nemesiis-cve-2026-142748/)). That DLL returns an empty HTTP 200 to NemesIIS-pattern requests that lack the attacker's secret header ([Palo Alto Networks Unit 42, 2026-12-11](https://unit42.paloaltonetworks.com/nemesiis-cve-2026-142748/)). Unit 42 also saw 19 addresses in one /24 range block on 13 December each send one or two requests guessing a different .NET Framework build, which keeps the scan below per-address detection thresholds ([Palo Alto Networks Unit 42, 2026-12-11](https://unit42.paloaltonetworks.com/nemesiis-cve-2026-142748/)).
  364  
  365  Sophos MDR's post of 13 December describes two intrusions. In the first, about 22 hours passed between the first exploit request and a Weaxor encryptor starting as SYSTEM on a Windows Server 2012 R2 host, which Sophos says gets no fix ([Sophos, 2026-12-13](https://www.sophos.com/en-us/blog/nemesiis-leads-to-multiple-strains-of-ransomware)). At that organization seven of 12 IIS servers had the December update installed but had not restarted, so the fix was not in effect, and exploitation stopped on the servers that restarted on the evening of 9 December ([Sophos, 2026-12-13](https://www.sophos.com/en-us/blog/nemesiis-leads-to-multiple-strains-of-ransomware)). One hosting server kept compiling attacker code after two restarts until a further restart, and it was also missing one of the December .NET update packages for its operating system ([Sophos, 2026-12-13](https://www.sophos.com/en-us/blog/nemesiis-leads-to-multiple-strains-of-ransomware)). Sophos says to install every December .NET Framework update Microsoft lists for the OS, confirm the reboot and then confirm that exploitation stopped ([Sophos, 2026-12-13](https://www.sophos.com/en-us/blog/nemesiis-leads-to-multiple-strains-of-ransomware)).
  366  
  367  In the second intrusion the encryptor ran inside the Microsoft-signed `MSBuild.exe` from the standard .NET Framework directory, started by a hidden scheduled task that runs as SYSTEM ([Sophos, 2026-12-13](https://www.sophos.com/en-us/blog/nemesiis-leads-to-multiple-strains-of-ransomware)). Sophos recorded the same chain on 27 servers at 25 organizations from 17:23 UTC on 10 December and says it has not tied the payload to a known ransomware family ([Sophos, 2026-12-13](https://www.sophos.com/en-us/blog/nemesiis-leads-to-multiple-strains-of-ransomware)). In both intrusions the actors attempted encryption only on the IIS servers they had exploited, with no attempt to reach a domain controller ([Sophos, 2026-12-13](https://www.sophos.com/en-us/blog/nemesiis-leads-to-multiple-strains-of-ransomware)). Sophos CTU assesses with moderate confidence that ransomware deployment through NemesIIS will increase in the coming weeks ([Sophos, 2026-12-13](https://www.sophos.com/en-us/blog/nemesiis-leads-to-multiple-strains-of-ransomware)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 18a820964c840ab25dd398a95fbce9aac474cef8: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -10 +10 @@ discovered_at: "2026-12-10T04:42:10Z"
updated_at: [-"2026-12-13T15:22:34Z"-]{+"2026-12-14T04:23:30Z"+}
@@ -23 +23 @@ entities: ["product:microsoft-iis", "product:microsoft-net-framework", "product:
… T1552.005, T1505.003, T1068, T1496.001, T1053.005, T1047, T1486, T1620, T1127.001, T1685, [-T1574.001]-]{+T1574.001, T1136.001, T1222.001]+}
@@ -176,0 +177,4 @@ sources:
  {+- url: "https://www.sophos.com/en-us/blog/nemesiis-leads-to-multiple-strains-of-ransomware"+}
{+    publisher: "Sophos (Managed Detection and Response)"+}
{+    date: "2026-12-13"+}
{+    role: corroborating+}
@@ -208,0 +213,6 @@ evidence:
  {+- quote: "Every later exploit attempt returned HTTP 404, including the Sorry operator's return about 4.5 hours later, yet the server remained unpatched and compromised."+}
{+    publisher: "Palo Alto Networks Unit 42"+}
{+    source_url: "https://unit42.paloaltonetworks.com/nemesiis-cve-2026-142748/"+}
{+  - quote: "Seven had the December update installed but hadn't restarted, so the fix wasn't yet in effect."+}
{+    publisher: "Sophos (Managed Detection and Response)"+}
{+    source_url: "https://www.sophos.com/en-us/blog/nemesiis-leads-to-multiple-strains-of-ransomware"+}
@@ -270,0 +281,11 @@ updates:
  {+- at: "2026-12-14T04:23:30Z"+}
{+    run_id: 2026-12-14T0355Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      Unit 42 reports that an attacker on its honeypot broke the exploit path so every later attempt got+}
{+      HTTP 404 while the server stayed unpatched, so a host that stops answering NemesIIS probes is not+}
{+      necessarily patched, and that a miner persists through an ASP.NET start-up list. Sophos MDR reports+}
{+      ransomware 22 hours after the first exploit request, exploitation continuing where the December+}
{+      update was installed but not restarted or a December package was missing, and an encryptor run+}
{+      inside MSBuild.exe.+}
{+    fields: [body, evidence, sources, techniques]+}
@@ -336,0 +358,10 @@ Siemens' SSA-774070 of 2026-12-10 says the Windows and .NET updates for CVE-2026

{+## Update — 2026-12-14T04:23:30Z+}

{+Unit 42 reports that between 12 and 13 December 2026 it observed … (162 words, whole in the current state above) … detections should not rely on it ([Palo Alto Networks Unit 42, 2026-12-11](https://unit42.paloaltonetworks.com/nemesiis-cve-2026-142748/)).+}

{+A different cluster installed a Monero miner on 13 December whose persistence … (108 words, whole in the current state above) … the scan below per-address detection thresholds ([Palo Alto Networks Unit 42, 2026-12-11](https://unit42.paloaltonetworks.com/nemesiis-cve-2026-142748/)).+}

{+Sophos MDR's post of 13 December describes two intrusions. In the first, … (140 words, whole in the current state above) … OS, confirm the reboot and then confirm that exploitation stopped ([Sophos, 2026-12-13](https://www.sophos.com/en-us/blog/nemesiis-leads-to-multiple-strains-of-ransomware)).+}

{+In the second intrusion the encryptor ran inside the Microsoft-signed `MSBuild.exe` from … (105 words, whole in the current state above) … ransomware deployment through NemesIIS will increase in the coming weeks ([Sophos, 2026-12-13](https://www.sophos.com/en-us/blog/nemesiis-leads-to-multiple-strains-of-ransomware)).+}

# review entries/2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net.md against 2e9ce722997bc98ff3c6cc85d20d6146224932a7 for 2026-12-11T0355Z-intel: current state and every change whole; collapsed: sources 8/18, evidence 3/5, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-142748 (NemesIIS), Microsoft .NET Framework ASP.NET: unauthenticated code injection on IIS exploited within a day of the fix (CVSS 9.8)"
    5  headline: "NemesIIS: one unauthenticated request runs code on IIS with ASP.NET on .NET Framework; exploited, on CISA KEV"
    6  summary: >
    7    CVE-2026-142748 (NemesIIS, CVSS 9.8) lets an unauthenticated attacker run code on any IIS host that serves classic ASP.NET on .NET Framework, which includes Exchange OWA, SharePoint and RD Web Access; Microsoft fixed it on 2026-12-08 and exploitation was reported from 2026-12-09, and CISA's KEV catalogue lists the flaw with known ransomware campaign use.
    8    Patch and restart, then rotate machine keys and secrets on any host exposed since 2026-12-08 that cannot be shown clean, because the observed post-exploitation hunts for them.
    9  discovered_at: "2026-12-10T04:42:10Z"
   10  updated_at: "2026-12-11T04:38:24Z"
   11  event_date: "2026-12-09"
   12  run_id: 2026-12-10T0355Z-intel
   13  priority: critical
   14  immediate_action:
   15    title: "Patch and restart every IIS host with ASP.NET on .NET Framework, then rotate its secrets"
   16    action: >
   17      NemesIIS (CVE-2026-142748) is exploited against IIS hosts running ASP.NET on .NET Framework, a day after Microsoft's 2026-12-08 fix; one unauthenticated request runs code, and Huntress sees the commands search for machine keys, connection strings and credentials.
   18      Install the December .NET Framework update (4.8 at 4.8.4813.0 or later, 4.8.1 at 4.8.9366.0 or later) and restart the server today, internet-facing hosts first (Exchange OWA, SharePoint, RD Web Access, WSUS), and on any host that was unpatched and reachable since 2026-12-08 and cannot be shown clean rotate the machine keys and the secrets the application pool can read.
   19  tags: [vulnerabilities, rce, pre-auth, zero-click, actively-exploited, cisa-kev, patch-available]
   20  regions: [global, switzerland]
   21  sectors: [technology, public-sector]
   22  entities: ["product:microsoft-iis", "product:microsoft-net-framework", "product:microsoft-windows-server-http-sys-iis"]
   23  techniques: [T1190, T1059.001, T1059.003, T1552.001, T1552.005, T1505.003, T1496.001, T1053.005, T1047]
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
   41      status: [patch-available]
   42      affected: "Windows 10 1809, 21H2 and 22H2, Windows 11 24H2 to 26H2, Windows Server 2019, 2022 and 2025 with HTTP/2 or HTTP/3 enabled in HTTP.sys"
   43      fixed: "December 2026 Windows security update"
   44  sources:
        … 8 sources record(s) unchanged since 2e9ce722997bc98ff3c6cc85d20d6146224932a7, lines 45-76
   77    - url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
   78      publisher: "CISA KEV catalogue (release 2026.12.10)"
   79      date: "2026-12-10"
   80      role: corroborating
   81    - url: "https://www.cisa.gov/news-events/alerts/2026/12/10/critical-vulnerability-impacting-aspnet-and-net-framework-requires-immediate-patching"
   82      publisher: "CISA"
   83      date: "2026-12-10"
   84      role: corroborating
   85    - url: "https://www.bitdefender.com/en-us/blog/businessinsights/technical-advisory-nemesiis-rce-in-iis-and-aspnet-framework-cve-2026-142748"
   86      publisher: "Bitdefender Labs"
   87      date: "2026-12-09"
   88      role: corroborating
   89    - url: "https://www.bitdefender.com/en-us/blog/businessinsights/nemesiis-ai-agents-join-edge-exploitation-playbook-in-four-hours"
   90      publisher: "Bitdefender Business Insights"
   91      date: "2026-12-10"
   92      role: corroborating
   93    - url: "https://www.truesec.com/hub/blog/nemesiis-attackers-have-moved-from-testing-to-attack-tools"
   94      publisher: "Truesec"
   95      date: "2026-12-10"
   96      role: corroborating
   97    - url: "https://www.elastic.co/security-labs/threat-command/nemesiis-post-exploitation-hunting-iis"
   98      publisher: "Elastic Security Labs"
   99      date: "2026-12-10"
  100      role: corroborating
  101    - url: "https://cert-portal.siemens.com/productcert/html/ssa-774070.html"
  102      publisher: "Siemens ProductCERT (SSA-774070 V1.1)"
  103      date: "2026-12-10"
  104      role: corroborating
  105    - url: "https://security.business.xerox.com/wp-content/uploads/2026/12/Xerox-Security-Bulletin-XRX26-023-for-NemesIIS-CVE-2026-142748.pdf"
  106      publisher: "Xerox (XRX26-023)"
  107      date: "2026-12-10"
  108      role: corroborating
  109    - url: "https://www.ictjournal.ch/news/2026-12-10/faille-critique-chez-microsoft-neuchatel-a-suspendu-ses-services-en-ligne-par"
  110      publisher: "ICTjournal"
  111      date: "2026-12-10"
  112      role: corroborating
  113    - url: "https://www.microsoft.com/en-us/msrc/blog/2026/12/customer-guidance-for-the-out-of-band-iis-security-update-cve-2026-105519"
  114      publisher: "Microsoft MSRC blog"
  115      date: "2026-12-10"
  116      role: corroborating
  117  closed_sources: []
  118  evidence:
        … 3 evidence record(s) unchanged since 2e9ce722997bc98ff3c6cc85d20d6146224932a7, lines 119-127
  128    - quote: "Among the organizations listed here, it is the only one reporting attempts to execute ransomware on IIS servers, including ransomware identified as Mallox. It does not report completed encryption."
  129      publisher: "Truesec"
  130      source_url: "https://www.truesec.com/hub/blog/nemesiis-attackers-have-moved-from-testing-to-attack-tools"
  131    - quote: "The December .NET update does not change a key that was already read."
  132      publisher: "Elastic Security Labs"
  133      source_url: "https://www.elastic.co/security-labs/threat-command/nemesiis-post-exploitation-hunting-iis"
  134  verification: multi-source
  135  sourcing_note: >
  136    Microsoft owns the CVE record and its fix and, since its revision 2.1 of 2026-12-09, lists the flaw as exploited, as do NCSC-UK, CISA's catalogue and the telemetry of VulnCheck and Huntress. The ransomware link rests on CISA's catalogue flag and on Bitdefender's and Huntress's telemetry, and Truesec notes that Bitdefender does not report completed encryption.
  137  confidence: high
  138  references: []
  139  deep_dive: false
  140  deep_dive_category: null
  141  org_triage: null
  142  classification:
  143    reliability: A
  144    credibility: 1
  145  watchlist_hit: false
  146  actions:
  147    - "Install the December 2026 .NET Framework update and restart every Windows server that runs ASP.NET on .NET Framework, internet-facing IIS first (Exchange OWA, SharePoint, RD Web Access, WSUS), because the vulnerable components stay in memory until the restart."
  148    - "On each such host that was unpatched and reachable since 2026-12-08 and cannot be shown clean, rotate the ASP.NET machine keys and the connection-string and application secrets the application pool can read."
  149  updates:
  150    - at: "2026-12-11T04:38:24Z"
  151      run_id: 2026-12-11T0355Z-intel
  152      type: update
  153      summary: >
  154        CISA's KEV catalogue now flags CVE-2026-142748 for known ransomware campaign use without saying what
  155        the flag rests on; the reports cited here are Bitdefender's attempted Mallox deployments, with no
  156        completed encryption reported by Bitdefender, and Huntress' domain-controller observation. In an
  157        Elastic lab test a cookie forged with a stolen machine key stayed accepted after the vulnerable
  158        entry path was disabled and failed only after key rotation, and CISA and Siemens say to rotate keys.
  159        Microsoft's record now lists the flaw as exploited, Elastic counts about 280 servers with
  160        exploitation activity among 630 reviewed, Siemens and Xerox report supplier impact, and Neuchâtel
  161        says its analyses during the outage found no compromise before it restored its sites.
  162      fields: [body, evidence, sources, sourcing_note, summary, techniques]
  163  migrated_from: null
  164  ---
  165  
  166  Microsoft fixed CVE-2026-142748, a code injection in the ASP.NET runtime-compilation pipeline of .NET Framework, on 2026-12-08: an unauthenticated attacker sends a crafted request to an ASP.NET application that allows runtime compilation, and the code runs with the permissions of the web application; .NET 5 and later and .NET Core are not affected ([Microsoft MSRC, 2026-12-08](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-142748)). CERT-EU says the chain uses `.aspx` files present on every standard Windows installation, so a server needs no custom ASP.NET site ([CERT-EU, 2026-12-09](https://cert.europa.eu/publications/security-advisories/2026-024)).
  167  
  168  NCSC-UK is aware of active exploitation ([NCSC-UK, 2026-12-09](https://www.ncsc.gov.uk/news/active-exploitation-of-vulnerability-affecting-microsoft-net-framework-aspnet)), CISA added the flaw to its catalogue on 2026-12-09 ([CISA, 2026-12-09](https://www.cisa.gov/news-events/alerts/2026/12/09/cisa-adds-six-known-exploited-vulnerabilities-catalog)). Huntress counts 2,261 hosts with exploitation activity as of 2026-12-10 02:30 UTC; at 2026-12-09 21:00 UTC, of over 1,579 servers, most had only been probed, a minority had web shells, credential theft attempts and cryptominers, and a few hands-on-keyboard activity ([Huntress, 2026-12-09](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet)). Its commands searched for ASP.NET machine keys, connection strings, credentials and API secrets ([Huntress, 2026-12-09](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet)).
  169  
  170  The fix needs a restart after the .NET Framework update: watchTowr lists 4.8 fixed at 4.8.4813.0 and 4.8.1 at 4.8.9366.0 ([watchTowr, 2026-12-08](https://watchtowr.com/intelligence/nemesiis-microsoft-iis-remote-code-execution-cve-2026-142748/)), and Huntress says vulnerable components stay in memory until restart ([Huntress, 2026-12-09](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet)). CERT-EU lists no fix for Windows Server 2012 and 2012 R2 and recommends isolating or decommissioning those IIS servers ([CERT-EU, 2026-12-09](https://cert.europa.eu/publications/security-advisories/2026-024)). The same advisory covers IIS2Bleed (CVE-2026-145705, CVSS 7.5), a `web.config` leak through HTTP/2 or HTTP/3 range requests ([CERT-EU, 2026-12-09](https://cert.europa.eu/publications/security-advisories/2026-024)).
  171  
  172  **Exposure:** every IIS host serving classic ASP.NET on .NET Framework 3.5 or 4.6.2 to 4.8.1 is in scope: CERT-EU names Exchange Server and SharePoint Server ([CERT-EU, 2026-12-09](https://cert.europa.eu/publications/security-advisories/2026-024)), and Huntress relays reports naming Outlook on the web, RD Web Access and WSUS ([Huntress, 2026-12-09](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet)). Huntress and watchTowr report that exploitation is believed to need legacy path handling, on in a default web.config and for applications targeting a framework older than 4.6.2 ([Huntress, 2026-12-09](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet); [watchTowr, 2026-12-08](https://watchtowr.com/intelligence/nemesiis-microsoft-iis-remote-code-execution-cve-2026-142748/)). The canton of Neuchâtel said on 2026-12-09 that it had disabled its internet-exposed services after alerts of critical web-publishing server flaws and is applying a patch it dates 2026-12-09, a day after Microsoft's release; its release names no CVE ([Canton of Neuchâtel, 2026-12-09](https://www.ne.ch/communiques-de-presse/vulnerabilite-majeure-sur-les-serveurs-de-publication-web-le-canton-de-neuchatel-prend-des-mesures-preventives)).
  173  
  174  **Detection:** process lineage first: the IIS worker process (`w3wp.exe`) starting the Visual Basic compiler twice per compile, or starting `cmd.exe` with output redirected to a temp file, then discovery tools ([Huntress, 2026-12-09](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet)). Check persistence artifacts (unexpected `.aspx` or script files under web roots, new accounts, scheduled tasks, IIS modules, Defender exclusions) and requests from the server to cloud instance-metadata endpoints ([Huntress, 2026-12-09](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet)). In web logs CERT-EU suggests long URL paths with directory-traversal sequences, cookieless session tokens and encoded Unicode quotation marks, with false positives expected ([CERT-EU, 2026-12-09](https://cert.europa.eu/publications/security-advisories/2026-024)). HTTP status codes do not reliably show whether an exploit worked, and a 404 or 400 on a crafted path does not by itself show a server is patched ([Huntress, 2026-12-09](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet)).
  175  
  176  **Defender takeaway:** patch and restart every IIS host with ASP.NET on .NET Framework today, internet-facing hosts first, then check each host that was unpatched and reachable since 2026-12-08, because Huntress saw exploitation begin on 2026-12-09 ([Huntress, 2026-12-09](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet)), and rotate its machine keys and application secrets where exposure cannot be excluded ([CERT-EU, 2026-12-09](https://cert.europa.eu/publications/security-advisories/2026-024)). Where a host cannot be patched today, Huntress lists disabling legacy path handling, targeting .NET Framework 4.6.2 or later and WAF rules as stopgaps ([Huntress, 2026-12-09](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet)), and CERT-EU adds removing ASP.NET where unneeded ([CERT-EU, 2026-12-09](https://cert.europa.eu/publications/security-advisories/2026-024)).
  177  
  178  ## Update — 2026-12-11T04:38:24Z
  179  
  180  CISA's KEV catalogue now marks the flaw as used in known ransomware campaigns without saying what the flag rests on ([CISA KEV, 2026-12-10](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json)). The ransomware attempts reported in the cited sources are vendor telemetry: Bitdefender reports multiple attempted ransomware deployments on IIS servers, including ransomware detected as Mallox running as SYSTEM ([Bitdefender, 2026-12-09](https://www.bitdefender.com/en-us/blog/businessinsights/technical-advisory-nemesiis-rce-in-iis-and-aspnet-framework-cve-2026-142748)), and Truesec writes that among the organisations it lists Bitdefender is the only one reporting attempts to execute ransomware on IIS servers, and that Bitdefender does not report completed encryption ([Truesec, 2026-12-10](https://www.truesec.com/hub/blog/nemesiis-attackers-have-moved-from-testing-to-attack-tools)). Huntress saw an operator on a domain controller check the rollback snapshot settings of SentinelOne, which it calls a common ransomware precursor ([Huntress, 2026-12-09](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet)). Microsoft's record, revised on 2026-12-09 (revision 2.1), now lists the flaw as exploited ([Microsoft MSRC, 2026-12-08](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-142748)).
  181  
  182  Patching does not evict an attacker who already read the keys. In its isolated lab, Elastic exposed an explicit machine key through the separate IIS2Bleed flaw, and a cookie forged off-host with it was still accepted after the vulnerable HTTP/2 entry path was disabled and failed only after key rotation ([Elastic Security Labs, 2026-12-10](https://www.elastic.co/security-labs/threat-command/nemesiis-post-exploitation-hunting-iis)). The accepted replay looked like an ordinary IIS 200 and produced no endpoint process tree ([Elastic Security Labs, 2026-12-10](https://www.elastic.co/security-labs/threat-command/nemesiis-post-exploitation-hunting-iis)). CISA's alert of 2026-12-10 says to rotate the ASP.NET machine keys on internet-facing or potentially exposed IIS servers after patching and then restart IIS or the host ([CISA, 2026-12-10](https://www.cisa.gov/news-events/alerts/2026/12/10/critical-vulnerability-impacting-aspnet-and-net-framework-requires-immediate-patching)).
  183  
  184  Further hunt material. CISA asks defenders to review WAF, reverse-proxy and IIS logs, HTTPERR logs included, for requests with encoded quotation marks, Unicode punctuation variants or line separators in URL paths ([CISA, 2026-12-10](https://www.cisa.gov/news-events/alerts/2026/12/10/critical-vulnerability-impacting-aspnet-and-net-framework-requires-immediate-patching)). For hosts without IIS access logs, Elastic reports that runtime compilation can leave records in the Temporary ASP.NET Files cache and that in a small lab test, which it says is not a production false-positive estimate, its osquery and YARA hunt over them matched 8 of 8 exploit artifacts and 0 of 8 benign controls ([Elastic Security Labs, 2026-12-10](https://www.elastic.co/security-labs/threat-command/nemesiis-post-exploitation-hunting-iis)). Elastic also warns that child-process telemetry sees nothing when the payload stays inside the worker ([Elastic Security Labs, 2026-12-10](https://www.elastic.co/security-labs/threat-command/nemesiis-post-exploitation-hunting-iis)).
  185  
  186  Scale and suppliers. Elastic reviewed about 19,000 alerts from 630 IIS servers in the 24 hours after exploitation went widespread and counts about 280 with exploitation or post-exploitation activity ([Elastic Security Labs, 2026-12-10](https://www.elastic.co/security-labs/threat-command/nemesiis-post-exploitation-hunting-iis)). Bitdefender analysed 655 organizations in 62 countries through 07:38 UTC on 10 December and dates first exploitation to 08:44 UTC on 9 December, with hands-on activity 3 hours 16 minutes later ([Bitdefender, 2026-12-10](https://www.bitdefender.com/en-us/blog/businessinsights/nemesiis-ai-agents-join-edge-exploitation-playbook-in-four-hours)). Siemens revised SSA-774070 on 2026-12-10 (V1.1) to add Desigo CC family V10, and says installing the security update does not invalidate previously compromised credentials or cryptographic keys ([Siemens ProductCERT, 2026-12-10](https://cert-portal.siemens.com/productcert/html/ssa-774070.html)). Xerox says an impact has been identified on certain Xerox-hosted services, with containment and patching under way ([Xerox, 2026-12-10](https://security.business.xerox.com/wp-content/uploads/2026/12/Xerox-Security-Bulletin-XRX26-023-for-NemesIIS-CVE-2026-142748.pdf)).
  187  
  188  Swiss precedent. ICTjournal reports that the canton of Neuchâtel's second communiqué, of 10 December, confirms the flaws it had acted on are those associated with NemesIIS, that all sites and applications were restored in the night of 9 to 10 December, and that the security analyses run during the outage found neither exploitation nor compromise of systems or data ([ICTjournal, 2026-12-10](https://www.ictjournal.ch/news/2026-12-10/faille-critique-chez-microsoft-neuchatel-a-suspendu-ses-services-en-ligne-par)).
  189  
  190  A separate IIS flaw, CVE-2026-105519, was fixed out of band on 2026-12-10 and Microsoft reports it exploited ([Microsoft MSRC blog, 2026-12-10](https://www.microsoft.com/en-us/msrc/blog/2026/12/customer-guidance-for-the-out-of-band-iis-security-update-cve-2026-105519)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 2e9ce722997bc98ff3c6cc85d20d6146224932a7: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -7 +7 @@ summary: >
… fixed it on 2026-12-08 and exploitation was reported from 2026-12-09, [-with-]{+and CISA's KEV catalogue lists+} the flaw [-on CISA KEV.-]{+with known ransomware campaign use.+}
@@ -10 +10 @@ discovered_at: "2026-12-10T04:42:10Z"
updated_at: [-null-]{+"2026-12-11T04:38:24Z"+}
@@ -23 +23 @@ entities: ["product:microsoft-iis", "product:microsoft-net-framework", "product:
techniques: [T1190, T1059.001, T1059.003, T1552.001, T1552.005, T1505.003, [-T1496.001]-]{+T1496.001, T1053.005, T1047]+}
@@ -76,0 +77,40 @@ sources:
  {+- url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"+}
{+    publisher: "CISA KEV catalogue (release 2026.12.10)"+}
{+    date: "2026-12-10"+}
{+    role: corroborating+}
{+  - url: "https://www.cisa.gov/news-events/alerts/2026/12/10/critical-vulnerability-impacting-aspnet-and-net-framework-requires-immediate-patching"+}
{+    publisher: "CISA"+}
{+    date: "2026-12-10"+}
{+    role: corroborating+}
{+  - url: "https://www.bitdefender.com/en-us/blog/businessinsights/technical-advisory-nemesiis-rce-in-iis-and-aspnet-framework-cve-2026-142748"+}
{+    publisher: "Bitdefender Labs"+}
{+    date: "2026-12-09"+}
{+    role: corroborating+}
{+  - url: "https://www.bitdefender.com/en-us/blog/businessinsights/nemesiis-ai-agents-join-edge-exploitation-playbook-in-four-hours"+}
{+    publisher: "Bitdefender Business Insights"+}
{+    date: "2026-12-10"+}
{+    role: corroborating+}
{+  - url: "https://www.truesec.com/hub/blog/nemesiis-attackers-have-moved-from-testing-to-attack-tools"+}
{+    publisher: "Truesec"+}
{+    date: "2026-12-10"+}
{+    role: corroborating+}
{+  - url: "https://www.elastic.co/security-labs/threat-command/nemesiis-post-exploitation-hunting-iis"+}
{+    publisher: "Elastic Security Labs"+}
{+    date: "2026-12-10"+}
{+    role: corroborating+}
{+  - url: "https://cert-portal.siemens.com/productcert/html/ssa-774070.html"+}
{+    publisher: "Siemens ProductCERT (SSA-774070 V1.1)"+}
{+    date: "2026-12-10"+}
{+    role: corroborating+}
{+  - url: "https://security.business.xerox.com/wp-content/uploads/2026/12/Xerox-Security-Bulletin-XRX26-023-for-NemesIIS-CVE-2026-142748.pdf"+}
{+    publisher: "Xerox (XRX26-023)"+}
{+    date: "2026-12-10"+}
{+    role: corroborating+}
{+  - url: "https://www.ictjournal.ch/news/2026-12-10/faille-critique-chez-microsoft-neuchatel-a-suspendu-ses-services-en-ligne-par"+}
{+    publisher: "ICTjournal"+}
{+    date: "2026-12-10"+}
{+    role: corroborating+}
{+  - url: "https://www.microsoft.com/en-us/msrc/blog/2026/12/customer-guidance-for-the-out-of-band-iis-security-update-cve-2026-105519"+}
{+    publisher: "Microsoft MSRC blog"+}
{+    date: "2026-12-10"+}
{+    role: corroborating+}
@@ -87,0 +128,6 @@ evidence:
  {+- quote: "Among the organizations listed here, it is the only one reporting attempts to execute ransomware on IIS servers, including ransomware identified as Mallox. It does not report completed encryption."+}
{+    publisher: "Truesec"+}
{+    source_url: "https://www.truesec.com/hub/blog/nemesiis-attackers-have-moved-from-testing-to-attack-tools"+}
{+  - quote: "The December .NET update does not change a key that was already read."+}
{+    publisher: "Elastic Security Labs"+}
{+    source_url: "https://www.elastic.co/security-labs/threat-command/nemesiis-post-exploitation-hunting-iis"+}
@@ -90 +136 @@ sourcing_note: >
  Microsoft owns the CVE record and its [-fix; exploitation is stated by-]{+fix and, since its revision 2.1 of 2026-12-09, lists the flaw as exploited, as do+} NCSC-UK, CISA's catalogue and the telemetry of VulnCheck and Huntress. [-Microsoft's own page, last revised 2026-12-09, still lists Exploited: No.-]{+The ransomware link rests on CISA's catalogue flag and on Bitdefender's and Huntress's telemetry, and Truesec notes that Bitdefender does not report completed encryption.+}
@@ -103 +149,14 @@ actions:
updates:
  [-[]-]{+- at: "2026-12-11T04:38:24Z"+}
{+    run_id: 2026-12-11T0355Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      CISA's KEV catalogue now flags CVE-2026-142748 for known ransomware campaign use without saying what+}
{+      the flag rests on; the reports cited here are Bitdefender's attempted Mallox deployments, with no+}
{+      completed encryption reported by Bitdefender, and Huntress' domain-controller observation. In an+}
{+      Elastic lab test a cookie forged with a stolen machine key stayed accepted after the vulnerable+}
{+      entry path was disabled and failed only after key rotation, and CISA and Siemens say to rotate keys.+}
{+      Microsoft's record now lists the flaw as exploited, Elastic counts about 280 servers with+}
{+      exploitation activity among 630 reviewed, Siemens and Xerox report supplier impact, and Neuchâtel+}
{+      says its analyses during the outage found no compromise before it restored its sites.+}
{+    fields: [body, evidence, sources, sourcing_note, summary, techniques]+}
@@ -117,0 +177,14 @@ The fix needs a restart after the .NET Framework update: watchTowr lists 4.8 fix

{+## Update — 2026-12-11T04:38:24Z+}

{+CISA's KEV catalogue now marks the flaw as used in known ransomware … (125 words, whole in the current state above) … 2026-12-09 (revision 2.1), now lists the flaw as exploited ([Microsoft MSRC, 2026-12-08](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-142748)).+}

{+Patching does not evict an attacker who already read the keys. In … (102 words, whole in the current state above) … servers after patching and then restart IIS or the host ([CISA, 2026-12-10](https://www.cisa.gov/news-events/alerts/2026/12/10/critical-vulnerability-impacting-aspnet-and-net-framework-requires-immediate-patching)).+}

{+Further hunt material. CISA asks defenders to review WAF, reverse-proxy and IIS … (111 words, whole in the current state above) … nothing when the payload stays inside the worker ([Elastic Security Labs, 2026-12-10](https://www.elastic.co/security-labs/threat-command/nemesiis-post-exploitation-hunting-iis)).+}

{+Scale and suppliers. Elastic reviewed about 19,000 alerts from 630 IIS servers … (115 words, whole in the current state above) … on certain Xerox-hosted services, with containment and patching under way ([Xerox, 2026-12-10](https://security.business.xerox.com/wp-content/uploads/2026/12/Xerox-Security-Bulletin-XRX26-023-for-NemesIIS-CVE-2026-142748.pdf)).+}

{+Swiss precedent. ICTjournal reports that the canton of Neuchâtel's second communiqué, of … (61 words, whole in the current state above) … outage found neither exploitation nor compromise of systems or data ([ICTjournal, 2026-12-10](https://www.ictjournal.ch/news/2026-12-10/faille-critique-chez-microsoft-neuchatel-a-suspendu-ses-services-en-ligne-par)).+}

{+A separate IIS flaw, CVE-2026-105519, was fixed out of band on 2026-12-10 and Microsoft reports it exploited ([Microsoft MSRC blog, 2026-12-10](https://www.microsoft.com/en-us/msrc/blog/2026/12/customer-guidance-for-the-out-of-band-iis-security-update-cve-2026-105519)).+}

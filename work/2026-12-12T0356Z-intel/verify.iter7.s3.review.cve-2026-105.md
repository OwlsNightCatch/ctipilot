# review entries/2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw.md against 37e38e9f6147e0d4d08e370f5a5f0f284444823e for 2026-12-12T0356Z-intel: current state and every change whole; collapsed: sources 8/10, evidence 2/3, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-105519, Microsoft IIS: path-equivalence flaw exploited, access bypass up to code execution, out-of-band update (CVSS 8.1)"
    5  headline: "Microsoft IIS CVE-2026-105519 exploited: out-of-band Windows update, separate from NemesIIS"
    6  summary: >
    7    CVE-2026-105519 (CVSS 3.1 8.1) lets an unauthenticated attacker bypass access restrictions on an IIS application that uses ASP.NET Forms authentication with configuration-based access rules, and in the worst case run code; Microsoft reports it exploited and shipped out-of-band Windows updates on 2026-12-10, which need a restart (Tenable notes some hotpatch packages do not).
    8    Microsoft's advisory lists the out-of-band Windows updates and, since revision 2, Visual Studio updates, but not the 2026-12-08 .NET Framework update for NemesIIS, so servers patched only for NemesIIS should still take this update.
    9  discovered_at: "2026-12-11T04:31:44Z"
   10  updated_at: "2026-12-12T04:34:18Z"
   11  event_date: "2026-12-10"
   12  run_id: 2026-12-11T0355Z-intel
   13  priority: critical
   14  immediate_action:
   15    title: "Patch IIS servers with the 2026-12-10 out-of-band Windows update and complete any restart the package requires"
   16    action: >
   17      Microsoft reports CVE-2026-105519 exploited and shipped out-of-band Windows updates on 2026-12-10; an unauthenticated network request to an IIS application that uses ASP.NET Forms authentication with configuration-based access rules can bypass those rules and, in the worst case, run code, and Microsoft's advisory lists the out-of-band Windows updates and, since revision 2, Visual Studio updates, but not the 2026-12-08 NemesIIS .NET Framework update.
   18      Install the Windows update (Server 2025 10.0.26100.34034, Server 2022 10.0.20348.6019, Server 2019 and Windows 10 1809 10.0.17763.9625, Server 2016 and Windows 10 1607 10.0.14393.9784, Windows 10 21H2 10.0.19044.7943 and 22H2 10.0.19045.7943, Windows 11 24H2 10.0.26100.10251, 25H2 10.0.26200.10251, 26H1 10.0.28000.3782 and 26H2 10.0.26300.10251) and complete the restart today (the Server 2025 and Windows 11 hotpatch packages need none, per Tenable; Server 2025 hotpatch build 26100.33922, Windows 11 hotpatch builds ending 10187), internet-facing IIS servers first, including those already patched for NemesIIS, and on an unpatched server that was reachable review its IIS logs from before the update for requests to protected endpoints.
   19  tags: [vulnerabilities, rce, auth-bypass, pre-auth, zero-click, actively-exploited, cisa-kev, patch-available]
   20  regions: [global, switzerland]
   21  sectors: [technology, public-sector]
   22  entities: ["product:microsoft-iis"]
   23  techniques: [T1190]
   24  affected_products: ["Microsoft Internet Information Services", "Windows Server 2016", "Windows Server 2019", "Windows Server 2022", "Windows Server 2025", "Windows 10", "Windows 11", "Microsoft Visual Studio"]
   25  cves:
   26    - id: CVE-2026-105519
   27      cvss: "8.1"
   28      epss: null
   29      type: rce
   30      vector: zero-click
   31      auth: pre-auth
   32      status: [exploited, cisa-kev, patch-available]
   33      affected: "Windows 10 versions 1607, 1809, 21H2 and 22H2, Windows 11 versions 24H2, 25H2, 26H1 and 26H2, and Windows Server 2016, 2019, 2022 and 2025, below the fixed builds; Microsoft's revision of 2026-12-11 adds Visual Studio 2017 version 15.9, 2019 version 16.11, 2022 version 17.14, and 2026 versions 18.11 and 18.13"
   34      fixed: "Windows Server 2025 10.0.26100.34034 (KB5143580), Windows Server 2022 10.0.20348.6019 (KB5143584), Windows Server 2019 and Windows 10 1809 10.0.17763.9625, Windows Server 2016 and Windows 10 1607 10.0.14393.9784, Windows 10 21H2 10.0.19044.7943 and 22H2 10.0.19045.7943, Windows 11 24H2 10.0.26100.10251, 25H2 10.0.26200.10251, 26H1 10.0.28000.3782 and 26H2 10.0.26300.10251; hotpatch packages that need no restart: Windows Server 2025 OS Build 26100.33922 (KB5143588) and Windows 11 24H2 26100.10187, 25H2 26200.10187 and 26H2 26300.10187 (KB5143587)"
   35  sources:
        … 8 sources record(s) unchanged since 37e38e9f6147e0d4d08e370f5a5f0f284444823e, lines 36-67
   68    - url: "https://www.microsoft.com/en-us/security/blog/2026/12/11/critical-asp-net-iis-vulnerabilities-exploitation-mitigation-microsoft-defender-guidance/"
   69      publisher: "Microsoft Threat Intelligence"
   70      date: "2026-12-11"
   71      role: corroborating
   72    - url: "https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet"
   73      publisher: "Huntress"
   74      date: "2026-12-09"
   75      role: corroborating
   76  closed_sources: []
   77  evidence:
        … 2 evidence record(s) unchanged since 37e38e9f6147e0d4d08e370f5a5f0f284444823e, lines 78-83
   84    - quote: "Note that this exploit does not leave evidence on disk making webserver request logs the primary source of evidence."
   85      publisher: "Microsoft Threat Intelligence"
   86      source_url: "https://www.microsoft.com/en-us/security/blog/2026/12/11/critical-asp-net-iis-vulnerabilities-exploitation-mitigation-microsoft-defender-guidance/"
   87  verification: single-source
   88  sourcing_note: >
   89    Microsoft owns the record, the fix and the exploitation statement, and the Canadian Centre for Cyber Security and Tenable restate it.
   90    CISA lists the flaw in its catalogue without naming its evidence, so no cited page shows a second assessor.
   91  confidence: high
   92  references: ["2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net"]
   93  deep_dive: false
   94  deep_dive_category: null
   95  org_triage: null
   96  classification:
   97    reliability: A
   98    credibility: 2
   99  watchlist_hit: false
  100  actions:
  101    - "Install the 2026-12-10 out-of-band Windows update for each IIS server's Windows release and restart it where the package needs one (Tenable notes some hotpatch packages do not), internet-facing servers first, including servers already patched for NemesIIS on 2026-12-08, because Microsoft's advisory lists the out-of-band Windows updates (and, since revision 2, Visual Studio updates) but not the NemesIIS .NET Framework update."
  102  updates:
  103    - at: "2026-12-12T04:34:18Z"
  104      run_id: 2026-12-12T0356Z-intel
  105      type: update
  106      summary: >
  107        Microsoft revised its CVE-2026-105519 record on 2026-12-11 to add Visual Studio 2017 to 2026
  108        versions as affected. Its threat-intelligence post of the same day describes the flaw as crafted
  109        cookieless path and query sequences that make IIS read the request path differently, lists the
  110        impact by configuration, assesses that actors are highly likely to use agentic frameworks to speed
  111        exploitation, and names restricting access and Azure WAF rules as interim measures. Huntress had not
  112        seen evidence of exploitation across its customer base as of its 2026-12-10 update.
  113      fields: [body, affected_products, cves, sources, evidence, summary, immediate_action, actions]
  114  migrated_from: null
  115  ---
  116  
  117  Microsoft shipped out-of-band Windows updates on 2026-12-10 for CVE-2026-105519, an improper resolution of path equivalence in Internet Information Services that it rates Critical (CVSS 3.1 8.1: network, high attack complexity, no privileges) and marks publicly disclosed and exploited ([Microsoft MSRC, 2026-12-10](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-105519)). CISA added it to its Known Exploited Vulnerabilities catalogue the same day ([CISA, 2026-12-10](https://www.cisa.gov/news-events/alerts/2026/12/10/cisa-adds-four-known-exploited-vulnerabilities-catalog)).
  118  
  119  An unauthenticated attacker sends a crafted network request to an application served by IIS that uses ASP.NET Forms authentication together with configuration-based access restrictions on a protected endpoint; the result ranges from bypassed access restrictions and information exposure to denial of service and, in the worst case, remote code execution ([Microsoft MSRC, 2026-12-10](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-105519)). The update needs a restart: "You are not protected until the restart is complete" ([Microsoft MSRC, 2026-12-10](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-105519)). Tenable noted on 2026-12-10, before revision 2, that Microsoft's advisory lists only the out-of-band Windows updates, not the 2026-12-08 .NET Framework updates ([Tenable, 2026-12-10](https://www.tenable.com/blog/cve-2026-105519-frequently-asked-questions-about-microsoft-iis-zero-day-vulnerability-patched)). Tenable says at least one GitHub repository claims a proof of concept, which it has not verified ([Tenable, 2026-12-10](https://www.tenable.com/blog/cve-2026-105519-frequently-asked-questions-about-microsoft-iis-zero-day-vulnerability-patched)); Censys found none as of 2026-12-10 ([Censys, 2026-12-10](https://censys.com/advisory/cve-2026-105519/)).
  120  
  121  **Exposure:** an IIS server that hosts an application using ASP.NET Forms authentication with configuration-based access restrictions on a protected endpoint; not every deployment uses these settings ([Tenable, 2026-12-10](https://www.tenable.com/blog/cve-2026-105519-frequently-asked-questions-about-microsoft-iis-zero-day-vulnerability-patched)). The Canadian Centre for Cyber Security lists the fixed build for each Windows release ([Canadian Centre for Cyber Security, 2026-12-10](https://cyber.gc.ca/en/alerts-advisories/al26-031-vulnerability-impacting-microsoft-internet-information-services-iis-cve-2026-105519)). Microsoft revised the advisory on 2026-12-11 (revision 2) to add Visual Studio 2017 version 15.9, 2019 version 16.11, 2022 version 17.14 and 2026 versions 18.11 and 18.13 as also affected ([Microsoft MSRC, 2026-12-10](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-105519)). Microsoft's hotpatch packages need no restart, KB5143587 at builds ending 10187 for 24H2, 25H2 and 26H2 ([Microsoft Support, 2026-12-10](https://support.microsoft.com/en-us/servicing/os/hotpatch/windows-11/2026/kb5143587-windows-11-24h2-25h2-26h2-security-update)) and KB5143588 at 26100.33922 for Server 2025 ([Microsoft Support, 2026-12-10](https://support.microsoft.com/en-us/servicing/os/hotpatch/windows-server-2025/2026/kb5143588-windows-server-2025-security-update)). Censys notes Windows Server 2012 and 2012 R2 are not among the releases Microsoft lists ([Censys, 2026-12-10](https://censys.com/advisory/cve-2026-105519/)).
  122  
  123  **Detection:** web access logs on the IIS server: successful responses on protected paths from sessions that never authenticated. Censys suggests reviewing, for a server reachable while unpatched, the logs from before the update for requests to protected endpoints ([Censys, 2026-12-10](https://censys.com/advisory/cve-2026-105519/)). Process and endpoint telemetry: Microsoft names Defender for Endpoint detections for a suspicious .NET assembly loaded by the IIS worker process, possible IIS compromise or web shell and suspicious web server process behaviour ([Microsoft MSRC blog, 2026-12-10](https://www.microsoft.com/en-us/msrc/blog/2026/12/customer-guidance-for-the-out-of-band-iis-security-update-cve-2026-105519)). Microsoft's own hunt reviews request-path telemetry in IIS, WAF and SIEM logs for cookieless `(X(` markers, traversal sequences such as `/..?` and `%2e%2e`, or `WebResource.axd`, followed by unexpected access to protected pages or IIS errors and crashes, and says the exploit leaves no evidence on disk, so request logs are the primary evidence ([Microsoft Threat Intelligence, 2026-12-11](https://www.microsoft.com/en-us/security/blog/2026/12/11/critical-asp-net-iis-vulnerabilities-exploitation-mitigation-microsoft-defender-guidance/)). On a classic ASP.NET on .NET Framework server with suspected threat actor activity, Microsoft says to investigate whether ASP.NET machine keys or other sensitive information were exposed, because attackers may use stolen machine keys to keep access after the update, and rotating keys alone neither removes the attacker nor replaces the update ([Microsoft MSRC blog, 2026-12-10](https://www.microsoft.com/en-us/msrc/blog/2026/12/customer-guidance-for-the-out-of-band-iis-security-update-cve-2026-105519)).
  124  
  125  **Defender takeaway:** patch and restart IIS servers that host Forms-authentication applications with access rules today, internet-facing and business-critical ones first, even where the NemesIIS update is already installed; the interim measures Microsoft names, restricting access to the applications and Azure WAF rules, do not replace the update ([Microsoft Threat Intelligence, 2026-12-11](https://www.microsoft.com/en-us/security/blog/2026/12/11/critical-asp-net-iis-vulnerabilities-exploitation-mitigation-microsoft-defender-guidance/)).
  126  
  127  ## Update — 2026-12-12T04:34:18Z
  128  
  129  Microsoft revised its record on 2026-12-11 (revision 2) to add Microsoft Visual Studio 2017 version 15.9, 2019 version 16.11, 2022 version 17.14 and 2026 versions 18.11 and 18.13 to its Security Updates table because these products are also affected, and strongly recommends that customers using them install the updates ([Microsoft MSRC, 2026-12-10](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-105519)).
  130  
  131  Microsoft Threat Intelligence's post of 2026-12-11 describes the flaw as crafted cookieless path and query sequences that make IIS interpret the request path differently, which can bypass authorization checks, and in some configurations trigger an out-of-bounds read or crash the worker process ([Microsoft Threat Intelligence, 2026-12-11](https://www.microsoft.com/en-us/security/blog/2026/12/11/critical-asp-net-iis-vulnerabilities-exploitation-mitigation-microsoft-defender-guidance/)). It lists the impact, depending on configuration, as access-restriction bypass, exposure of sensitive information or source code, denial of service or remote code execution, and machine-key extraction on classic ASP.NET ([Microsoft Threat Intelligence, 2026-12-11](https://www.microsoft.com/en-us/security/blog/2026/12/11/critical-asp-net-iis-vulnerabilities-exploitation-mitigation-microsoft-defender-guidance/)). It assesses that threat actors are highly likely to use agentic offensive frameworks to accelerate exploitation of this flaw, as it observed for NemesIIS ([Microsoft Threat Intelligence, 2026-12-11](https://www.microsoft.com/en-us/security/blog/2026/12/11/critical-asp-net-iis-vulnerabilities-exploitation-mitigation-microsoft-defender-guidance/)). Its interim measures for servers that cannot be updated yet are restricting access and Azure WAF rules on Azure Front Door or Azure Application Gateway, and it says they do not replace the update; the ASP.NET configuration switches it lists apply to NemesIIS only ([Microsoft Threat Intelligence, 2026-12-11](https://www.microsoft.com/en-us/security/blog/2026/12/11/critical-asp-net-iis-vulnerabilities-exploitation-mitigation-microsoft-defender-guidance/)).
  132  
  133  Huntress said in its update of 2026-12-10 that it believed it had reproduced the bypass and the fix in its lab and had not seen evidence of exploitation of the flaw across its customer base ([Huntress, 2026-12-09](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 37e38e9f6147e0d4d08e370f5a5f0f284444823e: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -8 +8 @@ summary: >
  Microsoft's advisory lists[-only-] the out-of-band Windows {+updates and, since revision 2, Visual Studio+} updates, {+but+} not the 2026-12-08 .NET Framework update for NemesIIS, so servers …
@@ -10 +10 @@ discovered_at: "2026-12-11T04:31:44Z"
updated_at: [-null-]{+"2026-12-12T04:34:18Z"+}
@@ -17 +17 @@ immediate_action:
… in the worst case, run code, and Microsoft's advisory lists[-only-] the out-of-band Windows {+updates and, since revision 2, Visual Studio+} updates, {+but+} not the 2026-12-08 NemesIIS .NET Framework update.
@@ -24 +24 @@ techniques: [T1190]
… 2019", "Windows Server 2022", "Windows Server 2025", "Windows 10", "Windows [-11"]-]{+11", "Microsoft Visual Studio"]+}
@@ -33 +33 @@ cves:
… Windows Server 2016, 2019, 2022 and 2025, below the fixed [-builds"-]{+builds; Microsoft's revision of 2026-12-11 adds Visual Studio 2017 version 15.9, 2019 version 16.11, 2022 version 17.14, and 2026 versions 18.11 and 18.13"+}
@@ -67,0 +68,8 @@ sources:
  {+- url: "https://www.microsoft.com/en-us/security/blog/2026/12/11/critical-asp-net-iis-vulnerabilities-exploitation-mitigation-microsoft-defender-guidance/"+}
{+    publisher: "Microsoft Threat Intelligence"+}
{+    date: "2026-12-11"+}
{+    role: corroborating+}
{+  - url: "https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet"+}
{+    publisher: "Huntress"+}
{+    date: "2026-12-09"+}
{+    role: corroborating+}
@@ -75,0 +84,3 @@ evidence:
  {+- quote: "Note that this exploit does not leave evidence on disk making webserver request logs the primary source of evidence."+}
{+    publisher: "Microsoft Threat Intelligence"+}
{+    source_url: "https://www.microsoft.com/en-us/security/blog/2026/12/11/critical-asp-net-iis-vulnerabilities-exploitation-mitigation-microsoft-defender-guidance/"+}
@@ -90,2 +101,13 @@ actions:
… already patched for NemesIIS on 2026-12-08, because Microsoft's advisory lists[-only-] the out-of-band Windows [-updates."-]{+updates (and, since revision 2, Visual Studio updates) but not the NemesIIS .NET Framework update."+}
updates:
  [-[]-]{+- at: "2026-12-12T04:34:18Z"+}
{+    run_id: 2026-12-12T0356Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      Microsoft revised its CVE-2026-105519 record on 2026-12-11 to add Visual Studio 2017 to 2026+}
{+      versions as affected. Its threat-intelligence post of the same day describes the flaw as crafted+}
{+      cookieless path and query sequences that make IIS read the request path differently, lists the+}
{+      impact by configuration, assesses that actors are highly likely to use agentic frameworks to speed+}
{+      exploitation, and names restricting access and Azure WAF rules as interim measures. Huntress had not+}
{+      seen evidence of exploitation across its customer base as of its 2026-12-10 update.+}
{+    fields: [body, affected_products, cves, sources, evidence, summary, immediate_action, actions]+}
@@ -97 +119,9 @@ Microsoft shipped out-of-band Windows updates on 2026-12-10 for CVE-2026-105519,
… protected until the restart is complete" ([Microsoft MSRC, 2026-12-10](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-105519)). Tenable [-notes-]{+noted on 2026-12-10, before revision 2,+} that Microsoft's advisory lists only the out-of-band Windows updates, not …

{+**Exposure:** an IIS server that hosts an application using ASP.NET Forms authentication … (127 words, whole in the current state above) … and 2012 R2 are not among the releases Microsoft lists ([Censys, 2026-12-10](https://censys.com/advisory/cve-2026-105519/)).+}

{+**Detection:** web access logs on the IIS server: successful responses on protected … (190 words, whole in the current state above) … neither removes the attacker nor replaces the update ([Microsoft MSRC blog, 2026-12-10](https://www.microsoft.com/en-us/msrc/blog/2026/12/customer-guidance-for-the-out-of-band-iis-security-update-cve-2026-105519)).+}

{+**Defender takeaway:** patch and restart IIS servers that host Forms-authentication applications with … (51 words, whole in the current state above) … Azure WAF rules, do not replace the update ([Microsoft Threat Intelligence, 2026-12-11](https://www.microsoft.com/en-us/security/blog/2026/12/11/critical-asp-net-iis-vulnerabilities-exploitation-mitigation-microsoft-defender-guidance/)).+}

{+## Update — 2026-12-12T04:34:18Z+}
@@ -99 +129 @@ An unauthenticated attacker sends a crafted network request to an application se
[-**Exposure:** an IIS server that hosts an application using ASP.NET Forms authentication with configuration-based access restrictions-]{+Microsoft revised its record+} on [-a protected endpoint;-]{+2026-12-11 (revision 2) to add+} Microsoft [-notes not every deployment uses these settings ([Tenable, 2026-12-10](https://www.tenable.com/blog/cve-2026-105519-frequently-asked-questions-about-microsoft-iis-zero-day-vulnerability-patched)). The Canadian Centre for Cyber Security lists the fixed builds: Windows 10 1607 and Server 2016 at 10.0.14393.9784, 1809 and Server-]{+Visual Studio 2017 version 15.9,+} 2019 [-at 10.0.17763.9625, 21H2 at 10.0.19044.7943, 22H2 at 10.0.19045.7943, Windows 11 24H2 at 10.0.26100.10251, 25H2 at 10.0.26200.10251, 26H1 at 10.0.28000.3782 and 26H2 at 10.0.26300.10251, Server 2022 at 10.0.20348.6019 and Server 2025 at 10.0.26100.34034 ([Canadian Centre for Cyber Security, 2026-12-10](https://cyber.gc.ca/en/alerts-advisories/al26-031-vulnerability-impacting-microsoft-internet-information-services-iis-cve-2026-105519)), and Tenable the KB numbers, KB5143580 for Server 2025 and KB5143584 for Server-]{+version 16.11,+} 2022 [-([Tenable, 2026-12-10](https://www.tenable.com/blog/cve-2026-105519-frequently-asked-questions-about-microsoft-iis-zero-day-vulnerability-patched)). Microsoft's hotpatch packages need no restart, KB5143587 at builds ending 10187 for 24H2, 25H2 and 26H2 ([Microsoft Support, 2026-12-10](https://support.microsoft.com/en-us/servicing/os/hotpatch/windows-11/2026/kb5143587-windows-11-24h2-25h2-26h2-security-update))-]{+version 17.14+} and [-KB5143588 at 26100.33922 for Server 2025 ([Microsoft Support, 2026-12-10](https://support.microsoft.com/en-us/servicing/os/hotpatch/windows-server-2025/2026/kb5143588-windows-server-2025-security-update)). Censys notes Windows Server 2012-]{+2026 versions 18.11+} and [-2012 R2-]{+18.13 to its Security Updates table because these products+} are [-not among-]{+also affected, and strongly recommends that customers using them install+} the [-releases Microsoft lists ([Censys, 2026-12-10](https://censys.com/advisory/cve-2026-105519/)).-]{+updates ([Microsoft MSRC, 2026-12-10](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-105519)).+}
@@ -101 +131 @@ An unauthenticated attacker sends a crafted network request to an application se
[-**Detection:** web access logs on-]{+Microsoft Threat Intelligence's post of 2026-12-11 describes+} the [-IIS server: successful responses on protected paths from sessions-]{+flaw as crafted cookieless path and query sequences+} that [-never authenticated ([Microsoft MSRC, 2026-12-10](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-105519)). The Canadian Centre says to look in-]{+make+} IIS [-and security logs for unusual encoded characters in URL paths ([Canadian Centre for Cyber Security, 2026-12-10](https://cyber.gc.ca/en/alerts-advisories/al26-031-vulnerability-impacting-microsoft-internet-information-services-iis-cve-2026-105519)), and Censys suggests reviewing, for a server reachable while unpatched,-]{+interpret+} the [-logs from before the update for requests to protected endpoints ([Censys, 2026-12-10](https://censys.com/advisory/cve-2026-105519/)). Process-]{+request path differently, which can bypass authorization checks,+} and [-endpoint telemetry: Microsoft names Defender for Endpoint detections for a suspicious .NET assembly loaded by-]{+in some configurations trigger an out-of-bounds read or crash+} the[-IIS-] worker[-process, possible IIS compromise or web shell and suspicious web server-] process[-behaviour, and a Defender Antivirus protection for the exploitation-] ([Microsoft [-MSRC blog, 2026-12-10](https://www.microsoft.com/en-us/msrc/blog/2026/12/customer-guidance-for-the-out-of-band-iis-security-update-cve-2026-105519)). On a-]{+Threat Intelligence, 2026-12-11](https://www.microsoft.com/en-us/security/blog/2026/12/11/critical-asp-net-iis-vulnerabilities-exploitation-mitigation-microsoft-defender-guidance/)). It lists the impact, depending on configuration, as access-restriction bypass, exposure of sensitive information or source code, denial of service or remote code execution, and machine-key extraction on+} classic ASP.NET [-on .NET Framework server with suspected-]{+([Microsoft Threat Intelligence, 2026-12-11](https://www.microsoft.com/en-us/security/blog/2026/12/11/critical-asp-net-iis-vulnerabilities-exploitation-mitigation-microsoft-defender-guidance/)). It assesses that+} threat [-actor activity, Microsoft says-]{+actors are highly likely+} to[-investigate whether ASP.NET machine keys or other sensitive information were exposed, because attackers may-] use [-stolen machine keys-]{+agentic offensive frameworks+} to [-keep-]{+accelerate exploitation of this flaw, as it observed for NemesIIS ([Microsoft Threat Intelligence, 2026-12-11](https://www.microsoft.com/en-us/security/blog/2026/12/11/critical-asp-net-iis-vulnerabilities-exploitation-mitigation-microsoft-defender-guidance/)). Its interim measures for servers that cannot be updated yet are restricting+} access[-after the update,-] and [-rotating keys alone neither removes-]{+Azure WAF rules on Azure Front Door or Azure Application Gateway, and it says they do not replace+} the [-attacker nor replaces-]{+update;+} the [-update-]{+ASP.NET configuration switches it lists apply to NemesIIS only+} ([Microsoft [-MSRC blog, 2026-12-10](https://www.microsoft.com/en-us/msrc/blog/2026/12/customer-guidance-for-the-out-of-band-iis-security-update-cve-2026-105519)).-]{+Threat Intelligence, 2026-12-11](https://www.microsoft.com/en-us/security/blog/2026/12/11/critical-asp-net-iis-vulnerabilities-exploitation-mitigation-microsoft-defender-guidance/)).+}
@@ -103 +133 @@ An unauthenticated attacker sends a crafted network request to an application se
[-**Defender takeaway:** patch and restart IIS servers-]{+Huntress said in its update of 2026-12-10+} that [-host Forms-authentication applications with access rules today, internet-facing and business-critical ones first, even where-]{+it believed it had reproduced+} the [-NemesIIS update is already installed;-]{+bypass and+} the [-only interim measure Microsoft names is an Azure Front Door WAF rule for applications already behind it, which does-]{+fix in its lab and had+} not [-replace-]{+seen evidence of exploitation of+} the [-update ([Microsoft MSRC blog, 2026-12-10](https://www.microsoft.com/en-us/msrc/blog/2026/12/customer-guidance-for-the-out-of-band-iis-security-update-cve-2026-105519)).-]{+flaw across its customer base ([Huntress, 2026-12-09](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet)).+}

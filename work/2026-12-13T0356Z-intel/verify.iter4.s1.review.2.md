# review entries/2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw.md against 6a5743d1d3466a1e6ce1e9d19e7d123dabfca0ec for 2026-12-13T0356Z-intel: current state and every change whole; collapsed: sources 10/11, evidence 3/3, updates 1/2, sections 1/2 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-105519, Microsoft IIS: path-equivalence flaw exploited, access bypass up to code execution, out-of-band update (CVSS 8.1)"
    5  headline: "Microsoft IIS CVE-2026-105519 exploited: out-of-band Windows update, separate from NemesIIS"
    6  summary: >
    7    CVE-2026-105519 (CVSS 3.1 8.1) lets an unauthenticated attacker bypass access restrictions on an IIS application that uses ASP.NET Forms authentication or URL-based authorization, and in the worst case run code; Microsoft reports it exploited and shipped out-of-band Windows updates on 2026-12-10, which need a restart (Tenable notes some hotpatch packages do not).
    8    Microsoft's advisory lists the out-of-band Windows updates and, since revision 2, Visual Studio updates, but not the 2026-12-08 .NET Framework update for NemesIIS, so servers patched only for NemesIIS should still take this update. 0patch says Windows Server 2008 R2, 2012 and 2012 R2 did not receive IIS updates and ships micropatches for them.
    9  discovered_at: "2026-12-11T04:31:44Z"
   10  updated_at: "2026-12-13T04:22:18Z"
   11  event_date: "2026-12-10"
   12  run_id: 2026-12-11T0355Z-intel
   13  priority: critical
   14  immediate_action:
   15    title: "Patch IIS servers with the 2026-12-10 out-of-band Windows update and complete any restart the package requires"
   16    action: >
   17      Microsoft reports CVE-2026-105519 exploited and shipped out-of-band Windows updates on 2026-12-10; an unauthenticated network request to an IIS application that uses ASP.NET Forms authentication or URL-based authorization can bypass its access rules and, in the worst case, run code, and Microsoft's advisory lists the out-of-band Windows updates and, since revision 2, Visual Studio updates, but not the 2026-12-08 NemesIIS .NET Framework update.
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
        … 10 sources record(s) unchanged since 6a5743d1d3466a1e6ce1e9d19e7d123dabfca0ec, lines 36-75
   76    - url: "https://0patch.com/blog/micropatches-released-for-microsoft-internet-information-services-rce-vulnerabili"
   77      publisher: "ACROS Security (0patch)"
   78      date: "2026-12-12"
   79      role: corroborating
   80  closed_sources: []
   81  evidence:
        … 3 evidence record(s) unchanged since 6a5743d1d3466a1e6ce1e9d19e7d123dabfca0ec, lines 82-90
   91  verification: single-source
   92  sourcing_note: >
   93    Microsoft owns the record, the fix and the exploitation statement, and the Canadian Centre for Cyber Security and Tenable restate it.
   94    CISA lists the flaw in its catalogue without naming its evidence, so no cited page shows a second assessor, and the legacy-release statement is 0patch's own account.
   95  confidence: high
   96  references: ["2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net"]
   97  deep_dive: false
   98  deep_dive_category: null
   99  org_triage: null
  100  classification:
  101    reliability: A
  102    credibility: 2
  103  watchlist_hit: false
  104  actions:
  105    - "Install the 2026-12-10 out-of-band Windows update for each IIS server's Windows release and restart it where the package needs one (Tenable notes some hotpatch packages do not), internet-facing servers first, including servers already patched for NemesIIS on 2026-12-08, because Microsoft's advisory lists the out-of-band Windows updates (and, since revision 2, Visual Studio updates) but not the NemesIIS .NET Framework update."
  106  updates:
  107  … 2026-12-12T04:34:18Z update: Microsoft revised its CVE-2026-105519 record on 2026-12-11 to add Visual Studio 2017 to 2026 versions as affected. Its threat-intelligence post of the same day describes the flaw as crafted cookieless path and query sequences that make IIS read the request path differently, lists the impact by configuration, assesses that actors are highly likely to use agentic frameworks to speed exploitation, and names restricting access and Azure WAF rules as interim measures. Huntress had not seen evidence of exploitation across its customer base as of its 2026-12-10 update.
  118    - at: "2026-12-13T04:22:18Z"
  119      run_id: 2026-12-13T0356Z-intel
  120      type: update
  121      summary: >
  122        0patch says Windows Server 2008 R2, 2012 and 2012 R2 did not receive IIS updates for CVE-2026-105519
  123        and ships micropatches for them, names the flawed IIS function, and describes the chain from reading
  124        protected files to code execution through a static machineKey. Microsoft's advisory, revised on
  125        2026-12-12 (revision 2.1), now says exploitation requires an application that uses ASP.NET Forms
  126        authentication or URL-based authorization, wider than the Forms-authentication-with-access-rules
  127        condition stated before.
  128      fields: [body, sources, sourcing_note, summary, immediate_action]
  129  migrated_from: null
  130  ---
  131  
  132  Microsoft shipped out-of-band Windows updates on 2026-12-10 for CVE-2026-105519, an improper resolution of path equivalence in Internet Information Services that it rates Critical (CVSS 3.1 8.1: network, high attack complexity, no privileges) and marks publicly disclosed and exploited ([Microsoft MSRC, 2026-12-10](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-105519)). CISA added it to its Known Exploited Vulnerabilities catalogue the same day ([CISA, 2026-12-10](https://www.cisa.gov/news-events/alerts/2026/12/10/cisa-adds-four-known-exploited-vulnerabilities-catalog)).
  133  
  134  An unauthenticated attacker sends a crafted network request to an application served by IIS that uses ASP.NET Forms authentication or URL-based authorization; the result ranges from bypassed access restrictions and information exposure to denial of service and, in the worst case, remote code execution ([Microsoft MSRC, 2026-12-10](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-105519)). The update needs a restart: "You are not protected until the restart is complete" ([Microsoft MSRC, 2026-12-10](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-105519)). Tenable noted on 2026-12-10, before revision 2, that Microsoft's advisory lists only the out-of-band Windows updates, not the 2026-12-08 .NET Framework updates ([Tenable, 2026-12-10](https://www.tenable.com/blog/cve-2026-105519-frequently-asked-questions-about-microsoft-iis-zero-day-vulnerability-patched)). Tenable says at least one GitHub repository claims a proof of concept, which it has not verified ([Tenable, 2026-12-10](https://www.tenable.com/blog/cve-2026-105519-frequently-asked-questions-about-microsoft-iis-zero-day-vulnerability-patched)); Censys found none as of 2026-12-10 ([Censys, 2026-12-10](https://censys.com/advisory/cve-2026-105519/)).
  135  
  136  **Exposure:** an IIS server that hosts an application using ASP.NET Forms authentication or URL-based authorization, as revised on 2026-12-12 (revision 2.1) ([Microsoft MSRC, 2026-12-10](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-105519)); Tenable, relaying the earlier wording of 2026-12-10, notes that not every deployment uses these settings ([Tenable, 2026-12-10](https://www.tenable.com/blog/cve-2026-105519-frequently-asked-questions-about-microsoft-iis-zero-day-vulnerability-patched)). The Canadian Centre for Cyber Security lists the fixed build for each Windows release ([Canadian Centre for Cyber Security, 2026-12-10](https://cyber.gc.ca/en/alerts-advisories/al26-031-vulnerability-impacting-microsoft-internet-information-services-iis-cve-2026-105519)). Microsoft revised the advisory on 2026-12-11 (revision 2) to add Visual Studio 2017 version 15.9, 2019 version 16.11, 2022 version 17.14 and 2026 versions 18.11 and 18.13 as also affected ([Microsoft MSRC, 2026-12-10](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-105519)). Microsoft's hotpatch packages need no restart, KB5143587 at builds ending 10187 for 24H2, 25H2 and 26H2 ([Microsoft Support, 2026-12-10](https://support.microsoft.com/en-us/servicing/os/hotpatch/windows-11/2026/kb5143587-windows-11-24h2-25h2-26h2-security-update)) and KB5143588 at 26100.33922 for Server 2025 ([Microsoft Support, 2026-12-10](https://support.microsoft.com/en-us/servicing/os/hotpatch/windows-server-2025/2026/kb5143588-windows-server-2025-security-update)). Censys notes Windows Server 2012 and 2012 R2 are not among the releases Microsoft lists ([Censys, 2026-12-10](https://censys.com/advisory/cve-2026-105519/)).
  137  
  138  **Detection:** web access logs on the IIS server: successful responses on protected paths from sessions that never authenticated. Censys suggests reviewing, for a server reachable while unpatched, the logs from before the update for requests to protected endpoints ([Censys, 2026-12-10](https://censys.com/advisory/cve-2026-105519/)). Process and endpoint telemetry: Microsoft names Defender for Endpoint detections for a suspicious .NET assembly loaded by the IIS worker process, possible IIS compromise or web shell and suspicious web server process behaviour ([Microsoft MSRC blog, 2026-12-10](https://www.microsoft.com/en-us/msrc/blog/2026/12/customer-guidance-for-the-out-of-band-iis-security-update-cve-2026-105519)). Microsoft's own hunt reviews request-path telemetry in IIS, WAF and SIEM logs for cookieless `(X(` markers, traversal sequences such as `/..?` and `%2e%2e`, or `WebResource.axd`, followed by unexpected access to protected pages or IIS errors and crashes, and says the exploit leaves no evidence on disk, so request logs are the primary evidence ([Microsoft Threat Intelligence, 2026-12-11](https://www.microsoft.com/en-us/security/blog/2026/12/11/critical-asp-net-iis-vulnerabilities-exploitation-mitigation-microsoft-defender-guidance/)). On a classic ASP.NET on .NET Framework server with suspected threat actor activity, Microsoft says to investigate whether ASP.NET machine keys or other sensitive information were exposed, because attackers may use stolen machine keys to keep access after the update, and rotating keys alone neither removes the attacker nor replaces the update ([Microsoft MSRC blog, 2026-12-10](https://www.microsoft.com/en-us/msrc/blog/2026/12/customer-guidance-for-the-out-of-band-iis-security-update-cve-2026-105519)).
  139  
  140  **Defender takeaway:** patch and restart IIS servers that host Forms-authentication or URL-based-authorization applications today, internet-facing and business-critical ones first, even where the NemesIIS update is already installed; the interim measures Microsoft names, restricting access to the applications and Azure WAF rules, do not replace the update ([Microsoft Threat Intelligence, 2026-12-11](https://www.microsoft.com/en-us/security/blog/2026/12/11/critical-asp-net-iis-vulnerabilities-exploitation-mitigation-microsoft-defender-guidance/)).
  141  
  142  ## Update — 2026-12-12T04:34:18Z   … unchanged since 6a5743d1d3466a1e6ce1e9d19e7d123dabfca0ec, 245 words, lines 142-149
  150  ## Update — 2026-12-13T04:22:18Z
  151  
  152  0patch (ACROS Security) says that although an official patch is available, legacy Windows computers such as Windows Server 2008 R2, 2012 and 2012 R2 did not receive IIS updates and remain exposed, and that it issued micropatches for them and for supported servers still on the November 2026 updates ([0patch, 2026-12-12](https://0patch.com/blog/micropatches-released-for-microsoft-internet-information-services-rce-vulnerabili)). Microsoft's guidance says the update is available for applicable supported versions of Windows and Windows Server ([Microsoft MSRC, 2026-12-10](https://www.microsoft.com/en-us/msrc/blog/2026/12/customer-guidance-for-the-out-of-band-iis-security-update-cve-2026-105519)).
  153  
  154  0patch names the flawed function as the URL cleaner `UlpCleanAndCopyUrlByType` in `iisutil.dll`, which splits path and query string in the wrong place when the path ends in `/..` right before the first `?`, and says the flaw by itself only reads protected files, which becomes code execution when the file is an application's `web.config` holding a `machineKey` that can forge a malicious `ViewState` cookie IIS deserializes, so the main condition for code execution is WebForms authentication and a static `machineKey` in `web.config` ([0patch](https://0patch.com/blog/micropatches-released-for-microsoft-internet-information-services-rce-vulnerabili)).
  155  
  156  Microsoft revised the advisory again on 2026-12-12 (revision 2.1, an informational change to the FAQ) so that it says successful exploitation requires an affected application to use ASP.NET Forms authentication or URL based authorization ([Microsoft MSRC, 2026-12-10](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-105519)). Its customer guidance lists IIS servers that rely on URL-based authorization, such as deny rules that protect sensitive paths, among the systems to prioritize ([Microsoft MSRC, 2026-12-10](https://www.microsoft.com/en-us/msrc/blog/2026/12/customer-guidance-for-the-out-of-band-iis-security-update-cve-2026-105519)), and, clarified on 2026-12-12, says the 2026-12-10 update is separate from, and does not include, the 2026-12-08 .NET Framework update, so a server patched only for NemesIIS still needs it ([Microsoft MSRC, 2026-12-10](https://www.microsoft.com/en-us/msrc/blog/2026/12/customer-guidance-for-the-out-of-band-iis-security-update-cve-2026-105519)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 6a5743d1d3466a1e6ce1e9d19e7d123dabfca0ec: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -7,2 +7,2 @@ summary: >
… restrictions on an IIS application that uses ASP.NET Forms authentication [-with configuration-based access rules,-]{+or URL-based authorization,+} and in the worst case run code; Microsoft reports it …
… servers patched only for NemesIIS should still take this update. {+0patch says Windows Server 2008 R2, 2012 and 2012 R2 did not receive IIS updates and ships micropatches for them.+}
@@ -10 +10 @@ discovered_at: "2026-12-11T04:31:44Z"
updated_at: [-"2026-12-12T04:34:18Z"-]{+"2026-12-13T04:22:18Z"+}
@@ -17 +17 @@ immediate_action:
… request to an IIS application that uses ASP.NET Forms authentication [-with configuration-based access rules-]{+or URL-based authorization+} can bypass [-those-]{+its access+} rules and, in the worst case, run code, and Microsoft's …
@@ -75,0 +76,4 @@ sources:
  {+- url: "https://0patch.com/blog/micropatches-released-for-microsoft-internet-information-services-rce-vulnerabili"+}
{+    publisher: "ACROS Security (0patch)"+}
{+    date: "2026-12-12"+}
{+    role: corroborating+}
@@ -90 +94 @@ sourcing_note: >
… naming its evidence, so no cited page shows a second [-assessor.-]{+assessor, and the legacy-release statement is 0patch's own account.+}
@@ -113,0 +118,11 @@ updates:
  {+- at: "2026-12-13T04:22:18Z"+}
{+    run_id: 2026-12-13T0356Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      0patch says Windows Server 2008 R2, 2012 and 2012 R2 did not receive IIS updates for CVE-2026-105519+}
{+      and ships micropatches for them, names the flawed IIS function, and describes the chain from reading+}
{+      protected files to code execution through a static machineKey. Microsoft's advisory, revised on+}
{+      2026-12-12 (revision 2.1), now says exploitation requires an application that uses ASP.NET Forms+}
{+      authentication or URL-based authorization, wider than the Forms-authentication-with-access-rules+}
{+      condition stated before.+}
{+    fields: [body, sources, sourcing_note, summary, immediate_action]+}
@@ -119 +134 @@ Microsoft shipped out-of-band Windows updates on 2026-12-10 for CVE-2026-105519,
… an application served by IIS that uses ASP.NET Forms authentication [-together with configuration-based access restrictions on a protected endpoint;-]{+or URL-based authorization;+} the result ranges from bypassed access restrictions and information exposure …
@@ -121 +136 @@ An unauthenticated attacker sends a crafted network request to an application se
… IIS server that hosts an application using ASP.NET Forms authentication [-with configuration-based access restrictions-]{+or URL-based authorization, as revised+} on [-a protected endpoint;-]{+2026-12-12 (revision 2.1) ([Microsoft MSRC, 2026-12-10](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-105519)); Tenable, relaying the earlier wording of 2026-12-10, notes that+} not every deployment uses these settings ([Tenable, 2026-12-10](https://www.tenable.com/blog/cve-2026-105519-frequently-asked-questions-about-microsoft-iis-zero-day-vulnerability-patched)). The Canadian …
@@ -125 +140 @@ An unauthenticated attacker sends a crafted network request to an application se
**Defender takeaway:** patch and restart IIS servers that host Forms-authentication {+or URL-based-authorization+} applications[-with access rules-] today, internet-facing and business-critical ones first, even where the NemesIIS …
@@ -133,0 +149,8 @@ Huntress said in its update of 2026-12-10 that it believed it had reproduced the

{+## Update — 2026-12-13T04:22:18Z+}

{+0patch (ACROS Security) says that although an official patch is available, legacy … (70 words, whole in the current state above) … for applicable supported versions of Windows and Windows Server ([Microsoft MSRC, 2026-12-10](https://www.microsoft.com/en-us/msrc/blog/2026/12/customer-guidance-for-the-out-of-band-iis-security-update-cve-2026-105519)).+}

{+0patch names the flawed function as the URL cleaner `UlpCleanAndCopyUrlByType` in `iisutil.dll`, … (83 words, whole in the current state above) … code execution is WebForms authentication and a static `machineKey` in `web.config` ([0patch](https://0patch.com/blog/micropatches-released-for-microsoft-internet-information-services-rce-vulnerabili)).+}

{+Microsoft revised the advisory again on 2026-12-12 (revision 2.1, an informational change … (97 words, whole in the current state above) … a server patched only for NemesIIS still needs it ([Microsoft MSRC, 2026-12-10](https://www.microsoft.com/en-us/msrc/blog/2026/12/customer-guidance-for-the-out-of-band-iis-security-update-cve-2026-105519)).+}

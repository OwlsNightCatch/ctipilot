# review entries/2026-12-11/plume-castle-flashhill-bootkit-on-netscaler-and-coldstart.md against bdc1ea148a9830f045f877004ffe840eeeb6ab50 for 2026-12-13T1406Z-audit: current state and every change whole; collapsed: sources 2/3, evidence 2/3, updates 0/1, sections 0/0 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: threat
    4  title: "PLUME CASTLE (GTIG): FLASHHILL bootkit survives NetScaler upgrades, COLDSTART runs in memory on IIS and SharePoint, a SharePoint zero-day reopens access"
    5  headline: "PLUME CASTLE: NetScaler bootkit survives upgrades; stolen ASP.NET keys and a SharePoint zero-day reopen patched servers"
    6  summary: >
    7    Google Threat Intelligence Group and Mandiant describe PLUME CASTLE, a suspected PRC-nexus espionage cluster whose months-long intrusions at telecommunications, aerospace and other organisations in North America and Europe they investigated between July 2025 and July 2026; it got in through perimeter NetScaler gateways and external SharePoint servers.
    8    Its FLASHHILL bootkit survives standard NetScaler firmware upgrades and configuration resets and stolen ASP.NET keys let it return to Windows web servers, so patching or rebooting alone does not evict it; GTIG does not name the NetScaler vulnerability.
    9  discovered_at: "2026-12-11T04:33:14Z"
   10  updated_at: null
   11  event_date: "2026-12-10"
   12  run_id: 2026-12-11T0355Z-intel
   13  priority: high
   14  immediate_action: null
   15  tags: [nation-state, espionage, china-nexus, vulnerabilities, zero-day, actively-exploited]
   16  regions: [us, europe]
   17  sectors: [telco, aviation]
   18  entities: ["actor:plume-castle", "malware:flashhill", "malware:coldstart", "product:citrix-netscaler", "product:microsoft-sharepoint", "product:microsoft-iis"]
   19  techniques: [T1190, T1542.003, T1505.003, T1620, T1021.006, T1003.001, T1685, T1070, T1070.006, T1090.003, T1078, T1649]
   20  affected_products: ["Citrix NetScaler ADC", "Citrix NetScaler Gateway", "Citrix StoreFront", "Microsoft SharePoint Server", "Microsoft Internet Information Services"]
   21  cves:
   22    - id: CVE-2026-56164
   23      cvss: "5.3"
   24      epss: null
   25      type: auth-bypass
   26      vector: zero-click
   27      auth: pre-auth
   28      status: [exploited, patch-available, cisa-kev]
   29      affected: "SharePoint Server Subscription Edition, 2019 and 2016 before the July 2026 security update"
   30      fixed: "Subscription Edition build 16.0.19725.20434 or later, 2019 build 16.0.10417.20175 or later, 2016 build 16.0.5561.1001 or later"
   31  sources:
        … 2 sources record(s) unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, lines 32-39
   40    - url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
   41      publisher: "CISA Known Exploited Vulnerabilities catalogue"
   42      date: "2026-07-14"
   43      role: corroborating
   44  closed_sources: []
   45  evidence:
        … 2 evidence record(s) unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, lines 46-51
   52    - quote: "Microsoft SharePoint Server Missing Authentication for Critical Function Vulnerability"
   53      publisher: "CISA Known Exploited Vulnerabilities catalogue"
   54      source_url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
   55  verification: single-source
   56  sourcing_note: >
   57    Google Threat Intelligence Group and Mandiant report their own investigations; no second party has confirmed the attribution, and the post does not name the NetScaler vulnerability. Microsoft's record confirms only that CVE-2026-56164 is exploited.
   58  confidence: medium
   59  references: ["2026-07-14/microsoft-july-2026-patch-tuesday-two-exploited-zero-days", "2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net"]
   60  deep_dive: false
   61  deep_dive_category: null
   62  org_triage: null
   63  classification:
   64    reliability: B
   65    credibility: 2
   66  watchlist_hit: false
   67  actions:
   68    - "On every internet-facing NetScaler ADC and Gateway, audit the configuration file and its backups for content-switching and authentication policies that match on custom request headers and check the appliance for the replaced boot loader; where either is found, rebuild instead of upgrading (a fresh VPX instance from trusted media, an SDX factory reset and redeployment, NetScaler Support for a physical MPX)."
   69    - "On every external SharePoint server confirm the fixed build and look in the Temporary ASP.NET Files directory for assemblies nobody deployed; if one is found, rotate the ASP.NET machine keys twice across all farm nodes after patching and removing it."
   70  updates:
   71    - at: "2026-12-13T15:28:13Z"
   72      run_id: 2026-12-13T1406Z-audit
   73      type: update
   74      internal: true
   75      summary: >
   76        CISA lists CVE-2026-56164 in its Known Exploited Vulnerabilities catalog, which the CVE status now
   77        records.
   78      fields: [cves, sources, evidence]
   79  migrated_from: null
   80  ---
   81  
   82  Between July 2025 and July 2026 Google Threat Intelligence Group (GTIG) and Mandiant Consulting investigated months-long intrusions that GTIG assesses with high confidence are PLUME CASTLE (formerly UNC6851), a suspected PRC-nexus espionage cluster, against telecommunications, aerospace and other organisations in North America and Europe; GTIG says the activity overlaps with what Microsoft tracks as Storm-2562 ([GTIG, 2026-12-10](https://cloud.google.com/blog/topics/threat-intelligence/from-edge-appliances-to-fileless-windows-residency-plume-castle-deploys-flashhill-bootkit-and-coldstart-memory-only-framework/)).
   83  
   84  GTIG says the actor compromised perimeter NetScaler appliances through a suspected NetScaler vulnerability it does not name, replaced the flash boot loader with the FLASHHILL bootkit, and that neither standard firmware upgrades nor standard configuration resets remove it. A header-keyed content-switching and authentication policy then routed requests around the login check and MFA straight to internal StoreFront servers; stored as a normal device setting, it copied across backup appliances and survived configuration restores ([GTIG, 2026-12-10](https://cloud.google.com/blog/topics/threat-intelligence/from-edge-appliances-to-fileless-windows-residency-plume-castle-deploys-flashhill-bootkit-and-coldstart-memory-only-framework/)).
   85  
   86  On the Windows web tier the actor ran mostly in process memory: key stealers staged as compiled assemblies in the Temporary ASP.NET Files directory returned the server's ASP.NET validation and decryption keys, which let it forge `VIEWSTATE` payloads and reload its in-memory COLDSTART framework after reboots. From IIS worker and WinRM provider processes it read LSASS memory, moved over WinRM and SMB across jump hosts, SCCM, Exchange and domain controllers, patched AMSI and ETW in memory on SharePoint servers, and edited IIS logs, which changed file timestamps and exposed the tampering ([GTIG, 2026-12-10](https://cloud.google.com/blog/topics/threat-intelligence/from-edge-appliances-to-fileless-windows-residency-plume-castle-deploys-flashhill-bootkit-and-coldstart-memory-only-framework/)). GTIG says the actor exploited SharePoint authentication bypass CVE-2026-56164 as a zero-day in May 2026, before Microsoft's July 2026 update, via an add-gallery page paired with ToolPane edit mode ([GTIG, 2026-12-10](https://cloud.google.com/blog/topics/threat-intelligence/from-edge-appliances-to-fileless-windows-residency-plume-castle-deploys-flashhill-bootkit-and-coldstart-memory-only-framework/)); Microsoft's record rates it CVSS 5.3 and marks it exploited ([Microsoft MSRC, 2026-07-14](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-56164)).
   87  
   88  **Exposure:** perimeter NetScaler ADC and Gateway appliances with StoreFront servers behind them, and externally reachable SharePoint servers; GTIG names SharePoint Subscription Edition build 16.0.19725.20434 or later, 2019 build 16.0.10417.20175 or later and 2016 build 16.0.5561.1001 or later as the patched builds ([GTIG, 2026-12-10](https://cloud.google.com/blog/topics/threat-intelligence/from-edge-appliances-to-fileless-windows-residency-plume-castle-deploys-flashhill-bootkit-and-coldstart-memory-only-framework/)).
   89  
   90  **Detection:** GTIG's guidance names these telemetry classes ([GTIG, 2026-12-10](https://cloud.google.com/blog/topics/threat-intelligence/from-edge-appliances-to-fileless-windows-residency-plume-castle-deploys-flashhill-bootkit-and-coldstart-memory-only-framework/)). Web logs: IIS enhanced logging for custom request and response headers, since default logs omit them, and outbound responses carrying key material in headers. Host: unexpected assemblies in Temporary ASP.NET Files, changes to `Global.asax`, abnormal child processes and dynamic assembly loads in `w3wp.exe` and `wsmprovhost.exe`, ViewState verification failures in the Application log (event 1316), and unauthorized certificate enrollments. Network: GTIG recommends blocking outbound SMB, WinRM and RPC from `w3wp.exe` on SharePoint and StoreFront servers, so such a connection is the anomaly. NetScaler: header-matching policies in the configuration and its backups, and an altered boot loader; a clean NetScaler Console indicator scan does not prove a clean appliance. Capture `w3wp.exe` and `wsmprovhost.exe` memory before any restart.
   91  
   92  **Defender takeaway:** GTIG says patching alone will not evict an intruder who already has access, so an exposed NetScaler or SharePoint server that cannot be shown clean needs the configuration audit and web-tier checks above before it is trusted again. GTIG relays NetScaler's guidance to rebuild a compromised appliance rather than clean it in place (a fresh VPX instance from trusted installation media, an SDX factory reset and redeployment, NetScaler Support for a physical MPX) and says to rotate ASP.NET machine keys twice across all nodes after evicting the implant ([GTIG, 2026-12-10](https://cloud.google.com/blog/topics/threat-intelligence/from-edge-appliances-to-fileless-windows-residency-plume-castle-deploys-flashhill-bootkit-and-coldstart-memory-only-framework/)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain bdc1ea148a9830f045f877004ffe840eeeb6ab50: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -28 +28 @@ cves:
    status: [exploited, [-patch-available]-]{+patch-available, cisa-kev]+}
@@ -39,0 +40,4 @@ sources:
  {+- url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"+}
{+    publisher: "CISA Known Exploited Vulnerabilities catalogue"+}
{+    date: "2026-07-14"+}
{+    role: corroborating+}
@@ -47,0 +52,3 @@ evidence:
  {+- quote: "Microsoft SharePoint Server Missing Authentication for Critical Function Vulnerability"+}
{+    publisher: "CISA Known Exploited Vulnerabilities catalogue"+}
{+    source_url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"+}
@@ -63 +70,9 @@ actions:
updates:
  [-[]-]{+- at: "2026-12-13T15:28:13Z"+}
{+    run_id: 2026-12-13T1406Z-audit+}
{+    type: update+}
{+    internal: true+}
{+    summary: >+}
{+      CISA lists CVE-2026-56164 in its Known Exploited Vulnerabilities catalog, which the CVE status now+}
{+      records.+}
{+    fields: [cves, sources, evidence]+}

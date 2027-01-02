---
schema: 1
kind: threat
title: "PLUME CASTLE (GTIG): FLASHHILL bootkit survives NetScaler upgrades, COLDSTART runs in memory on IIS and SharePoint, a SharePoint zero-day reopens access"
headline: "PLUME CASTLE: NetScaler bootkit survives upgrades; stolen ASP.NET keys and a SharePoint zero-day reopen patched servers"
summary: >
  Google Threat Intelligence Group and Mandiant describe PLUME CASTLE, a suspected PRC-nexus espionage cluster whose months-long intrusions at telecommunications, aerospace and other organisations in North America and Europe they investigated between July 2025 and July 2026; it got in through perimeter NetScaler gateways and external SharePoint servers.
  Its FLASHHILL bootkit survives standard NetScaler firmware upgrades and configuration resets and stolen ASP.NET keys let it return to Windows web servers, so patching or rebooting alone does not evict it; GTIG does not name the NetScaler vulnerability.
discovered_at: "2026-12-11T04:33:14Z"
updated_at: null
event_date: "2026-12-10"
run_id: 2026-12-11T0355Z-intel
priority: high
immediate_action: null
tags: [nation-state, espionage, china-nexus, vulnerabilities, zero-day, actively-exploited]
regions: [us, europe]
sectors: [telco, aviation]
entities: ["actor:plume-castle", "malware:flashhill", "malware:coldstart", "product:citrix-netscaler", "product:microsoft-sharepoint", "product:microsoft-iis"]
techniques: [T1190, T1542.003, T1505.003, T1620, T1021.006, T1003.001, T1685, T1070, T1070.006, T1090.003, T1078, T1649]
affected_products: ["Citrix NetScaler ADC", "Citrix NetScaler Gateway", "Citrix StoreFront", "Microsoft SharePoint Server", "Microsoft Internet Information Services"]
cves:
  - id: CVE-2026-56164
    cvss: "5.3"
    epss: null
    type: auth-bypass
    vector: zero-click
    auth: pre-auth
    status: [exploited, patch-available, cisa-kev]
    affected: "SharePoint Server Subscription Edition, 2019 and 2016 before the July 2026 security update"
    fixed: "Subscription Edition build 16.0.19725.20434 or later, 2019 build 16.0.10417.20175 or later, 2016 build 16.0.5561.1001 or later"
sources:
  - url: "https://cloud.google.com/blog/topics/threat-intelligence/from-edge-appliances-to-fileless-windows-residency-plume-castle-deploys-flashhill-bootkit-and-coldstart-memory-only-framework/"
    publisher: "Google Threat Intelligence Group / Mandiant"
    date: "2026-12-10"
    role: primary
  - url: "https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-56164"
    publisher: "Microsoft MSRC"
    date: "2026-07-14"
    role: corroborating
  - url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
    publisher: "CISA Known Exploited Vulnerabilities catalogue"
    date: "2026-07-14"
    role: corroborating
closed_sources: []
evidence:
  - quote: "GTIG assesses with high confidence that the activity described in this report was conducted by PLUME CASTLE, a suspected PRC-nexus cyber espionage cluster"
    publisher: "Google Threat Intelligence Group / Mandiant"
    source_url: "https://cloud.google.com/blog/topics/threat-intelligence/from-edge-appliances-to-fileless-windows-residency-plume-castle-deploys-flashhill-bootkit-and-coldstart-memory-only-framework/"
  - quote: "standard patching, rebooting, or configuration resets alone will not evict the threat actor once access is established"
    publisher: "Google Threat Intelligence Group / Mandiant"
    source_url: "https://cloud.google.com/blog/topics/threat-intelligence/from-edge-appliances-to-fileless-windows-residency-plume-castle-deploys-flashhill-bootkit-and-coldstart-memory-only-framework/"
  - quote: "Microsoft SharePoint Server Missing Authentication for Critical Function Vulnerability"
    publisher: "CISA Known Exploited Vulnerabilities catalogue"
    source_url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
verification: single-source
sourcing_note: >
  Google Threat Intelligence Group and Mandiant report their own investigations; no second party has confirmed the attribution, and the post does not name the NetScaler vulnerability. Microsoft's record confirms only that CVE-2026-56164 is exploited.
confidence: medium
references: ["2026-07-14/microsoft-july-2026-patch-tuesday-two-exploited-zero-days", "2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net"]
deep_dive: false
deep_dive_category: null
org_triage: null
classification:
  reliability: B
  credibility: 2
watchlist_hit: false
actions:
  - "On every internet-facing NetScaler ADC and Gateway, audit the configuration file and its backups for content-switching and authentication policies that match on custom request headers and check the appliance for the replaced boot loader; where either is found, rebuild instead of upgrading (a fresh VPX instance from trusted media, an SDX factory reset and redeployment, NetScaler Support for a physical MPX)."
  - "On every external SharePoint server confirm the fixed build and look in the Temporary ASP.NET Files directory for assemblies nobody deployed; if one is found, rotate the ASP.NET machine keys twice across all farm nodes after patching and removing it."
updates:
  - at: "2026-12-13T15:28:13Z"
    run_id: 2026-12-13T1406Z-audit
    type: update
    internal: true
    summary: >
      CISA lists CVE-2026-56164 in its Known Exploited Vulnerabilities catalog, which the CVE status now
      records.
    fields: [cves, sources, evidence]
migrated_from: null
---

Between July 2025 and July 2026 Google Threat Intelligence Group (GTIG) and Mandiant Consulting investigated months-long intrusions that GTIG assesses with high confidence are PLUME CASTLE (formerly UNC6851), a suspected PRC-nexus espionage cluster, against telecommunications, aerospace and other organisations in North America and Europe; GTIG says the activity overlaps with what Microsoft tracks as Storm-2562 ([GTIG, 2026-12-10](https://cloud.google.com/blog/topics/threat-intelligence/from-edge-appliances-to-fileless-windows-residency-plume-castle-deploys-flashhill-bootkit-and-coldstart-memory-only-framework/)).

GTIG says the actor compromised perimeter NetScaler appliances through a suspected NetScaler vulnerability it does not name, replaced the flash boot loader with the FLASHHILL bootkit, and that neither standard firmware upgrades nor standard configuration resets remove it. A header-keyed content-switching and authentication policy then routed requests around the login check and MFA straight to internal StoreFront servers; stored as a normal device setting, it copied across backup appliances and survived configuration restores ([GTIG, 2026-12-10](https://cloud.google.com/blog/topics/threat-intelligence/from-edge-appliances-to-fileless-windows-residency-plume-castle-deploys-flashhill-bootkit-and-coldstart-memory-only-framework/)).

On the Windows web tier the actor ran mostly in process memory: key stealers staged as compiled assemblies in the Temporary ASP.NET Files directory returned the server's ASP.NET validation and decryption keys, which let it forge `VIEWSTATE` payloads and reload its in-memory COLDSTART framework after reboots. From IIS worker and WinRM provider processes it read LSASS memory, moved over WinRM and SMB across jump hosts, SCCM, Exchange and domain controllers, patched AMSI and ETW in memory on SharePoint servers, and edited IIS logs, which changed file timestamps and exposed the tampering ([GTIG, 2026-12-10](https://cloud.google.com/blog/topics/threat-intelligence/from-edge-appliances-to-fileless-windows-residency-plume-castle-deploys-flashhill-bootkit-and-coldstart-memory-only-framework/)). GTIG says the actor exploited SharePoint authentication bypass CVE-2026-56164 as a zero-day in May 2026, before Microsoft's July 2026 update, via an add-gallery page paired with ToolPane edit mode ([GTIG, 2026-12-10](https://cloud.google.com/blog/topics/threat-intelligence/from-edge-appliances-to-fileless-windows-residency-plume-castle-deploys-flashhill-bootkit-and-coldstart-memory-only-framework/)); Microsoft's record rates it CVSS 5.3 and marks it exploited ([Microsoft MSRC, 2026-07-14](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-56164)).

**Exposure:** perimeter NetScaler ADC and Gateway appliances with StoreFront servers behind them, and externally reachable SharePoint servers; GTIG names SharePoint Subscription Edition build 16.0.19725.20434 or later, 2019 build 16.0.10417.20175 or later and 2016 build 16.0.5561.1001 or later as the patched builds ([GTIG, 2026-12-10](https://cloud.google.com/blog/topics/threat-intelligence/from-edge-appliances-to-fileless-windows-residency-plume-castle-deploys-flashhill-bootkit-and-coldstart-memory-only-framework/)).

**Detection:** GTIG's guidance names these telemetry classes ([GTIG, 2026-12-10](https://cloud.google.com/blog/topics/threat-intelligence/from-edge-appliances-to-fileless-windows-residency-plume-castle-deploys-flashhill-bootkit-and-coldstart-memory-only-framework/)). Web logs: IIS enhanced logging for custom request and response headers, since default logs omit them, and outbound responses carrying key material in headers. Host: unexpected assemblies in Temporary ASP.NET Files, changes to `Global.asax`, abnormal child processes and dynamic assembly loads in `w3wp.exe` and `wsmprovhost.exe`, ViewState verification failures in the Application log (event 1316), and unauthorized certificate enrollments. Network: GTIG recommends blocking outbound SMB, WinRM and RPC from `w3wp.exe` on SharePoint and StoreFront servers, so such a connection is the anomaly. NetScaler: header-matching policies in the configuration and its backups, and an altered boot loader; a clean NetScaler Console indicator scan does not prove a clean appliance. Capture `w3wp.exe` and `wsmprovhost.exe` memory before any restart.

**Defender takeaway:** GTIG says patching alone will not evict an intruder who already has access, so an exposed NetScaler or SharePoint server that cannot be shown clean needs the configuration audit and web-tier checks above before it is trusted again. GTIG relays NetScaler's guidance to rebuild a compromised appliance rather than clean it in place (a fresh VPX instance from trusted installation media, an SDX factory reset and redeployment, NetScaler Support for a physical MPX) and says to rotate ASP.NET machine keys twice across all nodes after evicting the implant ([GTIG, 2026-12-10](https://cloud.google.com/blog/topics/threat-intelligence/from-edge-appliances-to-fileless-windows-residency-plume-castle-deploys-flashhill-bootkit-and-coldstart-memory-only-framework/)).

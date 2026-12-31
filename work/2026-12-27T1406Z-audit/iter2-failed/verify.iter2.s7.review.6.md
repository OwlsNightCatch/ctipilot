# review entries/2026-11-07/cve-2026-111497-brotli-desigo-cc-mitel-openscape-cisco-duo.md against 2fa6ea32897234577429083bac346b7f1c0f298b for 2026-12-27T1406Z-audit: current state and every change whole; collapsed: sources 21/21, evidence 5/5, updates 11/12, sections 10/12 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: 'CVE-2026-111497, Brotli decoder flaw in Siemens industrial and software products, Mitel MiVoice Business and OpenScape, Cisco Duo Network Gateway, RoomOS and Nexus switches (Guest Shell) and Apple devices: Siemens now fixes TIA Administrator, the User Management Component, WinCC OA V3.21 and Common Configurator on Edge, while most other Siemens products and most Mitel updates are still pending'
    5  headline: 'Brotli flaw on CISA KEV: Siemens now fixes UMC, TIA Administrator, WinCC OA 3.21; WinCC V7/V8, Teamcenter unfixed'
    6  summary: 'CISA lists CVE-2026-111497 as exploited. Siemens has fixes for TIA Administrator (V3.3.1), the User Management Component (V2.15.4.1), WinCC OA V3.21 (V3.21.7), Common Configurator on an Edge device (V2.7.2), Desigo CC (the latest .NET updates) and Gridscale X (V5.4 and V36.8.0), and none for SIMATIC WinCC V7/V8, WinCC Unified, PCS neo, SINEC INS, SITOP Manager or the 28 software entries of SSA-678870, among them Teamcenter and the Opcenter family. Mitel has fixed OpenScape SBC and plans most other updates; Cisco, Apple, Schneider Electric and Oracle have released or planned fixes.'
    7  discovered_at: '2026-11-07T03:58:30Z'
    8  updated_at: "2026-12-16T04:47:07Z"
    9  event_date: '2026-11-06'
   10  run_id: 2026-11-07T0256Z-intel
   11  priority: notable
   12  immediate_action: null
   13  tags:
   14    - vulnerabilities
   15    - rce
   16    - pre-auth
   17    - actively-exploited
   18    - cisa-kev
   19    - poc-public
   20    - patch-available
   21    - no-patch
   22  regions:
   23    - global
   24  sectors:
   25    - public-sector
   26  entities:
   27    - product:siemens-desigo-cc
   28    - product:schneider-electric-ecosui-webhmi
   29    - product:siemens-industrial-edge
   30    - product:mitel-mivoice-business
   31    - product:mitel-openscape-sbc
   32    - product:mitel-openscape-contact-center
   33    - product:cisco-roomos
   34    - product:siemens-simatic-wincc
   35    - product:siemens-simatic-wincc-oa
   36    - product:siemens-simatic-wincc-unified
   37    - product:siemens-user-management-component
   38    - product:siemens-tia-administrator
   39    - product:siemens-teamcenter
   40    - product:siemens-opcenter
   41    - product:apple-ios
   42    - product:apple-ipados
   43    - product:apple-macos
   44    - product:apple-watchos
   45    - product:apple-visionos
   46    - product:apple-homeview-software
   47    - product:siemens-simatic-pcs-neo
   48    - product:siemens-sinec-ins
   49    - product:siemens-sitop-manager
   50    - product:siemens-scalance-lpe9000
   51    - product:siemens-sinema-remote-connect
   52    - product:siemens-intralog-wms-kronos
   53    - product:mitel-interaction-recording
   54    - product:sap-commerce-cloud
   55  techniques:
   56    - T1190
   57  affected_products:
   58    - Siemens Desigo CC
   59    - Siemens Gridscale X DSA
   60    - Siemens Gridscale X PSS®E
   61    - Siemens SENTRON Powermanager
   62    - Siemens SICAM PAS CC
   63    - Siemens SICAM SCC
   64    - Siemens Integrated PA Suite Tester
   65    - Siemens Industrial Edge
   66    - Siemens SIMATIC WinCC
   67    - Siemens SIMATIC WinCC Unified
   68    - Siemens SIMATIC WinCC OA
   69    - Siemens SIMATIC PCS neo
   70    - Siemens SINEC INS
   71    - Siemens SITOP Manager
   72    - Siemens SCALANCE LPE9000
   73    - Siemens SINEMA Remote Connect
   74    - Siemens INTRALOG WMS Kronos
   75    - Siemens User Management Component
   76    - Siemens TIA Administrator
   77    - Siemens Teamcenter
   78    - Siemens Opcenter
   79    - Mitel MiVoice Business
   80    - Mitel OpenScape SBC
   81    - Mitel OpenScape Contact Center
   82    - Mitel MiCollab Advanced Messaging
   83    - Mitel Performance Analytics
   84    - Mitel Interaction Recording
   85    - Cisco Duo Network Gateway
   86    - Cisco RoomOS
   87    - Cisco Nexus 3000 Series Switches
   88    - Cisco Nexus 9000 Series Switches
   89    - Apple iOS
   90    - Apple iPadOS
   91    - Apple macOS
   92    - Apple watchOS
   93    - Apple visionOS
   94    - Apple HomeView Software
   95    - Apple tvOS
   96    - SAP Commerce Cloud
   97    - Schneider Electric EcoSUI WebHMI
   98    - Schneider Electric Modicon Device Manager
   99    - Schneider Electric EcoStruxure Machine Expert
  100    - Oracle JD Edwards EnterpriseOne Tools
  101    - Oracle Communications Performance Intelligence Center
  102  cves:
  103    - id: CVE-2026-111497
  104      cvss: 9.8 (CVSS 3.1, Siemens)
  105      epss: null
  106      type: memory-corruption
  107      vector: zero-click
  108      auth: pre-auth
  109      status:
  110        - exploited
  111        - cisa-kev
  112        - poc-public
  113        - patch-available
  114        - no-patch
  115      affected: Siemens Desigo CC V8 and V9, SENTRON Powermanager V8 and V9, all versions, SICAM PAS CC from V6.02 and SICAM SCC from V7.01 (no fix planned), Integrated PA Suite Tester, all versions; Siemens SIMATIC WinCC V7/V8, WinCC Unified (PC Runtime, for Industrial Edge, SIQENCE), WinCC Runtime Professional, WinCC Companion, WinCC OA V3.20 below V3.20.17.1 and V3.21 below V3.21.7, User Management Component below V2.15.4.1, TIA Administrator below V3.3.1, SIMATIC PCS neo, SINEC INS, SITOP Manager, SCALANCE LPE9403, LPE9413, LPE9423 and LPE9433, INTRALOG WMS Kronos, SINEMA Remote Connect Client and Edge Client, BRAUMAT and SISTAR V8.2 Update 1 to below Update 5, COMOS Walkinside, Project Server Web Administration Tool and the SIMATIC Profiling Tool, and Teamcenter V2412 to V2606, the Opcenter family, Process Preparation X, HyperLynx, PADS and Xpedition products, Innexis Architecture Native Acceleration 2026, Insights Hub, PAVE360 Automotive 2026 and Simcenter Executable Digital Twin and Studio, all versions unless a bound is given (Siemens lists Polarion and seven other software products as not affected); Siemens Gridscale X DSA V5.3 up to but excluding V5.4 and Gridscale X PSS®E below V36.8.0; Industrial Edge Management Applications, Common Configurator (Edge device below V2.7.2, management instance all versions) and the configurator applications below their fixed versions; Mitel MiVoice Business 10.6.0.7 and earlier, MiVoice Business Solution Virtual Instance up to the build Mitel lists, OpenScape SBC V11R3.4.4 and earlier, OpenScape SESAP V2 R1.1.9 and earlier, OpenScape Contact Center V12R0 to V12R0FR7, OpenScape Xpert V9 R0.2.0 and earlier, OpenScape Endpoint Management V1 R2.5.1 and earlier, OpenScape Alarm Response V1.10 and earlier, MiCollab Advanced Messaging 23.4 and earlier, Mitel Performance Analytics 3.6.3.313 and earlier, Mitel Interaction Recording 8.0 and earlier; Cisco Duo Network Gateway and RoomOS, which Cisco's combined advisory lists in a table with no per-CVE column, below the builds it lists; Apple iOS and iPadOS, macOS, watchOS, visionOS and HomeView Software releases before the versions below; Cisco Nexus 3000 and 9000 Series Switches in standalone NX-OS with Guest Shell, in the same table with no per-CVE column; Apple tvOS before 27.2.1 on Apple TV 4K 2nd generation and later; SAP Commerce Cloud JavaScript Storefront (COM_CLOUD 2211-JDK21), per SAP note 3854530; Schneider Electric EcoSUI WebHMI, Modicon Device Manager, EcoStruxure Machine Expert and the other products in ICSA-26-349-03, among them the Pro-face GP6000 Advanced, GP-Pro EX, GPW6000 and STW6000; Oracle JD Edwards EnterpriseOne Tools (One-Click Provisioning) 9.2.0.0 to 9.2.26.6 and Communications Performance Intelligence Center 10.4.0.4.1 to 10.4.0.4.4 and 10.5.0.3.0
  116      fixed: 'Desigo CC, SENTRON Powermanager and Integrated PA Suite Tester: latest .NET security updates via Windows Update; SICAM PAS CC and SICAM SCC: no fix planned (Brotli disabled at the application or proxy layer where not required); WinCC OA V3.20.17.1 and V3.21.7, TIA Administrator V3.3.1, User Management Component V2.15.4.1, BRAUMAT and SISTAR V8.2 Update 5, INTRALOG WMS Kronos (latest V2 release), SCALANCE LPE9403 and LPE9423 (libbrotli1 1.1.0-2+deb13u1), SINEMA Remote Connect Client (.NET Desktop Runtime V8.0.33), no fix planned for the SIMATIC Profiling Tool and no fix available for the other SSA-242944 and SSA-678870 products (SSA-242944 products: Brotli disabled at the application or proxy layer, and on PCS neo an IIS request-filtering rule; SSA-678870: knowledge-base mitigations for Teamcenter and Opcenter, a firewall block of Brotli for HyperLynx, PADS and Xpedition, none listed for Innexis, Insights Hub, PAVE360 and Simcenter); Gridscale X DSA V5.4, Gridscale X PSS®E V36.8.0; Industrial Edge: Data Flow Monitoring V3.0.18, Flow Creator Configurator V1.15.1 and four further configurators, Common Configurator on Edge V2.7.2 and on a management instance no fix; Mitel: OpenScape SBC V11R3.4.5, a MiCollab Advanced Messaging patch (KB000129143) and DAKS-IoT V2.00 for OpenScape Alarm Response released, updates planned for SESAP (V2 R1.1.10), Contact Center (V12R0FR8), Performance Analytics (3.6.4), Interaction Recording (8.1) and the rest; Cisco: fixes listed in its combined advisory for Duo Network Gateway 3.4.2 and RoomOS on-premises 11.41.2.3 and 26.7.4.3, not tied to one CVE; Apple (2026-11-09): iOS and iPadOS 27.2.1 and 26.7.3, macOS Golden Gate 27.2.1, macOS Tahoe 26.7.3, macOS Sequoia 15.8.3, watchOS 27.2.1, visionOS 27.2.1, HomeView Software 27.2 (2026-11-12); Cisco Nexus 3000 and 9000 Series in standalone NX-OS (Guest Shell): Guestshell 4.9 or NX-OS 10.3.11, 10.5.7 and 10.7.1 (December 2026), 10.6.5 (January 2027) or 10.4.9 (February 2027), not tied to one CVE; Apple tvOS 27.2.1 (2026-11-13); SAP Commerce Cloud JavaScript Storefront (COM_CLOUD 2211-JDK21): SAP note 3854530; Schneider Electric (advisory of 2026-12-08, republished by CISA on 2026-12-15): EcoSUI WebHMI 5.1.0.0 through customer support, Microsoft .NET updates for the Windows-based Pro-face units, remediation planned for the other listed products; Oracle: patches in the December 2026 Critical Security Patch Update for JD Edwards EnterpriseOne Tools and Communications Performance Intelligence Center'
  117  sources:
        … 21 sources record(s) unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, lines 118-201
  202  closed_sources: []
  203  evidence:
        … 5 evidence record(s) unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, lines 204-218
  219  verification: multi-source
  220  sourcing_note: 'Each vendor is the authority for its own products and the lists are as of the dates read; the exploited status comes from CISA''s catalog listing, and Cisco says it is not aware of malicious use against any Cisco product. The CVSS 3.1 score of 9.8 is Siemens''; Mitel and SAP rate the flaw 8.1 for their products and Cisco gives this CVE no score of its own.'
  221  confidence: high
  222  references:
  223    - 2026-10-24/cve-2026-111497-node2shell-brotli-decoder-rce-nodejs-pypi
  224    - 2026-10-26/cve-2026-111497-microsoft-net-oob-update-brotli-sockets-fix
  225    - 2026-11-18/oracle-november-2026-cspu-56-unauthenticated-critical-rows
  226  deep_dive: false
  227  deep_dive_category: null
  228  org_triage: null
  229  classification:
  230    reliability: A
  231    credibility: 2
  232  watchlist_hit: false
  233  actions:
  234    - Install the latest .NET security updates through Windows Update on every Siemens Desigo CC V8 and V9, SENTRON Powermanager V8 and V9 and Integrated PA Suite Tester host, update Siemens Gridscale X DSA V5.3 to V5.4 and Gridscale X PSS®E to V36.8.0, and update WinCC OA V3.20 to V3.20.17.1 and BRAUMAT and SISTAR to V8.2 Update 5.
  235    - Update Siemens TIA Administrator to V3.3.1, the User Management Component to V2.15.4.1 and WinCC OA V3.21 to V3.21.7, and on the products Siemens lists with no fix or no planned fix (SIMATIC WinCC V7/V8, WinCC Unified, WinCC Runtime Professional, WinCC Companion, PCS neo, the Profiling Tool, COMOS Walkinside, the Project Server Web Administration Tool, SICAM PAS CC and SICAM SCC) disable Brotli compression and decompression at the application or proxy layer where it is not required, adding the IIS request-filtering rule that denies br in the Content-Encoding header on PCS neo; for SINEC INS, SITOP Manager, SCALANCE LPE9413 and LPE9433 and the SINEMA Remote Connect Edge Client Siemens gives neither a fix nor a workaround, so keep them off untrusted networks; on every Industrial Edge Management instance running Common Configurator uninstall all Management Applications and put it behind a firewall or WAF.
  236    - Update OpenScape SBC to V11R3.4.5 and apply Mitel's MiCollab Advanced Messaging patch (KB000129143), and on OpenScape SESAP and Contact Center systems apply the workaround articles KB000129034 and KB000129114, because Mitel has released no update for those two.
  237  updates:
  238  … 2026-11-08T13:54:43Z correction: Siemens revised SSA-045512 on 2026-11-06 to add Gridscale X DSA (V5.3, fixed in V5.4) and Gridscale X PSS®E (below V36.8.0, fixed in V36.8.0) to the products affected by the exploited Brotli flaw, beside Desigo CC V8 and V9.
  248  … 2026-11-12T04:21:37Z update: Siemens' advisories SSA-242944 and SSA-678870 of 2026-11-10 extend the exploited Brotli flaw to 15 industrial and 28 software products, among them SIMATIC WinCC, the User Management Component, TIA Administrator, Teamcenter and the Opcenter family; only WinCC OA V3.20 and BRAUMAT and SISTAR have a fix, and the mitigations differ by product, with none listed for some.
  263  … 2026-11-13T03:56:37Z update: Apple fixed the Brotli decoder flaw on 2026-11-09 in iOS and iPadOS 27.2.1 and 26.7.3, macOS Golden Gate 27.2.1, Tahoe 26.7.3 and Sequoia 15.8.3, watchOS 27.2.1 and visionOS 27.2.1, and in HomeView Software 27.2 on 2026-11-12; Cisco's advisory, now at version 1.12, lists ISE as not impacted; Apple's pages state no exploitation, so the exploited status rests on CISA's listing.
  275  … 2026-11-15T15:04:45Z update: Cisco's combined advisory, at version 1.13 of 2026-11-13, now lists Nexus 3000 and 9000 switches running standalone NX-OS with Guest Shell as affected, fixed by Guestshell 4.9 or NX-OS releases due from December 2026 to February 2027, and Apple fixed the flaw in tvOS 27.2.1 on 2026-11-13.
  283  … 2026-11-22T14:49:25Z update: Mitel's MISA-2026-0010 revision 6.0 of 2026-11-18 releases the OpenScape SBC fix (V11R3.4.5) and adds MiCollab Advanced Messaging (patch available), OpenScape Alarm Response (DAKS-IoT V2.00) and Mitel Performance Analytics (update planned); Siemens' SSA-045512 V1.3 of the same day adds SENTRON Powermanager V8 and V9, SICAM PAS CC and SICAM SCC (no fix planned) and IPAS Tester.
  292  … 2026-11-29T04:40:35Z update: Siemens revised SSA-242944 on 2026-11-24 to give fixes for TIA Administrator (V3.3.1), the User Management Component (V2.15.4.1) and WinCC OA V3.21 (V3.21.7) and added SIMATIC PCS neo, SINEC INS, SITOP Manager, SCALANCE LPE9000 and SINEMA Remote Connect products, and SSA-443410 (2026-11-27) fixes Common Configurator on an Edge device in V2.7.2; Mitel's revision 7.0 of 2026-11-25 adds Interaction Recording, and Cisco's advisory is final.
  302  … 2026-11-29T14:52:31Z improvement: Cisco's final advisory lists fixed releases for many more products than the three named, among them Duo Authentication Proxy Local Manager for Windows, Secure Endpoint Private Cloud Appliance, Secure Workload and Smart PHY, with some fixes dated into 2027 or still TBD.
  310  … 2026-12-06T14:52:43Z update: Cisco's advisory version 1.16 (2026-12-03) re-dates the NX-OS fixed releases for Nexus 3000 and 9000 switches with Guest Shell (10.3.11, 10.5.7 and 10.7.1 in December 2026, 10.6.5 in January 2027, 10.4.9 in February 2027) and no longer lists 9.3.19.
  318  … 2026-12-13T15:30:35Z update: SAP's December Patch Day note 3854530 fixes CVE-2026-111497 among other Node.js flaws in the SAP Commerce Cloud JavaScript Storefront (COM_CLOUD 2211-JDK21), rated High with CVSS 8.1.
  325  … 2026-12-16T04:47:07Z update: CISA republished Schneider Electric's advisory for the Brotli flaw on 2026-12-15: of the products it lists, only EcoSUI WebHMI has a vendor fix, the Windows-based Pro-face units rely on Microsoft .NET updates and the rest have remediation planned for future versions. Oracle's December update lists the flaw in JD Edwards EnterpriseOne Tools and Communications Performance Intelligence Center.
  334  … 2026-12-20T15:44:06Z improvement: Cisco's advisory now gives Secure Workload's fixed release as 4.1.x rather than 22.14.0.
  340    - at: "2026-12-27T15:08:43Z"
  341      run_id: 2026-12-27T1406Z-audit
  342      type: correction
  343      summary: >
  344        Siemens gives neither a fix nor a workaround for SINEC INS, SITOP Manager, SCALANCE LPE9413 and
  345        LPE9433 and the SINEMA Remote Connect Edge Client. SICAM PAS CC and SICAM SCC have no fix, only the
  346        step to disable Brotli.
  347      fields: [actions, body]
  348  migrated_from: null
  349  ---
  350  
  351  The Brotli decoder flaw CVE-2026-111497 is an out-of-bounds write on malformed compressed data ([Mitel, 2026-10-28](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0010)), and CISA lists it as exploited ([CISA, 2026-10-27](https://www.cisa.gov/news-events/alerts/2026/10/27/cisa-adds-two-known-exploited-vulnerabilities-catalog)). Siemens' SSA-045512 lists Desigo CC, SENTRON Powermanager and Integrated PA Suite Tester, remedied by the latest .NET security updates, two SICAM products with no fix planned, and Gridscale X DSA and PSS®E, fixed in V5.4 and V36.8.0, and scores the flaw CVSS 3.1 9.8 ([Siemens ProductCERT, 2026-10-30](https://cert-portal.siemens.com/productcert/html/ssa-045512.html)). Its industrial advisory SSA-242944, revised on 2026-11-24, now has fixes for TIA Administrator (V3.3.1), the User Management Component (V2.15.4.1) and WinCC OA V3.21 (V3.21.7), and adds SIMATIC PCS neo, SINEC INS, SITOP Manager, SCALANCE LPE9413 and LPE9433 and the SINEMA Remote Connect Edge Client with no fix; SIMATIC WinCC V7/V8 and WinCC Unified still have none ([Siemens ProductCERT, 2026-11-10](https://cert-portal.siemens.com/productcert/html/ssa-242944.html)). Its Industrial Edge advisory SSA-443410 (V1.2, 2026-11-27) fixes Common Configurator on an Edge device in V2.7.2, while Common Configurator on a management instance has no fix ([Siemens ProductCERT, 2026-10-30](https://cert-portal.siemens.com/productcert/html/ssa-443410.html)). SSA-678870 lists 28 software entries, among them Teamcenter and the Opcenter family, none with a fix ([Siemens ProductCERT, 2026-11-10](https://cert-portal.siemens.com/productcert/html/ssa-678870.html)).
  352  
  353  Mitel's MISA-2026-0010 (revision 7.0, 2026-11-25) rates the flaw high (CVSS 3.1 8.1) and lists MiVoice Business, six OpenScape products, MiCollab Advanced Messaging, Performance Analytics and Interaction Recording as affected ([Mitel, 2026-10-28](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0010)).
  354  
  355  Cisco's advisory, final since version 1.15 of 2026-11-24, says proof-of-concept exploit code is available and it knows of no malicious use against Cisco products; it lists Catalyst SD-WAN, ISE, IOS XE, IOS XR and Secure Firewall as not impacted ([Cisco PSIRT, 2026-10-27](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-oct2026-node-js-Jj3SQ19u)).
  356  
  357  **Exposure:** a Siemens WinCC, UMC, TIA Administrator, PCS neo, SINEC INS, SITOP Manager, Teamcenter, Opcenter, Desigo CC, SENTRON Powermanager, SICAM or Gridscale X system the advisories list, an Industrial Edge Management instance with Management Applications installed or a Common Configurator, a Mitel product at the versions Mitel lists, a Cisco product below the fixed release the advisory lists, such as Duo Network Gateway, Secure Workload, a RoomOS device or a Nexus 3000 or 9000 switch running Guest Shell, an SAP Commerce Cloud COM_CLOUD 2211-JDK21 JavaScript Storefront without SAP note 3854530, a Schneider Electric or Oracle product the December advisories list, or an iPhone, iPad, Mac, Apple Watch, Vision Pro or Apple TV below its November release.
  358  
  359  **Defender takeaway:** install the November 2026 Apple releases on managed iPhones and iPads ([Apple, 2026-11-09](https://support.apple.com/en-us/149715)), Macs ([Apple, 2026-11-09](https://support.apple.com/en-us/149718)), Apple Watches ([Apple, 2026-11-09](https://support.apple.com/en-us/149722)), Vision Pro ([Apple, 2026-11-09](https://support.apple.com/en-us/149724)) and Apple TV ([Apple, 2026-11-13](https://support.apple.com/en-us/149721)), and the current .NET updates on every Desigo CC, SENTRON Powermanager and Integrated PA Suite Tester host; move TIA Administrator, the User Management Component, WinCC OA and Gridscale X to the fixed versions above. Where Siemens has no fix, disable Brotli at the application or proxy layer (SICAM PAS CC and SICAM SCC, WinCC V7/V8, WinCC Unified, PCS neo and the other products that list it) ([Siemens ProductCERT, 2026-10-30](https://cert-portal.siemens.com/productcert/html/ssa-045512.html)) ([Siemens ProductCERT, 2026-11-10](https://cert-portal.siemens.com/productcert/html/ssa-242944.html)); for Teamcenter, the Opcenter family and Process Preparation X use the knowledge-base mitigations SSA-678870 links, and block Brotli at the network firewall for HyperLynx, PADS and Xpedition ([Siemens ProductCERT, 2026-11-10](https://cert-portal.siemens.com/productcert/html/ssa-678870.html)); on a management instance running Common Configurator uninstall all Management Applications ([Siemens ProductCERT, 2026-10-30](https://cert-portal.siemens.com/productcert/html/ssa-443410.html)). Update OpenScape SBC to V11R3.4.5 ([Mitel, 2026-10-28](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0010)) and Duo Network Gateway to 3.4.2 and Nexus Guest Shell to Guestshell 4.9 ([Cisco PSIRT, 2026-10-27](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-oct2026-node-js-Jj3SQ19u)). Apply SAP note 3854530 to SAP Commerce Cloud ([SAP Security Notes, 2026-12-08](https://support.sap.com/en/my-support/knowledge-base/security-notes-news/december-2026.html)).
  360  
  361  ## Correction — 2026-11-08T13:54:43Z   … unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, 56 words, lines 361-365
  366  ## Update — 2026-11-12T04:21:37Z   … unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, 266 words, lines 366-369
  370  ## Update — 2026-11-13T03:56:37Z   … unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, 126 words, lines 370-373
  374  ## Update — 2026-11-15T15:04:45Z   … unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, 90 words, lines 374-377
  378  ## Update — 2026-11-22T14:49:25Z
  379  
  380  Mitel revised MISA-2026-0010 to revision 6.0 on 2026-11-18: OpenScape SBC V11R3.4.4 and earlier now has a released fix in V11R3.4.5, MiCollab Advanced Messaging 23.4 and earlier is affected with a patch available (KB000129143), OpenScape Alarm Response V1.10 and earlier is affected with an update to DAKS-IoT V2.00, and Mitel Performance Analytics 3.6.3.313 and earlier is affected with an update planned for 3.6.4 ([Mitel, 2026-10-28](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0010)). MiVoice Business, OpenScape SESAP, Contact Center, Xpert and Endpoint Management have planned updates only ([Mitel, 2026-10-28](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0010)). Siemens revised SSA-045512 to V1.3 on 2026-11-18, adding SENTRON Powermanager V8 and V9 (remedy: the latest .NET security updates), SICAM PAS CC from V6.02 and SICAM SCC from V7.01, both with no fix planned and a temporary instruction to disable Brotli compression and decompression at the application or proxy layer where it is not required, and IPAS Tester ([Siemens ProductCERT, 2026-10-30](https://cert-portal.siemens.com/productcert/html/ssa-045512.html)).
  381  
  382  ## Update — 2026-11-29T04:40:35Z   … unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, 177 words, lines 382-385
  386  ## Improvement — 2026-11-29T14:52:31Z   … unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, 74 words, lines 386-389
  390  ## Update — 2026-12-06T14:52:43Z   … unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, 56 words, lines 390-393
  394  ## Update — 2026-12-13T15:30:35Z   … unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, 50 words, lines 394-397
  398  ## Update — 2026-12-16T04:47:07Z   … unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, 152 words, lines 398-403
  404  ## Improvement — 2026-12-20T15:44:06Z   … unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, 22 words, lines 404-407
  408  ## Correction — 2026-12-27T15:08:43Z
  409  
  410  Siemens gives neither a fix nor a workaround for SINEC INS, SITOP Manager, SCALANCE LPE9413 and LPE9433 and the SINEMA Remote Connect Edge Client ([Siemens ProductCERT, 2026-11-10](https://cert-portal.siemens.com/productcert/html/ssa-242944.html)). SICAM PAS CC and SICAM SCC have no fix either. There Siemens says to disable Brotli compression and decompression at the application or proxy layer where it is not required ([Siemens ProductCERT, 2026-10-30](https://cert-portal.siemens.com/productcert/html/ssa-045512.html)). The action now names all of them.

## This fire's changes, word by word (git diff -U0 --word-diff=plain 2fa6ea32897234577429083bac346b7f1c0f298b: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -235 +235 @@ actions:
… Runtime Professional, WinCC Companion, PCS neo, the Profiling Tool, COMOS [-Walkinside and-]{+Walkinside,+} the Project Server Web Administration [-Tool)-]{+Tool, SICAM PAS CC and SICAM SCC)+} disable Brotli compression and decompression at the application or proxy … that denies br in the Content-Encoding header on PCS neo; {+for SINEC INS, SITOP Manager, SCALANCE LPE9413 and LPE9433 and the SINEMA Remote Connect Edge Client Siemens gives neither a fix nor a workaround, so keep them off untrusted networks;+} on every Industrial Edge Management instance running Common Configurator uninstall …
@@ -339,0 +340,8 @@ updates:
  {+- at: "2026-12-27T15:08:43Z"+}
{+    run_id: 2026-12-27T1406Z-audit+}
{+    type: correction+}
{+    summary: >+}
{+      Siemens gives neither a fix nor a workaround for SINEC INS, SITOP Manager, SCALANCE LPE9413 and+}
{+      LPE9433 and the SINEMA Remote Connect Edge Client. SICAM PAS CC and SICAM SCC have no fix, only the+}
{+      step to disable Brotli.+}
{+    fields: [actions, body]+}
@@ -343 +351 @@ migrated_from: null
… 2026-10-28](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0010)), and CISA lists it as exploited ([CISA, 2026-10-27](https://www.cisa.gov/news-events/alerts/2026/10/27/cisa-adds-two-known-exploited-vulnerabilities-catalog)). Siemens' [-SSA-045512, revised on 2026-11-18,-]{+SSA-045512+} lists Desigo CC, SENTRON Powermanager and Integrated PA Suite Tester, …
@@ -351 +359 @@ Cisco's advisory, final since version 1.15 of 2026-11-24, says proof-of-concept
… on a management instance running Common Configurator uninstall all Management [-Applications.-]{+Applications ([Siemens ProductCERT, 2026-10-30](https://cert-portal.siemens.com/productcert/html/ssa-443410.html)).+} Update OpenScape SBC to V11R3.4.5 ([Mitel, 2026-10-28](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0010)) and Duo Network …
@@ -372 +380 @@ Cisco's combined advisory, revised to version 1.13 on 2026-11-13, lists Nexus 30
… MiVoice Business, OpenScape SESAP, Contact Center, Xpert and Endpoint Management[-still-] have planned updates [-only.-]{+only ([Mitel, 2026-10-28](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0010)).+} Siemens revised SSA-045512 to V1.3 on 2026-11-18, adding SENTRON Powermanager …
@@ -398,0 +407,4 @@ Cisco's advisory, at version 1.17 of 2026-12-09, gives Secure Workload's fixed r

{+## Correction — 2026-12-27T15:08:43Z+}

{+Siemens gives neither a fix nor a workaround for SINEC INS, SITOP … (67 words, whole in the current state above) … not required ([Siemens ProductCERT, 2026-10-30](https://cert-portal.siemens.com/productcert/html/ssa-045512.html)). The action now names all of them.+}

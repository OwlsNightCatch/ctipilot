# review entries/2026-11-07/cve-2026-111497-brotli-desigo-cc-mitel-openscape-cisco-duo.md against bdc1ea148a9830f045f877004ffe840eeeb6ab50 for 2026-12-13T1406Z-audit: current state and every change whole; collapsed: sources 18/19, evidence 4/4, updates 8/9, sections 8/9 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: 'CVE-2026-111497, Brotli decoder flaw in Siemens industrial and software products, Mitel MiVoice Business and OpenScape, Cisco Duo Network Gateway, RoomOS and Nexus switches (Guest Shell) and Apple devices: Siemens now fixes TIA Administrator, the User Management Component, WinCC OA V3.21 and Common Configurator on Edge, while most other Siemens products and most Mitel updates are still pending'
    5  headline: 'Brotli flaw on CISA KEV: Siemens now fixes UMC, TIA Administrator, WinCC OA 3.21; WinCC V7/V8, Teamcenter unfixed'
    6  summary: 'CISA lists CVE-2026-111497 as exploited. Siemens now has fixes for TIA Administrator (V3.3.1), the User Management Component (V2.15.4.1), WinCC OA V3.21 (V3.21.7), Common Configurator on an Edge device (V2.7.2), Desigo CC (the latest .NET updates) and Gridscale X (V5.4 and V36.8.0), and none for SIMATIC WinCC V7/V8, WinCC Unified, PCS neo, SINEC INS, SITOP Manager, Common Configurator on a management instance or the 28 software entries of SSA-678870, among them Teamcenter and the Opcenter family. Mitel has fixed OpenScape SBC (V11R3.4.5) and plans most other updates, Interaction Recording among them; Cisco''s advisory, final since 2026-11-24, lists fixed releases across its portfolio, among them Duo Network Gateway (3.4.2), Duo Authentication Proxy Local Manager for Windows (6.8.1), Secure Workload (22.14.0, February 2027), RoomOS and Nexus 3000 and 9000 Guest Shell, with some dated March 2027 or still TBD; Apple fixed iOS, iPadOS, macOS, watchOS, visionOS, HomeView Software and tvOS between 2026-11-09 and 2026-11-13.'
    7  discovered_at: '2026-11-07T03:58:30Z'
    8  updated_at: "2026-12-13T15:30:35Z"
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
   28    - product:siemens-industrial-edge
   29    - product:mitel-mivoice-business
   30    - product:mitel-openscape-sbc
   31    - product:mitel-openscape-contact-center
   32    - product:cisco-roomos
   33    - product:siemens-simatic-wincc
   34    - product:siemens-simatic-wincc-oa
   35    - product:siemens-simatic-wincc-unified
   36    - product:siemens-user-management-component
   37    - product:siemens-tia-administrator
   38    - product:siemens-teamcenter
   39    - product:siemens-opcenter
   40    - product:apple-ios
   41    - product:apple-ipados
   42    - product:apple-macos
   43    - product:apple-watchos
   44    - product:apple-visionos
   45    - product:apple-homeview-software
   46    - product:siemens-simatic-pcs-neo
   47    - product:siemens-sinec-ins
   48    - product:siemens-sitop-manager
   49    - product:siemens-scalance-lpe9000
   50    - product:siemens-sinema-remote-connect
   51    - product:siemens-intralog-wms-kronos
   52    - product:mitel-interaction-recording
   53    - product:sap-commerce-cloud
   54  techniques:
   55    - T1190
   56  affected_products:
   57    - Siemens Desigo CC
   58    - Siemens Gridscale X DSA
   59    - Siemens Gridscale X PSS®E
   60    - Siemens SENTRON Powermanager
   61    - Siemens SICAM PAS CC
   62    - Siemens SICAM SCC
   63    - Siemens Integrated PA Suite Tester
   64    - Siemens Industrial Edge
   65    - Siemens SIMATIC WinCC
   66    - Siemens SIMATIC WinCC Unified
   67    - Siemens SIMATIC WinCC OA
   68    - Siemens SIMATIC PCS neo
   69    - Siemens SINEC INS
   70    - Siemens SITOP Manager
   71    - Siemens SCALANCE LPE9000
   72    - Siemens SINEMA Remote Connect
   73    - Siemens INTRALOG WMS Kronos
   74    - Siemens User Management Component
   75    - Siemens TIA Administrator
   76    - Siemens Teamcenter
   77    - Siemens Opcenter
   78    - Mitel MiVoice Business
   79    - Mitel OpenScape SBC
   80    - Mitel OpenScape Contact Center
   81    - Mitel MiCollab Advanced Messaging
   82    - Mitel Performance Analytics
   83    - Mitel Interaction Recording
   84    - Cisco Duo Network Gateway
   85    - Cisco RoomOS
   86    - Cisco Nexus 3000 Series Switches
   87    - Cisco Nexus 9000 Series Switches
   88    - Apple iOS
   89    - Apple iPadOS
   90    - Apple macOS
   91    - Apple watchOS
   92    - Apple visionOS
   93    - Apple HomeView Software
   94    - Apple tvOS
   95    - SAP Commerce Cloud
   96  cves:
   97    - id: CVE-2026-111497
   98      cvss: 9.8 (CVSS 3.1, Siemens)
   99      epss: null
  100      type: memory-corruption
  101      vector: zero-click
  102      auth: pre-auth
  103      status:
  104        - exploited
  105        - cisa-kev
  106        - poc-public
  107        - patch-available
  108        - no-patch
  109      affected: Siemens Desigo CC V8 and V9, SENTRON Powermanager V8 and V9, all versions, SICAM PAS CC from V6.02 and SICAM SCC from V7.01 (no fix planned), Integrated PA Suite Tester, all versions; Siemens SIMATIC WinCC V7/V8, WinCC Unified (PC Runtime, for Industrial Edge, SIQENCE), WinCC Runtime Professional, WinCC Companion, WinCC OA V3.20 below V3.20.17.1 and V3.21 below V3.21.7, User Management Component below V2.15.4.1, TIA Administrator below V3.3.1, SIMATIC PCS neo, SINEC INS, SITOP Manager, SCALANCE LPE9403, LPE9413, LPE9423 and LPE9433, INTRALOG WMS Kronos, SINEMA Remote Connect Client and Edge Client, BRAUMAT and SISTAR V8.2 Update 1 to below Update 5, COMOS Walkinside, Project Server Web Administration Tool and the SIMATIC Profiling Tool, and Teamcenter V2412 to V2606, the Opcenter family, Process Preparation X, HyperLynx, PADS and Xpedition products, Innexis Architecture Native Acceleration 2026, Insights Hub, PAVE360 Automotive 2026 and Simcenter Executable Digital Twin and Studio, all versions unless a bound is given (Siemens lists Polarion and seven other software products as not affected); Siemens Gridscale X DSA V5.3 up to but excluding V5.4 and Gridscale X PSS®E below V36.8.0; Industrial Edge Management Applications, Common Configurator (Edge device below V2.7.2, management instance all versions) and the configurator applications below their fixed versions; Mitel MiVoice Business 10.6.0.7 and earlier, MiVoice Business Solution Virtual Instance up to the build Mitel lists, OpenScape SBC V11R3.4.4 and earlier, OpenScape SESAP V2 R1.1.9 and earlier, OpenScape Contact Center V12R0 to V12R0FR7, OpenScape Xpert V9 R0.2.0 and earlier, OpenScape Endpoint Management V1 R2.5.1 and earlier, OpenScape Alarm Response V1.10 and earlier, MiCollab Advanced Messaging 23.4 and earlier, Mitel Performance Analytics 3.6.3.313 and earlier, Mitel Interaction Recording 8.0 and earlier; Cisco Duo Network Gateway and RoomOS, which Cisco's combined advisory lists in a table with no per-CVE column, below the builds it lists; Apple iOS and iPadOS, macOS, watchOS, visionOS and HomeView Software releases before the versions below; Cisco Nexus 3000 and 9000 Series Switches in standalone NX-OS with Guest Shell, in the same table with no per-CVE column; Apple tvOS before 27.2.1 on Apple TV 4K 2nd generation and later; SAP Commerce Cloud JavaScript Storefront (COM_CLOUD 2211-JDK21), per SAP note 3854530
  110      fixed: 'Desigo CC, SENTRON Powermanager and Integrated PA Suite Tester: latest .NET security updates via Windows Update; SICAM PAS CC and SICAM SCC: no fix planned (Brotli disabled at the application or proxy layer where not required); WinCC OA V3.20.17.1 and V3.21.7, TIA Administrator V3.3.1, User Management Component V2.15.4.1, BRAUMAT and SISTAR V8.2 Update 5, INTRALOG WMS Kronos (latest V2 release), SCALANCE LPE9403 and LPE9423 (libbrotli1 1.1.0-2+deb13u1), SINEMA Remote Connect Client (.NET Desktop Runtime V8.0.33), no fix planned for the SIMATIC Profiling Tool and no fix available for the other SSA-242944 and SSA-678870 products (SSA-242944 products: Brotli disabled at the application or proxy layer, and on PCS neo an IIS request-filtering rule; SSA-678870: knowledge-base mitigations for Teamcenter and Opcenter, a firewall block of Brotli for HyperLynx, PADS and Xpedition, none listed for Innexis, Insights Hub, PAVE360 and Simcenter); Gridscale X DSA V5.4, Gridscale X PSS®E V36.8.0; Industrial Edge: Data Flow Monitoring V3.0.18, Flow Creator Configurator V1.15.1 and four further configurators, Common Configurator on Edge V2.7.2 and on a management instance no fix; Mitel: OpenScape SBC V11R3.4.5, a MiCollab Advanced Messaging patch (KB000129143) and DAKS-IoT V2.00 for OpenScape Alarm Response released, updates planned for SESAP (V2 R1.1.10), Contact Center (V12R0FR8), Performance Analytics (3.6.4), Interaction Recording (8.1) and the rest; Cisco: fixes listed in its combined advisory for Duo Network Gateway 3.4.2 and RoomOS on-premises 11.41.2.3 and 26.7.4.3, not tied to one CVE; Apple (2026-11-09): iOS and iPadOS 27.2.1 and 26.7.3, macOS Golden Gate 27.2.1, macOS Tahoe 26.7.3, macOS Sequoia 15.8.3, watchOS 27.2.1, visionOS 27.2.1, HomeView Software 27.2 (2026-11-12); Cisco Nexus 3000 and 9000 Series in standalone NX-OS (Guest Shell): Guestshell 4.9 or NX-OS 10.3.11, 10.5.7 and 10.7.1 (December 2026), 10.6.5 (January 2027) or 10.4.9 (February 2027), not tied to one CVE; Apple tvOS 27.2.1 (2026-11-13); SAP Commerce Cloud JavaScript Storefront (COM_CLOUD 2211-JDK21): SAP note 3854530'
  111  sources:
        … 18 sources record(s) unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, lines 112-183
  184    - url: https://support.sap.com/en/my-support/knowledge-base/security-notes-news/december-2026.html
  185      publisher: SAP Security Notes (December 2026 Patch Day)
  186      date: '2026-12-08'
  187      role: corroborating
  188  closed_sources: []
  189  evidence:
        … 4 evidence record(s) unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, lines 190-201
  202  verification: multi-source
  203  sourcing_note: 'Each vendor is the authority for its own products and the lists are as of the dates read; the exploited status comes from CISA''s catalog listing, and Cisco says it is not aware of malicious use against any Cisco product. The CVSS 3.1 score of 9.8 is Siemens''; Mitel and SAP rate the flaw 8.1 for their products and Cisco gives this CVE no score of its own.'
  204  confidence: high
  205  references:
  206    - 2026-10-24/cve-2026-111497-node2shell-brotli-decoder-rce-nodejs-pypi
  207    - 2026-10-26/cve-2026-111497-microsoft-net-oob-update-brotli-sockets-fix
  208    - 2026-11-18/oracle-november-2026-cspu-56-unauthenticated-critical-rows
  209  deep_dive: false
  210  deep_dive_category: null
  211  org_triage: null
  212  classification:
  213    reliability: A
  214    credibility: 2
  215  watchlist_hit: false
  216  actions:
  217    - Install the latest .NET security updates through Windows Update on every Siemens Desigo CC V8 and V9, SENTRON Powermanager V8 and V9 and Integrated PA Suite Tester host, update Siemens Gridscale X DSA V5.3 to V5.4 and Gridscale X PSS®E to V36.8.0, and update WinCC OA V3.20 to V3.20.17.1 and BRAUMAT and SISTAR to V8.2 Update 5.
  218    - Update Siemens TIA Administrator to V3.3.1, the User Management Component to V2.15.4.1 and WinCC OA V3.21 to V3.21.7, and on the products Siemens lists with no fix or no planned fix (SIMATIC WinCC V7/V8, WinCC Unified, WinCC Runtime Professional, WinCC Companion, PCS neo, the Profiling Tool, COMOS Walkinside and the Project Server Web Administration Tool) disable Brotli compression and decompression at the application or proxy layer where it is not required, adding the IIS request-filtering rule that denies br in the Content-Encoding header on PCS neo; on every Industrial Edge Management instance running Common Configurator uninstall all Management Applications and put it behind a firewall or WAF.
  219    - Update OpenScape SBC to V11R3.4.5 and apply Mitel's MiCollab Advanced Messaging patch (KB000129143), and on OpenScape SESAP and Contact Center systems apply the workaround articles KB000129034 and KB000129114, because Mitel has released no update for those two.
  220  updates:
  221  … 2026-11-08T13:54:43Z correction: Siemens revised SSA-045512 on 2026-11-06 to add Gridscale X DSA (V5.3, fixed in V5.4) and Gridscale X PSS®E (below V36.8.0, fixed in V36.8.0) to the products affected by the exploited Brotli flaw, beside Desigo CC V8 and V9.
  231  … 2026-11-12T04:21:37Z update: Siemens' advisories SSA-242944 and SSA-678870 of 2026-11-10 extend the exploited Brotli flaw to 15 industrial and 28 software products, among them SIMATIC WinCC, the User Management Component, TIA Administrator, Teamcenter and the Opcenter family; only WinCC OA V3.20 and BRAUMAT and SISTAR have a fix, and the mitigations differ by product, with none listed for some.
  246  … 2026-11-13T03:56:37Z update: Apple fixed the Brotli decoder flaw on 2026-11-09 in iOS and iPadOS 27.2.1 and 26.7.3, macOS Golden Gate 27.2.1, Tahoe 26.7.3 and Sequoia 15.8.3, watchOS 27.2.1 and visionOS 27.2.1, and in HomeView Software 27.2 on 2026-11-12; Cisco's advisory, now at version 1.12, lists ISE as not impacted; Apple's pages state no exploitation, so the exploited status rests on CISA's listing.
  258  … 2026-11-15T15:04:45Z update: Cisco's combined advisory, at version 1.13 of 2026-11-13, now lists Nexus 3000 and 9000 switches running standalone NX-OS with Guest Shell as affected, fixed by Guestshell 4.9 or NX-OS releases due from December 2026 to February 2027, and Apple fixed the flaw in tvOS 27.2.1 on 2026-11-13.
  266  … 2026-11-22T14:49:25Z update: Mitel's MISA-2026-0010 revision 6.0 of 2026-11-18 releases the OpenScape SBC fix (V11R3.4.5) and adds MiCollab Advanced Messaging (patch available), OpenScape Alarm Response (DAKS-IoT V2.00) and Mitel Performance Analytics (update planned); Siemens' SSA-045512 V1.3 of the same day adds SENTRON Powermanager V8 and V9, SICAM PAS CC and SICAM SCC (no fix planned) and IPAS Tester.
  275  … 2026-11-29T04:40:35Z update: Siemens revised SSA-242944 on 2026-11-24 to give fixes for TIA Administrator (V3.3.1), the User Management Component (V2.15.4.1) and WinCC OA V3.21 (V3.21.7) and added SIMATIC PCS neo, SINEC INS, SITOP Manager, SCALANCE LPE9000 and SINEMA Remote Connect products, and SSA-443410 (2026-11-27) fixes Common Configurator on an Edge device in V2.7.2; Mitel's revision 7.0 of 2026-11-25 adds Interaction Recording, and Cisco's advisory is final.
  285  … 2026-11-29T14:52:31Z improvement: Cisco's final advisory lists fixed releases for many more products than the three named, among them Duo Authentication Proxy Local Manager for Windows, Secure Endpoint Private Cloud Appliance, Secure Workload and Smart PHY, with some fixes dated into 2027 or still TBD.
  293  … 2026-12-06T14:52:43Z update: Cisco's advisory version 1.16 (2026-12-03) re-dates the NX-OS fixed releases for Nexus 3000 and 9000 switches with Guest Shell (10.3.11, 10.5.7 and 10.7.1 in December 2026, 10.6.5 in January 2027, 10.4.9 in February 2027) and no longer lists 9.3.19.
  301    - at: "2026-12-13T15:30:35Z"
  302      run_id: 2026-12-13T1406Z-audit
  303      type: update
  304      summary: >
  305        SAP's December Patch Day note 3854530 fixes CVE-2026-111497 among other Node.js flaws in the SAP
  306        Commerce Cloud JavaScript Storefront (COM_CLOUD 2211-JDK21), rated High with CVSS 8.1.
  307      fields: [affected_products, body, cves, entities, sources, sourcing_note]
  308  migrated_from: null
  309  ---
  310  
  311  The Brotli decoder flaw CVE-2026-111497 is an out-of-bounds write on malformed compressed data ([Mitel, 2026-10-28](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0010)), and CISA lists it as exploited ([CISA, 2026-10-27](https://www.cisa.gov/news-events/alerts/2026/10/27/cisa-adds-two-known-exploited-vulnerabilities-catalog)). Siemens' SSA-045512, revised on 2026-11-18, lists Desigo CC, SENTRON Powermanager and Integrated PA Suite Tester, remedied by the latest .NET security updates, two SICAM products with no fix planned, and Gridscale X DSA and PSS®E, fixed in V5.4 and V36.8.0, and scores the flaw CVSS 3.1 9.8 ([Siemens ProductCERT, 2026-10-30](https://cert-portal.siemens.com/productcert/html/ssa-045512.html)). Its industrial advisory SSA-242944, revised on 2026-11-24, now has fixes for TIA Administrator (V3.3.1), the User Management Component (V2.15.4.1) and WinCC OA V3.21 (V3.21.7), and adds SIMATIC PCS neo, SINEC INS, SITOP Manager, SCALANCE LPE9413 and LPE9433 and the SINEMA Remote Connect Edge Client with no fix; SIMATIC WinCC V7/V8 and WinCC Unified still have none ([Siemens ProductCERT, 2026-11-10](https://cert-portal.siemens.com/productcert/html/ssa-242944.html)). Its Industrial Edge advisory SSA-443410 (V1.2, 2026-11-27) fixes Common Configurator on an Edge device in V2.7.2, while Common Configurator on a management instance has no fix ([Siemens ProductCERT, 2026-10-30](https://cert-portal.siemens.com/productcert/html/ssa-443410.html)). SSA-678870 lists 28 software entries, among them Teamcenter and the Opcenter family, none with a fix ([Siemens ProductCERT, 2026-11-10](https://cert-portal.siemens.com/productcert/html/ssa-678870.html)).
  312  
  313  Mitel's MISA-2026-0010 (revision 7.0, 2026-11-25) rates the flaw high (CVSS 3.1 8.1) and lists MiVoice Business, six OpenScape products, MiCollab Advanced Messaging, Performance Analytics and Interaction Recording as affected ([Mitel, 2026-10-28](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0010)).
  314  
  315  Cisco's advisory, final since version 1.15 of 2026-11-24, says proof-of-concept exploit code is available and it knows of no malicious use against Cisco products; it lists Catalyst SD-WAN, ISE, IOS XE, IOS XR and Secure Firewall as not impacted ([Cisco PSIRT, 2026-10-27](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-oct2026-node-js-Jj3SQ19u)).
  316  
  317  **Exposure:** a Siemens WinCC, UMC, TIA Administrator, PCS neo, SINEC INS, SITOP Manager, Teamcenter, Opcenter, Desigo CC, SENTRON Powermanager, Integrated PA Suite Tester, SICAM or Gridscale X system the advisories list, an Industrial Edge Management instance with Management Applications installed or a Common Configurator, a Mitel product at the versions Mitel lists, a Cisco product below the fixed release the advisory lists, such as Duo Network Gateway, Duo Authentication Proxy Local Manager for Windows, Secure Workload, a RoomOS device or a Nexus 3000 or 9000 switch running Guest Shell, an SAP Commerce Cloud COM_CLOUD 2211-JDK21 JavaScript Storefront without SAP note 3854530, or an iPhone, iPad, Mac, Apple Watch, Vision Pro or Apple TV below its November release.
  318  
  319  **Defender takeaway:** install the November 2026 Apple releases on managed iPhones and iPads ([Apple, 2026-11-09](https://support.apple.com/en-us/149715)), Macs ([Apple, 2026-11-09](https://support.apple.com/en-us/149718)), Apple Watches ([Apple, 2026-11-09](https://support.apple.com/en-us/149722)), Vision Pro ([Apple, 2026-11-09](https://support.apple.com/en-us/149724)) and Apple TV ([Apple, 2026-11-13](https://support.apple.com/en-us/149721)), and the current .NET updates on every Desigo CC, SENTRON Powermanager and Integrated PA Suite Tester host; move TIA Administrator, the User Management Component, WinCC OA and Gridscale X to the fixed versions above. Where Siemens has no fix, disable Brotli at the application or proxy layer (SICAM PAS CC and SICAM SCC, WinCC V7/V8, WinCC Unified, PCS neo and the other products that list it) ([Siemens ProductCERT, 2026-10-30](https://cert-portal.siemens.com/productcert/html/ssa-045512.html)) ([Siemens ProductCERT, 2026-11-10](https://cert-portal.siemens.com/productcert/html/ssa-242944.html)); for Teamcenter, the Opcenter family and Process Preparation X use the knowledge-base mitigations SSA-678870 links, and block Brotli at the network firewall for HyperLynx, PADS and Xpedition ([Siemens ProductCERT, 2026-11-10](https://cert-portal.siemens.com/productcert/html/ssa-678870.html)); on a management instance running Common Configurator uninstall all Management Applications. Update OpenScape SBC to V11R3.4.5 ([Mitel, 2026-10-28](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0010)) and Duo Network Gateway to 3.4.2 and Nexus Guest Shell to Guestshell 4.9 ([Cisco PSIRT, 2026-10-27](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-oct2026-node-js-Jj3SQ19u)). Apply SAP note 3854530 to SAP Commerce Cloud ([SAP Security Notes, 2026-12-08](https://support.sap.com/en/my-support/knowledge-base/security-notes-news/december-2026.html)).
  320  
  321  ## Correction — 2026-11-08T13:54:43Z   … unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, 62 words, lines 321-325
  326  ## Update — 2026-11-12T04:21:37Z   … unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, 287 words, lines 326-329
  330  ## Update — 2026-11-13T03:56:37Z   … unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, 149 words, lines 330-333
  334  ## Update — 2026-11-15T15:04:45Z   … unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, 95 words, lines 334-337
  338  ## Update — 2026-11-22T14:49:25Z   … unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, 140 words, lines 338-341
  342  ## Update — 2026-11-29T04:40:35Z   … unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, 194 words, lines 342-345
  346  ## Improvement — 2026-11-29T14:52:31Z   … unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, 77 words, lines 346-349
  350  ## Update — 2026-12-06T14:52:43Z   … unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, 59 words, lines 350-353
  354  ## Update — 2026-12-13T15:30:35Z
  355  
  356  SAP's December 2026 Patch Day lists note 3854530, "Multiple Node.js Vulnerabilities in SAP Commerce Cloud JavaScript Storefront", with CVE-2026-111497 as its lead CVE and CVE-2026-106069 and CVE-2026-105482 as related, for SAP Commerce Cloud COM_CLOUD 2211-JDK21, rated High with CVSS 8.1; the page does not say whether SAP has seen exploitation ([SAP Security Notes, 2026-12-08](https://support.sap.com/en/my-support/knowledge-base/security-notes-news/december-2026.html)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain bdc1ea148a9830f045f877004ffe840eeeb6ab50: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -8 +8 @@ discovered_at: '2026-11-07T03:58:30Z'
updated_at: [-"2026-12-06T14:52:43Z"-]{+"2026-12-13T15:30:35Z"+}
@@ -52,0 +53 @@ entities:
  {+- product:sap-commerce-cloud+}
@@ -93,0 +95 @@ affected_products:
  {+- SAP Commerce Cloud+}
@@ -107,2 +109,2 @@ cves:
… tvOS before 27.2.1 on Apple TV 4K 2nd generation and [-later-]{+later; SAP Commerce Cloud JavaScript Storefront (COM_CLOUD 2211-JDK21), per SAP note 3854530+}
… (February 2027), not tied to one CVE; Apple tvOS 27.2.1 [-(2026-11-13)'-]{+(2026-11-13); SAP Commerce Cloud JavaScript Storefront (COM_CLOUD 2211-JDK21): SAP note 3854530'+}
@@ -181,0 +184,4 @@ sources:
  {+- url: https://support.sap.com/en/my-support/knowledge-base/security-notes-news/december-2026.html+}
{+    publisher: SAP Security Notes (December 2026 Patch Day)+}
{+    date: '2026-12-08'+}
{+    role: corroborating+}
@@ -197 +203 @@ verification: multi-source
… product. The CVSS 3.1 score of 9.8 is Siemens''; Mitel [-rates-]{+and SAP rate+} the flaw 8.1 for [-its-]{+their+} products and Cisco gives this CVE no score of its …
@@ -294,0 +301,7 @@ updates:
  {+- at: "2026-12-13T15:30:35Z"+}
{+    run_id: 2026-12-13T1406Z-audit+}
{+    type: update+}
{+    summary: >+}
{+      SAP's December Patch Day note 3854530 fixes CVE-2026-111497 among other Node.js flaws in the SAP+}
{+      Commerce Cloud JavaScript Storefront (COM_CLOUD 2211-JDK21), rated High with CVSS 8.1.+}
{+    fields: [affected_products, body, cves, entities, sources, sourcing_note]+}
@@ -298 +311 @@ migrated_from: null
… and the Opcenter family, none with a fix ([Siemens ProductCERT, [-2026-11-10](https://cert-portal.siemens.com/productcert/html/ssa-678870.html)); neither it nor SSA-242944 addresses exploitation ([Siemens ProductCERT, 2026-11-10](https://cert-portal.siemens.com/productcert/html/ssa-242944.html)).-]{+2026-11-10](https://cert-portal.siemens.com/productcert/html/ssa-678870.html)).+}
@@ -304 +317 @@ Cisco's advisory, final since version 1.15 of 2026-11-24, says proof-of-concept
… Mitel product at the versions Mitel lists, a Cisco product [-on-]{+below+} the [-advisory's fixed-release list,-]{+fixed release the advisory lists,+} such as Duo Network Gateway, Duo Authentication Proxy Local Manager … or a Nexus 3000 or 9000 switch running Guest Shell, [-below the builds Cisco lists,-]{+an SAP Commerce Cloud COM_CLOUD 2211-JDK21 JavaScript Storefront without SAP note 3854530,+} or an iPhone, iPad, Mac, Apple Watch, Vision Pro or …
@@ -306 +319 @@ Cisco's advisory, final since version 1.15 of 2026-11-24, says proof-of-concept
… and Nexus Guest Shell to Guestshell 4.9 ([Cisco PSIRT, 2026-10-27](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-oct2026-node-js-Jj3SQ19u)). {+Apply SAP note 3854530 to SAP Commerce Cloud ([SAP Security Notes, 2026-12-08](https://support.sap.com/en/my-support/knowledge-base/security-notes-news/december-2026.html)).+}
@@ -339,0 +353,4 @@ Cisco's advisory reached version 1.16 on 2026-12-03 with updated NX-OS fixed-rel

{+## Update — 2026-12-13T15:30:35Z+}

{+SAP's December 2026 Patch Day lists note 3854530, "Multiple Node.js Vulnerabilities in … (54 words, whole in the current state above) … does not say whether SAP has seen exploitation ([SAP Security Notes, 2026-12-08](https://support.sap.com/en/my-support/knowledge-base/security-notes-news/december-2026.html)).+}

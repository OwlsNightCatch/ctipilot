# review entries/2026-11-07/cve-2026-111497-brotli-desigo-cc-mitel-openscape-cisco-duo.md against 08fbd88231e9971af78932bea5c00a5e5298f9f9 for 2026-12-06T1406Z-audit: current state and every change whole; collapsed: evidence 4/4, updates 7/8, sections 7/8 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: 'CVE-2026-111497, Brotli decoder flaw in Siemens industrial and software products, Mitel MiVoice Business and OpenScape, Cisco Duo Network Gateway, RoomOS and Nexus switches (Guest Shell) and Apple devices: Siemens now fixes TIA Administrator, the User Management Component, WinCC OA V3.21 and Common Configurator on Edge, while most other Siemens products and most Mitel updates are still pending'
    5  headline: 'Brotli flaw on CISA KEV: Siemens now fixes UMC, TIA Administrator, WinCC OA 3.21; WinCC V7/V8, Teamcenter unfixed'
    6  summary: 'CISA lists CVE-2026-111497 as exploited. Siemens now has fixes for TIA Administrator (V3.3.1), the User Management Component (V2.15.4.1), WinCC OA V3.21 (V3.21.7), Common Configurator on an Edge device (V2.7.2), Desigo CC (the latest .NET updates) and Gridscale X (V5.4 and V36.8.0), and none for SIMATIC WinCC V7/V8, WinCC Unified, PCS neo, SINEC INS, SITOP Manager, Common Configurator on a management instance or the 28 software entries of SSA-678870, among them Teamcenter and the Opcenter family. Mitel has fixed OpenScape SBC (V11R3.4.5) and plans most other updates, Interaction Recording among them; Cisco''s advisory, final since 2026-11-24, lists fixed releases across its portfolio, among them Duo Network Gateway (3.4.2), Duo Authentication Proxy Local Manager for Windows (6.8.1), Secure Workload (22.14.0, February 2027), RoomOS and Nexus 3000 and 9000 Guest Shell, with some dated March 2027 or still TBD; Apple fixed iOS, iPadOS, macOS, watchOS, visionOS, HomeView Software and tvOS between 2026-11-09 and 2026-11-13.'
    7  discovered_at: '2026-11-07T03:58:30Z'
    8  updated_at: "2026-12-06T14:52:43Z"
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
   53  techniques:
   54    - T1190
   55  affected_products:
   56    - Siemens Desigo CC
   57    - Siemens Gridscale X DSA
   58    - Siemens Gridscale X PSS®E
   59    - Siemens SENTRON Powermanager
   60    - Siemens SICAM PAS CC
   61    - Siemens SICAM SCC
   62    - Siemens Integrated PA Suite Tester
   63    - Siemens Industrial Edge
   64    - Siemens SIMATIC WinCC
   65    - Siemens SIMATIC WinCC Unified
   66    - Siemens SIMATIC WinCC OA
   67    - Siemens SIMATIC PCS neo
   68    - Siemens SINEC INS
   69    - Siemens SITOP Manager
   70    - Siemens SCALANCE LPE9000
   71    - Siemens SINEMA Remote Connect
   72    - Siemens INTRALOG WMS Kronos
   73    - Siemens User Management Component
   74    - Siemens TIA Administrator
   75    - Siemens Teamcenter
   76    - Siemens Opcenter
   77    - Mitel MiVoice Business
   78    - Mitel OpenScape SBC
   79    - Mitel OpenScape Contact Center
   80    - Mitel MiCollab Advanced Messaging
   81    - Mitel Performance Analytics
   82    - Mitel Interaction Recording
   83    - Cisco Duo Network Gateway
   84    - Cisco RoomOS
   85    - Cisco Nexus 3000 Series Switches
   86    - Cisco Nexus 9000 Series Switches
   87    - Apple iOS
   88    - Apple iPadOS
   89    - Apple macOS
   90    - Apple watchOS
   91    - Apple visionOS
   92    - Apple HomeView Software
   93    - Apple tvOS
   94  cves:
   95    - id: CVE-2026-111497
   96      cvss: 9.8 (CVSS 3.1, Siemens)
   97      epss: null
   98      type: memory-corruption
   99      vector: zero-click
  100      auth: pre-auth
  101      status:
  102        - exploited
  103        - cisa-kev
  104        - poc-public
  105        - patch-available
  106        - no-patch
  107      affected: Siemens Desigo CC V8 and V9, SENTRON Powermanager V8 and V9, all versions, SICAM PAS CC from V6.02 and SICAM SCC from V7.01 (no fix planned), Integrated PA Suite Tester, all versions; Siemens SIMATIC WinCC V7/V8, WinCC Unified (PC Runtime, for Industrial Edge, SIQENCE), WinCC Runtime Professional, WinCC Companion, WinCC OA V3.20 below V3.20.17.1 and V3.21 below V3.21.7, User Management Component below V2.15.4.1, TIA Administrator below V3.3.1, SIMATIC PCS neo, SINEC INS, SITOP Manager, SCALANCE LPE9403, LPE9413, LPE9423 and LPE9433, INTRALOG WMS Kronos, SINEMA Remote Connect Client and Edge Client, BRAUMAT and SISTAR V8.2 Update 1 to below Update 5, COMOS Walkinside, Project Server Web Administration Tool and the SIMATIC Profiling Tool, and Teamcenter V2412 to V2606, the Opcenter family, Process Preparation X, HyperLynx, PADS and Xpedition products, Innexis Architecture Native Acceleration 2026, Insights Hub, PAVE360 Automotive 2026 and Simcenter Executable Digital Twin and Studio, all versions unless a bound is given (Siemens lists Polarion and seven other software products as not affected); Siemens Gridscale X DSA V5.3 up to but excluding V5.4 and Gridscale X PSS®E below V36.8.0; Industrial Edge Management Applications, Common Configurator (Edge device below V2.7.2, management instance all versions) and the configurator applications below their fixed versions; Mitel MiVoice Business 10.6.0.7 and earlier, MiVoice Business Solution Virtual Instance up to the build Mitel lists, OpenScape SBC V11R3.4.4 and earlier, OpenScape SESAP V2 R1.1.9 and earlier, OpenScape Contact Center V12R0 to V12R0FR7, OpenScape Xpert V9 R0.2.0 and earlier, OpenScape Endpoint Management V1 R2.5.1 and earlier, OpenScape Alarm Response V1.10 and earlier, MiCollab Advanced Messaging 23.4 and earlier, Mitel Performance Analytics 3.6.3.313 and earlier, Mitel Interaction Recording 8.0 and earlier; Cisco Duo Network Gateway and RoomOS, which Cisco's combined advisory lists in a table with no per-CVE column, below the builds it lists; Apple iOS and iPadOS, macOS, watchOS, visionOS and HomeView Software releases before the versions below; Cisco Nexus 3000 and 9000 Series Switches in standalone NX-OS with Guest Shell, in the same table with no per-CVE column; Apple tvOS before 27.2.1 on Apple TV 4K 2nd generation and later
  108      fixed: 'Desigo CC, SENTRON Powermanager and Integrated PA Suite Tester: latest .NET security updates via Windows Update; SICAM PAS CC and SICAM SCC: no fix planned (Brotli disabled at the application or proxy layer where not required); WinCC OA V3.20.17.1 and V3.21.7, TIA Administrator V3.3.1, User Management Component V2.15.4.1, BRAUMAT and SISTAR V8.2 Update 5, INTRALOG WMS Kronos (latest V2 release), SCALANCE LPE9403 and LPE9423 (libbrotli1 1.1.0-2+deb13u1), SINEMA Remote Connect Client (.NET Desktop Runtime V8.0.33), no fix planned for the SIMATIC Profiling Tool and no fix available for the other SSA-242944 and SSA-678870 products (SSA-242944 products: Brotli disabled at the application or proxy layer, and on PCS neo an IIS request-filtering rule; SSA-678870: knowledge-base mitigations for Teamcenter and Opcenter, a firewall block of Brotli for HyperLynx, PADS and Xpedition, none listed for Innexis, Insights Hub, PAVE360 and Simcenter); Gridscale X DSA V5.4, Gridscale X PSS®E V36.8.0; Industrial Edge: Data Flow Monitoring V3.0.18, Flow Creator Configurator V1.15.1 and four further configurators, Common Configurator on Edge V2.7.2 and on a management instance no fix; Mitel: OpenScape SBC V11R3.4.5, a MiCollab Advanced Messaging patch (KB000129143) and DAKS-IoT V2.00 for OpenScape Alarm Response released, updates planned for SESAP (V2 R1.1.10), Contact Center (V12R0FR8), Performance Analytics (3.6.4), Interaction Recording (8.1) and the rest; Cisco: fixes listed in its combined advisory for Duo Network Gateway 3.4.2 and RoomOS on-premises 11.41.2.3 and 26.7.4.3, not tied to one CVE; Apple (2026-11-09): iOS and iPadOS 27.2.1 and 26.7.3, macOS Golden Gate 27.2.1, macOS Tahoe 26.7.3, macOS Sequoia 15.8.3, watchOS 27.2.1, visionOS 27.2.1, HomeView Software 27.2 (2026-11-12); Cisco Nexus 3000 and 9000 Series in standalone NX-OS (Guest Shell): Guestshell 4.9 or NX-OS 10.3.11, 10.5.7 and 10.7.1 (December 2026), 10.6.5 (January 2027) or 10.4.9 (February 2027), not tied to one CVE; Apple tvOS 27.2.1 (2026-11-13)'
  109  sources:
  110    - url: https://cert-portal.siemens.com/productcert/html/ssa-045512.html
  111      publisher: Siemens ProductCERT (SSA-045512)
  112      date: '2026-10-30'
  113      role: primary
  114    - url: https://cert-portal.siemens.com/productcert/html/ssa-443410.html
  115      publisher: Siemens ProductCERT (SSA-443410)
  116      date: '2026-10-30'
  117      role: primary
  118    - url: https://cert-portal.siemens.com/productcert/html/ssa-242944.html
  119      publisher: Siemens ProductCERT (SSA-242944)
  120      date: '2026-11-10'
  121      role: primary
  122    - url: https://cert-portal.siemens.com/productcert/html/ssa-678870.html
  123      publisher: Siemens ProductCERT (SSA-678870)
  124      date: '2026-11-10'
  125      role: primary
  126    - url: https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0010
  127      publisher: Mitel (MISA-2026-0010)
  128      date: '2026-10-28'
  129      role: primary
  130    - url: https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-oct2026-node-js-Jj3SQ19u
  131      publisher: Cisco PSIRT
  132      date: '2026-10-27'
  133      role: primary
  134    - url: https://www.cisa.gov/news-events/alerts/2026/10/27/cisa-adds-two-known-exploited-vulnerabilities-catalog
  135      publisher: CISA
  136      date: '2026-10-27'
  137      role: corroborating
  138    - url: https://support.apple.com/en-us/149715
  139      publisher: Apple Security (iOS 27.2.1 and iPadOS 27.2.1)
  140      date: '2026-11-09'
  141      role: primary
  142    - url: https://support.apple.com/en-us/149716
  143      publisher: Apple Security (iOS 26.7.3 and iPadOS 26.7.3)
  144      date: '2026-11-09'
  145      role: corroborating
  146    - url: https://support.apple.com/en-us/149718
  147      publisher: Apple Security (macOS Golden Gate 27.2.1)
  148      date: '2026-11-09'
  149      role: corroborating
  150    - url: https://support.apple.com/en-us/149719
  151      publisher: Apple Security (macOS Tahoe 26.7.3)
  152      date: '2026-11-09'
  153      role: corroborating
  154    - url: https://support.apple.com/en-us/149720
  155      publisher: Apple Security (macOS Sequoia 15.8.3)
  156      date: '2026-11-09'
  157      role: corroborating
  158    - url: https://support.apple.com/en-us/149722
  159      publisher: Apple Security (watchOS 27.2.1)
  160      date: '2026-11-09'
  161      role: corroborating
  162    - url: https://support.apple.com/en-us/149724
  163      publisher: Apple Security (visionOS 27.2.1)
  164      date: '2026-11-09'
  165      role: corroborating
  166    - url: https://support.apple.com/en-us/149851
  167      publisher: Apple Security (HomeView Software 27.2)
  168      date: '2026-11-12'
  169      role: corroborating
  170    - url: https://support.apple.com/en-us/149717
  171      publisher: Apple Security (iOS 18.7.12 and iPadOS 18.7.12)
  172      date: '2026-11-09'
  173      role: corroborating
  174    - url: https://support.apple.com/en-us/149723
  175      publisher: Apple Security (watchOS 26.6.1)
  176      date: '2026-11-10'
  177      role: corroborating
  178    - url: https://support.apple.com/en-us/149721
  179      publisher: Apple Security (tvOS 27.2.1)
  180      date: '2026-11-13'
  181      role: corroborating
  182  closed_sources: []
  183  evidence:
        … 4 evidence record(s) unchanged since 08fbd88231e9971af78932bea5c00a5e5298f9f9, lines 184-195
  196  verification: multi-source
  197  sourcing_note: 'Each vendor is the authority for its own products and the lists are as of the dates read; the exploited status comes from CISA''s catalog listing, and Cisco says it is not aware of malicious use against any Cisco product. The CVSS 3.1 score of 9.8 is Siemens''; Mitel rates the flaw 8.1 for its products and Cisco gives this CVE no score of its own.'
  198  confidence: high
  199  references:
  200    - 2026-10-24/cve-2026-111497-node2shell-brotli-decoder-rce-nodejs-pypi
  201    - 2026-10-26/cve-2026-111497-microsoft-net-oob-update-brotli-sockets-fix
  202    - 2026-11-18/oracle-november-2026-cspu-56-unauthenticated-critical-rows
  203  deep_dive: false
  204  deep_dive_category: null
  205  org_triage: null
  206  classification:
  207    reliability: A
  208    credibility: 2
  209  watchlist_hit: false
  210  actions:
  211    - Install the latest .NET security updates through Windows Update on every Siemens Desigo CC V8 and V9, SENTRON Powermanager V8 and V9 and Integrated PA Suite Tester host, update Siemens Gridscale X DSA V5.3 to V5.4 and Gridscale X PSS®E to V36.8.0, and update WinCC OA V3.20 to V3.20.17.1 and BRAUMAT and SISTAR to V8.2 Update 5.
  212    - Update Siemens TIA Administrator to V3.3.1, the User Management Component to V2.15.4.1 and WinCC OA V3.21 to V3.21.7, and on the products Siemens lists with no fix or no planned fix (SIMATIC WinCC V7/V8, WinCC Unified, WinCC Runtime Professional, WinCC Companion, PCS neo, the Profiling Tool, COMOS Walkinside and the Project Server Web Administration Tool) disable Brotli compression and decompression at the application or proxy layer where it is not required, adding the IIS request-filtering rule that denies br in the Content-Encoding header on PCS neo; on every Industrial Edge Management instance running Common Configurator uninstall all Management Applications and put it behind a firewall or WAF.
  213    - Update OpenScape SBC to V11R3.4.5 and apply Mitel's MiCollab Advanced Messaging patch (KB000129143), and on OpenScape SESAP and Contact Center systems apply the workaround articles KB000129034 and KB000129114, because Mitel has released no update for those two.
  214  updates:
  215  … 2026-11-08T13:54:43Z correction: Siemens revised SSA-045512 on 2026-11-06 to add Gridscale X DSA (V5.3, fixed in V5.4) and Gridscale X PSS®E (below V36.8.0, fixed in V36.8.0) to the products affected by the exploited Brotli flaw, beside Desigo CC V8 and V9.
  225  … 2026-11-12T04:21:37Z update: Siemens' advisories SSA-242944 and SSA-678870 of 2026-11-10 extend the exploited Brotli flaw to 15 industrial and 28 software products, among them SIMATIC WinCC, the User Management Component, TIA Administrator, Teamcenter and the Opcenter family; only WinCC OA V3.20 and BRAUMAT and SISTAR have a fix, and the mitigations differ by product, with none listed for some.
  240  … 2026-11-13T03:56:37Z update: Apple fixed the Brotli decoder flaw on 2026-11-09 in iOS and iPadOS 27.2.1 and 26.7.3, macOS Golden Gate 27.2.1, Tahoe 26.7.3 and Sequoia 15.8.3, watchOS 27.2.1 and visionOS 27.2.1, and in HomeView Software 27.2 on 2026-11-12; Cisco's advisory, now at version 1.12, lists ISE as not impacted; Apple's pages state no exploitation, so the exploited status rests on CISA's listing.
  252  … 2026-11-15T15:04:45Z update: Cisco's combined advisory, at version 1.13 of 2026-11-13, now lists Nexus 3000 and 9000 switches running standalone NX-OS with Guest Shell as affected, fixed by Guestshell 4.9 or NX-OS releases due from December 2026 to February 2027, and Apple fixed the flaw in tvOS 27.2.1 on 2026-11-13.
  260  … 2026-11-22T14:49:25Z update: Mitel's MISA-2026-0010 revision 6.0 of 2026-11-18 releases the OpenScape SBC fix (V11R3.4.5) and adds MiCollab Advanced Messaging (patch available), OpenScape Alarm Response (DAKS-IoT V2.00) and Mitel Performance Analytics (update planned); Siemens' SSA-045512 V1.3 of the same day adds SENTRON Powermanager V8 and V9, SICAM PAS CC and SICAM SCC (no fix planned) and IPAS Tester.
  269  … 2026-11-29T04:40:35Z update: Siemens revised SSA-242944 on 2026-11-24 to give fixes for TIA Administrator (V3.3.1), the User Management Component (V2.15.4.1) and WinCC OA V3.21 (V3.21.7) and added SIMATIC PCS neo, SINEC INS, SITOP Manager, SCALANCE LPE9000 and SINEMA Remote Connect products, and SSA-443410 (2026-11-27) fixes Common Configurator on an Edge device in V2.7.2; Mitel's revision 7.0 of 2026-11-25 adds Interaction Recording, and Cisco's advisory is final.
  279  … 2026-11-29T14:52:31Z improvement: Cisco's final advisory lists fixed releases for many more products than the three named, among them Duo Authentication Proxy Local Manager for Windows, Secure Endpoint Private Cloud Appliance, Secure Workload and Smart PHY, with some fixes dated into 2027 or still TBD.
  287    - at: "2026-12-06T14:52:43Z"
  288      run_id: 2026-12-06T1406Z-audit
  289      type: update
  290      summary: >
  291        Cisco's advisory version 1.16 (2026-12-03) re-dates the NX-OS fixed releases for Nexus 3000 and 9000
  292        switches with Guest Shell (10.3.11, 10.5.7 and 10.7.1 in December 2026, 10.6.5 in January 2027,
  293        10.4.9 in February 2027) and no longer lists 9.3.19.
  294      fields: [cves, body]
  295  migrated_from: null
  296  ---
  297  
  298  The Brotli decoder flaw CVE-2026-111497 is an out-of-bounds write on malformed compressed data ([Mitel, 2026-10-28](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0010)), and CISA lists it as exploited ([CISA, 2026-10-27](https://www.cisa.gov/news-events/alerts/2026/10/27/cisa-adds-two-known-exploited-vulnerabilities-catalog)). Siemens' SSA-045512, revised on 2026-11-18, lists Desigo CC, SENTRON Powermanager and Integrated PA Suite Tester, remedied by the latest .NET security updates, two SICAM products with no fix planned, and Gridscale X DSA and PSS®E, fixed in V5.4 and V36.8.0, and scores the flaw CVSS 3.1 9.8 ([Siemens ProductCERT, 2026-10-30](https://cert-portal.siemens.com/productcert/html/ssa-045512.html)). Its industrial advisory SSA-242944, revised on 2026-11-24, now has fixes for TIA Administrator (V3.3.1), the User Management Component (V2.15.4.1) and WinCC OA V3.21 (V3.21.7), and adds SIMATIC PCS neo, SINEC INS, SITOP Manager, SCALANCE LPE9413 and LPE9433 and the SINEMA Remote Connect Edge Client with no fix; SIMATIC WinCC V7/V8 and WinCC Unified still have none ([Siemens ProductCERT, 2026-11-10](https://cert-portal.siemens.com/productcert/html/ssa-242944.html)). Its Industrial Edge advisory SSA-443410 (V1.2, 2026-11-27) fixes Common Configurator on an Edge device in V2.7.2, while Common Configurator on a management instance has no fix ([Siemens ProductCERT, 2026-10-30](https://cert-portal.siemens.com/productcert/html/ssa-443410.html)). SSA-678870 lists 28 software entries, among them Teamcenter and the Opcenter family, none with a fix ([Siemens ProductCERT, 2026-11-10](https://cert-portal.siemens.com/productcert/html/ssa-678870.html)); neither it nor SSA-242944 addresses exploitation ([Siemens ProductCERT, 2026-11-10](https://cert-portal.siemens.com/productcert/html/ssa-242944.html)).
  299  
  300  Mitel's MISA-2026-0010 (revision 7.0, 2026-11-25) rates the flaw high (CVSS 3.1 8.1) and lists MiVoice Business, six OpenScape products, MiCollab Advanced Messaging, Performance Analytics and Interaction Recording as affected ([Mitel, 2026-10-28](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0010)).
  301  
  302  Cisco's advisory, final since version 1.15 of 2026-11-24, says proof-of-concept exploit code is available and it knows of no malicious use against Cisco products; it lists Catalyst SD-WAN, ISE, IOS XE, IOS XR and Secure Firewall as not impacted ([Cisco PSIRT, 2026-10-27](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-oct2026-node-js-Jj3SQ19u)).
  303  
  304  **Exposure:** a Siemens WinCC, UMC, TIA Administrator, PCS neo, SINEC INS, SITOP Manager, Teamcenter, Opcenter, Desigo CC, SENTRON Powermanager, Integrated PA Suite Tester, SICAM or Gridscale X system the advisories list, an Industrial Edge Management instance with Management Applications installed or a Common Configurator, a Mitel product at the versions Mitel lists, a Cisco product on the advisory's fixed-release list, such as Duo Network Gateway, Duo Authentication Proxy Local Manager for Windows, Secure Workload, a RoomOS device or a Nexus 3000 or 9000 switch running Guest Shell, below the builds Cisco lists, or an iPhone, iPad, Mac, Apple Watch, Vision Pro or Apple TV below its November release.
  305  
  306  **Defender takeaway:** install the November 2026 Apple releases on managed iPhones and iPads ([Apple, 2026-11-09](https://support.apple.com/en-us/149715)), Macs ([Apple, 2026-11-09](https://support.apple.com/en-us/149718)), Apple Watches ([Apple, 2026-11-09](https://support.apple.com/en-us/149722)), Vision Pro ([Apple, 2026-11-09](https://support.apple.com/en-us/149724)) and Apple TV ([Apple, 2026-11-13](https://support.apple.com/en-us/149721)), and the current .NET updates on every Desigo CC, SENTRON Powermanager and Integrated PA Suite Tester host; move TIA Administrator, the User Management Component, WinCC OA and Gridscale X to the fixed versions above. Where Siemens has no fix, disable Brotli at the application or proxy layer (SICAM PAS CC and SICAM SCC, WinCC V7/V8, WinCC Unified, PCS neo and the other products that list it) ([Siemens ProductCERT, 2026-10-30](https://cert-portal.siemens.com/productcert/html/ssa-045512.html)) ([Siemens ProductCERT, 2026-11-10](https://cert-portal.siemens.com/productcert/html/ssa-242944.html)); for Teamcenter, the Opcenter family and Process Preparation X use the knowledge-base mitigations SSA-678870 links, and block Brotli at the network firewall for HyperLynx, PADS and Xpedition ([Siemens ProductCERT, 2026-11-10](https://cert-portal.siemens.com/productcert/html/ssa-678870.html)); on a management instance running Common Configurator uninstall all Management Applications. Update OpenScape SBC to V11R3.4.5 ([Mitel, 2026-10-28](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0010)) and Duo Network Gateway to 3.4.2 and Nexus Guest Shell to Guestshell 4.9 ([Cisco PSIRT, 2026-10-27](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-oct2026-node-js-Jj3SQ19u)).
  307  
  308  ## Correction — 2026-11-08T13:54:43Z   … unchanged since 08fbd88231e9971af78932bea5c00a5e5298f9f9, 62 words, lines 308-312
  313  ## Update — 2026-11-12T04:21:37Z   … unchanged since 08fbd88231e9971af78932bea5c00a5e5298f9f9, 287 words, lines 313-316
  317  ## Update — 2026-11-13T03:56:37Z   … unchanged since 08fbd88231e9971af78932bea5c00a5e5298f9f9, 149 words, lines 317-320
  321  ## Update — 2026-11-15T15:04:45Z   … unchanged since 08fbd88231e9971af78932bea5c00a5e5298f9f9, 95 words, lines 321-324
  325  ## Update — 2026-11-22T14:49:25Z   … unchanged since 08fbd88231e9971af78932bea5c00a5e5298f9f9, 140 words, lines 325-328
  329  ## Update — 2026-11-29T04:40:35Z   … unchanged since 08fbd88231e9971af78932bea5c00a5e5298f9f9, 194 words, lines 329-332
  333  ## Improvement — 2026-11-29T14:52:31Z   … unchanged since 08fbd88231e9971af78932bea5c00a5e5298f9f9, 77 words, lines 333-336
  337  ## Update — 2026-12-06T14:52:43Z
  338  
  339  Cisco's advisory reached version 1.16 on 2026-12-03 with updated NX-OS fixed-release dates: for Nexus 3000 and Nexus 9000 Series switches in standalone NX-OS with Guest Shell it now lists Guestshell 4.9 or NX-OS 10.3.11, 10.5.7 and 10.7.1 (December 2026), 10.6.5 (January 2027) or 10.4.9 (February 2027), and no longer the 9.3 release that version 1.13 named ([Cisco PSIRT, 2026-10-27](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-oct2026-node-js-Jj3SQ19u)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 08fbd88231e9971af78932bea5c00a5e5298f9f9: removed [-...-], added {+...+}, @@ gives the line numbers)

@@ -8 +8 @@ discovered_at: '2026-11-07T03:58:30Z'
updated_at: [-"2026-11-29T04:40:35Z"-]{+"2026-12-06T14:52:43Z"+}
@@ -108 +108 @@ cves:
    fixed: 'Desigo CC, SENTRON Powermanager and Integrated PA Suite Tester: latest .NET security updates via Windows Update; SICAM PAS CC and SICAM SCC: no fix planned (Brotli disabled at the application or proxy layer where not required); WinCC OA V3.20.17.1 and V3.21.7, TIA Administrator V3.3.1, User Management Component V2.15.4.1, BRAUMAT and SISTAR V8.2 Update 5, INTRALOG WMS Kronos (latest V2 release), SCALANCE LPE9403 and LPE9423 (libbrotli1 1.1.0-2+deb13u1), SINEMA Remote Connect Client (.NET Desktop Runtime V8.0.33), no fix planned for the SIMATIC Profiling Tool and no fix available for the other SSA-242944 and SSA-678870 products (SSA-242944 products: Brotli disabled at the application or proxy layer, and on PCS neo an IIS request-filtering rule; SSA-678870: knowledge-base mitigations for Teamcenter and Opcenter, a firewall block of Brotli for HyperLynx, PADS and Xpedition, none listed for Innexis, Insights Hub, PAVE360 and Simcenter); Gridscale X DSA V5.4, Gridscale X PSS®E V36.8.0; Industrial Edge: Data Flow Monitoring V3.0.18, Flow Creator Configurator V1.15.1 and four further configurators, Common Configurator on Edge V2.7.2 and on a management instance no fix; Mitel: OpenScape SBC V11R3.4.5, a MiCollab Advanced Messaging patch (KB000129143) and DAKS-IoT V2.00 for OpenScape Alarm Response released, updates planned for SESAP (V2 R1.1.10), Contact Center (V12R0FR8), Performance Analytics (3.6.4), Interaction Recording (8.1) and the rest; Cisco: fixes listed in its combined advisory for Duo Network Gateway 3.4.2 and RoomOS on-premises 11.41.2.3 and 26.7.4.3, not tied to one CVE; Apple (2026-11-09): iOS and iPadOS 27.2.1 and 26.7.3, macOS Golden Gate 27.2.1, macOS Tahoe 26.7.3, macOS Sequoia 15.8.3, watchOS 27.2.1, visionOS 27.2.1, HomeView Software 27.2 (2026-11-12); Cisco Nexus 3000 and 9000 Series in standalone NX-OS (Guest Shell): Guestshell 4.9 or NX-OS [-10.3.11 (December 2026), 9.3.19,-]{+10.3.11,+} 10.5.7 and 10.7.1 {+(December 2026), 10.6.5+} (January 2027) or 10.4.9[-and 10.6.5-] (February 2027), not tied to one CVE; Apple tvOS 27.2.1 (2026-11-13)'
@@ -286,0 +287,8 @@ updates:
  {+- at: "2026-12-06T14:52:43Z"+}
{+    run_id: 2026-12-06T1406Z-audit+}
{+    type: update+}
{+    summary: >+}
{+      Cisco's advisory version 1.16 (2026-12-03) re-dates the NX-OS fixed releases for Nexus 3000 and 9000+}
{+      switches with Guest Shell (10.3.11, 10.5.7 and 10.7.1 in December 2026, 10.6.5 in January 2027,+}
{+      10.4.9 in February 2027) and no longer lists 9.3.19.+}
{+    fields: [cves, body]+}
@@ -327,0 +336,4 @@ Cisco's advisory, final at version 1.15 since 2026-11-24, lists fixed releases f

{+## Update — 2026-12-06T14:52:43Z+}

{+Cisco's advisory reached version 1.16 on 2026-12-03 with updated NX-OS fixed-release dates: for Nexus 3000 and Nexus 9000 Series switches in standalone NX-OS with Guest Shell it now lists Guestshell 4.9 or NX-OS 10.3.11, 10.5.7 and 10.7.1 (December 2026), 10.6.5 (January 2027) or 10.4.9 (February 2027), and no longer the 9.3 release that version 1.13 named ([Cisco PSIRT, 2026-10-27](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-oct2026-node-js-Jj3SQ19u)).+}

# review entries/2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws.md against bdc1ea148a9830f045f877004ffe840eeeb6ab50 for 2026-12-13T1406Z-audit: current state and every change whole; collapsed: sources 25/30, evidence 11/11, updates 10/11, sections 10/11 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "NGINX nginx2root: five unauthenticated memory-corruption flaws (CVE-2026-123007 and CVE-2026-123633 in HTTP/2, CVE-2026-121810 in HTTP/3, CVE-2026-123634 in the resolver, CVE-2026-113425 in the mail proxy) can lead to code execution as the worker process; fixed in nginx 1.31.9 and 1.30.7 and NGINX Plus 37.3.0.1 and 37.0.8.1, Rapid7 proof of concept public, exploitation unconfirmed (CVSS 4.0 9.2)"
    5  headline: "nginx2root: five unauthenticated flaws reach worker RCE, Rapid7 PoC public; update to 1.31.11, 1.30.9, Plus 37.3.2.1"
    6  summary: >
    7    F5 and the nginx project fixed five memory-corruption flaws in the nginx data plane on 2026-11-18, two in HTTP/2 and one each in HTTP/3, the resolver and the mail proxy, which CERT-EU says can lead to unauthenticated code execution with the privileges of the worker process; NCSC-NL scores all five CVSS 4.0 9.2, NCSC.ch and Wiz the two HTTP/2 flaws and Rapid7 CVE-2026-123007. The memory-corruption fixes are in nginx 1.31.9 and 1.30.7 and NGINX Plus 37.3.0.1 and 37.0.8.1, nginx 1.31.10, 1.30.8 and NGINX Plus 37.3.1.1 and 37.0.9.1 add a fix for one CPU-exhaustion flaw, nginx 1.31.11 and 1.30.9 and NGINX Plus 37.3.2.1 and 37.0.10.1 fix six further worker-process flaws, and NGINX Plus R33 to R36 have no update. Rapid7 published a proof of concept for CVE-2026-123007, CERT-EU reports no exploitation while Singapore's CSA says the flaw is reportedly being actively exploited without naming a source, and NCSC.ch, CERT-EU, CERT.at and NCSC-NL issued warnings; Unit 42 reached pre-authentication code execution through CVE-2026-123633 as the worker user in a lab, on a non-default configuration and with a separate memory leak that F5 has not given a CVE. Palo Alto Networks lists PAN-OS and Panorama with HTTP/2 enabled as affected, Veeam lists its 13.1 Software and Infrastructure Appliances (fixed through Veeam Updater), Cisco lists Catalyst Center, Identity Services Engine 3.5, Nexus 3000 and 9000 in standalone NX-OS mode, Intersight and 28 other products with fixes dated November 2026 to December 2027 or still to be determined, Siemens (as of 2026-11-22) and Synology (as of 2026-12-09) list products with fixes pending or none, and Fortinet confirms FortiOS, FortiProxy, FortiMail, FortiManager, FortiAnalyzer, FortiADC, FortiWeb and FortiSIEM not impacted while 29 product names, FortiAuthenticator among them, remain under investigation.
    8  discovered_at: "2026-11-19T05:12:00Z"
    9  updated_at: "2026-12-13T15:29:53Z"
   10  event_date: "2026-11-18"
   11  run_id: 2026-11-19T0355Z-intel
   12  priority: high
   13  immediate_action: null
   14  tags: [vulnerabilities, rce, pre-auth, poc-public, patch-available]
   15  regions: [global]
   16  sectors: [technology]
   17  entities: ["product:f5-nginx-open-source", "product:f5-nginx-plus", "product:veeam-software-appliance", "product:palo-alto-networks-pan-os", "product:palo-alto-networks-panorama", "product:cisco-identity-services-engine", "product:cisco-nx-os-software", "product:siemens-industrial-edge", "product:cisco-unified-contact-center-express", "product:cisco-finesse", "product:synology-diskstation-manager-dsm", "product:hpe-networking-central-on-premises", "product:hpe-networking-private-5g-management-dashboard", "product:hpe-aruba-networking-aos-cx", "product:hpe-aruba-networking-sd-wan-orchestrator", "product:zimbra-collaboration"]
   18  techniques: [T1190, T1059.004, T1499.004, T1068, T1611]
   19  affected_products: ["NGINX Open Source", "NGINX Plus", "Palo Alto Networks PAN-OS", "Palo Alto Networks Panorama", "Cisco Identity Services Engine", "Cisco NX-OS Software", "Siemens Industrial Edge", "Cisco Intersight", "Cisco Unified Contact Center Express", "Cisco Finesse", "Synology DiskStation Manager (DSM)", "Veeam Software Appliance", "Veeam Infrastructure Appliance", "HPE Networking Central On-Premises", "HPE Networking Private 5G Management Dashboard", "HPE Aruba Networking AOS-CX", "HPE Aruba Networking SD-WAN Orchestrator", "Zimbra Collaboration Suite"]
   20  cves:
   21    - id: CVE-2026-123007
   22      cvss: "9.2 (CVSS 4.0)"
   23      epss: null
   24      type: memory-corruption
   25      vector: zero-click
   26      auth: pre-auth
   27      status: [poc-public, patch-available]
   28      affected: "NGINX Open Source 1.9.5 to 1.31.8 with HTTP/2 enabled; NGINX Plus 37.1.0 to before 37.3.0.1 and 37.0.0 to before 37.0.8.1; NGINX Plus R34 to R36; Veeam Software Appliance and Infrastructure Appliance 13.1"
   29      fixed: "nginx 1.31.9 and 1.30.7; NGINX Plus 37.3.0.1 and 37.0.8.1; none for NGINX Plus R34 to R36; Veeam Updater package for the 13.1 appliances since 2026-11-25"
   30    - id: CVE-2026-123633
   31      cvss: "9.2 (CVSS 4.0)"
   32      epss: null
   33      type: memory-corruption
   34      vector: zero-click
   35      auth: pre-auth
   36      status: [patch-available]
   37      affected: "NGINX Open Source 1.19.7 to 1.31.8 with HTTP/2 enabled; NGINX Plus before 37.2.0.1 and 37.0.7.1 and R34 to R36; Veeam Software Appliance and Infrastructure Appliance 13.1"
   38      fixed: "nginx 1.31.9 and 1.30.7; NGINX Plus 37.2.0.1 and 37.0.7.1 or later (per CERT.at, 37.3.0.1 and 37.0.8.1 carry the fixes for four of the five); none for NGINX Plus R34 to R36; Veeam Updater package for the 13.1 appliances since 2026-11-25"
   39    - id: CVE-2026-123634
   40      cvss: "9.2 (CVSS 4.0)"
   41      epss: null
   42      type: memory-corruption
   43      vector: zero-click
   44      auth: pre-auth
   45      status: [patch-available]
   46      affected: "NGINX Open Source 0.6.18 to 1.31.8 using the resolver; NGINX Plus before the builds that carry the fix (the F5 release notes give no ranges)"
   47      fixed: "nginx 1.31.9 and 1.30.7; NGINX Plus 37.3.0.1 and 37.0.8.1 (F5 NGINX Plus release notes)"
   48    - id: CVE-2026-121810
   49      cvss: "9.2 (CVSS 4.0)"
   50      epss: null
   51      type: memory-corruption
   52      vector: zero-click
   53      auth: pre-auth
   54      status: [patch-available]
   55      affected: "NGINX Open Source 1.25.0 to 1.31.8 with HTTP/3; NGINX Plus before 37.3.0.1 and 37.0.8.1 and R34 to R36"
   56      fixed: "nginx 1.31.9 and 1.30.7; NGINX Plus 37.3.0.1 and 37.0.8.1; none for NGINX Plus R34 to R36"
   57    - id: CVE-2026-113425
   58      cvss: "9.2 (CVSS 4.0)"
   59      epss: null
   60      type: memory-corruption
   61      vector: zero-click
   62      auth: pre-auth
   63      status: [patch-available]
   64      affected: "NGINX Open Source 0.5.33 to 1.31.8 with the mail proxy; NGINX Plus 37.1.0 to 37.2.0, 37.0.0 to 37.0.7 and R33 to R36 per CERT.at"
   65      fixed: "nginx 1.31.9 and 1.30.7; NGINX Plus 37.3.0.1 and 37.0.8.1; none for NGINX Plus R33 to R36"
   66    - id: CVE-2026-118899
   67      cvss: "8.7 (CVSS 4.0)"
   68      epss: null
   69      type: null
   70      vector: zero-click
   71      auth: pre-auth
   72      status: [patch-available]
   73      affected: "NGINX Open Source 1.13.0 to 1.31.8 (infinite loop while reading a client request body over TLS 1.3)"
   74      fixed: "nginx 1.31.9 and 1.30.7"
   75    - id: CVE-2026-120967
   76      cvss: "6.3 (CVSS 4.0)"
   77      epss: null
   78      type: auth-bypass
   79      vector: zero-click
   80      auth: pre-auth
   81      status: [patch-available]
   82      affected: "NGINX Open Source 1.25.5 to 1.31.8 using client certificate validation in the stream module (SNI bypass)"
   83      fixed: "nginx 1.31.9 and 1.30.7"
   84    - id: CVE-2026-125283
   85      cvss: "6.9 (CVSS 4.0)"
   86      epss: null
   87      type: memory-corruption
   88      vector: zero-click
   89      auth: pre-auth
   90      status: [patch-available]
   91      affected: "NGINX Open Source 0.9.6 to 1.31.8 using alias with try_files (buffer overflow)"
   92      fixed: "nginx 1.31.9 and 1.30.7"
   93    - id: CVE-2026-123640
   94      cvss: "6.9 (CVSS 4.0)"
   95      epss: null
   96      type: null
   97      vector: zero-click
   98      auth: pre-auth
   99      status: [patch-available]
  100      affected: "NGINX Open Source 1.15.2 to 1.31.8 using the stream ssl_preread module (insufficient validation)"
  101      fixed: "nginx 1.31.9 and 1.30.7"
  102    - id: CVE-2026-132779
  103      cvss: null
  104      epss: null
  105      type: dos
  106      vector: zero-click
  107      auth: pre-auth
  108      status: [patch-available]
  109      affected: "NGINX Open Source 1.21.4 to 1.31.9 with ssl_early_data configured; NGINX Plus builds before 37.3.1.1 and 37.0.9.1 (R33 to R36 not stated)"
  110      fixed: "nginx 1.31.10 and 1.30.8; NGINX Plus 37.3.1.1 and 37.0.9.1"
  111    - id: CVE-2026-120993
  112      cvss: "6.9 (CVSS 4.0)"
  113      epss: null
  114      type: null
  115      vector: zero-click
  116      auth: pre-auth
  117      status: [patch-available]
  118      affected: "NGINX Open Source mainline 1.31.4 to 1.31.8 using PROXY protocol version 2 (NULL pointer dereference)"
  119      fixed: "nginx 1.31.9"
  120  sources:
        … 20 sources record(s) unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, lines 121-200
  201    - url: "https://docs.nginx.com/nginx/releases/"
  202      publisher: "F5 NGINX Plus release notes"
  203      date: "2026-12-09"
  204      role: corroborating
  205    - url: "https://nginx.org/en/CHANGES"
  206      publisher: "nginx.org changes"
  207      date: "2026-12-09"
  208      role: corroborating
  209    - url: "https://nginx.org/en/CHANGES-1.30"
  210      publisher: "nginx.org changes (1.30 branch)"
  211      date: "2026-12-09"
  212      role: corroborating
  213    - url: "https://www.synology.com/en-global/support/security/Synology_SA_26_20"
  214      publisher: "Synology (security advisory SA-26:20)"
  215      date: "2026-12-09"
  216      role: corroborating
        … 5 sources record(s) unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, lines 217-236
  237    - url: "https://asec.ahnlab.com/en/96989/"
  238      publisher: "AhnLab ASEC"
  239      date: "2026-12-06"
  240      role: corroborating
  241  closed_sources: []
  242  evidence:
        … 11 evidence record(s) unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, lines 243-275
  276  verification: multi-source
  277  sourcing_note: >
  278    nginx.org carries the per-flaw vulnerable ranges and the fixed releases, but its advisories page is a living listing with no dateline, so the 2026-11-18 date comes from the other sources; F5's K-articles are not publicly readable, so the NGINX Plus fixed builds and the unfixed R-releases come from Rapid7, Wiz and CERT.at, which differ on the R-release range: Wiz gives R33 for CVE-2026-123633 and CVE-2026-123007, CERT-EU and CERT.at give R34 to R36 for them (Rapid7 does so for CVE-2026-123007), and CERT.at gives R33 only for CVE-2026-113425; for CVE-2026-123634 the F5 NGINX Plus release notes list the fix in 37.3.0.1 and 37.0.8.1 but give no affected ranges. CERT-EU quotes a score of 8.1 for the flaws and NCSC.ch, NCSC-NL and Rapid7 CVSS 4.0 9.2. Xint's first-affected releases for the resolver and mail-proxy flaws differ from nginx.org's. Rapid7's exploit is for CVE-2026-123007 only; Wiz did not publish its exploits, and Xint reports code execution for the flaws it found.
  279  confidence: high
  280  references: ["2026-10-20/nginx-three-unauth-heap-corruption-flaws-fixed-1-30-6", "2026-06-19/cve-2026-42530-cve-2026-42055-nginx-http-3-quic-use-after-fr"]
  281  deep_dive: false
  282  deep_dive_category: null
  283  org_triage: null
  284  classification:
  285    reliability: A
  286    credibility: 1
  287  watchlist_hit: false
  288  actions:
  289    - "Update every internet-facing nginx to 1.31.11 or 1.30.9 (NGINX Plus to 37.3.2.1 or 37.0.10.1) and restart the process, because a reload does not replace the running executable, earlier builds leave later-fixed flaws open and five unauthenticated flaws reach code execution as the worker with Rapid7's proof of concept for one of them public."
  290    - "On every Veeam Software Appliance and Infrastructure Appliance 13.1 install the Veeam Updater package now instead of waiting for the automatic Sunday 14:00 install, and limit TCP 443 to trusted networks until then, because Veeam lists both as affected by the two HTTP/2 flaws and HTTP/2 cannot be disabled on them."
  291    - "Update Synology DSM 7.4 to 7.4.1-90080-2 or above, DSM 7.3 to 7.3.2-86009-6, DSM 7.2.2 to 7.2.2-72806-11, DSM 7.2.1 to 7.2.1-69057-14, DSM 7.1 to 7.1.1-42962-10, DSM 6.2 to 6.2.4-25556-9, BeeStation OS 1.5 to 1.5.6-68000 and APM 2.0, 1.2, 1.1 and 1.0 to 2.0.2-88107 (Synology recommends 7.3.2-86009-6 or above on DSM 7.2.x), and on DSM Enterprise 1.0, where the fix is still listed as ongoing, turn HTTP/2 off under Control Panel, Network, Connectivity, because CVE-2026-123007 affects DSM with HTTP/2 enabled."
  292  updates:
  293  … 2026-11-21T04:37:47Z update: Four vendors published product impact for the nginx flaws: Palo Alto Networks lists PAN-OS and Panorama with HTTP/2 enabled (three fixed builds out, three due 2026-11-23, HTTP/2 off as workaround), Cisco lists NX-OS and ISE 3.5 among affected products, Siemens Industrial Edge has no fix, and Fortinet is still investigating. None reports exploitation.
  302  … 2026-11-22T04:34:41Z update: Cisco's advisory, now at version 1.1, moves UCS Director to affected and adds Unified Contact Center Express, Finesse and other products with fixes dated November 2026 to February 2027 or still to be determined; Synology lists DSM as affected with fixed builds for 7.4 and 7.3; Fortinet confirms FortiOS, FortiProxy and FortiMail not impacted while 51 product names stay under investigation; and Ubuntu publishes USN-9159-1.
  312  … 2026-11-22T14:55:42Z correction: Siemens lists five Industrial Edge device products as affected, with Industrial Edge Hub and the Management products not affected; Rapid7 says only that its exploit runs with the nginx worker's permissions.
  320  … 2026-11-23T04:35:59Z improvement: nginx.org and Fortinet list ten flaws fixed in nginx 1.31.9 and 1.30.7, five more than the entry's five: a TLS 1.3 request-body infinite loop rated major, an SNI bypass of client certificate validation in the stream module, a stream ssl_preread validation flaw, an alias and try_files buffer overflow, and a PROXY protocol version 2 NULL dereference in the 1.31 mainline; the fixed releases and the update action are unchanged.
  330  … 2026-11-26T05:07:20Z update: Unit 42 reached pre-authentication code execution through CVE-2026-123633 as the worker user in a two-VM lab, on a non-default configuration and chained with a memory leak F5 has not given a CVE, and publishes the exposure test and a log signal. Palo Alto Networks released its last three PAN-OS fixed builds and cleared 11.1 and 10.2, and Cisco's advisory, now at version 1.5, rates the flaws High and changes several product statuses and fixed releases.
  339  … 2026-11-27T04:55:00Z update: nginx 1.31.10 and 1.30.8 (2026-11-23) and NGINX Plus 37.3.1.1 and 37.0.9.1 fix a further flaw, CPU exhaustion when ssl_early_data is on (CVE-2026-132779), so the update target moves; Veeam lists its 13.1 Software and Infrastructure Appliances as affected by the two HTTP/2 flaws with a fix through Veeam Updater since 2026-11-25, and GitLab's Linux package carries nginx 1.31.9.
  348  … 2026-11-28T04:51:23Z update: Cisco's advisory, now at version 1.6 of 2026-11-27, also lists Crosswork Hierarchical Controller, Secure Endpoint Private Cloud Appliance, Intersight, UCS Fabric Interconnect and Optical Network Controller and no longer names NextFusion Platform; Fortinet now clears FortiADC, FortiWeb and FortiSIEM as well, keeps 29 product names under investigation and says it remediated FortiVoice Cloud and FortiEdge Cloud; Synology's revisions updated APM's fix status to 2.0.2-88107.
  358  … 2026-12-02T05:17:38Z update: HPE Networking's bulletin HPESBNW05199 lists Central On-Premises (fix to be determined), the Private 5G Management Dashboard (fixed in 1.25.2.3), ArubaOS-CX 10.17 and 10.18 with gNMI enabled (fix to be determined) and SD-WAN Orchestrator (nginx package update) as embedding the vulnerable HTTP/2 stack, and knows of no exploit code against its products.
  367  … 2026-12-02T19:15:56Z update: Zimbra's release notes for ZCS 10.1.22 of 2026-12-02 list patches it calls NGINX2Root for the bundled NGINX proxy under five CVE ids: CVE-2026-97629 is one that nginx.org lists as a TLS session ticket flaw fixed earlier in 1.30.6 and 1.31.7, and the row lists neither the HTTP/3 flaw nor the resolver flaw of the five above.
  376  … 2026-12-06T14:51:52Z update: Cisco's advisory version 1.9 (2026-12-03) moves UCS Director to not affected and adds Intersight, and Singapore's CSA says CVE-2026-123007 is reportedly being actively exploited without naming a source, so exploitation is unconfirmed rather than unreported. Veeam's KB4976 was published on 2026-11-20. Unit 42's remark on connection pressure from HTTP/2 left on elsewhere is no longer repeated in the Defender takeaway, and the nginx 1.31.10 and 1.30.8 release date and the CERT.at translation note are left to their citations.
  387    - at: "2026-12-13T15:29:53Z"
  388      run_id: 2026-12-13T1406Z-audit
  389      type: update
  390      summary: >
  391        nginx 1.31.11 and 1.30.9 and NGINX Plus 37.3.2.1 and 37.0.10.1, all of 2026-12-09, fix six further
  392        worker-process flaws, so they are the current update target. AhnLab ASEC maps the error-log traces
  393        of all five nginx2root flaws and the access-log trace of CVE-2026-123007, and reproduced worker
  394        command execution for two of the five. Synology's revision of 2026-12-09 adds a DSM 6.2 fix
  395        (6.2.4-25556-9).
  396      fields: [actions, body, headline, sources, summary]
  397  migrated_from: null
  398  ---
  399  
  400  F5 and the nginx project published the nginx2root fixes ([nginx.org, 2026-11-18](https://nginx.org/en/security_advisories.html)); CERT-EU counts five vulnerabilities, all able to lead to unauthenticated code execution with the privileges of the NGINX worker process ([CERT-EU, 2026-11-18](https://cert.europa.eu/publications/security-advisories/2026-022/)). CVE-2026-123007 is an HTTP/2 flow-control overflow: cancelling queued response data makes nginx use an invalid length when copying a later response ([Rapid7, 2026-11-18](https://www.rapid7.com/blog/post/ve-cve-2026-123007-critical-nginx-http-2-integer-underflow-leads-to-rce-fixed)), and Wiz demonstrated code execution on nginx serving ordinary static files ([Wiz Research, 2026-11-18](https://www.wiz.io/blog/nginx-http2-rce-vulnerabilities)).
  401  
  402  Rapid7 published a working proof of concept for CVE-2026-123007 against nginx 1.31.8; the exploit needs about 128 GB of HTTP/2 traffic and likely fails with concurrent clients ([Rapid7, 2026-11-18](https://www.rapid7.com/blog/post/ve-cve-2026-123007-critical-nginx-http-2-integer-underflow-leads-to-rce-fixed); [Rapid7 repository, 2026-11-18](https://github.com/sfewer-r7/CVE-2026-123007)). CERT-EU reports no exploitation in the wild and NCSC.ch rates exploitation unknown with a proof of concept available ([CERT-EU, 2026-11-18](https://cert.europa.eu/publications/security-advisories/2026-022/); [NCSC.ch, 2026-11-18](https://security-hub.ncsc.admin.ch/#/posts/13203)), while Singapore's CSA says CVE-2026-123007 is reportedly being actively exploited without naming a source ([CSA, 2026-11-26](https://www.csa.gov.sg/alerts-and-advisories/alerts/al-2026-168/)).
  403  
  404  The memory-corruption fixes are in nginx 1.31.9 and 1.30.7 ([nginx.org, 2026-11-18](https://nginx.org/en/security_advisories.html)); nginx 1.31.10 and 1.30.8 add a fix for CPU exhaustion when ssl_early_data is on (CVE-2026-132779, affecting 1.21.4 to 1.31.9 per [nginx.org, 2026-11-27](https://nginx.org/en/security_advisories.html)), as do NGINX Plus 37.3.1.1 and 37.0.9.1 ([nginx.org, 2026-11-23](https://nginx.org/en/CHANGES); [nginx.org, 2026-11-23](https://nginx.org/en/CHANGES-1.30); [F5 NGINX Plus release notes, 2026-11-23](https://docs.nginx.com/nginx/releases/)). CERT.at lists NGINX Plus 37.3.0.1 and 37.0.8.1 as fixing four of the five (CVE-2026-123007, CVE-2026-121810, CVE-2026-123633 and CVE-2026-113425); it also says 37.2.0.1 and 37.0.7.1 already carry the fix for CVE-2026-123633 but stay affected by CVE-2026-123007 and CVE-2026-121810, and NGINX Plus R33 to R36 have no update ([CERT.at, 2026-11-18](https://www.cert.at/de/warnungen/2026/11/kritische-sicherheitslucken-in-nginx-plus-und-nginx-open-source-updates-verfugbar)).
  405  
  406  **Exposure:** an nginx build from the first affected release of each flaw (1.9.5, 1.19.7, 0.6.18, 1.25.0 and 0.5.33) up to 1.31.8 whose configuration uses the feature: an HTTP/2 or HTTP/3 listener, the resolver with variable proxy_pass destinations plus mirror or SSI, or the mail proxy with auth_http ([nginx.org, 2026-11-18](https://nginx.org/en/security_advisories.html); [Xint, 2026-11-18](https://xint.io/blog/nginx2root-remote-code-execution)). A distribution backport can fix a flaw without changing the version nginx -v reports ([Xint, 2026-11-18](https://xint.io/blog/nginx2root-remote-code-execution)). Veeam Software Appliance and Infrastructure Appliance 13.1 are affected by the two HTTP/2 flaws and cannot disable HTTP/2; Veeam ships the fix through Veeam Updater ([Veeam, 2026-11-20](https://www.veeam.com/kb4976)). GitLab's Linux package and Docker images carry nginx 1.31.9 from 19.6.2, 19.5.9 and 19.4.11 ([GitLab, 2026-11-25](https://docs.gitlab.com/releases/patches/patch-release-gitlab-19-6-2-released/)).
  407  
  408  **Detection:** process-creation or audit telemetry for any program started by the worker's user, since a normal nginx worker runs no external programs and that is the clearest sign of success; worker exits and core dumps in the error log mark attempts, not successes ([Xint, 2026-11-18](https://xint.io/blog/nginx2root-remote-code-execution); [CERT-EU, 2026-11-18](https://cert.europa.eu/publications/security-advisories/2026-022/)).
  409  
  410  **Triage:** a large upload is a legitimate cause of an inbound-heavy connection and workers crash for unrelated reasons, so a program started by the worker is the discriminator, not the traffic shape alone ([Xint, 2026-11-18](https://xint.io/blog/nginx2root-remote-code-execution)).
  411  
  412  **Defender takeaway:** update and restart nginx, because a configuration reload does not replace the running executable; disabling HTTP/2 on exposed listeners blocks only the two HTTP/2 flaws ([Xint, 2026-11-18](https://xint.io/blog/nginx2root-remote-code-execution)), and Xint gives interim measures for the others: a fixed upstream group in place of request-time DNS lookups for CVE-2026-123634, no QUIC listeners for CVE-2026-121810 and bound or firewalled mail listeners for CVE-2026-113425 ([Xint, 2026-11-18](https://xint.io/blog/nginx2root-remote-code-execution)). An empty execution-audit result after the update cannot rule out an earlier compromise, and Xint chained CVE-2026-123007 with a separate Linux kernel SCTP flaw, unpatched when it published, to reach root on the host and escape a Docker container; hosts that do not use SCTP can block the module from loading ([Xint, 2026-11-18](https://xint.io/blog/nginx2root-remote-code-execution)).
  413  
  414  ## Update — 2026-11-21T04:37:47Z   … unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, 242 words, lines 414-419
  420  ## Update — 2026-11-22T04:34:41Z   … unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, 234 words, lines 420-423
  424  ## Correction — 2026-11-22T14:55:42Z   … unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, 73 words, lines 424-427
  428  ## Improvement — 2026-11-23T04:35:59Z   … unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, 160 words, lines 428-431
  432  ## Update — 2026-11-26T05:07:20Z   … unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, 386 words, lines 432-437
  438  ## Update — 2026-11-27T04:55:00Z   … unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, 285 words, lines 438-443
  444  ## Update — 2026-11-28T04:51:23Z   … unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, 165 words, lines 444-449
  450  ## Update — 2026-12-02T05:17:38Z   … unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, 149 words, lines 450-453
  454  ## Update — 2026-12-02T19:15:56Z   … unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, 80 words, lines 454-457
  458  ## Update — 2026-12-06T14:51:52Z   … unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, 83 words, lines 458-461
  462  ## Update — 2026-12-13T15:29:53Z
  463  
  464  nginx 1.31.11 and 1.30.9, both dated 2026-12-09, fix six further worker-process flaws: a use-after-free when a subrequest is created while the request body is being discarded (CVE-2026-137663), a segmentation fault with TLSv1.3 when a connection moves to keepalive with a pending write (CVE-2026-141128), a buffer overflow with the "underscores_in_headers" directive when proxying a crafted request to FastCGI, SCGI or uwsgi backends (CVE-2026-141132), disclosure of uninitialized worker memory through the $document_root variable when "root" or "alias" use variables that can hold null characters (CVE-2026-141133), a use-after-free with HTTP/3 and OCSP stapling or "ssl_ocsp" (CVE-2026-141135), and a buffer overflow when the mp4 module processes a crafted file (CVE-2026-141138) ([nginx.org, 2026-12-09](https://nginx.org/en/CHANGES); [nginx.org, 2026-12-09](https://nginx.org/en/CHANGES-1.30)). NGINX Plus PLS.37.3.2.1 and PLS.37.0.10.1, also of 2026-12-09, are security releases with the same six fixes ([F5 NGINX Plus release notes, 2026-12-09](https://docs.nginx.com/nginx/releases/)). The release notes do not mention exploitation. Synology revised SA-26:20 on 2026-12-09 to list DSM 6.2 as fixed in 6.2.4-25556-9, while DSM Enterprise 1.0 is still listed as ongoing ([Synology, 2026-12-09](https://www.synology.com/en-global/support/security/Synology_SA_26_20)).
  465  
  466  AhnLab ASEC maps what the five nginx2root flaws leave in the logs. For CVE-2026-123007 the access log shows many HEAD requests answered with 206 Partial Content from one address during the memory-leak phase, and the error log shows workers ending on signal 6, with SIGCHLD lines naming the PID of a shell-started child at notice, info or debug level; for the HTTP/2 use-after-free and the HTTP/3 flaw, a "worker_connections are not enough, reusing connections" warning followed by a worker ending on signal 11; for the resolver flaw, a "could not cancel … resolving" alert, then "http request count is zero while closing request" and signal 11; for the mail proxy flaw, only signal 11 in the error log and a kernel segfault record ([AhnLab ASEC, 2026-12-06](https://asec.ahnlab.com/en/96989/)). AhnLab reproduced worker command execution for CVE-2026-123007 and the mail proxy flaw, and only worker crashes for the other three with the public proofs of concept; it puts the worker's process lineage first, since a standard worker runs no external programs, and says success is hard to judge from application logs alone ([AhnLab ASEC, 2026-12-06](https://asec.ahnlab.com/en/96989/)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain bdc1ea148a9830f045f877004ffe840eeeb6ab50: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -5 +5 @@ title: "NGINX nginx2root: five unauthenticated memory-corruption flaws (CVE-2026
… unauthenticated flaws reach worker RCE, Rapid7 PoC public; update to [-1.31.10, 1.30.8,-]{+1.31.11, 1.30.9,+} Plus [-37.3.1.1"-]{+37.3.2.1"+}
@@ -7 +7 @@ summary: >
… 37.3.1.1 and 37.0.9.1 add a fix for one CPU-exhaustion flaw, {+nginx 1.31.11 and 1.30.9 and NGINX Plus 37.3.2.1 and 37.0.10.1 fix six further worker-process flaws,+} and NGINX Plus R33 to R36 have no update. Rapid7 … 2026 to December 2027 or still to be determined, Siemens {+(as of 2026-11-22)+} and Synology {+(as of 2026-12-09)+} list products with fixes pending or none, and Fortinet confirms …
@@ -9 +9 @@ discovered_at: "2026-11-19T05:12:00Z"
updated_at: [-"2026-12-06T14:51:52Z"-]{+"2026-12-13T15:29:53Z"+}
@@ -200,0 +201,16 @@ sources:
  {+- url: "https://docs.nginx.com/nginx/releases/"+}
{+    publisher: "F5 NGINX Plus release notes"+}
{+    date: "2026-12-09"+}
{+    role: corroborating+}
{+  - url: "https://nginx.org/en/CHANGES"+}
{+    publisher: "nginx.org changes"+}
{+    date: "2026-12-09"+}
{+    role: corroborating+}
{+  - url: "https://nginx.org/en/CHANGES-1.30"+}
{+    publisher: "nginx.org changes (1.30 branch)"+}
{+    date: "2026-12-09"+}
{+    role: corroborating+}
{+  - url: "https://www.synology.com/en-global/support/security/Synology_SA_26_20"+}
{+    publisher: "Synology (security advisory SA-26:20)"+}
{+    date: "2026-12-09"+}
{+    role: corroborating+}
@@ -220,0 +237,4 @@ sources:
  {+- url: "https://asec.ahnlab.com/en/96989/"+}
{+    publisher: "AhnLab ASEC"+}
{+    date: "2026-12-06"+}
{+    role: corroborating+}
@@ -269 +289 @@ actions:
  - "Update every internet-facing nginx to [-1.31.10-]{+1.31.11+} or [-1.30.8-]{+1.30.9+} (NGINX Plus to [-37.3.1.1-]{+37.3.2.1+} or [-37.0.9.1)-]{+37.0.10.1)+} and restart the process, because a reload does not replace the running executable, [-1.31.9 and 1.30.7-]{+earlier builds+} leave [-the ssl_early_data CPU-exhaustion flaw-]{+later-fixed flaws+} open and five unauthenticated flaws reach code execution as the …
@@ -271 +291 @@ actions:
… to 7.2.2-72806-11, DSM 7.2.1 to 7.2.1-69057-14, DSM 7.1 to 7.1.1-42962-10, {+DSM 6.2 to 6.2.4-25556-9,+} BeeStation OS 1.5 to 1.5.6-68000 and APM 2.0, 1.2, 1.1 …
@@ -366,0 +387,10 @@ updates:
  {+- at: "2026-12-13T15:29:53Z"+}
{+    run_id: 2026-12-13T1406Z-audit+}
{+    type: update+}
{+    summary: >+}
{+      nginx 1.31.11 and 1.30.9 and NGINX Plus 37.3.2.1 and 37.0.10.1, all of 2026-12-09, fix six further+}
{+      worker-process flaws, so they are the current update target. AhnLab ASEC maps the error-log traces+}
{+      of all five nginx2root flaws and the access-log trace of CVE-2026-123007, and reproduced worker+}
{+      command execution for two of the five. Synology's revision of 2026-12-09 adds a DSM 6.2 fix+}
{+      (6.2.4-25556-9).+}
{+    fields: [actions, body, headline, sources, summary]+}
@@ -430,0 +461,6 @@ Cisco's advisory is at version 1.9 of 2026-12-03: it changes UCS Director from a

{+## Update — 2026-12-13T15:29:53Z+}

{+nginx 1.31.11 and 1.30.9, both dated 2026-12-09, fix six further worker-process flaws: … (163 words, whole in the current state above) … 6.2.4-25556-9, while DSM Enterprise 1.0 is still listed as ongoing ([Synology, 2026-12-09](https://www.synology.com/en-global/support/security/Synology_SA_26_20)).+}

{+AhnLab ASEC maps what the five nginx2root flaws leave in the logs. … (181 words, whole in the current state above) … success is hard to judge from application logs alone ([AhnLab ASEC, 2026-12-06](https://asec.ahnlab.com/en/96989/)).+}

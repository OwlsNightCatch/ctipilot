# review entries/2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws.md against 08fbd88231e9971af78932bea5c00a5e5298f9f9 for 2026-12-06T1406Z-audit: current state and every change whole; collapsed: evidence 10/11, updates 9/10, sections 8/10 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "NGINX nginx2root: five unauthenticated memory-corruption flaws (CVE-2026-123007 and CVE-2026-123633 in HTTP/2, CVE-2026-121810 in HTTP/3, CVE-2026-123634 in the resolver, CVE-2026-113425 in the mail proxy) can lead to code execution as the worker process; fixed in nginx 1.31.9 and 1.30.7 and NGINX Plus 37.3.0.1 and 37.0.8.1, Rapid7 proof of concept public, exploitation unconfirmed (CVSS 4.0 9.2)"
    5  headline: "nginx2root: five unauthenticated flaws reach worker RCE, Rapid7 PoC public; update to 1.31.10, 1.30.8, Plus 37.3.1.1"
    6  summary: >
    7    F5 and the nginx project fixed five memory-corruption flaws in the nginx data plane on 2026-11-18, two in HTTP/2 and one each in HTTP/3, the resolver and the mail proxy, which CERT-EU says can lead to unauthenticated code execution with the privileges of the worker process; NCSC-NL scores all five CVSS 4.0 9.2, NCSC.ch and Wiz the two HTTP/2 flaws and Rapid7 CVE-2026-123007. The memory-corruption fixes are in nginx 1.31.9 and 1.30.7 and NGINX Plus 37.3.0.1 and 37.0.8.1, nginx 1.31.10, 1.30.8 and NGINX Plus 37.3.1.1 and 37.0.9.1 add a fix for one CPU-exhaustion flaw, and NGINX Plus R33 to R36 have no update. Rapid7 published a proof of concept for CVE-2026-123007, CERT-EU reports no exploitation while Singapore's CSA says the flaw is reportedly being actively exploited without naming a source, and NCSC.ch, CERT-EU, CERT.at and NCSC-NL issued warnings; Unit 42 reached pre-authentication code execution through CVE-2026-123633 as the worker user in a lab, on a non-default configuration and with a separate memory leak that F5 has not given a CVE. Palo Alto Networks lists PAN-OS and Panorama with HTTP/2 enabled as affected, Veeam lists its 13.1 Software and Infrastructure Appliances (fixed through Veeam Updater), Cisco lists Catalyst Center, Identity Services Engine 3.5, Nexus 3000 and 9000 in standalone NX-OS mode, Intersight and 28 other products with fixes dated November 2026 to December 2027 or still to be determined, Siemens and Synology list products with fixes pending or none, and Fortinet confirms FortiOS, FortiProxy, FortiMail, FortiManager, FortiAnalyzer, FortiADC, FortiWeb and FortiSIEM not impacted while 29 product names, FortiAuthenticator among them, remain under investigation.
    8  discovered_at: "2026-11-19T05:12:00Z"
    9  updated_at: "2026-12-06T14:51:52Z"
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
  121    - url: "https://nginx.org/en/security_advisories.html"
  122      publisher: "nginx.org security advisories"
  123      date: "2026-11-18"
  124      role: primary
  125    - url: "https://www.rapid7.com/blog/post/ve-cve-2026-123007-critical-nginx-http-2-integer-underflow-leads-to-rce-fixed"
  126      publisher: "Rapid7"
  127      date: "2026-11-18"
  128      role: corroborating
  129    - url: "https://www.wiz.io/blog/nginx-http2-rce-vulnerabilities"
  130      publisher: "Wiz Research"
  131      date: "2026-11-18"
  132      role: corroborating
  133    - url: "https://xint.io/blog/nginx2root-remote-code-execution"
  134      publisher: "Xint"
  135      date: "2026-11-18"
  136      role: corroborating
  137    - url: "https://github.com/sfewer-r7/CVE-2026-123007"
  138      publisher: "Rapid7 proof-of-concept repository"
  139      date: "2026-11-18"
  140      role: corroborating
  141    - url: "https://cert.europa.eu/publications/security-advisories/2026-022/"
  142      publisher: "CERT-EU"
  143      date: "2026-11-18"
  144      role: corroborating
  145    - url: "https://security-hub.ncsc.admin.ch/#/posts/13203"
  146      publisher: "NCSC.ch Cyber Security Hub"
  147      date: "2026-11-18"
  148      role: corroborating
  149    - url: "https://advisories.ncsc.nl/2026/ncsc-2026-0506.html"
  150      publisher: "NCSC-NL"
  151      date: "2026-11-18"
  152      role: corroborating
  153    - url: "https://www.cert.at/de/warnungen/2026/11/kritische-sicherheitslucken-in-nginx-plus-und-nginx-open-source-updates-verfugbar"
  154      publisher: "CERT.at"
  155      date: "2026-11-18"
  156      role: corroborating
  157    - url: "https://security.paloaltonetworks.com/CVE-2026-123633"
  158      publisher: "Palo Alto Networks PSIRT"
  159      date: "2026-11-20"
  160      role: corroborating
  161    - url: "https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-nginx-nov-2026-e8jska2s"
  162      publisher: "Cisco PSIRT (cisco-sa-nginx-nov-2026-e8jska2s)"
  163      date: "2026-11-20"
  164      role: corroborating
  165    - url: "https://cert-portal.siemens.com/productcert/html/ssa-935812.html"
  166      publisher: "Siemens ProductCERT (SSA-935812)"
  167      date: "2026-11-20"
  168      role: corroborating
  169    - url: "https://fortiguard.fortinet.com/psirt/FG-IR-26-279"
  170      publisher: "Fortinet PSIRT (FG-IR-26-279)"
  171      date: "2026-11-20"
  172      role: corroborating
  173    - url: "https://usn.ubuntu.com/USN-9159-1"
  174      publisher: "Ubuntu security notices (USN-9159-1)"
  175      date: "2026-11-19"
  176      role: corroborating
  177    - url: "https://www.synology.com/en-global/support/security/Synology_SA_26_20"
  178      publisher: "Synology (security advisory SA-26:20)"
  179      date: "2026-11-19"
  180      role: corroborating
  181    - url: "https://unit42.paloaltonetworks.com/cve-2026-123633-nginx-http2-vulnerability/"
  182      publisher: "Unit 42"
  183      date: "2026-11-24"
  184      role: corroborating
  185    - url: "https://nginx.org/en/CHANGES"
  186      publisher: "nginx.org changes"
  187      date: "2026-11-23"
  188      role: corroborating
  189    - url: "https://nginx.org/en/CHANGES-1.30"
  190      publisher: "nginx.org changes (1.30 branch)"
  191      date: "2026-11-23"
  192      role: corroborating
  193    - url: "https://nginx.org/en/security_advisories.html"
  194      publisher: "nginx.org security advisories (as read 2026-11-27)"
  195      date: "2026-11-27"
  196      role: corroborating
  197    - url: "https://docs.nginx.com/nginx/releases/"
  198      publisher: "F5 NGINX Plus release notes"
  199      date: "2026-11-23"
  200      role: corroborating
  201    - url: "https://www.csa.gov.sg/alerts-and-advisories/alerts/al-2026-168/"
  202      publisher: "Cyber Security Agency of Singapore (AL-2026-168)"
  203      date: "2026-11-26"
  204      role: corroborating
  205    - url: "https://www.veeam.com/kb4976"
  206      publisher: "Veeam (KB4976, published 2026-11-20, last modified 2026-11-25)"
  207      date: "2026-11-20"
  208      role: corroborating
  209    - url: "https://docs.gitlab.com/releases/patches/patch-release-gitlab-19-6-2-released/"
  210      publisher: "GitLab"
  211      date: "2026-11-25"
  212      role: corroborating
  213    - url: "https://csaf.arubanetworking.hpe.com/2026/hpe_networking_-_hpesbnw05199.txt"
  214      publisher: "HPE Networking Product Security Advisory HPESBNW05199"
  215      date: "2026-12-01"
  216      role: corroborating
  217    - url: "https://wiki.zimbra.com/wiki/Zimbra_Releases/10.1.22"
  218      publisher: "Zimbra (ZCS 10.1.22 release notes)"
  219      date: "2026-12-02"
  220      role: corroborating
  221  closed_sources: []
  222  evidence:
        … 9 evidence record(s) unchanged since 08fbd88231e9971af78932bea5c00a5e5298f9f9, lines 223-249
  250    - quote: "Until the update is installed, restrict access to TCP port 443 on the appliances to trusted networks. HTTP/2 cannot be disabled on these appliances because Veeam components depend on it."
  251      publisher: "Veeam (KB4976, published 2026-11-20, last modified 2026-11-25)"
  252      source_url: "https://www.veeam.com/kb4976"
        … 1 evidence record(s) unchanged since 08fbd88231e9971af78932bea5c00a5e5298f9f9, lines 253-255
  256  verification: multi-source
  257  sourcing_note: >
  258    nginx.org carries the per-flaw vulnerable ranges and the fixed releases, but its advisories page is a living listing with no dateline, so the 2026-11-18 date comes from the other sources; F5's K-articles are not publicly readable, so the NGINX Plus fixed builds and the unfixed R-releases come from Rapid7, Wiz and CERT.at, which differ on the R-release range: Wiz gives R33 for CVE-2026-123633 and CVE-2026-123007, CERT-EU and CERT.at give R34 to R36 for them (Rapid7 does so for CVE-2026-123007), and CERT.at gives R33 only for CVE-2026-113425; for CVE-2026-123634 the F5 NGINX Plus release notes list the fix in 37.3.0.1 and 37.0.8.1 but give no affected ranges. CERT-EU quotes a score of 8.1 for the flaws and NCSC.ch, NCSC-NL and Rapid7 CVSS 4.0 9.2. Xint's first-affected releases for the resolver and mail-proxy flaws differ from nginx.org's. Rapid7's exploit is for CVE-2026-123007 only; Wiz did not publish its exploits, and Xint reports code execution for the flaws it found.
  259  confidence: high
  260  references: ["2026-10-20/nginx-three-unauth-heap-corruption-flaws-fixed-1-30-6", "2026-06-19/cve-2026-42530-cve-2026-42055-nginx-http-3-quic-use-after-fr"]
  261  deep_dive: false
  262  deep_dive_category: null
  263  org_triage: null
  264  classification:
  265    reliability: A
  266    credibility: 1
  267  watchlist_hit: false
  268  actions:
  269    - "Update every internet-facing nginx to 1.31.10 or 1.30.8 (NGINX Plus to 37.3.1.1 or 37.0.9.1) and restart the process, because a reload does not replace the running executable, 1.31.9 and 1.30.7 leave the ssl_early_data CPU-exhaustion flaw open and five unauthenticated flaws reach code execution as the worker with Rapid7's proof of concept for one of them public."
  270    - "On every Veeam Software Appliance and Infrastructure Appliance 13.1 install the Veeam Updater package now instead of waiting for the automatic Sunday 14:00 install, and limit TCP 443 to trusted networks until then, because Veeam lists both as affected by the two HTTP/2 flaws and HTTP/2 cannot be disabled on them."
  271    - "Update Synology DSM 7.4 to 7.4.1-90080-2 or above, DSM 7.3 to 7.3.2-86009-6, DSM 7.2.2 to 7.2.2-72806-11, DSM 7.2.1 to 7.2.1-69057-14, DSM 7.1 to 7.1.1-42962-10, BeeStation OS 1.5 to 1.5.6-68000 and APM 2.0, 1.2, 1.1 and 1.0 to 2.0.2-88107 (Synology recommends 7.3.2-86009-6 or above on DSM 7.2.x), and on DSM Enterprise 1.0, where the fix is still listed as ongoing, turn HTTP/2 off under Control Panel, Network, Connectivity, because CVE-2026-123007 affects DSM with HTTP/2 enabled."
  272  updates:
  273  … 2026-11-21T04:37:47Z update: Four vendors published product impact for the nginx flaws: Palo Alto Networks lists PAN-OS and Panorama with HTTP/2 enabled (three fixed builds out, three due 2026-11-23, HTTP/2 off as workaround), Cisco lists NX-OS and ISE 3.5 among affected products, Siemens Industrial Edge has no fix, and Fortinet is still investigating. None reports exploitation.
  282  … 2026-11-22T04:34:41Z update: Cisco's advisory, now at version 1.1, moves UCS Director to affected and adds Unified Contact Center Express, Finesse and other products with fixes dated November 2026 to February 2027 or still to be determined; Synology lists DSM as affected with fixed builds for 7.4 and 7.3; Fortinet confirms FortiOS, FortiProxy and FortiMail not impacted while 51 product names stay under investigation; and Ubuntu publishes USN-9159-1.
  292  … 2026-11-22T14:55:42Z correction: Siemens lists five Industrial Edge device products as affected, with Industrial Edge Hub and the Management products not affected; Rapid7 says only that its exploit runs with the nginx worker's permissions.
  300  … 2026-11-23T04:35:59Z improvement: nginx.org and Fortinet list ten flaws fixed in nginx 1.31.9 and 1.30.7, five more than the entry's five: a TLS 1.3 request-body infinite loop rated major, an SNI bypass of client certificate validation in the stream module, a stream ssl_preread validation flaw, an alias and try_files buffer overflow, and a PROXY protocol version 2 NULL dereference in the 1.31 mainline; the fixed releases and the update action are unchanged.
  310  … 2026-11-26T05:07:20Z update: Unit 42 reached pre-authentication code execution through CVE-2026-123633 as the worker user in a two-VM lab, on a non-default configuration and chained with a memory leak F5 has not given a CVE, and publishes the exposure test and a log signal. Palo Alto Networks released its last three PAN-OS fixed builds and cleared 11.1 and 10.2, and Cisco's advisory, now at version 1.5, rates the flaws High and changes several product statuses and fixed releases.
  319  … 2026-11-27T04:55:00Z update: nginx 1.31.10 and 1.30.8 (2026-11-23) and NGINX Plus 37.3.1.1 and 37.0.9.1 fix a further flaw, CPU exhaustion when ssl_early_data is on (CVE-2026-132779), so the update target moves; Veeam lists its 13.1 Software and Infrastructure Appliances as affected by the two HTTP/2 flaws with a fix through Veeam Updater since 2026-11-25, and GitLab's Linux package carries nginx 1.31.9.
  328  … 2026-11-28T04:51:23Z update: Cisco's advisory, now at version 1.6 of 2026-11-27, also lists Crosswork Hierarchical Controller, Secure Endpoint Private Cloud Appliance, Intersight, UCS Fabric Interconnect and Optical Network Controller and no longer names NextFusion Platform; Fortinet now clears FortiADC, FortiWeb and FortiSIEM as well, keeps 29 product names under investigation and says it remediated FortiVoice Cloud and FortiEdge Cloud; Synology's revisions updated APM's fix status to 2.0.2-88107.
  338  … 2026-12-02T05:17:38Z update: HPE Networking's bulletin HPESBNW05199 lists Central On-Premises (fix to be determined), the Private 5G Management Dashboard (fixed in 1.25.2.3), ArubaOS-CX 10.17 and 10.18 with gNMI enabled (fix to be determined) and SD-WAN Orchestrator (nginx package update) as embedding the vulnerable HTTP/2 stack, and knows of no exploit code against its products.
  347  … 2026-12-02T19:15:56Z update: Zimbra's release notes for ZCS 10.1.22 of 2026-12-02 list patches it calls NGINX2Root for the bundled NGINX proxy under five CVE ids: CVE-2026-97629 is one that nginx.org lists as a TLS session ticket flaw fixed earlier in 1.30.6 and 1.31.7, and the row lists neither the HTTP/3 flaw nor the resolver flaw of the five above.
  356    - at: "2026-12-06T14:51:52Z"
  357      run_id: 2026-12-06T1406Z-audit
  358      type: update
  359      summary: >
  360        Cisco's advisory version 1.9 (2026-12-03) moves UCS Director to not affected and adds Intersight,
  361        and Singapore's CSA says CVE-2026-123007 is reportedly being actively exploited without naming a
  362        source, so exploitation is unconfirmed rather than unreported. Veeam's KB4976 was published on
  363        2026-11-20. Unit 42's remark on connection pressure from HTTP/2 left on elsewhere is no longer
  364        repeated in the Defender takeaway, and the nginx 1.31.10 and 1.30.8 release date and the CERT.at
  365        translation note are left to their citations.
  366      fields: [affected_products, body, entities, sources, summary, title, evidence]
  367  migrated_from: null
  368  ---
  369  
  370  F5 and the nginx project published the nginx2root fixes ([nginx.org, 2026-11-18](https://nginx.org/en/security_advisories.html)); CERT-EU counts five vulnerabilities, all able to lead to unauthenticated code execution with the privileges of the NGINX worker process ([CERT-EU, 2026-11-18](https://cert.europa.eu/publications/security-advisories/2026-022/)). CVE-2026-123007 is an HTTP/2 flow-control overflow: cancelling queued response data makes nginx use an invalid length when copying a later response ([Rapid7, 2026-11-18](https://www.rapid7.com/blog/post/ve-cve-2026-123007-critical-nginx-http-2-integer-underflow-leads-to-rce-fixed)), and Wiz demonstrated code execution on nginx serving ordinary static files ([Wiz Research, 2026-11-18](https://www.wiz.io/blog/nginx-http2-rce-vulnerabilities)).
  371  
  372  Rapid7 published a working proof of concept for CVE-2026-123007 against nginx 1.31.8; the exploit needs about 128 GB of HTTP/2 traffic and likely fails with concurrent clients ([Rapid7, 2026-11-18](https://www.rapid7.com/blog/post/ve-cve-2026-123007-critical-nginx-http-2-integer-underflow-leads-to-rce-fixed); [Rapid7 repository, 2026-11-18](https://github.com/sfewer-r7/CVE-2026-123007)). CERT-EU reports no exploitation in the wild and NCSC.ch rates exploitation unknown with a proof of concept available ([CERT-EU, 2026-11-18](https://cert.europa.eu/publications/security-advisories/2026-022/); [NCSC.ch, 2026-11-18](https://security-hub.ncsc.admin.ch/#/posts/13203)), while Singapore's CSA says CVE-2026-123007 is reportedly being actively exploited without naming a source ([CSA, 2026-11-26](https://www.csa.gov.sg/alerts-and-advisories/alerts/al-2026-168/)).
  373  
  374  The memory-corruption fixes are in nginx 1.31.9 and 1.30.7 ([nginx.org, 2026-11-18](https://nginx.org/en/security_advisories.html)); nginx 1.31.10 and 1.30.8 add a fix for CPU exhaustion when ssl_early_data is on (CVE-2026-132779, affecting 1.21.4 to 1.31.9 per [nginx.org, 2026-11-27](https://nginx.org/en/security_advisories.html)), as do NGINX Plus 37.3.1.1 and 37.0.9.1 ([nginx.org, 2026-11-23](https://nginx.org/en/CHANGES); [nginx.org, 2026-11-23](https://nginx.org/en/CHANGES-1.30); [F5 NGINX Plus release notes, 2026-11-23](https://docs.nginx.com/nginx/releases/)). CERT.at lists NGINX Plus 37.3.0.1 and 37.0.8.1 as fixing four of the five (CVE-2026-123007, CVE-2026-121810, CVE-2026-123633 and CVE-2026-113425); it also says 37.2.0.1 and 37.0.7.1 already carry the fix for CVE-2026-123633 but stay affected by CVE-2026-123007 and CVE-2026-121810, and NGINX Plus R33 to R36 have no update ([CERT.at, 2026-11-18](https://www.cert.at/de/warnungen/2026/11/kritische-sicherheitslucken-in-nginx-plus-und-nginx-open-source-updates-verfugbar)).
  375  
  376  **Exposure:** an nginx build from the first affected release of each flaw (1.9.5, 1.19.7, 0.6.18, 1.25.0 and 0.5.33) up to 1.31.8 whose configuration uses the feature: an HTTP/2 or HTTP/3 listener, the resolver with variable proxy_pass destinations plus mirror or SSI, or the mail proxy with auth_http ([nginx.org, 2026-11-18](https://nginx.org/en/security_advisories.html); [Xint, 2026-11-18](https://xint.io/blog/nginx2root-remote-code-execution)). A distribution backport can fix a flaw without changing the version nginx -v reports ([Xint, 2026-11-18](https://xint.io/blog/nginx2root-remote-code-execution)). Veeam Software Appliance and Infrastructure Appliance 13.1 are affected by the two HTTP/2 flaws and cannot disable HTTP/2; Veeam ships the fix through Veeam Updater ([Veeam, 2026-11-20](https://www.veeam.com/kb4976)). GitLab's Linux package and Docker images carry nginx 1.31.9 from 19.6.2, 19.5.9 and 19.4.11 ([GitLab, 2026-11-25](https://docs.gitlab.com/releases/patches/patch-release-gitlab-19-6-2-released/)).
  377  
  378  **Detection:** process-creation or audit telemetry for any program started by the worker's user, since a normal nginx worker runs no external programs and that is the clearest sign of success; worker exits and core dumps in the error log mark attempts, not successes ([Xint, 2026-11-18](https://xint.io/blog/nginx2root-remote-code-execution); [CERT-EU, 2026-11-18](https://cert.europa.eu/publications/security-advisories/2026-022/)).
  379  
  380  **Triage:** a large upload is a legitimate cause of an inbound-heavy connection and workers crash for unrelated reasons, so a program started by the worker is the discriminator, not the traffic shape alone ([Xint, 2026-11-18](https://xint.io/blog/nginx2root-remote-code-execution)).
  381  
  382  **Defender takeaway:** update and restart nginx, because a configuration reload does not replace the running executable; disabling HTTP/2 on exposed listeners blocks only the two HTTP/2 flaws ([Xint, 2026-11-18](https://xint.io/blog/nginx2root-remote-code-execution)), and Xint gives interim measures for the others: a fixed upstream group in place of request-time DNS lookups for CVE-2026-123634, no QUIC listeners for CVE-2026-121810 and bound or firewalled mail listeners for CVE-2026-113425 ([Xint, 2026-11-18](https://xint.io/blog/nginx2root-remote-code-execution)). An empty execution-audit result after the update cannot rule out an earlier compromise, and Xint chained CVE-2026-123007 with a separate Linux kernel SCTP flaw, unpatched when it published, to reach root on the host and escape a Docker container; hosts that do not use SCTP can block the module from loading ([Xint, 2026-11-18](https://xint.io/blog/nginx2root-remote-code-execution)).
  383  
  384  ## Update — 2026-11-21T04:37:47Z   … unchanged since 08fbd88231e9971af78932bea5c00a5e5298f9f9, 242 words, lines 384-389
  390  ## Update — 2026-11-22T04:34:41Z   … unchanged since 08fbd88231e9971af78932bea5c00a5e5298f9f9, 234 words, lines 390-393
  394  ## Correction — 2026-11-22T14:55:42Z   … unchanged since 08fbd88231e9971af78932bea5c00a5e5298f9f9, 73 words, lines 394-397
  398  ## Improvement — 2026-11-23T04:35:59Z   … unchanged since 08fbd88231e9971af78932bea5c00a5e5298f9f9, 160 words, lines 398-401
  402  ## Update — 2026-11-26T05:07:20Z   … unchanged since 08fbd88231e9971af78932bea5c00a5e5298f9f9, 386 words, lines 402-407
  408  ## Update — 2026-11-27T04:55:00Z
  409  
  410  nginx 1.31.10 and 1.30.8, both dated 2026-11-23, carry one security fix: when ssl_early_data is configured a client might cause excessive CPU usage (CVE-2026-132779) ([nginx.org, 2026-11-23](https://nginx.org/en/CHANGES); [nginx.org, 2026-11-23](https://nginx.org/en/CHANGES-1.30)). nginx.org lists it as affecting 1.21.4 to 1.31.9 ([nginx.org, 2026-11-27](https://nginx.org/en/security_advisories.html)), so 1.31.9 and 1.30.7 fix the memory-corruption flaws but not this one; NGINX Plus 37.3.1.1 and 37.0.9.1 of the same day are security releases whose only fix is this flaw, and the 18 November Plus builds do not carry it ([F5 NGINX Plus release notes, 2026-11-23](https://docs.nginx.com/nginx/releases/)). F5's own advisory and a score were not readable, and no source states whether R33 to R36 are affected.
  411  
  412  Veeam's KB4976 lists Veeam Software Appliance 13.1 and Veeam Infrastructure Appliance 13.1 as affected by CVE-2026-123007 and CVE-2026-123633, because their nginx has HTTP/2 enabled on a listener that proxies requests to a backend; the other three flaws do not apply ([Veeam, 2026-11-20](https://www.veeam.com/kb4976)). A fix has been in the Veeam repository since 2026-11-25, Veeam Updater checks every 12 hours and installs mandatory updates automatically on the nearest Sunday at 14:00, and until it is installed Veeam says to restrict TCP 443 on the appliances to trusted networks, because HTTP/2 cannot be disabled on them ([Veeam, 2026-11-20](https://www.veeam.com/kb4976)). GitLab's Linux package and Docker images carry nginx 1.31.9 from 19.6.2, 19.5.9 and 19.4.11, and its page does not say whether they set ssl_early_data ([GitLab, 2026-11-25](https://docs.gitlab.com/releases/patches/patch-release-gitlab-19-6-2-released/)). KB4976 also lists the Veeam Plug-In for AWS, Google Cloud and Microsoft Azure appliances as affected (install all available security updates through Veeam Updater) and Veeam Backup for Salesforce 3.2.1, which is affected by the same two HTTP/2 flaws (install the operating system vendor's update or disable HTTP/2); Veeam manages its Data Cloud services and asks for no customer action ([Veeam, 2026-11-20](https://www.veeam.com/kb4976)).
  413  
  414  ## Update — 2026-11-28T04:51:23Z   … unchanged since 08fbd88231e9971af78932bea5c00a5e5298f9f9, 165 words, lines 414-419
  420  ## Update — 2026-12-02T05:17:38Z   … unchanged since 08fbd88231e9971af78932bea5c00a5e5298f9f9, 149 words, lines 420-423
  424  ## Update — 2026-12-02T19:15:56Z   … unchanged since 08fbd88231e9971af78932bea5c00a5e5298f9f9, 80 words, lines 424-427
  428  ## Update — 2026-12-06T14:51:52Z
  429  
  430  Cisco's advisory is at version 1.9 of 2026-12-03: it changes UCS Director from affected to not affected, adds Intersight (1.30.7 and 1.31.f, December 2026) and updates the fixed-release information ([Cisco PSIRT, 2026-11-20](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-nginx-nov-2026-e8jska2s)). Singapore's CSA alert of 2026-11-26 says CVE-2026-123007 is reportedly being actively exploited and that a proof-of-concept exploit is publicly available; it names no source for the exploitation report ([CSA, 2026-11-26](https://www.csa.gov.sg/alerts-and-advisories/alerts/al-2026-168/)). Veeam's KB4976 was first published on 2026-11-20 and last modified on 2026-11-25, the day the fix reached Veeam Updater ([Veeam, 2026-11-20](https://www.veeam.com/kb4976)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 08fbd88231e9971af78932bea5c00a5e5298f9f9: removed [-...-], added {+...+}, @@ gives the line numbers)

@@ -4 +4 @@ kind: vulnerability
title: "NGINX nginx2root: five unauthenticated memory-corruption flaws (CVE-2026-123007 and CVE-2026-123633 in HTTP/2, CVE-2026-121810 in HTTP/3, CVE-2026-123634 in the resolver, CVE-2026-113425 in the mail proxy) can lead to code execution as the worker process; fixed in nginx 1.31.9 and 1.30.7 and NGINX Plus 37.3.0.1 and 37.0.8.1, Rapid7 proof of concept public,[-no-] exploitation [-reported-]{+unconfirmed+} (CVSS 4.0 9.2)"
@@ -7 +7 @@ summary: >
  F5 and the nginx project fixed five memory-corruption flaws in the nginx data plane on 2026-11-18, two in HTTP/2 and one each in HTTP/3, the resolver and the mail proxy, which CERT-EU says can lead to unauthenticated code execution with the privileges of the worker process; NCSC-NL scores all five CVSS 4.0 9.2, NCSC.ch and Wiz the two HTTP/2 flaws and Rapid7 CVE-2026-123007. The memory-corruption fixes are in nginx 1.31.9 and 1.30.7 and NGINX Plus 37.3.0.1 and 37.0.8.1, nginx 1.31.10, 1.30.8 and NGINX Plus 37.3.1.1 and 37.0.9.1 add a fix for one CPU-exhaustion flaw, and NGINX Plus R33 to R36 have no update. Rapid7 published a proof of concept for CVE-2026-123007, CERT-EU reports no [-exploitation,-]{+exploitation while Singapore's CSA says the flaw is reportedly being actively exploited without naming a source,+} and NCSC.ch, CERT-EU, CERT.at and NCSC-NL issued warnings; Unit 42 reached pre-authentication code execution through CVE-2026-123633 as the worker user in a lab, on a non-default configuration and with a separate memory leak that F5 has not given a CVE. Palo Alto Networks lists PAN-OS and Panorama with HTTP/2 enabled as affected, Veeam lists its 13.1 Software and Infrastructure Appliances (fixed through Veeam Updater), Cisco lists Catalyst Center, Identity Services Engine 3.5, Nexus 3000 and 9000 in standalone NX-OS mode, [-UCS Director-]{+Intersight+} and [-about 20-]{+28+} other products with fixes dated November 2026 to [-March-]{+December+} 2027 or still to be determined, Siemens and Synology list products with fixes pending or none, and Fortinet confirms FortiOS, FortiProxy, FortiMail, FortiManager, FortiAnalyzer, FortiADC, FortiWeb and FortiSIEM not impacted while 29 product names, FortiAuthenticator among them, remain under investigation.
@@ -9 +9 @@ discovered_at: "2026-11-19T05:12:00Z"
updated_at: [-"2026-12-02T19:15:56Z"-]{+"2026-12-06T14:51:52Z"+}
@@ -17 +17 @@ sectors: [technology]
entities: ["product:f5-nginx-open-source", "product:f5-nginx-plus", "product:veeam-software-appliance", "product:palo-alto-networks-pan-os", "product:palo-alto-networks-panorama", "product:cisco-identity-services-engine", "product:cisco-nx-os-software", "product:siemens-industrial-edge",[-"product:cisco-ucs-director",-] "product:cisco-unified-contact-center-express", "product:cisco-finesse", "product:synology-diskstation-manager-dsm", "product:hpe-networking-central-on-premises", "product:hpe-networking-private-5g-management-dashboard", "product:hpe-aruba-networking-aos-cx", "product:hpe-aruba-networking-sd-wan-orchestrator", "product:zimbra-collaboration"]
@@ -19 +19 @@ techniques: [T1190, T1059.004, T1499.004, T1068, T1611]
affected_products: ["NGINX Open Source", "NGINX Plus", "Palo Alto Networks PAN-OS", "Palo Alto Networks Panorama", "Cisco Identity Services Engine", "Cisco NX-OS Software", "Siemens Industrial Edge", "Cisco [-UCS Director",-]{+Intersight",+} "Cisco Unified Contact Center Express", "Cisco Finesse", "Synology DiskStation Manager (DSM)", "Veeam Software Appliance", "Veeam Infrastructure Appliance", "HPE Networking Central On-Premises", "HPE Networking Private 5G Management Dashboard", "HPE Aruba Networking AOS-CX", "HPE Aruba Networking SD-WAN Orchestrator", "Zimbra Collaboration Suite"]
@@ -200,0 +201,4 @@ sources:
  {+- url: "https://www.csa.gov.sg/alerts-and-advisories/alerts/al-2026-168/"+}
{+    publisher: "Cyber Security Agency of Singapore (AL-2026-168)"+}
{+    date: "2026-11-26"+}
{+    role: corroborating+}
@@ -202,2 +206,2 @@ sources:
    publisher: "Veeam (KB4976, {+published 2026-11-20,+} last modified 2026-11-25)"
    date: [-"2026-11-25"-]{+"2026-11-20"+}
@@ -247 +251 @@ evidence:
    publisher: "Veeam (KB4976, {+published 2026-11-20,+} last modified 2026-11-25)"
@@ -351,0 +356,11 @@ updates:
  {+- at: "2026-12-06T14:51:52Z"+}
{+    run_id: 2026-12-06T1406Z-audit+}
{+    type: update+}
{+    summary: >+}
{+      Cisco's advisory version 1.9 (2026-12-03) moves UCS Director to not affected and adds Intersight,+}
{+      and Singapore's CSA says CVE-2026-123007 is reportedly being actively exploited without naming a+}
{+      source, so exploitation is unconfirmed rather than unreported. Veeam's KB4976 was published on+}
{+      2026-11-20. Unit 42's remark on connection pressure from HTTP/2 left on elsewhere is no longer+}
{+      repeated in the Defender takeaway, and the nginx 1.31.10 and 1.30.8 release date and the CERT.at+}
{+      translation note are left to their citations.+}
{+    fields: [affected_products, body, entities, sources, summary, title, evidence]+}
@@ -357 +372 @@ F5 and the nginx project published the nginx2root fixes ([nginx.org, 2026-11-18]
Rapid7 published a working proof of concept for CVE-2026-123007 against nginx 1.31.8; the exploit needs about 128 GB of HTTP/2 traffic and likely fails with concurrent clients ([Rapid7, 2026-11-18](https://www.rapid7.com/blog/post/ve-cve-2026-123007-critical-nginx-http-2-integer-underflow-leads-to-rce-fixed); [Rapid7 repository, 2026-11-18](https://github.com/sfewer-r7/CVE-2026-123007)). CERT-EU reports no exploitation in the wild and NCSC.ch rates exploitation unknown with a proof of concept available ([CERT-EU, 2026-11-18](https://cert.europa.eu/publications/security-advisories/2026-022/); [NCSC.ch, [-2026-11-18](https://security-hub.ncsc.admin.ch/#/posts/13203)).-]{+2026-11-18](https://security-hub.ncsc.admin.ch/#/posts/13203)), while Singapore's CSA says CVE-2026-123007 is reportedly being actively exploited without naming a source ([CSA, 2026-11-26](https://www.csa.gov.sg/alerts-and-advisories/alerts/al-2026-168/)).+}
@@ -359 +374 @@ Rapid7 published a working proof of concept for CVE-2026-123007 against nginx 1.
The memory-corruption fixes are in nginx 1.31.9 and 1.30.7 ([nginx.org, 2026-11-18](https://nginx.org/en/security_advisories.html)); nginx 1.31.10 and 1.30.8[-of 2026-11-23-] add a fix for CPU exhaustion when ssl_early_data is on (CVE-2026-132779, affecting 1.21.4 to 1.31.9 per [nginx.org, 2026-11-27](https://nginx.org/en/security_advisories.html)), as do NGINX Plus 37.3.1.1 and 37.0.9.1 ([nginx.org, 2026-11-23](https://nginx.org/en/CHANGES); [nginx.org, 2026-11-23](https://nginx.org/en/CHANGES-1.30); [F5 NGINX Plus release notes, 2026-11-23](https://docs.nginx.com/nginx/releases/)). CERT.at lists NGINX Plus 37.3.0.1 and 37.0.8.1 as fixing four of the five (CVE-2026-123007, CVE-2026-121810, CVE-2026-123633 and CVE-2026-113425); it also says 37.2.0.1 and 37.0.7.1 already carry the fix for CVE-2026-123633 but stay affected by CVE-2026-123007 and CVE-2026-121810, and NGINX Plus R33 to R36 have no update[-(translated from German)-] ([CERT.at, 2026-11-18](https://www.cert.at/de/warnungen/2026/11/kritische-sicherheitslucken-in-nginx-plus-und-nginx-open-source-updates-verfugbar)).
@@ -361 +376 @@ The memory-corruption fixes are in nginx 1.31.9 and 1.30.7 ([nginx.org, 2026-11-
**Exposure:** an nginx build from the first affected release of each flaw (1.9.5, 1.19.7, 0.6.18, 1.25.0 and 0.5.33) up to 1.31.8 whose configuration uses the feature: an HTTP/2 or HTTP/3 listener, the resolver with variable proxy_pass destinations plus mirror or SSI, or the mail proxy with auth_http ([nginx.org, 2026-11-18](https://nginx.org/en/security_advisories.html); [Xint, 2026-11-18](https://xint.io/blog/nginx2root-remote-code-execution)). A distribution backport can fix a flaw without changing the version nginx -v reports ([Xint, 2026-11-18](https://xint.io/blog/nginx2root-remote-code-execution)). Veeam Software Appliance and Infrastructure Appliance 13.1 are affected by the two HTTP/2 flaws and cannot disable HTTP/2; Veeam ships the fix through Veeam Updater ([Veeam, [-2026-11-25](https://www.veeam.com/kb4976)).-]{+2026-11-20](https://www.veeam.com/kb4976)).+} GitLab's Linux package and Docker images carry nginx 1.31.9 from 19.6.2, 19.5.9 and 19.4.11 ([GitLab, 2026-11-25](https://docs.gitlab.com/releases/patches/patch-release-gitlab-19-6-2-released/)).
@@ -367 +382 @@ The memory-corruption fixes are in nginx 1.31.9 and 1.30.7 ([nginx.org, 2026-11-
**Defender takeaway:** update and restart nginx, because a configuration reload does not replace the running executable; disabling HTTP/2 on exposed listeners blocks only the two HTTP/2 flaws ([Xint, [-2026-11-18](https://xint.io/blog/nginx2root-remote-code-execution)) and, if it stays on elsewhere, leaves connection pressure ([Unit 42, 2026-11-24](https://unit42.paloaltonetworks.com/cve-2026-123633-nginx-http2-vulnerability/)),-]{+2026-11-18](https://xint.io/blog/nginx2root-remote-code-execution)),+} and Xint gives interim measures for the others: a fixed upstream group in place of request-time DNS lookups for CVE-2026-123634, no QUIC listeners for CVE-2026-121810 and bound or firewalled mail listeners for CVE-2026-113425 ([Xint, 2026-11-18](https://xint.io/blog/nginx2root-remote-code-execution)). An empty execution-audit result after the update cannot rule out an earlier compromise, and Xint chained CVE-2026-123007 with a separate Linux kernel SCTP flaw, unpatched when it published, to reach root on the host and escape a Docker container; hosts that do not use SCTP can block the module from loading ([Xint, 2026-11-18](https://xint.io/blog/nginx2root-remote-code-execution)).
@@ -397 +412 @@ nginx 1.31.10 and 1.30.8, both dated 2026-11-23, carry one security fix: when ss
Veeam's KB4976 lists Veeam Software Appliance 13.1 and Veeam Infrastructure Appliance 13.1 as affected by CVE-2026-123007 and CVE-2026-123633, because their nginx has HTTP/2 enabled on a listener that proxies requests to a backend; the other three flaws do not apply ([Veeam, [-2026-11-25](https://www.veeam.com/kb4976)).-]{+2026-11-20](https://www.veeam.com/kb4976)).+} A fix has been in the Veeam repository since 2026-11-25, Veeam Updater checks every 12 hours and installs mandatory updates automatically on the nearest Sunday at 14:00, and until it is installed Veeam says to restrict TCP 443 on the appliances to trusted networks, because HTTP/2 cannot be disabled on them ([Veeam, [-2026-11-25](https://www.veeam.com/kb4976)).-]{+2026-11-20](https://www.veeam.com/kb4976)).+} GitLab's Linux package and Docker images carry nginx 1.31.9 from 19.6.2, 19.5.9 and 19.4.11, and its page does not say whether they set ssl_early_data ([GitLab, 2026-11-25](https://docs.gitlab.com/releases/patches/patch-release-gitlab-19-6-2-released/)). KB4976 also lists the Veeam Plug-In for AWS, Google Cloud and Microsoft Azure appliances as affected (install all available security updates through Veeam Updater) and Veeam Backup for Salesforce 3.2.1, which is affected by the same two HTTP/2 flaws (install the operating system vendor's update or disable HTTP/2); Veeam manages its Data Cloud services and asks for no customer action ([Veeam, [-2026-11-25](https://www.veeam.com/kb4976)).-]{+2026-11-20](https://www.veeam.com/kb4976)).+}
@@ -411,0 +427,4 @@ Zimbra's release notes for ZCS 10.1.22, dated 2026-12-02, list one security fix:

{+## Update — 2026-12-06T14:51:52Z+}

{+Cisco's advisory is at version 1.9 of 2026-12-03: it changes UCS Director from affected to not affected, adds Intersight (1.30.7 and 1.31.f, December 2026) and updates the fixed-release information ([Cisco PSIRT, 2026-11-20](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-nginx-nov-2026-e8jska2s)). Singapore's CSA alert of 2026-11-26 says CVE-2026-123007 is reportedly being actively exploited and that a proof-of-concept exploit is publicly available; it names no source for the exploitation report ([CSA, 2026-11-26](https://www.csa.gov.sg/alerts-and-advisories/alerts/al-2026-168/)). Veeam's KB4976 was first published on 2026-11-20 and last modified on 2026-11-25, the day the fix reached Veeam Updater ([Veeam, 2026-11-20](https://www.veeam.com/kb4976)).+}

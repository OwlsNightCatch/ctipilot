# review entries/2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws.md against 2fa6ea32897234577429083bac346b7f1c0f298b for 2026-12-27T1406Z-audit: current state and every change whole; collapsed: sources 29/29, evidence 11/11, updates 13/14, sections 12/14 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "NGINX nginx2root: five unauthenticated memory-corruption flaws (CVE-2026-123007 and CVE-2026-123633 in HTTP/2, CVE-2026-121810 in HTTP/3, CVE-2026-123634 in the resolver, CVE-2026-113425 in the mail proxy) can lead to code execution as the worker process; fixed in nginx 1.31.9 and 1.30.7 and NGINX Plus 37.3.0.1 and 37.0.8.1, Rapid7 proof of concept public, exploitation unconfirmed (CVSS 4.0 9.2)"
    5  headline: "nginx2root: five unauthenticated flaws reach worker RCE, Rapid7 PoC public; update to 1.31.11, 1.30.9, Plus 37.3.2.1"
    6  summary: >
    7    F5 and the nginx project fixed five memory-corruption flaws in the nginx data plane on 2026-11-18, two in HTTP/2 and one each in HTTP/3, the resolver and the mail proxy, which CERT-EU says can lead to unauthenticated code execution as the worker process. The latest fixed builds are nginx 1.31.11 and 1.30.9 and NGINX Plus 37.3.2.1 and 37.0.10.1, and NGINX Plus R33 to R36 have no update. Rapid7 published a proof of concept for CVE-2026-123007, which Singapore's CSA says is reportedly exploited while CERT-EU reports no exploitation. Palo Alto Networks, Veeam, Cisco, Siemens and Synology list affected appliances.
    8  discovered_at: "2026-11-19T05:12:00Z"
    9  updated_at: "2026-12-18T04:40:02Z"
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
   28      affected: "NGINX Open Source 1.9.5 to 1.31.8 with HTTP/2 enabled; NGINX Plus 37.1.0 to before 37.3.0.1 and 37.0.0 to before 37.0.8.1; NGINX Plus R33 to R36; Veeam Software Appliance and Infrastructure Appliance 13.1"
   29      fixed: "nginx 1.31.9 and 1.30.7; NGINX Plus 37.3.0.1 and 37.0.8.1; none for NGINX Plus R33 to R36; Veeam Updater package for the 13.1 appliances since 2026-11-25"
   30    - id: CVE-2026-123633
   31      cvss: "9.2 (CVSS 4.0)"
   32      epss: null
   33      type: memory-corruption
   34      vector: zero-click
   35      auth: pre-auth
   36      status: [patch-available]
   37      affected: "NGINX Open Source 1.19.7 to 1.31.8 with HTTP/2 enabled; NGINX Plus before 37.2.0.1 and 37.0.7.1 and R33 to R36; Veeam Software Appliance and Infrastructure Appliance 13.1"
   38      fixed: "nginx 1.31.9 and 1.30.7; NGINX Plus 37.2.0.1 and 37.0.7.1 or later (per CERT.at, 37.3.0.1 and 37.0.8.1 carry the fixes for four of the five); none for NGINX Plus R33 to R36; Veeam Updater package for the 13.1 appliances since 2026-11-25"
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
   55      affected: "NGINX Open Source 1.25.0 to 1.31.8 with HTTP/3; NGINX Plus before 37.3.0.1 and 37.0.8.1 and R33 to R36"
   56      fixed: "nginx 1.31.9 and 1.30.7; NGINX Plus 37.3.0.1 and 37.0.8.1; none for NGINX Plus R33 to R36"
   57    - id: CVE-2026-113425
   58      cvss: "9.2 (CVSS 4.0)"
   59      epss: null
   60      type: memory-corruption
   61      vector: zero-click
   62      auth: pre-auth
   63      status: [patch-available]
   64      affected: "NGINX Open Source 0.5.33 to 1.31.8 with the mail proxy; NGINX Plus 37.1.0 to before 37.3.0.1, 37.0.0 to before 37.0.8.1 and R33 to R36"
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
        … 29 sources record(s) unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, lines 121-236
  237  closed_sources: []
  238  evidence:
        … 11 evidence record(s) unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, lines 239-271
  272  verification: multi-source
  273  sourcing_note: >
  274    nginx.org carries the per-flaw vulnerable ranges and the fixed releases, but its advisories page is a living listing with no dateline, so the 2026-11-18 date comes from the other sources; F5's K-articles are not publicly readable, so the NGINX Plus fixed builds and the unfixed R-releases come from Rapid7, Wiz and CERT.at, which differ on the R-release range: Wiz gives R33 for CVE-2026-123633 and CVE-2026-123007, CERT-EU and CERT.at give R34 to R36 for them (Rapid7 does so for CVE-2026-123007), and CERT.at gives R33 only for CVE-2026-113425; for CVE-2026-123634 the F5 NGINX Plus release notes list the fix in 37.3.0.1 and 37.0.8.1 but give no affected ranges. CERT-EU quotes a score of 8.1 for the flaws and NCSC.ch, NCSC-NL and Rapid7 CVSS 4.0 9.2. Xint's first-affected releases for the resolver and mail-proxy flaws differ from nginx.org's. Rapid7's exploit is for CVE-2026-123007 only; Wiz did not publish its exploits, and Xint reports code execution for the flaws it found.
  275  confidence: high
  276  references: ["2026-10-20/nginx-three-unauth-heap-corruption-flaws-fixed-1-30-6", "2026-06-19/cve-2026-42530-cve-2026-42055-nginx-http-3-quic-use-after-fr"]
  277  deep_dive: false
  278  deep_dive_category: null
  279  org_triage: null
  280  classification:
  281    reliability: A
  282    credibility: 1
  283  watchlist_hit: false
  284  actions:
  285    - "Update every internet-facing nginx to 1.31.11 or 1.30.9 (NGINX Plus to 37.3.2.1 or 37.0.10.1) and restart the process, because a reload does not replace the running executable, earlier builds leave later-fixed flaws open and five unauthenticated flaws reach code execution as the worker with Rapid7's proof of concept for one of them public."
  286    - "On every Veeam Software Appliance and Infrastructure Appliance 13.1 install the Veeam Updater package now instead of waiting for the automatic Sunday 14:00 install, and limit TCP 443 to trusted networks until then, because Veeam lists both as affected by the two HTTP/2 flaws and HTTP/2 cannot be disabled on them."
  287    - "Update Synology DSM 7.4 to 7.4.1-90080-2 or above, DSM 7.3 to 7.3.2-86009-6, DSM 7.2.2 to 7.2.2-72806-11, DSM 7.2.1 to 7.2.1-69057-14, DSM 7.1 to 7.1.1-42962-10, DSM 6.2 to 6.2.4-25556-9, BeeStation OS 1.5 to 1.5.6-68000, APM 2.0, 1.2, 1.1 and 1.0 to 2.0.2-88107 and DSM Enterprise 1.0 to 1.0.1-101205-1 or 1.0.1-101795-1 or above (Synology recommends 7.3.2-86009-6 or above on DSM 7.2.x), because Synology rates every listed product Critical and CVE-2026-123007 lets remote attackers read or write arbitrary files."
  288  updates:
  289  … 2026-11-21T04:37:47Z update: Four vendors published product impact for the nginx flaws: Palo Alto Networks lists PAN-OS and Panorama with HTTP/2 enabled (three fixed builds out, three due 2026-11-23, HTTP/2 off as workaround), Cisco lists NX-OS and ISE 3.5 among affected products, Siemens Industrial Edge has no fix, and Fortinet is still investigating. None reports exploitation.
  298  … 2026-11-22T04:34:41Z update: Cisco's advisory, now at version 1.1, moves UCS Director to affected and adds Unified Contact Center Express, Finesse and other products with fixes dated November 2026 to February 2027 or still to be determined; Synology lists DSM as affected with fixed builds for 7.4 and 7.3; Fortinet confirms FortiOS, FortiProxy and FortiMail not impacted while 51 product names stay under investigation; and Ubuntu publishes USN-9159-1.
  308  … 2026-11-22T14:55:42Z correction: Siemens lists five Industrial Edge device products as affected, with Industrial Edge Hub and the Management products not affected; Rapid7 says only that its exploit runs with the nginx worker's permissions.
  316  … 2026-11-23T04:35:59Z improvement: nginx.org and Fortinet list ten flaws fixed in nginx 1.31.9 and 1.30.7, five more than the entry's five: a TLS 1.3 request-body infinite loop rated major, an SNI bypass of client certificate validation in the stream module, a stream ssl_preread validation flaw, an alias and try_files buffer overflow, and a PROXY protocol version 2 NULL dereference in the 1.31 mainline; the fixed releases and the update action are unchanged.
  326  … 2026-11-26T05:07:20Z update: Unit 42 reached pre-authentication code execution through CVE-2026-123633 as the worker user in a two-VM lab, on a non-default configuration and chained with a memory leak F5 has not given a CVE, and publishes the exposure test and a log signal. Palo Alto Networks released its last three PAN-OS fixed builds and cleared 11.1 and 10.2, and Cisco's advisory, now at version 1.5, rates the flaws High and changes several product statuses and fixed releases.
  335  … 2026-11-27T04:55:00Z update: nginx 1.31.10 and 1.30.8 (2026-11-23) and NGINX Plus 37.3.1.1 and 37.0.9.1 fix a further flaw, CPU exhaustion when ssl_early_data is on (CVE-2026-132779), so the update target moves; Veeam lists its 13.1 Software and Infrastructure Appliances as affected by the two HTTP/2 flaws with a fix through Veeam Updater since 2026-11-25, and GitLab's Linux package carries nginx 1.31.9.
  344  … 2026-11-28T04:51:23Z update: Cisco's advisory, now at version 1.6 of 2026-11-27, also lists Crosswork Hierarchical Controller, Secure Endpoint Private Cloud Appliance, Intersight, UCS Fabric Interconnect and Optical Network Controller and no longer names NextFusion Platform; Fortinet now clears FortiADC, FortiWeb and FortiSIEM as well, keeps 29 product names under investigation and says it remediated FortiVoice Cloud and FortiEdge Cloud; Synology's revisions updated APM's fix status to 2.0.2-88107.
  354  … 2026-12-02T05:17:38Z update: HPE Networking's bulletin HPESBNW05199 lists Central On-Premises (fix to be determined), the Private 5G Management Dashboard (fixed in 1.25.2.3), ArubaOS-CX 10.17 and 10.18 with gNMI enabled (fix to be determined) and SD-WAN Orchestrator (nginx package update) as embedding the vulnerable HTTP/2 stack, and knows of no exploit code against its products.
  363  … 2026-12-02T19:15:56Z update: Zimbra's release notes for ZCS 10.1.22 of 2026-12-02 list patches it calls NGINX2Root for the bundled NGINX proxy under five CVE ids: CVE-2026-97629 is one that nginx.org lists as a TLS session ticket flaw fixed earlier in 1.30.6 and 1.31.7, and the row lists neither the HTTP/3 flaw nor the resolver flaw of the five above.
  372  … 2026-12-06T14:51:52Z update: Cisco's advisory version 1.9 (2026-12-03) moves UCS Director to not affected and adds Intersight, and Singapore's CSA says CVE-2026-123007 is reportedly being actively exploited without naming a source, so exploitation is unconfirmed rather than unreported. Veeam's KB4976 was published on 2026-11-20. Unit 42's remark on connection pressure from HTTP/2 left on elsewhere is no longer repeated in the Defender takeaway, and the nginx 1.31.10 and 1.30.8 release date and the CERT.at translation note are left to their citations.
  383  … 2026-12-13T15:29:53Z update: nginx 1.31.11 and 1.30.9 and NGINX Plus 37.3.2.1 and 37.0.10.1, all of 2026-12-09, fix six further worker-process flaws, so they are the current update target. AhnLab ASEC maps the error-log traces of all five nginx2root flaws and the access-log trace of CVE-2026-123007, and reproduced worker command execution for two of the five. Synology's revision of 2026-12-09 adds a DSM 6.2 fix (6.2.4-25556-9).
  393  … 2026-12-18T04:40:02Z update: HPE Networking revised HPESBNW05199 to revision 2 on 2026-12-18 and now names fixed releases for Central On-Premises and ArubaOS-CX, the AOS-CX builds due in the last week of December 2026, and adds the ArubaOS-CX 10.19 branch to the affected list.
  401  … 2026-12-20T15:44:06Z correction: Synology's SA-26:20 has listed fixed DSM Enterprise 1.0 builds since its revision of 2026-12-11, which the 2026-12-13 update described as still pending, so the product needs the update rather than HTTP/2 turned off.
  409    - at: "2026-12-27T15:13:50Z"
  410      run_id: 2026-12-27T1406Z-audit
  411      type: correction
  412      summary: >
  413        NGINX Plus 37.2.0.1 and 37.0.7.1 do not fix the mail proxy flaw CVE-2026-113425, whose fix came with
  414        37.3.0.1 and 37.0.8.1. R33 is affected by both HTTP/2 flaws, and R33 to R36 have no update.
  415      fields: [body, cves]
  416  migrated_from: null
  417  ---
  418  
  419  F5 and the nginx project published the nginx2root fixes ([nginx.org, 2026-11-18](https://nginx.org/en/security_advisories.html)); CERT-EU counts five vulnerabilities, all able to lead to unauthenticated code execution with the privileges of the NGINX worker process ([CERT-EU, 2026-11-18](https://cert.europa.eu/publications/security-advisories/2026-022/)). CVE-2026-123007 is an HTTP/2 flow-control overflow: cancelling queued response data makes nginx use an invalid length when copying a later response ([Rapid7, 2026-11-18](https://www.rapid7.com/blog/post/ve-cve-2026-123007-critical-nginx-http-2-integer-underflow-leads-to-rce-fixed)), and Wiz demonstrated code execution on nginx serving ordinary static files ([Wiz Research, 2026-11-18](https://www.wiz.io/blog/nginx-http2-rce-vulnerabilities)).
  420  
  421  Rapid7 published a working proof of concept for CVE-2026-123007 against nginx 1.31.8; the exploit needs about 128 GB of HTTP/2 traffic and likely fails with concurrent clients ([Rapid7, 2026-11-18](https://www.rapid7.com/blog/post/ve-cve-2026-123007-critical-nginx-http-2-integer-underflow-leads-to-rce-fixed); [Rapid7 repository, 2026-11-18](https://github.com/sfewer-r7/CVE-2026-123007)). CERT-EU reports no exploitation in the wild and NCSC.ch rates exploitation unknown with a proof of concept available ([CERT-EU, 2026-11-18](https://cert.europa.eu/publications/security-advisories/2026-022/); [NCSC.ch, 2026-11-18](https://security-hub.ncsc.admin.ch/#/posts/13203)), while Singapore's CSA says CVE-2026-123007 is reportedly being actively exploited without naming a source ([CSA, 2026-11-26](https://www.csa.gov.sg/alerts-and-advisories/alerts/al-2026-168/)).
  422  
  423  The memory-corruption fixes are in nginx 1.31.9 and 1.30.7 ([nginx.org, 2026-11-18](https://nginx.org/en/security_advisories.html)); nginx 1.31.10 and 1.30.8 add a fix for CPU exhaustion when ssl_early_data is on (CVE-2026-132779, affecting 1.21.4 to 1.31.9 per [nginx.org, 2026-11-27](https://nginx.org/en/security_advisories.html)), as do NGINX Plus 37.3.1.1 and 37.0.9.1 ([nginx.org, 2026-11-23](https://nginx.org/en/CHANGES); [nginx.org, 2026-11-23](https://nginx.org/en/CHANGES-1.30); [F5 NGINX Plus release notes, 2026-11-23](https://docs.nginx.com/nginx/releases/)). CERT.at lists NGINX Plus 37.3.0.1 and 37.0.8.1 as fixing four of the five (CVE-2026-123007, CVE-2026-121810, CVE-2026-123633 and CVE-2026-113425); it also says 37.2.0.1 and 37.0.7.1 already carry the fix for CVE-2026-123633 but stay affected by CVE-2026-123007 and CVE-2026-121810, and NGINX Plus R33 to R36 have no update ([CERT.at, 2026-11-18](https://www.cert.at/de/warnungen/2026/11/kritische-sicherheitslucken-in-nginx-plus-und-nginx-open-source-updates-verfugbar)).
  424  
  425  **Exposure:** an nginx build from the first affected release of each flaw (1.9.5, 1.19.7, 0.6.18, 1.25.0 and 0.5.33) up to 1.31.8 whose configuration uses the feature: an HTTP/2 or HTTP/3 listener, the resolver with variable proxy_pass destinations plus mirror or SSI, or the mail proxy with auth_http ([nginx.org, 2026-11-18](https://nginx.org/en/security_advisories.html); [Xint, 2026-11-18](https://xint.io/blog/nginx2root-remote-code-execution)). A distribution backport can fix a flaw without changing the version nginx -v reports ([Xint, 2026-11-18](https://xint.io/blog/nginx2root-remote-code-execution)). Veeam Software Appliance and Infrastructure Appliance 13.1 are affected by the two HTTP/2 flaws and cannot disable HTTP/2; Veeam ships the fix through Veeam Updater ([Veeam, 2026-11-20](https://www.veeam.com/kb4976)). GitLab's Linux package and Docker images carry nginx 1.31.9 from 19.6.2, 19.5.9 and 19.4.11 ([GitLab, 2026-11-25](https://docs.gitlab.com/releases/patches/patch-release-gitlab-19-6-2-released/)).
  426  
  427  **Detection:** process-creation or audit telemetry for any program started by the worker's user, since a normal nginx worker runs no external programs and that is the clearest sign of success; worker exits and core dumps in the error log mark attempts, not successes ([Xint, 2026-11-18](https://xint.io/blog/nginx2root-remote-code-execution); [CERT-EU, 2026-11-18](https://cert.europa.eu/publications/security-advisories/2026-022/)).
  428  
  429  **Triage:** a large upload is a legitimate cause of an inbound-heavy connection and workers crash for unrelated reasons, so a program started by the worker is the discriminator, not the traffic shape alone ([Xint, 2026-11-18](https://xint.io/blog/nginx2root-remote-code-execution)).
  430  
  431  **Defender takeaway:** update and restart nginx, because a configuration reload does not replace the running executable; disabling HTTP/2 on exposed listeners blocks only the two HTTP/2 flaws ([Xint, 2026-11-18](https://xint.io/blog/nginx2root-remote-code-execution)), and Xint gives interim measures for the others: a fixed upstream group in place of request-time DNS lookups for CVE-2026-123634, no QUIC listeners for CVE-2026-121810 and bound or firewalled mail listeners for CVE-2026-113425 ([Xint, 2026-11-18](https://xint.io/blog/nginx2root-remote-code-execution)). An empty execution-audit result after the update cannot rule out an earlier compromise, and Xint chained CVE-2026-123007 with a separate Linux kernel SCTP flaw, unpatched when it published, to reach root on the host and escape a Docker container; hosts that do not use SCTP can block the module from loading ([Xint, 2026-11-18](https://xint.io/blog/nginx2root-remote-code-execution)).
  432  
  433  ## Update — 2026-11-21T04:37:47Z   … unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, 223 words, lines 433-438
  439  ## Update — 2026-11-22T04:34:41Z   … unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, 224 words, lines 439-442
  443  ## Correction — 2026-11-22T14:55:42Z   … unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, 68 words, lines 443-446
  447  ## Improvement — 2026-11-23T04:35:59Z   … unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, 146 words, lines 447-450
  451  ## Update — 2026-11-26T05:07:20Z
  452  
  453  Unit 42 published a first-person account of reaching pre-authentication code execution through CVE-2026-123633 as the non-root NGINX worker on a two-VM lab target running 1.31.8: the first attempt recovered a libc address without a shell and the second opened an interactive shell. The chain needed a non-default configuration and a separate memory disclosure that F5 assessed as limited to a non-typical configuration and has not given a CVE, whose details Unit 42 withholds ([Unit 42, 2026-11-24](https://unit42.paloaltonetworks.com/cve-2026-123633-nginx-http2-vulnerability/)). The tested path needs HTTP/2 on the listener and a reverse-proxy route whose upstream is a variable resolved at request time, with free worker connections at or below one sixteenth of worker_connections; static upstream routes still need review, and Unit 42 publishes no confirmed indicators of compromise. A log signal Unit 42 gives is the error-log warning that worker connections are not enough and are being reused, which needs the warn log level ([Unit 42, 2026-11-24](https://unit42.paloaltonetworks.com/cve-2026-123633-nginx-http2-vulnerability/)). Raising worker_connections adds only headroom and disabling HTTP/2 on some listeners leaves extra HTTP/1.1 connections, so neither replaces the upgrade; no source reports exploitation.
  454  
  455  Palo Alto Networks removed the ETA for 12.1.7-h15, 11.2.10-h19 and 11.2.13-h6 on 2026-11-24 because those builds are released, so every fixed build named above is available, marked PAN-OS 11.1 and 10.2 as not impacted, and says the impacted products for CVE-2026-121810, CVE-2026-123634 and CVE-2026-113425 are the same as for the two HTTP/2 flaws; it knows of no malicious exploitation ([Palo Alto Networks, 2026-11-20](https://security.paloaltonetworks.com/CVE-2026-123633)). Cisco's advisory, at version 1.5 of 2026-11-26 then, had rated the flaws High rather than Critical since version 1.2 of 2026-11-23, lists IOS XE as not affected, gives NX-OS 10.3.11, 10.4.9, 10.5.7, 10.6.5 and 10.7.1 in place of 10.7.2F, lists Catalyst Center with bug IDs and fixes 3.3.3 and 3.4.1 (dates to be determined) where it was listed as not affected, and writes the Finesse fix as 15.0(1)SU3 with Unified Intelligence Center on the same release ([Cisco, 2026-11-20](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-nginx-nov-2026-e8jska2s)). Fortinet's advisory then listed FortiManager and FortiAnalyzer as not impacted and still had FortiAuthenticator and dozens of other products under investigation ([Fortinet PSIRT, 2026-11-20](https://fortiguard.fortinet.com/psirt/FG-IR-26-279)). Synology's SA-26:20, revised on 2026-11-24 and 2026-11-26, now lists fixed builds beyond DSM 7.4 and 7.3: 7.2.2-72806-11 for DSM 7.2.2, 7.2.1-69057-14 for DSM 7.2.1, 7.1.1-42962-10 for DSM 7.1 and 1.5.6-68000 for BeeStation OS 1.5, with DSM Enterprise 1.0 still listed as ongoing ([Synology, 2026-11-19](https://www.synology.com/en-global/support/security/Synology_SA_26_20)).
  456  
  457  ## Update — 2026-11-27T04:55:00Z   … unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, 265 words, lines 457-462
  463  ## Update — 2026-11-28T04:51:23Z   … unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, 154 words, lines 463-468
  469  ## Update — 2026-12-02T05:17:38Z   … unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, 143 words, lines 469-472
  473  ## Update — 2026-12-02T19:15:56Z   … unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, 74 words, lines 473-476
  477  ## Update — 2026-12-06T14:51:52Z   … unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, 76 words, lines 477-480
  481  ## Update — 2026-12-13T15:29:53Z   … unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, 331 words, lines 481-486
  487  ## Update — 2026-12-18T04:40:02Z   … unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, 157 words, lines 487-492
  493  ## Correction — 2026-12-20T15:44:06Z   … unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, 43 words, lines 493-496
  497  ## Correction — 2026-12-27T15:13:50Z
  498  
  499  NGINX Plus 37.2.0.1 and 37.0.7.1 do not fix the mail proxy flaw CVE-2026-113425. F5's release notes list its fix under 37.3.0.1 and 37.0.8.1 ([F5, 2026-11-23](https://docs.nginx.com/nginx/releases/)), although CERT.at's affected range ends at 37.2.0 and 37.0.7 ([CERT.at, 2026-11-18](https://www.cert.at/de/warnungen/2026/11/kritische-sicherheitslucken-in-nginx-plus-und-nginx-open-source-updates-verfugbar)). R33 is affected by CVE-2026-123007 and CVE-2026-123633 as well ([Wiz, 2026-11-18](https://www.wiz.io/blog/nginx-http2-rce-vulnerabilities)), and there are no updates for R33 to R36 ([CERT.at, 2026-11-18](https://www.cert.at/de/warnungen/2026/11/kritische-sicherheitslucken-in-nginx-plus-und-nginx-open-source-updates-verfugbar)). F5's CVE record lists R33 for CVE-2026-121810 too.

## This fire's changes, word by word (git diff -U0 --word-diff=plain 2fa6ea32897234577429083bac346b7f1c0f298b: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -28,2 +28,2 @@ cves:
… to before 37.3.0.1 and 37.0.0 to before 37.0.8.1; NGINX Plus [-R34-]{+R33+} to R36; Veeam Software Appliance and Infrastructure Appliance 13.1"
… 1.30.7; NGINX Plus 37.3.0.1 and 37.0.8.1; none for NGINX Plus [-R34-]{+R33+} to R36; Veeam Updater package for the 13.1 appliances since …
@@ -37,2 +37,2 @@ cves:
… with HTTP/2 enabled; NGINX Plus before 37.2.0.1 and 37.0.7.1 and [-R34-]{+R33+} to R36; Veeam Software Appliance and Infrastructure Appliance 13.1"
… fixes for four of the five); none for NGINX Plus [-R34-]{+R33+} to R36; Veeam Updater package for the 13.1 appliances since …
@@ -55,2 +55,2 @@ cves:
… 1.31.8 with HTTP/3; NGINX Plus before 37.3.0.1 and 37.0.8.1 and [-R34-]{+R33+} to R36"
… 1.30.7; NGINX Plus 37.3.0.1 and 37.0.8.1; none for NGINX Plus [-R34-]{+R33+} to R36"
@@ -64 +64 @@ cves:
… to 1.31.8 with the mail proxy; NGINX Plus 37.1.0 to [-37.2.0,-]{+before 37.3.0.1,+} 37.0.0 to [-37.0.7-]{+before 37.0.8.1+} and R33 to [-R36 per CERT.at"-]{+R36"+}
@@ -408,0 +409,7 @@ updates:
  {+- at: "2026-12-27T15:13:50Z"+}
{+    run_id: 2026-12-27T1406Z-audit+}
{+    type: correction+}
{+    summary: >+}
{+      NGINX Plus 37.2.0.1 and 37.0.7.1 do not fix the mail proxy flaw CVE-2026-113425, whose fix came with+}
{+      37.3.0.1 and 37.0.8.1. R33 is affected by both HTTP/2 flaws, and R33 to R36 have no update.+}
{+    fields: [body, cves]+}
@@ -448 +455 @@ Unit 42 published a first-person account of reaching pre-authentication code exe
… for DSM 7.1 and 1.5.6-68000 for BeeStation OS 1.5, with[-only-] DSM Enterprise 1.0 still listed as ongoing ([Synology, 2026-11-19](https://www.synology.com/en-global/support/security/Synology_SA_26_20)).
@@ -488,0 +496,4 @@ Synology's SA-26:20 has listed DSM Enterprise 1.0 as fixed in 1.0.1-101205-1 or

{+## Correction — 2026-12-27T15:13:50Z+}

{+NGINX Plus 37.2.0.1 and 37.0.7.1 do not fix the mail proxy flaw … (66 words, whole in the current state above) … to R36 ([CERT.at, 2026-11-18](https://www.cert.at/de/warnungen/2026/11/kritische-sicherheitslucken-in-nginx-plus-und-nginx-open-source-updates-verfugbar)). F5's CVE record lists R33 for CVE-2026-121810 too.+}

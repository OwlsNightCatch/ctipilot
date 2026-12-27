---
schema: 1
kind: vulnerability
title: "NGINX nginx2root: five unauthenticated memory-corruption flaws (CVE-2026-123007 and CVE-2026-123633 in HTTP/2, CVE-2026-121810 in HTTP/3, CVE-2026-123634 in the resolver, CVE-2026-113425 in the mail proxy) can lead to code execution as the worker process; fixed in nginx 1.31.9 and 1.30.7 and NGINX Plus 37.3.0.1 and 37.0.8.1, Rapid7 proof of concept public, exploitation unconfirmed (CVSS 4.0 9.2)"
headline: "nginx2root: five unauthenticated flaws reach worker RCE, Rapid7 PoC public; update to 1.31.11, 1.30.9, Plus 37.3.2.1"
summary: >
  F5 and the nginx project fixed five memory-corruption flaws in the nginx data plane on 2026-11-18, two in HTTP/2 and one each in HTTP/3, the resolver and the mail proxy, which CERT-EU says can lead to unauthenticated code execution as the worker process. The latest fixed builds are nginx 1.31.11 and 1.30.9 and NGINX Plus 37.3.2.1 and 37.0.10.1, and NGINX Plus R33 to R36 have no update. Rapid7 published a proof of concept for CVE-2026-123007, which Singapore's CSA says is reportedly exploited while CERT-EU reports no exploitation. Palo Alto Networks, Veeam, Cisco, Siemens and Synology list affected appliances.
discovered_at: "2026-11-19T05:12:00Z"
updated_at: "2026-12-18T04:40:02Z"
event_date: "2026-11-18"
run_id: 2026-11-19T0355Z-intel
priority: high
immediate_action: null
tags: [vulnerabilities, rce, pre-auth, poc-public, patch-available]
regions: [global]
sectors: [technology]
entities: ["product:f5-nginx-open-source", "product:f5-nginx-plus", "product:veeam-software-appliance", "product:palo-alto-networks-pan-os", "product:palo-alto-networks-panorama", "product:cisco-identity-services-engine", "product:cisco-nx-os-software", "product:siemens-industrial-edge", "product:cisco-unified-contact-center-express", "product:cisco-finesse", "product:synology-diskstation-manager-dsm", "product:hpe-networking-central-on-premises", "product:hpe-networking-private-5g-management-dashboard", "product:hpe-aruba-networking-aos-cx", "product:hpe-aruba-networking-sd-wan-orchestrator", "product:zimbra-collaboration"]
techniques: [T1190, T1059.004, T1499.004, T1068, T1611]
affected_products: ["NGINX Open Source", "NGINX Plus", "Palo Alto Networks PAN-OS", "Palo Alto Networks Panorama", "Cisco Identity Services Engine", "Cisco NX-OS Software", "Siemens Industrial Edge", "Cisco Intersight", "Cisco Unified Contact Center Express", "Cisco Finesse", "Synology DiskStation Manager (DSM)", "Veeam Software Appliance", "Veeam Infrastructure Appliance", "HPE Networking Central On-Premises", "HPE Networking Private 5G Management Dashboard", "HPE Aruba Networking AOS-CX", "HPE Aruba Networking SD-WAN Orchestrator", "Zimbra Collaboration Suite"]
cves:
  - id: CVE-2026-123007
    cvss: "9.2 (CVSS 4.0)"
    epss: null
    type: memory-corruption
    vector: zero-click
    auth: pre-auth
    status: [poc-public, patch-available]
    affected: "NGINX Open Source 1.9.5 to 1.31.8 with HTTP/2 enabled; NGINX Plus 37.1.0 to before 37.3.0.1 and 37.0.0 to before 37.0.8.1; NGINX Plus R33 to R36; Veeam Software Appliance and Infrastructure Appliance 13.1"
    fixed: "nginx 1.31.9 and 1.30.7; NGINX Plus 37.3.0.1 and 37.0.8.1; none for NGINX Plus R33 to R36; Veeam Updater package for the 13.1 appliances since 2026-11-25"
  - id: CVE-2026-123633
    cvss: "9.2 (CVSS 4.0)"
    epss: null
    type: memory-corruption
    vector: zero-click
    auth: pre-auth
    status: [patch-available]
    affected: "NGINX Open Source 1.19.7 to 1.31.8 with HTTP/2 enabled; NGINX Plus before 37.2.0.1 and 37.0.7.1 and R33 to R36; Veeam Software Appliance and Infrastructure Appliance 13.1"
    fixed: "nginx 1.31.9 and 1.30.7; NGINX Plus 37.2.0.1 and 37.0.7.1 or later (per CERT.at, 37.3.0.1 and 37.0.8.1 carry the fixes for four of the five); none for NGINX Plus R33 to R36; Veeam Updater package for the 13.1 appliances since 2026-11-25"
  - id: CVE-2026-123634
    cvss: "9.2 (CVSS 4.0)"
    epss: null
    type: memory-corruption
    vector: zero-click
    auth: pre-auth
    status: [patch-available]
    affected: "NGINX Open Source 0.6.18 to 1.31.8 using the resolver; NGINX Plus before the builds that carry the fix (the F5 release notes give no ranges)"
    fixed: "nginx 1.31.9 and 1.30.7; NGINX Plus 37.3.0.1 and 37.0.8.1 (F5 NGINX Plus release notes)"
  - id: CVE-2026-121810
    cvss: "9.2 (CVSS 4.0)"
    epss: null
    type: memory-corruption
    vector: zero-click
    auth: pre-auth
    status: [patch-available]
    affected: "NGINX Open Source 1.25.0 to 1.31.8 with HTTP/3; NGINX Plus before 37.3.0.1 and 37.0.8.1 and R33 to R36"
    fixed: "nginx 1.31.9 and 1.30.7; NGINX Plus 37.3.0.1 and 37.0.8.1; none for NGINX Plus R33 to R36"
  - id: CVE-2026-113425
    cvss: "9.2 (CVSS 4.0)"
    epss: null
    type: memory-corruption
    vector: zero-click
    auth: pre-auth
    status: [patch-available]
    affected: "NGINX Open Source 0.5.33 to 1.31.8 with the mail proxy; NGINX Plus 37.1.0 to before 37.3.0.1, 37.0.0 to before 37.0.8.1 and R33 to R36"
    fixed: "nginx 1.31.9 and 1.30.7; NGINX Plus 37.3.0.1 and 37.0.8.1; none for NGINX Plus R33 to R36"
  - id: CVE-2026-118899
    cvss: "8.7 (CVSS 4.0)"
    epss: null
    type: null
    vector: zero-click
    auth: pre-auth
    status: [patch-available]
    affected: "NGINX Open Source 1.13.0 to 1.31.8 (infinite loop while reading a client request body over TLS 1.3)"
    fixed: "nginx 1.31.9 and 1.30.7"
  - id: CVE-2026-120967
    cvss: "6.3 (CVSS 4.0)"
    epss: null
    type: auth-bypass
    vector: zero-click
    auth: pre-auth
    status: [patch-available]
    affected: "NGINX Open Source 1.25.5 to 1.31.8 using client certificate validation in the stream module (SNI bypass)"
    fixed: "nginx 1.31.9 and 1.30.7"
  - id: CVE-2026-125283
    cvss: "6.9 (CVSS 4.0)"
    epss: null
    type: memory-corruption
    vector: zero-click
    auth: pre-auth
    status: [patch-available]
    affected: "NGINX Open Source 0.9.6 to 1.31.8 using alias with try_files (buffer overflow)"
    fixed: "nginx 1.31.9 and 1.30.7"
  - id: CVE-2026-123640
    cvss: "6.9 (CVSS 4.0)"
    epss: null
    type: null
    vector: zero-click
    auth: pre-auth
    status: [patch-available]
    affected: "NGINX Open Source 1.15.2 to 1.31.8 using the stream ssl_preread module (insufficient validation)"
    fixed: "nginx 1.31.9 and 1.30.7"
  - id: CVE-2026-132779
    cvss: null
    epss: null
    type: dos
    vector: zero-click
    auth: pre-auth
    status: [patch-available]
    affected: "NGINX Open Source 1.21.4 to 1.31.9 with ssl_early_data configured; NGINX Plus builds before 37.3.1.1 and 37.0.9.1 (R33 to R36 not stated)"
    fixed: "nginx 1.31.10 and 1.30.8; NGINX Plus 37.3.1.1 and 37.0.9.1"
  - id: CVE-2026-120993
    cvss: "6.9 (CVSS 4.0)"
    epss: null
    type: null
    vector: zero-click
    auth: pre-auth
    status: [patch-available]
    affected: "NGINX Open Source mainline 1.31.4 to 1.31.8 using PROXY protocol version 2 (NULL pointer dereference)"
    fixed: "nginx 1.31.9"
sources:
  - url: "https://nginx.org/en/security_advisories.html"
    publisher: "nginx.org security advisories"
    date: "2026-11-18"
    role: primary
  - url: "https://www.rapid7.com/blog/post/ve-cve-2026-123007-critical-nginx-http-2-integer-underflow-leads-to-rce-fixed"
    publisher: "Rapid7"
    date: "2026-11-18"
    role: corroborating
  - url: "https://www.wiz.io/blog/nginx-http2-rce-vulnerabilities"
    publisher: "Wiz Research"
    date: "2026-11-18"
    role: corroborating
  - url: "https://xint.io/blog/nginx2root-remote-code-execution"
    publisher: "Xint"
    date: "2026-11-18"
    role: corroborating
  - url: "https://github.com/sfewer-r7/CVE-2026-123007"
    publisher: "Rapid7 proof-of-concept repository"
    date: "2026-11-18"
    role: corroborating
  - url: "https://cert.europa.eu/publications/security-advisories/2026-022/"
    publisher: "CERT-EU"
    date: "2026-11-18"
    role: corroborating
  - url: "https://security-hub.ncsc.admin.ch/#/posts/13203"
    publisher: "NCSC.ch Cyber Security Hub"
    date: "2026-11-18"
    role: corroborating
  - url: "https://advisories.ncsc.nl/2026/ncsc-2026-0506.html"
    publisher: "NCSC-NL"
    date: "2026-11-18"
    role: corroborating
  - url: "https://www.cert.at/de/warnungen/2026/11/kritische-sicherheitslucken-in-nginx-plus-und-nginx-open-source-updates-verfugbar"
    publisher: "CERT.at"
    date: "2026-11-18"
    role: corroborating
  - url: "https://security.paloaltonetworks.com/CVE-2026-123633"
    publisher: "Palo Alto Networks PSIRT"
    date: "2026-11-20"
    role: corroborating
  - url: "https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-nginx-nov-2026-e8jska2s"
    publisher: "Cisco PSIRT (cisco-sa-nginx-nov-2026-e8jska2s)"
    date: "2026-11-20"
    role: corroborating
  - url: "https://cert-portal.siemens.com/productcert/html/ssa-935812.html"
    publisher: "Siemens ProductCERT (SSA-935812)"
    date: "2026-11-20"
    role: corroborating
  - url: "https://fortiguard.fortinet.com/psirt/FG-IR-26-279"
    publisher: "Fortinet PSIRT (FG-IR-26-279)"
    date: "2026-11-20"
    role: corroborating
  - url: "https://usn.ubuntu.com/USN-9159-1"
    publisher: "Ubuntu security notices (USN-9159-1)"
    date: "2026-11-19"
    role: corroborating
  - url: "https://www.synology.com/en-global/support/security/Synology_SA_26_20"
    publisher: "Synology (security advisory SA-26:20)"
    date: "2026-11-19"
    role: corroborating
  - url: "https://unit42.paloaltonetworks.com/cve-2026-123633-nginx-http2-vulnerability/"
    publisher: "Unit 42"
    date: "2026-11-24"
    role: corroborating
  - url: "https://nginx.org/en/CHANGES"
    publisher: "nginx.org changes"
    date: "2026-11-23"
    role: corroborating
  - url: "https://nginx.org/en/CHANGES-1.30"
    publisher: "nginx.org changes (1.30 branch)"
    date: "2026-11-23"
    role: corroborating
  - url: "https://nginx.org/en/security_advisories.html"
    publisher: "nginx.org security advisories (as read 2026-11-27)"
    date: "2026-11-27"
    role: corroborating
  - url: "https://docs.nginx.com/nginx/releases/"
    publisher: "F5 NGINX Plus release notes"
    date: "2026-11-23"
    role: corroborating
  - url: "https://docs.nginx.com/nginx/releases/"
    publisher: "F5 NGINX Plus release notes"
    date: "2026-12-09"
    role: corroborating
  - url: "https://nginx.org/en/CHANGES"
    publisher: "nginx.org changes"
    date: "2026-12-09"
    role: corroborating
  - url: "https://nginx.org/en/CHANGES-1.30"
    publisher: "nginx.org changes (1.30 branch)"
    date: "2026-12-09"
    role: corroborating
  - url: "https://www.csa.gov.sg/alerts-and-advisories/alerts/al-2026-168/"
    publisher: "Cyber Security Agency of Singapore (AL-2026-168)"
    date: "2026-11-26"
    role: corroborating
  - url: "https://www.veeam.com/kb4976"
    publisher: "Veeam (KB4976, published 2026-11-20, last modified 2026-11-25)"
    date: "2026-11-20"
    role: corroborating
  - url: "https://docs.gitlab.com/releases/patches/patch-release-gitlab-19-6-2-released/"
    publisher: "GitLab"
    date: "2026-11-25"
    role: corroborating
  - url: "https://csaf.arubanetworking.hpe.com/2026/hpe_networking_-_hpesbnw05199.txt"
    publisher: "HPE Networking Product Security Advisory HPESBNW05199"
    date: "2026-12-01"
    role: corroborating
  - url: "https://wiki.zimbra.com/wiki/Zimbra_Releases/10.1.22"
    publisher: "Zimbra (ZCS 10.1.22 release notes)"
    date: "2026-12-02"
    role: corroborating
  - url: "https://asec.ahnlab.com/en/96989/"
    publisher: "AhnLab ASEC"
    date: "2026-12-06"
    role: corroborating
closed_sources: []
evidence:
  - quote: "All five vulnerabilities can lead to unauthenticated code execution with the privileges of the NGINX worker process"
    publisher: "CERT-EU"
    source_url: "https://cert.europa.eu/publications/security-advisories/2026-022/"
  - quote: "no exploitation in the wild has been reported yet"
    publisher: "CERT-EU"
    source_url: "https://cert.europa.eu/publications/security-advisories/2026-022/"
  - quote: "Leveraging CVE-2026-123007 for RCE requires a significant amount of network traffic to be transmitted, approximately 128 GB of HTTP/2 data."
    publisher: "Rapid7"
    source_url: "https://www.rapid7.com/blog/post/ve-cve-2026-123007-critical-nginx-http-2-integer-underflow-leads-to-rce-fixed"
  - quote: "Our testing of CVE-2026-123007 demonstrated code execution on NGINX serving ordinary static files, without a backend application or third-party modules."
    publisher: "Wiz Research"
    source_url: "https://www.wiz.io/blog/nginx-http2-rce-vulnerabilities"
  - quote: "Until then, disabling HTTP/2 on affected listening ports blocks CVE-2026-123007 and CVE-2026-123633. It does not block the other three nginx vulnerabilities."
    publisher: "Xint"
    source_url: "https://xint.io/blog/nginx2root-remote-code-execution"
  - quote: "After installing the update, restart nginx or complete a supported live binary upgrade. A configuration reload alone does not replace the running executable."
    publisher: "Xint"
    source_url: "https://xint.io/blog/nginx2root-remote-code-execution"
  - quote: "Customers can disable the HTTP/2 option on PAN-OS and Panorama."
    publisher: "Palo Alto Networks PSIRT"
    source_url: "https://security.paloaltonetworks.com/CVE-2026-123633"
  - quote: "Palo Alto Networks is not aware of any malicious exploitation of this issue."
    publisher: "Palo Alto Networks PSIRT"
    source_url: "https://security.paloaltonetworks.com/CVE-2026-123633"
  - quote: "Currently no fix is available"
    publisher: "Siemens ProductCERT (SSA-935812)"
    source_url: "https://cert-portal.siemens.com/productcert/html/ssa-935812.html"
  - quote: "Until the update is installed, restrict access to TCP port 443 on the appliances to trusted networks. HTTP/2 cannot be disabled on these appliances because Veeam components depend on it."
    publisher: "Veeam (KB4976, published 2026-11-20, last modified 2026-11-25)"
    source_url: "https://www.veeam.com/kb4976"
  - quote: "Fortinet has remediated this issue in FortiVoice Cloud and FortiEdge Cloud and hence the customers need not perform any action."
    publisher: "Fortinet PSIRT (FG-IR-26-279)"
    source_url: "https://fortiguard.fortinet.com/psirt/FG-IR-26-279"
verification: multi-source
sourcing_note: >
  nginx.org carries the per-flaw vulnerable ranges and the fixed releases, but its advisories page is a living listing with no dateline, so the 2026-11-18 date comes from the other sources; F5's K-articles are not publicly readable, so the NGINX Plus fixed builds and the unfixed R-releases come from Rapid7, Wiz and CERT.at, which differ on the R-release range: Wiz gives R33 for CVE-2026-123633 and CVE-2026-123007, CERT-EU and CERT.at give R34 to R36 for them (Rapid7 does so for CVE-2026-123007), and CERT.at gives R33 only for CVE-2026-113425; for CVE-2026-123634 the F5 NGINX Plus release notes list the fix in 37.3.0.1 and 37.0.8.1 but give no affected ranges. CERT-EU quotes a score of 8.1 for the flaws and NCSC.ch, NCSC-NL and Rapid7 CVSS 4.0 9.2. Xint's first-affected releases for the resolver and mail-proxy flaws differ from nginx.org's. Rapid7's exploit is for CVE-2026-123007 only; Wiz did not publish its exploits, and Xint reports code execution for the flaws it found.
confidence: high
references: ["2026-10-20/nginx-three-unauth-heap-corruption-flaws-fixed-1-30-6", "2026-06-19/cve-2026-42530-cve-2026-42055-nginx-http-3-quic-use-after-fr"]
deep_dive: false
deep_dive_category: null
org_triage: null
classification:
  reliability: A
  credibility: 1
watchlist_hit: false
actions:
  - "Update every internet-facing nginx to 1.31.11 or 1.30.9 (NGINX Plus to 37.3.2.1 or 37.0.10.1) and restart the process, because a reload does not replace the running executable, earlier builds leave later-fixed flaws open and five unauthenticated flaws reach code execution as the worker with Rapid7's proof of concept for one of them public."
  - "On every Veeam Software Appliance and Infrastructure Appliance 13.1 install the Veeam Updater package now instead of waiting for the automatic Sunday 14:00 install, and limit TCP 443 to trusted networks until then, because Veeam lists both as affected by the two HTTP/2 flaws and HTTP/2 cannot be disabled on them."
  - "Update Synology DSM 7.4 to 7.4.1-90080-2 or above, DSM 7.3 to 7.3.2-86009-6, DSM 7.2.2 to 7.2.2-72806-11, DSM 7.2.1 to 7.2.1-69057-14, DSM 7.1 to 7.1.1-42962-10, DSM 6.2 to 6.2.4-25556-9, BeeStation OS 1.5 to 1.5.6-68000, APM 2.0, 1.2, 1.1 and 1.0 to 2.0.2-88107 and DSM Enterprise 1.0 to 1.0.1-101205-1 or 1.0.1-101795-1 or above (Synology recommends 7.3.2-86009-6 or above on DSM 7.2.x), because Synology rates every listed product Critical and CVE-2026-123007 lets remote attackers read or write arbitrary files."
updates:
  - at: "2026-11-21T04:37:47Z"
    run_id: 2026-11-21T0355Z-intel
    type: update
    summary: >
      Four vendors published product impact for the nginx flaws: Palo Alto Networks lists PAN-OS and
      Panorama with HTTP/2 enabled (three fixed builds out, three due 2026-11-23, HTTP/2 off as
      workaround), Cisco lists NX-OS and ISE 3.5 among affected products, Siemens Industrial Edge has no
      fix, and Fortinet is still investigating. None reports exploitation.
    fields: [summary, affected_products, entities, sources, evidence, actions, body]
  - at: "2026-11-22T04:34:41Z"
    run_id: 2026-11-22T0355Z-intel
    type: update
    summary: >
      Cisco's advisory, now at version 1.1, moves UCS Director to affected and adds Unified Contact Center
      Express, Finesse and other products with fixes dated November 2026 to February 2027 or still to be
      determined; Synology lists DSM as affected with fixed builds for 7.4 and 7.3; Fortinet confirms
      FortiOS, FortiProxy and FortiMail not impacted while 51 product names stay under investigation; and
      Ubuntu publishes USN-9159-1.
    fields: [summary, affected_products, sources, actions, body, entities]
  - at: "2026-11-22T14:55:42Z"
    run_id: 2026-11-22T1407Z-audit
    type: correction
    summary: >
      Siemens lists five Industrial Edge device products as affected, with Industrial Edge Hub and the
      Management products not affected; Rapid7 says only that its exploit runs with the nginx worker's
      permissions.
    fields: [body, sourcing_note]
  - at: "2026-11-23T04:35:59Z"
    run_id: 2026-11-23T0355Z-intel
    type: improvement
    summary: >
      nginx.org and Fortinet list ten flaws fixed in nginx 1.31.9 and 1.30.7, five more than the entry's
      five: a TLS 1.3 request-body infinite loop rated major, an SNI bypass of client certificate
      validation in the stream module, a stream ssl_preread validation flaw, an alias and try_files buffer
      overflow, and a PROXY protocol version 2 NULL dereference in the 1.31 mainline; the fixed releases
      and the update action are unchanged.
    fields: [cves, body]
  - at: "2026-11-26T05:07:20Z"
    run_id: 2026-11-26T0356Z-intel
    type: update
    summary: >
      Unit 42 reached pre-authentication code execution through CVE-2026-123633 as the worker user in a two-VM lab, on a
      non-default configuration and chained with a memory leak F5 has not given a CVE, and publishes the exposure test and
      a log signal. Palo Alto Networks released its last three PAN-OS fixed builds and cleared 11.1 and 10.2, and Cisco's
      advisory, now at version 1.5, rates the flaws High and changes several product statuses and fixed releases.
    fields: [summary, actions, sources, body, updated_at]
  - at: "2026-11-27T04:55:00Z"
    run_id: 2026-11-27T0355Z-intel
    type: update
    summary: >
      nginx 1.31.10 and 1.30.8 (2026-11-23) and NGINX Plus 37.3.1.1 and 37.0.9.1 fix a further flaw, CPU exhaustion when
      ssl_early_data is on (CVE-2026-132779), so the update target moves; Veeam lists its 13.1 Software and Infrastructure
      Appliances as affected by the two HTTP/2 flaws with a fix through Veeam Updater since 2026-11-25, and GitLab's Linux
      package carries nginx 1.31.9.
    fields: [headline, summary, affected_products, entities, cves, sources, evidence, sourcing_note, actions, body, updated_at]
  - at: "2026-11-28T04:51:23Z"
    run_id: 2026-11-28T0355Z-intel
    type: update
    summary: >
      Cisco's advisory, now at version 1.6 of 2026-11-27, also lists Crosswork Hierarchical Controller,
      Secure Endpoint Private Cloud Appliance, Intersight, UCS Fabric Interconnect and Optical Network
      Controller and no longer names NextFusion Platform; Fortinet now clears FortiADC, FortiWeb and
      FortiSIEM as well, keeps 29 product names under investigation and says it remediated FortiVoice
      Cloud and FortiEdge Cloud; Synology's revisions updated APM's fix status to 2.0.2-88107.
    fields: [actions, body, evidence, summary]
  - at: "2026-12-02T05:17:38Z"
    run_id: 2026-12-02T0355Z-intel
    type: update
    summary: >
      HPE Networking's bulletin HPESBNW05199 lists Central On-Premises (fix to be determined), the Private
      5G Management Dashboard (fixed in 1.25.2.3), ArubaOS-CX 10.17 and 10.18 with gNMI enabled (fix to be
      determined) and SD-WAN Orchestrator (nginx package update) as embedding the vulnerable HTTP/2 stack,
      and knows of no exploit code against its products.
    fields: [affected_products, entities, sources]
  - at: "2026-12-02T19:15:56Z"
    run_id: 2026-12-02T1823Z-intel
    type: update
    summary: >
      Zimbra's release notes for ZCS 10.1.22 of 2026-12-02 list patches it calls NGINX2Root for the
      bundled NGINX proxy under five CVE ids: CVE-2026-97629 is one that nginx.org lists as a TLS session
      ticket flaw fixed earlier in 1.30.6 and 1.31.7, and the row lists neither the HTTP/3 flaw nor the
      resolver flaw of the five above.
    fields: [affected_products, body, entities, sources]
  - at: "2026-12-06T14:51:52Z"
    run_id: 2026-12-06T1406Z-audit
    type: update
    summary: >
      Cisco's advisory version 1.9 (2026-12-03) moves UCS Director to not affected and adds Intersight,
      and Singapore's CSA says CVE-2026-123007 is reportedly being actively exploited without naming a
      source, so exploitation is unconfirmed rather than unreported. Veeam's KB4976 was published on
      2026-11-20. Unit 42's remark on connection pressure from HTTP/2 left on elsewhere is no longer
      repeated in the Defender takeaway, and the nginx 1.31.10 and 1.30.8 release date and the CERT.at
      translation note are left to their citations.
    fields: [affected_products, body, entities, sources, summary, title, evidence]
  - at: "2026-12-13T15:29:53Z"
    run_id: 2026-12-13T1406Z-audit
    type: update
    summary: >
      nginx 1.31.11 and 1.30.9 and NGINX Plus 37.3.2.1 and 37.0.10.1, all of 2026-12-09, fix six further
      worker-process flaws, so they are the current update target. AhnLab ASEC maps the error-log traces
      of all five nginx2root flaws and the access-log trace of CVE-2026-123007, and reproduced worker
      command execution for two of the five. Synology's revision of 2026-12-09 adds a DSM 6.2 fix
      (6.2.4-25556-9).
    fields: [actions, body, headline, sources, summary]
  - at: "2026-12-18T04:40:02Z"
    run_id: 2026-12-18T0355Z-intel
    type: update
    summary: >
      HPE Networking revised HPESBNW05199 to revision 2 on 2026-12-18 and now names fixed releases for
      Central On-Premises and ArubaOS-CX, the AOS-CX builds due in the last week of December 2026, and
      adds the ArubaOS-CX 10.19 branch to the affected list.
    fields: [body]
  - at: "2026-12-20T15:44:06Z"
    run_id: 2026-12-20T1406Z-audit
    type: correction
    summary: >
      Synology's SA-26:20 has listed fixed DSM Enterprise 1.0 builds since its revision of 2026-12-11,
      which the 2026-12-13 update described as still pending, so the product needs the update rather than
      HTTP/2 turned off.
    fields: [actions, body, sources, summary]
  - at: "2026-12-27T15:13:50Z"
    run_id: 2026-12-27T1406Z-audit
    type: correction
    summary: >
      NGINX Plus 37.2.0.1 and 37.0.7.1 do not fix the mail proxy flaw CVE-2026-113425, whose fix came with
      37.3.0.1 and 37.0.8.1. R33 is affected by both HTTP/2 flaws, and R33 to R36 have no update.
    fields: [body, cves]
migrated_from: null
---

F5 and the nginx project published the nginx2root fixes ([nginx.org, 2026-11-18](https://nginx.org/en/security_advisories.html)); CERT-EU counts five vulnerabilities, all able to lead to unauthenticated code execution with the privileges of the NGINX worker process ([CERT-EU, 2026-11-18](https://cert.europa.eu/publications/security-advisories/2026-022/)). CVE-2026-123007 is an HTTP/2 flow-control overflow: cancelling queued response data makes nginx use an invalid length when copying a later response ([Rapid7, 2026-11-18](https://www.rapid7.com/blog/post/ve-cve-2026-123007-critical-nginx-http-2-integer-underflow-leads-to-rce-fixed)), and Wiz demonstrated code execution on nginx serving ordinary static files ([Wiz Research, 2026-11-18](https://www.wiz.io/blog/nginx-http2-rce-vulnerabilities)).

Rapid7 published a working proof of concept for CVE-2026-123007 against nginx 1.31.8; the exploit needs about 128 GB of HTTP/2 traffic and likely fails with concurrent clients ([Rapid7, 2026-11-18](https://www.rapid7.com/blog/post/ve-cve-2026-123007-critical-nginx-http-2-integer-underflow-leads-to-rce-fixed); [Rapid7 repository, 2026-11-18](https://github.com/sfewer-r7/CVE-2026-123007)). CERT-EU reports no exploitation in the wild and NCSC.ch rates exploitation unknown with a proof of concept available ([CERT-EU, 2026-11-18](https://cert.europa.eu/publications/security-advisories/2026-022/); [NCSC.ch, 2026-11-18](https://security-hub.ncsc.admin.ch/#/posts/13203)), while Singapore's CSA says CVE-2026-123007 is reportedly being actively exploited without naming a source ([CSA, 2026-11-26](https://www.csa.gov.sg/alerts-and-advisories/alerts/al-2026-168/)).

The memory-corruption fixes are in nginx 1.31.9 and 1.30.7 ([nginx.org, 2026-11-18](https://nginx.org/en/security_advisories.html)); nginx 1.31.10 and 1.30.8 add a fix for CPU exhaustion when ssl_early_data is on (CVE-2026-132779, affecting 1.21.4 to 1.31.9 per [nginx.org, 2026-11-27](https://nginx.org/en/security_advisories.html)), as do NGINX Plus 37.3.1.1 and 37.0.9.1 ([nginx.org, 2026-11-23](https://nginx.org/en/CHANGES); [nginx.org, 2026-11-23](https://nginx.org/en/CHANGES-1.30); [F5 NGINX Plus release notes, 2026-11-23](https://docs.nginx.com/nginx/releases/)). CERT.at lists NGINX Plus 37.3.0.1 and 37.0.8.1 as fixing four of the five (CVE-2026-123007, CVE-2026-121810, CVE-2026-123633 and CVE-2026-113425); it also says 37.2.0.1 and 37.0.7.1 already carry the fix for CVE-2026-123633 but stay affected by CVE-2026-123007 and CVE-2026-121810, and NGINX Plus R33 to R36 have no update ([CERT.at, 2026-11-18](https://www.cert.at/de/warnungen/2026/11/kritische-sicherheitslucken-in-nginx-plus-und-nginx-open-source-updates-verfugbar)).

**Exposure:** an nginx build from the first affected release of each flaw (1.9.5, 1.19.7, 0.6.18, 1.25.0 and 0.5.33) up to 1.31.8 whose configuration uses the feature: an HTTP/2 or HTTP/3 listener, the resolver with variable proxy_pass destinations plus mirror or SSI, or the mail proxy with auth_http ([nginx.org, 2026-11-18](https://nginx.org/en/security_advisories.html); [Xint, 2026-11-18](https://xint.io/blog/nginx2root-remote-code-execution)). A distribution backport can fix a flaw without changing the version nginx -v reports ([Xint, 2026-11-18](https://xint.io/blog/nginx2root-remote-code-execution)). Veeam Software Appliance and Infrastructure Appliance 13.1 are affected by the two HTTP/2 flaws and cannot disable HTTP/2; Veeam ships the fix through Veeam Updater ([Veeam, 2026-11-20](https://www.veeam.com/kb4976)). GitLab's Linux package and Docker images carry nginx 1.31.9 from 19.6.2, 19.5.9 and 19.4.11 ([GitLab, 2026-11-25](https://docs.gitlab.com/releases/patches/patch-release-gitlab-19-6-2-released/)).

**Detection:** process-creation or audit telemetry for any program started by the worker's user, since a normal nginx worker runs no external programs and that is the clearest sign of success; worker exits and core dumps in the error log mark attempts, not successes ([Xint, 2026-11-18](https://xint.io/blog/nginx2root-remote-code-execution); [CERT-EU, 2026-11-18](https://cert.europa.eu/publications/security-advisories/2026-022/)).

**Triage:** a large upload is a legitimate cause of an inbound-heavy connection and workers crash for unrelated reasons, so a program started by the worker is the discriminator, not the traffic shape alone ([Xint, 2026-11-18](https://xint.io/blog/nginx2root-remote-code-execution)).

**Defender takeaway:** update and restart nginx, because a configuration reload does not replace the running executable; disabling HTTP/2 on exposed listeners blocks only the two HTTP/2 flaws ([Xint, 2026-11-18](https://xint.io/blog/nginx2root-remote-code-execution)), and Xint gives interim measures for the others: a fixed upstream group in place of request-time DNS lookups for CVE-2026-123634, no QUIC listeners for CVE-2026-121810 and bound or firewalled mail listeners for CVE-2026-113425 ([Xint, 2026-11-18](https://xint.io/blog/nginx2root-remote-code-execution)). An empty execution-audit result after the update cannot rule out an earlier compromise, and Xint chained CVE-2026-123007 with a separate Linux kernel SCTP flaw, unpatched when it published, to reach root on the host and escape a Docker container; hosts that do not use SCTP can block the module from loading ([Xint, 2026-11-18](https://xint.io/blog/nginx2root-remote-code-execution)).

## Update — 2026-11-21T04:37:47Z

Palo Alto Networks lists PAN-OS and Panorama (virtual and M-Series) as affected by CVE-2026-123633 and CVE-2026-123007 only where the HTTP/2 option is enabled, and says it knows of no malicious exploitation; disabling HTTP/2 is its workaround ([Palo Alto Networks PSIRT, 2026-11-20](https://security.paloaltonetworks.com/CVE-2026-123633)). The fixed builds are PAN-OS 12.2.4-h3, 12.1.10-h6 and 11.2.16-h3; 12.1.7-h15, 11.2.10-h19 and 11.2.13-h6 carry an ETA of 2026-11-23, and 12.1.2 to 12.1.4 and 11.2.0 to 11.2.7 need no action ([Palo Alto Networks PSIRT, 2026-11-20](https://security.paloaltonetworks.com/CVE-2026-123633)).

Cisco's interim advisory (version 1.0, 2026-11-20) lists NX-OS Software, Smart PHY (fix 27.1.0, March 2027), the Intersight Virtual Appliance (1.1.9-0, December 2026), Cloud Hosted Services Vulnerability Management (1.30.7, November 2026) and Identity Services Engine 3.5 (3.5 Patch 5, December 2026) as affected, lists Catalyst Center, the SD-WAN Controller and Manager, ASA, FMC, FTD and UCS Central as not affected, and has IOS XE, IOS XR and UCS Director under investigation; its PSIRT knows of proof-of-concept code and of no malicious use ([Cisco PSIRT, 2026-11-20](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-nginx-nov-2026-e8jska2s)). Siemens (SSA-935812, 2026-11-20) lists five Industrial Edge device products (Cloud Device, Device Kit for arm64 and x86-64, Own Device and Virtual Device) as affected in all versions with no fix available, lists Industrial Edge Hub and the Industrial Edge Management products as not affected, and names disabling HTTP/2 or HTTP/3 on the affected listeners as the mitigation ([Siemens ProductCERT, 2026-11-20](https://cert-portal.siemens.com/productcert/html/ssa-935812.html)). Fortinet says none of its products uses NGINX Plus and is still investigating FortiManager, FortiAnalyzer, FortiAuthenticator and dozens of others ([Fortinet PSIRT, 2026-11-20](https://fortiguard.fortinet.com/psirt/FG-IR-26-279)).

## Update — 2026-11-22T04:34:41Z

Cisco's advisory is at version 1.1 (2026-11-21): UCS Director moves from under investigation to affected with the release still to be determined, Identity Services Engine is affected only on release 3.5 (3.5 Patch 5, December 2026), NX-OS Software is fixed in 10.7.2F (December 2026), and IOS XE and IOS XR remain under investigation; the affected-products table now also names Unified Contact Center Express and NextFusion Platform (release to be determined), Finesse (15.0 US3, date to be determined), License (Smart Software Manager) On-Prem (10-202701, February 2027), AI PODs for Collaboration (1.0.3, December 2026) and Webex Assistant for Meetings (1.15.16, November 2026), among others ([Cisco PSIRT, 2026-11-20](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-nginx-nov-2026-e8jska2s)). Fortinet's timeline records an update of its not-impacted list on 2026-11-21: FortiOS, FortiProxy, FortiMail, FortiNAC and FortiPAM are not impacted, while 51 product names, among them FortiManager, FortiAnalyzer, FortiAuthenticator, FortiADC, FortiWeb and FortiSIEM, remain under investigation; Fortinet lists ten nginx CVEs, five more than the five above ([Fortinet PSIRT, 2026-11-20](https://fortiguard.fortinet.com/psirt/FG-IR-26-279)). Ubuntu lists the fixes in USN-9159-1 for releases 16.04 LTS to 26.10, those for 16.04, 18.04 and 20.04 being available with Ubuntu Pro ([Ubuntu, 2026-11-19](https://usn.ubuntu.com/USN-9159-1)). Synology's SA-26:20 lists DSM 7.4, 7.3, 7.2.2, 7.2.1 and 7.1, DSM Enterprise, BeeStation OS and APM as affected by CVE-2026-123007, scores it CVSS 3.1 8.1, names DSM 7.4.1-90080-2 and 7.3.2-86009-6 as the fixed releases with the other branches ongoing, and gives turning HTTP/2 off under Control Panel, Network, Connectivity as the mitigation ([Synology, 2026-11-19](https://www.synology.com/en-global/support/security/Synology_SA_26_20)).

## Correction — 2026-11-22T14:55:42Z

Siemens' SSA-935812 does not list every Industrial Edge product: the affected ones are five device products, Industrial Edge Cloud Device, Device Kit for arm64 and x86-64, Own Device and Virtual Device, with no fix available, while Industrial Edge Hub and the Industrial Edge Management products are listed as not affected ([Siemens ProductCERT, 2026-11-20](https://cert-portal.siemens.com/productcert/html/ssa-935812.html)). Rapid7 states only that its exploit runs code with the nginx worker's permissions; it does not discuss root ([Rapid7, 2026-11-18](https://www.rapid7.com/blog/post/ve-cve-2026-123007-critical-nginx-http-2-integer-underflow-leads-to-rce-fixed)).

## Improvement — 2026-11-23T04:35:59Z

nginx.org lists ten flaws fixed in nginx 1.31.9 and 1.30.7, five more than the five above, and Fortinet's FG-IR-26-279 lists the same ten ([nginx.org, 2026-11-18](https://nginx.org/en/security_advisories.html); [Fortinet PSIRT, 2026-11-20](https://fortiguard.fortinet.com/psirt/FG-IR-26-279)). The additional five are CVE-2026-118899, an infinite loop while reading a client request body over TLS 1.3 (1.13.0 to 1.31.8, rated major); CVE-2026-120967, an SNI bypass when using client certificate validation in the stream module (1.25.5 to 1.31.8, medium); CVE-2026-125283, a buffer overflow when using alias with try_files (0.9.6 to 1.31.8, minor); CVE-2026-123640, insufficient validation in the stream ssl_preread module (1.15.2 to 1.31.8, minor); and CVE-2026-120993, a NULL pointer dereference when using PROXY protocol version 2 that affects only the mainline 1.31.4 to 1.31.8 and is fixed in 1.31.9 alone ([nginx.org, 2026-11-18](https://nginx.org/en/security_advisories.html)). NCSC-NL scores them CVSS 4.0 8.7 (CVE-2026-118899), 6.3 (CVE-2026-120967) and 6.9 (CVE-2026-120993, CVE-2026-123640 and CVE-2026-125283) ([NCSC-NL, 2026-11-18](https://advisories.ncsc.nl/2026/ncsc-2026-0506.html)), and Fortinet rates CVE-2026-118899 high and the other four medium ([Fortinet PSIRT, 2026-11-20](https://fortiguard.fortinet.com/psirt/FG-IR-26-279)). Updating to 1.31.9 or 1.30.7 covers all ten ([nginx.org, 2026-11-18](https://nginx.org/en/security_advisories.html)).

## Update — 2026-11-26T05:07:20Z

Unit 42 published a first-person account of reaching pre-authentication code execution through CVE-2026-123633 as the non-root NGINX worker on a two-VM lab target running 1.31.8: the first attempt recovered a libc address without a shell and the second opened an interactive shell. The chain needed a non-default configuration and a separate memory disclosure that F5 assessed as limited to a non-typical configuration and has not given a CVE, whose details Unit 42 withholds ([Unit 42, 2026-11-24](https://unit42.paloaltonetworks.com/cve-2026-123633-nginx-http2-vulnerability/)). The tested path needs HTTP/2 on the listener and a reverse-proxy route whose upstream is a variable resolved at request time, with free worker connections at or below one sixteenth of worker_connections; static upstream routes still need review, and Unit 42 publishes no confirmed indicators of compromise. A log signal Unit 42 gives is the error-log warning that worker connections are not enough and are being reused, which needs the warn log level ([Unit 42, 2026-11-24](https://unit42.paloaltonetworks.com/cve-2026-123633-nginx-http2-vulnerability/)). Raising worker_connections adds only headroom and disabling HTTP/2 on some listeners leaves extra HTTP/1.1 connections, so neither replaces the upgrade; no source reports exploitation.

Palo Alto Networks removed the ETA for 12.1.7-h15, 11.2.10-h19 and 11.2.13-h6 on 2026-11-24 because those builds are released, so every fixed build named above is available, marked PAN-OS 11.1 and 10.2 as not impacted, and says the impacted products for CVE-2026-121810, CVE-2026-123634 and CVE-2026-113425 are the same as for the two HTTP/2 flaws; it knows of no malicious exploitation ([Palo Alto Networks, 2026-11-20](https://security.paloaltonetworks.com/CVE-2026-123633)). Cisco's advisory, at version 1.5 of 2026-11-26 then, had rated the flaws High rather than Critical since version 1.2 of 2026-11-23, lists IOS XE as not affected, gives NX-OS 10.3.11, 10.4.9, 10.5.7, 10.6.5 and 10.7.1 in place of 10.7.2F, lists Catalyst Center with bug IDs and fixes 3.3.3 and 3.4.1 (dates to be determined) where it was listed as not affected, and writes the Finesse fix as 15.0(1)SU3 with Unified Intelligence Center on the same release ([Cisco, 2026-11-20](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-nginx-nov-2026-e8jska2s)). Fortinet's advisory then listed FortiManager and FortiAnalyzer as not impacted and still had FortiAuthenticator and dozens of other products under investigation ([Fortinet PSIRT, 2026-11-20](https://fortiguard.fortinet.com/psirt/FG-IR-26-279)). Synology's SA-26:20, revised on 2026-11-24 and 2026-11-26, now lists fixed builds beyond DSM 7.4 and 7.3: 7.2.2-72806-11 for DSM 7.2.2, 7.2.1-69057-14 for DSM 7.2.1, 7.1.1-42962-10 for DSM 7.1 and 1.5.6-68000 for BeeStation OS 1.5, with DSM Enterprise 1.0 still listed as ongoing ([Synology, 2026-11-19](https://www.synology.com/en-global/support/security/Synology_SA_26_20)).

## Update — 2026-11-27T04:55:00Z

nginx 1.31.10 and 1.30.8, both dated 2026-11-23, carry one security fix: when ssl_early_data is configured a client might cause excessive CPU usage (CVE-2026-132779) ([nginx.org, 2026-11-23](https://nginx.org/en/CHANGES); [nginx.org, 2026-11-23](https://nginx.org/en/CHANGES-1.30)). nginx.org lists it as affecting 1.21.4 to 1.31.9 ([nginx.org, 2026-11-27](https://nginx.org/en/security_advisories.html)), so 1.31.9 and 1.30.7 fix the memory-corruption flaws but not this one; NGINX Plus 37.3.1.1 and 37.0.9.1 of the same day are security releases whose only fix is this flaw, and the 18 November Plus builds do not carry it ([F5 NGINX Plus release notes, 2026-11-23](https://docs.nginx.com/nginx/releases/)). F5's own advisory and a score were not readable, and no source states whether R33 to R36 are affected.

Veeam's KB4976 lists Veeam Software Appliance 13.1 and Veeam Infrastructure Appliance 13.1 as affected by CVE-2026-123007 and CVE-2026-123633, because their nginx has HTTP/2 enabled on a listener that proxies requests to a backend; the other three flaws do not apply ([Veeam, 2026-11-20](https://www.veeam.com/kb4976)). A fix has been in the Veeam repository since 2026-11-25, Veeam Updater checks every 12 hours and installs mandatory updates automatically on the nearest Sunday at 14:00, and until it is installed Veeam says to restrict TCP 443 on the appliances to trusted networks, because HTTP/2 cannot be disabled on them ([Veeam, 2026-11-20](https://www.veeam.com/kb4976)). GitLab's Linux package and Docker images carry nginx 1.31.9 from 19.6.2, 19.5.9 and 19.4.11, and its page does not say whether they set ssl_early_data ([GitLab, 2026-11-25](https://docs.gitlab.com/releases/patches/patch-release-gitlab-19-6-2-released/)). KB4976 also lists the Veeam Plug-In for AWS, Google Cloud and Microsoft Azure appliances as affected (install all available security updates through Veeam Updater) and Veeam Backup for Salesforce 3.2.1, which is affected by the same two HTTP/2 flaws (install the operating system vendor's update or disable HTTP/2); Veeam manages its Data Cloud services and asks for no customer action ([Veeam, 2026-11-20](https://www.veeam.com/kb4976)).

## Update — 2026-11-28T04:51:23Z

Cisco's advisory is at version 1.6 of 2026-11-27 (updated affected products), still rates the flaws High and knows of no malicious use; besides the products named above, its table lists Crosswork Hierarchical Controller (11.0.4 and 12.0.1, November 2026), Secure Endpoint Private Cloud Appliance (PC 4.2.10, December 2026) and Intersight (1.30.7 and 1.31.f, December 2026), with UCS Fabric Interconnect and Optical Network Controller still to be determined, among about two dozen products ([Cisco PSIRT, 2026-11-20](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-nginx-nov-2026-e8jska2s)). NextFusion Platform, named in the 2026-11-22 section, does not appear in it ([Cisco PSIRT, 2026-11-20](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-nginx-nov-2026-e8jska2s)).

Fortinet's FG-IR-26-279 now lists FortiADC, FortiWeb and FortiSIEM as not impacted, as it does FortiManager and FortiAnalyzer, keeps 29 product names under investigation, FortiAuthenticator among them, and says it has remediated the issue in FortiVoice Cloud and FortiEdge Cloud, so customers need not act ([Fortinet PSIRT, 2026-11-20](https://fortiguard.fortinet.com/psirt/FG-IR-26-279)). Synology's SA-26:20 revisions of 2026-11-24 and 2026-11-25 updated the fix status for APM, for which versions 2.0, 1.2, 1.1 and 1.0 should upgrade to 2.0.2-88107 or above ([Synology, 2026-11-19](https://www.synology.com/en-global/support/security/Synology_SA_26_20)).

## Update — 2026-12-02T05:17:38Z

HPE Networking's bulletin HPESBNW05199 of 2026-12-01 (status Investigating; CVE-2026-123007 and CVE-2026-123633, CVSS 3.1 8.1) lists which of its products embed the vulnerable NGINX HTTP/2 stack: Central On-Premises 2.5.8.13 and below and 3.0.4.4 and below, with the resolution still to be determined; the Private 5G Management Dashboard 1.25.2.2 and below, fixed in 1.25.2.3 and above; ArubaOS-CX 10.17 and 10.18 only where gNMI is enabled and port 9339 is reachable, which is not the default, with the resolution to be determined; and SD-WAN Orchestrator 9.7.0 and above, with 9.6.0 and above affected on IPv6 only, where HPE's remedy for on-premises Orchestrators is an update of the nginx package from its security repository followed by an nginx restart ([HPE Networking, 2026-12-01](https://csaf.arubanetworking.hpe.com/2026/hpe_networking_-_hpesbnw05199.txt)). HPE lists ClearPass, AOS-8, AOS-10, Instant APs, AirWave and NetEdit among the products not affected and knows of no public discussion or exploit code that targets its products ([HPE Networking, 2026-12-01](https://csaf.arubanetworking.hpe.com/2026/hpe_networking_-_hpesbnw05199.txt)).

## Update — 2026-12-02T19:15:56Z

Zimbra's release notes for ZCS 10.1.22, dated 2026-12-02, list one security fix: patches it calls NGINX2Root for the bundled NGINX proxy component, backported from upstream, under CVE-2026-123007, CVE-2026-123633, CVE-2026-113425, CVE-2026-118899 and CVE-2026-97629 ([Zimbra, 2026-12-02](https://wiki.zimbra.com/wiki/Zimbra_Releases/10.1.22)). The row files CVE-2026-97629 with the others, although nginx.org lists it as a TLS session ticket flaw fixed in 1.30.6 and 1.31.7, ahead of the 1.30.7 and 1.31.9 fixes above ([nginx.org, 2026-11-27](https://nginx.org/en/security_advisories.html)). The row lists neither the HTTP/3 flaw nor the resolver flaw above ([Zimbra, 2026-12-02](https://wiki.zimbra.com/wiki/Zimbra_Releases/10.1.22)).

## Update — 2026-12-06T14:51:52Z

Cisco's advisory is at version 1.9 of 2026-12-03: it changes UCS Director from affected to not affected, adds Intersight (1.30.7 and 1.31.f, December 2026) and updates the fixed-release information ([Cisco PSIRT, 2026-11-20](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-nginx-nov-2026-e8jska2s)). Singapore's CSA alert of 2026-11-26 says CVE-2026-123007 is reportedly being actively exploited and that a proof-of-concept exploit is publicly available; it names no source for the exploitation report ([CSA, 2026-11-26](https://www.csa.gov.sg/alerts-and-advisories/alerts/al-2026-168/)). Veeam's KB4976 was first published on 2026-11-20 and last modified on 2026-11-25, the day the fix reached Veeam Updater ([Veeam, 2026-11-20](https://www.veeam.com/kb4976)).

## Update — 2026-12-13T15:29:53Z

nginx 1.31.11 and 1.30.9, both dated 2026-12-09, fix six further worker-process flaws: a use-after-free when a subrequest is created while the request body is being discarded (CVE-2026-137663), a segmentation fault with TLSv1.3 when a connection moves to keepalive with a pending write (CVE-2026-141128), a buffer overflow with the "underscores_in_headers" directive when proxying a crafted request to FastCGI, SCGI or uwsgi backends (CVE-2026-141132), disclosure of uninitialized worker memory through the $document_root variable when "root" or "alias" use variables that can hold null characters (CVE-2026-141133), a use-after-free with HTTP/3 and OCSP stapling or "ssl_ocsp" (CVE-2026-141135), and a buffer overflow when the mp4 module processes a crafted file (CVE-2026-141138) ([nginx.org, 2026-12-09](https://nginx.org/en/CHANGES); [nginx.org, 2026-12-09](https://nginx.org/en/CHANGES-1.30)). NGINX Plus PLS.37.3.2.1 and PLS.37.0.10.1, also of 2026-12-09, are security releases with the same six fixes ([F5 NGINX Plus release notes, 2026-12-09](https://docs.nginx.com/nginx/releases/)). The release notes do not mention exploitation. Synology revised SA-26:20 on 2026-12-09 to list DSM 6.2 as fixed in 6.2.4-25556-9, while DSM Enterprise 1.0 is still listed as ongoing ([Synology, 2026-11-19](https://www.synology.com/en-global/support/security/Synology_SA_26_20)).

AhnLab ASEC maps what the five nginx2root flaws leave in the logs. For CVE-2026-123007 the access log shows many HEAD requests answered with 206 Partial Content from one address during the memory-leak phase, and the error log shows workers ending on signal 6, with SIGCHLD lines naming the PID of a shell-started child at notice, info or debug level; for the HTTP/2 use-after-free and the HTTP/3 flaw, a "worker_connections are not enough, reusing connections" warning followed by a worker ending on signal 11; for the resolver flaw, a "could not cancel … resolving" alert, then "http request count is zero while closing request" and signal 11; for the mail proxy flaw, only signal 11 in the error log and a kernel segfault record ([AhnLab ASEC, 2026-12-06](https://asec.ahnlab.com/en/96989/)). AhnLab reproduced worker command execution for CVE-2026-123007 and the mail proxy flaw, and only worker crashes for the other three with the public proofs of concept; it puts the worker's process lineage first, since a standard worker runs no external programs, and says that for the mail proxy flaw success is hard to judge from application logs alone ([AhnLab ASEC, 2026-12-06](https://asec.ahnlab.com/en/96989/)).

## Update — 2026-12-18T04:40:02Z

HPE Networking revised bulletin HPESBNW05199 to revision 2 on 2026-12-18 and now names fixed releases where the earlier revision left the resolution to be determined: Central On-Premises 3.0.4.5 and above, and 2.5.8.14 and above with an ETA in the first half of January 2027; and ArubaOS-CX 10.17.1050, 10.18.2010 and 10.19.0010 and above, each with an ETA in the last week of December 2026 ([HPE Networking, 2026-12-01](https://csaf.arubanetworking.hpe.com/2026/hpe_networking_-_hpesbnw05199.txt)). The Private 5G Management Dashboard fix stays at 1.25.2.3 and above, and the revision adds the 10.19 branch to the affected ArubaOS-CX list, which now reads 10.19.0002 and below ([HPE Networking, 2026-12-01](https://csaf.arubanetworking.hpe.com/2026/hpe_networking_-_hpesbnw05199.txt)).

ArubaOS-CX is impacted only where gNMI is enabled and port 9339 is reachable; HPE says gNMI is not enabled by default and urges customers to strictly control inbound access to port 9339 on switches where it is enabled ([HPE Networking, 2026-12-01](https://csaf.arubanetworking.hpe.com/2026/hpe_networking_-_hpesbnw05199.txt)). HPE still states it is not aware of public discussion or exploit code that targets the listed vulnerability on its products as of the advisory's release date ([HPE Networking, 2026-12-01](https://csaf.arubanetworking.hpe.com/2026/hpe_networking_-_hpesbnw05199.txt)).

## Correction — 2026-12-20T15:44:06Z

Synology's SA-26:20 has listed DSM Enterprise 1.0 as fixed in 1.0.1-101205-1 or 1.0.1-101795-1 or above since its revision of 2026-12-11, two days before an earlier update described that fix as still ongoing, so the product needs the update rather than HTTP/2 turned off ([Synology, 2026-11-19](https://www.synology.com/en-global/support/security/Synology_SA_26_20)).

## Correction — 2026-12-27T15:13:50Z

NGINX Plus 37.2.0.1 and 37.0.7.1 do not fix the mail proxy flaw CVE-2026-113425. F5's release notes list its fix under 37.3.0.1 and 37.0.8.1 ([F5, 2026-11-23](https://docs.nginx.com/nginx/releases/)), although CERT.at's affected range ends at 37.2.0 and 37.0.7 ([CERT.at, 2026-11-18](https://www.cert.at/de/warnungen/2026/11/kritische-sicherheitslucken-in-nginx-plus-und-nginx-open-source-updates-verfugbar)). R33 is affected by CVE-2026-123007 and CVE-2026-123633 as well ([Wiz, 2026-11-18](https://www.wiz.io/blog/nginx-http2-rce-vulnerabilities)), F5's CVE record gives the same range for CVE-2026-121810, and there are no updates for R33 to R36 ([CERT.at, 2026-11-18](https://www.cert.at/de/warnungen/2026/11/kritische-sicherheitslucken-in-nginx-plus-und-nginx-open-source-updates-verfugbar)).

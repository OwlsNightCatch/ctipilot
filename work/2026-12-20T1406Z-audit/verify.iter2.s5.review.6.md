# review entries/2026-12-17/cisco-asa-and-ftd-cve-2026-131524-vpn-web-server-heap.md against ccc202add47dabdf239dd37ccb8f46ecef5bba49 for 2026-12-20T1406Z-audit: current state and every change whole; collapsed: sources 6/6, evidence 3/3, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-131524, Cisco Secure Firewall ASA and FTD: VPN web server flaw may allow unauthenticated code execution, exploited (CVSS 10.0)"
    5  headline: "Cisco ASA and FTD VPN flaw CVE-2026-131524 is exploited and in KEV; update now, no workaround"
    6  summary: >
    7    Cisco says its PSIRT became aware in November 2026 of active exploitation of CVE-2026-131524 (CVSS 3.1 10.0), a flaw in the VPN web server of Secure Firewall ASA and FTD software that could let an unauthenticated remote attacker execute arbitrary code and that CISA names a heap-based buffer overflow. Devices are exposed when SSL VPN or IKEv2 remote access with client services is enabled; Cisco lists no workaround and CISA lists the flaw in KEV. The first fixed releases of Cisco's September 2026 hardening advisory fix it, while four companion SSL VPN flaws need the builds of a separate advisory.
    8  discovered_at: "2026-12-17T04:25:51Z"
    9  updated_at: "2026-12-20T15:50:14Z"
   10  event_date: "2026-12-16"
   11  run_id: 2026-12-17T0355Z-intel
   12  priority: critical
   13  immediate_action:
   14    title: "Update Cisco ASA and FTD with SSL VPN or IKEv2 remote access enabled"
   15    action: >
   16      Cisco says its PSIRT became aware of active exploitation of CVE-2026-131524 in November 2026, a CVSS 10.0 flaw in the ASA and FTD VPN web server that could let an unauthenticated attacker execute arbitrary code, with no workaround. Upgrade every ASA and FTD that has SSL VPN or IKEv2 remote access with client services enabled to a build in the Fixed Releases table of Cisco's SSL VPN advisory, which Cisco names as the most complete fix coverage, today, then treat each such device as potentially compromised, because Censys says the upgrade does not evict an attacker already on it.
   17  tags: [vulnerabilities, rce, pre-auth, actively-exploited, cisa-kev, patch-available]
   18  regions: [global]
   19  sectors: [public-sector]
   20  entities: ["product:cisco-secure-firewall-adaptive-security-appliance-asa", "product:cisco-secure-firewall-threat-defense-ftd"]
   21  techniques: [T1190]
   22  affected_products: ["Cisco Secure Firewall ASA Software", "Cisco Secure Firewall Threat Defense (FTD) Software"]
   23  cves:
   24    - id: CVE-2026-131524
   25      cvss: "10.0"
   26      epss: null
   27      type: rce
   28      vector: zero-click
   29      auth: pre-auth
   30      status: [exploited, cisa-kev, patch-available]
   31      affected: "ASA and FTD running a vulnerable release (the first fixed releases are listed in Cisco's September 2026 hardening advisory; Censys lists the affected builds), with SSL VPN or IKEv2 remote access with client services enabled"
   32      fixed: "The first fixed release per train in Cisco's September 2026 security hardening advisory"
   33    - id: CVE-2026-131525
   34      cvss: "7.4"
   35      epss: null
   36      type: auth-bypass
   37      vector: zero-click
   38      auth: pre-auth
   39      status: [patch-available]
   40      affected: "ASA and FTD running a vulnerable release with remote SSL VPN and a tunnel group whose authentication method needs interactive follow-up steps, such as LDAP, RADIUS or LOCAL"
   41      fixed: "The builds in the Fixed Releases table of Cisco advisory cisco-sa-asaftd-authbypass-h79qD82x (ASA 9.20.4.54, 9.22.3.50, 9.24.10.3; FTD 7.4.12-HZ-3, 7.6.10-ES-1, 10.1.1-F-2, 10.1.1-E-1)"
   42    - id: CVE-2026-131527
   43      cvss: "6.8"
   44      epss: null
   45      type: auth-bypass
   46      vector: user-interaction
   47      auth: pre-auth
   48      status: [patch-available]
   49      affected: "ASA and FTD running a vulnerable release with remote SSL VPN and a tunnel group whose authentication method needs interactive follow-up steps, such as LDAP, RADIUS or LOCAL"
   50      fixed: "The builds in the Fixed Releases table of Cisco advisory cisco-sa-asaftd-authbypass-h79qD82x (ASA 9.20.4.54, 9.22.3.50, 9.24.10.3; FTD 7.4.12-HZ-3, 7.6.10-ES-1, 10.1.1-F-2, 10.1.1-E-1)"
   51    - id: CVE-2026-131526
   52      cvss: "5.3"
   53      epss: null
   54      type: dos
   55      vector: zero-click
   56      auth: pre-auth
   57      status: [patch-available]
   58      affected: "ASA and FTD running a vulnerable release with remote SSL VPN and a tunnel group whose authentication method needs interactive follow-up steps, such as LDAP, RADIUS or LOCAL"
   59      fixed: "The builds in the Fixed Releases table of Cisco advisory cisco-sa-asaftd-authbypass-h79qD82x (ASA 9.20.4.54, 9.22.3.50, 9.24.10.3; FTD 7.4.12-HZ-3, 7.6.10-ES-1, 10.1.1-F-2, 10.1.1-E-1)"
   60    - id: CVE-2026-131529
   61      cvss: "5.3"
   62      epss: null
   63      type: auth-bypass
   64      vector: zero-click
   65      auth: pre-auth
   66      status: [patch-available]
   67      affected: "ASA and FTD running a vulnerable release with remote SSL VPN and a tunnel group whose authentication method needs interactive follow-up steps, such as LDAP, RADIUS or LOCAL"
   68      fixed: "The builds in the Fixed Releases table of Cisco advisory cisco-sa-asaftd-authbypass-h79qD82x (ASA 9.20.4.54, 9.22.3.50, 9.24.10.3; FTD 7.4.12-HZ-3, 7.6.10-ES-1, 10.1.1-F-2, 10.1.1-E-1)"
   69  sources:
        … 6 sources record(s) unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, lines 70-93
   94  closed_sources: []
   95  evidence:
        … 3 evidence record(s) unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, lines 96-104
  105  verification: multi-source
  106  sourcing_note: >
  107    Exploitation is stated by Cisco's PSIRT for its own product and restated by NCSC-CH and CISA's catalogue listing; no source names an actor, a victim count or the attackers' goal.
  108  confidence: high
  109  references: ["2026-10-30/cve-2026-76418-cisco-asa-ftd-ssl-vpn-reload-exploited"]
  110  deep_dive: false
  111  deep_dive_category: null
  112  org_triage: null
  113  classification:
  114    reliability: A
  115    credibility: 2
  116  watchlist_hit: false
  117  actions:
  118    - "Upgrade every ASA and FTD that has `webvpn enable` on an interface or IKEv2 remote access with client services enabled to a build in the Fixed Releases table of Cisco's SSL VPN advisory (ASA 9.20.4.54, 9.22.3.50 or 9.24.10.3; FTD hot fix 7.4.12-HZ-3, 7.6.10-ES-1, 10.1.1-F-2 on Secure Firewall 200 Series or 10.1.1-E-1 on other platforms; other trains migrate), because Cisco's PSIRT became aware of exploitation in November 2026 and lists no workaround."
  119    - "After upgrading, treat every ASA and FTD that ran a vulnerable release with those features enabled as potentially compromised and review its configuration, accounts and tunnel groups for changes nobody made, because Censys says the upgrade does not remove an attacker already on the device."
  120  updates:
  121    - at: "2026-12-20T15:50:14Z"
  122      run_id: 2026-12-20T1406Z-audit
  123      type: update
  124      summary: >
  125        Cisco's advisory for the four companion flaws, at version 1.1, adds DefaultRAGroup to the tunnel
  126        groups the not-affected condition covers and names SAML 2.0 single sign-on as a second configuration
  127        that is not affected.
  128      fields: [body]
  129  migrated_from: null
  130  ---
  131  
  132  Cisco's advisory of 2026-12-16 traces CVE-2026-131524 to improper handling of an internal buffer in the VPN web server of Cisco Secure Firewall ASA Software and Secure Firewall Threat Defense (FTD) Software, rated CVSS 3.1 10.0 ([Cisco PSIRT, 2026-12-16](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-asaftd-vpn-rce-r4rHZ4QV)), and CISA's catalogue names it a heap-based buffer overflow ([CISA, 2026-12-16](https://www.cisa.gov/news-events/alerts/2026/12/16/cisa-adds-22-known-exploited-vulnerabilities-catalog)). Cisco says crafted HTTP requests could let an unauthenticated, remote attacker execute arbitrary code on an affected device ([Cisco PSIRT, 2026-12-16](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-asaftd-vpn-rce-r4rHZ4QV)), and NCSC-CH specifies code execution as root or a denial of service ([NCSC-CH, 2026-12-16](https://security-hub.ncsc.admin.ch/#/posts/13385)). Cisco states that its PSIRT became aware of active exploitation in November 2026 ([Cisco PSIRT, 2026-12-16](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-asaftd-vpn-rce-r4rHZ4QV)), and CISA added the CVE to its Known Exploited Vulnerabilities catalogue on 2026-12-16 ([CISA, 2026-12-16](https://www.cisa.gov/news-events/alerts/2026/12/16/cisa-adds-22-known-exploited-vulnerabilities-catalog)). The advisory does not say who is attacking, how many organizations were hit or what the attacks achieved ([The Hacker News, 2026-12-17](https://thehackernews.com/2026/12/cisco-discloses-actively-exploited-cvss.html)).
  133  
  134  Cisco lists no workaround ([Cisco PSIRT, 2026-12-16](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-asaftd-vpn-rce-r4rHZ4QV)). It says the flaw is fixed in the first fixed releases listed in its security hardening advisory of September 2026, and points to the Fixed Software section of a separate SSL VPN advisory for the most complete fix coverage ([Cisco PSIRT, 2026-12-16](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-asaftd-vpn-rce-r4rHZ4QV)). That second advisory covers four further flaws in the remote access SSL VPN feature, three of which could let an unauthenticated, remote attacker bypass authentication or hijack a session or login and one of which, CVE-2026-131526, could let one cancel another user's login: CVE-2026-131525 (authentication bypass through a stale authentication handle, CVSS 7.4), CVE-2026-131527 (login hijack, 6.8), CVE-2026-131526 (login cancellation denial of service, 5.3) and CVE-2026-131529 (session hijack through an insufficient string comparison, 5.3). Cisco says its PSIRT is not aware of malicious use of those four ([Cisco PSIRT, 2026-12-16](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-asaftd-authbypass-h79qD82x)). A fleet already on the September builds is therefore fixed for CVE-2026-131524 only. The SSL VPN advisory's Fixed Releases table lists ASA 9.20.4.54, 9.22.3.50 and 9.24.10.3 and FTD hot fixes 7.4.12-HZ-3, 7.6.10-ES-1, 10.1.1-F-2 (Secure Firewall 200 Series) and 10.1.1-E-1 (other platforms), and says ASA 9.18 and earlier and 9.23, and FTD 7.2 and earlier, 7.7 and 10.0, migrate to a fixed release ([Cisco PSIRT, 2026-12-16](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-asaftd-authbypass-h79qD82x)).
  135  
  136  **Exposure:** an ASA or FTD running a vulnerable release with SSL VPN enabled on an interface (`webvpn enable <interface>`) or IKEv2 remote access with client services (`crypto ikev2 enable <interface> client-services`) is affected, and the running configuration shows both; Secure Firewall Management Center is not affected ([Cisco PSIRT, 2026-12-16](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-asaftd-vpn-rce-r4rHZ4QV)). The four companion flaws do not affect a device whose tunnel groups, DefaultRAGroup and DefaultWEBVPNGroup included, all use certificate authentication with SCEP enrollment disabled or SAML 2.0 single sign-on ([Cisco PSIRT, 2026-12-16](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-asaftd-authbypass-h79qD82x)).
  137  
  138  **Detection:** the advisory states no post-exploitation behaviour, so there is no behaviour-specific hunt; the telemetry that covers the device is its VPN web-server and device logs on the exposed interfaces and its configuration, account and tunnel-group change history. Censys says upgrading closes the flaw but does not remove an attacker already on the device ([Censys, 2026-12-17](https://censys.com/advisory/cve-2026-131524/)), so a device that ran a vulnerable release with those features enabled is a compromise-assessment candidate after the upgrade.
  139  
  140  **Defender takeaway:** upgrade every ASA and FTD with SSL VPN or IKEv2 client services enabled today to a build in the Fixed Releases table of Cisco's SSL VPN advisory, then assess each such device for compromise.
  141  
  142  ## Update — 2026-12-20T15:50:14Z
  143  
  144  Cisco revised its advisory for the four companion flaws to version 1.1 on 2026-12-17: a device is not affected when all tunnel groups, DefaultRAGroup and DefaultWEBVPNGroup included, use certificate authentication with SCEP enrollment disabled or SAML 2.0 single sign-on, and the `authentication` line in each tunnel group's webvpn attributes shows which ([Cisco PSIRT, 2026-12-16](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-asaftd-authbypass-h79qD82x)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain ccc202add47dabdf239dd37ccb8f46ecef5bba49: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -9 +9 @@ discovered_at: "2026-12-17T04:25:51Z"
updated_at: [-null-]{+"2026-12-20T15:50:14Z"+}
@@ -120 +120,9 @@ actions:
updates:
  [-[]-]{+- at: "2026-12-20T15:50:14Z"+}
{+    run_id: 2026-12-20T1406Z-audit+}
{+    type: update+}
{+    summary: >+}
{+      Cisco's advisory for the four companion flaws, at version 1.1, adds DefaultRAGroup to the tunnel+}
{+      groups the not-affected condition covers and names SAML 2.0 single sign-on as a second configuration+}
{+      that is not affected.+}
{+    fields: [body]+}
@@ -128 +136 @@ Cisco lists no workaround ([Cisco PSIRT, 2026-12-16](https://sec.cloudapps.cisco
… companion flaws do not affect a device whose tunnel groups, {+DefaultRAGroup and+} DefaultWEBVPNGroup included, all use certificate authentication with SCEP enrollment disabled {+or SAML 2.0 single sign-on+} ([Cisco PSIRT, 2026-12-16](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-asaftd-authbypass-h79qD82x)).
@@ -132,0 +141,4 @@ Cisco lists no workaround ([Cisco PSIRT, 2026-12-16](https://sec.cloudapps.cisco

{+## Update — 2026-12-20T15:50:14Z+}

{+Cisco revised its advisory for the four companion flaws to version 1.1 … (54 words, whole in the current state above) … line in each tunnel group's webvpn attributes shows which ([Cisco PSIRT, 2026-12-16](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-asaftd-authbypass-h79qD82x)).+}

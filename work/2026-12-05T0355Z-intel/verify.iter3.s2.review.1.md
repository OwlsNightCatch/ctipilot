# review entries/2026-10-02/cve-2026-76504-cisco-catalyst-sd-wan-manager-auth-bypass-kev.md against 165652f7afc36a4fbff204ce8d8c8372cbe18017 for 2026-12-05T0355Z-intel: current state and every change whole; collapsed: evidence 5/6, updates 2/3, sections 1/2 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-76504, Cisco Catalyst SD-WAN Manager: a percent-encoded login-path character skips the password check and mints an admin API session (CVSS 9.8)"
    5  headline: "Cisco SD-WAN Manager admin bypass: exploited, now a public Metasploit module; no workaround, fixes per train"
    6  summary: >
    7    Cisco's advisory of 2026-09-30 fixes CVE-2026-76504, an unauthenticated authentication bypass in the
    8    API of Cisco Catalyst SD-WAN Manager (formerly vManage) that gives an attacker the privileges of the admin user,
    9    regardless of configuration. Cisco says it became aware of exploitation in September 2026 and CISA added the flaw to
   10    its KEV catalog the same day; Cisco lists no workaround but added a Live Protect shield on 2026-10-02 that it calls
   11    temporary, partial protection, and NCSC Switzerland published its own advisory. Rapid7's Metasploit wrap-up of 2026-12-04 adds a module for the flaw.
   12  discovered_at: "2026-10-02T04:44:00Z"
   13  updated_at: "2026-12-05T04:44:11Z"
   14  event_date: "2026-09-30"
   15  run_id: 2026-10-02T0404Z-intel
   16  priority: critical
   17  immediate_action:
   18    title: "Patch or take offline every internet-reachable Catalyst SD-WAN Manager now"
   19    action: >
   20      Cisco confirms in-the-wild exploitation of an unauthenticated admin-level API bypass in Catalyst SD-WAN Manager
   21      and offers no workaround. Upgrade to the first fixed release of the train (20.9.10.1, 20.12.8.2, 20.15.6.1,
   22      20.18.4.1, 26.1.2.1 or 26.2.1), restrict the Manager's web and API access to known trusted hosts behind a firewall
   23      in the meantime (Cisco's Live Protect shield adds only temporary, partial protection and may block legitimate
   24      logins that use URI encoding), and open a Severity 3 TAC case with the CVE id in the title for any Manager whose
   25      logs show the encoded login-path pattern.
   26  tags: [vulnerabilities, auth-bypass, pre-auth, actively-exploited, cisa-kev, patch-available, poc-public]
   27  regions: [global, switzerland]
   28  sectors: [public-sector, technology]
   29  entities: ["product:cisco-catalyst-sd-wan-manager"]
   30  techniques: [T1190]
   31  affected_products: ["Cisco Catalyst SD-WAN Manager"]
   32  cves:
   33    - id: CVE-2026-76504
   34      cvss: "9.8"
   35      epss: 0.01096
   36      type: auth-bypass
   37      vector: zero-click
   38      auth: pre-auth
   39      status: [exploited, cisa-kev, patch-available, poc-public]
   40      affected: "Cisco Catalyst SD-WAN Manager regardless of configuration, every release before the first fixed release of its train; releases earlier than 20.9 must migrate to a fixed train"
   41      fixed: "20.9.10.1; 20.12.8.2; 20.15.6.1; 20.18.4.1; 26.1.2.1; 26.2.1 (the Cisco-managed cloud service was fixed in release 20.15.605, no customer action)"
   42  sources:
   43    - url: "https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-sdwan-webauth-xr8beuuU"
   44      publisher: "Cisco PSIRT"
   45      date: "2026-09-30"
   46      role: primary
   47    - url: "https://www.vulncheck.com/blog/revenge-of-the-sd-wan-cve-2026-76504"
   48      publisher: "VulnCheck"
   49      date: "2026-10-01"
   50      role: corroborating
   51    - url: "https://www.cisa.gov/news-events/alerts/2026/09/30/cisa-adds-one-known-exploited-vulnerability-catalog"
   52      publisher: "CISA"
   53      date: "2026-09-30"
   54      role: corroborating
   55    - url: "https://security-hub.ncsc.admin.ch/#/posts/13021"
   56      publisher: "NCSC Switzerland (Cyber Security Hub)"
   57      date: "2026-09-30"
   58      role: corroborating
   59    - url: "https://www.cisco.com/c/en/us/td/docs/routers/sdwan/26x-later/network-monitoring/network-monitoring-guide/live-protect-for-cisco-catalyst-sd-wan.html"
   60      publisher: "Cisco (Catalyst SD-WAN Network Monitoring Guide, Live Protect)"
   61      date: "2026-09-22"
   62      role: corroborating
   63    - url: "https://www.rapid7.com/blog/post/pt-cisco-atlassian-and-zimbra-etr-coverage-in-a-15-module-release"
   64      publisher: "Rapid7 (Metasploit wrap-up)"
   65      date: "2026-12-04"
   66      role: corroborating
   67  closed_sources: []
   68  evidence:
        … 5 evidence record(s) unchanged since 165652f7afc36a4fbff204ce8d8c8372cbe18017, lines 69-83
   84    - quote: "The third Cisco module targets Cisco Catalyst SD-WAN Manager via CVE-2026-76504, an authentication bypass leading to remote code execution."
   85      publisher: "Rapid7"
   86      source_url: "https://www.rapid7.com/blog/post/pt-cisco-atlassian-and-zimbra-etr-coverage-in-a-15-module-release"
   87  verification: multi-source
   88  sourcing_note: >
   89    Exploitation is Cisco's own statement, which NCSC Switzerland's advisory restates, and CISA's KEV listing names no source for its evidence, so no independent observation is shown; Rapid7 is the only source for the Metasploit module. VulnCheck reproduced the flaw independently; the mechanism below is VulnCheck's reading of the decompiled login module, not Cisco's.
   90  confidence: high
   91  references:
   92    - 2026-06-06/cve-2026-20245-cisco-catalyst-sd-wan-manager-actively-exploi
   93    - 2026-05-15/cve-2026-20182-cisco-catalyst-sd-wan-controller-manager-pre
   94  deep_dive: false
   95  deep_dive_category: null
   96  org_triage: null
   97  classification:
   98    reliability: A
   99    credibility: 1
  100  watchlist_hit: false
  101  actions:
  102    - "Upgrade every Catalyst SD-WAN Manager to the first fixed release of its train (20.9.10.1, 20.12.8.2, 20.15.6.1, 20.18.4.1, 26.1.2.1 or 26.2.1; anything earlier than 20.9 must migrate) and, until the upgrade is done, restrict the Manager's web and API access to known trusted hosts behind a firewall; Cisco's Live Protect shield for this CVE adds only temporary, partial protection and may block legitimate logins that use URI encoding."
  103    - "On every Manager that was internet-reachable before the upgrade, search serviceproxy-access.log for POSTs to the login path with a percent-encoded character from unknown addresses and vmanage-server.log for login-path requests tied to viptela-reserved- user names, and open a Severity 3 Cisco TAC case with the CVE id in the title if anything matches."
  104  updates:
  105  … 2026-10-03T04:55:00Z update: Cisco revised the advisory on 2026-10-02 (version 1.1) to add a Live Protect shield for this CVE, which it describes as temporary, partial protection that may block legitimate logins using URI encoding. The first fixed releases are unchanged and the upgrade remains Cisco's only remediation.
  113  … 2026-10-21T08:14:16Z correction internal: Cisco's Live Protect guide is dated 2026-09-22, the 'Updated' date the page shows, instead of 2026-07-01, which appears nowhere on the page; the content cited from it is unchanged.
  121    - at: "2026-12-05T04:44:11Z"
  122      run_id: 2026-12-05T0355Z-intel
  123      type: update
  124      summary: >
  125        Rapid7's Metasploit wrap-up of 2026-12-04 adds a public module for CVE-2026-76504, described as an
  126        authentication bypass leading to remote code execution, for a flaw Cisco says is exploited.
  127      fields: [title, headline, summary, tags, cves, sources, evidence, sourcing_note, body]
  128  migrated_from: null
  129  ---
  130  
  131  Cisco published an advisory on 2026-09-30 for CVE-2026-76504, an authentication bypass in the API session management of Cisco Catalyst SD-WAN Manager that lets an unauthenticated remote attacker reach the API with the privileges of the admin user ([Cisco PSIRT, 2026-09-30](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-sdwan-webauth-xr8beuuU)). Cisco states its PSIRT became aware of active exploitation in September 2026 ([Cisco PSIRT, 2026-09-30](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-sdwan-webauth-xr8beuuU)), CISA added the CVE to its Known Exploited Vulnerabilities catalog the same day ([CISA, 2026-09-30](https://www.cisa.gov/news-events/alerts/2026/09/30/cisa-adds-one-known-exploited-vulnerability-catalog)), and no source names an actor. The flaw affects the Manager regardless of configuration and Cisco lists no workaround ([Cisco PSIRT, 2026-09-30](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-sdwan-webauth-xr8beuuU)); Cisco's revision of 2026-10-02 adds a Live Protect shield that it describes as temporary, partial protection, and says the only way to remediate is to upgrade to the first fixed release ([Cisco PSIRT, 2026-09-30](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-sdwan-webauth-xr8beuuU)).
  132  
  133  VulnCheck's reproduction explains the mechanism. The application server decodes the request path when it matches its login security constraint, but Cisco's login module tests the raw, undecoded path for the string `j_security_check` before it decides whether to run the real password check, so a request to `/%6a_security_check` skips the password check ([VulnCheck, 2026-10-01](https://www.vulncheck.com/blog/revenge-of-the-sd-wan-cve-2026-76504)). The request then falls into a branch written for continuing an already trusted session, whose only gate is a substring match against four internal `viptela-reserved-` account names, and supplying any of them builds a fresh login session ([VulnCheck, 2026-10-01](https://www.vulncheck.com/blog/revenge-of-the-sd-wan-cve-2026-76504)). Two of the four accounts hit role checks on admin-only endpoints and two are expected to carry the needed permissions ([VulnCheck, 2026-10-01](https://www.vulncheck.com/blog/revenge-of-the-sd-wan-cve-2026-76504)). Cisco stresses that any single encoded character works, not only `%6a` ([Cisco PSIRT, 2026-09-30](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-sdwan-webauth-xr8beuuU)). VulnCheck counts about 1,500 internet-exposed Managers and found no legitimate public exploit as of 2026-10-01; it rejected a fake proof-of-concept repository ([VulnCheck, 2026-10-01](https://www.vulncheck.com/blog/revenge-of-the-sd-wan-cve-2026-76504)).
  134  
  135  Cisco's first fixed releases are 20.9.10.1, 20.12.8.2, 20.15.6.1, 20.18.4.1, 26.1.2.1 and 26.2.1; releases earlier than 20.9 must migrate to a fixed train, and the Cisco-managed cloud service (release 20.15.605) needed no customer action ([Cisco PSIRT, 2026-09-30](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-sdwan-webauth-xr8beuuU)). NCSC Switzerland posted its own advisory on 2026-09-30 and lists the flaw as actively exploited ([NCSC Switzerland, 2026-09-30](https://security-hub.ncsc.admin.ch/#/posts/13021)).
  136  
  137  **Exposure:** an on-premises Manager whose web or API listener is reachable from the internet or from untrusted segments; Cisco says Managers exposed to the internet with open ports are at risk, and fixed releases exist for the 20.9 and later trains, while earlier releases must migrate ([Cisco PSIRT, 2026-09-30](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-sdwan-webauth-xr8beuuU)).
  138  
  139  **Detection:** in web and application access logs on the Manager, Cisco names two sources: `serviceproxy-access.log` (under `/var/log/nms/containers/service-proxy/`) for POSTs to the login path with an encoded character from unknown or unauthorized addresses, and `vmanage-server.log` for lines about that path tied to usernames starting `viptela-reserved-` ([Cisco PSIRT, 2026-09-30](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-sdwan-webauth-xr8beuuU)). To judge whether a Manager was already accessed, Cisco says customers may open a Severity 3 TAC case with the CVE id in the title and encourages them to run `request admin-tech` first so the file can be provided to TAC ([Cisco PSIRT, 2026-09-30](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-sdwan-webauth-xr8beuuU)).
  140  
  141  **Triage:** Cisco warns that these log entries can also occur during standard operation and must be assessed against normal network posture; a `viptela-reserved-` name is an internal service account, so the signal is a login-path request with an encoded character from an address that is not part of the fabric ([Cisco PSIRT, 2026-09-30](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-sdwan-webauth-xr8beuuU)).
  142  
  143  **Defender takeaway:** upgrade to the fixed release of the train now and remove internet reachability of the Manager in the meantime (known trusted hosts only, behind a filtering device, per Cisco's hardening guide), treating Cisco's Live Protect shield as a temporary partial layer on top of that and not as a fix; a Manager that was reachable and unpatched needs the log review and TAC check above before it is considered clean.
  144  
  145  ## Update — 2026-10-03T04:55:00Z   … unchanged since 165652f7afc36a4fbff204ce8d8c8372cbe18017, 167 words, lines 145-148
  149  ## Update — 2026-12-05T04:44:11Z
  150  
  151  Rapid7's Metasploit wrap-up of 2026-12-04 adds a module for CVE-2026-76504, path linux/http/cisco_sdwan_manager_auth_bypass_rce, which it describes as an authentication bypass leading to remote code execution ([Rapid7, 2026-12-04](https://www.rapid7.com/blog/post/pt-cisco-atlassian-and-zimbra-etr-coverage-in-a-15-module-release)). Rapid7 lists it among six Emergent Threat Response modules covering actively exploited vulnerabilities across Cisco, Atlassian and Zimbra products ([Rapid7, 2026-12-04](https://www.rapid7.com/blog/post/pt-cisco-atlassian-and-zimbra-etr-coverage-in-a-15-module-release)). The wrap-up's description of the module is one line and names no affected versions or prerequisites ([Rapid7, 2026-12-04](https://www.rapid7.com/blog/post/pt-cisco-atlassian-and-zimbra-etr-coverage-in-a-15-module-release)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 165652f7afc36a4fbff204ce8d8c8372cbe18017: removed [-...-], added {+...+}, @@ gives the line numbers)

@@ -4,2 +4,2 @@ kind: vulnerability
title: "CVE-2026-76504, Cisco Catalyst SD-WAN Manager: [-one-]{+a+} percent-encoded {+login-path+} character[-in the login path-] skips the password check and mints an admin API [-session, exploited in the wild-]{+session+} (CVSS 9.8)"
headline: "Cisco[-confirms exploitation of an unauthenticated admin bypass in the-] SD-WAN [-controller;-]{+Manager admin bypass: exploited, now a public Metasploit module;+} no workaround, fixes per train"
@@ -11 +11 @@ summary: >
  temporary, partial protection, and NCSC Switzerland published its own advisory. {+Rapid7's Metasploit wrap-up of 2026-12-04 adds a module for the flaw.+}
@@ -13 +13 @@ discovered_at: "2026-10-02T04:44:00Z"
updated_at: [-"2026-10-03T04:55:00Z"-]{+"2026-12-05T04:44:11Z"+}
@@ -26 +26 @@ immediate_action:
tags: [vulnerabilities, auth-bypass, pre-auth, actively-exploited, cisa-kev, [-patch-available]-]{+patch-available, poc-public]+}
@@ -39 +39 @@ cves:
    status: [exploited, cisa-kev, [-patch-available]-]{+patch-available, poc-public]+}
@@ -62,0 +63,4 @@ sources:
  {+- url: "https://www.rapid7.com/blog/post/pt-cisco-atlassian-and-zimbra-etr-coverage-in-a-15-module-release"+}
{+    publisher: "Rapid7 (Metasploit wrap-up)"+}
{+    date: "2026-12-04"+}
{+    role: corroborating+}
@@ -79,0 +84,3 @@ evidence:
  {+- quote: "The third Cisco module targets Cisco Catalyst SD-WAN Manager via CVE-2026-76504, an authentication bypass leading to remote code execution."+}
{+    publisher: "Rapid7"+}
{+    source_url: "https://www.rapid7.com/blog/post/pt-cisco-atlassian-and-zimbra-etr-coverage-in-a-15-module-release"+}
@@ -82,3 +89 @@ sourcing_note: >
  Exploitation is Cisco's own [-statement; CISA's KEV listing and-]{+statement, which+} NCSC Switzerland's advisory [-act on it-]{+restates,+} and [-are not-]{+CISA's KEV listing names no source for its evidence, so no+} independent [-observations.-]{+observation is shown; Rapid7 is the only source for the Metasploit module.+} VulnCheck reproduced the flaw independently; the mechanism below is VulnCheck's reading of the decompiled login module, not Cisco's.
@@ -115,0 +121,7 @@ updates:
  {+- at: "2026-12-05T04:44:11Z"+}
{+    run_id: 2026-12-05T0355Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      Rapid7's Metasploit wrap-up of 2026-12-04 adds a public module for CVE-2026-76504, described as an+}
{+      authentication bypass leading to remote code execution, for a flaw Cisco says is exploited.+}
{+    fields: [title, headline, summary, tags, cves, sources, evidence, sourcing_note, body]+}
@@ -135,0 +148,4 @@ Cisco revised its advisory to version 1.1 on 2026-10-02 ("Added information abou

{+## Update — 2026-12-05T04:44:11Z+}

{+Rapid7's Metasploit wrap-up of 2026-12-04 adds a module for CVE-2026-76504, path linux/http/cisco_sdwan_manager_auth_bypass_rce, which it describes as an authentication bypass leading to remote code execution ([Rapid7, 2026-12-04](https://www.rapid7.com/blog/post/pt-cisco-atlassian-and-zimbra-etr-coverage-in-a-15-module-release)). Rapid7 lists it among six Emergent Threat Response modules covering actively exploited vulnerabilities across Cisco, Atlassian and Zimbra products ([Rapid7, 2026-12-04](https://www.rapid7.com/blog/post/pt-cisco-atlassian-and-zimbra-etr-coverage-in-a-15-module-release)). The wrap-up's description of the module is one line and names no affected versions or prerequisites ([Rapid7, 2026-12-04](https://www.rapid7.com/blog/post/pt-cisco-atlassian-and-zimbra-etr-coverage-in-a-15-module-release)).+}

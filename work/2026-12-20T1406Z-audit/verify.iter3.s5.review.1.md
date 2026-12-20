# review entries/2026-08-04/cve-2026-20079-cisco-secure-fmc-auth-bypass-root-hotfix.md against ccc202add47dabdf239dd37ccb8f46ecef5bba49 for 2026-12-20T1406Z-audit: current state and every change whole; collapsed: sources 9/10, evidence 6/7, updates 5/6, sections 3/6 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: >
    5    CVE-2026-20079 — Cisco Secure FMC: unauthenticated bypass to root (CVSS 10.0), likely exploitable
    6    only shortly after boot or on rarely used appliances
    7  headline: "Cisco replaced the hot fixes for its CVSS 10.0 Secure FMC authentication bypass with the September hardening releases"
    8  summary: >
    9    CVE-2026-20079 is a CVSS 10.0 authentication bypass in the web interface of Cisco Secure Firewall Management Center
   10    that lets an unauthenticated remote attacker execute script files and obtain root on the firewall management plane.
   11    Cisco disclosed it on 2026-03-04 (its advisory lists no workaround), published per-train hot fixes and a compromise check in revision
   12    2.0 on 2026-07-31, and has since replaced the hot fixes with its September hardening releases. VulnCheck published a working exploit chain in March, and the same interface carries the KEV-listed flaw CVE-2026-20316. CISA added this CVE to KEV on 2026-09-09, confirming active exploitation.
   13  discovered_at: "2026-08-04T04:45:00Z"
   14  updated_at: "2026-12-16T04:47:39Z"
   15  event_date: "2026-07-31"
   16  run_id: 2026-08-04T0411Z-intel
   17  priority: high
   18  immediate_action: null
   19  tags: [vulnerabilities, auth-bypass, rce, pre-auth, patch-available, actively-exploited, cisa-kev, ransomware, nation-state]
   20  regions: [global]
   21  sectors: [technology, public-sector]
   22  entities: ["actor:sandworm", "actor:qilin", "actor:uat-12197", "actor:uat-11823", "actor:uat-11988", "malware:cyclops-blink"]
   23  techniques: [T1190, T1078.001, T1068, T1505.003, T1572, T1486, T1685, T1071.004, T1136.001, T1053.003, T1087.002, T1105]
   24  affected_products: ["Cisco Secure Firewall Management Center", "Cisco Security Cloud Control Firewall Management"]
   25  cves:
   26    - id: CVE-2026-20079
   27      cvss: "10.0"
   28      epss: null
   29      type: auth-bypass
   30      vector: zero-click
   31      auth: pre-auth
   32      status: [exploited, cisa-kev, patch-available]
   33      affected: "Cisco Secure FMC Software release trains 7.0, 7.2, 7.4, 7.6, 7.7 and 10.0, regardless of device configuration; Cisco Security Cloud Control (SCC) Firewall Management was fixed server-side by Cisco with no customer action"
   34      fixed: "September 2026 hardening releases (advisory revision 2.6, 2026-09-16): 7.0 and earlier to 7.0.10, 7.2 to 7.2.12, 7.4 to 7.4.8, 7.6 to 7.6.6, 7.7 to 7.7.13, 10.0 to 10.0.2, 10.1 to 10.1.0. The earlier per-train hot fixes are superseded."
   35    - id: CVE-2026-20324
   36      cvss: "9.9"
   37      epss: null
   38      type: rce
   39      vector: zero-click
   40      auth: post-auth
   41      status: [patch-available]
   42      affected: "Cisco Secure FMC Software (sftunnel inter-device communication protocol); ASA and FTD Software confirmed not affected"
   43      fixed: "Cisco Secure FMC/ASA/FTD Hardening Release: September 2026 (per-train fixed releases in advisory); no workaround"
   44    - id: CVE-2026-20242
   45      cvss: "9.8"
   46      epss: null
   47      type: deserialization
   48      vector: zero-click
   49      auth: pre-auth
   50      status: [patch-available]
   51      affected: "Cisco Secure FMC Software with External Database Access configured (allowlisted host required); ASA and FTD Software confirmed not affected"
   52      fixed: "Cisco Secure FMC/ASA/FTD Hardening Release: September 2026; interim mitigation available (disable External Database Access entirely)"
   53  sources:
   54    - url: "https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-onprem-fmc-authbypass-5JPp45V2"
   55      publisher: "Cisco PSIRT"
   56      date: "2026-03-04"
   57      role: primary
        … 9 sources record(s) unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, lines 58-93
   94  closed_sources: []
   95  evidence:
        … 2 evidence record(s) unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, lines 96-99
  100    - quote: "In August 2026, the Cisco PSIRT became aware of active exploitation of this vulnerability."
  101      publisher: "Cisco PSIRT (advisory revision 2.5)"
        … 4 evidence record(s) unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, lines 102-110
  111  verification: multi-source
  112  sourcing_note: null
  113  confidence: high
  114  references: [2026-07-30/cisco-secure-fmc-cve-2026-20316-static-credential-exploited]
  115  deep_dive: false
  116  deep_dive_category: null
  117  org_triage: null
  118  classification:
  119    reliability: A
  120    credibility: 1
  121  watchlist_hit: false
  122  actions:
  123    - "Upgrade every Secure FMC to its September 2026 hardening release (7.0 and earlier to 7.0.10, 7.2 to 7.2.12, 7.4 to 7.4.8, 7.6 to 7.6.6, 7.7 to 7.7.13, 10.0 to 10.0.2, 10.1 to 10.1.0). Cisco replaced the earlier per-train hot fixes with these releases on 2026-09-16; there is no workaround, and no configuration makes an FMC non-vulnerable."
  124    - "Run Cisco's revised compromise check on every FMC that has been network-reachable since 2026-03-04: in expert mode, `zgrep \"package_info.*license\" /var/log/messages*` — a hit naming /var/tmp/license.tmp may indicate the chain was exploited, and Cisco directs those cases to TAC rather than to self-remediation. "
  125  updates:
  126  … 2026-09-10T05:32:00Z update: CISA added CVE-2026-20079 to its Known Exploited Vulnerabilities catalog on 2026-09-09, confirming active exploitation Cisco itself had not previously reported ("not aware of any public announcements or malicious use"). Status moves from patch-available-only to confirmed exploited; the hot fixes and compromise check this entry already describes are unchanged, but the compromise check is now the do-now priority rather than a precaution.
  136  … 2026-09-13T04:37:32Z update: Cisco Talos named three distinct post-compromise clusters exploiting this CVE and its sibling CVE-2026-20316: one deploying a web shell for credential theft, one assessed to overlap in tooling with Sandworm and deploying a Cyclops Blink variant, and one deploying Qilin-affiliate ransomware. Cisco's own advisory was separately revised to confirm it became aware of active exploitation in August 2026, and Cisco has scheduled a further hardening release for 2026-09-16.
  146  … 2026-09-18T05:04:00Z update: Cisco's promised 2026-09-16 hardening release shipped on schedule, adding two more critical, unauthenticated-adjacent root-RCE flaws to the same Secure FMC product line: CVE-2026-20324 (sftunnel arbitrary file write, requires existing low-priv credentials) and CVE-2026-20242 (Java deserialization via the External Database Access allowlist, no credentials of its own needed). Neither is reported exploited; ASA and FTD are confirmed not affected by either.
  157  … 2026-09-20T13:32:48Z correction: The remediation this entry named is superseded. Cisco revised the advisory to 2.6 on 2026-09-16, replacing the per-train hot fixes with the September 2026 hardening releases and telling customers to upgrade to those instead. The headline, the fixed-version record, the action item and two body statements now name the hardening releases; a reader following the earlier guidance would have installed a hot fix the vendor no longer recommends.
  167  … 2026-12-16T04:47:39Z update: Sophos's Counter Threat Unit published details on 2026-12-15 of FMC compromises that carried an x86-64 Cyclops Blink variant, an open-source tunnelling tool, Active Directory probing and cron-based persistence, and disputes Talos's grouping of the variant and a netcat reverse shell under one cluster.
  176    - at: "2026-12-20T15:30:04Z"
  177      run_id: 2026-12-20T1406Z-audit
  178      type: correction
  179      summary: >
  180        Cisco's advisory never said its first release lacked a fix: its revision table dates the per-train
  181        hot fixes and the first compromise check to revision 2.0 of 2026-07-31, and VulnCheck patch-diffed a
  182        fixed build in March; VulnCheck says exploitation is likely possible only shortly after boot or on
  183        appliances rarely used or logged into; Talos lists DNS-over-HTTPS resolution as a Cyclops Blink capability
  184        without saying the command-and-control address is not hardcoded.
  185      fields: [body, evidence, headline, sources, summary, title]
  186  migrated_from: null
  187  ---
  188  
  189  Cisco Secure Firewall Management Center is the box that holds the policy, the rules and the credentials for a firewall fleet, and CVE-2026-20079 gives an unauthenticated caller root on it. Cisco describes the flaw as "due to an improper system process that is created at boot time", reachable by sending crafted HTTP requests, and scores it CVSS 3.1 10.0 (CWE-288) against Secure FMC Software and Cisco Security Cloud Control Firewall Management "regardless of device configuration" ([Cisco PSIRT, 2026-03-04](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-onprem-fmc-authbypass-5JPp45V2)). Cisco's revision table, in revision 2.6 of 2026-09-16, dates the first release to 2026-03-04 and the per-train hot fixes and first compromise check to revision 2.0 on 2026-07-31; revision 2.6 replaced those hot fixes with the September hardening releases (see the correction below) ([Cisco PSIRT, 2026-03-04](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-onprem-fmc-authbypass-5JPp45V2)).
  190  
  191  The mechanics narrow the exposure. VulnCheck built a working exploit and published the chain on 2026-03-26: a startup process leaves a partial `csm_processes` session in the `sfsnort.sessions` database, and if nobody authenticates after boot that session persists and can be upgraded using a hardcoded machine-user credential, yielding the `sf_action_id` request token; an arbitrary file write through the `validateLicense` bulk AJAX endpoint on `sajaxintf.cgi` drops a Cisco-format Makeself script to `/var/tmp/license.tmp`, and calling `pjb.cgi` with `SF::UI::DataObjectLibrary::upgradeReadinessCall` makes the appliance process that file as an upgrade package, executing it as root ([VulnCheck, 2026-03-26](https://www.vulncheck.com/blog/cisco-fmc-auth-bypass-cve-2026-20079)). VulnCheck also found the precondition is fragile — dashboard interaction by a real administrator, cloud-managed session activity, or a periodic cleanup all clear the injected session — so in its assessment the realistic exploitation window is shortly after a reboot, or on appliances rarely used or logged into. That same source counts roughly 300 internet-facing FMC instances on Censys and between 600 and 700 on FOFA.
  192  
  193  CISA's KEV addition on 2026-09-09 (see the update below) confirmed active exploitation of this CVE ([CISA, 2026-09-09](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json)). The separate static low-privilege credential flaw CVE-2026-20316 on the same web interface is also KEV-listed ([CISA, 2026-07-29](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json)), and Cisco says it can be used with other Cisco Secure FMC Software vulnerabilities to elevate privileges ([Cisco PSIRT, 2026-07-29](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-fmc-static-cred-BET3Cjh)).
  194  
  195  Detection, and the discriminator: both advisories key compromise assessment on the same artifact — a `package_info.pl` invocation against `/var/tmp/license.tmp` in `/var/log/messages*`, run as root via `sudo` from the `www` account. Talos calls `package_info.pl` a legitimate utility the actor abused to run the file, so the `/var/tmp/license.tmp` path is the signal rather than the command ([Cisco Talos, 2026-09-09](https://blog.talosintelligence.com/fmc-ongoing-exploitation/)). Because the injected session only survives while no administrator has authenticated, correlate any unauthenticated web-UI activity against appliance boot and uptime records — a request sequence reaching CGI endpoints with no preceding interactive login, minutes after a reboot, is the shape here. Cisco notes that "If the FMC management interface does not have public internet access, the attack surface that is associated with this vulnerability is reduced" ([Cisco PSIRT, 2026-03-04](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-onprem-fmc-authbypass-5JPp45V2)).
  196  
  197  **Defender takeaway:** upgrade every Secure FMC to the September 2026 hardening release, because there is no workaround, and run Cisco's `license.tmp` compromise check on every FMC that has been reachable since Cisco's disclosure; an FMC with local accounts nobody created, unexpected cron entries or recurring outbound beacons matches what Sophos found on compromised FMCs, where the attackers also reached critical domain infrastructure through administrative accounts Sophos believes were compromised, with no telemetry showing whether the implant or the tunnel enabled it ([Sophos, 2026-12-15](https://www.sophos.com/en-us/blog/additional-details-on-cisco-fmc-attacks-delivering-cyclops-blink)).
  198  
  199  ## Update — 2026-09-10T05:32:00Z   … unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, 83 words, lines 199-202
  203  ## Update — 2026-09-13T04:37:32Z
  204  
  205  Cisco Talos confirmed active exploitation by three distinct post-compromise clusters ([Cisco Talos, 2026-09-09](https://blog.talosintelligence.com/fmc-ongoing-exploitation/)). UAT-12197 exploited this CVE alone, planting a JSP web shell in the CSM Tomcat webroot and a JAR-based command executor used to query the FMC's internal user database for credentials ([Cisco Talos, 2026-09-09](https://blog.talosintelligence.com/fmc-ongoing-exploitation/)). UAT-11823 exploited both this CVE and CVE-2026-20316 together; Talos states the cluster "overlaps in tooling with the Sandworm APT actor" ([Cisco Talos, 2026-09-09](https://blog.talosintelligence.com/fmc-ongoing-exploitation/)), replacing the appliance's license.tmp file with a malicious root-executed package before deploying a variant of Cyclops Blink, the modular implant the US and UK previously attributed to Sandworm. UAT-11988 entered via CVE-2026-20316's static credential alone and, after AD/MySQL credential harvesting, tunnel-based lateral movement and disabling security tooling, deployed ransomware whose subsequent actions Talos found "were consistent with those of Qilin ransomware affiliates" ([Cisco Talos, 2026-09-09](https://blog.talosintelligence.com/fmc-ongoing-exploitation/)). Cisco's own advisory was separately revised (revision 2.5) to confirm it became aware of active exploitation of this vulnerability in August 2026 ([Cisco PSIRT, 2026-03-04](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-onprem-fmc-authbypass-5JPp45V2)), and Cisco has scheduled a further comprehensive Secure FMC/ASA/FTD hardening release for 2026-09-16 ([Cisco PSIRT advance notification, 2026-09-09](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-notice-jfxK98ZP)).
  206  
  207  A JSP file appearing in the CSM Tomcat webroot, or a JAR-based executor querying the FMC's own user database, is UAT-12197's signature; Talos lists DNS-over-HTTPS IP resolution among the Cyclops Blink variant's capabilities, so DoH lookups from the FMC management-plane process are a discriminator; and a SOCKS5 proxy or reverse-SSH tunnel originating from the FMC and forwarding LDAP, LDAPS, Kerberos, SMB or NetBIOS/WinRM traffic toward the internal directory is UAT-11988's lateral-movement signature, worth treating as an active-compromise indicator whether or not ransomware has yet deployed.
  208  
  209  ## Update — 2026-09-18T05:04:00Z   … unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, 144 words, lines 209-212
  213  ## Correction — 2026-09-20T13:32:48Z
  214  
  215  The per-train hot fixes are no longer Cisco's remediation for CVE-2026-20079. Revision 2.6 of the advisory, dated 2026-09-16, records "Replaced hot fixes with the security hardening releases", and the Fixed Releases table now reads 7.0 and earlier to 7.0.10, 7.2 to 7.2.12, 7.4 to 7.4.8, 7.6 to 7.6.6, 7.7 to 7.7.13, 10.0 to 10.0.2 and 10.1 to 10.1.0 ([Cisco PSIRT, 2026-03-04](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-onprem-fmc-authbypass-5JPp45V2)). Cisco adds that the hardening releases carry this fix "as well as multiple other internally discovered vulnerabilities" and recommends upgrading to them, directing anyone who still needs hot-fix detail to its support centre. An appliance patched with the earlier hot fix is fixed for this flaw but not for the rest of the hardening release.
  216  
  217  ## Update — 2026-12-16T04:47:39Z   … unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, 304 words, lines 217-224
  225  ## Correction — 2026-12-20T15:30:04Z
  226  
  227  Cisco's revision table shows when the per-train hot fixes and the first compromise check were added (revision 2.0, 2026-07-31) but does not say the advisory's first release on 2026-03-04 had no fix, and VulnCheck patch-diffed a fixed build in March, so the claim that the flaw went unpatched for five months is withdrawn ([Cisco PSIRT, 2026-03-04](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-onprem-fmc-authbypass-5JPp45V2); [VulnCheck, 2026-03-26](https://www.vulncheck.com/blog/cisco-fmc-auth-bypass-cve-2026-20079)). VulnCheck says exploitation is likely possible only shortly after boot or on appliances rarely used or logged into ([VulnCheck, 2026-03-26](https://www.vulncheck.com/blog/cisco-fmc-auth-bypass-cve-2026-20079)). Talos lists DNS-over-HTTPS IP resolution as a capability of the Cyclops Blink variant without saying the command-and-control address is not hardcoded ([Cisco Talos, 2026-09-09](https://blog.talosintelligence.com/fmc-ongoing-exploitation/)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain ccc202add47dabdf239dd37ccb8f46ecef5bba49: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -4,2 +4,4 @@ kind: vulnerability
title: [-"CVE-2026-20079-]{+>+}
{+  CVE-2026-20079+} — Cisco Secure [-Firewall Management Center:-]{+FMC:+} unauthenticated[-authentication-] bypass to [-root, unpatched for five months and only exploitable in a post-boot window-]{+root+} (CVSS [-10.0)"-]{+10.0), likely exploitable+}
{+  only shortly after boot or on rarely used appliances+}
headline: "Cisco[-has-] replaced the hot fixes for its CVSS 10.0 Secure FMC …
@@ -9,2 +11,2 @@ summary: >
  Cisco disclosed it on 2026-03-04 [-with no patch and-]{+(its advisory lists+} no [-workaround, added-]{+workaround), published+} per-train hot fixes and a compromise check {+in revision+}
{+  2.0+} on 2026-07-31, and has since replaced the hot fixes with …
@@ -54 +56 @@ sources:
    date: [-"2026-08-03"-]{+"2026-03-04"+}
@@ -99 +101 @@ evidence:
    publisher: "Cisco PSIRT (advisory revision [-2.5, 2026-09-09)"-]{+2.5)"+}
@@ -173,0 +176,10 @@ updates:
  {+- at: "2026-12-20T15:30:04Z"+}
{+    run_id: 2026-12-20T1406Z-audit+}
{+    type: correction+}
{+    summary: >+}
{+      Cisco's advisory never said its first release lacked a fix: its revision table dates the per-train+}
{+      hot fixes and the first compromise check to revision 2.0 of 2026-07-31, and VulnCheck patch-diffed a+}
{+      fixed build in March; VulnCheck says exploitation is likely possible only shortly after boot or on+}
{+      appliances rarely used or logged into; Talos lists DNS-over-HTTPS resolution as a Cyclops Blink capability+}
{+      without saying the command-and-control address is not hardcoded.+}
{+    fields: [body, evidence, headline, sources, summary, title]+}
@@ -177 +189 @@ migrated_from: null
… Cloud Control Firewall Management "regardless of device configuration" ([Cisco PSIRT, [-2026-08-03](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-onprem-fmc-authbypass-5JPp45V2)). What makes this worth acting on now rather than-]{+2026-03-04](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-onprem-fmc-authbypass-5JPp45V2)). Cisco's revision table,+} in [-March is the timeline:-]{+revision 2.6 of 2026-09-16, dates+} the [-advisory went out on-]{+first release to+} 2026-03-04[-with no fix and no workaround,-] and the per-train hot fixes[-plus the first compromise-check guidance only arrived with advisory version 2.0 on 2026-07-31,-] and [-Cisco has revised that-]{+first compromise+} check [-several times since, v2.1 and v2.2 the same day and v2.3 and v2.4-]{+to revision 2.0+} on [-2026-08-05 ([Cisco PSIRT, 2026-09-16](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-onprem-fmc-authbypass-5JPp45V2)). For roughly five months the only available response was exposure reduction. Those hot fixes are no longer the remediation:-]{+2026-07-31;+} revision 2.6[-of 2026-09-16-] replaced [-them-]{+those hot fixes+} with the September hardening releases (see the correction [-below).-]{+below) ([Cisco PSIRT, 2026-03-04](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-onprem-fmc-authbypass-5JPp45V2)).+}
@@ -179 +191 @@ Cisco Secure Firewall Management Center is the box that holds the policy, the ru
The mechanics [-explain why exposure is narrower than a CVSS 10.0 suggests, and why-]{+narrow+} the [-detection guidance matters more than usual.-]{+exposure.+} VulnCheck built a working exploit and published the chain on … exploitation window is shortly after a reboot, or on appliances [-nobody logs-]{+rarely used or logged+} into. That same source counts roughly 300 internet-facing FMC instances …
@@ -183 +195 @@ CISA's KEV addition on 2026-09-09 (see the update below) confirmed active exploi
… `/var/log/messages*`, run as root via `sudo` from the `www` account. [-Legitimate FMC upgrades and licensing operations do-]{+Talos calls `package_info.pl` a legitimate utility the actor abused to+} run [-`package_info.pl`,-]{+the file,+} so the [-file-]{+`/var/tmp/license.tmp`+} path is the signal rather than the [-command: a genuine upgrade references a package under Cisco's own upgrade directories, not a temporary file in `/var/tmp`.-]{+command ([Cisco Talos, 2026-09-09](https://blog.talosintelligence.com/fmc-ongoing-exploitation/)).+} Because the injected session only survives while no administrator has … interactive login, minutes after a reboot, is the shape here.[-Hardening beyond the fixed release is exposure reduction;-] Cisco notes that "If the FMC management interface does not … the attack surface that is associated with this vulnerability is [-reduced", and low-touch appliances that nobody logs into are precisely the ones that stay exploitable longest.-]{+reduced" ([Cisco PSIRT, 2026-03-04](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-onprem-fmc-authbypass-5JPp45V2)).+}
@@ -193 +205 @@ CISA added CVE-2026-20079 to its Known Exploited Vulnerabilities catalog on 2026
… affiliates" ([Cisco Talos, 2026-09-09](https://blog.talosintelligence.com/fmc-ongoing-exploitation/)). Cisco's own advisory was separately revised [-(v2.5, 2026-09-09)-]{+(revision 2.5)+} to confirm it became aware of active exploitation of this vulnerability in August 2026 ([Cisco PSIRT, [-2026-09-09](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-onprem-fmc-authbypass-5JPp45V2)),-]{+2026-03-04](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-onprem-fmc-authbypass-5JPp45V2)),+} and Cisco has scheduled a further comprehensive Secure FMC/ASA/FTD hardening …
@@ -195 +207 @@ Cisco Talos confirmed active exploitation by three distinct post-compromise clus
… executor querying the FMC's own user database, is UAT-12197's signature; [-a-]{+Talos lists DNS-over-HTTPS IP resolution among the+} Cyclops Blink [-deployment resolves its command-and-control address over DNS-over-HTTPS rather than a hardcoded address,-]{+variant's capabilities,+} so DoH lookups from the FMC management-plane process are a …
@@ -203 +215 @@ Cisco's promised 2026-09-16 hardening release shipped on schedule, adding two mo
… 7.7.13, 10.0 to 10.0.2 and 10.1 to 10.1.0 ([Cisco PSIRT, [-2026-09-16](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-onprem-fmc-authbypass-5JPp45V2)).-]{+2026-03-04](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-onprem-fmc-authbypass-5JPp45V2)).+} Cisco adds that the hardening releases carry this fix "as …
@@ -211,0 +224,4 @@ Talos attributed the Cyclops Blink variant and a netcat reverse shell to the sin

{+## Correction — 2026-12-20T15:30:04Z+}

{+Cisco's revision table shows when the per-train hot fixes and the first … (102 words, whole in the current state above) … variant without saying the command-and-control address is not hardcoded ([Cisco Talos, 2026-09-09](https://blog.talosintelligence.com/fmc-ongoing-exploitation/)).+}

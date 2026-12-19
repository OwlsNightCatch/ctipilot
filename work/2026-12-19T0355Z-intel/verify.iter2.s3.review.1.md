# review entries/2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path.md against 79e1a7e5c7b683551466e0f3895a0b61c0917cce for 2026-12-19T0355Z-intel: current state and every change whole; collapsed: sources 7/7, evidence 5/6, updates 4/5, sections 4/5 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-142383, Fortinet FortiWeb: unauthenticated GUI path-confusion administrator bypass, patch available, listed by CISA as exploited (CVSS 9.8)"
    5  headline: "FortiWeb CVE-2026-142383: pre-auth admin bypass, exploited per Fortinet and CISA; upgrade now"
    6  summary: >
    7    Fortinet's advisory FG-IR-26-280 (2026-12-09, revised 2026-12-18 to add "Known exploited") says CVE-2026-142383 (CVSS 9.8), a path-confusion flaw in the FortiWeb GUI on 8.0.2 to 8.0.5, 7.6.5 to 7.6.9, 7.4.10 to 7.4.13 and 7.2.12 that may allow a remote unauthenticated attacker to run requests as an administrator, is under active exploitation. Fixed builds exist; Fortinet's workaround is disabling HTTP or HTTPS on internet-facing interfaces. CISA listed the flaw on 2026-12-16, and Lava Security saw exploitation on its honeypot from 2026-12-15. An administrator account created before patching survives the upgrade.
    8  discovered_at: "2026-12-11T05:21:52Z"
    9  updated_at: "2026-12-19T04:48:58Z"
   10  event_date: "2026-12-09"
   11  run_id: 2026-12-11T0355Z-intel
   12  priority: critical
   13  immediate_action:
   14    title: "Upgrade affected FortiWeb builds with a reachable GUI today"
   15    action: >
   16      Fortinet and CISA list FortiWeb CVE-2026-142383, an unauthenticated administrator bypass in the FortiWeb GUI (CVSS 9.8), as exploited. Upgrade FortiWeb 8.0.2 through 8.0.5 to 8.0.6, 7.6.5 through 7.6.9 to 7.6.10, 7.4.10 through 7.4.13 to 7.4.14 and 7.2.12 to 7.2.13 or above (until then, disable HTTP or HTTPS on internet-facing interfaces, Fortinet's workaround), then review administrator accounts and recent configuration changes on every FortiWeb that ran an affected build with its GUI reachable, because an account created before patching survives the upgrade; if you find an account nobody provisioned, rotate the administrator, directory, RADIUS, SNMP and backup credentials stored on the appliance and reissue the certificates whose private keys it holds.
   17  tags: [vulnerabilities, auth-bypass, pre-auth, zero-click, patch-available, poc-public, actively-exploited, cisa-kev]
   18  regions: [global, switzerland]
   19  sectors: [technology]
   20  entities: ["product:fortinet-fortiweb"]
   21  techniques: [T1190, T1136.001, T1078.003, T1552.001, T1110.001, T1602.002]
   22  affected_products: ["Fortinet FortiWeb"]
   23  cves:
   24    - id: CVE-2026-142383
   25      cvss: "9.8"
   26      epss: null
   27      type: auth-bypass
   28      vector: zero-click
   29      auth: pre-auth
   30      status: [exploited, cisa-kev, poc-public, patch-available]
   31      affected: "FortiWeb 8.0.2 through 8.0.5, 7.6.5 through 7.6.9, 7.4.10 through 7.4.13 and 7.2.12"
   32      fixed: "FortiWeb 8.0.6, 7.6.10, 7.4.14 and 7.2.13 or above"
   33  sources:
        … 7 sources record(s) unchanged since 79e1a7e5c7b683551466e0f3895a0b61c0917cce, lines 34-61
   62  closed_sources: []
   63  evidence:
        … 1 evidence record(s) unchanged since 79e1a7e5c7b683551466e0f3895a0b61c0917cce, lines 64-66
   67    - quote: "This vulnerability is currently under active exploitation with the following indicators of compromise"
   68      publisher: "Fortinet PSIRT"
   69      source_url: "https://fortiguard.fortinet.com/psirt/FG-IR-26-280"
        … 4 evidence record(s) unchanged since 79e1a7e5c7b683551466e0f3895a0b61c0917cce, lines 70-81
   82  verification: multi-source
   83  sourcing_note: "Fortinet owns the record and the fix, and NCSC-CH and ENISA's record restate its advisory; Fortinet's exploitation field read No as of 2026-12-17 and Yes from its revision of 2026-12-18, which agrees with CISA's catalogue listing of 2026-12-16 (repeated by CCCS, which gives no evidence) and Lava Security's honeypot observations. Censys and Lava each report a public proof of concept and the report of the scanning tool is Censys's own, and the intrusion sequence is Lava's single-honeypot account, which no second observer confirms."
   84  confidence: high
   85  references: ["2026-10-22/k0t-fortiweb-fortigate-globalprotect-edge-device-campaign"]
   86  deep_dive: false
   87  deep_dive_category: null
   88  org_triage: null
   89  classification:
   90    reliability: A
   91    credibility: 2
   92  watchlist_hit: false
   93  actions:
   94    - "Upgrade FortiWeb 8.0.2 through 8.0.5 to 8.0.6, 7.6.5 through 7.6.9 to 7.6.10, 7.4.10 through 7.4.13 to 7.4.14 and 7.2.12 to 7.2.13 or above today, because Fortinet and CISA list the flaw as exploited, and until then disable HTTP or HTTPS on internet-facing interfaces, Fortinet's workaround."
   95    - "Review administrator accounts and recent configuration changes on any FortiWeb whose GUI was reachable while it ran an affected build, because public proof-of-concept code creates an administrator without credentials and an account created before patching survives the upgrade. If you find an account nobody provisioned, rotate the administrator, directory, RADIUS, SNMP and backup credentials stored on the appliance and reissue the certificates whose private keys it holds, because an intruder who downloaded the configuration used passwords recovered from it within two hours of logging in."
   96  updates:
   97  … 2026-12-15T04:34:05Z update: Fortinet revised advisory FG-IR-26-280 on 2026-12-14 ("updated affected version"): FortiWeb 7.4.10 through 7.4.13 is now listed as affected, with the fix in 7.4.14 or above, so an appliance on 7.4.13 still needs the upgrade; ENISA's record lists the same range.
  105  … 2026-12-16T04:43:29Z update: Censys reports public proof-of-concept code for FortiWeb CVE-2026-142383 on GitHub since 2026-12-10, including a tool for scanning and exploitation at scale, and says an administrator account created before patching survives the upgrade; Censys writes that Fortinet still lists the flaw as not known to be exploited, so the dispute with NCSC-CH stays open.
  114  … 2026-12-17T04:34:18Z update: CISA added FortiWeb CVE-2026-142383 to its Known Exploited Vulnerabilities catalogue on 2026-12-16, so the earlier statements that the flaw was not in KEV and that exploitation was unconfirmed no longer hold; with exploitation reported, no workaround and an unauthenticated administrator bypass, the upgrade is due today, and Fortinet's advisory still read Known Exploited: No as of 2026-12-17.
  123  … 2026-12-18T04:45:32Z update: Lava Security reports first-hand exploitation of FortiWeb CVE-2026-142383 on its own honeypot from 2026-12-15: planted administrator accounts that survive patching and, on 2026-12-16, an intruder who downloaded the configuration and signed in to internal applications with passwords recovered from it within about two hours of logging in. Where an unknown administrator account is found, Lava advises treating the stored credentials and certificate keys as taken.
  133    - at: "2026-12-19T04:48:58Z"
  134      run_id: 2026-12-19T0355Z-intel
  135      type: update
  136      summary: >
  137        Fortinet revised advisory FG-IR-26-280 on 2026-12-18 ("Adding Known exploited"): the advisory states
  138        that the flaw is under active exploitation and lists a workaround, disabling HTTP or HTTPS on
  139        internet-facing interfaces until an upgrade can be performed.
  140      fields: [actions, body, evidence, headline, immediate_action, sourcing_note, summary]
  141  migrated_from: null
  142  ---
  143  
  144  Fortinet's advisory of 2026-12-09 (FG-IR-26-280) describes a path-confusion flaw [CWE-22] in the FortiWeb GUI that may allow a remote unauthenticated attacker to bypass authentication and execute any request as an administrator; it lists fixed builds on the 8.0, 7.6, 7.4 and 7.2 branches and names no virtual patch ([Fortinet PSIRT, 2026-12-09](https://fortiguard.fortinet.com/psirt/FG-IR-26-280)). NCSC-CH lists the flaw as critical at CVSS 9.8 ([NCSC-CH, 2026-12-10](https://security-hub.ncsc.admin.ch/#/posts/13337)), and ENISA's EUVD record carries the same score and the same affected ranges ([ENISA EUVD, 2026-12-09](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-152097)). Neither the advisory nor the NCSC-CH text describes the vulnerable path or the request format ([Fortinet PSIRT, 2026-12-09](https://fortiguard.fortinet.com/psirt/FG-IR-26-280); [NCSC-CH, 2026-12-10](https://security-hub.ncsc.admin.ch/#/posts/13337)); Lava later describes the request pattern from its honeypot ([Lava Security, 2026-12-16](https://lava.security/blog/fortiweb-cve-2026-142383-exploited-in-the-wild)).
  145  
  146  Fortinet revised the advisory on 2026-12-18 ("Adding Known exploited"): its "Known Exploited" field now reads Yes and it states that the flaw is currently under active exploitation ([Fortinet PSIRT, 2026-12-09](https://fortiguard.fortinet.com/psirt/FG-IR-26-280)). CISA lists the flaw in its Known Exploited Vulnerabilities catalogue as of 2026-12-16 ([CISA, 2026-12-16](https://www.cisa.gov/news-events/alerts/2026/12/16/cisa-adds-22-known-exploited-vulnerabilities-catalog)), and the NCSC-CH advisory of 2026-12-10 had given the status as "Exploited according to Fortinet, not yet in KEV catalog" ([NCSC-CH, 2026-12-10](https://security-hub.ncsc.admin.ch/#/posts/13337)). CISA's alert names no actor or victim; Lava Security separately recorded exploitation from eight sources on its own honeypot, online since 2026-12-15, on 15 and 16 December ([Lava Security, 2026-12-16](https://lava.security/blog/fortiweb-cve-2026-142383-exploited-in-the-wild)).
  147  
  148  NCSC-CH points out that the affected ranges begin at the builds that fixed CVE-2025-64446, which it calls actively exploited, so an appliance that was patched for that bug and not upgraded since is exposed to this one ([NCSC-CH, 2026-12-10](https://security-hub.ncsc.admin.ch/#/posts/13337)).
  149  
  150  **Exposure:** FortiWeb on 8.0.2 through 8.0.5, 7.6.5 through 7.6.9, 7.4.10 through 7.4.13 or 7.2.12; the precondition is network access to the GUI and management interface, with no authentication or user interaction ([Fortinet PSIRT, 2026-12-09](https://fortiguard.fortinet.com/psirt/FG-IR-26-280); [NCSC-CH, 2026-12-10](https://security-hub.ncsc.admin.ch/#/posts/13337)).
  151  
  152  **Detection:** NCSC-CH advises reviewing configuration and logs after the upgrade for unexpected changes and unauthorized administrator accounts ([NCSC-CH, 2026-12-10](https://security-hub.ncsc.admin.ch/#/posts/13337)). The telemetry classes are management-interface request logs and the appliance's administrator-account and configuration-change audit; Censys says the public proof of concept reads system status and creates an administrator account through the management API without credentials, and an account created before patching survives the upgrade ([Censys, 2026-12-15](https://censys.com/advisory/cve-2026-142383/)). Lava's exploit requests are management-API calls whose path climbs out of /api/v2.0/ with `..` to the internal /cgi-bin/fwbcgi program and carry a Cgiinfo header naming the administrator to act as; it then watched the planted account log in over SSH, request the configuration backup and change the server-pool address list repeatedly, so read the management-API request log and SSH login events ([Lava Security, 2026-12-16](https://lava.security/blog/fortiweb-cve-2026-142383-exploited-in-the-wild)).
  153  
  154  **Defender takeaway:** upgrade to a fixed build and, until then, disable HTTP or HTTPS on internet-facing interfaces, Fortinet's workaround ([Fortinet PSIRT, 2026-12-09](https://fortiguard.fortinet.com/psirt/FG-IR-26-280)); NCSC-CH names taking administrative access off internet-facing interfaces and says it does not remove the flaw ([NCSC-CH, 2026-12-10](https://security-hub.ncsc.admin.ch/#/posts/13337)). Treat any appliance whose GUI was reachable while it ran an affected build as one to audit for administrator accounts and configuration changes nobody made, because Fortinet and CISA list the flaw as exploited ([Fortinet PSIRT, 2026-12-09](https://fortiguard.fortinet.com/psirt/FG-IR-26-280); [CISA, 2026-12-16](https://www.cisa.gov/news-events/alerts/2026/12/16/cisa-adds-22-known-exploited-vulnerabilities-catalog)) and public proof-of-concept code creates an administrator without credentials ([Censys, 2026-12-15](https://censys.com/advisory/cve-2026-142383/)). Where you find an account nobody created, treat every credential, key and certificate stored in the configuration as read: Lava watched an intruder sign in to internal applications with passwords recovered from the downloaded configuration within two hours of logging in ([Lava Security, 2026-12-16](https://lava.security/blog/fortiweb-cve-2026-142383-exploited-in-the-wild)).
  155  
  156  ## Update — 2026-12-15T04:34:05Z   … unchanged since 79e1a7e5c7b683551466e0f3895a0b61c0917cce, 78 words, lines 156-159
  160  ## Update — 2026-12-16T04:43:29Z   … unchanged since 79e1a7e5c7b683551466e0f3895a0b61c0917cce, 118 words, lines 160-165
  166  ## Update — 2026-12-17T04:34:18Z   … unchanged since 79e1a7e5c7b683551466e0f3895a0b61c0917cce, 115 words, lines 166-169
  170  ## Update — 2026-12-18T04:45:32Z   … unchanged since 79e1a7e5c7b683551466e0f3895a0b61c0917cce, 325 words, lines 170-177
  178  ## Update — 2026-12-19T04:48:58Z
  179  
  180  Fortinet revised advisory FG-IR-26-280 on 2026-12-18 ("Adding Known exploited"): its "Known Exploited" field now reads Yes and it states that the vulnerability is currently under active exploitation, with an indicator list the advisory publishes ([Fortinet PSIRT, 2026-12-09](https://fortiguard.fortinet.com/psirt/FG-IR-26-280)). The advisory now also lists a workaround, disabling HTTP or HTTPS on internet-facing interfaces until an upgrade can be performed, and Fortinet says the risk is significantly reduced where the HTTP/HTTPS management interface is accessible only internally ([Fortinet PSIRT, 2026-12-09](https://fortiguard.fortinet.com/psirt/FG-IR-26-280)). Earlier reads showed no workaround ([NCSC-CH, 2026-12-10](https://security-hub.ncsc.admin.ch/#/posts/13337)) and Known Exploited: No ([Censys, 2026-12-15](https://censys.com/advisory/cve-2026-142383/)). The affected ranges and the fixed builds are unchanged, and the page still lists no virtual patch ([Fortinet PSIRT, 2026-12-09](https://fortiguard.fortinet.com/psirt/FG-IR-26-280)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 79e1a7e5c7b683551466e0f3895a0b61c0917cce: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -5 +5 @@ title: "CVE-2026-142383, Fortinet FortiWeb: unauthenticated GUI path-confusion a
headline: "FortiWeb CVE-2026-142383: pre-auth admin bypass, [-no workaround; CISA lists it as exploited,-]{+exploited per Fortinet and CISA;+} upgrade now"
@@ -7 +7 @@ summary: >
  Fortinet's advisory FG-IR-26-280 [-(2026-12-09) describes-]{+(2026-12-09, revised 2026-12-18 to add "Known exploited") says+} CVE-2026-142383 (CVSS 9.8), a path-confusion flaw in the FortiWeb GUI … allow a remote unauthenticated attacker to run requests as an [-administrator; fixed-]{+administrator, is under active exploitation. Fixed+} builds [-exist and no-]{+exist; Fortinet's+} workaround is [-listed.-]{+disabling HTTP or HTTPS on internet-facing interfaces.+} CISA [-added-]{+listed+} the flaw[-to its Known Exploited Vulnerabilities catalogue-] on 2026-12-16, and Lava Security saw exploitation on its[-own-] honeypot from [-2026-12-15, including a configuration theft and sign-ins to internal applications within two hours of the intruder's login.-]{+2026-12-15.+} An administrator account created before patching survives the upgrade.
@@ -9 +9 @@ discovered_at: "2026-12-11T05:21:52Z"
updated_at: [-"2026-12-18T04:45:32Z"-]{+"2026-12-19T04:48:58Z"+}
@@ -16 +16 @@ immediate_action:
    {+Fortinet and+} CISA [-lists-]{+list+} FortiWeb CVE-2026-142383, an unauthenticated administrator bypass in the FortiWeb GUI (CVSS 9.8), as [-exploited, and Fortinet lists no workaround.-]{+exploited.+} Upgrade FortiWeb 8.0.2 through 8.0.5 to 8.0.6, 7.6.5 through 7.6.9 … 7.4.10 through 7.4.13 to 7.4.14 and 7.2.12 to 7.2.13 or [-above,-]{+above (until then, disable HTTP or HTTPS on internet-facing interfaces, Fortinet's workaround),+} then review administrator accounts and recent configuration changes on every …
@@ -66,0 +67,3 @@ evidence:
  {+- quote: "This vulnerability is currently under active exploitation with the following indicators of compromise"+}
{+    publisher: "Fortinet PSIRT"+}
{+    source_url: "https://fortiguard.fortinet.com/psirt/FG-IR-26-280"+}
@@ -80 +83 @@ verification: multi-source
… NCSC-CH and ENISA's record restate its advisory; Fortinet's exploitation field[-still-] read No as of 2026-12-17 [-while-]{+and Yes from its revision of 2026-12-18, which agrees with+} CISA's catalogue listing of [-2026-12-16, which CCCS repeats and-]{+2026-12-16 (repeated by CCCS,+} which gives no [-evidence,-]{+evidence)+} and Lava Security's honeypot [-observations say otherwise.-]{+observations.+} Censys and Lava each report a public proof of concept …
@@ -91 +94 @@ actions:
… to 7.4.14 and 7.2.12 to 7.2.13 or above today, because {+Fortinet and+} CISA [-lists-]{+list+} the flaw as [-exploited-]{+exploited,+} and [-Fortinet lists no-]{+until then disable HTTP or HTTPS on internet-facing interfaces, Fortinet's+} workaround."
@@ -129,0 +133,8 @@ updates:
  {+- at: "2026-12-19T04:48:58Z"+}
{+    run_id: 2026-12-19T0355Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      Fortinet revised advisory FG-IR-26-280 on 2026-12-18 ("Adding Known exploited"): the advisory states+}
{+      that the flaw is under active exploitation and lists a workaround, disabling HTTP or HTTPS on+}
{+      internet-facing interfaces until an upgrade can be performed.+}
{+    fields: [actions, body, evidence, headline, immediate_action, sourcing_note, summary]+}
@@ -133 +144 @@ migrated_from: null
… 7.6, 7.4 and 7.2 branches and names no virtual patch[-and no workaround-] ([Fortinet PSIRT, 2026-12-09](https://fortiguard.fortinet.com/psirt/FG-IR-26-280)). NCSC-CH lists the flaw as critical at … same score and the same affected ranges ([ENISA EUVD, 2026-12-09](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-152097)). [-Fortinet found it internally, and neither-]{+Neither+} the advisory nor the NCSC-CH text describes the vulnerable path …
@@ -135 +146 @@ Fortinet's advisory of 2026-12-09 (FG-IR-26-280) describes a path-confusion flaw
[-The sources disagree-]{+Fortinet revised the advisory+} on [-exploitation.-]{+2026-12-18 ("Adding Known exploited"): its "Known Exploited" field now reads Yes and it states that the flaw is currently under active exploitation ([Fortinet PSIRT, 2026-12-09](https://fortiguard.fortinet.com/psirt/FG-IR-26-280)).+} CISA lists the flaw in its Known Exploited Vulnerabilities catalogue … "Exploited according to Fortinet, not yet in KEV catalog" ([NCSC-CH, [-2026-12-10](https://security-hub.ncsc.admin.ch/#/posts/13337)), while Fortinet's advisory, last revised on 2026-12-14, still carries a "Known Exploited" field that reads No when read on 2026-12-17 ([Fortinet PSIRT, 2026-12-09](https://fortiguard.fortinet.com/psirt/FG-IR-26-280)).-]{+2026-12-10](https://security-hub.ncsc.admin.ch/#/posts/13337)).+} CISA's alert names no actor or victim; Lava Security separately recorded exploitation from eight sources on its own honeypot,[-which it put-] online [-on-]{+since+} 2026-12-15, on 15 and 16 December ([Lava Security, 2026-12-16](https://lava.security/blog/fortiweb-cve-2026-142383-exploited-in-the-wild)).
@@ -143 +154 @@ NCSC-CH points out that the affected ranges begin at the builds that fixed CVE-2
**Defender takeaway:** upgrade to a fixed build and, until then, [-take administrative access off-]{+disable HTTP or HTTPS on+} internet-facing interfaces, [-which-]{+Fortinet's workaround ([Fortinet PSIRT, 2026-12-09](https://fortiguard.fortinet.com/psirt/FG-IR-26-280));+} NCSC-CH names [-as the temporary measure while saying-]{+taking administrative access off internet-facing interfaces and says+} it does not remove the flaw ([NCSC-CH, 2026-12-10](https://security-hub.ncsc.admin.ch/#/posts/13337)). Treat any … audit for administrator accounts and configuration changes nobody made, because {+Fortinet and+} CISA [-lists-]{+list+} the flaw as exploited [-([CISA,-]{+([Fortinet PSIRT, 2026-12-09](https://fortiguard.fortinet.com/psirt/FG-IR-26-280); [CISA,+} 2026-12-16](https://www.cisa.gov/news-events/alerts/2026/12/16/cisa-adds-22-known-exploited-vulnerabilities-catalog)) and public proof-of-concept code creates an administrator without credentials … stored in the configuration as read: Lava watched an intruder[-download the configuration and-] sign in to internal applications with passwords recovered from [-it less than-]{+the downloaded configuration within+} two hours [-after-]{+of+} logging in ([Lava Security, 2026-12-16](https://lava.security/blog/fortiweb-cve-2026-142383-exploited-in-the-wild)).
@@ -165,0 +177,4 @@ Lava advises upgrading, taking the management interface off the internet and set

{+## Update — 2026-12-19T04:48:58Z+}

{+Fortinet revised advisory FG-IR-26-280 on 2026-12-18 ("Adding Known exploited"): its "Known Exploited" … (110 words, whole in the current state above) … unchanged, and the page still lists no virtual patch ([Fortinet PSIRT, 2026-12-09](https://fortiguard.fortinet.com/psirt/FG-IR-26-280)).+}

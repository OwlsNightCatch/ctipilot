# review entries/2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path.md against a34395d0dccc3a5acd60aab2b8928286e7ff39fe for 2026-12-18T0355Z-intel: current state and every change whole; collapsed: sources 6/7, evidence 4/5, updates 3/4, sections 3/4 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-142383, Fortinet FortiWeb: unauthenticated GUI path-confusion administrator bypass, patch available, listed by CISA as exploited (CVSS 9.8)"
    5  headline: "FortiWeb CVE-2026-142383: pre-auth admin bypass, no workaround; CISA lists it as exploited, upgrade now"
    6  summary: >
    7    Fortinet's advisory FG-IR-26-280 (2026-12-09) describes CVE-2026-142383 (CVSS 9.8), a path-confusion flaw in the FortiWeb GUI on 8.0.2 to 8.0.5, 7.6.5 to 7.6.9, 7.4.10 to 7.4.13 and 7.2.12 that may allow a remote unauthenticated attacker to run requests as an administrator; fixed builds exist and no workaround is listed. CISA added the flaw to its Known Exploited Vulnerabilities catalogue on 2026-12-16, and Lava Security saw exploitation on its own honeypot from 2026-12-15, including a configuration theft and sign-ins to internal applications within two hours. An administrator account created before patching survives the upgrade.
    8  discovered_at: "2026-12-11T05:21:52Z"
    9  updated_at: "2026-12-18T04:45:32Z"
   10  event_date: "2026-12-09"
   11  run_id: 2026-12-11T0355Z-intel
   12  priority: critical
   13  immediate_action:
   14    title: "Upgrade affected FortiWeb builds with a reachable GUI today"
   15    action: >
   16      CISA lists FortiWeb CVE-2026-142383, an unauthenticated administrator bypass in the FortiWeb GUI (CVSS 9.8), as exploited, and Fortinet lists no workaround. Upgrade FortiWeb 8.0.2 through 8.0.5 to 8.0.6, 7.6.5 through 7.6.9 to 7.6.10, 7.4.10 through 7.4.13 to 7.4.14 and 7.2.12 to 7.2.13 or above, then review administrator accounts and recent configuration changes on every FortiWeb that ran an affected build with its GUI reachable, because an account created before patching survives the upgrade; if you find an account nobody provisioned, rotate the administrator, directory, RADIUS, SNMP and backup credentials stored on the appliance and reissue the certificates whose private keys it holds.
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
        … 6 sources record(s) unchanged since a34395d0dccc3a5acd60aab2b8928286e7ff39fe, lines 34-57
   58    - url: "https://lava.security/blog/fortiweb-cve-2026-142383-exploited-in-the-wild"
   59      publisher: "Lava Security"
   60      date: "2026-12-16"
   61      role: corroborating
   62  closed_sources: []
   63  evidence:
        … 3 evidence record(s) unchanged since a34395d0dccc3a5acd60aab2b8928286e7ff39fe, lines 64-72
   73    - quote: "We first noticed exploitation on December 15."
   74      publisher: "Lava Security"
   75      source_url: "https://lava.security/blog/fortiweb-cve-2026-142383-exploited-in-the-wild"
        … 1 evidence record(s) unchanged since a34395d0dccc3a5acd60aab2b8928286e7ff39fe, lines 76-78
   79  verification: multi-source
   80  sourcing_note: "Fortinet owns the record and the fix, and NCSC-CH and ENISA's record restate its advisory; Fortinet's exploitation field still read No as of 2026-12-17 while CISA's catalogue listing of 2026-12-16, which CCCS repeats and which gives no evidence, and Lava Security's honeypot observations say otherwise. Censys and Lava each report a public proof of concept and the report of the scanning tool is Censys's own, and the intrusion sequence is Lava's single-honeypot account, which no second observer confirms."
   81  confidence: high
   82  references: ["2026-10-22/k0t-fortiweb-fortigate-globalprotect-edge-device-campaign"]
   83  deep_dive: false
   84  deep_dive_category: null
   85  org_triage: null
   86  classification:
   87    reliability: A
   88    credibility: 2
   89  watchlist_hit: false
   90  actions:
   91    - "Upgrade FortiWeb 8.0.2 through 8.0.5 to 8.0.6, 7.6.5 through 7.6.9 to 7.6.10, 7.4.10 through 7.4.13 to 7.4.14 and 7.2.12 to 7.2.13 or above today, because CISA lists the flaw as exploited and Fortinet lists no workaround."
   92    - "Review administrator accounts and recent configuration changes on any FortiWeb whose GUI was reachable while it ran an affected build, because public proof-of-concept code creates an administrator without credentials and an account created before patching survives the upgrade. If you find an account nobody provisioned, rotate the administrator, directory, RADIUS, SNMP and backup credentials stored on the appliance and reissue the certificates whose private keys it holds, because an intruder who downloaded the configuration used passwords recovered from it within two hours."
   93  updates:
   94  … 2026-12-15T04:34:05Z update: Fortinet revised advisory FG-IR-26-280 on 2026-12-14 ("updated affected version"): FortiWeb 7.4.10 through 7.4.13 is now listed as affected, with the fix in 7.4.14 or above, so an appliance on 7.4.13 still needs the upgrade; ENISA's record lists the same range.
  102  … 2026-12-16T04:43:29Z update: Censys reports public proof-of-concept code for FortiWeb CVE-2026-142383 on GitHub since 2026-12-10, including a tool for scanning and exploitation at scale, and says an administrator account created before patching survives the upgrade; Censys writes that Fortinet still lists the flaw as not known to be exploited, so the dispute with NCSC-CH stays open.
  111  … 2026-12-17T04:34:18Z update: CISA added FortiWeb CVE-2026-142383 to its Known Exploited Vulnerabilities catalogue on 2026-12-16, so the earlier statements that the flaw was not in KEV and that exploitation was unconfirmed no longer hold; with exploitation reported, no workaround and an unauthenticated administrator bypass, the upgrade is due today, and Fortinet's advisory still read Known Exploited: No as of 2026-12-17.
  120    - at: "2026-12-18T04:45:32Z"
  121      run_id: 2026-12-18T0355Z-intel
  122      type: update
  123      summary: >
  124        Lava Security reports first-hand exploitation of FortiWeb CVE-2026-142383 on its own honeypot from
  125        2026-12-15: planted administrator accounts that survive patching and, on 2026-12-16, an intruder who
  126        downloaded the configuration and signed in to internal applications with passwords recovered from it
  127        within about two hours. Where an unknown administrator account is found, Lava advises treating the
  128        stored credentials and certificate keys as taken.
  129      fields: [actions, body, evidence, immediate_action, sources, sourcing_note, summary, techniques, verification]
  130  migrated_from: null
  131  ---
  132  
  133  Fortinet's advisory of 2026-12-09 (FG-IR-26-280) describes a path-confusion flaw [CWE-22] in the FortiWeb GUI that may allow a remote unauthenticated attacker to bypass authentication and execute any request as an administrator; it lists fixed builds on the 8.0, 7.6, 7.4 and 7.2 branches and names no virtual patch and no workaround ([Fortinet PSIRT, 2026-12-09](https://fortiguard.fortinet.com/psirt/FG-IR-26-280)). NCSC-CH lists the flaw as critical at CVSS 9.8 ([NCSC-CH, 2026-12-10](https://security-hub.ncsc.admin.ch/#/posts/13337)), and ENISA's EUVD record carries the same score and the same affected ranges ([ENISA EUVD, 2026-12-09](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-152097)). Fortinet found it internally, and neither the advisory nor the NCSC-CH text describes the vulnerable path or the request format ([Fortinet PSIRT, 2026-12-09](https://fortiguard.fortinet.com/psirt/FG-IR-26-280); [NCSC-CH, 2026-12-10](https://security-hub.ncsc.admin.ch/#/posts/13337)); Lava later describes the request pattern from its honeypot ([Lava Security, 2026-12-16](https://lava.security/blog/fortiweb-cve-2026-142383-exploited-in-the-wild)).
  134  
  135  The sources disagree on exploitation. CISA lists the flaw in its Known Exploited Vulnerabilities catalogue as of 2026-12-16 ([CISA, 2026-12-16](https://www.cisa.gov/news-events/alerts/2026/12/16/cisa-adds-22-known-exploited-vulnerabilities-catalog)), and the NCSC-CH advisory of 2026-12-10 had given the status as "Exploited according to Fortinet, not yet in KEV catalog" ([NCSC-CH, 2026-12-10](https://security-hub.ncsc.admin.ch/#/posts/13337)), while Fortinet's advisory, last revised on 2026-12-14, still carries a "Known Exploited" field that reads No when read on 2026-12-17 ([Fortinet PSIRT, 2026-12-09](https://fortiguard.fortinet.com/psirt/FG-IR-26-280)). CISA's alert names no actor or victim; Lava Security separately recorded exploitation from eight sources on its own honeypot, which it put online on 2026-12-15, on 15 and 16 December ([Lava Security, 2026-12-16](https://lava.security/blog/fortiweb-cve-2026-142383-exploited-in-the-wild)).
  136  
  137  NCSC-CH points out that the affected ranges begin at the builds that fixed CVE-2025-64446, which it calls actively exploited, so an appliance that was patched for that bug and not upgraded since is exposed to this one ([NCSC-CH, 2026-12-10](https://security-hub.ncsc.admin.ch/#/posts/13337)).
  138  
  139  **Exposure:** FortiWeb on 8.0.2 through 8.0.5, 7.6.5 through 7.6.9, 7.4.10 through 7.4.13 or 7.2.12; the precondition is network access to the GUI and management interface, with no authentication or user interaction ([Fortinet PSIRT, 2026-12-09](https://fortiguard.fortinet.com/psirt/FG-IR-26-280); [NCSC-CH, 2026-12-10](https://security-hub.ncsc.admin.ch/#/posts/13337)).
  140  
  141  **Detection:** NCSC-CH advises reviewing configuration and logs after the upgrade for unexpected changes and unauthorized administrator accounts ([NCSC-CH, 2026-12-10](https://security-hub.ncsc.admin.ch/#/posts/13337)). The telemetry classes are management-interface request logs and the appliance's administrator-account and configuration-change audit; Censys says the public proof of concept reads system status and creates an administrator account through the management API without credentials, and an account created before patching survives the upgrade ([Censys, 2026-12-15](https://censys.com/advisory/cve-2026-142383/)). Lava's exploit requests are management-API calls whose path climbs out of /api/v2.0/ with `..` to the internal /cgi-bin/fwbcgi program and carry a Cgiinfo header naming the administrator to act as; it then watched the planted account log in over SSH, request the configuration backup and change the server-pool address list repeatedly, so read the management-API request log and SSH login events ([Lava Security, 2026-12-16](https://lava.security/blog/fortiweb-cve-2026-142383-exploited-in-the-wild)).
  142  
  143  **Defender takeaway:** upgrade to a fixed build and, until then, take administrative access off internet-facing interfaces, which NCSC-CH names as the temporary measure while saying it does not remove the flaw ([NCSC-CH, 2026-12-10](https://security-hub.ncsc.admin.ch/#/posts/13337)). Treat any appliance whose GUI was reachable while it ran an affected build as one to audit for administrator accounts and configuration changes nobody made, because CISA lists the flaw as exploited ([CISA, 2026-12-16](https://www.cisa.gov/news-events/alerts/2026/12/16/cisa-adds-22-known-exploited-vulnerabilities-catalog)) and public proof-of-concept code creates an administrator without credentials ([Censys, 2026-12-15](https://censys.com/advisory/cve-2026-142383/)). Where you find an account nobody created, treat every credential, key and certificate stored in the configuration as read: Lava watched an intruder download the configuration and sign in to internal applications with passwords recovered from it less than two hours after logging in ([Lava Security, 2026-12-16](https://lava.security/blog/fortiweb-cve-2026-142383-exploited-in-the-wild)).
  144  
  145  ## Update — 2026-12-15T04:34:05Z   … unchanged since a34395d0dccc3a5acd60aab2b8928286e7ff39fe, 78 words, lines 145-148
  149  ## Update — 2026-12-16T04:43:29Z   … unchanged since a34395d0dccc3a5acd60aab2b8928286e7ff39fe, 118 words, lines 149-154
  155  ## Update — 2026-12-17T04:34:18Z   … unchanged since a34395d0dccc3a5acd60aab2b8928286e7ff39fe, 115 words, lines 155-158
  159  ## Update — 2026-12-18T04:45:32Z
  160  
  161  Lava Security reports exploitation from a FortiWeb honeypot it put online on 2026-12-15: eight sources between 15 and 16 December; Lava says attackers first send a request that checks the device and then a second that creates an administrator account of their own, which keeps working after patching, and it lists five sources with accounts created ([Lava Security, 2026-12-16](https://lava.security/blog/fortiweb-cve-2026-142383-exploited-in-the-wild)). The requests reach the appliance's internal administrator-action program directly through a specially written web address and name the administrator to act as, so the device carries them out without asking for a password ([Lava Security, 2026-12-16](https://lava.security/blog/fortiweb-cve-2026-142383-exploited-in-the-wild)). Lava dates the public proof of concept to around 2026-12-13 ([Lava Security, 2026-12-16](https://lava.security/blog/fortiweb-cve-2026-142383-exploited-in-the-wild)), against Censys's 2026-12-10 ([Censys, 2026-12-15](https://censys.com/advisory/cve-2026-142383/)).
  162  
  163  On 2026-12-16 one intruder logged in over SSH with a planted account and printed the device's full configuration, which lists the internal servers behind the WAF and the accounts it uses to reach them ([Lava Security, 2026-12-16](https://lava.security/blog/fortiweb-cve-2026-142383-exploited-in-the-wild)). About an hour later it downloaded the full configuration backup through the management API, then changed which internal server the public website leads to, one internal address at a time, so the WAF showed it internal sign-in pages from outside the network ([Lava Security, 2026-12-16](https://lava.security/blog/fortiweb-cve-2026-142383-exploited-in-the-wild)). Less than an hour after the download it signed in to an internal web application with two accounts whose passwords it had recovered from the file, and it then made more than 120 password guesses at an internal application server's admin console, which Lava says is used to deploy applications ([Lava Security, 2026-12-16](https://lava.security/blog/fortiweb-cve-2026-142383-exploited-in-the-wild)).
  164  
  165  Lava advises upgrading, taking the management interface off the internet and setting trusted hosts on every administrator, removing unknown administrators because the upgrade leaves them in place, and, if one is found, assuming the configuration was taken: rotate the administrator, directory, RADIUS, SNMP and backup credentials stored on the device and reissue the certificates whose private keys it holds ([Lava Security, 2026-12-16](https://lava.security/blog/fortiweb-cve-2026-142383-exploited-in-the-wild)). These observations come from one honeypot and Lava's own account; no second observer confirms them.

## This fire's changes, word by word (git diff -U0 --word-diff=plain a34395d0dccc3a5acd60aab2b8928286e7ff39fe: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -7 +7 @@ summary: >
… an administrator; fixed builds exist and no workaround is listed.[-Censys reports public proof-of-concept code on GitHub since 2026-12-10.-] CISA added the flaw to its Known Exploited Vulnerabilities catalogue on 2026-12-16, [-while Fortinet's advisory, last revised-]{+and Lava Security saw exploitation+} on [-2026-12-14, still read Known Exploited: No as of 2026-12-17.-]{+its own honeypot from 2026-12-15, including a configuration theft and sign-ins to internal applications within two hours. An administrator account created before patching survives the upgrade.+}
@@ -9 +9 @@ discovered_at: "2026-12-11T05:21:52Z"
updated_at: [-"2026-12-17T04:34:18Z"-]{+"2026-12-18T04:45:32Z"+}
@@ -16 +16 @@ immediate_action:
… GUI reachable, because an account created before patching survives the [-upgrade.-]{+upgrade; if you find an account nobody provisioned, rotate the administrator, directory, RADIUS, SNMP and backup credentials stored on the appliance and reissue the certificates whose private keys it holds.+}
@@ -21 +21 @@ entities: ["product:fortinet-fortiweb"]
techniques: [T1190, [-T1136]-]{+T1136.001, T1078.003, T1552.001, T1110.001, T1602.002]+}
@@ -57,0 +58,4 @@ sources:
  {+- url: "https://lava.security/blog/fortiweb-cve-2026-142383-exploited-in-the-wild"+}
{+    publisher: "Lava Security"+}
{+    date: "2026-12-16"+}
{+    role: corroborating+}
@@ -68,0 +73,3 @@ evidence:
  {+- quote: "We first noticed exploitation on December 15."+}
{+    publisher: "Lava Security"+}
{+    source_url: "https://lava.security/blog/fortiweb-cve-2026-142383-exploited-in-the-wild"+}
@@ -72,2 +79,2 @@ evidence:
verification: [-single-source-]{+multi-source+}
… of 2026-12-16, which CCCS repeats and which gives no evidence, [-says otherwise, so the status is disputed. The proof-of-concept report, the account-persistence advice-]{+and Lava Security's honeypot observations say otherwise. Censys and Lava each report a public proof of concept+} and the report of [-a-]{+the+} scanning[-and exploitation-] tool [-are-]{+is+} Censys's [-own."-]{+own, and the intrusion sequence is Lava's single-honeypot account, which no second observer confirms."+}
@@ -85 +92 @@ actions:
… without credentials and an account created before patching survives the [-upgrade."-]{+upgrade. If you find an account nobody provisioned, rotate the administrator, directory, … (45 words, whole in the current state above) … who downloaded the configuration used passwords recovered from it within two hours."+}
@@ -112,0 +120,10 @@ updates:
  {+- at: "2026-12-18T04:45:32Z"+}
{+    run_id: 2026-12-18T0355Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      Lava Security reports first-hand exploitation of FortiWeb CVE-2026-142383 on its own honeypot from+}
{+      2026-12-15: planted administrator accounts that survive patching and, on 2026-12-16, an intruder who+}
{+      downloaded the configuration and signed in to internal applications with passwords recovered from it+}
{+      within about two hours. Where an unknown administrator account is found, Lava advises treating the+}
{+      stored credentials and certificate keys as taken.+}
{+    fields: [actions, body, evidence, immediate_action, sources, sourcing_note, summary, techniques, verification]+}
@@ -116 +133 @@ migrated_from: null
… vulnerable path or the request format ([Fortinet PSIRT, 2026-12-09](https://fortiguard.fortinet.com/psirt/FG-IR-26-280); [NCSC-CH, [-2026-12-10](https://security-hub.ncsc.admin.ch/#/posts/13337)).-]{+2026-12-10](https://security-hub.ncsc.admin.ch/#/posts/13337)); Lava later describes the request pattern from its honeypot ([Lava Security, 2026-12-16](https://lava.security/blog/fortiweb-cve-2026-142383-exploited-in-the-wild)).+}
@@ -118 +135 @@ Fortinet's advisory of 2026-12-09 (FG-IR-26-280) describes a path-confusion flaw
… 2026-12-17 ([Fortinet PSIRT, 2026-12-09](https://fortiguard.fortinet.com/psirt/FG-IR-26-280)). CISA's alert names no actor or [-victim, so its listing is the-]{+victim; Lava Security separately recorded+} exploitation [-source.-]{+from eight sources on its own honeypot, which it put online on 2026-12-15, on 15 and 16 December ([Lava Security, 2026-12-16](https://lava.security/blog/fortiweb-cve-2026-142383-exploited-in-the-wild)).+}
@@ -124 +141 @@ NCSC-CH points out that the affected ranges begin at the builds that fixed CVE-2
… creates an administrator account through the management API without credentials,[-so management-API requests that reach those functions without a preceding login,-] and[-administrator-account creation, are the telemetry to read;-] an account created before patching survives the upgrade ([Censys, 2026-12-15](https://censys.com/advisory/cve-2026-142383/)). {+Lava's exploit requests are management-API calls whose path climbs out of /api/v2.0/ … (64 words, whole in the current state above) … read the management-API request log and SSH login events ([Lava Security, 2026-12-16](https://lava.security/blog/fortiweb-cve-2026-142383-exploited-in-the-wild)).+}
@@ -126 +143 @@ NCSC-CH points out that the affected ranges begin at the builds that fixed CVE-2
… public proof-of-concept code creates an administrator without credentials ([Censys, 2026-12-15](https://censys.com/advisory/cve-2026-142383/)). {+Where you find an account nobody created, treat every credential, key and … (47 words, whole in the current state above) … from it less than two hours after logging in ([Lava Security, 2026-12-16](https://lava.security/blog/fortiweb-cve-2026-142383-exploited-in-the-wild)).+}
@@ -140,0 +158,8 @@ CISA added CVE-2026-142383, listed as Fortinet FortiWeb Path Traversal, to its K

{+## Update — 2026-12-18T04:45:32Z+}

{+Lava Security reports exploitation from a FortiWeb honeypot it put online on … (113 words, whole in the current state above) … concept to around 2026-12-13 ([Lava Security, 2026-12-16](https://lava.security/blog/fortiweb-cve-2026-142383-exploited-in-the-wild)), against Censys's 2026-12-10 ([Censys, 2026-12-15](https://censys.com/advisory/cve-2026-142383/)).+}

{+On 2026-12-16 one intruder logged in over SSH with a planted account … (135 words, whole in the current state above) … console, which Lava says is used to deploy applications ([Lava Security, 2026-12-16](https://lava.security/blog/fortiweb-cve-2026-142383-exploited-in-the-wild)).+}

{+Lava advises upgrading, taking the management interface off the internet and setting … (77 words, whole in the current state above) … from one honeypot and Lava's own account; no second observer confirms them.+}

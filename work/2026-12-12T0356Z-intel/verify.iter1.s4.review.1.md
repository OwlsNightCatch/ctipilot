# review entries/2026-12-10/cve-2026-147577-fortinet-fortimanager-and-fortianalyzer.md against 37e38e9f6147e0d4d08e370f5a5f0f284444823e for 2026-12-12T0356Z-intel: current state and every change whole; collapsed: sources 5/5, evidence 2/2, updates 1/2, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-147577, Fortinet FortiManager and FortiAnalyzer: unauthenticated improper authentication exploited in the wild (CVSS 9.6)"
    5  headline: "FortiManager CVE-2026-147577 exploited, may allow unauthenticated code execution; fixed in 8.0.3 and 7.6.9"
    6  summary: >
    7    CVE-2026-147577 (CVSS 3.1 9.6) in the administrative interface of FortiManager and FortiAnalyzer may allow an unauthenticated attacker to run code or commands through crafted HTTP or HTTPS requests; Fortinet reports it exploited in the wild on FortiManager, and it is fixed in 8.0.3 and 7.6.9 (7.4 and 7.2 are not affected by this CVE).
    8    Update, or on FortiManager restrict the administrative interface to administrator addresses, and check the unit for the compromise indicators Fortinet lists; its recovery guidance recommends a fresh or re-initialized FortiManager and urgently changing the credentials of every managed device.
    9    Fortinet published a second advisory the same day for a clusterd path traversal, CVE-2026-149137, that may allow unauthenticated code execution and is not reported exploited.
   10  discovered_at: "2026-12-10T04:46:33Z"
   11  updated_at: "2026-12-12T04:29:37Z"
   12  event_date: "2026-12-09"
   13  run_id: 2026-12-10T0355Z-intel
   14  priority: critical
   15  immediate_action:
   16    title: "Update FortiManager and FortiAnalyzer to 8.0.3 or 7.6.9, or restrict FortiManager administrative access, then check for compromise"
   17    action: >
   18      Fortinet reports CVE-2026-147577 exploited in the wild on FortiManager: Fortinet says crafted HTTP or HTTPS requests to the administrative interface may let an attacker run code without authentication.
   19      Update units on 8.0.1 through 8.0.2 and on 7.6.8 to 8.0.3 or 7.6.9, restrict FortiManager administrative access to administrator source addresses with local-in policies in the meantime, and run Fortinet's compromise check on every FortiManager.
   20      On a unit that shows Fortinet's indicators, Fortinet recommends a fresh or re-initialized FortiManager and urgently changing the credentials of every device it manages.
   21  tags: [vulnerabilities, rce, pre-auth, actively-exploited, patch-available, cisa-kev]
   22  regions: [global]
   23  sectors: [technology]
   24  entities: ["product:fortinet-fortimanager", "product:fortinet-fortianalyzer"]
   25  techniques: [T1190]
   26  affected_products: ["Fortinet FortiManager", "Fortinet FortiAnalyzer"]
   27  cves:
   28    - id: CVE-2026-147577
   29      cvss: "9.6"
   30      epss: null
   31      type: auth-bypass
   32      vector: zero-click
   33      auth: pre-auth
   34      status: [exploited, patch-available, cisa-kev]
   35      affected: "FortiManager, FortiAnalyzer and their Cloud variants 8.0.1 through 8.0.2 and 7.6.8; 7.4 and 7.2 are not affected"
   36      fixed: "8.0.3 or above; 7.6.9 or above"
   37    - id: CVE-2026-149137
   38      cvss: "9.8"
   39      epss: null
   40      type: rce
   41      vector: zero-click
   42      auth: pre-auth
   43      status: [patch-available]
   44      affected: "FortiManager and FortiAnalyzer 8.0.0 through 8.0.1, 7.6.0 through 7.6.7, 7.4.0 through 7.4.11 and 7.2.0 through 7.2.12, with Cloud-variant ranges listed on the advisory"
   45      fixed: "8.0.2 or above, 7.6.8 or above, 7.4.12 or above, 7.2.13 or above"
   46  sources:
        … 5 sources record(s) unchanged since 37e38e9f6147e0d4d08e370f5a5f0f284444823e, lines 47-66
   67  closed_sources: []
   68  evidence:
        … 2 evidence record(s) unchanged since 37e38e9f6147e0d4d08e370f5a5f0f284444823e, lines 69-74
   75  verification: single-source
   76  sourcing_note: >
   77    The exploitation statement comes from Fortinet, which makes it about its own product; ENISA's record also lists the flaw as exploited since 2026-12-09, and CISA added it to its catalogue on 2026-12-10 without naming its evidence. ENISA's EUVD records carry the CVE ids and scores.
   78  confidence: medium
   79  references: []
   80  deep_dive: false
   81  deep_dive_category: null
   82  org_triage: null
   83  classification:
   84    reliability: A
   85    credibility: 2
   86  watchlist_hit: false
   87  actions:
   88    - "Update every FortiManager and FortiAnalyzer on 8.0.1 through 8.0.2 or on 7.6.8 to 8.0.3 or 7.6.9 (FortiManager Cloud and FortiAnalyzer Cloud ranges are on the advisory), restricting FortiManager administrative access to administrator source addresses with local-in policies until then."
   89    - "Run Fortinet's compromise check on every FortiManager (the added file listed by `diagnose system filesystem list tmp` and the source addresses in the advisory); on a hit, rebuild the unit as Fortinet recommends (fresh VM or re-initialized hardware, devices re-added or a backup from before the first indicator restored) and change the credentials of every managed FortiGate, because the FortiManager database may have been exfiltrated."
   90  updates:
   91  … 2026-12-11T04:47:29Z update internal: CISA lists CVE-2026-147577 in its Known Exploited Vulnerabilities catalog, which the CVE status now records.
   99    - at: "2026-12-12T04:29:37Z"
  100      run_id: 2026-12-12T0356Z-intel
  101      type: update
  102      summary: >
  103        Fortinet's advisory for CVE-2026-147577 now carries recovery guidance for a compromised
  104        FortiManager: a fresh or re-initialized unit, urgent credential changes on every managed device
  105        because the database may have been exfiltrated, and a review of FortiGate event logs from the date
  106        of the identified indicators. The entry's summary, immediate action, action list, detection and
  107        takeaway now carry the rebuild and credential-rotation step.
  108      fields: [summary, immediate_action, actions, body]
  109  migrated_from: null
  110  ---
  111  
  112  Fortinet's advisory of 2026-12-09 (FG-IR-26-290) describes an improper authentication flaw [CWE-287] in FortiManager and FortiAnalyzer that may allow an unauthenticated attacker to execute unauthorized code or commands via crafted HTTP or HTTPS requests ([Fortinet PSIRT, 2026-12-09](https://fortiguard.fortinet.com/psirt/FG-IR-26-290)). It carries CVSS 3.1 9.6 in ENISA's record of the CVE, where Fortinet is the assigner ([ENISA EUVD, 2026-12-09](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-152089)). Fortinet writes that the vulnerability was found being exploited in the wild on FortiManager and lists indicators of compromise in the advisory ([Fortinet PSIRT, 2026-12-09](https://fortiguard.fortinet.com/psirt/FG-IR-26-290)). It says nothing of FortiAnalyzer exploitation, an actor or a victim count.
  113  
  114  FortiManager and FortiAnalyzer 8.0.1 through 8.0.2 and 7.6.8 are affected, fixed in 8.0.3 and 7.6.9, with the same ranges for the Cloud variants; 7.4 and 7.2 are listed as not affected ([Fortinet PSIRT, 2026-12-09](https://fortiguard.fortinet.com/psirt/FG-IR-26-290)). For FortiManager the workaround is local-in policies that allow only the administrators' addresses, or setting trusted hosts for all administrators, where one unrestricted administrator leaves the unit accepting administrative access on every interface that has it enabled ([Fortinet PSIRT, 2026-12-09](https://fortiguard.fortinet.com/psirt/FG-IR-26-290)).
  115  
  116  Fortinet published a second advisory the same day, FG-IR-26-295, for a path traversal [CWE-22] flaw in the clusterd component that may allow an unauthenticated attacker to execute arbitrary code or commands via specially crafted packets in FortiManager, FortiAnalyzer and their Cloud variants, fixed in 8.0.2, 7.6.8, 7.4.12 and 7.2.13 ([Fortinet PSIRT, 2026-12-09](https://fortiguard.fortinet.com/psirt/FG-IR-26-295)). ENISA's record assigns it CVE-2026-149137 and CVSS 3.1 9.8 ([ENISA EUVD, 2026-12-09](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-152105)), and Fortinet's advisory does not report it exploited.
  117  
  118  **Exposure:** FortiManager and FortiAnalyzer units on 8.0.1 to 8.0.2 or 7.6.8, plus the Cloud variants on the same versions, are affected for CVE-2026-147577, and the advisory names no configuration condition; the vector is the administrative interface over HTTP or HTTPS, so any unit whose administration is reachable from outside a management network is the exposed set ([Fortinet PSIRT, 2026-12-09](https://fortiguard.fortinet.com/psirt/FG-IR-26-290)).
  119  
  120  **Detection:** the advisory lists indicators of compromise to check on FortiManager: source addresses, and a file added under the temporary directory that Fortinet says can be checked with `diagnose system filesystem list tmp` ([Fortinet PSIRT, 2026-12-09](https://fortiguard.fortinet.com/psirt/FG-IR-26-290)). Beyond that, the management-plane telemetry classes are administrative-interface web logs and configuration-change audit on the unit; Fortinet does not describe exploitation behavior, so there is nothing more specific to hunt. For the devices a FortiManager manages, Fortinet says to review FortiGate event logs from the date of the identified indicators for unauthorized access or configuration changes ([Fortinet PSIRT, 2026-12-09](https://fortiguard.fortinet.com/psirt/FG-IR-26-290)).
  121  
  122  **Defender takeaway:** update FortiManager and FortiAnalyzer to 8.0.3 or 7.6.9 today (including units already on 8.0.2 or 7.6.8, which are still exposed to CVE-2026-147577), restrict FortiManager administrative access to named administrator addresses first where the update has to wait, and run Fortinet's compromise check on every FortiManager, because a fixed unit that was already compromised stays compromised ([Fortinet PSIRT, 2026-12-09](https://fortiguard.fortinet.com/psirt/FG-IR-26-290)). On a unit that shows Fortinet's indicators, Fortinet's recovery guidance recommends a fresh or re-initialized FortiManager, with the devices re-added or a backup taken before the indicators restored, and urgent credential changes on every managed device, since the database may have been exfiltrated ([Fortinet PSIRT, 2026-12-09](https://fortiguard.fortinet.com/psirt/FG-IR-26-290)).
  123  
  124  ## Update — 2026-12-12T04:29:37Z
  125  
  126  Fortinet's advisory FG-IR-26-290, which prints 2026-12-09 as its initial publication and no later revision, now carries a Recovery section ([Fortinet PSIRT, 2026-12-09](https://fortiguard.fortinet.com/psirt/FG-IR-26-290)). It says a configuration backup holds no OS or system-level file changes, so restoring a backup from a compromised unit onto a fresh or re-initialized one would not carry such changes over, while the restored data may have been tampered with and needs a careful review for accuracy ([Fortinet PSIRT, 2026-12-09](https://fortiguard.fortinet.com/psirt/FG-IR-26-290)).
  127  
  128  Fortinet's recommended recovery (Option 1) is a fresh FortiManager VM or a re-initialized hardware model, with the managed devices added or discovered again or with a backup taken before the indicators were detected restored; the alternative (Option 2) restores components or a backup from the compromised unit and requires manual verification of the running configuration ([Fortinet PSIRT, 2026-12-09](https://fortiguard.fortinet.com/psirt/FG-IR-26-290)). For VM installations it suggests keeping a copy of the compromised unit in an isolated network in offline mode to compare against the new one ([Fortinet PSIRT, 2026-12-09](https://fortiguard.fortinet.com/psirt/FG-IR-26-290)).
  129  
  130  Because data may have been exfiltrated from the FortiManager database, Fortinet recommends urgently changing the credentials of all managed devices, among them administrator accounts, certificate private keys and passwords, VPN pre-shared keys, local user accounts, TACACS, LDAP and Active Directory, RADIUS and SNMP secrets, routing neighbour passwords, wireless keys, automation-stitch, PPPoE and SMTP passwords and the HA cluster password ([Fortinet PSIRT, 2026-12-09](https://fortiguard.fortinet.com/psirt/FG-IR-26-290)). It says it has not seen, or been made aware of, managed devices compromised through a compromised FortiManager, but that this should be assumed possible, and that FortiGate event logs should be reviewed from the date of the identified indicators for unauthorized access or configuration changes ([Fortinet PSIRT, 2026-12-09](https://fortiguard.fortinet.com/psirt/FG-IR-26-290)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 37e38e9f6147e0d4d08e370f5a5f0f284444823e: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -8 +8,2 @@ summary: >
… and check the unit for the compromise indicators Fortinet lists; {+its recovery guidance recommends a fresh or re-initialized FortiManager and urgently changing the credentials of every managed device.+}
  Fortinet published a second advisory the same day for a clusterd path traversal, CVE-2026-149137, that may allow unauthenticated code execution and is not reported exploited.
@@ -10 +11 @@ discovered_at: "2026-12-10T04:46:33Z"
updated_at: [-null-]{+"2026-12-12T04:29:37Z"+}
@@ -18,0 +20 @@ immediate_action:
    {+On a unit that shows Fortinet's indicators, Fortinet recommends a fresh or re-initialized FortiManager and urgently changing the credentials of every device it manages.+}
@@ -86,0 +89 @@ actions:
  {+- "Run Fortinet's compromise check on every FortiManager (the added file listed … (66 words, whole in the current state above) … of every managed FortiGate, because the FortiManager database may have been exfiltrated."+}
@@ -95,0 +99,10 @@ updates:
  {+- at: "2026-12-12T04:29:37Z"+}
{+    run_id: 2026-12-12T0356Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      Fortinet's advisory for CVE-2026-147577 now carries recovery guidance for a compromised+}
{+      FortiManager: a fresh or re-initialized unit, urgent credential changes on every managed device+}
{+      because the database may have been exfiltrated, and a review of FortiGate event logs from the date+}
{+      of the identified indicators. The entry's summary, immediate action, action list, detection and+}
{+      takeaway now carry the rebuild and credential-rotation step.+}
{+    fields: [summary, immediate_action, actions, body]+}
@@ -107 +120,9 @@ Fortinet published a second advisory the same day, FG-IR-26-295, for a path trav
… exploitation behavior, so there is nothing more specific to hunt. {+For the devices a FortiManager manages, Fortinet says to review FortiGate event logs from the date of the identified indicators for unauthorized access or configuration changes ([Fortinet PSIRT, 2026-12-09](https://fortiguard.fortinet.com/psirt/FG-IR-26-290)).+}

{+**Defender takeaway:** update FortiManager and FortiAnalyzer to 8.0.3 or 7.6.9 today (including … (106 words, whole in the current state above) … managed device, since the database may have been exfiltrated ([Fortinet PSIRT, 2026-12-09](https://fortiguard.fortinet.com/psirt/FG-IR-26-290)).+}

{+## Update — 2026-12-12T04:29:37Z+}

{+Fortinet's advisory FG-IR-26-290, which prints 2026-12-09 as its initial publication and no … (73 words, whole in the current state above) … tampered with and needs a careful review for accuracy ([Fortinet PSIRT, 2026-12-09](https://fortiguard.fortinet.com/psirt/FG-IR-26-290)).+}

{+Fortinet's recommended recovery (Option 1) is a fresh FortiManager VM or a … (86 words, whole in the current state above) … in offline mode to compare against the new one ([Fortinet PSIRT, 2026-12-09](https://fortiguard.fortinet.com/psirt/FG-IR-26-290)).+}
@@ -109 +130 @@ Fortinet published a second advisory the same day, FG-IR-26-295, for a path trav
[-**Defender takeaway:** update FortiManager and FortiAnalyzer to 8.0.3 or 7.6.9 today (including units already on 8.0.2 or 7.6.8, which are still exposed to CVE-2026-147577), restrict-]{+Because data may have been exfiltrated from the+} FortiManager [-administrative access to named-]{+database, Fortinet recommends urgently changing the credentials of all managed devices, among them+} administrator [-addresses first where-]{+accounts, certificate private keys and passwords, VPN pre-shared keys, local user accounts, TACACS, LDAP and Active Directory, RADIUS and SNMP secrets, routing neighbour passwords, wireless keys, automation-stitch, PPPoE and SMTP passwords and+} the [-update-]{+HA cluster password ([Fortinet PSIRT, 2026-12-09](https://fortiguard.fortinet.com/psirt/FG-IR-26-290)). It says it+} has [-to wait, and run Fortinet's compromise check on every FortiManager, because a fixed unit that was already-]{+not seen, or been made aware of, managed devices+} compromised [-stays-]{+through a+} compromised {+FortiManager, but that this should be assumed possible, and that FortiGate event logs should be reviewed from the date of the identified indicators for unauthorized access or configuration changes+} ([Fortinet PSIRT, 2026-12-09](https://fortiguard.fortinet.com/psirt/FG-IR-26-290)).

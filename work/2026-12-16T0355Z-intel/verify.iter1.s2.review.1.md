# review entries/2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path.md against 29bd48b087c2e1f368deedca9c6a7c31cc1e1817 for 2026-12-16T0355Z-intel: current state and every change whole; collapsed: sources 3/4, evidence 2/3, updates 1/2, sections 1/2 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-142383, Fortinet FortiWeb: unauthenticated GUI path-confusion administrator bypass, patch available, exploitation disputed (CVSS 9.8)"
    5  headline: "FortiWeb CVE-2026-142383: pre-auth admin bypass, patched; Fortinet and NCSC-CH disagree on exploitation"
    6  summary: >
    7    Fortinet's advisory FG-IR-26-280 (2026-12-09) describes CVE-2026-142383 (CVSS 9.8), a path-confusion flaw in the FortiWeb GUI on 8.0.2 to 8.0.5, 7.6.5 to 7.6.9, 7.4.10 to 7.4.13 and 7.2.12 that may allow a remote unauthenticated attacker to run requests as an administrator; fixed builds exist and no workaround is listed. Censys reports public proof-of-concept code on GitHub since 2026-12-10, including a scanning and exploitation tool. Fortinet lists the flaw as not known to be exploited as of 2026-12-15 (Censys), while NCSC-CH's advisory of 2026-12-10 says it is exploited according to Fortinet.
    8  discovered_at: "2026-12-11T05:21:52Z"
    9  updated_at: "2026-12-16T04:43:29Z"
   10  event_date: "2026-12-09"
   11  run_id: 2026-12-11T0355Z-intel
   12  priority: high
   13  immediate_action: null
   14  tags: [vulnerabilities, auth-bypass, pre-auth, zero-click, patch-available, poc-public]
   15  regions: [global, switzerland]
   16  sectors: [technology]
   17  entities: ["product:fortinet-fortiweb"]
   18  techniques: [T1190, T1136]
   19  affected_products: ["Fortinet FortiWeb"]
   20  cves:
   21    - id: CVE-2026-142383
   22      cvss: "9.8"
   23      epss: null
   24      type: auth-bypass
   25      vector: zero-click
   26      auth: pre-auth
   27      status: [poc-public, patch-available]
   28      affected: "FortiWeb 8.0.2 through 8.0.5, 7.6.5 through 7.6.9, 7.4.10 through 7.4.13 and 7.2.12"
   29      fixed: "FortiWeb 8.0.6, 7.6.10, 7.4.14 and 7.2.13 or above"
   30  sources:
        … 3 sources record(s) unchanged since 29bd48b087c2e1f368deedca9c6a7c31cc1e1817, lines 31-42
   43    - url: "https://censys.com/advisory/cve-2026-142383/"
   44      publisher: "Censys (rapid-response advisory)"
   45      date: "2026-12-15"
   46      role: corroborating
   47  closed_sources: []
   48  evidence:
        … 2 evidence record(s) unchanged since 29bd48b087c2e1f368deedca9c6a7c31cc1e1817, lines 49-54
   55    - quote: "Public proof-of-concept code has appeared on GitHub since December 10, 2026, including a tool for scanning and exploitation at scale."
   56      publisher: "Censys"
   57      source_url: "https://censys.com/advisory/cve-2026-142383/"
   58  verification: single-source
   59  sourcing_note: >
   60    Fortinet owns the record, the fix and the exploitation field; NCSC-CH and ENISA's record restate its advisory, so the assessor is one.
   61    NCSC-CH attributes its exploited status to Fortinet, which contradicts Fortinet's own field, so it is treated as disputed.
   62  confidence: high
   63  references: ["2026-10-22/k0t-fortiweb-fortigate-globalprotect-edge-device-campaign"]
   64  deep_dive: false
   65  deep_dive_category: null
   66  org_triage: null
   67  classification:
   68    reliability: A
   69    credibility: 2
   70  watchlist_hit: false
   71  actions:
   72    - "Upgrade FortiWeb 8.0.2 through 8.0.5 to 8.0.6, 7.6.5 through 7.6.9 to 7.6.10, 7.4.10 through 7.4.13 to 7.4.14 and 7.2.12 to 7.2.13 or above."
   73    - "Take the FortiWeb management GUI off every network that untrusted hosts reach and review administrator accounts and recent configuration changes on any appliance whose GUI was reachable while it ran an affected build, because public proof-of-concept code creates an administrator without credentials and an account created before patching survives the upgrade."
   74  updates:
   75  … 2026-12-15T04:34:05Z update: Fortinet revised advisory FG-IR-26-280 on 2026-12-14 ("updated affected version"): FortiWeb 7.4.10 through 7.4.13 is now listed as affected, with the fix in 7.4.14 or above, so an appliance on 7.4.13 still needs the upgrade; ENISA's record lists the same range.
   83    - at: "2026-12-16T04:43:29Z"
   84      run_id: 2026-12-16T0355Z-intel
   85      type: update
   86      summary: >
   87        Censys reports public proof-of-concept code for FortiWeb CVE-2026-142383 on GitHub since 2026-12-10,
   88        including a tool for scanning and exploitation at scale, and says an administrator account created
   89        before patching survives the upgrade; Fortinet still lists the flaw as not known to be exploited, so
   90        the dispute with NCSC-CH stays open.
   91      fields: [actions, body, cves, evidence, sources, summary, tags, techniques]
   92  migrated_from: null
   93  ---
   94  
   95  Fortinet's advisory of 2026-12-09 (FG-IR-26-280) describes a path-confusion flaw [CWE-22] in the FortiWeb GUI that may allow a remote unauthenticated attacker to bypass authentication and execute any request as an administrator; it lists fixed builds on the 8.0, 7.6, 7.4 and 7.2 branches and names no virtual patch and no workaround ([Fortinet PSIRT, 2026-12-09](https://fortiguard.fortinet.com/psirt/FG-IR-26-280)). NCSC-CH lists the flaw as critical at CVSS 9.8 ([NCSC-CH, 2026-12-10](https://security-hub.ncsc.admin.ch/#/posts/13337)), and ENISA's EUVD record carries the same score and, as updated on 2026-12-14, the same affected ranges ([ENISA EUVD, 2026-12-09](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-152097)). Fortinet found it internally, and neither the advisory nor the NCSC-CH text describes the vulnerable path or the request format ([Fortinet PSIRT, 2026-12-09](https://fortiguard.fortinet.com/psirt/FG-IR-26-280); [NCSC-CH, 2026-12-10](https://security-hub.ncsc.admin.ch/#/posts/13337)).
   96  
   97  The two sources disagree on exploitation. As of 2026-12-11, Fortinet's advisory carries a "Known Exploited" field that reads No ([Fortinet PSIRT, 2026-12-09](https://fortiguard.fortinet.com/psirt/FG-IR-26-280)), while the NCSC-CH advisory gives the current status as "Exploited according to Fortinet, not yet in KEV catalog" ([NCSC-CH, 2026-12-10](https://security-hub.ncsc.admin.ch/#/posts/13337)). Neither page describes an attack, so the flaw is treated as unconfirmed exploitation, not as exploited, until Fortinet, CISA or an incident report says otherwise.
   98  
   99  NCSC-CH points out that the affected ranges begin at the builds that fixed CVE-2025-64446, which it calls actively exploited, so an appliance that was patched for that bug and not upgraded since is exposed to this one ([NCSC-CH, 2026-12-10](https://security-hub.ncsc.admin.ch/#/posts/13337)).
  100  
  101  **Exposure:** FortiWeb on 8.0.2 through 8.0.5, 7.6.5 through 7.6.9, 7.4.10 through 7.4.13 or 7.2.12; the precondition is network access to the GUI and management interface, with no authentication or user interaction ([Fortinet PSIRT, 2026-12-09](https://fortiguard.fortinet.com/psirt/FG-IR-26-280); [NCSC-CH, 2026-12-10](https://security-hub.ncsc.admin.ch/#/posts/13337)).
  102  
  103  **Detection:** NCSC-CH advises reviewing configuration and logs after the upgrade for unexpected changes and unauthorized administrator accounts ([NCSC-CH, 2026-12-10](https://security-hub.ncsc.admin.ch/#/posts/13337)). The telemetry classes are management-interface request logs and the appliance's administrator-account and configuration-change audit; Censys says the public proof of concept reads system status and creates an administrator account through the management API without credentials, so management-API requests that reach those functions without a preceding login, and administrator-account creation, are the telemetry to read; an account created before patching survives the upgrade ([Censys, 2026-12-15](https://censys.com/advisory/cve-2026-142383/)).
  104  
  105  **Defender takeaway:** upgrade to a fixed build and, until then, take administrative access off internet-facing interfaces, which NCSC-CH names as the temporary measure while saying it does not remove the flaw ([NCSC-CH, 2026-12-10](https://security-hub.ncsc.admin.ch/#/posts/13337)). Treat any appliance whose GUI was reachable from outside a management network while it ran an affected build as one to audit for administrator accounts and configuration changes nobody made, because public proof-of-concept code creates an administrator without credentials and the sources disagree on whether the flaw has been used ([Censys, 2026-12-15](https://censys.com/advisory/cve-2026-142383/)).
  106  
  107  ## Update — 2026-12-15T04:34:05Z   … unchanged since 29bd48b087c2e1f368deedca9c6a7c31cc1e1817, 78 words, lines 107-110
  111  ## Update — 2026-12-16T04:43:29Z
  112  
  113  Censys's advisory of 2026-12-15 reports that public proof-of-concept code has been on GitHub since 2026-12-10, including a tool for scanning and exploitation at scale, and says the code demonstrates reading system status and creating a new administrator account through the FortiWeb management API without credentials ([Censys, 2026-12-15](https://censys.com/advisory/cve-2026-142383/)). Censys writes that Fortinet lists the flaw as not known to be exploited and that no public reports of exploitation were found as of 2026-12-15, which leaves the disagreement with NCSC-CH unresolved ([Censys, 2026-12-15](https://censys.com/advisory/cve-2026-142383/)).
  114  
  115  Censys says an administrator account created before patching survives the upgrade, and advises reviewing the administrator accounts and recent configuration changes of any appliance whose management GUI was reachable while it ran an affected build ([Censys, 2026-12-15](https://censys.com/advisory/cve-2026-142383/)). It repeats the fixed builds 8.0.6, 7.6.10, 7.4.14 and 7.2.13 and that 7.4.13 is not fixed ([Censys, 2026-12-15](https://censys.com/advisory/cve-2026-142383/)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 29bd48b087c2e1f368deedca9c6a7c31cc1e1817: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -7,2 +7 @@ summary: >
… an administrator; fixed builds exist and no workaround is listed. [-As of 2026-12-11, Fortinet's record-]{+Censys reports public proof-of-concept code on GitHub since 2026-12-10, including a scanning and exploitation tool. Fortinet+} lists [-it-]{+the flaw+} as not known to be [-exploited,-]{+exploited as of 2026-12-15 (Censys),+} while [-the NCSC-CH-]{+NCSC-CH's+} advisory of 2026-12-10 says it is exploited according to [-Fortinet, and neither page describes an attack.-]{+Fortinet.+}
@@ -10 +9 @@ discovered_at: "2026-12-11T05:21:52Z"
updated_at: [-"2026-12-15T04:34:05Z"-]{+"2026-12-16T04:43:29Z"+}
@@ -15 +14 @@ immediate_action: null
tags: [vulnerabilities, auth-bypass, pre-auth, zero-click, [-patch-available]-]{+patch-available, poc-public]+}
@@ -19 +18 @@ entities: ["product:fortinet-fortiweb"]
techniques: [-[T1190]-]{+[T1190, T1136]+}
@@ -28 +27 @@ cves:
    status: [-[patch-available]-]{+[poc-public, patch-available]+}
@@ -43,0 +43,4 @@ sources:
  {+- url: "https://censys.com/advisory/cve-2026-142383/"+}
{+    publisher: "Censys (rapid-response advisory)"+}
{+    date: "2026-12-15"+}
{+    role: corroborating+}
@@ -51,0 +55,3 @@ evidence:
  {+- quote: "Public proof-of-concept code has appeared on GitHub since December 10, 2026, including a tool for scanning and exploitation at scale."+}
{+    publisher: "Censys"+}
{+    source_url: "https://censys.com/advisory/cve-2026-142383/"+}
@@ -66,0 +73 @@ actions:
  {+- "Take the FortiWeb management GUI off every network that untrusted hosts … (52 words, whole in the current state above) … administrator without credentials and an account created before patching survives the upgrade."+}
@@ -75,0 +83,9 @@ updates:
  {+- at: "2026-12-16T04:43:29Z"+}
{+    run_id: 2026-12-16T0355Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      Censys reports public proof-of-concept code for FortiWeb CVE-2026-142383 on GitHub since 2026-12-10,+}
{+      including a tool for scanning and exploitation at scale, and says an administrator account created+}
{+      before patching survives the upgrade; Fortinet still lists the flaw as not known to be exploited, so+}
{+      the dispute with NCSC-CH stays open.+}
{+    fields: [actions, body, cves, evidence, sources, summary, tags, techniques]+}
@@ -87 +103 @@ NCSC-CH points out that the affected ranges begin at the builds that fixed CVE-2
… management-interface request logs and the appliance's administrator-account and configuration-change audit; [-neither source describes attack behavior,-]{+Censys says the public proof of concept reads system status and creates an administrator account through the management API without credentials,+} so [-there is no pattern-]{+management-API requests that reach those functions without a preceding login, and administrator-account creation, are the telemetry+} to [-match on.-]{+read; an account created before patching survives the upgrade ([Censys, 2026-12-15](https://censys.com/advisory/cve-2026-142383/)).+}
@@ -89 +105 @@ NCSC-CH points out that the affected ranges begin at the builds that fixed CVE-2
… appliance whose GUI was reachable from outside a management network {+while it ran an affected build+} as one to audit for [-new administrators,-]{+administrator accounts and configuration changes nobody made,+} because {+public proof-of-concept code creates an administrator without credentials and+} the[-two-] sources disagree on whether [-it-]{+the flaw+} has been [-used.-]{+used ([Censys, 2026-12-15](https://censys.com/advisory/cve-2026-142383/)).+}
@@ -93,0 +110,6 @@ Fortinet revised advisory FG-IR-26-280 on 2026-12-14, and its timeline records t

{+## Update — 2026-12-16T04:43:29Z+}

{+Censys's advisory of 2026-12-15 reports that public proof-of-concept code has been on … (81 words, whole in the current state above) … as of 2026-12-15, which leaves the disagreement with NCSC-CH unresolved ([Censys, 2026-12-15](https://censys.com/advisory/cve-2026-142383/)).+}

{+Censys says an administrator account created before patching survives the upgrade, and … (55 words, whole in the current state above) … 7.6.10, 7.4.14 and 7.2.13 and that 7.4.13 is not fixed ([Censys, 2026-12-15](https://censys.com/advisory/cve-2026-142383/)).+}

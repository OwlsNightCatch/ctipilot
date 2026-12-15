# review entries/2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path.md against 4deca8cb30a3f11e30ef24249d8694d56786546f for 2026-12-15T0355Z-intel: current state and every change whole; collapsed: sources 3/3, evidence 2/2, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-142383, Fortinet FortiWeb: unauthenticated GUI path-confusion administrator bypass, patch available, exploitation disputed (CVSS 9.8)"
    5  headline: "FortiWeb CVE-2026-142383: pre-auth admin bypass, patched; Fortinet and NCSC-CH disagree on exploitation"
    6  summary: >
    7    Fortinet's advisory FG-IR-26-280 (2026-12-09) describes CVE-2026-142383 (CVSS 9.8), a path-confusion flaw in the FortiWeb GUI on 8.0.2 to 8.0.5, 7.6.5 to 7.6.9, 7.4.10 to 7.4.13 and 7.2.12 that may allow a remote unauthenticated attacker to run requests as an administrator; fixed builds exist and no workaround is listed.
    8    As of 2026-12-11, Fortinet's record lists it as not known to be exploited, while the NCSC-CH advisory of 2026-12-10 says it is exploited according to Fortinet, and neither page describes an attack.
    9  discovered_at: "2026-12-11T05:21:52Z"
   10  updated_at: "2026-12-15T04:34:05Z"
   11  event_date: "2026-12-09"
   12  run_id: 2026-12-11T0355Z-intel
   13  priority: high
   14  immediate_action: null
   15  tags: [vulnerabilities, auth-bypass, pre-auth, zero-click, patch-available]
   16  regions: [global, switzerland]
   17  sectors: [technology]
   18  entities: ["product:fortinet-fortiweb"]
   19  techniques: [T1190]
   20  affected_products: ["Fortinet FortiWeb"]
   21  cves:
   22    - id: CVE-2026-142383
   23      cvss: "9.8"
   24      epss: null
   25      type: auth-bypass
   26      vector: zero-click
   27      auth: pre-auth
   28      status: [patch-available]
   29      affected: "FortiWeb 8.0.2 through 8.0.5, 7.6.5 through 7.6.9, 7.4.10 through 7.4.13 and 7.2.12"
   30      fixed: "FortiWeb 8.0.6, 7.6.10, 7.4.14 and 7.2.13 or above"
   31  sources:
        … 3 sources record(s) unchanged since 4deca8cb30a3f11e30ef24249d8694d56786546f, lines 32-43
   44  closed_sources: []
   45  evidence:
        … 2 evidence record(s) unchanged since 4deca8cb30a3f11e30ef24249d8694d56786546f, lines 46-51
   52  verification: single-source
   53  sourcing_note: >
   54    Fortinet owns the record, the fix and the exploitation field; NCSC-CH and ENISA's record restate its advisory, so the assessor is one.
   55    NCSC-CH attributes its exploited status to Fortinet, which contradicts Fortinet's own field, so it is treated as disputed.
   56  confidence: high
   57  references: ["2026-10-22/k0t-fortiweb-fortigate-globalprotect-edge-device-campaign"]
   58  deep_dive: false
   59  deep_dive_category: null
   60  org_triage: null
   61  classification:
   62    reliability: A
   63    credibility: 2
   64  watchlist_hit: false
   65  actions:
   66    - "Upgrade FortiWeb 8.0.2 through 8.0.5 to 8.0.6, 7.6.5 through 7.6.9 to 7.6.10, 7.4.10 through 7.4.13 to 7.4.14 and 7.2.12 to 7.2.13 or above."
   67  updates:
   68    - at: "2026-12-15T04:34:05Z"
   69      run_id: 2026-12-15T0355Z-intel
   70      type: update
   71      summary: >
   72        Fortinet revised advisory FG-IR-26-280 on 2026-12-14 ("updated affected version"): FortiWeb 7.4.10
   73        through 7.4.13 is now listed as affected, with the fix in 7.4.14 or above, so an appliance on 7.4.13
   74        still needs the upgrade; ENISA's record lists the same range.
   75      fields: [actions, body, cves, summary]
   76  migrated_from: null
   77  ---
   78  
   79  Fortinet's advisory of 2026-12-09 (FG-IR-26-280) describes a path-confusion flaw [CWE-22] in the FortiWeb GUI that may allow a remote unauthenticated attacker to bypass authentication and execute any request as an administrator; it lists fixed builds on the 8.0, 7.6, 7.4 and 7.2 branches and names no virtual patch and no workaround ([Fortinet PSIRT, 2026-12-09](https://fortiguard.fortinet.com/psirt/FG-IR-26-280)). NCSC-CH lists the flaw as critical at CVSS 9.8 ([NCSC-CH, 2026-12-10](https://security-hub.ncsc.admin.ch/#/posts/13337)), and ENISA's EUVD record carries the same score and, as updated on 2026-12-14, the same affected ranges ([ENISA EUVD, 2026-12-09](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-152097)). Fortinet found it internally, and neither the advisory nor the NCSC-CH text describes the vulnerable path or the request format ([Fortinet PSIRT, 2026-12-09](https://fortiguard.fortinet.com/psirt/FG-IR-26-280); [NCSC-CH, 2026-12-10](https://security-hub.ncsc.admin.ch/#/posts/13337)).
   80  
   81  The two sources disagree on exploitation. As of 2026-12-11, Fortinet's advisory carries a "Known Exploited" field that reads No ([Fortinet PSIRT, 2026-12-09](https://fortiguard.fortinet.com/psirt/FG-IR-26-280)), while the NCSC-CH advisory gives the current status as "Exploited according to Fortinet, not yet in KEV catalog" ([NCSC-CH, 2026-12-10](https://security-hub.ncsc.admin.ch/#/posts/13337)). Neither page describes an attack, so the flaw is treated as unconfirmed exploitation, not as exploited, until Fortinet, CISA or an incident report says otherwise.
   82  
   83  NCSC-CH points out that the affected ranges begin at the builds that fixed CVE-2025-64446, which it calls actively exploited, so an appliance that was patched for that bug and not upgraded since is exposed to this one ([NCSC-CH, 2026-12-10](https://security-hub.ncsc.admin.ch/#/posts/13337)).
   84  
   85  **Exposure:** FortiWeb on 8.0.2 through 8.0.5, 7.6.5 through 7.6.9, 7.4.10 through 7.4.13 or 7.2.12; the precondition is network access to the GUI and management interface, with no authentication or user interaction ([Fortinet PSIRT, 2026-12-09](https://fortiguard.fortinet.com/psirt/FG-IR-26-280); [NCSC-CH, 2026-12-10](https://security-hub.ncsc.admin.ch/#/posts/13337)).
   86  
   87  **Detection:** NCSC-CH advises reviewing configuration and logs after the upgrade for unexpected changes and unauthorized administrator accounts ([NCSC-CH, 2026-12-10](https://security-hub.ncsc.admin.ch/#/posts/13337)). The telemetry classes are management-interface request logs and the appliance's administrator-account and configuration-change audit; neither source describes attack behavior, so there is no pattern to match on.
   88  
   89  **Defender takeaway:** upgrade to a fixed build and, until then, take administrative access off internet-facing interfaces, which NCSC-CH names as the temporary measure while saying it does not remove the flaw ([NCSC-CH, 2026-12-10](https://security-hub.ncsc.admin.ch/#/posts/13337)). Treat any appliance whose GUI was reachable from outside a management network as one to audit for new administrators, because the two sources disagree on whether it has been used.
   90  
   91  ## Update — 2026-12-15T04:34:05Z
   92  
   93  Fortinet revised advisory FG-IR-26-280 on 2026-12-14, and its timeline records the change as "updated affected version": the FortiWeb 7.4 row now lists 7.4.10 through 7.4.13 as affected, with the solution "Upgrade to 7.4.14 or above" ([Fortinet PSIRT, 2026-12-09](https://fortiguard.fortinet.com/psirt/FG-IR-26-280)). A 7.4 appliance on 7.4.13 is therefore affected and needs 7.4.14, and the 8.0, 7.6 and 7.2 ranges are unchanged ([Fortinet PSIRT, 2026-12-09](https://fortiguard.fortinet.com/psirt/FG-IR-26-280)). ENISA's EUVD record, as updated on 2026-12-14, lists FortiWeb 7.4.10 through 7.4.13 as affected ([ENISA EUVD, 2026-12-09](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-152097)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 4deca8cb30a3f11e30ef24249d8694d56786546f: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -7 +7 @@ summary: >
… GUI on 8.0.2 to 8.0.5, 7.6.5 to 7.6.9, 7.4.10 to [-7.4.12-]{+7.4.13+} and 7.2.12 that may allow a remote unauthenticated attacker to …
@@ -10 +10 @@ discovered_at: "2026-12-11T05:21:52Z"
updated_at: [-null-]{+"2026-12-15T04:34:05Z"+}
@@ -29 +29 @@ cves:
    affected: "FortiWeb 8.0.2 through 8.0.5, 7.6.5 through 7.6.9, 7.4.10 through [-7.4.12-]{+7.4.13+} and 7.2.12"
@@ -66,2 +66,10 @@ actions:
… 8.0.5 to 8.0.6, 7.6.5 through 7.6.9 to 7.6.10, 7.4.10 through [-7.4.12-]{+7.4.13+} to 7.4.14 and 7.2.12 to 7.2.13 or above."
updates:
  [-[]-]{+- at: "2026-12-15T04:34:05Z"+}
{+    run_id: 2026-12-15T0355Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      Fortinet revised advisory FG-IR-26-280 on 2026-12-14 ("updated affected version"): FortiWeb 7.4.10+}
{+      through 7.4.13 is now listed as affected, with the fix in 7.4.14 or above, so an appliance on 7.4.13+}
{+      still needs the upgrade; ENISA's record lists the same range.+}
{+    fields: [actions, body, cves, summary]+}
@@ -71 +79 @@ migrated_from: null
… bypass authentication and execute any request as an administrator; it[-rates the flaw critical at CVSS 9.8,-] lists fixed builds on the 8.0, 7.6, 7.4 and 7.2 [-branches,-]{+branches+} and names no virtual patch and no workaround ([Fortinet PSIRT, 2026-12-09](https://fortiguard.fortinet.com/psirt/FG-IR-26-280)). {+NCSC-CH lists the flaw as critical at CVSS 9.8 ([NCSC-CH, 2026-12-10](https://security-hub.ncsc.admin.ch/#/posts/13337)), and+} ENISA's EUVD record carries the same score [-and-]{+and, as updated on 2026-12-14, the same+} affected ranges ([ENISA EUVD, 2026-12-09](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-152097)). Fortinet found it internally, and …
@@ -77 +85 @@ NCSC-CH points out that the affected ranges begin at the builds that fixed CVE-2
… FortiWeb on 8.0.2 through 8.0.5, 7.6.5 through 7.6.9, 7.4.10 through [-7.4.12-]{+7.4.13+} or 7.2.12; the precondition is network access to the GUI …
@@ -81,0 +90,4 @@ NCSC-CH points out that the affected ranges begin at the builds that fixed CVE-2

{+## Update — 2026-12-15T04:34:05Z+}

{+Fortinet revised advisory FG-IR-26-280 on 2026-12-14, and its timeline records the change … (78 words, whole in the current state above) … on 2026-12-14, lists FortiWeb 7.4.10 through 7.4.13 as affected ([ENISA EUVD, 2026-12-09](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-152097)).+}

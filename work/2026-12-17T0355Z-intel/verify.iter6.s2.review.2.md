# review entries/2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path.md against 2e6553b57105a0f4a10dc939fc1e11dc6e61ec95 for 2026-12-17T0355Z-intel: current state and every change whole; collapsed: sources 4/6, evidence 3/4, updates 2/3, sections 2/3 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-142383, Fortinet FortiWeb: unauthenticated GUI path-confusion administrator bypass, patch available, listed by CISA as exploited (CVSS 9.8)"
    5  headline: "FortiWeb CVE-2026-142383: pre-auth admin bypass, no workaround; CISA lists it as exploited, upgrade now"
    6  summary: >
    7    Fortinet's advisory FG-IR-26-280 (2026-12-09) describes CVE-2026-142383 (CVSS 9.8), a path-confusion flaw in the FortiWeb GUI on 8.0.2 to 8.0.5, 7.6.5 to 7.6.9, 7.4.10 to 7.4.13 and 7.2.12 that may allow a remote unauthenticated attacker to run requests as an administrator; fixed builds exist and no workaround is listed. Censys reports public proof-of-concept code on GitHub since 2026-12-10. CISA added the flaw to its Known Exploited Vulnerabilities catalogue on 2026-12-16, while Fortinet's advisory, last revised on 2026-12-14, still read Known Exploited: No as of 2026-12-17.
    8  discovered_at: "2026-12-11T05:21:52Z"
    9  updated_at: "2026-12-17T04:34:18Z"
   10  event_date: "2026-12-09"
   11  run_id: 2026-12-11T0355Z-intel
   12  priority: critical
   13  immediate_action:
   14    title: "Upgrade affected FortiWeb builds with a reachable GUI today"
   15    action: >
   16      CISA lists FortiWeb CVE-2026-142383, an unauthenticated administrator bypass in the FortiWeb GUI (CVSS 9.8), as exploited, and Fortinet lists no workaround. Upgrade FortiWeb 8.0.2 through 8.0.5 to 8.0.6, 7.6.5 through 7.6.9 to 7.6.10, 7.4.10 through 7.4.13 to 7.4.14 and 7.2.12 to 7.2.13 or above, then review administrator accounts and recent configuration changes on every FortiWeb that ran an affected build with its GUI reachable, because an account created before patching survives the upgrade.
   17  tags: [vulnerabilities, auth-bypass, pre-auth, zero-click, patch-available, poc-public, actively-exploited, cisa-kev]
   18  regions: [global, switzerland]
   19  sectors: [technology]
   20  entities: ["product:fortinet-fortiweb"]
   21  techniques: [T1190, T1136]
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
        … 4 sources record(s) unchanged since 2e6553b57105a0f4a10dc939fc1e11dc6e61ec95, lines 34-49
   50    - url: "https://www.cisa.gov/news-events/alerts/2026/12/16/cisa-adds-22-known-exploited-vulnerabilities-catalog"
   51      publisher: "CISA"
   52      date: "2026-12-16"
   53      role: corroborating
   54    - url: "https://cyber.gc.ca/en/alerts-advisories/fortinet-security-advisory-av26-1256"
   55      publisher: "Canadian Centre for Cyber Security"
   56      date: "2026-12-10"
   57      role: corroborating
   58  closed_sources: []
   59  evidence:
        … 3 evidence record(s) unchanged since 2e6553b57105a0f4a10dc939fc1e11dc6e61ec95, lines 60-68
   69    - quote: "On December 16, 2026, Cybersecurity and Infrastructure Security Agency (CISA) added CVE-2026-142383 to their Known Exploited Vulnerabilities (KEV) Catalog."
   70      publisher: "Canadian Centre for Cyber Security"
   71      source_url: "https://cyber.gc.ca/en/alerts-advisories/fortinet-security-advisory-av26-1256"
   72  verification: single-source
   73  sourcing_note: "Fortinet owns the record and the fix, and NCSC-CH and ENISA's record restate its advisory; Fortinet's exploitation field still read No as of 2026-12-17 while CISA's catalogue listing of 2026-12-16, which CCCS repeats and which gives no evidence, says otherwise, so the status is disputed. The proof-of-concept report, the account-persistence advice and the report of a scanning and exploitation tool are Censys's own."
   74  confidence: high
   75  references: ["2026-10-22/k0t-fortiweb-fortigate-globalprotect-edge-device-campaign"]
   76  deep_dive: false
   77  deep_dive_category: null
   78  org_triage: null
   79  classification:
   80    reliability: A
   81    credibility: 2
   82  watchlist_hit: false
   83  actions:
   84    - "Upgrade FortiWeb 8.0.2 through 8.0.5 to 8.0.6, 7.6.5 through 7.6.9 to 7.6.10, 7.4.10 through 7.4.13 to 7.4.14 and 7.2.12 to 7.2.13 or above today, because CISA lists the flaw as exploited and Fortinet lists no workaround."
   85    - "Review administrator accounts and recent configuration changes on any FortiWeb whose GUI was reachable while it ran an affected build, because public proof-of-concept code creates an administrator without credentials and an account created before patching survives the upgrade."
   86  updates:
   87  … 2026-12-15T04:34:05Z update: Fortinet revised advisory FG-IR-26-280 on 2026-12-14 ("updated affected version"): FortiWeb 7.4.10 through 7.4.13 is now listed as affected, with the fix in 7.4.14 or above, so an appliance on 7.4.13 still needs the upgrade; ENISA's record lists the same range.
   95  … 2026-12-16T04:43:29Z update: Censys reports public proof-of-concept code for FortiWeb CVE-2026-142383 on GitHub since 2026-12-10, including a tool for scanning and exploitation at scale, and says an administrator account created before patching survives the upgrade; Censys writes that Fortinet still lists the flaw as not known to be exploited, so the dispute with NCSC-CH stays open.
  104    - at: "2026-12-17T04:34:18Z"
  105      run_id: 2026-12-17T0355Z-intel
  106      type: update
  107      summary: >
  108        CISA added FortiWeb CVE-2026-142383 to its Known Exploited Vulnerabilities catalogue on 2026-12-16,
  109        so the earlier statements that the flaw was not in KEV and that exploitation was unconfirmed no
  110        longer hold; with exploitation reported, no workaround and an unauthenticated administrator bypass,
  111        the upgrade is due today, and Fortinet's advisory still read Known Exploited: No as of 2026-12-17.
  112      fields: [actions, body, cves, evidence, headline, immediate_action, priority, sources, sourcing_note, summary, tags, title]
  113  migrated_from: null
  114  ---
  115  
  116  Fortinet's advisory of 2026-12-09 (FG-IR-26-280) describes a path-confusion flaw [CWE-22] in the FortiWeb GUI that may allow a remote unauthenticated attacker to bypass authentication and execute any request as an administrator; it lists fixed builds on the 8.0, 7.6, 7.4 and 7.2 branches and names no virtual patch and no workaround ([Fortinet PSIRT, 2026-12-09](https://fortiguard.fortinet.com/psirt/FG-IR-26-280)). NCSC-CH lists the flaw as critical at CVSS 9.8 ([NCSC-CH, 2026-12-10](https://security-hub.ncsc.admin.ch/#/posts/13337)), and ENISA's EUVD record carries the same score and the same affected ranges ([ENISA EUVD, 2026-12-09](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-152097)). Fortinet found it internally, and neither the advisory nor the NCSC-CH text describes the vulnerable path or the request format ([Fortinet PSIRT, 2026-12-09](https://fortiguard.fortinet.com/psirt/FG-IR-26-280); [NCSC-CH, 2026-12-10](https://security-hub.ncsc.admin.ch/#/posts/13337)).
  117  
  118  The sources disagree on exploitation. CISA lists the flaw in its Known Exploited Vulnerabilities catalogue as of 2026-12-16 ([CISA, 2026-12-16](https://www.cisa.gov/news-events/alerts/2026/12/16/cisa-adds-22-known-exploited-vulnerabilities-catalog)), and the NCSC-CH advisory of 2026-12-10 had given the status as "Exploited according to Fortinet, not yet in KEV catalog" ([NCSC-CH, 2026-12-10](https://security-hub.ncsc.admin.ch/#/posts/13337)), while Fortinet's advisory, last revised on 2026-12-14, still carries a "Known Exploited" field that reads No when read on 2026-12-17 ([Fortinet PSIRT, 2026-12-09](https://fortiguard.fortinet.com/psirt/FG-IR-26-280)). CISA's alert names no actor or victim, so its listing is the exploitation source.
  119  
  120  NCSC-CH points out that the affected ranges begin at the builds that fixed CVE-2025-64446, which it calls actively exploited, so an appliance that was patched for that bug and not upgraded since is exposed to this one ([NCSC-CH, 2026-12-10](https://security-hub.ncsc.admin.ch/#/posts/13337)).
  121  
  122  **Exposure:** FortiWeb on 8.0.2 through 8.0.5, 7.6.5 through 7.6.9, 7.4.10 through 7.4.13 or 7.2.12; the precondition is network access to the GUI and management interface, with no authentication or user interaction ([Fortinet PSIRT, 2026-12-09](https://fortiguard.fortinet.com/psirt/FG-IR-26-280); [NCSC-CH, 2026-12-10](https://security-hub.ncsc.admin.ch/#/posts/13337)).
  123  
  124  **Detection:** NCSC-CH advises reviewing configuration and logs after the upgrade for unexpected changes and unauthorized administrator accounts ([NCSC-CH, 2026-12-10](https://security-hub.ncsc.admin.ch/#/posts/13337)). The telemetry classes are management-interface request logs and the appliance's administrator-account and configuration-change audit; Censys says the public proof of concept reads system status and creates an administrator account through the management API without credentials, so management-API requests that reach those functions without a preceding login, and administrator-account creation, are the telemetry to read; an account created before patching survives the upgrade ([Censys, 2026-12-15](https://censys.com/advisory/cve-2026-142383/)).
  125  
  126  **Defender takeaway:** upgrade to a fixed build and, until then, take administrative access off internet-facing interfaces, which NCSC-CH names as the temporary measure while saying it does not remove the flaw ([NCSC-CH, 2026-12-10](https://security-hub.ncsc.admin.ch/#/posts/13337)). Treat any appliance whose GUI was reachable while it ran an affected build as one to audit for administrator accounts and configuration changes nobody made, because CISA lists the flaw as exploited ([CISA, 2026-12-16](https://www.cisa.gov/news-events/alerts/2026/12/16/cisa-adds-22-known-exploited-vulnerabilities-catalog)) and public proof-of-concept code creates an administrator without credentials ([Censys, 2026-12-15](https://censys.com/advisory/cve-2026-142383/)).
  127  
  128  ## Update — 2026-12-15T04:34:05Z   … unchanged since 2e6553b57105a0f4a10dc939fc1e11dc6e61ec95, 78 words, lines 128-131
  132  ## Update — 2026-12-16T04:43:29Z   … unchanged since 2e6553b57105a0f4a10dc939fc1e11dc6e61ec95, 118 words, lines 132-137
  138  ## Update — 2026-12-17T04:34:18Z
  139  
  140  CISA added CVE-2026-142383, listed as Fortinet FortiWeb Path Traversal, to its Known Exploited Vulnerabilities catalogue on 2026-12-16, on evidence of active exploitation ([CISA, 2026-12-16](https://www.cisa.gov/news-events/alerts/2026/12/16/cisa-adds-22-known-exploited-vulnerabilities-catalog)), and the Canadian Centre for Cyber Security records the listing in Update 2 of 2026-12-16 to its multi-product Fortinet advisory AV26-1256 ([CCCS, 2026-12-10](https://cyber.gc.ca/en/alerts-advisories/fortinet-security-advisory-av26-1256)). Fortinet's advisory FG-IR-26-280, last revised on 2026-12-14, still carries Known Exploited: No when read on 2026-12-17 ([Fortinet PSIRT, 2026-12-09](https://fortiguard.fortinet.com/psirt/FG-IR-26-280)), so CISA's listing and Fortinet's own field disagree. ENISA's EUVD record, updated 2026-12-16, lists the flaw as exploited since 2026-12-16 ([ENISA EUVD, 2026-12-09](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-152097)). With exploitation reported, an unauthenticated administrator bypass and no workaround, the upgrade is due today on every FortiWeb on an affected build whose GUI is reachable.

## This fire's changes, word by word (git diff -U0 --word-diff=plain 2e6553b57105a0f4a10dc939fc1e11dc6e61ec95: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -4,2 +4,2 @@ kind: vulnerability
… "CVE-2026-142383, Fortinet FortiWeb: unauthenticated GUI path-confusion administrator bypass, patch available, [-exploitation disputed-]{+listed by CISA as exploited+} (CVSS 9.8)"
headline: "FortiWeb CVE-2026-142383: pre-auth admin bypass, [-patched; Fortinet and NCSC-CH disagree on exploitation"-]{+no workaround; CISA lists it as exploited, upgrade now"+}
@@ -7 +7 @@ summary: >
… is listed. Censys reports public proof-of-concept code on GitHub since [-2026-12-10, including a scanning and exploitation tool. Fortinet lists-]{+2026-12-10. CISA added+} the flaw[-as not known-] to [-be exploited as of 2026-12-15 (Censys),-]{+its Known Exploited Vulnerabilities catalogue on 2026-12-16,+} while [-NCSC-CH's advisory-]{+Fortinet's advisory, last revised on 2026-12-14, still read Known Exploited: No as+} of [-2026-12-10 says it is exploited according to Fortinet.-]{+2026-12-17.+}
@@ -9 +9 @@ discovered_at: "2026-12-11T05:21:52Z"
updated_at: [-"2026-12-16T04:43:29Z"-]{+"2026-12-17T04:34:18Z"+}
@@ -12,3 +12,6 @@ run_id: 2026-12-11T0355Z-intel
priority: [-high-]{+critical+}
immediate_action:
  [-null-]{+title: "Upgrade affected FortiWeb builds with a reachable GUI today"+}
{+  action: >+}
{+CISA lists FortiWeb CVE-2026-142383, an unauthenticated administrator bypass in the FortiWeb GUI … (73 words, whole in the current state above) … its GUI reachable, because an account created before patching survives the upgrade.+}
tags: [vulnerabilities, auth-bypass, pre-auth, zero-click, patch-available, [-poc-public]-]{+poc-public, actively-exploited, cisa-kev]+}
@@ -27 +30 @@ cves:
    status: [-[poc-public,-]{+[exploited, cisa-kev, poc-public,+} patch-available]
@@ -46,0 +50,8 @@ sources:
  {+- url: "https://www.cisa.gov/news-events/alerts/2026/12/16/cisa-adds-22-known-exploited-vulnerabilities-catalog"+}
{+    publisher: "CISA"+}
{+    date: "2026-12-16"+}
{+    role: corroborating+}
{+  - url: "https://cyber.gc.ca/en/alerts-advisories/fortinet-security-advisory-av26-1256"+}
{+    publisher: "Canadian Centre for Cyber Security"+}
{+    date: "2026-12-10"+}
{+    role: corroborating+}
@@ -57,0 +69,3 @@ evidence:
  {+- quote: "On December 16, 2026, Cybersecurity and Infrastructure Security Agency (CISA) added CVE-2026-142383 to their Known Exploited Vulnerabilities (KEV) Catalog."+}
{+    publisher: "Canadian Centre for Cyber Security"+}
{+    source_url: "https://cyber.gc.ca/en/alerts-advisories/fortinet-security-advisory-av26-1256"+}
@@ -59,2 +73 @@ verification: single-source
sourcing_note: [->-]
[-  Fortinet-]{+"Fortinet+} owns the [-record, the fix-]{+record+} and the [-exploitation field;-]{+fix, and+} NCSC-CH and ENISA's record restate its [-advisory,-]{+advisory; Fortinet's exploitation field still read No as of 2026-12-17 while CISA's catalogue listing of 2026-12-16, which CCCS repeats and which gives no evidence, says otherwise,+} so the[-assessor is one, and NCSC-CH attributes an exploited-] status[-to Fortinet that contradicts Fortinet's own field, so it-] is[-treated as-] disputed. The proof-of-concept report, the account-persistence advice and the report of a scanning and exploitation tool are Censys's [-own.-]{+own."+}
@@ -71 +84 @@ actions:
… 7.4.10 through 7.4.13 to 7.4.14 and 7.2.12 to 7.2.13 or [-above."-]{+above today, because CISA lists the flaw as exploited and Fortinet lists no workaround."+}
@@ -90,0 +104,9 @@ updates:
  {+- at: "2026-12-17T04:34:18Z"+}
{+    run_id: 2026-12-17T0355Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      CISA added FortiWeb CVE-2026-142383 to its Known Exploited Vulnerabilities catalogue on 2026-12-16,+}
{+      so the earlier statements that the flaw was not in KEV and that exploitation was unconfirmed no+}
{+      longer hold; with exploitation reported, no workaround and an unauthenticated administrator bypass,+}
{+      the upgrade is due today, and Fortinet's advisory still read Known Exploited: No as of 2026-12-17.+}
{+    fields: [actions, body, cves, evidence, headline, immediate_action, priority, sources, sourcing_note, summary, tags, title]+}
@@ -94 +116 @@ migrated_from: null
… ([NCSC-CH, 2026-12-10](https://security-hub.ncsc.admin.ch/#/posts/13337)), and ENISA's EUVD record carries the same score [-and, as updated on 2026-12-14,-]{+and+} the same affected ranges ([ENISA EUVD, 2026-12-09](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-152097)). Fortinet found it …
@@ -96 +118 @@ Fortinet's advisory of 2026-12-09 (FG-IR-26-280) describes a path-confusion flaw
The[-two-] sources disagree on exploitation. [-As-]{+CISA lists the flaw in its Known Exploited Vulnerabilities catalogue as+} of [-2026-12-11, Fortinet's advisory carries a "Known Exploited" field that reads No ([Fortinet PSIRT, 2026-12-09](https://fortiguard.fortinet.com/psirt/FG-IR-26-280)), while-]{+2026-12-16 ([CISA, 2026-12-16](https://www.cisa.gov/news-events/alerts/2026/12/16/cisa-adds-22-known-exploited-vulnerabilities-catalog)), and+} the NCSC-CH advisory [-gives-]{+of 2026-12-10 had given+} the[-current-] status as "Exploited according to Fortinet, not yet in KEV catalog" ([NCSC-CH, [-2026-12-10](https://security-hub.ncsc.admin.ch/#/posts/13337)). Neither page describes an attack,-]{+2026-12-10](https://security-hub.ncsc.admin.ch/#/posts/13337)), while Fortinet's advisory, last revised on 2026-12-14, still carries a "Known Exploited" field that reads No when read on 2026-12-17 ([Fortinet PSIRT, 2026-12-09](https://fortiguard.fortinet.com/psirt/FG-IR-26-280)). CISA's alert names no actor or victim,+} so [-the flaw-]{+its listing+} is [-treated as unconfirmed exploitation, not as exploited, until Fortinet, CISA or an incident report says otherwise.-]{+the exploitation source.+}
@@ -104 +126 @@ NCSC-CH points out that the affected ranges begin at the builds that fixed CVE-2
… audit for administrator accounts and configuration changes nobody made, because {+CISA lists the flaw as exploited ([CISA, 2026-12-16](https://www.cisa.gov/news-events/alerts/2026/12/16/cisa-adds-22-known-exploited-vulnerabilities-catalog)) and+} public proof-of-concept code creates an administrator without credentials ([Censys, 2026-12-15](https://censys.com/advisory/cve-2026-142383/)).
@@ -114,0 +137,4 @@ Censys says an administrator account created before patching survives the upgrad

{+## Update — 2026-12-17T04:34:18Z+}

{+CISA added CVE-2026-142383, listed as Fortinet FortiWeb Path Traversal, to its Known … (115 words, whole in the current state above) … today on every FortiWeb on an affected build whose GUI is reachable.+}

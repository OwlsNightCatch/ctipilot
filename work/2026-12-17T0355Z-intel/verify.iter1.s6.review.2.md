# review entries/2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path.md against 2e6553b57105a0f4a10dc939fc1e11dc6e61ec95 for 2026-12-17T0355Z-intel: current state and every change whole; collapsed: sources 4/6, evidence 3/4, updates 2/3, sections 2/3 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-142383, Fortinet FortiWeb: unauthenticated GUI path-confusion administrator bypass, patch available, listed by CISA as exploited (CVSS 9.8)"
    5  headline: "FortiWeb CVE-2026-142383: pre-auth admin bypass, patched; CISA lists it as exploited, Fortinet's advisory says No"
    6  summary: >
    7    Fortinet's advisory FG-IR-26-280 (2026-12-09) describes CVE-2026-142383 (CVSS 9.8), a path-confusion flaw in the FortiWeb GUI on 8.0.2 to 8.0.5, 7.6.5 to 7.6.9, 7.4.10 to 7.4.13 and 7.2.12 that may allow a remote unauthenticated attacker to run requests as an administrator; fixed builds exist and no workaround is listed. Censys reports public proof-of-concept code on GitHub since 2026-12-10. CISA added the flaw to its Known Exploited Vulnerabilities catalogue on 2026-12-16, while Fortinet's advisory, last revised on 2026-12-14, still reads Known Exploited: No.
    8  discovered_at: "2026-12-11T05:21:52Z"
    9  updated_at: "2026-12-17T04:34:18Z"
   10  event_date: "2026-12-09"
   11  run_id: 2026-12-11T0355Z-intel
   12  priority: high
   13  immediate_action: null
   14  tags: [vulnerabilities, auth-bypass, pre-auth, zero-click, patch-available, poc-public, actively-exploited, cisa-kev]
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
   27      status: [exploited, cisa-kev, poc-public, patch-available]
   28      affected: "FortiWeb 8.0.2 through 8.0.5, 7.6.5 through 7.6.9, 7.4.10 through 7.4.13 and 7.2.12"
   29      fixed: "FortiWeb 8.0.6, 7.6.10, 7.4.14 and 7.2.13 or above"
   30  sources:
        … 4 sources record(s) unchanged since 2e6553b57105a0f4a10dc939fc1e11dc6e61ec95, lines 31-46
   47    - url: "https://www.cisa.gov/news-events/alerts/2026/12/16/cisa-adds-22-known-exploited-vulnerabilities-catalog"
   48      publisher: "CISA"
   49      date: "2026-12-16"
   50      role: corroborating
   51    - url: "https://cyber.gc.ca/en/alerts-advisories/fortinet-security-advisory-av26-1256"
   52      publisher: "Canadian Centre for Cyber Security"
   53      date: "2026-12-16"
   54      role: corroborating
   55  closed_sources: []
   56  evidence:
        … 3 evidence record(s) unchanged since 2e6553b57105a0f4a10dc939fc1e11dc6e61ec95, lines 57-65
   66    - quote: "On December 16, 2026, Cybersecurity and Infrastructure Security Agency (CISA) added CVE-2026-142383 to their Known Exploited Vulnerabilities (KEV) Catalog."
   67      publisher: "Canadian Centre for Cyber Security"
   68      source_url: "https://cyber.gc.ca/en/alerts-advisories/fortinet-security-advisory-av26-1256"
   69  verification: single-source
   70  sourcing_note: "Fortinet owns the record and the fix, and NCSC-CH and ENISA's record restate its advisory; Fortinet's exploitation field still reads No while CISA's catalogue listing of 2026-12-16, which CCCS repeats and which gives no evidence, says otherwise, so the status is disputed. The proof-of-concept report, the account-persistence advice and the report of a scanning and exploitation tool are Censys's own."
   71  confidence: high
   72  references: ["2026-10-22/k0t-fortiweb-fortigate-globalprotect-edge-device-campaign"]
   73  deep_dive: false
   74  deep_dive_category: null
   75  org_triage: null
   76  classification:
   77    reliability: A
   78    credibility: 2
   79  watchlist_hit: false
   80  actions:
   81    - "Upgrade FortiWeb 8.0.2 through 8.0.5 to 8.0.6, 7.6.5 through 7.6.9 to 7.6.10, 7.4.10 through 7.4.13 to 7.4.14 and 7.2.12 to 7.2.13 or above."
   82    - "Review administrator accounts and recent configuration changes on any FortiWeb whose GUI was reachable while it ran an affected build, because public proof-of-concept code creates an administrator without credentials and an account created before patching survives the upgrade."
   83  updates:
   84  … 2026-12-15T04:34:05Z update: Fortinet revised advisory FG-IR-26-280 on 2026-12-14 ("updated affected version"): FortiWeb 7.4.10 through 7.4.13 is now listed as affected, with the fix in 7.4.14 or above, so an appliance on 7.4.13 still needs the upgrade; ENISA's record lists the same range.
   92  … 2026-12-16T04:43:29Z update: Censys reports public proof-of-concept code for FortiWeb CVE-2026-142383 on GitHub since 2026-12-10, including a tool for scanning and exploitation at scale, and says an administrator account created before patching survives the upgrade; Censys writes that Fortinet still lists the flaw as not known to be exploited, so the dispute with NCSC-CH stays open.
  101    - at: "2026-12-17T04:34:18Z"
  102      run_id: 2026-12-17T0355Z-intel
  103      type: update
  104      summary: >
  105        CISA added FortiWeb CVE-2026-142383 to its Known Exploited Vulnerabilities catalogue on 2026-12-16,
  106        so the earlier statements that the flaw was not in KEV and that exploitation was unconfirmed no
  107        longer hold; Fortinet's advisory still reads Known Exploited: No.
  108      fields: [body, cves, evidence, headline, sources, sourcing_note, summary, tags, title]
  109  migrated_from: null
  110  ---
  111  
  112  Fortinet's advisory of 2026-12-09 (FG-IR-26-280) describes a path-confusion flaw [CWE-22] in the FortiWeb GUI that may allow a remote unauthenticated attacker to bypass authentication and execute any request as an administrator; it lists fixed builds on the 8.0, 7.6, 7.4 and 7.2 branches and names no virtual patch and no workaround ([Fortinet PSIRT, 2026-12-09](https://fortiguard.fortinet.com/psirt/FG-IR-26-280)). NCSC-CH lists the flaw as critical at CVSS 9.8 ([NCSC-CH, 2026-12-10](https://security-hub.ncsc.admin.ch/#/posts/13337)), and ENISA's EUVD record carries the same score and, as updated on 2026-12-14, the same affected ranges ([ENISA EUVD, 2026-12-09](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-152097)). Fortinet found it internally, and neither the advisory nor the NCSC-CH text describes the vulnerable path or the request format ([Fortinet PSIRT, 2026-12-09](https://fortiguard.fortinet.com/psirt/FG-IR-26-280); [NCSC-CH, 2026-12-10](https://security-hub.ncsc.admin.ch/#/posts/13337)).
  113  
  114  The sources disagree on exploitation. CISA lists the flaw in its Known Exploited Vulnerabilities catalogue as of 2026-12-16 ([CISA, 2026-12-16](https://www.cisa.gov/news-events/alerts/2026/12/16/cisa-adds-22-known-exploited-vulnerabilities-catalog)), and the NCSC-CH advisory of 2026-12-10 had given the status as "Exploited according to Fortinet, not yet in KEV catalog" ([NCSC-CH, 2026-12-10](https://security-hub.ncsc.admin.ch/#/posts/13337)), while Fortinet's advisory, last revised on 2026-12-14, still carries a "Known Exploited" field that reads No when read on 2026-12-17 ([Fortinet PSIRT, 2026-12-09](https://fortiguard.fortinet.com/psirt/FG-IR-26-280)). CISA's alert names no actor or victim, so its listing is the exploitation source.
  115  
  116  NCSC-CH points out that the affected ranges begin at the builds that fixed CVE-2025-64446, which it calls actively exploited, so an appliance that was patched for that bug and not upgraded since is exposed to this one ([NCSC-CH, 2026-12-10](https://security-hub.ncsc.admin.ch/#/posts/13337)).
  117  
  118  **Exposure:** FortiWeb on 8.0.2 through 8.0.5, 7.6.5 through 7.6.9, 7.4.10 through 7.4.13 or 7.2.12; the precondition is network access to the GUI and management interface, with no authentication or user interaction ([Fortinet PSIRT, 2026-12-09](https://fortiguard.fortinet.com/psirt/FG-IR-26-280); [NCSC-CH, 2026-12-10](https://security-hub.ncsc.admin.ch/#/posts/13337)).
  119  
  120  **Detection:** NCSC-CH advises reviewing configuration and logs after the upgrade for unexpected changes and unauthorized administrator accounts ([NCSC-CH, 2026-12-10](https://security-hub.ncsc.admin.ch/#/posts/13337)). The telemetry classes are management-interface request logs and the appliance's administrator-account and configuration-change audit; Censys says the public proof of concept reads system status and creates an administrator account through the management API without credentials, so management-API requests that reach those functions without a preceding login, and administrator-account creation, are the telemetry to read; an account created before patching survives the upgrade ([Censys, 2026-12-15](https://censys.com/advisory/cve-2026-142383/)).
  121  
  122  **Defender takeaway:** upgrade to a fixed build and, until then, take administrative access off internet-facing interfaces, which NCSC-CH names as the temporary measure while saying it does not remove the flaw ([NCSC-CH, 2026-12-10](https://security-hub.ncsc.admin.ch/#/posts/13337)). Treat any appliance whose GUI was reachable while it ran an affected build as one to audit for administrator accounts and configuration changes nobody made, because CISA lists the flaw as exploited ([CISA, 2026-12-16](https://www.cisa.gov/news-events/alerts/2026/12/16/cisa-adds-22-known-exploited-vulnerabilities-catalog)) and public proof-of-concept code creates an administrator without credentials ([Censys, 2026-12-15](https://censys.com/advisory/cve-2026-142383/)).
  123  
  124  ## Update — 2026-12-15T04:34:05Z   … unchanged since 2e6553b57105a0f4a10dc939fc1e11dc6e61ec95, 78 words, lines 124-127
  128  ## Update — 2026-12-16T04:43:29Z   … unchanged since 2e6553b57105a0f4a10dc939fc1e11dc6e61ec95, 118 words, lines 128-133
  134  ## Update — 2026-12-17T04:34:18Z
  135  
  136  CISA added CVE-2026-142383, listed as Fortinet FortiWeb Path Traversal, to its Known Exploited Vulnerabilities catalogue on 2026-12-16, on evidence of active exploitation ([CISA, 2026-12-16](https://www.cisa.gov/news-events/alerts/2026/12/16/cisa-adds-22-known-exploited-vulnerabilities-catalog)), and the Canadian Centre for Cyber Security records the listing in its FortiWeb advisory ([CCCS, 2026-12-16](https://cyber.gc.ca/en/alerts-advisories/fortinet-security-advisory-av26-1256)). Fortinet's advisory FG-IR-26-280, last revised on 2026-12-14, still carries Known Exploited: No when read on 2026-12-17 ([Fortinet PSIRT, 2026-12-09](https://fortiguard.fortinet.com/psirt/FG-IR-26-280)), so CISA's listing and Fortinet's own field disagree.

## This fire's changes, word by word (git diff -U0 --word-diff=plain 2e6553b57105a0f4a10dc939fc1e11dc6e61ec95: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -4,2 +4,2 @@ kind: vulnerability
… "CVE-2026-142383, Fortinet FortiWeb: unauthenticated GUI path-confusion administrator bypass, patch available, [-exploitation disputed-]{+listed by CISA as exploited+} (CVSS 9.8)"
headline: "FortiWeb CVE-2026-142383: pre-auth admin bypass, patched; [-Fortinet and NCSC-CH disagree on exploitation"-]{+CISA lists it as exploited, Fortinet's advisory says No"+}
@@ -7 +7 @@ summary: >
… is listed. Censys reports public proof-of-concept code on GitHub since [-2026-12-10, including a scanning and exploitation tool. Fortinet lists-]{+2026-12-10. CISA added+} the flaw[-as not known-] to [-be exploited as of 2026-12-15 (Censys),-]{+its Known Exploited Vulnerabilities catalogue on 2026-12-16,+} while [-NCSC-CH's advisory of 2026-12-10 says it is exploited according to Fortinet.-]{+Fortinet's advisory, last revised on 2026-12-14, still reads Known Exploited: No.+}
@@ -9 +9 @@ discovered_at: "2026-12-11T05:21:52Z"
updated_at: [-"2026-12-16T04:43:29Z"-]{+"2026-12-17T04:34:18Z"+}
@@ -14 +14 @@ immediate_action: null
tags: [vulnerabilities, auth-bypass, pre-auth, zero-click, patch-available, [-poc-public]-]{+poc-public, actively-exploited, cisa-kev]+}
@@ -27 +27 @@ cves:
    status: [-[poc-public,-]{+[exploited, cisa-kev, poc-public,+} patch-available]
@@ -46,0 +47,8 @@ sources:
  {+- url: "https://www.cisa.gov/news-events/alerts/2026/12/16/cisa-adds-22-known-exploited-vulnerabilities-catalog"+}
{+    publisher: "CISA"+}
{+    date: "2026-12-16"+}
{+    role: corroborating+}
{+  - url: "https://cyber.gc.ca/en/alerts-advisories/fortinet-security-advisory-av26-1256"+}
{+    publisher: "Canadian Centre for Cyber Security"+}
{+    date: "2026-12-16"+}
{+    role: corroborating+}
@@ -57,0 +66,3 @@ evidence:
  {+- quote: "On December 16, 2026, Cybersecurity and Infrastructure Security Agency (CISA) added CVE-2026-142383 to their Known Exploited Vulnerabilities (KEV) Catalog."+}
{+    publisher: "Canadian Centre for Cyber Security"+}
{+    source_url: "https://cyber.gc.ca/en/alerts-advisories/fortinet-security-advisory-av26-1256"+}
@@ -59,2 +70 @@ verification: single-source
sourcing_note: [->-]
[-  Fortinet-]{+"Fortinet+} owns the [-record, the fix-]{+record+} and the [-exploitation field;-]{+fix, and+} NCSC-CH and ENISA's record restate its [-advisory,-]{+advisory; Fortinet's exploitation field still reads No while CISA's catalogue listing of 2026-12-16, which CCCS repeats and which gives no evidence, says otherwise,+} so the[-assessor is one, and NCSC-CH attributes an exploited-] status[-to Fortinet that contradicts Fortinet's own field, so it-] is[-treated as-] disputed. The proof-of-concept report, the account-persistence advice and the report of a scanning and exploitation tool are Censys's [-own.-]{+own."+}
@@ -90,0 +101,8 @@ updates:
  {+- at: "2026-12-17T04:34:18Z"+}
{+    run_id: 2026-12-17T0355Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      CISA added FortiWeb CVE-2026-142383 to its Known Exploited Vulnerabilities catalogue on 2026-12-16,+}
{+      so the earlier statements that the flaw was not in KEV and that exploitation was unconfirmed no+}
{+      longer hold; Fortinet's advisory still reads Known Exploited: No.+}
{+    fields: [body, cves, evidence, headline, sources, sourcing_note, summary, tags, title]+}
@@ -96 +114 @@ Fortinet's advisory of 2026-12-09 (FG-IR-26-280) describes a path-confusion flaw
The[-two-] sources disagree on exploitation. [-As-]{+CISA lists the flaw in its Known Exploited Vulnerabilities catalogue as+} of [-2026-12-11, Fortinet's advisory carries a "Known Exploited" field that reads No ([Fortinet PSIRT, 2026-12-09](https://fortiguard.fortinet.com/psirt/FG-IR-26-280)), while-]{+2026-12-16 ([CISA, 2026-12-16](https://www.cisa.gov/news-events/alerts/2026/12/16/cisa-adds-22-known-exploited-vulnerabilities-catalog)), and+} the NCSC-CH advisory [-gives-]{+of 2026-12-10 had given+} the[-current-] status as "Exploited according to Fortinet, not yet in KEV catalog" ([NCSC-CH, [-2026-12-10](https://security-hub.ncsc.admin.ch/#/posts/13337)). Neither page describes an attack,-]{+2026-12-10](https://security-hub.ncsc.admin.ch/#/posts/13337)), while Fortinet's advisory, last revised on 2026-12-14, still carries a "Known Exploited" field that reads No when read on 2026-12-17 ([Fortinet PSIRT, 2026-12-09](https://fortiguard.fortinet.com/psirt/FG-IR-26-280)). CISA's alert names no actor or victim,+} so [-the flaw-]{+its listing+} is [-treated as unconfirmed exploitation, not as exploited, until Fortinet, CISA or an incident report says otherwise.-]{+the exploitation source.+}
@@ -104 +122 @@ NCSC-CH points out that the affected ranges begin at the builds that fixed CVE-2
… audit for administrator accounts and configuration changes nobody made, because {+CISA lists the flaw as exploited ([CISA, 2026-12-16](https://www.cisa.gov/news-events/alerts/2026/12/16/cisa-adds-22-known-exploited-vulnerabilities-catalog)) and+} public proof-of-concept code creates an administrator without credentials ([Censys, 2026-12-15](https://censys.com/advisory/cve-2026-142383/)).
@@ -114,0 +133,4 @@ Censys says an administrator account created before patching survives the upgrad

{+## Update — 2026-12-17T04:34:18Z+}

{+CISA added CVE-2026-142383, listed as Fortinet FortiWeb Path Traversal, to its Known … (67 words, whole in the current state above) … 2026-12-17 ([Fortinet PSIRT, 2026-12-09](https://fortiguard.fortinet.com/psirt/FG-IR-26-280)), so CISA's listing and Fortinet's own field disagree.+}

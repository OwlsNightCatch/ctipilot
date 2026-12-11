# review entries/2026-12-10/cve-2026-147577-fortinet-fortimanager-and-fortianalyzer.md against 2e9ce722997bc98ff3c6cc85d20d6146224932a7 for 2026-12-11T0355Z-intel: current state and every change whole; collapsed: sources 4/5, evidence 1/2, updates 0/1, sections 0/0 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-147577, Fortinet FortiManager and FortiAnalyzer: unauthenticated improper authentication exploited in the wild (CVSS 9.6)"
    5  headline: "FortiManager CVE-2026-147577 exploited, may allow unauthenticated code execution; fixed in 8.0.3 and 7.6.9"
    6  summary: >
    7    CVE-2026-147577 (CVSS 3.1 9.6) in the administrative interface of FortiManager and FortiAnalyzer may allow an unauthenticated attacker to run code or commands through crafted HTTP or HTTPS requests; Fortinet reports it exploited in the wild on FortiManager, and it is fixed in 8.0.3 and 7.6.9 (7.4 and 7.2 are not affected by this CVE).
    8    Update, or on FortiManager restrict the administrative interface to administrator addresses, and check the unit for the compromise indicators Fortinet lists; Fortinet published a second advisory the same day for a clusterd path traversal, CVE-2026-149137, that may allow unauthenticated code execution and is not reported exploited.
    9  discovered_at: "2026-12-10T04:46:33Z"
   10  updated_at: null
   11  event_date: "2026-12-09"
   12  run_id: 2026-12-10T0355Z-intel
   13  priority: critical
   14  immediate_action:
   15    title: "Update FortiManager and FortiAnalyzer to 8.0.3 or 7.6.9, or restrict FortiManager administrative access, then check for compromise"
   16    action: >
   17      Fortinet reports CVE-2026-147577 exploited in the wild on FortiManager: Fortinet says crafted HTTP or HTTPS requests to the administrative interface may let an attacker run code without authentication.
   18      Update units on 8.0.1 through 8.0.2 and on 7.6.8 to 8.0.3 or 7.6.9, restrict FortiManager administrative access to administrator source addresses with local-in policies in the meantime, and run Fortinet's compromise check on every FortiManager.
   19  tags: [vulnerabilities, rce, pre-auth, actively-exploited, patch-available, cisa-kev]
   20  regions: [global]
   21  sectors: [technology]
   22  entities: ["product:fortinet-fortimanager", "product:fortinet-fortianalyzer"]
   23  techniques: [T1190]
   24  affected_products: ["Fortinet FortiManager", "Fortinet FortiAnalyzer"]
   25  cves:
   26    - id: CVE-2026-147577
   27      cvss: "9.6"
   28      epss: null
   29      type: auth-bypass
   30      vector: zero-click
   31      auth: pre-auth
   32      status: [exploited, patch-available, cisa-kev]
   33      affected: "FortiManager, FortiAnalyzer and their Cloud variants 8.0.1 through 8.0.2 and 7.6.8; 7.4 and 7.2 are not affected"
   34      fixed: "8.0.3 or above; 7.6.9 or above"
   35    - id: CVE-2026-149137
   36      cvss: "9.8"
   37      epss: null
   38      type: rce
   39      vector: zero-click
   40      auth: pre-auth
   41      status: [patch-available]
   42      affected: "FortiManager and FortiAnalyzer 8.0.0 through 8.0.1, 7.6.0 through 7.6.7, 7.4.0 through 7.4.11 and 7.2.0 through 7.2.12, with Cloud-variant ranges listed on the advisory"
   43      fixed: "8.0.2 or above, 7.6.8 or above, 7.4.12 or above, 7.2.13 or above"
   44  sources:
        … 4 sources record(s) unchanged since 2e9ce722997bc98ff3c6cc85d20d6146224932a7, lines 45-60
   61    - url: "https://www.cisa.gov/news-events/alerts/2026/12/10/cisa-adds-four-known-exploited-vulnerabilities-catalog"
   62      publisher: "CISA"
   63      date: "2026-12-10"
   64      role: corroborating
   65  closed_sources: []
   66  evidence:
        … 1 evidence record(s) unchanged since 2e9ce722997bc98ff3c6cc85d20d6146224932a7, lines 67-69
   70    - quote: "CVE-2026-147577 Fortinet FortiAnalyzer and FortiManager Improper Authentication Vulnerability"
   71      publisher: "CISA"
   72      source_url: "https://www.cisa.gov/news-events/alerts/2026/12/10/cisa-adds-four-known-exploited-vulnerabilities-catalog"
   73  verification: single-source
   74  sourcing_note: >
   75    The exploitation statement comes from Fortinet, which makes it about its own product; ENISA's record also lists the flaw as exploited since 2026-12-09, and CISA added it to its catalogue on 2026-12-10 without naming its evidence. ENISA's EUVD records carry the CVE ids and scores.
   76  confidence: medium
   77  references: []
   78  deep_dive: false
   79  deep_dive_category: null
   80  org_triage: null
   81  classification:
   82    reliability: A
   83    credibility: 2
   84  watchlist_hit: false
   85  actions:
   86    - "Update every FortiManager and FortiAnalyzer on 8.0.1 through 8.0.2 or on 7.6.8 to 8.0.3 or 7.6.9 (FortiManager Cloud and FortiAnalyzer Cloud ranges are on the advisory), restricting FortiManager administrative access to administrator source addresses with local-in policies until then."
   87  updates:
   88    - at: "2026-12-11T04:47:29Z"
   89      run_id: 2026-12-11T0355Z-intel
   90      type: update
   91      internal: true
   92      summary: >
   93        CISA lists CVE-2026-147577 in its Known Exploited Vulnerabilities catalog, which the CVE status now
   94        records.
   95      fields: [cves, sources, sourcing_note, tags, evidence]
   96  migrated_from: null
   97  ---
   98  
   99  Fortinet's advisory of 2026-12-09 (FG-IR-26-290) describes an improper authentication flaw [CWE-287] in FortiManager and FortiAnalyzer that may allow an unauthenticated attacker to execute unauthorized code or commands via crafted HTTP or HTTPS requests ([Fortinet PSIRT, 2026-12-09](https://fortiguard.fortinet.com/psirt/FG-IR-26-290)). It carries CVSS 3.1 9.6 in ENISA's record of the CVE, where Fortinet is the assigner ([ENISA EUVD, 2026-12-09](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-152089)). Fortinet writes that the vulnerability was found being exploited in the wild on FortiManager and lists indicators of compromise in the advisory ([Fortinet PSIRT, 2026-12-09](https://fortiguard.fortinet.com/psirt/FG-IR-26-290)). It says nothing of FortiAnalyzer exploitation, an actor or a victim count.
  100  
  101  FortiManager and FortiAnalyzer 8.0.1 through 8.0.2 and 7.6.8 are affected, fixed in 8.0.3 and 7.6.9, with the same ranges for the Cloud variants; 7.4 and 7.2 are listed as not affected ([Fortinet PSIRT, 2026-12-09](https://fortiguard.fortinet.com/psirt/FG-IR-26-290)). For FortiManager the workaround is local-in policies that allow only the administrators' addresses, or setting trusted hosts for all administrators, where one unrestricted administrator leaves the unit accepting administrative access on every interface that has it enabled ([Fortinet PSIRT, 2026-12-09](https://fortiguard.fortinet.com/psirt/FG-IR-26-290)).
  102  
  103  Fortinet published a second advisory the same day, FG-IR-26-295, for a path traversal [CWE-22] flaw in the clusterd component that may allow an unauthenticated attacker to execute arbitrary code or commands via specially crafted packets in FortiManager, FortiAnalyzer and their Cloud variants, fixed in 8.0.2, 7.6.8, 7.4.12 and 7.2.13 ([Fortinet PSIRT, 2026-12-09](https://fortiguard.fortinet.com/psirt/FG-IR-26-295)). ENISA's record assigns it CVE-2026-149137 and CVSS 3.1 9.8 ([ENISA EUVD, 2026-12-09](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-152105)), and Fortinet's advisory does not report it exploited.
  104  
  105  **Exposure:** FortiManager and FortiAnalyzer units on 8.0.1 to 8.0.2 or 7.6.8, plus the Cloud variants on the same versions, are affected for CVE-2026-147577, and the advisory names no configuration condition; the vector is the administrative interface over HTTP or HTTPS, so any unit whose administration is reachable from outside a management network is the exposed set ([Fortinet PSIRT, 2026-12-09](https://fortiguard.fortinet.com/psirt/FG-IR-26-290)).
  106  
  107  **Detection:** the advisory lists indicators of compromise to check on FortiManager: source addresses, and a file added under the temporary directory that Fortinet says can be checked with `diagnose system filesystem list tmp` ([Fortinet PSIRT, 2026-12-09](https://fortiguard.fortinet.com/psirt/FG-IR-26-290)). Beyond that, the management-plane telemetry classes are administrative-interface web logs and configuration-change audit on the unit; Fortinet does not describe exploitation behavior, so there is nothing more specific to hunt.
  108  
  109  **Defender takeaway:** update FortiManager and FortiAnalyzer to 8.0.3 or 7.6.9 today (including units already on 8.0.2 or 7.6.8, which are still exposed to CVE-2026-147577), restrict FortiManager administrative access to named administrator addresses first where the update has to wait, and run Fortinet's compromise check on every FortiManager, because a fixed unit that was already compromised stays compromised ([Fortinet PSIRT, 2026-12-09](https://fortiguard.fortinet.com/psirt/FG-IR-26-290)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 2e9ce722997bc98ff3c6cc85d20d6146224932a7: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -19 +19 @@ immediate_action:
tags: [vulnerabilities, rce, pre-auth, actively-exploited, [-patch-available]-]{+patch-available, cisa-kev]+}
@@ -32 +32 @@ cves:
    status: [exploited, [-patch-available]-]{+patch-available, cisa-kev]+}
@@ -60,0 +61,4 @@ sources:
  {+- url: "https://www.cisa.gov/news-events/alerts/2026/12/10/cisa-adds-four-known-exploited-vulnerabilities-catalog"+}
{+    publisher: "CISA"+}
{+    date: "2026-12-10"+}
{+    role: corroborating+}
@@ -65,0 +70,3 @@ evidence:
  {+- quote: "CVE-2026-147577 Fortinet FortiAnalyzer and FortiManager Improper Authentication Vulnerability"+}
{+    publisher: "CISA"+}
{+    source_url: "https://www.cisa.gov/news-events/alerts/2026/12/10/cisa-adds-four-known-exploited-vulnerabilities-catalog"+}
@@ -68 +75 @@ sourcing_note: >
  [-Fortinet is the only source for the-]{+The+} exploitation [-statement,-]{+statement comes from Fortinet,+} which[-it-] makes {+it+} about its own [-product, and CISA's catalogue did not list-]{+product; ENISA's record also lists+} the flaw [-at the 2026-12-09 release.-]{+as exploited since 2026-12-09, and CISA added it to its catalogue on 2026-12-10 without naming its evidence.+} ENISA's EUVD records carry the CVE ids and scores.
@@ -80 +87,9 @@ actions:
updates:
  [-[]-]{+- at: "2026-12-11T04:47:29Z"+}
{+    run_id: 2026-12-11T0355Z-intel+}
{+    type: update+}
{+    internal: true+}
{+    summary: >+}
{+      CISA lists CVE-2026-147577 in its Known Exploited Vulnerabilities catalog, which the CVE status now+}
{+      records.+}
{+    fields: [cves, sources, sourcing_note, tags, evidence]+}

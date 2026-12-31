# review entries/2026-12-20/servicenow-ai-platform-cve-2026-138442-unauthenticated.md against f218f53cb69b0c1cddd97e6c03f48dd232f86e91 for 2026-12-27T1406Z-audit: current state and every change whole; collapsed: sources 5/5, evidence 3/3, updates 1/2, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-138442, ServiceNow AI Platform: an unauthenticated script-sandbox escape could give code execution on the instance (CVSS 4.0 9.3)"
    5  headline: >
    6    ServiceNow saw limited exploitation of CVE-2026-138442; hosted instances are patched, self-hosted
    7    ones need the update
    8  summary: >
    9    ServiceNow says it detected limited exploitation of CVE-2026-138442 before remediation, a script-sandbox escape in the ServiceNow AI Platform that could let an unauthenticated user execute arbitrary code on the instance (CVSS 4.0 9.3), and that it notified the customers it identified as affected. ServiceNow-hosted instances are updated, while self-hosted and partner-managed instances stay exposed until they move to the Zurich, Australia or Brazil builds its advisory KB3241765 lists (the CNA record also lists Yokohama builds below Patch 13 Hot Fix 5a as affected), with no official workaround.
   10  discovered_at: "2026-12-20T15:53:47Z"
   11  updated_at: null
   12  event_date: "2026-12-16"
   13  run_id: 2026-12-20T1406Z-audit
   14  priority: high
   15  immediate_action: null
   16  tags: [vulnerabilities, rce, pre-auth, actively-exploited, patch-available]
   17  regions: [global]
   18  sectors: [public-sector]
   19  entities: ["product:servicenow-ai-platform"]
   20  techniques: [T1190]
   21  affected_products: ["ServiceNow AI Platform"]
   22  cves:
   23    - id: CVE-2026-138442
   24      cvss: "9.3"
   25      epss: null
   26      type: rce
   27      vector: zero-click
   28      auth: pre-auth
   29      status: [exploited, patch-available, cisa-kev]
   30      affected: "ServiceNow AI Platform Zurich, Australia and Brazil releases below the builds KB3241765 lists (the CCB also gives Zurich Patch 10 Hot Fix 4b, Australia Patch 5 and Brazil Patch 1 as fixed), and Yokohama below Patch 13 Hot Fix 5a per the CNA record"
   31      fixed: "the fixed build for each Zurich, Australia and Brazil patch family in ServiceNow's table in KB3241765"
   32    - id: CVE-2026-129922
   33      cvss: "8.7"
   34      epss: null
   35      type: xss
   36      vector: user-interaction
   37      auth: pre-auth
   38      status: [patch-available]
   39      affected: "same releases as CVE-2026-138442"
   40      fixed: "same builds as CVE-2026-138442"
   41    - id: CVE-2026-133518
   42      cvss: "6.9"
   43      epss: null
   44      type: auth-bypass
   45      vector: zero-click
   46      auth: pre-auth
   47      status: [patch-available]
   48      affected: "same releases as CVE-2026-138442"
   49      fixed: "same builds as CVE-2026-138442"
   50  sources:
        … 5 sources record(s) unchanged since f218f53cb69b0c1cddd97e6c03f48dd232f86e91, lines 51-70
   71  closed_sources: []
   72  evidence:
        … 3 evidence record(s) unchanged since f218f53cb69b0c1cddd97e6c03f48dd232f86e91, lines 73-81
   82  verification: single-source
   83  sourcing_note: >
   84    Every source traces to ServiceNow's advisory KB3241765, which the EUVD record (ServiceNow's CNA text), CCB and BSI carry; CCB and BSI corroborate the flaw and its severity, not the exploitation. Exploitation is ServiceNow's own statement, without a start date, a count of affected instances or whether they were hosted or self-hosted; CISA added the flaw to its Known Exploited Vulnerabilities catalogue on 2026-12-22.
   85  confidence: high
   86  references: []
   87  deep_dive: false
   88  deep_dive_category: null
   89  org_triage: null
   90  classification:
   91    reliability: A
   92    credibility: 2
   93  watchlist_hit: false
   94  actions:
   95    - "Compare the full build of every self-hosted and partner-managed ServiceNow instance with the builds KB3241765 lists and update any instance below them now, because ServiceNow says it detected limited exploitation of CVE-2026-138442 prior to remediation and no official workaround exists."
   96    - "Ask the ServiceNow account team whether the organization was among the customers ServiceNow notified as affected, because ServiceNow notified them directly and its advisory publishes no indicators."
   97  updates:
   98  … 2026-12-23T04:21:04Z update internal: CISA lists CVE-2026-138442 in its Known Exploited Vulnerabilities catalog, which the CVE status now records.
  106    - at: "2026-12-31T07:44:21Z"
  107      run_id: 2026-12-27T1406Z-audit
  108      type: improvement
  109      summary: >
  110        The CCB gives three fixed builds that ServiceNow's own table does not list: Zurich Patch 10 Hot Fix
  111        4b, Australia Patch 5 and Brazil Patch 1.
  112      fields: [body, cves]
  113  migrated_from: null
  114  ---
  115  
  116  ServiceNow's advisory KB3241765, published on 2026-12-16 for three CVEs it issued on 2026-12-17, says it remediated a sandbox escape in the ServiceNow AI Platform, CVE-2026-138442, that could enable an unauthenticated user to bypass script sandbox restrictions and execute arbitrary code on the affected instance ([ServiceNow, 2026-12-16](https://support.servicenow.com/kb?id=kb_article_view&sysparm_article=KB3241765)). ServiceNow detected limited exploitation related to CVE-2026-138442 prior to remediation and notified the customers it identified as affected directly; it did not identify malicious exploitation of the two other flaws of the batch, CVE-2026-129922, a cross-site scripting flaw that could let an unauthenticated user, in certain circumstances, cause script to run in the browser of another user who visits an affected page, and CVE-2026-133518, an improper access control that could let an unauthenticated user create, modify or delete instance data in certain circumstances ([ServiceNow, 2026-12-16](https://support.servicenow.com/kb?id=kb_article_view&sysparm_article=KB3241765)). The CNA record scores CVE-2026-138442 CVSS 4.0 9.3, reachable over the network with no privileges and no user interaction ([ENISA EUVD, 2026-12-17](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-160281)), and the Centre for Cybersecurity Belgium classes it as unsafe reflection, where externally controlled input selects the classes or code that run ([CCB, 2026-12-18](https://ccb.belgium.be/advisories/warning-critical-sandbox-escape-and-multiple-vulnerabilities-servicenow-ai-platform)).
  117  
  118  Customers in ServiceNow's November patching program received the update; the advisory names Zurich Patch 12a W48 and Australia Patch 5b W48 and tabulates the Zurich, Australia and Brazil builds from W46 onward that carry the fixes for all three flaws, and it recommends that self-hosted customers promptly apply the updates or upgrade to a patched release ([ServiceNow, 2026-12-16](https://support.servicenow.com/kb?id=kb_article_view&sysparm_article=KB3241765)). CCB says ServiceNow has deployed updates to ServiceNow-hosted instances, while self-hosted deployments and partner-managed instances remain exposed until manually updated and no official workaround has been provided ([CCB, 2026-12-18](https://ccb.belgium.be/advisories/warning-critical-sandbox-escape-and-multiple-vulnerabilities-servicenow-ai-platform)); Germany's BSI rates the batch critical ([BSI CERT-Bund, 2026-12-17](https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5413)).
  119  
  120  **Exposure:** a self-hosted or partner-managed ServiceNow AI Platform instance on a Zurich, Australia or Brazil build below those KB3241765 lists, or on a Yokohama build below Patch 13 Hot Fix 5a, which the CNA record lists as affected ([ENISA EUVD, 2026-12-17](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-160281)); an instance on a listed build already has the remediations ([ServiceNow, 2026-12-16](https://support.servicenow.com/kb?id=kb_article_view&sysparm_article=KB3241765)), the affected ranges also end before Zurich Patch 10 Hot Fix 4b, Australia Patch 5 and Brazil Patch 1, and ServiceNow-hosted instances have been updated ([CCB, 2026-12-18](https://ccb.belgium.be/advisories/warning-critical-sandbox-escape-and-multiple-vulnerabilities-servicenow-ai-platform)).
  121  
  122  **Detection:** no source publishes the exploitation path or indicators, so the telemetry classes follow from the flaw class: on the instance and its application nodes, server-side script execution that no administrator, integration or scheduled job started, new privileged accounts or role grants, new scheduled jobs and outbound connections from the application nodes, reviewed for the period before the instance received the fix. CCB notes that patching does not remediate a historic compromise ([CCB, 2026-12-18](https://ccb.belgium.be/advisories/warning-critical-sandbox-escape-and-multiple-vulnerabilities-servicenow-ai-platform)).
  123  
  124  **Defender takeaway:** update self-hosted and partner-managed instances out of cycle, since ServiceNow detected limited exploitation prior to remediation, and for a ServiceNow-hosted instance find out whether the organization received ServiceNow's notice to affected customers ([ServiceNow, 2026-12-16](https://support.servicenow.com/kb?id=kb_article_view&sysparm_article=KB3241765)).
  125  
  126  ## Improvement — 2026-12-31T07:44:21Z
  127  
  128  The CCB gives three fixed builds that ServiceNow's own table does not list: Zurich Patch 10 Hot Fix 4b, Australia Patch 5 and Brazil Patch 1 ([CCB, 2026-12-18](https://ccb.belgium.be/advisories/warning-critical-sandbox-escape-and-multiple-vulnerabilities-servicenow-ai-platform)). An instance on one of them is not exposed, although it is older than the first build in KB3241765.

## This fire's changes, word by word (git diff -U0 --word-diff=plain f218f53cb69b0c1cddd97e6c03f48dd232f86e91: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -30 +30 @@ cves:
… Platform Zurich, Australia and Brazil releases below the builds KB3241765 [-lists,-]{+lists (the CCB also gives Zurich Patch 10 Hot Fix 4b, Australia Patch 5 and Brazil Patch 1 as fixed),+} and Yokohama below Patch 13 Hot Fix 5a per the …
@@ -105,0 +106,7 @@ updates:
  {+- at: "2026-12-31T07:44:21Z"+}
{+    run_id: 2026-12-27T1406Z-audit+}
{+    type: improvement+}
{+    summary: >+}
{+      The CCB gives three fixed builds that ServiceNow's own table does not list: Zurich Patch 10 Hot Fix+}
{+      4b, Australia Patch 5 and Brazil Patch 1.+}
{+    fields: [body, cves]+}
@@ -113 +120 @@ Customers in ServiceNow's November patching program received the update; the adv
… on a listed build already has the remediations ([ServiceNow, 2026-12-16](https://support.servicenow.com/kb?id=kb_article_view&sysparm_article=KB3241765)), {+the affected ranges also end before Zurich Patch 10 Hot Fix 4b, Australia Patch 5 and Brazil Patch 1,+} and ServiceNow-hosted instances have been updated ([CCB, 2026-12-18](https://ccb.belgium.be/advisories/warning-critical-sandbox-escape-and-multiple-vulnerabilities-servicenow-ai-platform)).
@@ -117,0 +125,4 @@ Customers in ServiceNow's November patching program received the update; the adv

{+## Improvement — 2026-12-31T07:44:21Z+}

{+The CCB gives three fixed builds that ServiceNow's own table does not … (47 words, whole in the current state above) … not exposed, although it is older than the first build in KB3241765.+}

# review entries/2026-12-20/servicenow-ai-platform-cve-2026-138442-unauthenticated.md against adcdeb6cef262eae102234c20298d2624c0c14fc for 2026-12-23T0355Z-intel: current state and every change whole; collapsed: sources 4/5, evidence 2/3, updates 0/1, sections 0/0 (Read the file at those lines for any of them)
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
   30      affected: "ServiceNow AI Platform Zurich, Australia and Brazil releases below the builds KB3241765 lists, and Yokohama below Patch 13 Hot Fix 5a per the CNA record"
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
        … 4 sources record(s) unchanged since adcdeb6cef262eae102234c20298d2624c0c14fc, lines 51-66
   67    - url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
   68      publisher: "CISA Known Exploited Vulnerabilities catalogue"
   69      date: "2026-12-22"
   70      role: corroborating
   71  closed_sources: []
   72  evidence:
        … 2 evidence record(s) unchanged since adcdeb6cef262eae102234c20298d2624c0c14fc, lines 73-78
   79    - quote: "ServiceNow AI Platform Unsafe Reflection Vulnerability"
   80      publisher: "CISA Known Exploited Vulnerabilities catalogue"
   81      source_url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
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
   98    - at: "2026-12-23T04:21:04Z"
   99      run_id: 2026-12-23T0355Z-intel
  100      type: update
  101      internal: true
  102      summary: >
  103        CISA lists CVE-2026-138442 in its Known Exploited Vulnerabilities catalog, which the CVE status now
  104        records.
  105      fields: [cves, evidence, sources, sourcing_note]
  106  migrated_from: null
  107  ---
  108  
  109  ServiceNow's advisory KB3241765, published on 2026-12-16 for three CVEs it issued on 2026-12-17, says it remediated a sandbox escape in the ServiceNow AI Platform, CVE-2026-138442, that could enable an unauthenticated user to bypass script sandbox restrictions and execute arbitrary code on the affected instance ([ServiceNow, 2026-12-16](https://support.servicenow.com/kb?id=kb_article_view&sysparm_article=KB3241765)). ServiceNow detected limited exploitation related to CVE-2026-138442 prior to remediation and notified the customers it identified as affected directly; it did not identify malicious exploitation of the two other flaws of the batch, CVE-2026-129922, a cross-site scripting flaw that could let an unauthenticated user, in certain circumstances, cause script to run in the browser of another user who visits an affected page, and CVE-2026-133518, an improper access control that could let an unauthenticated user create, modify or delete instance data in certain circumstances ([ServiceNow, 2026-12-16](https://support.servicenow.com/kb?id=kb_article_view&sysparm_article=KB3241765)). The CNA record scores CVE-2026-138442 CVSS 4.0 9.3, reachable over the network with no privileges and no user interaction ([ENISA EUVD, 2026-12-17](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-160281)), and the Centre for Cybersecurity Belgium classes it as unsafe reflection, where externally controlled input selects the classes or code that run ([CCB, 2026-12-18](https://ccb.belgium.be/advisories/warning-critical-sandbox-escape-and-multiple-vulnerabilities-servicenow-ai-platform)).
  110  
  111  Customers in ServiceNow's November patching program received the update; the advisory names Zurich Patch 12a W48 and Australia Patch 5b W48 and tabulates the Zurich, Australia and Brazil builds from W46 onward that carry the fixes for all three flaws, and it recommends that self-hosted customers promptly apply the updates or upgrade to a patched release ([ServiceNow, 2026-12-16](https://support.servicenow.com/kb?id=kb_article_view&sysparm_article=KB3241765)). CCB says ServiceNow has deployed updates to ServiceNow-hosted instances, while self-hosted deployments and partner-managed instances remain exposed until manually updated and no official workaround has been provided ([CCB, 2026-12-18](https://ccb.belgium.be/advisories/warning-critical-sandbox-escape-and-multiple-vulnerabilities-servicenow-ai-platform)); Germany's BSI rates the batch critical ([BSI CERT-Bund, 2026-12-17](https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5413)).
  112  
  113  **Exposure:** a self-hosted or partner-managed ServiceNow AI Platform instance on a Zurich, Australia or Brazil build below those KB3241765 lists, or on a Yokohama build below Patch 13 Hot Fix 5a, which the CNA record lists as affected ([ENISA EUVD, 2026-12-17](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-160281)); an instance on a listed build already has the remediations ([ServiceNow, 2026-12-16](https://support.servicenow.com/kb?id=kb_article_view&sysparm_article=KB3241765)), and ServiceNow-hosted instances have been updated ([CCB, 2026-12-18](https://ccb.belgium.be/advisories/warning-critical-sandbox-escape-and-multiple-vulnerabilities-servicenow-ai-platform)).
  114  
  115  **Detection:** no source publishes the exploitation path or indicators, so the telemetry classes follow from the flaw class: on the instance and its application nodes, server-side script execution that no administrator, integration or scheduled job started, new privileged accounts or role grants, new scheduled jobs and outbound connections from the application nodes, reviewed for the period before the instance received the fix. CCB notes that patching does not remediate a historic compromise ([CCB, 2026-12-18](https://ccb.belgium.be/advisories/warning-critical-sandbox-escape-and-multiple-vulnerabilities-servicenow-ai-platform)).
  116  
  117  **Defender takeaway:** update self-hosted and partner-managed instances out of cycle, since ServiceNow detected limited exploitation prior to remediation, and for a ServiceNow-hosted instance find out whether the organization received ServiceNow's notice to affected customers ([ServiceNow, 2026-12-16](https://support.servicenow.com/kb?id=kb_article_view&sysparm_article=KB3241765)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain adcdeb6cef262eae102234c20298d2624c0c14fc: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -29 +29 @@ cves:
    status: [exploited, [-patch-available]-]{+patch-available, cisa-kev]+}
@@ -31 +31 @@ cves:
    fixed: [-"Zurich Patch 12a W48,-]{+"the fixed build for each Zurich,+} Australia[-Patch 5b W48; Zurich Patch 12, 12m, 12a or 13 W46-] and[-later, Australia Patch 5a, 5b, 6, 6m, 7 or 8 W46 and later, Patch 5c or Patch 9,-] Brazil [-Patch 2 W46 and later or Patch 2m"-]{+patch family in ServiceNow's table in KB3241765"+}
@@ -66,0 +67,4 @@ sources:
  {+- url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"+}
{+    publisher: "CISA Known Exploited Vulnerabilities catalogue"+}
{+    date: "2026-12-22"+}
{+    role: corroborating+}
@@ -74,0 +79,3 @@ evidence:
  {+- quote: "ServiceNow AI Platform Unsafe Reflection Vulnerability"+}
{+    publisher: "CISA Known Exploited Vulnerabilities catalogue"+}
{+    source_url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"+}
@@ -77,5 +84 @@ sourcing_note: >
… count of affected instances or whether they were hosted or [-self-hosted, and CISA's catalogue release of 2026-12-18 does not list-]{+self-hosted; CISA added+} the [-flaw.-]{+flaw to its Known Exploited Vulnerabilities catalogue on 2026-12-22.+}
@@ -94 +97,9 @@ actions:
updates:
  [-[]-]{+- at: "2026-12-23T04:21:04Z"+}
{+    run_id: 2026-12-23T0355Z-intel+}
{+    type: update+}
{+    internal: true+}
{+    summary: >+}
{+      CISA lists CVE-2026-138442 in its Known Exploited Vulnerabilities catalog, which the CVE status now+}
{+      records.+}
{+    fields: [cves, evidence, sources, sourcing_note]+}

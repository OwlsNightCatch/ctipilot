# review entries/2026-12-17/cve-2026-151754-barracuda-email-security-gateway.md against a34395d0dccc3a5acd60aab2b8928286e7ff39fe for 2026-12-18T0355Z-intel: current state and every change whole; collapsed: sources 2/3, evidence 2/3, updates 0/1, sections 0/0 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-151754, Barracuda Email Security Gateway: unauthenticated command injection through a mail log web endpoint, exploited (CVSS 9.2)"
    5  headline: "Barracuda ESG CVE-2026-151754 exploited: patch deploys automatically where enabled, a patch does not evict"
    6  summary: >
    7    Barracuda says CVE-2026-151754, an unauthenticated command injection in the Email Security Gateway web interface scored CVSS 4.0 9.2, is exploited on a limited number of appliances, with root access, persistent files and removed log entries in the activity it investigated. Patch BNSF-40690 has been deployed automatically to appliances with automatic patching enabled and firmware 9.1.x or earlier must move to 9.4.0.033; the patch does not remove files or configuration changes an attacker may already have made, and the November pair of ESG flaws is a separate issue.
    8  discovered_at: "2026-12-17T04:27:30Z"
    9  updated_at: null
   10  event_date: "2026-12-16"
   11  run_id: 2026-12-17T0355Z-intel
   12  priority: critical
   13  immediate_action:
   14    title: "Confirm the Barracuda ESG patch and review each appliance"
   15    action: >
   16      Barracuda says CVE-2026-151754, an unauthenticated command injection in the Email Security Gateway web interface (CVSS 4.0 9.2), is exploited on a limited number of appliances, with root access and removed log entries in the activity it investigated. Confirm patch BNSF-40690, or firmware 9.4.0.033 on 9.1.x and earlier, on every ESG today and restrict its web interface to trusted networks, then review each appliance that was reachable before the patch for unexpected files, unexpected scheduled tasks and unexplained log gaps, because the patch does not remove files or configuration changes an attacker may already have made.
   17  tags: [vulnerabilities, rce, pre-auth, actively-exploited, patch-available, cisa-kev]
   18  regions: [global]
   19  sectors: [public-sector]
   20  entities: ["product:barracuda-email-security-gateway"]
   21  techniques: [T1190, T1070]
   22  affected_products: ["Barracuda Email Security Gateway"]
   23  cves:
   24    - id: CVE-2026-151754
   25      cvss: "9.2"
   26      epss: null
   27      type: rce
   28      vector: zero-click
   29      auth: pre-auth
   30      status: [exploited, patch-available, cisa-kev]
   31      affected: "ESG firmware 9.4.x, 9.3.x, 9.2.x and 9.1.x and earlier, per Barracuda's affected-products table"
   32      fixed: "Patch BNSF-40690 on 9.4.x, 9.3.x and 9.2.x; no patch for 9.1.x and earlier, which must upgrade to firmware 9.4.0.033"
   33  sources:
        … 2 sources record(s) unchanged since a34395d0dccc3a5acd60aab2b8928286e7ff39fe, lines 34-41
   42    - url: "https://www.cisa.gov/news-events/alerts/2026/12/17/cisa-adds-three-known-exploited-vulnerabilities-catalog"
   43      publisher: "CISA (alert: CISA Adds Three Known Exploited Vulnerabilities to Catalog)"
   44      date: "2026-12-17"
   45      role: corroborating
   46  closed_sources: []
   47  evidence:
        … 2 evidence record(s) unchanged since a34395d0dccc3a5acd60aab2b8928286e7ff39fe, lines 48-53
   54    - quote: "Barracuda Email Security Gateway OS Command Injection Vulnerability"
   55      publisher: "CISA (alert: CISA Adds Three Known Exploited Vulnerabilities to Catalog)"
   56      source_url: "https://www.cisa.gov/news-events/alerts/2026/12/17/cisa-adds-three-known-exploited-vulnerabilities-catalog"
   57  verification: multi-source
   58  sourcing_note: >
   59    Exploitation is stated by Barracuda for its own product; Mandiant's disclosure describes the flaw but reports no exploitation. The 9.2 score is Mandiant's CVSS 4.0 rating and the one Barracuda's advisory lists.
   60  confidence: high
   61  references: ["2026-11-04/cve-2026-116606-barracuda-esg-auth-bypass-root-rce"]
   62  deep_dive: false
   63  deep_dive_category: null
   64  org_triage: null
   65  classification:
   66    reliability: A
   67    credibility: 2
   68  watchlist_hit: false
   69  actions:
   70    - "On every Barracuda ESG, confirm patch BNSF-40690 is applied and firmware is at least 9.4.0.033 where it ran 9.1.x or earlier, and, where automatic patching was turned off, turn it back on as Barracuda recommends."
   71    - "On every ESG whose web interface was reachable before the patch, look for unexpected files, unexpected scheduled tasks and unexplained gaps in the appliance logs and contact Barracuda Support on any hit, because the patch does not remove files or configuration changes an attacker may already have made."
   72  updates:
   73    - at: "2026-12-18T04:46:59Z"
   74      run_id: 2026-12-18T0355Z-intel
   75      type: update
   76      internal: true
   77      summary: >
   78        CISA lists CVE-2026-151754 in its Known Exploited Vulnerabilities catalog, which the CVE status now
   79        records.
   80      fields: [cves, evidence, sources, tags]
   81  migrated_from: null
   82  ---
   83  
   84  Barracuda's advisory of 2026-12-16 describes CVE-2026-151754: a component of the Email Security Gateway (ESG) web interface does not enforce authentication and handles data from the appliance's own log files without proper safeguards, so an attacker who can reach the interface places crafted content in those logs and then triggers the component, which executes arbitrary commands ([Barracuda, 2026-12-16](https://trust.barracuda.com/security/cve-2026-151754)). Barracuda says it identified exploitation activity affecting a limited number of ESG appliances and that, in the activity it investigated, the attacker obtained root access, installed persistent malicious files and removed log entries ([Barracuda, 2026-12-16](https://trust.barracuda.com/security/cve-2026-151754)). Mandiant's disclosure places the flaw in a mail log-related web endpoint of builds before 9.4.0.033, where crafted mail metadata recorded in a log the endpoint processes leads to command execution with the privileges of the web service ([Mandiant, 2026-12-16](https://github.com/mandiant/Vulnerability-Disclosures/blob/master/2026/MNDT-2026-0059.md)). The flaw is separate from the two ESG flaws covered by Barracuda's advisory of 2 November 2026, and the patches for those do not remediate it ([Barracuda, 2026-12-16](https://trust.barracuda.com/security/cve-2026-151754)).
   85  
   86  Barracuda says patch BNSF-40690 has been deployed automatically to appliances that have automatic patching enabled and should be applied manually as soon as possible where it has not, and that firmware 9.1.x or earlier must be upgraded to 9.4.0.033 ([Barracuda, 2026-12-16](https://trust.barracuda.com/security/cve-2026-151754)).
   87  
   88  **Exposure:** an ESG whose web interface is reachable and that has not received patch BNSF-40690; Barracuda says exploitation needs network access to the web interface and that an interface not reachable from the internet is less exposed, and it recommends restricting the interface to trusted networks ([Barracuda, 2026-12-16](https://trust.barracuda.com/security/cve-2026-151754)). The appliance shows the latest firmware version available, and Barracuda recommends that a customer who turned automatic patching off set appliances to receive patches automatically and asks every customer to confirm that BNSF-40690 has been applied ([Barracuda, 2026-12-16](https://trust.barracuda.com/security/cve-2026-151754)).
   89  
   90  **Detection:** telemetry classes are the mail log records, where Mandiant says crafted mail metadata must be recorded for the endpoint to process it ([Mandiant, 2026-12-16](https://github.com/mandiant/Vulnerability-Disclosures/blob/master/2026/MNDT-2026-0059.md)), and the file and scheduled-task state on the appliance; Barracuda tells customers who observe unexpected files, unexpected scheduled tasks or unexplained gaps in the appliance logs to contact Barracuda Support, and says it contacts customers whose appliances show signs of compromise ([Barracuda, 2026-12-16](https://trust.barracuda.com/security/cve-2026-151754)). Because the attacker removed log entries in the activity Barracuda investigated, the appliance's own logs alone may not show the intrusion, and the patch does not remove files or configuration changes an attacker may already have made ([Barracuda, 2026-12-16](https://trust.barracuda.com/security/cve-2026-151754)).
   91  
   92  **Defender takeaway:** treat the patch state of every ESG as unverified until you have confirmed BNSF-40690 or firmware 9.4.0.033 on it, take the web interface off any untrusted network, and run the compromise review on appliances that were reachable before the patch, because patching ends the exposure but does not remove files or configuration changes an attacker may already have made.

## This fire's changes, word by word (git diff -U0 --word-diff=plain a34395d0dccc3a5acd60aab2b8928286e7ff39fe: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -17 +17 @@ immediate_action:
tags: [vulnerabilities, rce, pre-auth, actively-exploited, [-patch-available]-]{+patch-available, cisa-kev]+}
@@ -30 +30 @@ cves:
    status: [exploited, [-patch-available]-]{+patch-available, cisa-kev]+}
@@ -41,0 +42,4 @@ sources:
  {+- url: "https://www.cisa.gov/news-events/alerts/2026/12/17/cisa-adds-three-known-exploited-vulnerabilities-catalog"+}
{+    publisher: "CISA (alert: CISA Adds Three Known Exploited Vulnerabilities to Catalog)"+}
{+    date: "2026-12-17"+}
{+    role: corroborating+}
@@ -49,0 +54,3 @@ evidence:
  {+- quote: "Barracuda Email Security Gateway OS Command Injection Vulnerability"+}
{+    publisher: "CISA (alert: CISA Adds Three Known Exploited Vulnerabilities to Catalog)"+}
{+    source_url: "https://www.cisa.gov/news-events/alerts/2026/12/17/cisa-adds-three-known-exploited-vulnerabilities-catalog"+}
@@ -65 +72,9 @@ actions:
updates:
  [-[]-]{+- at: "2026-12-18T04:46:59Z"+}
{+    run_id: 2026-12-18T0355Z-intel+}
{+    type: update+}
{+    internal: true+}
{+    summary: >+}
{+      CISA lists CVE-2026-151754 in its Known Exploited Vulnerabilities catalog, which the CVE status now+}
{+      records.+}
{+    fields: [cves, evidence, sources, tags]+}

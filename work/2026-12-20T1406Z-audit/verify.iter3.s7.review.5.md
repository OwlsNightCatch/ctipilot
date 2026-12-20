# review entries/2026-12-17/cve-2026-151754-barracuda-email-security-gateway.md against ccc202add47dabdf239dd37ccb8f46ecef5bba49 for 2026-12-20T1406Z-audit: current state and every change whole; collapsed: sources 3/3, evidence 3/3, updates 1/2, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-151754, Barracuda Email Security Gateway: unauthenticated command injection through a mail log web endpoint, exploited (CVSS 9.2)"
    5  headline: "Barracuda ESG CVE-2026-151754 exploited: patch deployed automatically, confirm it; patching does not evict"
    6  summary: >
    7    Barracuda says CVE-2026-151754, an unauthenticated command injection in the Email Security Gateway web interface scored CVSS 4.0 9.2, is exploited on a limited number of appliances, with root access, persistent files and removed log entries in the activity it investigated. Patch BNSF-40690 has been deployed automatically to ESG appliances, customers are asked to confirm it, and firmware 9.1.x or earlier must move to 9.4.0.033; the patch does not remove files or configuration changes an attacker may already have made, and the November pair of ESG flaws is a separate issue.
    8  discovered_at: "2026-12-17T04:27:30Z"
    9  updated_at: "2026-12-20T15:50:14Z"
   10  event_date: "2026-12-16"
   11  run_id: 2026-12-17T0355Z-intel
   12  priority: critical
   13  immediate_action:
   14    title: "Confirm the Barracuda ESG patch and review each appliance"
   15    action: >
   16      Barracuda says CVE-2026-151754, an unauthenticated command injection in the Email Security Gateway web interface (CVSS 4.0 9.2), is exploited on a limited number of appliances, with root access and removed log entries in the activity it investigated. Confirm patch BNSF-40690, or firmware 9.4.0.033 on 9.1.x and earlier, on every ESG today and restrict its web interface to trusted networks, then review each appliance that was reachable before the patch for files and configuration changes nobody made and for gaps in its logs, because the patch does not remove files or configuration changes an attacker may already have made.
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
        … 3 sources record(s) unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, lines 34-45
   46  closed_sources: []
   47  evidence:
        … 3 evidence record(s) unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, lines 48-56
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
   70    - "On every Barracuda ESG, confirm patch BNSF-40690 is applied and firmware is at least 9.4.0.033 where it ran 9.1.x or earlier, and apply the patch manually where it is missing, as Barracuda asks."
   71    - "On every ESG whose web interface was reachable before the patch, look for files and configuration changes nobody made and for gaps in the appliance logs, and contact Barracuda Support for a compromise review on any hit, because the patch does not remove files or configuration changes an attacker may already have made."
   72  updates:
   73  … 2026-12-18T04:46:59Z update internal: CISA lists CVE-2026-151754 in its Known Exploited Vulnerabilities catalog, which the CVE status now records.
   81    - at: "2026-12-20T15:50:14Z"
   82      run_id: 2026-12-20T1406Z-audit
   83      type: update
   84      summary: >
   85        Barracuda revised its advisory on 2026-12-18 and added indicators of compromise; it says patch
   86        BNSF-40690 has been deployed automatically to ESG appliances, asks every customer to confirm it, and
   87        no longer mentions an automatic-patching setting or scheduled tasks.
   88      fields: [actions, body, headline, immediate_action, summary]
   89  migrated_from: null
   90  ---
   91  
   92  Barracuda's advisory of 2026-12-16 describes CVE-2026-151754: a component of the Email Security Gateway (ESG) web interface does not enforce authentication and handles data from the appliance's own log files without proper safeguards, so an attacker who can reach the interface places crafted content in those logs and then triggers the component, which executes arbitrary commands ([Barracuda, 2026-12-16](https://trust.barracuda.com/security/cve-2026-151754)). Barracuda says it identified exploitation activity affecting a limited number of ESG appliances and that, in the activity it investigated, the attacker obtained root access, installed persistent malicious files and removed log entries ([Barracuda, 2026-12-16](https://trust.barracuda.com/security/cve-2026-151754)). Mandiant's disclosure places the flaw in a mail log-related web endpoint of builds before 9.4.0.033, where crafted mail metadata recorded in a log the endpoint processes leads to command execution with the privileges of the web service ([Mandiant, 2026-12-16](https://github.com/mandiant/Vulnerability-Disclosures/blob/master/2026/MNDT-2026-0059.md)). The flaw is separate from the two ESG flaws covered by Barracuda's advisory of 2 November 2026, and the patches for those do not remediate it ([Barracuda, 2026-12-16](https://trust.barracuda.com/security/cve-2026-151754)).
   93  
   94  Barracuda's advisory, as updated on 2026-12-18, says patch BNSF-40690 has been deployed automatically to ESG appliances, asks customers to confirm that it has been applied and to apply it manually as soon as possible where it has not, and that firmware 9.1.x or earlier must be upgraded to 9.4.0.033 ([Barracuda, 2026-12-16](https://trust.barracuda.com/security/cve-2026-151754)).
   95  
   96  **Exposure:** an ESG whose web interface is reachable and that has not received patch BNSF-40690; Barracuda says exploitation needs network access to the web interface and that an interface not reachable from the internet is less exposed, and it recommends restricting the interface to trusted networks ([Barracuda, 2026-12-16](https://trust.barracuda.com/security/cve-2026-151754)). The appliance shows the latest firmware version available, and Barracuda asks every customer to confirm that BNSF-40690 has been applied ([Barracuda, 2026-12-16](https://trust.barracuda.com/security/cve-2026-151754)).
   97  
   98  **Detection:** telemetry classes are the mail log records, where Mandiant says crafted mail metadata must be recorded for the endpoint to process it ([Mandiant, 2026-12-16](https://github.com/mandiant/Vulnerability-Disclosures/blob/master/2026/MNDT-2026-0059.md)), and the file state on the appliance; Barracuda says it is contacting customers whose appliances show signs of compromise and that customers who need help reviewing an appliance for signs of compromise should contact Barracuda Support ([Barracuda, 2026-12-16](https://trust.barracuda.com/security/cve-2026-151754)). Web-interface access and perimeter logs can be checked against the indicators of compromise Barracuda added to the advisory on 2026-12-18 ([Barracuda, 2026-12-16](https://trust.barracuda.com/security/cve-2026-151754)). Because the attacker removed log entries in the activity Barracuda investigated, the appliance's own logs alone may not show the intrusion, and the patch does not remove files or configuration changes an attacker may already have made ([Barracuda, 2026-12-16](https://trust.barracuda.com/security/cve-2026-151754)).
   99  
  100  **Defender takeaway:** treat the patch state of every ESG as unverified until you have confirmed BNSF-40690 or firmware 9.4.0.033 on it, take the web interface off any untrusted network, and run the compromise review on appliances that were reachable before the patch, because patching ends the exposure but does not remove files or configuration changes an attacker may already have made.
  101  
  102  ## Update — 2026-12-20T15:50:14Z
  103  
  104  Barracuda updated its advisory on 2026-12-18 to add indicators of compromise. It now says patch BNSF-40690 has been deployed automatically to ESG appliances, asks every customer to confirm that it has been applied and to apply it manually where it has not, and tells customers who need help reviewing an appliance for signs of compromise to contact Barracuda Support; it no longer mentions an automatic-patching setting or scheduled tasks ([Barracuda, 2026-12-16](https://trust.barracuda.com/security/cve-2026-151754)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain ccc202add47dabdf239dd37ccb8f46ecef5bba49: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -5 +5 @@ title: "CVE-2026-151754, Barracuda Email Security Gateway: unauthenticated comma
headline: "Barracuda ESG CVE-2026-151754 exploited: patch [-deploys automatically where enabled, a patch-]{+deployed automatically, confirm it; patching+} does not evict"
@@ -7 +7 @@ summary: >
… activity it investigated. Patch BNSF-40690 has been deployed automatically to [-appliances with automatic patching enabled-]{+ESG appliances, customers are asked to confirm it,+} and firmware 9.1.x or earlier must move to 9.4.0.033; the …
@@ -9 +9 @@ discovered_at: "2026-12-17T04:27:30Z"
updated_at: [-null-]{+"2026-12-20T15:50:14Z"+}
@@ -16 +16 @@ immediate_action:
… review each appliance that was reachable before the patch for [-unexpected files, unexpected scheduled tasks-]{+files+} and [-unexplained log gaps,-]{+configuration changes nobody made and for gaps in its logs,+} because the patch does not remove files or configuration changes …
@@ -70,2 +70,2 @@ actions:
… is at least 9.4.0.033 where it ran 9.1.x or earlier, [-and,-]{+and apply the patch manually+} where[-automatic patching was turned off, turn-] it [-back on-]{+is missing,+} as Barracuda [-recommends."-]{+asks."+}
… whose web interface was reachable before the patch, look for [-unexpected files, unexpected scheduled tasks-]{+files and configuration changes nobody made+} and [-unexplained-]{+for+} gaps in the appliance [-logs-]{+logs,+} and contact Barracuda Support {+for a compromise review+} on any hit, because the patch does not remove files …
@@ -80,0 +81,8 @@ updates:
  {+- at: "2026-12-20T15:50:14Z"+}
{+    run_id: 2026-12-20T1406Z-audit+}
{+    type: update+}
{+    summary: >+}
{+      Barracuda revised its advisory on 2026-12-18 and added indicators of compromise; it says patch+}
{+      BNSF-40690 has been deployed automatically to ESG appliances, asks every customer to confirm it, and+}
{+      no longer mentions an automatic-patching setting or scheduled tasks.+}
{+    fields: [actions, body, headline, immediate_action, summary]+}
@@ -86 +94 @@ Barracuda's advisory of 2026-12-16 describes CVE-2026-151754: a component of the
[-Barracuda-]{+Barracuda's advisory, as updated on 2026-12-18,+} says patch BNSF-40690 has been deployed automatically to [-appliances-]{+ESG appliances, asks customers to confirm+} that [-have automatic patching enabled and should be-]{+it has been+} applied {+and to apply it+} manually as soon as possible where it has not, and …
@@ -88 +96 @@ Barracuda says patch BNSF-40690 has been deployed automatically to appliances th
… The appliance shows the latest firmware version available, and Barracuda[-recommends that a customer who turned automatic patching off set appliances to receive patches automatically and-] asks every customer to confirm that BNSF-40690 has been applied …
@@ -90 +98 @@ Barracuda says patch BNSF-40690 has been deployed automatically to appliances th
… the endpoint to process it ([Mandiant, 2026-12-16](https://github.com/mandiant/Vulnerability-Disclosures/blob/master/2026/MNDT-2026-0059.md)), and the file[-and scheduled-task-] state on the appliance; Barracuda[-tells customers who observe unexpected files, unexpected scheduled tasks or unexplained gaps in the appliance logs to contact Barracuda Support, and-] says it [-contacts-]{+is contacting+} customers whose appliances show signs of compromise {+and that customers who need help reviewing an appliance for signs of compromise should contact Barracuda Support ([Barracuda, 2026-12-16](https://trust.barracuda.com/security/cve-2026-151754)). Web-interface access and perimeter logs can be checked against the indicators of compromise Barracuda added to the advisory on 2026-12-18+} ([Barracuda, 2026-12-16](https://trust.barracuda.com/security/cve-2026-151754)). Because the attacker removed log entries in the …
@@ -92,0 +101,4 @@ Barracuda says patch BNSF-40690 has been deployed automatically to appliances th

{+## Update — 2026-12-20T15:50:14Z+}

{+Barracuda updated its advisory on 2026-12-18 to add indicators of compromise. It … (71 words, whole in the current state above) … it no longer mentions an automatic-patching setting or scheduled tasks ([Barracuda, 2026-12-16](https://trust.barracuda.com/security/cve-2026-151754)).+}

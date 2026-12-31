# review entries/2026-12-28/halopsa-halo2shell-public-exploit-chain-for-unauthenticated.md against fb99efd39b7ee9df86dce8146a45b4ed06a10d97 for 2026-12-29T0355Z-intel: current state and every change whole; collapsed: sources 3/6, evidence 2/4, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-160777 and CVE-2026-160778, HaloPSA (Halo2Shell): unauthenticated SQL execution and code execution as SYSTEM"
    5  headline: "HaloPSA Halo2Shell is now exploited: upgrade self-hosted servers and run Halo's compromise checks"
    6  summary: >
    7    Halo reports exploitation of some unpatched self-hosted HaloPSA servers on 28 December 2026. Fixed in 2.250.115 (stable)
    8    and 2.264.9 (beta); hosted instances are patched with no evidence of compromise. Upgrading does not remove an attacker.
    9  discovered_at: "2026-12-28T04:38:59Z"
   10  updated_at: "2026-12-29T04:44:04Z"
   11  event_date: "2026-12-27"
   12  run_id: 2026-12-28T0355Z-intel
   13  priority: high
   14  immediate_action: null
   15  tags: [vulnerabilities, rce, pre-auth, zero-click, sqli, poc-public, actively-exploited, patch-available]
   16  regions: [global]
   17  sectors: [technology]
   18  entities: ["product:halopsa"]
   19  techniques: [T1190, T1098, T1059.001, T1059.003, T1134.001, T1070.004]
   20  affected_products: ["Halo Service Solutions HaloPSA"]
   21  cves:
   22    - id: CVE-2026-160777
   23      cvss: "9.3"
   24      cvss_version: "4.0"
   25      type: auth-bypass
   26      vector: zero-click
   27      auth: pre-auth
   28      status: [exploited, patch-available]
   29      affected: "HaloPSA before 2.250.115 (stable) and before 2.264.9 (beta)"
   30      fixed: "2.250.115; 2.264.9 (beta)"
   31    - id: CVE-2026-160778
   32      cvss: "9.2"
   33      cvss_version: "4.0"
   34      type: auth-bypass
   35      vector: zero-click
   36      auth: pre-auth
   37      status: [patch-available]
   38      affected: "HaloPSA before 2.250.115 (stable) and before 2.264.9 (beta)"
   39      fixed: "2.250.115; 2.264.9 (beta)"
   40  sources:
        … 3 sources record(s) unchanged since fb99efd39b7ee9df86dce8146a45b4ed06a10d97, lines 41-52
   53    - url: "https://www.usehalo.com/checking-for-a-halo2shell-exploit"
   54      publisher: "Halo Service Solutions"
   55      date: "2026-12-28"
   56      role: primary
   57    - url: "https://www.vulncheck.com/advisories/halopsa-2.250.115-and-beta-2.264.9-unauthenticated-authentication-bypass-via-slack-import-in-api-tickets"
   58      publisher: "VulnCheck"
   59      date: "2026-12-28"
   60      role: corroborating
   61    - url: "https://www.vulncheck.com/advisories/halopsa-2.250.115-and-beta-2.264.9-missing-authorization-via-knowledge-base-article-vote-in-api-kbarticle-vote"
   62      publisher: "VulnCheck"
   63      date: "2026-12-28"
   64      role: corroborating
   65  closed_sources: []
   66  evidence:
        … 2 evidence record(s) unchanged since fb99efd39b7ee9df86dce8146a45b4ed06a10d97, lines 67-72
   73    - quote: "Exploitation of the zero-day vulnerability published yesterday has now been observed in some unpatched self-hosted instances."
   74      publisher: "Halo Service Solutions"
   75      source_url: "https://status.haloservicesolutions.com/pages/incident/63ef45da7ee94905308a1a4a/6b318584f2a4d403d2308306"
   76    - quote: "Upgrading does not remove an attacker who already got in."
   77      publisher: "Halo Service Solutions"
   78      source_url: "https://www.usehalo.com/checking-for-a-halo2shell-exploit"
   79  verification: multi-source
   80  sourcing_note: "Halo's status page and checking guide are primary; the attack chain is Huntress's reading of the researcher's code."
   81  confidence: high
   82  references: []
   83  deep_dive: false
   84  deep_dive_category: null
   85  org_triage: null
   86  classification:
   87    reliability: A
   88    credibility: 1
   89  surface_hit: false
   90  actions:
   91    - "On each self-hosted HaloPSA server, test and UAT included, copy the IIS logs and SentItems folders and back up the database, then upgrade to 2.250.115 (beta 2.264.9 or later); keep any server that cannot be upgraded offline."
   92    - "After upgrading, run Halo's compromise checks on every server reachable while unpatched; on any hit isolate it, rebuild where code execution is confirmed, and rotate every password, API key and secret stored in HaloPSA from a clean machine."
   93  updates:
   94    - at: "2026-12-29T04:44:04Z"
   95      run_id: 2026-12-29T0355Z-intel
   96      type: update
   97      change:
   98        kind: exploited
   99        line: "Halo2Shell is now exploited. Preserve logs, upgrade self-hosted HaloPSA to 2.250.115 (beta 2.264.9), then run Halo's compromise checks."
  100      summary: >
  101        Halo reports exploitation of some unpatched self-hosted HaloPSA servers.
  102      fields: [actions, body, cves, evidence, headline, sources, sourcing_note, summary, tags, title]
  103  migrated_from: null
  104  ---
  105  
  106  By Huntress's reading of the published code, an anonymous `POST /api/Tickets` carrying HaloPSA's Slack-import flag runs caller-supplied SQL as the application's database login, which creates an administrator API application. With its key, the bundled `wkhtmltoimage.exe` renderer is made to start PowerShell, and the chain reaches SYSTEM through `SeImpersonatePrivilege` ([Huntress, 2026-12-28](https://www.huntress.com/blog/halo2shell-halopsa)).
  107  
  108  Halo reports exploitation on some unpatched self-hosted instances; hosted instances are patched and show no evidence of compromise ([Halo status page, 2026-12-27](https://status.haloservicesolutions.com/pages/incident/63ef45da7ee94905308a1a4a/6b318584f2a4d403d2308306)). Every version before 2.250.115 (stable) or 2.264.9 (beta) is affected ([Halo, 2026-12-28](https://www.usehalo.com/checking-for-a-halo2shell-exploit)). Huntress saw active exploitation from 08:47 UTC on 28 December and contained one impacted organisation before escalation ([Huntress, 2026-12-28](https://www.huntress.com/blog/halo2shell-halopsa)).
  109  
  110  The unauthenticated Slack-import bypass is CVE-2026-160777 (CVSS 4.0 9.3); missing authorization on the knowledge-base vote endpoint is CVE-2026-160778 (9.2), which needs a feedback configuration ([VulnCheck, 2026-12-28](https://www.vulncheck.com/advisories/halopsa-2.250.115-and-beta-2.264.9-unauthenticated-authentication-bypass-via-slack-import-in-api-tickets), [VulnCheck, 2026-12-28](https://www.vulncheck.com/advisories/halopsa-2.250.115-and-beta-2.264.9-missing-authorization-via-knowledge-base-article-vote-in-api-kbarticle-vote)).
  111  
  112  **Exposure:** self-hosted HaloPSA below the fixed versions; Halo advises taking offline any still unpatched, or public while unpatched after 08:00 UTC on 28 December, until patched and checked ([Halo status page, 2026-12-27](https://status.haloservicesolutions.com/pages/incident/63ef45da7ee94905308a1a4a/6b318584f2a4d403d2308306)). The researcher reported SYSTEM on 2.250.112, a step that depends on database permissions, writable attachment storage and Windows privileges ([The Hacker News, 2026-12-28](https://thehackernews.com/2026/12/halo-takes-its-entire-hosted-psa.html)). An IT provider's HaloPSA holds its clients' contacts, device inventory, ticket history and often credentials ([Huntress, 2026-12-28](https://www.huntress.com/blog/halo2shell-halopsa)).
  113  
  114  **Detection:**
  115  
  116  - IIS logs, all retained: any path containing `/Attachments/SentItems/`, or one non-browser client sending several anonymous `POST /api/Tickets`, then `POST /api/EmailStore` and `POST /api/EmailTemplate/preview`, answered 2xx.
  117  - IIS logs: anonymous `POST /api/kbarticle/vote`, the second flaw's endpoint.
  118  - HaloPSA: API applications nobody created, changed administrator passwords.
  119  - Process creation: `cmd.exe`, `powershell.exe` or an unknown executable started by `w3wp.exe` or `wkhtmltoimage.exe`.
  120  - A clean result does not rule compromise out, since the tool deletes its email, ticket, workflow and template ([Halo, 2026-12-28](https://www.usehalo.com/checking-for-a-halo2shell-exploit)).
  121  
  122  **Triage:** HaloPSA itself runs the renderer for email-template previews, and each of the three requests is normal alone; a renderer starting a shell, or the three together from one client, is the signal.
  123  
  124  **Defender takeaway:** if an IT provider runs your tickets on HaloPSA, ask whether it is self-hosted and what it has done, and confirm unexpected password resets, payment changes or software installs arriving through its ticket email by phone ([Huntress, 2026-12-28](https://www.huntress.com/blog/halo2shell-halopsa)).
  125  
  126  ## Update — 2026-12-29T04:44:04Z
  127  
  128  Halo reports exploitation of some unpatched self-hosted HaloPSA servers ([Halo status page, 2026-12-27](https://status.haloservicesolutions.com/pages/incident/63ef45da7ee94905308a1a4a/6b318584f2a4d403d2308306)). The fixed versions are 2.250.115 (stable) and 2.264.9 (beta), and upgrading does not remove an attacker who already got in ([Halo, 2026-12-28](https://www.usehalo.com/checking-for-a-halo2shell-exploit)). CVE-2026-160777 and CVE-2026-160778 are assigned ([VulnCheck, 2026-12-28](https://www.vulncheck.com/advisories/halopsa-2.250.115-and-beta-2.264.9-unauthenticated-authentication-bypass-via-slack-import-in-api-tickets), [VulnCheck, 2026-12-28](https://www.vulncheck.com/advisories/halopsa-2.250.115-and-beta-2.264.9-missing-authorization-via-knowledge-base-article-vote-in-api-kbarticle-vote)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain fb99efd39b7ee9df86dce8146a45b4ed06a10d97: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -4,2 +4,2 @@ kind: vulnerability
title: [-"HaloPSA-]{+"CVE-2026-160777 and CVE-2026-160778, HaloPSA+} (Halo2Shell):[-public exploit chain for-] unauthenticated SQL execution and code execution as SYSTEM"
headline: [-"HaloPSA: public exploit chain to SYSTEM without a login; take-]{+"HaloPSA Halo2Shell is now exploited: upgrade+} self-hosted servers [-offline"-]{+and run Halo's compromise checks"+}
@@ -7 +7,2 @@ summary: >
  [-A public exploit chain can let an unauthenticated attacker run code as SYSTEM on-]{+Halo reports exploitation of some unpatched+} self-hosted HaloPSA [-ticketing servers. Halo took its-]{+servers on 28 December 2026. Fixed in 2.250.115 (stable)+}
{+  and 2.264.9 (beta);+} hosted instances [-offline and had named-]{+are patched with+} no [-fixed version at 05:44 UTC on 28 December.-]{+evidence of compromise. Upgrading does not remove an attacker.+}
@@ -9 +10 @@ discovered_at: "2026-12-28T04:38:59Z"
updated_at: [-null-]{+"2026-12-29T04:44:04Z"+}
@@ -14 +15 @@ immediate_action: null
tags: [vulnerabilities, rce, pre-auth, zero-click, sqli, poc-public, [-no-patch]-]{+actively-exploited, patch-available]+}
@@ -20 +21,19 @@ affected_products: ["Halo Service Solutions HaloPSA"]
cves:
  [-[]-]{+- id: CVE-2026-160777+}
{+    cvss: "9.3"+}
{+    cvss_version: "4.0"+}
{+    type: auth-bypass+}
{+    vector: zero-click+}
{+    auth: pre-auth+}
{+    status: [exploited, patch-available]+}
{+    affected: "HaloPSA before 2.250.115 (stable) and before 2.264.9 (beta)"+}
{+    fixed: "2.250.115; 2.264.9 (beta)"+}
{+  - id: CVE-2026-160778+}
{+    cvss: "9.2"+}
{+    cvss_version: "4.0"+}
{+    type: auth-bypass+}
{+    vector: zero-click+}
{+    auth: pre-auth+}
{+    status: [patch-available]+}
{+    affected: "HaloPSA before 2.250.115 (stable) and before 2.264.9 (beta)"+}
{+    fixed: "2.250.115; 2.264.9 (beta)"+}
@@ -34,3 +53,11 @@ sources:
  - url: [-"https://fieldeffect.com/blog/halo2shell-could-compromise-windows-servers"-]{+"https://www.usehalo.com/checking-for-a-halo2shell-exploit"+}
    publisher: [-"Field Effect"-]{+"Halo Service Solutions"+}
    date: [-"2026-12-27"-]{+"2026-12-28"+}
{+    role: primary+}
{+  - url: "https://www.vulncheck.com/advisories/halopsa-2.250.115-and-beta-2.264.9-unauthenticated-authentication-bypass-via-slack-import-in-api-tickets"+}
{+    publisher: "VulnCheck"+}
{+    date: "2026-12-28"+}
{+    role: corroborating+}
{+  - url: "https://www.vulncheck.com/advisories/halopsa-2.250.115-and-beta-2.264.9-missing-authorization-via-knowledge-base-article-vote-in-api-kbarticle-vote"+}
{+    publisher: "VulnCheck"+}
{+    date: "2026-12-28"+}
@@ -43,3 +69,0 @@ evidence:
[-  - quote: "If you do not have a WAF in your on premise solution we advise to take the instance down until the version has been publicly released with the fix."-]
[-    publisher: "Halo Service Solutions"-]
[-    source_url: "https://status.haloservicesolutions.com/pages/incident/63ef45da7ee94905308a1a4a/6b318584f2a4d403d2308306"-]
@@ -49,3 +73,6 @@ evidence:
  - quote: [-"As-]{+"Exploitation+} of [-this writing, Huntress-]{+the zero-day vulnerability published yesterday+} has [-not-]{+now been+} observed[-exploitation of Halo2Shell-] in [-our partners' environments."-]{+some unpatched self-hosted instances."+}
{+    publisher: "Halo Service Solutions"+}
{+    source_url: "https://status.haloservicesolutions.com/pages/incident/63ef45da7ee94905308a1a4a/6b318584f2a4d403d2308306"+}
{+  - quote: "Upgrading does not remove an attacker who already got in."+}
    publisher: [-"Huntress"-]{+"Halo Service Solutions"+}
    source_url: [-"https://www.huntress.com/blog/halo2shell-halopsa"-]{+"https://www.usehalo.com/checking-for-a-halo2shell-exploit"+}
@@ -53 +80 @@ verification: multi-source
sourcing_note: "Halo's status page[-is primary-] and [-changes while-]{+checking guide are primary;+} the[-incident runs. The-] attack chain is Huntress's reading of the researcher's [-code, which Huntress had not run."-]{+code."+}
@@ -64,3 +91,12 @@ actions:
  -[-"Take every self-hosted HaloPSA instance, test and UAT included, offline until Halo releases a fixed version; if one must stay up, block POST requests to /api/tickets and /api/kbarticle/vote at a web application firewall in blocking mode, matching any capitalisation, and close direct access to the server around it; the block also stops ticket creation by that path."-]
[-  --] "On each self-hosted HaloPSA server, [-snapshot it-]{+test+} and {+UAT included,+} copy the IIS logs[-before rebooting, patching or cleaning up, then check for unknown API applications, changed administrator passwords-] and [-anonymous POSTs-]{+SentItems folders and back up the database, then upgrade+} to [-/api/Tickets-]{+2.250.115 (beta 2.264.9+} or [-/api/kbarticle/vote, above all one followed by POST /api/EmailTemplate/preview;-]{+later); keep any server that cannot be upgraded offline."+}
{+  - "After upgrading, run Halo's compromise checks on every server reachable while unpatched;+} on any [-sign,-]{+hit+} isolate [-the server,-]{+it,+} rebuild[-it-] where code execution is confirmed, and rotate every password, API …
updates:
  [-[]-]{+- at: "2026-12-29T04:44:04Z"+}
{+    run_id: 2026-12-29T0355Z-intel+}
{+    type: update+}
{+    change:+}
{+      kind: exploited+}
{+      line: "Halo2Shell is now exploited. Preserve logs, upgrade self-hosted HaloPSA to 2.250.115 (beta 2.264.9), then run Halo's compromise checks."+}
{+    summary: >+}
{+      Halo reports exploitation of some unpatched self-hosted HaloPSA servers.+}
{+    fields: [actions, body, cves, evidence, headline, sources, sourcing_note, summary, tags, title]+}
@@ -72 +108,3 @@ By Huntress's reading of the published code, an anonymous `POST /api/Tickets` ca
Halo [-took all-]{+reports exploitation on some unpatched self-hosted instances;+} hosted instances [-offline-]{+are patched+} and [-reports-]{+show+} no evidence of [-breach in its firewall logs. It says the original flaw is patched, confirms further vulnerabilities and, at 05:44 UTC on 28 December, was preparing web app files for on-premise customers and had named no fixed version-]{+compromise+} ([Halo status page, 2026-12-27](https://status.haloservicesolutions.com/pages/incident/63ef45da7ee94905308a1a4a/6b318584f2a4d403d2308306)). [-The flaw has no CVE id ([The Hacker News, 2026-12-28](https://thehackernews.com/2026/12/halo-takes-its-entire-hosted-psa.html)), and-]{+Every version before 2.250.115 (stable) or 2.264.9 (beta) is affected ([Halo, 2026-12-28](https://www.usehalo.com/checking-for-a-halo2shell-exploit)).+} Huntress [-had observed no-]{+saw active+} exploitation [-in partner environments at its posting-]{+from 08:47 UTC on 28 December and contained one impacted organisation before escalation+} ([Huntress, 2026-12-28](https://www.huntress.com/blog/halo2shell-halopsa)).

{+The unauthenticated Slack-import bypass is CVE-2026-160777 (CVSS 4.0 9.3); missing authorization on the knowledge-base vote endpoint is CVE-2026-160778 (9.2), which needs a feedback configuration ([VulnCheck, 2026-12-28](https://www.vulncheck.com/advisories/halopsa-2.250.115-and-beta-2.264.9-unauthenticated-authentication-bypass-via-slack-import-in-api-tickets), [VulnCheck, 2026-12-28](https://www.vulncheck.com/advisories/halopsa-2.250.115-and-beta-2.264.9-missing-authorization-via-knowledge-base-article-vote-in-api-kbarticle-vote)).+}
@@ -74 +112 @@ Halo took all hosted instances offline and reports no evidence of breach in its
**Exposure:** self-hosted HaloPSA [-servers:-]{+below the fixed versions;+} Halo [-has published no complete list of affected versions ([Field Effect, 2026-12-27](https://fieldeffect.com/blog/halo2shell-could-compromise-windows-servers)).-]{+advises taking offline any still unpatched, or public while unpatched after 08:00 UTC on 28 December, until patched and checked ([Halo status page, 2026-12-27](https://status.haloservicesolutions.com/pages/incident/63ef45da7ee94905308a1a4a/6b318584f2a4d403d2308306)).+} The researcher reported SYSTEM on [-2.250.112; that-]{+2.250.112, a+} step {+that+} depends on database permissions, writable attachment storage and Windows privileges …
@@ -76 +114 @@ Halo took all hosted instances offline and reports no evidence of breach in its
**Detection:**[-signs from Huntress's static analysis of the code, none observed in the wild ([Huntress, 2026-12-28](https://www.huntress.com/blog/halo2shell-halopsa)):-]
@@ -78,2 +116,2 @@ Halo took all hosted instances offline and reports no evidence of breach in its
- IIS [-logs: an-]{+logs, all retained: any path containing `/Attachments/SentItems/`, or one non-browser client sending several+} anonymous `POST /api/Tickets`, then `POST [-/api/EmailTemplate/preview`.-]{+/api/EmailStore` and `POST /api/EmailTemplate/preview`, answered 2xx.+}
- IIS logs: anonymous `POST [-/api/kbarticle/vote` too; Huntress reads Halo's rule for that path as a possible-]{+/api/kbarticle/vote`, the+} second [-entry point ([Huntress, 2026-12-28](https://www.huntress.com/blog/halo2shell-halopsa)).-]{+flaw's endpoint.+}
@@ -81,2 +119,2 @@ Halo took all hosted instances offline and reports no evidence of breach in its
- Process creation: {+`cmd.exe`, `powershell.exe` or an unknown executable started by+} `w3wp.exe` [-starting `wkhtmltoimage.exe`, then `cmd.exe` and `powershell.exe`.-]{+or `wkhtmltoimage.exe`.+}
- [-The database, API-key and password-reset stages start no process, so a-]{+A+} clean [-endpoint check-]{+result+} does not rule [-them out.-]{+compromise out, since the tool deletes its email, ticket, workflow and template ([Halo, 2026-12-28](https://www.usehalo.com/checking-for-a-halo2shell-exploit)).+}
@@ -84 +122 @@ Halo took all hosted instances offline and reports no evidence of breach in its
**Triage:** HaloPSA itself runs the renderer [-to draw-]{+for+} email-template [-previews;-]{+previews, and each of+} the {+three requests is normal alone; a+} renderer starting [-`cmd.exe`-]{+a shell,+} or [-PowerShell-]{+the three together from one client,+} is the signal.
@@ -86,0 +125,4 @@ Halo took all hosted instances offline and reports no evidence of breach in its

{+## Update — 2026-12-29T04:44:04Z+}

{+Halo reports exploitation of some unpatched self-hosted HaloPSA servers ([Halo status page, … (44 words, whole in the current state above) … in ([Halo, 2026-12-28](https://www.usehalo.com/checking-for-a-halo2shell-exploit)). CVE-2026-160777 and CVE-2026-160778 are assigned ([VulnCheck, 2026-12-28](https://www.vulncheck.com/advisories/halopsa-2.250.115-and-beta-2.264.9-unauthenticated-authentication-bypass-via-slack-import-in-api-tickets), [VulnCheck, 2026-12-28](https://www.vulncheck.com/advisories/halopsa-2.250.115-and-beta-2.264.9-missing-authorization-via-knowledge-base-article-vote-in-api-kbarticle-vote)).+}

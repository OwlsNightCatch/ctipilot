# review entries/2026-12-28/halopsa-halo2shell-public-exploit-chain-for-unauthenticated.md against e4cd3bd4a124d889596de03000515144923f436e for 2027-01-01T0355Z-intel: current state and every change whole; collapsed: sources 6/7, evidence 4/5, updates 1/2, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-160777 and CVE-2026-160778, HaloPSA (Halo2Shell): unauthenticated SQL to SYSTEM code execution, plus missing authorization on article votes"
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
   28      status: [exploited, patch-available, cisa-kev]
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
        … 6 sources record(s) unchanged since e4cd3bd4a124d889596de03000515144923f436e, lines 41-64
   65    - url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
   66      publisher: "CISA Known Exploited Vulnerabilities catalogue"
   67      date: "2026-12-31"
   68      role: corroborating
   69  closed_sources: []
   70  evidence:
        … 4 evidence record(s) unchanged since e4cd3bd4a124d889596de03000515144923f436e, lines 71-82
   83    - quote: "Halo Service Solutions HaloPSA Authentication Bypass Using an Alternate Path or Channel Vulnerability"
   84      publisher: "CISA Known Exploited Vulnerabilities catalogue"
   85      source_url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
   86  verification: multi-source
   87  sourcing_note: "Halo's status page and checking guide are primary; the attack chain is Huntress's reading of the researcher's code."
   88  confidence: high
   89  references: []
   90  deep_dive: false
   91  deep_dive_category: null
   92  org_triage: null
   93  classification:
   94    reliability: A
   95    credibility: 1
   96  surface_hit: false
   97  actions:
   98    - "On each self-hosted HaloPSA server, test and UAT included, copy the IIS logs and SentItems folders and back up the database, then upgrade to 2.250.115 (beta 2.264.9 or later); keep any server that cannot be upgraded offline."
   99    - "After upgrading, run Halo's compromise checks on every server reachable while unpatched; on any hit isolate it, keep the logs and contact Halo support before changing anything, then rebuild where code execution is confirmed and rotate every password, API key and secret stored in HaloPSA from a clean machine."
  100  updates:
  101  … 2026-12-29T04:44:04Z update: On 28 December Halo reported exploitation of some unpatched self-hosted HaloPSA servers (CVE-2026-160777); 2.250.115 (stable) and 2.264.9 (beta) fix it and CVE-2026-160778. Keep the IIS logs and a database backup, run Halo's compromise checks after upgrading, harden the SQL account and require portal logins.
  113    - at: "2027-01-01T04:36:21Z"
  114      run_id: 2027-01-01T0355Z-intel
  115      type: update
  116      internal: true
  117      summary: >
  118        CISA lists CVE-2026-160777 in its Known Exploited Vulnerabilities catalog, which the CVE status now
  119        records.
  120      fields: [cves, evidence, sources]
  121  migrated_from: null
  122  ---
  123  
  124  By Huntress's reading of the published code, an anonymous `POST /api/Tickets` carrying HaloPSA's Slack-import flag runs caller-supplied SQL as the application's database login, which creates an administrator API application. With its key, the bundled `wkhtmltoimage.exe` renderer is made to start PowerShell, and the chain reaches SYSTEM through `SeImpersonatePrivilege` ([Huntress, 2026-12-28](https://www.huntress.com/blog/halo2shell-halopsa)).
  125  
  126  On 28 December Halo reported exploitation on some unpatched self-hosted instances; hosted instances are patched and show no evidence of compromise ([Halo status page, 2026-12-28](https://status.haloservicesolutions.com/pages/incident/63ef45da7ee94905308a1a4a/6b318584f2a4d403d2308306)). Huntress saw active exploitation from 08:47 UTC on 28 December ([Huntress, 2026-12-28](https://www.huntress.com/blog/halo2shell-halopsa)).
  127  
  128  The unauthenticated Slack-import bypass is CVE-2026-160777 (CVSS 4.0 9.3); missing authorization on the knowledge-base vote endpoint is CVE-2026-160778 (9.2), which needs a feedback configuration ([VulnCheck, 2026-12-28](https://www.vulncheck.com/advisories/halopsa-2.250.115-and-beta-2.264.9-unauthenticated-authentication-bypass-via-slack-import-in-api-tickets), [VulnCheck, 2026-12-28](https://www.vulncheck.com/advisories/halopsa-2.250.115-and-beta-2.264.9-missing-authorization-via-knowledge-base-article-vote-in-api-kbarticle-vote)).
  129  
  130  **Exposure:** self-hosted HaloPSA before 2.250.115 (stable) or 2.264.9 (beta), the fixed versions ([Halo, 2026-12-28](https://www.usehalo.com/checking-for-a-halo2shell-exploit)); Halo advises taking offline any still unpatched, or public while unpatched after 08:00 UTC on 28 December, until patched and checked ([Halo status page, 2026-12-28](https://status.haloservicesolutions.com/pages/incident/63ef45da7ee94905308a1a4a/6b318584f2a4d403d2308306)). The researcher reported SYSTEM on 2.250.112, a step that depends on database permissions, writable attachment storage and Windows privileges ([The Hacker News, 2026-12-28](https://thehackernews.com/2026/12/halo-takes-its-entire-hosted-psa.html)). An IT provider's HaloPSA holds its clients' contacts, device inventory, ticket history and often credentials ([Huntress, 2026-12-28](https://www.huntress.com/blog/halo2shell-halopsa)).
  131  
  132  **Detection:**
  133  
  134  - IIS logs, all retained: any path containing `/Attachments/SentItems/`, or one non-browser client sending several anonymous `POST /api/Tickets`, then `POST /api/EmailStore` and `POST /api/EmailTemplate/preview`, answered 2xx ([Halo, 2026-12-28](https://www.usehalo.com/checking-for-a-halo2shell-exploit)); or, possibly, `POST /api/Tickets` then `POST /api/Tickets?includeallwarnings=true` from one address within seconds, answered 201 ([Huntress, 2026-12-28](https://www.huntress.com/blog/halo2shell-halopsa)).
  135  - Proxy or WAF logs that keep request bodies: anonymous `POST /api/kbarticle/vote` carrying `extra_actions` or `sqllookup`; a plain vote is normal ([Huntress, 2026-12-28](https://www.huntress.com/blog/halo2shell-halopsa)).
  136  - HaloPSA: API applications nobody created, changed administrator passwords.
  137  - Process creation: `cmd.exe`, `powershell.exe` or an unknown executable started by `w3wp.exe` or `wkhtmltoimage.exe`.
  138  - A clean result does not rule compromise out: the tool can delete what it created and restore settings, though not request logs ([Halo, 2026-12-28](https://www.usehalo.com/checking-for-a-halo2shell-exploit)), and its database, API-key and password-reset stages start no process ([Huntress, 2026-12-28](https://www.huntress.com/blog/halo2shell-halopsa)).
  139  
  140  **Triage:** HaloPSA itself runs the renderer for email-template previews; a renderer starting a shell, or the three IIS requests together from one non-browser client, answered 2xx, is the signal ([Halo, 2026-12-28](https://www.usehalo.com/checking-for-a-halo2shell-exploit), [Huntress, 2026-12-28](https://www.huntress.com/blog/halo2shell-halopsa)).
  141  
  142  **Defender takeaway:** if an IT provider runs your tickets on HaloPSA, ask whether it is self-hosted and what it has done, and confirm unexpected password resets, payment changes or software installs arriving through its ticket email by phone ([Huntress, 2026-12-28](https://www.huntress.com/blog/halo2shell-halopsa)).
  143  
  144  ## Update — 2026-12-29T04:44:04Z
  145  
  146  On 28 December Halo reported exploitation of some unpatched self-hosted HaloPSA servers through the flaw now tracked as CVE-2026-160777; 2.250.115 (stable) and 2.264.9 (beta) fix it and CVE-2026-160778 ([Halo status page, 2026-12-28](https://status.haloservicesolutions.com/pages/incident/63ef45da7ee94905308a1a4a/6b318584f2a4d403d2308306), [VulnCheck, 2026-12-28](https://www.vulncheck.com/advisories/halopsa-2.250.115-and-beta-2.264.9-unauthenticated-authentication-bypass-via-slack-import-in-api-tickets), [VulnCheck, 2026-12-28](https://www.vulncheck.com/advisories/halopsa-2.250.115-and-beta-2.264.9-missing-authorization-via-knowledge-base-article-vote-in-api-kbarticle-vote)). Before upgrading, copy the IIS logs and SentItems folders and back up the database; after upgrading, run Halo's compromise checks: upgrading does not remove an attacker who already got in ([Halo, 2026-12-28](https://www.usehalo.com/checking-for-a-halo2shell-exploit)). Self-hosted operators should also strip the sysadmin role from Halo's SQL account, disable xp_cmdshell ([Halo status page, 2026-12-28](https://status.haloservicesolutions.com/pages/incident/63ef45da7ee94905308a1a4a/6b318584f2a4d403d2308306)) and require Self Service Portal logins ([Huntress, 2026-12-28](https://www.huntress.com/blog/halo2shell-halopsa)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain e4cd3bd4a124d889596de03000515144923f436e: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -28 +28 @@ cves:
    status: [exploited, [-patch-available]-]{+patch-available, cisa-kev]+}
@@ -64,0 +65,4 @@ sources:
  {+- url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"+}
{+    publisher: "CISA Known Exploited Vulnerabilities catalogue"+}
{+    date: "2026-12-31"+}
{+    role: corroborating+}
@@ -78,0 +83,3 @@ evidence:
  {+- quote: "Halo Service Solutions HaloPSA Authentication Bypass Using an Alternate Path or Channel Vulnerability"+}
{+    publisher: "CISA Known Exploited Vulnerabilities catalogue"+}
{+    source_url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"+}
@@ -105,0 +113,8 @@ updates:
  {+- at: "2027-01-01T04:36:21Z"+}
{+    run_id: 2027-01-01T0355Z-intel+}
{+    type: update+}
{+    internal: true+}
{+    summary: >+}
{+      CISA lists CVE-2026-160777 in its Known Exploited Vulnerabilities catalog, which the CVE status now+}
{+      records.+}
{+    fields: [cves, evidence, sources]+}

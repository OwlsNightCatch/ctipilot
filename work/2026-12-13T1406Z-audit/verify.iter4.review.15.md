# review entries/2026-09-08/stylesmuggler-cve-2026-75650-magento-adobe-commerce-rce.md against bdc1ea148a9830f045f877004ffe840eeeb6ab50 for 2026-12-13T1406Z-audit: current state and every change whole; collapsed: sources 4/5, evidence 5/6, updates 0/1, sections 0/0 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-75650 (\"StyleSmuggler\") — Magento/Adobe Commerce: unauthenticated CVSS 10.0 RCE via template-engine injection, exploited three days before Adobe's hotfix existed"
    5  headline: "Adobe rates its own emergency hotfix priority 1 for a flaw stores were already being compromised through since before Sansec published"
    6  summary: >
    7    Sansec disclosed StyleSmuggler on 2026-09-05 after finding active exploitation from 2026-09-04:
    8    an unauthenticated remote-code-execution chain in Magento Open Source, Adobe Commerce and Adobe
    9    Commerce B2B (all versions 2.4.4 through 2.4.9), assigned CVE-2026-75650 (CVSS 10.0). Adobe shipped
   10    an emergency hotfix (APSB26-146) on 2026-09-07, three days after the first confirmed compromise;
   11    patch level gave no protection during that window, and Adobe recommends rotating every credential
   12    the encryption key protects.
   13  discovered_at: "2026-09-08T04:39:00Z"
   14  updated_at: null
   15  event_date: "2026-09-04"
   16  run_id: 2026-09-08T0411Z-intel
   17  priority: critical
   18  immediate_action:
   19    title: "Patch Magento/Adobe Commerce now and assume compromise until scanned"
   20    action: >
   21      Apply Adobe's VULN-39341 hotfix (APSB26-146) to every Adobe Commerce, Adobe Commerce B2B and
   22      Magento Open Source instance today, regardless of patch level — a fully patched 2.4.6-p15
   23      store was compromised before the hotfix existed, and moving session storage to Redis or a
   24      database does not stop the attack. Where the hotfix cannot be applied immediately, Sansec's
   25      own interim advice for stores not running its Shield product is to temporarily disable
   26      GraphQL, since the observed chain arrives via a `POST /graphql` request; note this breaks
   27      headless and progressive-web-app storefronts, which depend on GraphQL, though most classic
   28      and Hyvä storefronts do not. Before assuming a store is clean, hunt for a background
   29      process masquerading as a kernel worker thread, `fc-cache` or `chronyd`, and for a cron entry
   30      written directly into the spool file rather than through the crontab command (an empty
   31      `crontab -l` is not evidence of a clean host). Where an implant is found, rotate the store's
   32      encryption key and every credential it protects — admin passwords, REST/SOAP/GraphQL tokens,
   33      OAuth secrets, payment-gateway API credentials, database and SSH/deploy keys — at the source
   34      system, since rotating the encryption key alone does not invalidate anything already read.
   35  tags: [vulnerabilities, rce, actively-exploited, zero-day, pre-auth, patch-available]
   36  regions: [global, europe, switzerland]
   37  sectors: [public-sector, retail]
   38  entities: ["trend:stylesmuggler-magento-adobe-commerce-2026-09"]
   39  techniques: [T1190, T1053.003, T1036.005, T1001.003, T1622, T1505.003, T1071.004, T1082]
   40  affected_products: ["Adobe Commerce", "Adobe Commerce B2B", "Magento Open Source"]
   41  cves:
   42    - id: CVE-2026-75650
   43      cvss: "10.0"
   44      epss: null
   45      type: rce
   46      vector: zero-click
   47      auth: pre-auth
   48      status: [exploited, poc-public, patch-available, cisa-kev]
   49      affected: "Adobe Commerce, Magento Open Source 2.4.4 through 2.4.9 (all 2026-aug patch levels and earlier); Adobe Commerce B2B 1.3.3 through 1.5.3 (all 2026-aug patch levels and earlier)"
   50      fixed: "Hotfix VULN-39341 (composer patch, not a full point release), released 2026-09-07"
   51  sources:
        … 4 sources record(s) unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, lines 52-67
   68    - url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
   69      publisher: "CISA Known Exploited Vulnerabilities catalogue"
   70      date: "2026-09-08"
   71      role: corroborating
   72  closed_sources: []
   73  evidence:
        … 5 evidence record(s) unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, lines 74-88
   89    - quote: "Adobe Commerce and Magento Improper Neutralization of Special Elements Used in a Template Engine Vulnerability"
   90      publisher: "CISA Known Exploited Vulnerabilities catalogue"
   91      source_url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
   92  verification: multi-source
   93  sourcing_note: null
   94  confidence: high
   95  references: []
   96  deep_dive: true
   97  deep_dive_category: web-app-rce
   98  org_triage: null
   99  classification:
  100    reliability: A
  101    credibility: 1
  102  watchlist_hit: false
  103  actions:
  104    - "Patch every Adobe Commerce, Adobe Commerce B2B and Magento Open Source instance to the VULN-39341 hotfix now, then hunt for a masquerading background process (kernel-worker-style name, fc-cache, or chronyd) and a cron entry written directly to the spool file before concluding the store is clean; rotate the encryption key and every credential it protects if either is found."
  105  updates:
  106    - at: "2026-12-13T14:33:23Z"
  107      run_id: 2026-12-13T1406Z-audit
  108      type: update
  109      internal: true
  110      summary: >
  111        CISA lists CVE-2026-75650 in its Known Exploited Vulnerabilities catalog, which the CVE status now
  112        records. A reference to the entry itself was reworded and the Triage paragraph moved ahead of the
  113        Defender takeaway.
  114      fields: [body, cves, sources, evidence]
  115  migrated_from: null
  116  ---
  117  
  118  Sansec found StyleSmuggler on 2026-09-04 at 22:40 UTC and published the following day specifically because stores were already being compromised, reproducing the full unauthenticated chain on clean Magento Open Source 2.4.7, 2.4.8 and 2.4.9 within hours ([Sansec, 2026-09-05](https://sansec.io/research/stylesmuggler-0day)). The bug abuses Magento's own template engine through the `styles` property, reached via a `POST /graphql` request carrying the malicious `styles` parameter, to smuggle PHP past existing input safeguards, and runs in two stages: first the attacker poisons a location Magento itself writes to and later re-renders through its template filter — Sansec's own published check searches a failure report under `var/report/`, but Magento hosting firm Disrex Group, which handled two live compromises, found both of its infections instead poisoned `var/log/system.log`, a location Sansec's check misses entirely ([The Hacker News, 2026-09-06](https://thehackernews.com/2026/09/unpatched-magento-and-adobe-commerce.html)) — with attacker-controlled PHP; second, the attacker triggers Magento's built-in "Payment Transaction Failed Reminder" customer-notification email, and the poisoned content executes the moment Magento renders that template ([Sansec, 2026-09-05](https://sansec.io/research/stylesmuggler-0day)). Nobody needs to open the email, and the attack succeeds even when delivery fails ([Sansec, 2026-09-05](https://sansec.io/research/stylesmuggler-0day)). Adobe assigned CVE-2026-75650 (CVSS 10.0, CWE-1336 Improper Neutralization of Special Elements Used in a Template Engine) and shipped an emergency hotfix, APSB26-146, on 2026-09-07 at 20:20 UTC with its highest priority rating, three days after the first confirmed exploitation ([Adobe PSIRT, 2026-09-07](https://helpx.adobe.com/security/products/magento/apsb26-146.html); [Sansec, 2026-09-05](https://sansec.io/research/stylesmuggler-0day)). The fix ships as a composer patch (`VULN-39341`) rather than a full point release, tested against the 2026-aug release branch of Adobe Commerce, Adobe Commerce B2B and Magento Open Source 2.4.4 through 2.4.9; older versions in those branches are affected too, but Sansec reports the patch is unverified there ([Sansec, 2026-09-05](https://sansec.io/research/stylesmuggler-0day)).
  119  
  120  Disrex's own two compromises, reported independently of Sansec, sharpen the timeline and the triage picture. Both stores were breached inside the roughly eight-hour window between Sansec's first observed exploitation and the moment any defense existed, and Disrex states patch level was irrelevant during that window — one victim ran Magento Open Source 2.4.8 as a Sansec Shield customer with the module installed, enabled and licensed, and was still hit hours before Shield's first blocking rule went live ([The Hacker News, 2026-09-06](https://thehackernews.com/2026/09/unpatched-magento-and-adobe-commerce.html)). Disrex reports a concrete false-negative worth defenders' attention: its own eComscan run on one compromised store returned clean eleven hours after the implant first executed, because the scheduled scan was scoped to the store's document root while the implant had installed itself one directory above it, under the site account's home directory — a scan-scope gap, not a detection-engine failure. Disrex also names a reliable success indicator the exploit itself leaves behind: a `TypeError` from `array_merge()` with an integer argument, logged immediately after the poisoned include executes; a stealthier variant instead returns an empty array and leaves nothing to find, so its absence does not clear a host. One of Disrex's two compromises first surfaced through exactly the "Payment Transaction Failed Reminder" tell described above: a merchant forwarded a failed-transaction email whose template variables had never resolved — raw `{{var ...}}` tags, a customer address on an invalid domain, a zero-value total — and that forward alone started the investigation that found the implant within the hour ([The Hacker News, 2026-09-06](https://thehackernews.com/2026/09/unpatched-magento-and-adobe-commerce.html)).
  121  
  122  Patch level offered no protection during the exposure window: the first confirmed victim ran Magento 2.4.6-p15 with the July and August 2026 security patches applied — the latest patch level Adobe offers for that release line — and a clean `security:patch-status` ([Sansec, 2026-09-05](https://sansec.io/research/stylesmuggler-0day); [The Hacker News, 2026-09-06](https://thehackernews.com/2026/09/unpatched-magento-and-adobe-commerce.html)), and Sansec's own Shield product blocked a probe against an already-current 2.4.7-p10 store on 2026-09-07, confirming that current patch level was no defense during the exposure window ([Sansec, 2026-09-05](https://sansec.io/research/stylesmuggler-0day)). Moving session storage to Redis or a database is not a mitigation either: one merchant's session-storage defense stopped one attempt, and the same operator succeeded eight seconds later by routing the poisoned payload through a file uploaded via Magento's custom options instead ([Sansec, 2026-09-05](https://sansec.io/research/stylesmuggler-0day)). On success, the implant is a small Rust binary — Disrex describes the sample from its own compromises as stripped and statically linked — that installs itself under a hidden directory outside the web root and re-persists via a cron entry written directly into the cron spool file rather than through the crontab command, so the change leaves no corresponding audit line and an empty `crontab -l` is not evidence of a clean host ([Sansec, 2026-09-05](https://sansec.io/research/stylesmuggler-0day); [The Hacker News, 2026-09-06](https://thehackernews.com/2026/09/unpatched-magento-and-adobe-commerce.html)). The implant renames its own process to masquerade as a kernel worker thread, the fontconfig cache builder, or the genuine NTP daemon, and one observed build re-dropped and renamed itself mid-run from one masquerade to another while keeping the same underlying agent identity — a process-naming change with no corresponding new infection ([Sansec, 2026-09-05](https://sansec.io/research/stylesmuggler-0day)). It reads `/proc/self/status` for `TracerPid` before beaconing: if a debugger or tracer is attached, the implant still installs itself but never calls out, which matters for anyone attempting to reproduce or analyze it live ([Sansec, 2026-09-05](https://sansec.io/research/stylesmuggler-0day)).
  123  
  124  Command-and-control is disguised as time synchronization: every 60 seconds the implant sends short UDP datagrams to port 123 shaped to resemble NTP server replies, carrying a chunked telemetry record (host, user, operating system, resource usage, and implant version) rather than legitimate time data — traffic that passes most egress filtering unremarked because it looks like a routine NTP exchange ([Sansec, 2026-09-05](https://sansec.io/research/stylesmuggler-0day)). Two details separate it from a genuine NTP client for a defender who does look: a real client issues one query per interval, where one observed build burst nine datagrams roughly ten milliseconds apart every sixty seconds; and every datagram is marked NTP server-mode, which a client has no legitimate reason to send at all ([Sansec, 2026-09-05](https://sansec.io/research/stylesmuggler-0day)). Sansec has so far found no evidence the backdoor has been used beyond installation and beaconing ([Sansec, 2026-09-05](https://sansec.io/research/stylesmuggler-0day)).
  125  
  126  Sansec separately documents a second, apparently unrelated actor exploiting the same flaw: a reconnaissance probe sent as an ordinary-looking GraphQL request carries PHP code inside a request header rather than the request body, reads the host's kernel/OS string, PHP user, working directory, and whether the media directory is writable, then exfiltrates that single-line answer one fragment at a time as a sequence of externally-resolved hostname labels to a public callback service — a technique that needs no response body at all, since the operator reconstructs the answer from the callback log ([Sansec, 2026-09-05](https://sansec.io/research/stylesmuggler-0day)). Only when that probe reports the media directory writable does the same actor follow up with a web shell planted inside the product-image cache directory, reachable solely with a custom request header ([Sansec, 2026-09-05](https://sansec.io/research/stylesmuggler-0day)).
  127  
  128  Every version of Adobe Commerce, Adobe Commerce B2B and Magento Open Source in the 2.4.4–2.4.9 line is affected with no authentication or user interaction required ([Adobe PSIRT, 2026-09-07](https://helpx.adobe.com/security/products/magento/apsb26-146.html)); Switzerland's NCSC has issued its own advisory confirming the exploitation and backdoor-persistence risk for its constituency ([NCSC Switzerland / GovCERT.ch, 2026-09-07](https://security-hub.ncsc.admin.ch/#/posts/12915)). Any public body or supplier running a storefront, ticketing portal or fee-payment system on this platform — tourism boards, cantonal shops, public-transport ticketing among them — is in the affected population even without a Swiss-specific victim yet reported.
  129  
  130  **Triage:** the exploitation trigger is Magento's own "Payment Transaction Failed Reminder" email, so an unexplained burst of these messages — especially containing unresolved template placeholders or Magento's template-error fallback text — is a Magento-specific tell that costs no additional tooling to check; legitimate declined-payment traffic can produce the same notification, so treat the burst as a lead, not a confirmation. On the network side, a web-tier host that only ever needs outbound HTTPS suddenly emitting repeated small UDP datagrams to port 123 is not a legitimate NTP client, which issues a single periodic query rather than a burst of server-mode replies; filtering by process name alone is insufficient once an implant has renamed itself to match the very daemon a defender would otherwise exclude from suspicion.
  131  
  132  **Defender takeaway:** patch to the VULN-39341 hotfix immediately regardless of current patch level, then assume compromise until proven otherwise: hunt for the masquerading background process and for a cron entry that bypasses `crontab`'s own logging before trusting a clean scan, and follow Adobe's full credential-rotation checklist — starting with the store's encryption key — for any host where either is found, since rotating the key alone does not invalidate anything an attacker already read.

## This fire's changes, word by word (git diff -U0 --word-diff=plain bdc1ea148a9830f045f877004ffe840eeeb6ab50: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -48 +48 @@ cves:
    status: [exploited, poc-public, [-patch-available]-]{+patch-available, cisa-kev]+}
@@ -67,0 +68,4 @@ sources:
  {+- url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"+}
{+    publisher: "CISA Known Exploited Vulnerabilities catalogue"+}
{+    date: "2026-09-08"+}
{+    role: corroborating+}
@@ -84,0 +89,3 @@ evidence:
  {+- quote: "Adobe Commerce and Magento Improper Neutralization of Special Elements Used in a Template Engine Vulnerability"+}
{+    publisher: "CISA Known Exploited Vulnerabilities catalogue"+}
{+    source_url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"+}
@@ -98 +105,10 @@ actions:
updates:
  [-[]-]{+- at: "2026-12-13T14:33:23Z"+}
{+    run_id: 2026-12-13T1406Z-audit+}
{+    type: update+}
{+    internal: true+}
{+    summary: >+}
{+      CISA lists CVE-2026-75650 in its Known Exploited Vulnerabilities catalog, which the CVE status now+}
{+      records. A reference to the entry itself was reworded and the Triage paragraph moved ahead of the+}
{+      Defender takeaway.+}
{+    fields: [body, cves, sources, evidence]+}
@@ -104 +120 @@ Sansec found StyleSmuggler on 2026-09-04 at 22:40 UTC and published the followin
… first surfaced through exactly the "Payment Transaction Failed Reminder" tell [-this entry describes-]{+described+} above: a merchant forwarded a failed-transaction email whose template variables …
@@ -114,2 +129,0 @@ Every version of Adobe Commerce, Adobe Commerce B2B and Magento Open Source in t
[-**Defender takeaway:** patch to the VULN-39341 hotfix immediately regardless of current patch level, then assume compromise until proven otherwise: hunt for the masquerading background process and for a cron entry that bypasses `crontab`'s own logging before trusting a clean scan, and follow Adobe's full credential-rotation checklist — starting with the store's encryption key — for any host where either is found, since rotating the key alone does not invalidate anything an attacker already read.-]

@@ -116,0 +131,2 @@ Every version of Adobe Commerce, Adobe Commerce B2B and Magento Open Source in t

{+**Defender takeaway:** patch to the VULN-39341 hotfix immediately regardless of current patch … (74 words, whole in the current state above) … rotating the key alone does not invalidate anything an attacker already read.+}

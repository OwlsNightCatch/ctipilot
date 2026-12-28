# review entries/2026-08-28/claroty-danfoss-ak-sm-800a-code-of-the-day-rce.md against 124faf07ef1375c5852cb66d9f4d259f97961589 for 2026-12-28T0355Z-intel: current state and every change whole; collapsed: sources 6/6, evidence 5/6, updates 4/5, sections 2/3 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "Claroty Team82: Danfoss AK-SM 800A refrigeration system managers: undocumented 'code-of-the-day' authentication bypass and post-authentication command-injection RCE with thousands of publicly accessible management interfaces"
    5  headline: "Danfoss AK-SM 800A hidden 'code-of-the-day' login is on CISA's exploited list; two post-auth flaws follow"
    6  summary: >
    7    Companion disclosure to Claroty's Copeland research, same team and publish day. Danfoss AK-SM
    8    800A refrigeration system managers, used in supermarkets, cold-storage facilities and warehouses,
    9    carry an undocumented 'code-of-the-day' authentication bypass (CVE-2025-41450) that Claroty says gives a fully
   10    authenticated administrative session and that Danfoss and CISA describe as generating a web report with internal IPs,
   11    usernames and store names, a post-authenticated OS command injection in the alarm-email configuration
   12    (CVE-2025-41451), and an Nginx configuration-injection flaw enabling denial of service (CVE-2025-41452). Claroty's search of
   13    public internet-scan platforms found thousands of exposed management interfaces. CISA added CVE-2025-41450 to its Known Exploited Vulnerabilities
   14    catalogue on 2026-11-25 without naming a campaign.
   15  discovered_at: "2026-08-28T06:54:00Z"
   16  updated_at: "2026-12-28T05:19:04Z"
   17  event_date: "2026-08-09"
   18  run_id: 2026-08-28T0409Z-intel
   19  priority: high
   20  immediate_action: null
   21  tags: [vulnerabilities, rce, auth-bypass, actively-exploited, cisa-kev, patch-available, ot-ics]
   22  regions: [global, europe]
   23  sectors: [retail]
   24  entities: ["product:danfoss-ak-sm-800a"]
   25  techniques: [T1190, T1059]
   26  affected_products: ["Danfoss AK-SM 800A"]
   27  cves:
   28    - id: CVE-2025-41450
   29      cvss: "8.2"
   30      epss: null
   31      type: auth-bypass
   32      vector: user-interaction
   33      auth: pre-auth
   34      status: [cisa-kev, exploited, patch-available]
   35      affected: "Danfoss AK-SM 800A firmware before build 4.2"
   36      fixed: "Firmware build 4.2"
   37    - id: CVE-2025-41451
   38      cvss: "8.7"
   39      epss: null
   40      type: rce
   41      vector: user-interaction
   42      auth: post-auth
   43      status: [patch-available]
   44      affected: "Danfoss AK-SM 800A firmware before R4.3.1"
   45      fixed: "Firmware R4.3.1"
   46    - id: CVE-2025-41452
   47      cvss: "6.8"
   48      epss: null
   49      type: dos
   50      vector: user-interaction
   51      auth: post-auth
   52      status: [patch-available]
   53      affected: "Danfoss AK-SM 800A firmware before R4.3.1"
   54      fixed: "Firmware R4.3.1"
   55    - id: CVE-2026-129713
   56      cvss: "9.3"
   57      cvss_version: "4.0"
   58      epss: null
   59      type: memory-corruption
   60      vector: zero-click
   61      auth: pre-auth
   62      status: [patch-available]
   63      affected: "Danfoss AK-SM 8xxA firmware 5.4.0 and earlier"
   64      fixed: "software 5.5.2"
   65  sources:
        … 6 sources record(s) unchanged since 124faf07ef1375c5852cb66d9f4d259f97961589, lines 66-89
   90  closed_sources: []
   91  evidence:
        … 5 evidence record(s) unchanged since 124faf07ef1375c5852cb66d9f4d259f97961589, lines 92-102
  103    - quote: "This vulnerability bas been fixed in Danfoss AK-SM 8xxA Series software version 5.5.2."
  104      publisher: "Danfoss"
  105      source_url: "https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/dsa-2026-12-01/"
  106  verification: multi-source
  107  sourcing_note: >
  108    Claroty Team82 is the source for the three flaws and describes CVE-2025-41450 as giving a fully authenticated administrative session, while Danfoss's advisory DSA-2025-03-01 and CISA's catalogue describe a web report, and both are carried as the sources word them. The identifiers of the three flaws Claroty reported are 2025-dated because Danfoss published its advisories on 2025-03-24 and 2025-08-01, the scores for the two post-authentication flaws are Danfoss's 8.7 and 6.8 against Claroty's v3 7.6 and 5.4, and their attack-vector ratings follow Danfoss's CVE records, which require user interaction.
  109  confidence: medium
  110  references:
  111    - 2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack
  112  deep_dive: false
  113  deep_dive_category: null
  114  org_triage: null
  115  classification:
  116    reliability: B
  117    credibility: 2
  118  watchlist_hit: false
  119  actions:
  120    - "Upgrade every Danfoss AK-SM 800A refrigeration system manager to software 5.5.2 or later, which Danfoss says fixes the unauthenticated stack overflow CVE-2026-129713 and which is newer than the fixed build for CVE-2025-41450, listed by CISA as exploited; keep management interfaces off the public internet."
  121  updates:
  122  … 2026-08-28T15:00:00Z improvement internal: Operator-directed editorial pass (v4.2): removed composition-rationale narration and pipeline-internal jargon from reader-facing text; tightened or cut paragraphs that restated the summary or padded without responder value. No factual claim changed.
  131  … 2026-09-29T23:44:28Z improvement internal: The Claroty quotation, in the evidence and in the analysis, had dropped the researchers' hedges ("according to our analysis", "could potentially", "a potential attacker"). Both now carry the sentence as Claroty wrote it. No fact changed.
  140  … 2026-11-26T05:07:00Z update: CISA added CVE-2025-41450, the code-of-the-day authentication bypass, to its Known Exploited Vulnerabilities catalogue on 2026-11-25 without naming a campaign; the catalogue describes it as generating a web report that exposes internal IP addresses, usernames and store names, while Claroty reports a full administrative session. Danfoss fixed it in build 4.2.
  149  … 2026-11-29T14:50:36Z correction: Firmware R4.3.1 or later is no longer a safe endpoint: Danfoss's advisory of 2026-11-20 leaves AK-SM 8xxA firmware 5.4.0 and earlier with the unauthenticated stack overflow CVE-2026-129713 until 5.5.x, so an upgraded unit still has to come off the internet; CISA's alert also lists CVE-2023-25914 and CVE-2023-25915.
  158    - at: "2026-12-28T05:19:04Z"
  159      run_id: 2026-12-28T0355Z-intel
  160      type: update
  161      summary: >
  162        Danfoss software 5.5.2 fixes the unauthenticated stack-based buffer overflow CVE-2026-129713 in
  163        AK-SM 8xxA 5.4.0 and earlier, according to the advisory as revised on 22 December.
  164      fields: [actions, body, cves, evidence, sourcing_note]
  165  migrated_from: null
  166  ---
  167  
  168  Companion disclosure to Claroty Team82's Copeland XWEB Pro research, published the same day (2026-08-09T17:59Z), covering the Danfoss AK-SM 800A refrigeration system-manager platform used in supermarkets, cold-storage facilities, warehouses and other commercial environments. Claroty found "thousands of publicly accessible management interfaces" via internet-wide scan data, using platforms including Shodan and Censys: "to understand the real-world exposure of the Danfoss AK-SM 800A, we searched publicly available internet-wide scanning platforms" ([Claroty Team82, 2026-08-09](https://claroty.com/team82/research/freeze-the-controller-defrost-the-food-uncovering-vulnerabilities-in-danfoss-refrigeration-controllers)).
  169  
  170  CVE-2025-41450 is a hidden, undocumented "code-of-the-day" authentication mechanism (Claroty gives CWE-287 Improper Authentication; Danfoss scores it CVSS 8.2). Claroty says the application accepts a specially crafted authentication request containing a generated "code of the day" that bypasses normal login, and that successful authentication through it "results in a fully authenticated administrative session" ([Claroty Team82, 2026-08-09](https://claroty.com/team82/research/freeze-the-controller-defrost-the-food-uncovering-vulnerabilities-in-danfoss-refrigeration-controllers)). Danfoss's advisory and CISA's catalogue describe the same flaw as letting an attacker generate a web report that exposes internal IP addresses, usernames and store names ([Danfoss, 2025-03-24](https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/dsa-2025-03-01); [CISA KEV catalogue, 2026-11-25](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json)), and Danfoss fixed it in firmware build 4.2 ([Danfoss, 2025-03-24](https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/dsa-2025-03-01)). CVE-2025-41451 (CWE-77 OS Command Injection, CVSS v3 7.6) is a post-authenticated command injection in the alarm-to-email (SMTP) configuration field: a user-supplied value is formatted unsanitized into a shell command executed on the device, which Claroty used to achieve remote code execution ([Claroty Team82, 2026-08-09](https://claroty.com/team82/research/freeze-the-controller-defrost-the-food-uncovering-vulnerabilities-in-danfoss-refrigeration-controllers)). CVE-2025-41452 (CWE-15 External Control of System or Configuration Setting, CVSS v3 5.4) lets a post-authenticated user inject arbitrary Nginx directives via the exposed `headers.conf` include and so implant routing directives into the Internet-facing Nginx configuration, enabling denial-of-service ([Claroty Team82, 2026-08-09](https://claroty.com/team82/research/freeze-the-controller-defrost-the-food-uncovering-vulnerabilities-in-danfoss-refrigeration-controllers)). Danfoss shipped firmware R4.3.1 fixing CVE-2025-41451/41452 (build 4.2 for CVE-2025-41450). Danfoss's advisory scores CVE-2025-41451 at 8.7 and CVE-2025-41452 at 6.8 without naming a CVSS version ([Danfoss, 2025-08-01](https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/dsa-2025-08-01/)), against Claroty's 7.6 and 5.4. The RCE and Nginx-injection primitives require an authenticated session. Claroty says bypassing authentication gave it the device's full administrative interface and every management function it exposed, among them email notifications, and its next finding is the command injection on the SMTP email configuration page, so on an unpatched device the bypass leads to the two post-authentication flaws ([Claroty Team82, 2026-08-09](https://claroty.com/team82/research/freeze-the-controller-defrost-the-food-uncovering-vulnerabilities-in-danfoss-refrigeration-controllers)).
  171  
  172  **Exposure:** an AK-SM 800A on firmware before build 4.2 (CVE-2025-41450) or before R4.3.1 (CVE-2025-41451 and CVE-2025-41452) whose management interface is reachable from the internet; Claroty found thousands of publicly accessible management interfaces through public internet-scan platforms ([Claroty Team82, 2026-08-09](https://claroty.com/team82/research/freeze-the-controller-defrost-the-food-uncovering-vulnerabilities-in-danfoss-refrigeration-controllers)), and Danfoss lists the affected range of CVE-2025-41450 as prior to version 4.2 ([Danfoss, 2025-03-24](https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/dsa-2025-03-01)) and that of the two post-authentication flaws as prior to 4.3.1 ([Danfoss, 2025-08-01](https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/dsa-2025-08-01/)). Any unit on 5.4.0 or earlier is also open to the unauthenticated CVE-2026-129713 ([Danfoss, 2026-11-20](https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/dsa-2026-12-01/)).
  173  
  174  **Triage:** Claroty says the code-of-the-day mechanism is likely intended for vendor support or maintenance, so a login by Danfoss support or by the contractor that maintains the unit is the benign lookalike and an administrative session that nobody on the operator or service-provider side opened is the signal; Claroty publishes no log field that separates them ([Claroty Team82, 2026-08-09](https://claroty.com/team82/research/freeze-the-controller-defrost-the-food-uncovering-vulnerabilities-in-danfoss-refrigeration-controllers)). On the post-authentication side, unexpected shell-metacharacter content in the alarm-email SMTP configuration field, or unexplained changes to the device's Nginx routing configuration, have no benign explanation for a device whose configuration should change only through documented administrative workflows.
  175  
  176  **Defender takeaway:** software 5.5.2 fixes CVE-2026-129713 ([Danfoss, 2026-11-20](https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/dsa-2026-12-01/)); keep the management interface off the public internet. CISA lists CVE-2025-41450 as exploited without naming a campaign ([CISA, 2026-11-25](https://www.cisa.gov/news-events/alerts/2026/11/25/cisa-adds-10-known-exploited-vulnerabilities-catalog)).
  177  
  178  ## Update — 2026-11-26T05:07:00Z   … unchanged since 124faf07ef1375c5852cb66d9f4d259f97961589, 68 words, lines 178-181
  182  ## Correction — 2026-11-29T14:50:36Z   … unchanged since 124faf07ef1375c5852cb66d9f4d259f97961589, 76 words, lines 182-185
  186  ## Update — 2026-12-28T05:19:04Z
  187  
  188  Danfoss software 5.5.2 fixes the unauthenticated stack-based buffer overflow CVE-2026-129713 in AK-SM 8xxA 5.4.0 and earlier, according to the advisory as revised on 22 December ([Danfoss, 2026-11-20](https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/dsa-2026-12-01/)). The advisory also lists setting units to Strict mode as a mitigation, and Danfoss will remove the option to disable it ([Danfoss, 2026-11-20](https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/dsa-2026-12-01/)). Upgrade to 5.5.2 or later; keep the management interface off the public internet.

## This fire's changes, word by word (git diff -U0 --word-diff=plain 124faf07ef1375c5852cb66d9f4d259f97961589: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -16 +16 @@ discovered_at: "2026-08-28T06:54:00Z"
updated_at: [-"2026-11-26T05:07:00Z"-]{+"2026-12-28T05:19:04Z"+}
@@ -54,0 +55,10 @@ cves:
  {+- id: CVE-2026-129713+}
{+    cvss: "9.3"+}
{+    cvss_version: "4.0"+}
{+    epss: null+}
{+    type: memory-corruption+}
{+    vector: zero-click+}
{+    auth: pre-auth+}
{+    status: [patch-available]+}
{+    affected: "Danfoss AK-SM 8xxA firmware 5.4.0 and earlier"+}
{+    fixed: "software 5.5.2"+}
@@ -92,0 +103,3 @@ evidence:
  {+- quote: "This vulnerability bas been fixed in Danfoss AK-SM 8xxA Series software version 5.5.2."+}
{+    publisher: "Danfoss"+}
{+    source_url: "https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/dsa-2026-12-01/"+}
@@ -95 +108 @@ sourcing_note: >
… and both are carried as the sources word them. The[-CVE-] identifiers {+of the three flaws Claroty reported+} are 2025-dated because Danfoss published its advisories on 2025-03-24 and … 8.7 and 6.8 against Claroty's v3 7.6 and 5.4, and [-the-]{+their+} attack-vector ratings follow Danfoss's CVE records, which require user interaction.
@@ -107 +120 @@ actions:
  - "Upgrade every Danfoss AK-SM 800A refrigeration system manager to [-firmware R4.3.1-]{+software 5.5.2+} or later, [-because CISA lists CVE-2025-41450 as exploited; the upgrade does not close-]{+which Danfoss says fixes+} the unauthenticated stack overflow [-CVE-2026-129713,-]{+CVE-2026-129713 and+} which [-no released firmware, 5.4.0 included, fixes, so an upgraded unit still has to come-]{+is newer than the fixed build for CVE-2025-41450, listed by CISA as exploited; keep management interfaces+} off the public internet."
@@ -144,0 +158,7 @@ updates:
  {+- at: "2026-12-28T05:19:04Z"+}
{+    run_id: 2026-12-28T0355Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      Danfoss software 5.5.2 fixes the unauthenticated stack-based buffer overflow CVE-2026-129713 in+}
{+      AK-SM 8xxA 5.4.0 and earlier, according to the advisory as revised on 22 December.+}
{+    fields: [actions, body, cves, evidence, sourcing_note]+}
@@ -152 +172 @@ CVE-2025-41450 is a hidden, undocumented "code-of-the-day" authentication mechan
[-**Triage:** Claroty says the code-of-the-day mechanism is likely intended for vendor support or maintenance, so a login by Danfoss support or by the contractor that maintains the unit is the benign lookalike and-]{+**Exposure:**+} an [-administrative session that nobody-]{+AK-SM 800A+} on [-the operator-]{+firmware before build 4.2 (CVE-2025-41450)+} or [-service-provider side opened-]{+before R4.3.1 (CVE-2025-41451 and CVE-2025-41452) whose management interface+} is {+reachable from+} the [-signal;-]{+internet;+} Claroty [-publishes no log field that separates them-]{+found thousands of publicly accessible management interfaces through public internet-scan platforms+} ([Claroty Team82, [-2026-08-09](https://claroty.com/team82/research/freeze-the-controller-defrost-the-food-uncovering-vulnerabilities-in-danfoss-refrigeration-controllers)). On-]{+2026-08-09](https://claroty.com/team82/research/freeze-the-controller-defrost-the-food-uncovering-vulnerabilities-in-danfoss-refrigeration-controllers)), and Danfoss lists+} the [-post-authentication side, unexpected shell-metacharacter content in-]{+affected range of CVE-2025-41450 as prior to version 4.2 ([Danfoss, 2025-03-24](https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/dsa-2025-03-01)) and that of+} the [-alarm-email SMTP configuration field,-]{+two post-authentication flaws as prior to 4.3.1 ([Danfoss, 2025-08-01](https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/dsa-2025-08-01/)). Any unit on 5.4.0+} or [-unexplained changes-]{+earlier is also open+} to the [-device's Nginx routing configuration, have no benign explanation for a device whose configuration should change only through documented administrative workflows.-]{+unauthenticated CVE-2026-129713 ([Danfoss, 2026-11-20](https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/dsa-2026-12-01/)).+}
@@ -154 +174 @@ CVE-2025-41450 is a hidden, undocumented "code-of-the-day" authentication mechan
[-**Exposure:**-]{+**Triage:** Claroty says the code-of-the-day mechanism is likely intended for vendor support or maintenance, so a login by Danfoss support or by the contractor that maintains the unit is the benign lookalike and+} an [-AK-SM 800A-]{+administrative session that nobody+} on [-firmware before build 4.2 (CVE-2025-41450)-]{+the operator+} or [-before R4.3.1 (CVE-2025-41451 and CVE-2025-41452) whose management interface-]{+service-provider side opened+} is[-reachable from-] the [-internet;-]{+signal;+} Claroty [-found thousands of publicly accessible management interfaces through public internet-scan platforms-]{+publishes no log field that separates them+} ([Claroty Team82, [-2026-08-09](https://claroty.com/team82/research/freeze-the-controller-defrost-the-food-uncovering-vulnerabilities-in-danfoss-refrigeration-controllers)), and Danfoss lists the affected range of CVE-2025-41450 as prior to version 4.2 ([Danfoss, 2025-03-24](https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/dsa-2025-03-01)) and that of-]{+2026-08-09](https://claroty.com/team82/research/freeze-the-controller-defrost-the-food-uncovering-vulnerabilities-in-danfoss-refrigeration-controllers)). On+} the[-two-] post-authentication [-flaws as prior-]{+side, unexpected shell-metacharacter content in the alarm-email SMTP configuration field, or unexplained changes+} to [-4.3.1 ([Danfoss, 2025-08-01](https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/dsa-2025-08-01/)).-]{+the device's Nginx routing configuration, have no benign explanation for a device whose configuration should change only through documented administrative workflows.+}
@@ -156 +176 @@ CVE-2025-41450 is a hidden, undocumented "code-of-the-day" authentication mechan
**Defender takeaway:** [-firmware R4.3.1 or later closes these flaws, but no released firmware, 5.4.0 included, closes the unauthenticated stack overflow-]{+software 5.5.2 fixes+} CVE-2026-129713 ([Danfoss, [-2026-11-20](https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/dsa-2026-12-01/)), so-]{+2026-11-20](https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/dsa-2026-12-01/));+} keep the management interface off the public [-internet;-]{+internet.+} CISA lists CVE-2025-41450 as exploited without naming a campaign ([CISA, …
@@ -164,0 +185,4 @@ CISA's alert of 2026-11-25 lists two older AK-SM 800A flaws beside CVE-2025-4145

{+## Update — 2026-12-28T05:19:04Z+}

{+Danfoss software 5.5.2 fixes the unauthenticated stack-based buffer overflow CVE-2026-129713 in AK-SM … (63 words, whole in the current state above) … to 5.5.2 or later; keep the management interface off the public internet.+}
